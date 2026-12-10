#!/usr/bin/env python3
"""Rename the product in the docs prose: "New API" / "NewAPI" -> "TokenHub".

Run after every re-sync:  python3 tools/rebrand.py zh en README.md

Only prose is changed. These stay as they are, because they name real
artifacts that must keep working:
  - fenced code blocks and inline `code` (commands, config, error strings,
    UI labels of third-party apps)
  - link and image targets, src/href attributes, bare URLs
  - lowercase identifiers such as new-api / newapi (image names, paths,
    container names, repository names)

Pages about the upstream project itself (its business terms, community
channels, acceptable-use policy, licence and popularity badges, release
history and its own Skill plugins)
are skipped: renaming them would attribute another organisation's
statements, contacts and products to TokenHub.
"""
import re
import sys
from pathlib import Path

NEW_NAME = "TokenHub"
NAME = re.compile(r"New ?API")

# Paths relative to a language root (zh/ or en/) that describe the upstream
# project rather than the product.
SKIP = (
    "business/",
    "support/",
    "legal/",
    "skills/",
    "guide/wiki/basic-concepts/project-introduction.md",
    "guide/wiki/changelog.md",
    "guide/wiki/project-records/",
)

# README lines that state what TokenHub is built on or describe a skipped
# upstream section.
KEEP_README = re.compile(r"基于开源项目|built on the open-source|\]\((?:zh|en)/skills/", re.I)

# "New API" is also the name of a channel type (#60): a gateway channel whose
# upstream is another New API deployment. Lines about it keep the name, as do
# the heading anchors derived from it.
KEEP_ANY = re.compile(
    r"Sub2API|#60|类型 ?60|type[- ]60|new_api|网关渠道|gateway channel"
    r"|上游任务插件|upstream task plugin|上游也是|upstream is also",
    re.I,
)

PROTECTED = re.compile(
    r"`[^`\n]*`"                     # inline code
    r"|\]\([^)\n]*\)"                # link / image target
    r"|\b(?:src|href)=\"[^\"\n]*\""  # html attributes
    r"|https?://[^\s)\"'<>]+"        # bare URL
)
FENCE = re.compile(r"^\s*(```|~~~)")


def rename_text(text: str) -> str:
    out, pos = [], 0
    for m in PROTECTED.finditer(text):
        out.append(NAME.sub(NEW_NAME, text[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(NAME.sub(NEW_NAME, text[pos:]))
    return "".join(out)


def rename_file(path: Path, readme: bool) -> bool:
    src = path.read_text(encoding="utf-8")
    lines, fence = [], None
    for line in src.splitlines(keepends=True):
        m = FENCE.match(line)
        if fence:
            if m and m.group(1) == fence:
                fence = None
            lines.append(line)
            continue
        if m:
            fence = m.group(1)
            lines.append(line)
            continue
        if KEEP_ANY.search(line) or (readme and KEEP_README.search(line)):
            lines.append(line)
            continue
        lines.append(rename_text(line))
    new = "".join(lines)
    if new != src:
        path.write_text(new, encoding="utf-8")
        return True
    return False


def skipped(path: Path, root: Path) -> bool:
    rel = path.relative_to(root).as_posix()
    return any(rel == s or rel.startswith(s) for s in SKIP)


def main(args):
    changed = 0
    for arg in args:
        p = Path(arg)
        if p.is_file():
            changed += rename_file(p, readme=True)
            continue
        for f in sorted(p.rglob("*.md")):
            if not skipped(f, p):
                changed += rename_file(f, readme=False)
    print(f"{changed} files changed")


if __name__ == "__main__":
    main(sys.argv[1:] or ["zh", "en", "README.md"])
