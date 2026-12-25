#!/usr/bin/env python3
"""本家の変更を main に取り込む処理のうち、エージェントに任せない部分。

  plan   MAIN UP          機械的に取り込む変更と日本語化が要る文書を分け、.sync-work/ に材料を置く
  commit MAIN UP          作業ツリーの日本語化結果からマージコミットを作り、SHA を出力する
  check  MAIN UP COMMIT   コミットの中身が「機械的な取り込み + 日本語化対象の文書」だけか検査する

MAIN と UP はコミット SHA。plan と commit は MAIN をチェックアウトした状態で実行する。
"""

import json
import os
import pathlib
import posixpath
import re
import subprocess
import sys
import tempfile
import textwrap
from collections import Counter
from typing import NamedTuple, Optional

WORK = pathlib.Path(".sync-work")

# 日本語化しない Markdown。本家の運用記録と、テストの期待値になっているファイル。
NOT_LOCALIZED = ("MIRROR.md", "SYNC-LOG.md", "mirror-assets/", "skills/statechart/scripts/")

# 本家が同一内容で二重に持つファイル (コピー: 原本)。日本語化した原本をそのまま写す。
COPIES = {"skills/no-comments/references/comment-sicko.md": "agents/comment-sicko.md"}

# 中身が自然文でありうるコードブロック。これ以外の言語は原文との完全一致を求める。
PROSE_FENCES = {"", "text", "markdown", "md", "mermaid"}

JAPANESE = re.compile(r"[\u3041-\u30ff\u4e00-\u9fff]")


class Entry(NamedTuple):
    mode: str
    blob: str


class Target(NamedTuple):
    base: Optional[Entry]  # 前回取り込んだ本家
    ours: Optional[Entry]  # 現在の main
    new: Entry  # 今回の本家


def git(*args: str, stdin: Optional[bytes] = None, env: Optional[dict] = None) -> bytes:
    return subprocess.run(
        ("git", *args), input=stdin, env=env, stdout=subprocess.PIPE, check=True
    ).stdout


def git_line(*args: str, **kwargs) -> str:
    return git(*args, **kwargs).decode().strip()


def read_blob(entry: Optional[Entry]) -> Optional[bytes]:
    return git("cat-file", "blob", entry.blob) if entry else None


def read_tree(rev: str) -> dict[str, Entry]:
    tree = {}
    for record in git("ls-tree", "-r", "-z", rev).decode().split("\0"):
        if record:
            meta, path = record.split("\t", 1)
            mode, _, blob = meta.split()
            tree[path] = Entry(mode, blob)
    return tree


def is_localized(path: str) -> bool:
    return path.endswith(".md") and not path.startswith(NOT_LOCALIZED)


def merge_blobs(base: Entry, ours: Entry, new: Entry) -> Optional[Entry]:
    """3-way マージする。衝突したら None。"""
    with tempfile.TemporaryDirectory() as tmp:
        files = []
        for name, entry in (("ours", ours), ("base", base), ("new", new)):
            file = pathlib.Path(tmp, name)
            file.write_bytes(read_blob(entry))
            files.append(str(file))
        result = subprocess.run(("git", "merge-file", "-p", *files), stdout=subprocess.PIPE)
    if result.returncode != 0:
        return None
    blob = git_line("hash-object", "-w", "--stdin", stdin=result.stdout)
    return Entry(new.mode, blob)


def decide(main: str, up: str) -> tuple[dict[str, Entry], dict[str, Target], list[str]]:
    """(機械的に決まるツリー, 日本語化対象, 人の判断が要るパス) を返す。"""
    base_tree = read_tree(git_line("merge-base", main, up))
    new_tree = read_tree(up)
    tree = read_tree(main)
    targets: dict[str, Target] = {}
    manual: list[str] = []

    for path in sorted(base_tree.keys() | new_tree.keys()):
        base, ours, new = base_tree.get(path), tree.get(path), new_tree.get(path)
        # 本家のワークフローをこのリポジトリの権限で動かさないよう、.github/ は取り込まない。
        if base == new or ours == new or path.startswith(".github/"):
            continue
        if is_localized(path):
            if new is None:
                del tree[path]
            elif ours is not None or base is None:
                targets[path] = Target(base, ours, new)
            # 残りは main で意図的に消した文書なので、消したままにする。
        elif ours == base:
            if new is None:
                del tree[path]
            else:
                tree[path] = new
        else:
            merged = merge_blobs(base, ours, new) if base and ours and new else None
            if merged:
                tree[path] = merged
            else:
                manual.append(path)

    for copy, original in COPIES.items():
        if copy in targets and new_tree.get(original) == new_tree[copy] and original in tree.keys() | targets.keys():
            del targets[copy]
            tree[copy] = Entry(new_tree[copy].mode, "")  # 原本が確定してから complete() で埋める
    return tree, targets, manual


def complete(tree: dict[str, Entry], localized: dict[str, Entry]) -> dict[str, Entry]:
    result = {**tree, **localized}
    for copy, original in COPIES.items():
        if copy in result and not result[copy].blob:
            result[copy] = Entry(result[copy].mode, result[original].blob)
    return result


def require_no_manual(paths: list[str]) -> None:
    if paths:
        sys.exit(
            "::error::main と本家が同じ箇所を変更したため、自動で取り込めません。"
            "手元でマージしてください (.github/sync/README.md): " + ", ".join(paths)
        )


# --- plan / commit ---------------------------------------------------------


def plan(main: str, up: str) -> None:
    _, targets, manual = decide(main, up)
    require_no_manual(manual)

    rows = []
    for path, target in targets.items():
        base, new = read_blob(target.base), read_blob(target.new)
        customized = target.ours is not None and target.ours != target.base
        current = read_blob(target.ours) if customized else new
        write(pathlib.Path(path), current)
        write(WORK / "new" / path, new)
        if target.base:
            write(WORK / "old" / path, base)
            diff = git("diff", "--no-color", "--no-ext-diff", target.base.blob, target.new.blob)
            write(WORK / "diff" / f"{path}.diff", diff)
        if not customized:
            state = "未翻訳"
        elif JAPANESE.search(current.decode()):
            state = "翻訳済み"
        else:
            state = "独自変更あり・未翻訳"
        rows.append(f"- `{path}` — {state}\n")

    write(WORK / "targets.md", ("# 日本語化の対象\n\n" + "".join(rows)).encode())
    print(f"日本語化の対象: {len(targets)} ファイル")
    print("".join(rows), end="")
    if output := os.environ.get("GITHUB_OUTPUT"):
        with open(output, "a", encoding="utf-8") as f:
            f.write(f"agent={'true' if targets else 'false'}\n")


def write(path: pathlib.Path, content: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)


def commit(main: str, up: str) -> None:
    tree, targets, manual = decide(main, up)
    require_no_manual(manual)
    localized = {
        path: Entry(target.new.mode, git_line("hash-object", "-w", "--no-filters", "--", path))
        for path, target in targets.items()
    }
    entries = complete(tree, localized)

    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "GIT_INDEX_FILE": str(pathlib.Path(tmp, "index"))}
        index = "".join(f"{e.mode} {e.blob}\t{path}\0" for path, e in entries.items())
        git("update-index", "-z", "--index-info", stdin=index.encode(), env=env)
        tree_id = git_line("write-tree", env=env)

    message = f"本家 backnotprop/pstack@{up[:7]} を取り込み\n"
    if targets:
        message += "\n日本語化した文書:\n" + "".join(f"- {path}\n" for path in targets)
    bot = {
        "NAME": "github-actions[bot]",
        "EMAIL": "41898282+github-actions[bot]@users.noreply.github.com",
    }
    env = {**os.environ, **{f"GIT_{role}_{k}": v for role in ("AUTHOR", "COMMITTER") for k, v in bot.items()}}
    print(git_line("commit-tree", tree_id, "-p", main, "-p", up, stdin=message.encode(), env=env))


# --- check -----------------------------------------------------------------


class Doc:
    """検査に使う Markdown の構造。"""

    def __init__(self, content: Optional[bytes]):
        lines = (content or b"").decode("utf-8").splitlines()
        self.meta: list[str] = []
        self.description: Optional[str] = None
        if lines and lines[0] == "---" and "---" in lines[1:]:
            end = lines.index("---", 1)
            self._read_frontmatter(lines[1:end])
            lines = lines[end + 1 :]

        self.headings: list[tuple[int, str]] = []
        self.fences: list[tuple[str, str]] = []
        self.prose: list[str] = []
        fence = None
        for line in lines:
            if fence:
                marker, lang, block = fence
                closing = line.strip()
                if closing.startswith(marker) and not closing.strip(marker[0]):
                    self.fences.append((lang, textwrap.dedent("\n".join(block))))
                    fence = None
                else:
                    block.append(line)
            elif match := re.match(r"\s*(`{3,}|~{3,})\s*([\w-]*)[^`]*$", line):
                fence = (match[1], match[2], [])
            elif match := re.match(r"(#{1,6})\s+(.*?)\s*$", line):
                self.headings.append((len(match[1]), match[2]))
            else:
                self.prose.append(line)
        self.unclosed_fence = fence is not None

        body = "\n".join(self.prose + [text for _, text in self.headings])
        self.links = re.findall(r"\]\(([^)\s]+)", body) + re.findall(r'(?:href|src|srcset)="([^"]+)"', body)
        self.anchors = set(re.findall(r'(?:id|name)="([^"]+)"', body)) | {slug(t) for _, t in self.headings}

    def _read_frontmatter(self, lines: list[str]) -> None:
        in_description = False
        for line in lines:
            if line.startswith("description:"):
                in_description = True
                self.description = line.removeprefix("description:").strip()
            elif in_description and line[:1] in (" ", "\t"):
                self.description += "\n" + line.strip()
            else:
                in_description = False
                self.meta.append(line)

    def english_ratio(self) -> float:
        """文章の行のうち、英語のまま残っている割合。"""
        english = japanese = 0
        for line in self.prose:
            if line.lstrip().startswith("<"):
                continue
            text = re.sub(r"`[^`]*`|\]\([^)]*\)|https?://\S+", " ", line)
            if JAPANESE.search(text):
                japanese += 1
            elif len(re.findall(r"[A-Za-z]{2,}", text)) >= 8:
                english += 1
        return english / (english + japanese) if english else 0.0


def slug(heading: str) -> str:
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def description_error(value: str) -> Optional[str]:
    """YAML として壊れているとスキルが読み込まれなくなるので、書式を確かめる。"""
    if value.startswith('"'):
        try:
            text = json.loads(value.replace("\n", " "))
        except ValueError:
            return "description の二重引用符の書式が壊れています"
    elif value.startswith("'"):
        if len(value) < 2 or not value.endswith("'") or "'" in value[1:-1].replace("''", ""):
            return "description の引用符の書式が壊れています"
        text = value[1:-1]
    elif value[:1] in (">", "|"):
        text = value
    else:
        if re.search(r":(\s|$)|\s#", value) or value[:1] in tuple("[]{}&*!%@`,#") or not value:
            return "description を二重引用符で囲んでください"
        text = value
    if len(text) > 1024:
        return f"description が 1024 文字を超えています ({len(text)} 文字)"
    return None


def compare(label: str, base: list, ours: list, new: list, got: list) -> list[str]:
    """要素ごとの個数が、3-way マージとしてありうる値になっているかを調べる。"""
    b, o, n, g = Counter(base), Counter(ours), Counter(new), Counter(got)
    errors = []
    for key in dict.fromkeys([*n, *o, *g]):
        if o[key] == b[key]:
            allowed = {n[key]}
        elif n[key] == b[key]:
            allowed = {o[key]}
        else:
            allowed = {o[key], n[key], max(0, o[key] - b[key] + n[key])}
        if g[key] not in allowed:
            shown = str(key).replace("\n", "\\n")[:120]
            errors.append(f"{label}の数が合いません (期待 {sorted(allowed)}, 実際 {g[key]}): {shown}")
    return errors


def document_errors(path: str, target: Target, result: bytes) -> list[str]:
    try:
        got = Doc(result)
    except UnicodeDecodeError:
        return ["UTF-8 として読めません"]
    new = Doc(read_blob(target.new))
    # main が前回の本家から変わっていなければ、比較相手は今回の本家だけになる。
    customized = target.base is not None and target.ours is not None
    base = Doc(read_blob(target.base)) if customized else new
    ours = Doc(read_blob(target.ours)) if customized else new

    # README と docs は人が読む文書なので見出しも訳す。それ以外は他のスキルから見出し名で参照される。
    human = path.startswith("docs/") or posixpath.basename(path) == "README.md"
    features = {
        "frontmatter の行": lambda d: d.meta,
        "見出し": lambda d: [level if human else (level, text) for level, text in d.headings],
        "コードブロック": lambda d: [f if f[0] not in PROSE_FENCES else f[0] for f in d.fences],
        "リンク先": lambda d: [link.split("#")[0] for link in d.links if not link.startswith("#")],
    }
    errors = []
    for label, feature in features.items():
        errors += compare(label, *(feature(doc) for doc in (base, ours, new, got)))
    if got.unclosed_fence and not new.unclosed_fence:
        errors.append("閉じられていないコードブロックがあります")
    if (got.description is None) != (new.description is None):
        errors.append("description の有無が本家と違います")
    elif got.description is not None:
        if error := description_error(got.description):
            errors.append(error)
        if not JAPANESE.search(got.description):
            errors.append("description が日本語化されていません")
    if (ratio := got.english_ratio()) > 0.5:
        errors.append(f"文章の {ratio:.0%} が英語のままです")
    return errors


def anchor_errors(entries: dict[str, Entry], changed: set[str]) -> list[str]:
    docs = {
        path: Doc(read_blob(entry))
        for path, entry in entries.items()
        if path.endswith(".md") and not path.startswith(NOT_LOCALIZED)
    }
    errors = []
    for path, doc in docs.items():
        for link in doc.links:
            if "#" not in link or "://" in link:
                continue
            file, anchor = link.split("#", 1)
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(path), file)) if file else path
            if {path, dest} & changed and dest in docs and anchor not in docs[dest].anchors:
                errors.append(f"{path}: リンク先の見出しがありません: {link}")
    return errors


def check(main: str, up: str, commit_id: str) -> None:
    tree, targets, manual = decide(main, up)
    require_no_manual(manual)
    errors = []
    if git_line("rev-list", "--parents", "-n1", commit_id).split()[1:] != [main, up]:
        errors.append("マージコミットの親が main と本家になっていません")

    actual = read_tree(commit_id)
    localized = {path: actual[path] for path in targets if path in actual}
    errors += [f"{path}: 日本語化対象の文書がありません" for path in targets if path not in actual]
    if not errors:
        expected = complete(tree, localized)
        for path in sorted(expected.keys() | actual.keys()):
            if expected.get(path) != actual.get(path):
                errors.append(f"{path}: 日本語化の対象ではないのに変更されています")
        for path, target in targets.items():
            if localized[path].mode != target.new.mode:
                errors.append(f"{path}: ファイルの種類が本家と違います")
            else:
                errors += [f"{path}: {e}" for e in document_errors(path, target, read_blob(localized[path]))]
        if not errors:
            errors += anchor_errors(actual, set(targets))

    if errors:
        sys.exit("\n".join(f"::error::{e}" for e in errors))
    print(f"検査 OK: 日本語化 {len(targets)} ファイル")


if __name__ == "__main__":
    # Windows でも日本語を出力できるようにする。
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    commands = {"plan": (plan, 2), "commit": (commit, 2), "check": (check, 3)}
    name, *args = sys.argv[1:] or [""]
    if name not in commands or len(args) != commands[name][1]:
        sys.exit(__doc__)
    commands[name][0](*args)
