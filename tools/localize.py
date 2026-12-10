#!/usr/bin/env python3
"""TokenHub-specific edits on top of the synced docs. Run by tools/rebrand.py.

- Removes pages about services the upstream project runs and TokenHub does not
  (Skills, business contacts, the community server, app-store installs of the
  upstream image, publishing to the upstream plugin repository) and the links
  to them.
- Replaces the upstream one-click setup scripts for Claude Code, Codex and
  Factory Droid with the equivalent manual configuration.
- Drops links to upstream websites, specifications and tools, and describes
  the plugin marketplace without naming the upstream site.
- Renames image files that carry the old name.

Every step checks for its own result first, so running it twice is harmless.
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("zh", "en")

DELETE = (
    "skills",
    "business",
    "support/community-interaction.md",
    "installation/deployment-methods/1panel-installation.md",
    "installation/deployment-methods/bt-docker-installation.md",
    "plugins/publishing.md",
)
DELETED_LINK = re.compile(
    r"\]\((?:\.\./)*(?:skills|business)/|community-interaction\.md|"
    r"1panel-installation\.md|bt-docker-installation\.md"
)

IMAGES = {
    "assets/aionui/newapi_provider.png": "assets/aionui/tokenhub_provider.png",
    "assets/deepchat/7-new-api-manual-guidance.png": "assets/deepchat/7-tokenhub-manual-guidance.png",
    "assets/guide/feature-guide/create-channel-newapi-gateway-channel.png":
        "assets/guide/feature-guide/create-channel-tokenhub-gateway-channel.png",
    "assets/langbot/add_newapi_model.png": "assets/langbot/add_tokenhub_model.png",
    "assets/memoh/switch_to_newapi_provider.png": "assets/memoh/switch_to_tokenhub_provider.png",
}
# Images only the removed pages and sections used.
UNUSED_ASSETS = (
    "assets/1panel",
    "assets/trendshift.svg",
    "assets/claude_code/windows_configure.png",
    "assets/claude_code/macos_configure.png",
    "assets/codex/windows_configure.png",
    "assets/codex/macos_configure.png",
    "assets/factory_droid_cli/factory_cli_setup_windows.png",
    "assets/factory_droid_cli/macos_configure.png",
    "assets/guide/feature-guide/newapi-plugin-marketplace.png",
    "assets/guide/feature-guide/newapi-publish-plugin.png",
)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def write_if_changed(p: Path, old: str, new: str) -> int:
    if new != old:
        p.write_text(new, encoding="utf-8")
        return 1
    return 0


def delete_section(text: str, heading: re.Pattern) -> str:
    """Remove a heading and its body, up to the next heading of the same or a
    higher level."""
    lines = text.splitlines(keepends=True)
    for i, line in enumerate(lines):
        m = re.match(r"^(#{1,6}) ", line)
        if m and heading.search(line):
            level = len(m.group(1))
            j = i + 1
            while j < len(lines):
                n = re.match(r"^(#{1,6}) ", lines[j])
                if n and len(n.group(1)) <= level:
                    break
                j += 1
            return "".join(lines[:i] + lines[j:])
    return text


def delete_between(text: str, start: re.Pattern, stop: re.Pattern, back_to_caption=False) -> str:
    lines = text.splitlines(keepends=True)
    for i, line in enumerate(lines):
        if start.search(line):
            k = i
            if back_to_caption:
                k = i - 1
                while k > 0 and not lines[k].strip():
                    k -= 1
                if not lines[k].lstrip().startswith("- "):
                    k = i
            j = i + 1
            while j < len(lines) and not stop.search(lines[j]):
                j += 1
            return "".join(lines[:k] + lines[j:])
    return text


def drop_empty_headings(text: str) -> str:
    """Remove a heading whose section became empty."""
    lines = text.splitlines(keepends=True)
    out = []
    for i, line in enumerate(lines):
        m = re.match(r"^(#{2,6}) ", line)
        if m:
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            n = re.match(r"^(#{1,6}) ", lines[j]) if j < len(lines) else None
            if j >= len(lines) or (n and len(n.group(1)) <= len(m.group(1))):
                continue
        out.append(line)
    return "".join(out)


def drop_empty_callouts(text: str) -> str:
    """Remove a quote block left with only its [!TYPE] marker and title."""
    lines = text.splitlines(keepends=True)
    out, i = [], 0
    while i < len(lines):
        if lines[i].startswith(">"):
            j = i
            while j < len(lines) and lines[j].startswith(">"):
                j += 1
            body = [l[1:].strip() for l in lines[i:j]]
            rest = body[1:]
            # The first bold line after the marker is the title, not content.
            if rest and re.fullmatch(r"\*\*[^*]+\*\*", rest[0]):
                rest = rest[1:]
            if body and re.fullmatch(r"\[!\w+\]", body[0]) and not any(rest):
                i = j
                continue
            out.extend(lines[i:j])
            i = j
        else:
            out.append(lines[i])
            i += 1
    return "".join(out)


# ---- manual configuration in place of the upstream one-click scripts ---------

def setup_block(tool: str, platform: str, lang: str) -> str:
    zh = lang == "zh"
    if tool == "claude":
        if platform == "windows":
            title = "**设置环境变量 (Windows 系统)**" if zh else "**Set environment variables (Windows)**"
            intro = ("在 PowerShell 中运行以下命令，把地址和令牌换成你自己的 TokenHub 站点地址和 API 令牌，然后重新打开终端："
                     if zh else "Run these commands in PowerShell with your own TokenHub address and API token, then reopen the terminal:")
            code = ['```powershell', 'setx ANTHROPIC_BASE_URL "https://<your-tokenhub-domain>"',
                    'setx ANTHROPIC_AUTH_TOKEN "sk-xxx"', '```']
            tail = []
        else:
            rc = "~/.zshrc" if platform == "macos" else "~/.bashrc"
            other = "~/.bashrc" if platform == "macos" else "~/.zshrc"
            title = "**设置 Claude Code 环境变量**" if zh else "**Set the Claude Code environment variables**"
            intro = ("运行以下命令，把地址和令牌换成你自己的 TokenHub 站点地址和 API 令牌："
                     if zh else "Run these commands with your own TokenHub address and API token:")
            code = ['```bash', f"echo 'export ANTHROPIC_BASE_URL=\"https://<your-tokenhub-domain>\"' >> {rc}",
                    f"echo 'export ANTHROPIC_AUTH_TOKEN=\"sk-xxx\"' >> {rc}", f"source {rc}", '```']
            tail = [f"使用其他 shell 时，把 `{rc}` 换成对应的配置文件（如 `{other}`）。" if zh
                    else f"If you use another shell, write to its profile instead (for example `{other}`)."]
    elif tool == "codex":
        d = r"%USERPROFILE%\.codex" if platform == "windows" else "~/.codex"
        title = "**修改 Codex CLI 配置文件**" if zh else "**Edit the Codex CLI configuration**"
        intro = (f"在 `{d}` 目录下创建或修改 `config.toml`，把地址换成你自己的 TokenHub 站点地址："
                 if zh else f"Create or edit `config.toml` in `{d}` with your own TokenHub address:")
        code = ['```toml', 'model = "gpt-5-codex"', 'model_provider = "tokenhub"',
                'model_reasoning_effort = "medium"', 'disable_response_storage = true', '',
                '[model_providers.tokenhub]', 'name = "TokenHub"',
                'base_url = "https://<your-tokenhub-domain>/v1"', 'wire_api = "responses"', '```']
        tail = [("再在同一目录创建 `auth.json`，填入你的 API 令牌：" if zh
                 else "Then create `auth.json` in the same directory with your API token:"),
                '', '```json', '{', '  "OPENAI_API_KEY": "sk-xxx"', '}', '```']
    else:  # factory
        d = r"%USERPROFILE%\.factory" if platform == "windows" else "~/.factory"
        title = "**修改配置文件**" if zh else "**Edit the configuration file**"
        intro = (f"在 `{d}` 目录下创建或修改 `config.json`，把地址和令牌换成你自己的 TokenHub 站点地址和 API 令牌；`custom_models` 中可以按同样格式添加更多模型："
                 if zh else f"Create or edit `config.json` in `{d}` with your own TokenHub address and API token; add more models to `custom_models` in the same format:")
        code = ['```json', '{', '  "custom_models": [', '    {',
                '      "model_display_name": "GPT-5 [TokenHub]",', '      "model": "gpt-5",',
                '      "base_url": "https://<your-tokenhub-domain>/v1",', '      "api_key": "sk-xxx",',
                '      "provider": "openai",', '      "max_tokens": 128000', '    }', '  ]', '}', '```']
        tail = []
    body = ["[!NOTE]", title, "", intro, ""] + code + ([""] + tail if tail else [])
    return "".join(("> " + l).rstrip() + "\n" for l in body)


HELPER = re.compile(r"new-api-docs/refs/heads/main/helper/(claude|codex|factory)-cli-setup\.(ps1|sh)")


def replace_helpers(text: str, lang: str) -> str:
    lines = text.splitlines(keepends=True)
    out_changed = True
    while out_changed:
        out_changed = False
        for i, line in enumerate(lines):
            m = HELPER.search(line)
            if not m:
                continue
            tool, ext = m.group(1), m.group(2)
            if ext == "ps1":
                platform = "windows"
            else:
                platform = "macos"
                for back in range(i, -1, -1):
                    h = re.match(r"^###\s+(.*)", lines[back])
                    if h:
                        platform = "linux" if "linux" in h.group(1).lower() else "macos"
                        break
            if line.startswith(">"):
                a = i
                while a > 0 and lines[a - 1].startswith(">"):
                    a -= 1
                b = i
                while b + 1 < len(lines) and lines[b + 1].startswith(">"):
                    b += 1
            else:
                # Fenced block outside a quote, possibly after a NOTE quote.
                a = i
                while a > 0 and not lines[a - 1].lstrip().startswith("```"):
                    a -= 1
                a -= 1
                b = i
                while b + 1 < len(lines) and not lines[b + 1].lstrip().startswith("```"):
                    b += 1
                b += 1
                k = a - 1
                while k >= 0 and not lines[k].strip():
                    k -= 1
                if k >= 0 and lines[k].startswith(">"):
                    while k > 0 and lines[k - 1].startswith(">"):
                        k -= 1
                    a = k
            lines[a:b + 1] = [setup_block(tool, platform, lang)]
            out_changed = True
            break
    return "".join(lines)


# ---- per-language text edits -------------------------------------------------

SUBS = {
    "zh": [
        (r"准备发布时，按\[发布规范\]\(publishing\.md\)添加版本、日志并生成索引。", ""),
        (r"，发布时的计费迁移说明要求见\[发布规范\]\(publishing\.md\)", ""),
        (r"，发布检查见\[发布规范\]\(publishing\.md\)", ""),
        (r"或了解\[商务合作\]\(business/README\.md\)", ""),
        (r"TokenHub 官网（`www\.newapi\.ai`）", "官方插件市场"),
        (r"并给出 `https://www\.newapi\.ai/api/v1/community/index\.json`", "并给出社区源地址"),
        (r"地址在 `www\.newapi\.ai` 上的来源可选「主站（`www\.newapi\.ai`）」或「备用站（`www\.newapi\.pro`）」",
         "官方插件市场上的来源可选「主站」或「备用站」"),
        (r"newapi\.ai 无响应时改发备用站 `www\.newapi\.pro`", "主站无响应时改发备用站"),
        (r"Official：`https://www\.newapi\.ai/api/v1/plugins/index\.json`<br/>GitHub：`https://raw\.githubusercontent\.com/QuantumNous/new-api-plugins/main/index\.json`<br/>Community：`https://www\.newapi\.ai/api/v1/community/index\.json`",
         "Official：官方插件市场<br/>GitHub：GitHub 上的官方插件索引<br/>Community：官方插件市场的社区源"),
        (r"(?<![\w./])newapi\.ai(?![\w/])", "官方插件市场"),
        (r"以\[类型声明\]\([^)]*new-api-plugins[^)]*\)和 \[JSON Schema\]\([^)]*new-api-plugins[^)]*\)", "以类型声明和 JSON Schema"),
    ],
    "en": [
        (r" When preparing for release, [^.]*\]\(publishing\.md\)[^.]*\.", ""),
        (r"; for billing migration requirements during publishing, see \[[^\]]*\]\(publishing\.md\)", ""),
        (r"; for release checks, see \[[^\]]*\]\(publishing\.md\)", ""),
        (r"Official `https://www\.newapi\.ai/api/v1/plugins/index\.json`<br/>GitHub `https://raw\.githubusercontent\.com/QuantumNous/new-api-plugins/main/index\.json`<br/>Community `https://www\.newapi\.ai/api/v1/community/index\.json`",
         "Official: the official plugin marketplace<br/>GitHub: the official plugin index on GitHub<br/>Community: the marketplace's Community source"),
        (r"the official TokenHub website \(`www\.newapi\.ai`\)", "the official plugin marketplace"),
        (r"followed by `https://www\.newapi\.ai/api/v1/community/index\.json`", "followed by the Community source URL"),
        (r"For sources hosted on `www\.newapi\.ai`, choose “Primary Site \(`www\.newapi\.ai`\)” or “Backup Site \(`www\.newapi\.pro`\)\.”",
         "For sources on the official plugin marketplace, choose “Primary Site” or “Backup Site.”"),
        (r"If newapi\.ai does not respond, the server tries `www\.newapi\.pro`", "If the primary site does not respond, the server tries the backup site"),
        (r"to newapi\.ai", "to the official plugin marketplace"),
        (r"[Ss]ent to newapi\.ai", "Sent to the official plugin marketplace"),
        (r"The \[type declarations\]\([^)]*new-api-plugins[^)]*\) and \[JSON Schema\]\([^)]*new-api-plugins[^)]*\)",
         "The type declarations and JSON Schema"),
    ],
}

COMMON_SUBS = [
    # Links into the upstream plugin specification: keep the text, drop the link.
    (r"\[([^\]]+)\]\(https://github\.com/QuantumNous/new-api-plugins[^)]*\)", r"\1"),
    (r"\bnew_api_cluster\b", "tokenhub_cluster"),
    (r"switch-to-newapi-provider", "switch-to-tokenhub-provider"),
]

# Paragraph lines that only point at upstream sites, tools or specifications,
# and screenshots of the removed one-click scripts.
DROP_LINE = re.compile(
    r"assets/(?:claude_code|codex|factory_droid_cli)/(?:windows_configure|macos_configure|factory_cli_setup_windows)\.png|"
    r"www\.newapi\.(?:ai|pro)/(?:zh/|en/)?(?:ai-gateway)?\)|www\.newapi\.(?:ai|pro)/\)|apifox\.newapi\.ai|"
    r"new-api-key-tool|docs\.newapi\.ai/|support@quantumnous\.com|"
    r"^\s*-\s*\[[^\]]*\]\(https://github\.com/QuantumNous/new-api-plugins"
)

SECTIONS = {
    "zh": {
        "plugins/installation.md": [r"^## 从文档站复制官网安装地址"],
        "plugins/faq.md": [r"^## 文档站市场加载失败"],
        "plugins/README.md": [r"^## 规范与源码"],
    },
    "en": {
        "plugins/installation.md": [r"^## Copy Official Installation URL"],
        "plugins/faq.md": [r"^## What if the documentation site marketplace"],
        "plugins/README.md": [r"^## Specifications & Source Code"],
    },
}

MANUAL_IMPORT = {
    "zh": "除市场安装外，也可以在「上传插件」中选择本地 `.js` 文件、粘贴源码或从 URL 导入。手动导入不等同于根据市场索引进行完整性校验；需要依据索引哈希验证时，使用市场安装流程。\n\n",
    "en": "Besides the marketplace, “Upload Plugin” also accepts a local `.js` file, pasted source code or a URL. A manual import is not checked against the marketplace index; to verify against the index hash, install from the marketplace.\n\n",
}
SOURCES_PARA = {
    "zh": "实例默认提供官方和 GitHub 两个源。市场源必须指向符合索引 v1 格式的 `index.json`，而不是网站 HTML 页面。\n\n",
    "en": "The instance provides an official source and a GitHub source by default. A market source must point to an `index.json` in the index v1 format, not to a website HTML page.\n\n",
}


def edit_plugins_installation(text: str, lang: str) -> str:
    # Keep the manual-import note from the removed section.
    if MANUAL_IMPORT[lang] not in text:
        anchor = "## 管理市场源" if lang == "zh" else "## Manage Market Sources"
        text = text.replace(anchor, MANUAL_IMPORT[lang] + anchor, 1)
    # Sources: keep the rule, drop the upstream addresses.
    start = re.compile(r"^(实例默认提供|The instance (?:defaults|provides))")
    stop = re.compile(r"^(新增第三方源|When adding (?:a )?third-party)")
    lines = text.splitlines(keepends=True)
    for i, line in enumerate(lines):
        if start.match(line):
            j = i + 1
            while j < len(lines) and not stop.match(lines[j]):
                j += 1
            if j < len(lines):
                lines[i:j] = [SOURCES_PARA[lang]]
            break
    return "".join(lines)


def run() -> int:
    changed = 0
    for lang in LANGS:
        base = ROOT / lang
        for rel in DELETE:
            p = base / rel
            if p.is_dir():
                shutil.rmtree(p)
                changed += 1
            elif p.exists():
                p.unlink()
                changed += 1
    for rel in UNUSED_ASSETS:
        p = ROOT / rel
        if p.is_dir():
            shutil.rmtree(p)
            changed += 1
        elif p.exists():
            p.unlink()
            changed += 1
    for old, new in IMAGES.items():
        if (ROOT / old).exists() and not (ROOT / new).exists():
            (ROOT / old).rename(ROOT / new)
            changed += 1

    for lang in LANGS:
        base = ROOT / lang
        sections = {base / k: [re.compile(h) for h in v] for k, v in SECTIONS[lang].items()}
        for f in sorted(base.rglob("*.md")):
            src = read(f)
            text = src
            for h in sections.get(f, []):
                text = delete_section(text, h)
            if f == base / "plugins/installation.md":
                text = edit_plugins_installation(text, lang)
            if f.name == "project-introduction.md":
                # Upstream popularity badge
                text = re.sub(r'<div className="my-8 text-center">.*?</div>\n', "", text, flags=re.S)
            if f.name in ("task-plugins.md",):
                text = delete_between(text, re.compile(r"newapi-plugin-marketplace\.png"),
                                      re.compile(r"^### "), back_to_caption=True)
            text = replace_helpers(text, lang)
            # Drop lines before rewriting, so the patterns still see the
            # original addresses.
            text = "".join(
                l for l in text.splitlines(keepends=True)
                if not DROP_LINE.search(l)
                and not (DELETED_LINK.search(l) and re.match(r"^\s*(?:>\s*)?(?:[-*]|\d+\.)\s", l))
                and not re.match(r"^(任务插件扩展的是网关本身|Task plugins extend the gateway itself)", l)
            )
            for pat, repl in SUBS[lang] + COMMON_SUBS:
                text = re.sub(pat, repl, text)
            for old, new in IMAGES.items():
                text = text.replace(Path(old).name, Path(new).name)
            if text != src:
                text = drop_empty_headings(drop_empty_callouts(text))
                text = re.sub(r"\n{3,}", "\n\n", text)
            changed += write_if_changed(f, src, text)
    return changed


if __name__ == "__main__":
    print(f"{run()} changes")
