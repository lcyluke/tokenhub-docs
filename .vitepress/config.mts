import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs'
import { dirname, join, posix, relative, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig, type DefaultTheme } from 'vitepress'

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..')

// GitHub Pages serves the project site under /tokenhub-docs/. Set DOCS_BASE=/
// when the site moves to its own domain.
const BASE = process.env.DOCS_BASE || '/tokenhub-docs/'

// Top-level sections in reading order, per language.
const SECTIONS = ['guide', 'installation', 'api', 'apps', 'skills', 'plugins', 'support', 'business', 'legal']

// ---- sidebar, generated from the folders -------------------------------------

function pageTitle(file: string): string {
  const text = readFileSync(file, 'utf8')
  const fm = text.match(/^---\n[\s\S]*?\ntitle:\s*["']?(.+?)["']?\n[\s\S]*?---/)
  if (fm) return fm[1]
  const h1 = text.match(/^#\s+(.+)$/m)
  if (h1) return h1[1].replace(/[`*_]/g, '').trim()
  return posix.basename(file, '.md')
}

// Order children the way the folder's README links to them; the rest follow
// alphabetically.
function linkOrder(dir: string): string[] {
  const readme = join(dir, 'README.md')
  if (!existsSync(readme)) return []
  const order: string[] = []
  for (const m of readFileSync(readme, 'utf8').matchAll(/\]\(\.?\/?([^)#\s]+?)\/?(?:\.md)?(?:#[^)]*)?\)/g)) {
    const name = m[1].split('/')[0]
    if (name && !name.startsWith('.') && !order.includes(name)) order.push(name)
  }
  return order
}

function urlOf(file: string): string {
  const rel = relative(ROOT, file).split('\\').join('/')
  return '/' + rel.replace(/(^|\/)README\.md$/, '$1').replace(/\.md$/, '')
}

function folderItems(dir: string): DefaultTheme.SidebarItem[] {
  const entries = readdirSync(dir).filter((n) => !n.startsWith('.') && n !== 'README.md')
  const order = linkOrder(dir)
  const rank = (n: string) => {
    const i = order.indexOf(n.replace(/\.md$/, ''))
    return i < 0 ? order.length : i
  }
  entries.sort((a, b) => rank(a) - rank(b) || a.localeCompare(b))
  const items: DefaultTheme.SidebarItem[] = []
  for (const name of entries) {
    const path = join(dir, name)
    if (statSync(path).isDirectory()) {
      const readme = join(path, 'README.md')
      const children = folderItems(path)
      if (!children.length && !existsSync(readme)) continue
      items.push({
        text: existsSync(readme) ? pageTitle(readme) : name,
        link: existsSync(readme) ? urlOf(readme) : undefined,
        items: children,
        collapsed: true,
      })
    } else if (name.endsWith('.md')) {
      items.push({ text: pageTitle(path), link: urlOf(path) })
    }
  }
  return items
}

// One sidebar per section, so a page carries only its own section's links.
function sectionsOf(lang: 'zh' | 'en') {
  return SECTIONS.filter((s) => existsSync(join(ROOT, lang, s))).map((s) => {
    const dir = join(ROOT, lang, s)
    const readme = join(dir, 'README.md')
    return { key: `/${lang}/${s}/`, dir, readme: existsSync(readme) ? readme : null }
  })
}

function sidebars(): DefaultTheme.SidebarMulti {
  const out: DefaultTheme.SidebarMulti = {}
  for (const lang of ['zh', 'en'] as const) {
    const all = sectionsOf(lang)
    for (const s of all) {
      out[s.key] = [
        {
          text: s.readme ? pageTitle(s.readme) : s.key,
          link: s.readme ? urlOf(s.readme) : undefined,
          items: folderItems(s.dir),
        },
      ]
    }
    // The language home lists the sections.
    out[`/${lang}/`] = all.map((s) => ({ text: s.readme ? pageTitle(s.readme) : s.key, link: s.key }))
  }
  return out
}

function navFor(lang: 'zh' | 'en'): DefaultTheme.NavItemWithLink[] {
  const home = { text: lang === 'zh' ? '文档首页' : 'Docs home', link: `/${lang}/` }
  const faq = { text: lang === 'zh' ? '使用 FAQ' : 'Usage FAQ', link: `/${lang}/support/usage-faq` }
  return [home, faq, ...sectionsOf(lang).map((s) => ({ text: s.readme ? pageTitle(s.readme) : s.key, link: s.key }))]
}

// ---- markdown adjustments ----------------------------------------------------

// Pages are plain GitHub Markdown, not Vue templates. Placeholders such as
// <your-key> are rendered as text rather than parsed as unknown elements, and
// {{ ... }} in prose is kept literal instead of becoming a Vue interpolation.
const HTML_TAGS = new Set(
  ('a abbr b blockquote br code dd del details div dl dt em h1 h2 h3 h4 h5 h6 hr i img ins kbd li ' +
    'mark ol p picture pre q s small source span strong sub summary sup table tbody td tfoot th thead ' +
    'tr u ul video audio iframe figure figcaption center font section article nav header footer').split(' ')
)

function markdownPlugin(md: any) {
  const isKnownTag = (html: string) => {
    if (/^<!--/.test(html.trim())) return true
    const m = html.trim().match(/^<\/?([A-Za-z][\w-]*)/)
    return !m || HTML_TAGS.has(m[1].toLowerCase())
  }
  // Leftover JSX from the original docs site: className and {...} attributes.
  const dejsx = (html: string) =>
    html
      .replace(/\s[\w-]+=\{\{[\s\S]*?\}\}/g, '')
      .replace(/\s[\w-]+=\{[^}]*\}/g, '')
      .replace(/\bclassName=/g, 'class=')
      // Placeholders like <TOKEN> inside a raw HTML block.
      .replace(/<(\/?)([A-Za-z][\w-]*)/g, (m, slash, tag) =>
        HTML_TAGS.has(tag.toLowerCase()) ? m : `&lt;${slash}${tag}`
      )
  // GitHub opens a folder link without a trailing slash; the site needs one to
  // reach the folder's README.
  const fixFolderLink = (tok: any, env: any) => {
    const href: string | null = tok.attrGet('href')
    if (!href || /^[a-z]+:|^#|^\//i.test(href) || !env?.path) return
    const [path, hash] = href.split('#')
    // A README is served as the folder's index page, so link to the folder.
    if (/(^|\/)README\.md$/i.test(path)) {
      tok.attrSet('href', (path.replace(/README\.md$/i, '') || './') + (hash ? '#' + hash : ''))
      return
    }
    if (!path || path.endsWith('/') || /\.[a-z0-9]+$/i.test(path)) return
    const target = resolve(dirname(env.path), decodeURI(path))
    if (existsSync(join(target, 'README.md'))) tok.attrSet('href', path + '/' + (hash ? '#' + hash : ''))
  }
  md.core.ruler.push('tokenhub_unknown_html', (state: any) => {
    for (const tok of state.tokens) {
      if (tok.type === 'inline' && tok.children) {
        for (const child of tok.children) if (child.type === 'link_open') fixFolderLink(child, state.env)
      }
      if (tok.type === 'html_block') {
        if (isKnownTag(tok.content)) tok.content = dejsx(tok.content)
        else tok.type = 'text'
      }
      if (tok.type === 'inline' && tok.children) {
        for (const child of tok.children) {
          if (child.type !== 'html_inline') continue
          if (isKnownTag(child.content)) child.content = dejsx(child.content)
          else child.type = 'text'
        }
      }
    }
  })
  // An entity is not read as a Vue interpolation delimiter but still shows "{{".
  for (const rule of ['text', 'code_inline']) {
    const orig = md.renderer.rules[rule]
    md.renderer.rules[rule] = (tokens: any, idx: number, options: any, env: any, self: any) =>
      orig(tokens, idx, options, env, self).replace(/\{\{/g, '&#123;&#123;')
  }
}

// ---- search ------------------------------------------------------------------

// Split Chinese text into words so that searching for a term finds it inside a
// sentence. The function is serialised into the client bundle, so it must be
// self-contained.
function tokenize(text: string): string[] {
  const out: string[] = []
  const seg =
    typeof Intl !== 'undefined' && (Intl as any).Segmenter
      ? new (Intl as any).Segmenter('zh', { granularity: 'word' })
      : null
  for (const part of text.split(/[\s\p{P}\p{S}]+/u)) {
    if (!part) continue
    if (seg && /[\u3400-\u9fff]/.test(part)) {
      for (const s of seg.segment(part)) if (s.isWordLike) out.push(s.segment)
    } else {
      out.push(part)
    }
  }
  return out
}

export default defineConfig({
  base: BASE,
  title: 'TokenHub 文档',
  description: 'TokenHub 使用指南、部署安装与 API 参考 / TokenHub documentation',
  lang: 'zh-CN',
  lastUpdated: true,
  cleanUrls: false,
  srcExclude: ['README.md', 'assets/**', 'public/**', 'tools/**', 'openapi/**', 'node_modules/**'],
  rewrites: (page: string) => page.replace(/(^|\/)README\.md$/, '$1index.md'),
  ignoreDeadLinks: [/^https?:\/\/localhost/, /^https?:\/\/127\.0\.0\.1/],
  // Tab icon: the T-node mark simplified for 16-32 px (the header keeps the
  // full logo); ?v= drops an icon cached from an earlier version.
  head: [
    ['link', { rel: 'icon', href: `${BASE}favicon.ico?v=3`, sizes: '16x16 32x32 48x48' }],
    ['link', { rel: 'icon', type: 'image/svg+xml', href: `${BASE}favicon.svg?v=3` }],
  ],
  markdown: {
    config: markdownPlugin,
  },
  themeConfig: {
    logo: '/tokenhub-logo.svg',
    siteTitle: 'TokenHub',
    nav: [
      { text: '中文文档', activeMatch: '^/zh/', items: navFor('zh') },
      { text: 'English', activeMatch: '^/en/', items: navFor('en') },
    ],
    sidebar: sidebars(),
    outline: { level: [2, 3], label: '本页内容' },
    search: {
      provider: 'local',
      options: {
        miniSearch: {
          options: { tokenize },
          searchOptions: { tokenize, combineWith: 'AND' },
        },
      },
    },
    socialLinks: [{ icon: 'github', link: 'https://github.com/lcyluke/tokenhub-docs' }],
    editLink: {
      pattern: ({ filePath }) => {
        // filePath is the rewritten path; map index.md back to README.md.
        const src = filePath.replace(/(^|\/)index\.md$/, '$1README.md')
        return `https://github.com/lcyluke/tokenhub-docs/edit/main/${src === 'README.md' ? 'index.md' : src}`
      },
      text: '在 GitHub 上编辑此页 / Edit on GitHub',
    },
    docFooter: { prev: '上一页', next: '下一页' },
    lastUpdated: { text: '最后更新' },
  },
})
