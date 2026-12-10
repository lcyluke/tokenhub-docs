#!/usr/bin/env python3
"""Rebrand the docs: product name in prose, plus repository links and commands.

Step 1 renames the product in prose: "New API" / "NewAPI" -> "TokenHub".
Step 2 (REFS) rewrites references everywhere, code blocks included: the main
repository URL, the Docker image, container/service/directory/binary names,
the example domain and the user-chosen NEW_API_KEY variable. It leaves alone
names that TokenHub's own code still uses (the new-api-body-cache directory,
the www.newapi.ai plugin marketplace, the Go module path), upstream projects
that have no TokenHub counterpart (new-api-plugins, new-api-docs, skills,
new-api-key-tool and the NEWAPI_* variables they read) and image file names.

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
    "guide/wiki/changelog.md",
    "guide/wiki/project-records/changelog.md",
)


PROTECTED = re.compile(
    r"`[^`\n]*`"                     # inline code
    r"|\]\([^)\n]*\)"                # link / image target
    r"|\b(?:src|href)=\"[^\"\n]*\""  # html attributes
    r"|https?://[^\s)\"'<>]+"        # bare URL
)
FENCE = re.compile(r"^\s*(```|~~~)")

MEDIA = r"(?![\w.-]*\.(?:png|jpe?g|gif|svg|webp|mp4)\b)"
REFS = [
    # Main repository: https://github.com/{Calcium-Ion,QuantumNous}/new-api[.git|/...]
    (re.compile(r"https://github\.com/(?:Calcium-Ion|QuantumNous)/new-api(?![\w-])"),
     "https://github.com/lcyluke/tokenhub"),
    # The same repository written without a scheme (link text); a Go import
    # path continues with "/" and is left alone.
    (re.compile(r"(?<![/\w])github\.com/(?:Calcium-Ion|QuantumNous)/new-api(?![\w/-])"),
     "github.com/lcyluke/tokenhub"),
    # Docker image
    (re.compile(r"\bcalciumion/new-api(?![\w-])"), "ghcr.io/lcyluke/tokenhub"),
    # Release binaries and master/slave service names
    (re.compile(r"(?<![A-Za-z0-9_.@-])(?<!QuantumNous/)(?<!Calcium-Ion/)new-api-(v\d|arm64|macos|master|slave)" + MEDIA),
     r"tokenhub-\1"),
    # Container, service, database and directory names
    # (ASCII word boundaries, so "new-api内部" still matches)
    (re.compile(r"(?<![A-Za-z0-9_.@-])(?<!QuantumNous/)(?<!Calcium-Ion/)new-api(?![A-Za-z0-9_-])" + MEDIA), "tokenhub"),
    (re.compile(r"your-newapi\.example"), "your-tokenhub.example"),
    (re.compile(r"\bNEW_API_KEY\b"), "TOKENHUB_API_KEY"),
    (re.compile(r"\bNEWAPI_API_KEY\b"), "TOKENHUB_API_KEY"),
    (re.compile(r"new-api-body-cache"), "tokenhub-body-cache"),
    (re.compile(r"<your-newapi-domain>"), "<your-tokenhub-domain>"),
    (re.compile(r"sk-your-newapi-key"), "sk-your-tokenhub-key"),
    (re.compile(r"postgresql://newapi:"), "postgresql://tokenhub:"),
    (re.compile(r"(postgresql://[^\s/]+/)oneapi\b"), r"\1tokenhub"),
    (re.compile(r"\bnew_api_logs\b"), "tokenhub_logs"),
    (re.compile(r"New-API Docker Compose"), "TokenHub Docker Compose"),
    # Names quoted as code: UI labels, defaults and messages that now say TokenHub
    (re.compile(r"`New ?API`"), "`TokenHub`"),
    (re.compile(r"New API channel base URL cannot be empty"), "TokenHub channel base URL cannot be empty"),
    (re.compile(r"`https://docs\.newapi\.pro`"), "`https://lcyluke.github.io/tokenhub-docs/`"),
    # OpenClaw provider id
    (re.compile(r"\bnewapi(?=/|: \{|`|\.(?:baseUrl|apiKey|api|models)\b)"), "tokenhub"),
    # Heading anchors of "TokenHub and Sub2API" gateway channels
    (re.compile(r"#网关渠道new-api-与-sub2api"), "#网关渠道tokenhub-与-sub2api"),
    (re.compile(r"#gateway-channels-new-api-and-sub2api"), "#gateway-channels-tokenhub-and-sub2api"),
]


# Notes inserted after a page's lead line (the first "> ..." line).
ACCESS_NOTE = {
    "zh": """> [!IMPORTANT]
> TokenHub 的代码仓库 `github.com/lcyluke/tokenhub` 和镜像 `ghcr.io/lcyluke/tokenhub` 目前仅团队成员可访问。
> 拉取镜像前先登录：`echo <GitHub 个人令牌> | docker login ghcr.io -u <GitHub 用户名> --password-stdin`（令牌需要 `read:packages` 权限）。
""",
    "en": """> [!IMPORTANT]
> The TokenHub repository `github.com/lcyluke/tokenhub` and the image `ghcr.io/lcyluke/tokenhub` are currently available to team members only.
> Sign in before pulling the image: `echo <GitHub personal token> | docker login ghcr.io -u <GitHub username> --password-stdin` (the token needs `read:packages`).
""",
}
NOTE_PAGES = ("installation/README.md",)


def add_note(path: Path, lang: str) -> bool:
    note = ACCESS_NOTE[lang]
    text = path.read_text(encoding="utf-8")
    if note in text:
        return False
    lines = text.splitlines(keepends=True)
    for i, line in enumerate(lines):
        if line.startswith("> "):
            lines.insert(i + 1, "\n" + note)
            path.write_text("".join(lines), encoding="utf-8")
            return True
    return False


def rewrite_refs(text: str) -> str:
    for pattern, repl in REFS:
        text = pattern.sub(repl, text)
    return text


def rename_text(text: str) -> str:
    out, pos = [], 0
    for m in PROTECTED.finditer(text):
        out.append(NAME.sub(NEW_NAME, text[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(NAME.sub(NEW_NAME, text[pos:]))
    return "".join(out)


def rename_file(path: Path, readme: bool, prose: bool = True) -> bool:
    src = path.read_text(encoding="utf-8")
    if not prose:
        new = rewrite_refs(src)
        if new != src:
            path.write_text(new, encoding="utf-8")
            return True
        return False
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
        lines.append(rename_text(line))
    new = rewrite_refs("".join(lines))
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
            changed += rename_file(f, readme=False, prose=not skipped(f, p))
        if p.name in ACCESS_NOTE:
            for rel in NOTE_PAGES:
                if (p / rel).exists():
                    changed += add_note(p / rel, p.name)
    print(f"{changed} files changed")
    if not args or set(args) >= {"zh", "en"}:
        import localize
        print(f"{localize.run()} TokenHub edits applied")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    main(sys.argv[1:] or ["zh", "en", "README.md"])
