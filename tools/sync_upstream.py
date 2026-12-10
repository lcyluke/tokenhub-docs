#!/usr/bin/env python3
"""Copy the New API documentation into this repo as GitHub-readable Markdown.

Source: https://github.com/QuantumNous/new-api-docs-v1 (content/docs and
public/assets are CC0 1.0; trademarks and logos are excluded and not copied).

The text of every page is copied unchanged. Only the Fumadocs/MDX markup that
GitHub cannot render is rewritten:

  <Callout type=.. title=..>     -> GitHub alert (> [!NOTE] / [!TIP] / [!WARNING] / [!CAUTION])
  <Accordion title=..>           -> <details><summary>..</summary>
  <Cards>/<Card .. />            -> bulleted link list
  <Steps>/<Step>, <Accordions>   -> removed wrappers (content kept)
  <APIPage .. />                 -> method + path, linked to the copied OpenAPI file
  <CommunityQuiz/>, <OfficialPluginLinks/> -> link to the same page on docs.newapi.ai
  /zh/docs/.. links, /assets/..  -> relative links inside this repo
  index.mdx                      -> README.md (GitHub shows it when browsing a folder)

Usage: python3 tools/sync_upstream.py <path to new-api-docs-v1 checkout> [locales...]
"""

import json
import os
import re
import shutil
import sys
import urllib.parse

UPSTREAM_SITE = 'https://docs.newapi.ai'
EXCLUDED_ASSETS = {
    'logo.png', 'newapi.png', 'newapi.svg', 'icon-192.png',
    'apple-touch-icon.png', 'badge.svg', 'partner',
}
ALERT_TYPES = {
    'info': 'NOTE', 'note': 'NOTE', 'tip': 'TIP', 'success': 'TIP', 'idea': 'TIP',
    'warn': 'WARNING', 'warning': 'WARNING', 'error': 'CAUTION', 'danger': 'CAUTION',
}

FENCE_RE = re.compile(r'^([ \t]*)(`{3,}|~{3,})')
ATTR_RE = re.compile(r'(\w+)=(?:"((?:[^"\\]|\\.)*)"|\'((?:[^\'\\]|\\.)*)\'|\{"((?:[^"\\]|\\.)*)"\})')


def attrs(text):
    out = {}
    for m in ATTR_RE.finditer(text):
        out[m.group(1)] = next(g for g in m.groups()[1:] if g is not None)
    return out


def split_frontmatter(text):
    if not text.startswith('---\n'):
        return {}, text
    end = text.index('\n---', 4)
    head, body = text[4:end], text[end + 4:]
    meta = {}
    for key in ('title', 'description'):
        m = re.search(rf'^{key}:\s*(.*)$', head, re.M)
        if m:
            meta[key] = m.group(1).strip().strip('"\'')
    return meta, body.lstrip('\n')


class Page:
    def __init__(self, root_out, locale, src_rel, src_root):
        self.root_out = root_out
        self.locale = locale
        self.src_rel = src_rel  # e.g. guide/wiki/x.mdx
        self.src_root = src_root  # content/docs
        name = os.path.basename(src_rel)
        out_name = 'README.md' if name == 'index.mdx' else name[:-4] + '.md'
        self.out_rel = os.path.join(locale, os.path.dirname(src_rel), out_name)
        self.code = []

    # ---- links -----------------------------------------------------------
    def rel(self, target_out_rel):
        here = os.path.dirname(self.out_rel)
        return os.path.relpath(target_out_rel, here or '.')

    def map_link(self, url):
        if not url.startswith('/'):
            return url
        path, _, anchor = url.partition('#')
        anchor = f'#{anchor}' if anchor else ''
        if path.startswith('/assets/') or path.startswith('/openapi/'):
            return urllib.parse.quote(self.rel(path.lstrip('/'))) + anchor
        parts = [p for p in path.split('/') if p]
        locale = self.locale
        if parts and parts[0] in ('zh', 'en', 'ja'):
            locale = parts.pop(0)
        if parts and parts[0] == 'docs':
            parts.pop(0)
        slug = '/'.join(parts)
        base = os.path.join(self.src_root, locale, slug)
        if os.path.isfile(base + '.mdx'):
            target = os.path.join(locale, slug + '.md')
        elif os.path.isfile(os.path.join(base, 'index.mdx')):
            target = os.path.join(locale, slug, 'README.md')
        else:
            return UPSTREAM_SITE + url
        return urllib.parse.quote(self.rel(target)) + anchor

    # ---- code protection ---------------------------------------------------
    def protect_code(self, body):
        lines, out, i = body.split('\n'), [], 0
        while i < len(lines):
            m = FENCE_RE.match(lines[i])
            if not m:
                out.append(lines[i])
                i += 1
                continue
            indent, fence = m.group(1), m.group(2)
            block = [lines[i]]
            i += 1
            while i < len(lines):
                block.append(lines[i])
                if lines[i].strip().startswith(fence[0] * len(fence)) and lines[i].strip().strip(fence[0]) == '':
                    i += 1
                    break
                i += 1
            dedented = [ln[len(indent):] if ln.startswith(indent) else ln.lstrip() for ln in block]
            self.code.append('\n'.join(dedented))
            out.append(f'{indent}\x00CODE{len(self.code) - 1}\x00')
        text = '\n'.join(out)

        def inline(m):
            self.code.append(m.group(0))
            return f'\x01INL{len(self.code) - 1}\x01'
        return re.sub(r'`[^`\n]+`', inline, text)

    def restore_code(self, text):
        text = re.sub(r'\x01INL(\d+)\x01', lambda m: self.code[int(m.group(1))], text)

        def block(m):
            prefix = m.group(1)
            return '\n'.join((prefix + ln) if ln else prefix.rstrip() for ln in self.code[int(m.group(2))].split('\n'))
        return re.sub(r'^(.*?)\x00CODE(\d+)\x00', block, text, flags=re.M)

    # ---- components --------------------------------------------------------
    def card(self, m):
        a = attrs(m.group(1))
        title, href, desc = a.get('title', ''), a.get('href'), a.get('description', '')
        children = (m.group(2) if m.re.groups > 1 else '').strip()
        label = f'[**{title}**]({self.map_link(href)})' if href else f'**{title}**'
        text = desc or children
        return f'- {label}' + (f' — {text}' if text else '')

    def callout(self, m):
        a = attrs(m.group(1))
        kind = ALERT_TYPES.get(a.get('type', 'info'), 'NOTE')
        inner = dedent(m.group(2).strip('\n'))
        lines = [f'> [!{kind}]']
        if a.get('title'):
            lines.append(f'> **{a["title"]}**')
            lines.append('>')
        lines += [f'> {ln}' if ln.strip() else '>' for ln in inner.split('\n')]
        return '\n\n' + '\n'.join(lines) + '\n\n'

    def api_page(self, m):
        a = attrs(m.group(0))
        doc = a.get('document', '')
        ops = re.search(r'operations=\{(\[.*?\])\}', m.group(0), re.S)
        lines = []
        for op in json.loads(ops.group(1)) if ops else []:
            lines.append(f'`{op["method"].upper()} {op["path"]}`')
        link = f'[OpenAPI]({self.map_link("/" + doc)})' if doc else ''
        return '**API:** ' + ', '.join(lines) + (f' — {link}' if link else '')

    def upstream_page_link(self, label):
        slug = self.src_rel[:-4]
        if slug.endswith('index'):
            slug = slug[:-5].rstrip('/')
        return f'[{label}]({UPSTREAM_SITE}/{self.locale}/docs/{slug})'

    def convert(self, raw):
        meta, body = split_frontmatter(raw.lstrip('\ufeff'))
        body = self.protect_code(body)
        body = re.sub(r'^import\s[\s\S]*?from\s+[\'"][^\'"]+[\'"];?[ \t]*$', '', body, flags=re.M)
        body = re.sub(r'\{/\*[\s\S]*?\*/\}', '', body)
        body = re.sub(r'\s*icon=\{<[A-Za-z0-9]+\s*/>\}', '', body)
        body = re.sub(r'<APIPage\b[\s\S]*?/>', self.api_page, body)
        excluded = '|'.join(re.escape(n) for n in EXCLUDED_ASSETS)
        body = re.sub(rf'<img\b[^>]*src="/assets/({excluded})[^"]*"[^>]*/?>', '', body)
        live = 'Interactive content — open it on the original site' if self.locale == 'en' else '交互内容，请在原文档站查看'
        body = re.sub(r'<(CommunityQuiz|OfficialPluginLinks)\b[^>]*/>', lambda m: self.upstream_page_link(live), body)
        body = re.sub(r'<Card\b([^>]*?)/>', self.card, body)
        body = re.sub(r'<Card\b([^>]*?)>([\s\S]*?)</Card>', self.card, body)
        body = re.sub(r'^[ \t]*</?(Cards|Steps|Step|Accordions)\b[^>]*>[ \t]*$', '', body, flags=re.M)
        body = re.sub(r'</?(Cards|Steps|Step|Accordions)\b[^>]*>', '', body)
        body = re.sub(
            r'<Accordion\b([^>]*)>',
            lambda m: f'\n<details>\n<summary>{attrs(m.group(1)).get("title", "")}</summary>\n\n',
            body)
        body = re.sub(r'</Accordion>', '\n\n</details>\n', body)
        callout = re.compile(r'<Callout\b([^>]*)>((?:(?!<Callout\b)[\s\S])*?)</Callout>')
        while callout.search(body):
            body = callout.sub(self.callout, body)
        body = re.sub(r'\]\((/[^)\s]+)\)', lambda m: '](' + self.map_link(m.group(1)) + ')', body)
        body = re.sub(r'(src|href)="(/[^"]+)"', lambda m: f'{m.group(1)}="{self.map_link(m.group(2))}"', body)
        body = self.restore_code(body)
        body = re.sub(r'\n{3,}', '\n\n', body).strip() + '\n'

        head = []
        if meta.get('title') and not re.match(r'#\s', body):
            head.append(f'# {meta["title"]}')
        if meta.get('description'):
            head.append(f'> {meta["description"]}')
        return ('\n\n'.join(head) + '\n\n' if head else '') + body


def dedent(text):
    lines = text.split('\n')
    widths = [len(ln) - len(ln.lstrip()) for ln in lines if ln.strip()]
    cut = min(widths) if widths else 0
    return '\n'.join(ln[cut:] for ln in lines)


def page_title(path):
    with open(path, encoding='utf8') as f:
        meta, _ = split_frontmatter(f.read().lstrip('\ufeff'))
    return meta.get('title', ''), meta.get('description', '')


def read_meta(folder):
    path = os.path.join(folder, 'meta.json')
    if not os.path.isfile(path):
        return {}
    with open(path, encoding='utf8') as f:
        return json.load(f)


def entry(docs, locale, folder_rel, name):
    """(title, out path relative to the locale root, description) for one sidebar entry."""
    rel = os.path.normpath(os.path.join(folder_rel, name))
    base = os.path.join(docs, locale, rel)
    if os.path.isfile(base + '.mdx'):
        out = 'README.md' if os.path.basename(rel) == 'index' else rel + '.md'
        if os.path.basename(rel) == 'index':
            out = os.path.join(os.path.dirname(rel), 'README.md')
        return (*page_title(base + '.mdx'), out)
    if os.path.isdir(base):
        meta = read_meta(base)
        index = os.path.join(base, 'index.mdx')
        title, desc = page_title(index) if os.path.isfile(index) else ('', '')
        return (meta.get('title') or title or name, desc or meta.get('description', ''), rel + '/')
    return None


def write_folder_readmes(out, docs, locale):
    """Folders with a meta.json but no index page get a README built from the sidebar order."""
    root = os.path.join(docs, locale)
    for dirpath, dirs, files in os.walk(root):
        if 'meta.json' not in files or 'index.mdx' in files or dirpath == root:
            continue
        folder_rel = os.path.relpath(dirpath, root)
        meta = read_meta(dirpath)
        listed = []
        lines = [f'# {meta.get("title", os.path.basename(dirpath))}', '']
        if meta.get('description'):
            lines += [f'> {meta["description"]}', '']
        names = meta.get('pages') or []
        rest = sorted(n[:-4] for n in files if n.endswith('.mdx')) + sorted(dirs)
        for name in names:
            sep = re.fullmatch(r'---(.*)---', name)
            if sep:
                lines += ['', f'## {sep.group(1)}', '']
                continue
            if name in ('...', 'z...a'):
                names_left = [n for n in rest if n not in listed]
                for n in names_left:
                    e = entry(docs, locale, folder_rel, n)
                    if e:
                        lines.append(f'- [{e[0]}]({urllib.parse.quote(os.path.relpath(e[2], folder_rel))})')
                continue
            e = entry(docs, locale, folder_rel, name.lstrip('!'))
            if not e:
                continue
            listed.append(name)
            lines.append(f'- [{e[0]}]({urllib.parse.quote(os.path.relpath(e[2], folder_rel))})' + (f' — {e[1]}' if e[1] else ''))
        dest = os.path.join(out, locale, folder_rel, 'README.md')
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, 'w', encoding='utf8') as f:
            f.write(re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)).strip() + '\n')


def section_index(docs, locale):
    """(title, link, description) for each top-level section, in the upstream sidebar order."""
    root = os.path.join(docs, locale)
    order = read_meta(root).get('pages', [])
    order += sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d)) and d not in order)
    rows = []
    for slug in order:
        e = entry(docs, locale, '.', slug)
        if e:
            rows.append((e[0], f'{locale}/{e[2]}', e[1]))
    return rows


def write_readme(out, docs, commit):
    zh = section_index(docs, 'zh')
    en = section_index(docs, 'en')
    lines = [
        '# TokenHub 文档 / TokenHub Docs',
        '',
        'TokenHub 基于开源项目 [New API](https://github.com/QuantumNous/new-api) 构建，本文档的功能说明、部署方式和 API 参考同样适用于 TokenHub。',
        '',
        'TokenHub is built on the open-source [New API](https://github.com/QuantumNous/new-api) project; this documentation applies to TokenHub as well.',
        '',
        '- 平台 / Platform: https://github.com/lcyluke/tokenhub',
        '- [中文文档](zh/) · [English](en/)',
        '',
        '## 中文',
        '',
    ]
    lines += [f'- [{t}]({l})' + (f' — {d}' if d else '') for t, l, d in zh]
    lines += ['', '## English', '']
    lines += [f'- [{t}]({l})' + (f' — {d}' if d else '') for t, l, d in en]
    lines += [
        '',
        '## 来源与许可 / Source and license',
        '',
        f'内容复制自 [QuantumNous/new-api-docs-v1](https://github.com/QuantumNous/new-api-docs-v1)（commit `{commit[:9]}`），'
        '正文和配图以 CC0 1.0 发布；`openapi/` 下的接口定义按 MIT 许可提供。上游的商标和 Logo 不在授权范围内，未被复制。'
        '页面文字未作改动，只把文档站组件换成了 GitHub 能显示的 Markdown（见 `tools/sync_upstream.py`）。',
        '',
        f'Copied from [QuantumNous/new-api-docs-v1](https://github.com/QuantumNous/new-api-docs-v1) (commit `{commit[:9]}`). '
        'Documentation text and figures are CC0 1.0; the OpenAPI files under `openapi/` are MIT. Upstream trademarks and logos are not included. '
        'Page text is unchanged; only the docs-site components were converted to GitHub Markdown. See [LICENSE](LICENSE).',
        '',
        '重新同步 / Re-sync: `python3 tools/sync_upstream.py <new-api-docs-v1 checkout> zh en`',
        '',
    ]
    with open(os.path.join(out, 'README.md'), 'w', encoding='utf8') as f:
        f.write('\n'.join(lines))


# Locale-relative pages written for TokenHub rather than copied from upstream.
LOCAL_PAGES = (
    'guide/wiki/changelog.md',
    'guide/wiki/project-records/changelog.md',
    'support/usage-faq.md',
    'apps/cursor.md',
    'apps/cline.md',
    'apps/chatbox.md',
    'apps/lobechat.md',
    'apps/immersive-translate.md',
    'apps/obsidian.md',
    'apps/hermes.md',
    'apps/chat-bots.md',
    'apps/api-call.md',
)


def main():
    src = os.path.abspath(sys.argv[1])
    locales = sys.argv[2:] or ['zh', 'en']
    out = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    docs = os.path.join(src, 'content', 'docs')

    # Pages maintained in this repo: keep them across a re-sync.
    kept = {}
    for locale in locales:
        for rel in LOCAL_PAGES:
            path = os.path.join(out, locale, rel)
            if os.path.exists(path):
                with open(path, encoding='utf8') as f:
                    kept[path] = f.read()

    for locale in locales:
        shutil.rmtree(os.path.join(out, locale), ignore_errors=True)
        base = os.path.join(docs, locale)
        for dirpath, _, files in os.walk(base):
            for name in sorted(files):
                if not name.endswith('.mdx'):
                    continue
                rel = os.path.relpath(os.path.join(dirpath, name), base)
                page = Page(out, locale, rel, docs)
                with open(os.path.join(dirpath, name), encoding='utf8') as f:
                    md = page.convert(f.read())
                dest = os.path.join(out, page.out_rel)
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                with open(dest, 'w', encoding='utf8') as f:
                    f.write(md)

    shutil.rmtree(os.path.join(out, 'assets'), ignore_errors=True)
    shutil.copytree(os.path.join(src, 'public', 'assets'), os.path.join(out, 'assets'),
                    ignore=lambda d, names: [n for n in names if d.endswith('public/assets') and n in EXCLUDED_ASSETS])
    shutil.rmtree(os.path.join(out, 'openapi'), ignore_errors=True)
    shutil.copytree(os.path.join(src, 'openapi'), os.path.join(out, 'openapi'))
    commit = os.popen(f'git -C "{src}" rev-parse HEAD').read().strip() or 'unknown'
    for locale in locales:
        write_folder_readmes(out, docs, locale)
    write_readme(out, docs, commit)
    for path, text in kept.items():
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf8') as f:
            f.write(text)


if __name__ == '__main__':
    main()
