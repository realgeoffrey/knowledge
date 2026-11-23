#!/usr/bin/env python3
"""Check current documentation links, requirement IDs, spec boundaries, and design token sync.

Run from any directory. --check-file adds project Markdown to the scan.
Source files and the human input file are checked for existence only.
Links inside spec/ stay relative and internal, except registered legal URLs.
External documents may link into spec/.
No source content, remote requests or project commands are read or run.
"""

from pathlib import Path
import argparse
import html
import importlib.util
import os
import re
from urllib.parse import unquote, urlsplit


HUMAN_INPUT = Path("待定&待确认.md")
REQUIRED = (
    "README.md", "AGENTS.md", HUMAN_INPUT, "ai/README.md", "spec/README.md",
    "prototypes/README.md", "prototypes/design.md", "prototypes/design-system.html",
    "prototypes/interactive/index.html", "ai/scripts/sync_design.py",
)
SOURCE_DIRS = {Path("sources")}
# Register exact official legal URLs only after checking their content.
LEGAL_REFERENCE_URLS = frozenset()
# shortcut: one level of parentheses in bare destinations, use a parser for nested or multiline links.
LINK_TARGET = (
    r'(?:<([^>\n]*)>|((?:[^()\s]|\([^()\s]*\))+))'
    r'''(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^()\n]*\)))?[ \t]*'''
)
LINK = re.compile(r'!?\[([^\]\n]*)\]\([ \t]*' + LINK_TARGET + r'\)')
REFERENCE = re.compile(
    r"[ \t]*(?:>[ \t]*|(?:[-+*]|\d{1,9}[.)])[ \t]+)?\[(?!\^)[^\]]+\]:[ \t]*" + LINK_TARGET
)
LINK_ID = re.compile(r"REQ-\d+|AC-\d+(?:-\d+)?", re.I)
EXPLICIT_ANCHOR = re.compile(r'<a\b[^>]*\b(?:id|name)=["\']([^"\']+)["\']', re.I)


def markdown_body(text):
    """Mask code blocks and normalize table indentation, preserving line numbers."""
    visible = []
    fence = ""
    previous_boundary = True
    indented_code = False
    in_list = False
    for line in text.splitlines(keepends=True):
        marker = re.match(r" {0,3}(`{3,}|~{3,})(.*)$", line.rstrip("\r\n"))
        if fence:
            if (marker and marker[1][0] == fence[0]
                    and len(marker[1]) >= len(fence) and not marker[2].strip()):
                fence = ""
        elif marker:
            fence = marker[1]
        else:
            blank = not line.strip()
            indented = line.startswith(("    ", "\t"))
            # shortcut: recognize standalone indented code, not nested list/quote
            # code blocks; use a Markdown parser if those need exact handling.
            if re.match(r" {0,3}(?:[-+*]|\d+[.)])[ \t]+", line):
                in_list = True
            elif not blank and not line[0].isspace():
                in_list = False
            indented_code = (not in_list and indented
                             and (previous_boundary or indented_code))
            previous_boundary = blank or bool(re.match(r" {0,3}#{1,6}(?:[ \t]|$)", line))
            if not indented_code:
                visible.append(re.sub(r"^ {1,3}(?=\|)", "", line))
                continue
        visible.append("\n" if line.endswith("\n") else "")
    body = "".join(visible)
    parts = []
    cursor = 0
    for match in re.finditer(r"<!--.*?(?:-->|\Z)", mask_inline_code(body), re.DOTALL):
        parts.extend((body[cursor:match.start()], re.sub(r"[^\n]", " ", body[match.start():match.end()])))
        cursor = match.end()
    return "".join(parts) + body[cursor:]


def mask_inline_code(text, keep_ids=False):
    def mask(match):
        if keep_ids and LINK_ID.fullmatch(match[2]):
            return match[2]
        return re.sub(r"[^\n]", " ", match[0])

    return re.sub(
        r"(?<!`)(`+)(?!`)((?:(?!\n[ \t]*\n).)*?)(?<!`)\1(?!`)",
        mask, text, flags=re.DOTALL,
    )


def links(text):
    text = mask_inline_code(markdown_body(text), keep_ids=True)
    for number, line in enumerate(text.splitlines(), 1):
        reference = REFERENCE.fullmatch(line)
        if reference:
            yield number, reference[1] or reference[2], None
            continue
        for match in LINK.finditer(line):
            label = match[1].removeprefix("验收").strip()
            if match[0].startswith("!") or not LINK_ID.fullmatch(label):
                label = None
            yield number, match[2] or match[3], label


def anchors(text):
    body = markdown_body(text)
    result = set(EXPLICIT_ANCHOR.findall(mask_inline_code(body)))
    # shortcut: ATX headings and explicit anchors; use explicit IDs for other renderers.
    for title in re.findall(r"^ {0,3}#{1,6}[ \t]+(.+?)\s*$", body, re.MULTILINE):
        title = re.sub(r"\s+#+$", "", title)
        title = LINK.sub(r"\1", title)
        title = html.unescape(re.sub(r"<[^>]*>", "", title)).lower()
        slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
        if slug in result:
            suffix = 1
            while f"{slug}-{suffix}" in result:
                suffix += 1
            slug = f"{slug}-{suffix}"
        result.add(slug)
    return result


def protected_input(path, root):
    """Identify human-owned inputs, including case aliases on macOS."""
    normalized = Path(os.path.normpath(path).casefold())
    try:
        relative = normalized.relative_to(Path(str(root).casefold()))
    except ValueError:
        return None
    if relative == HUMAN_INPUT:
        return "人工输入"
    if relative in SOURCE_DIRS or not SOURCE_DIRS.isdisjoint(relative.parents):
        return "原件"
    return None


def record_errors(documents, root, coverage=False):
    errors = []
    definitions = {}
    for path, text in documents.items():
        relative = path.relative_to(root)
        source = relative.as_posix()
        explicit = set()
        in_spec = relative.parts[0] == "spec"
        body = markdown_body(text)
        for number, line in enumerate(mask_inline_code(body, keep_ids=in_spec).splitlines(), 1):
            for anchor in EXPLICIT_ANCHOR.findall(line):
                if anchor in explicit:
                    errors.append(f"{source}:{number}: 重复锚点 {anchor}")
                explicit.add(anchor)
            if not in_spec:
                continue
            match = re.match(r"^ {0,3}#{1,6}\s+(REQ-\d+)", line)
            if not match:
                match = re.match(r"^ {0,3}(?:\|\s*)?(AC-\d+-\d+)\s*\|", line)
            if match:
                identifier = match[1]
                location = f"{source}:{number}"
                if identifier in definitions:
                    errors.append(f"{location}: 重复定义 {identifier}，原定义在 {definitions[identifier]}")
                else:
                    definitions[identifier] = location
    if coverage:
        if not definitions:
            errors.append("spec: 未识别到 REQ 或 AC，无法核对覆盖情况")
        covered = set()
        for case, location in definitions.items():
            if case.startswith("AC-"):
                requirement = "REQ-" + case.split("-")[1]
                covered.add(requirement)
                if requirement not in definitions:
                    errors.append(f"{location}: {case} 缺少对应需求 {requirement}")
        for identifier, location in definitions.items():
            if identifier.startswith("REQ-") and identifier not in covered:
                errors.append(f"{location}: {identifier} 缺少验收场景")
    return errors


def design_errors(root, documents):
    script = root / "ai/scripts/sync_design.py"
    try:
        document = documents.get(root / "prototypes/design.md")
        if document is None:
            raise ValueError("prototypes/design.md: 设计规范必须是可读取的项目文件")
        if script.resolve() != script:
            raise ValueError("ai/scripts/sync_design.py: 不读取符号链接及其内部文件")
        spec = importlib.util.spec_from_file_location("fde_sync_design", script)
        if spec is None or spec.loader is None:
            raise ImportError(f"无法加载 {script.name}")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        errors = []
        for name in module.page_files(root):
            page = (root / name).read_text(encoding="utf-8")
            if module.sync_page(document, page) != page:
                errors.append(f"{name}: 设计值或版本未同步：请运行 python3 ai/scripts/sync_design.py")
    except (OSError, RuntimeError, ValueError, ImportError, SyntaxError, AttributeError) as error:
        return [f"设计同步检查失败：{error}"]
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coverage", action="store_true", help="按编号双向核对需求与验收场景")
    parser.add_argument(
        "--check-file", action="append", default=[], metavar="项目相对路径.md",
        help="额外检查指定项目 Markdown，可重复；不读取原始资料或人工待定内容",
    )
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    errors = []
    paths = []
    for name in REQUIRED:
        if not (root / name).is_file():
            errors.append(f"{name}: 必需入口缺失或不是文件")
    sources = root / "sources"
    if sources.is_symlink() or not sources.is_dir():
        errors.append("sources/: 必须是项目内的目录")
    for name in ("README.md", "AGENTS.md"):
        if (root / name).is_file() and not (root / name).is_symlink():
            paths.append(root / name)
    for name in ("spec", "prototypes", "ai"):
        start = root / name
        if not start.exists() or start.is_symlink():
            continue
        for directory, children, files in os.walk(
            start, followlinks=False,
            onerror=lambda error: errors.append(f"{error.filename}: 无法读取目录: {error}"),
        ):
            folder = Path(directory)
            children[:] = sorted(
                child for child in children
                if not protected_input(folder / child, root)
                and not (folder / child).is_symlink()
            )
            paths.extend(
                folder / file for file in sorted(files)
                if file.lower().endswith(".md") and not (folder / file).is_symlink()
            )
    for name in args.check_file:
        try:
            relative = Path(name)
            if relative.is_absolute():
                raise ValueError("请使用项目根目录相对路径")
            path = root / relative
            resolved = path.resolve()
            resolved.relative_to(root)
            protected = protected_input(path, root) or protected_input(resolved, root)
            if protected:
                raise ValueError(f"{protected}只检查路径是否存在，不读取正文")
            cursor = root
            for part in relative.parts:
                cursor = cursor / part
                if cursor.is_symlink():
                    raise ValueError("不读取符号链接及其内部文件")
            if not resolved.is_file() or resolved.suffix.lower() != ".md":
                raise ValueError("必须是已存在的 Markdown 文件")
            paths.append(resolved)
        except (OSError, RuntimeError, ValueError) as error:
            errors.append(f"{name}: 指定检查文件无效: {error}")
    paths = list(dict.fromkeys(paths))
    checked = 0
    read = 0
    documents = {}
    for path in paths:
        source = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            errors.append(f"{source}: 无法读取: {error}")
            continue
        read += 1
        documents[path.resolve()] = text
    fragment_targets = {path: anchors(text) for path, text in documents.items()}
    spec_root = (root / "spec").resolve()
    for path, text in documents.items():
        relative = path.relative_to(root)
        source = relative.as_posix()
        is_spec = relative.parts[0] == "spec"
        for number, target, label in links(text):
            if not target:
                continue
            try:
                url = urlsplit(target)
                if is_spec and (target.startswith("//") or url.scheme or url.netloc):
                    if not (url.scheme in {"http", "https"} and url.netloc
                            and target in LEGAL_REFERENCE_URLS):
                        errors.append(f"{source}:{number}: 业务规格不得引用目录外内容（已登记法律法规网址除外）: {target}")
                    continue
                if target.startswith("//") or url.scheme or url.netloc:
                    continue
                fragment = unquote(url.fragment)
                if is_spec and label and (target_id := LINK_ID.match(fragment)):
                    # 组号后的数字也可能是标题开头的金额，只比较标签给出的编号。
                    number_parts = label.lower().split("-")
                    if target_id[0].lower().split("-")[:len(number_parts)] != number_parts:
                        errors.append(f"{source}:{number}: 链接编号不符 {label} → #{fragment}")
                local = unquote(url.path)
                if is_spec and Path(local).is_absolute():
                    errors.append(f"{source}:{number}: 业务规格须使用目录内相对路径: {target}")
                    continue
                link_path = path.parent / local if local else path
                destination = link_path.resolve()
                if is_spec:
                    # 单独交付时，目录外的软链接即使指回规格也不可用。
                    internal = Path(os.path.normpath(link_path.relative_to(spec_root)))
                    if ".." in internal.parts or not destination.is_relative_to(spec_root):
                        errors.append(f"{source}:{number}: 业务规格不得引用目录外内容: {target}")
                        continue
                if (any(char in local for char in "<>{}")
                        or local in {"待填写", "待确认", "路径", "..."}):
                    continue
                checked += 1
                if not destination.exists():
                    errors.append(f"{source}:{number}: 链接目标不存在: {target}")
                elif (url.fragment and destination in fragment_targets
                      and not protected_input(link_path, root)
                      and not protected_input(destination, root)
                      and fragment not in fragment_targets[destination]):
                    errors.append(f"{source}:{number}: Markdown 锚点不存在: {target}")
            except (OSError, RuntimeError, ValueError) as error:
                errors.append(f"{source}:{number}: 无法检查目标 {target}: {error}")
    errors.extend(record_errors(documents, root, args.coverage))
    errors.extend(design_errors(root, documents))
    print("仅检查必需入口、本地链接与已读 Markdown 锚点、spec 中 REQ/AC 定义唯一性、spec 引用范围，以及页面登记与设计同步。")
    print("spec/ 本地引用仅允许目录内相对路径与锚点；远程引用仅允许已登记法律法规网址；外部文档可引用 spec/。")
    if args.coverage:
        print("按编号核对需求与验收场景是否成对，业务含义仍需评审。")
    print("来源目录和人工待定文件只检查路径是否存在；不读取正文，也不跟随符号链接读取文件。")
    print("不证明业务正确、用户确认或测试通过；不检查 HTML 动态路由、布局或 Mermaid 语法；远程链接只用于判定 spec 是否越界。")
    print("支持简单单行内联链接、单行引用定义、ATX 标题与显式锚点；不是完整 Markdown 解析器。")
    for error in errors:
        print(error)
    print(f"结构检查{'失败' if errors else '通过'}：已读 {read} 个 Markdown，检查 {checked} 个本地目标，发现 {len(errors)} 个问题。")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
