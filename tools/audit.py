"""Report leftover MDX markup and links that do not resolve inside this repo."""
import collections, glob, os, re, urllib.parse
files = glob.glob('zh/**/*.md', recursive=True) + glob.glob('en/**/*.md', recursive=True)
left = collections.Counter(); ex = {}
bad = []; ok = ext = 0
for f in files:
    text = open(f, encoding='utf8').read()
    fence = False
    for ln in text.split('\n'):
        s = re.sub(r'^(>\s?)+', '', ln).lstrip()
        if re.match(r'(```|~~~)', s): fence = not fence; continue
        if fence: continue
        s = re.sub(r'`[^`]*`', '', s)
        for m in re.finditer(r'</?([A-Z][A-Za-z]*)\b|^import |\{/\*|\x00|\x01', s):
            k = m.group(0); left[k] += 1; ex.setdefault(k, (f, ln.strip()[:100]))
    for m in re.finditer(r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"', text):
        u = m.group(1) or m.group(2)
        if re.match(r'(https?:|mailto:|#)', u):
            ext += 'docs.newapi.ai' in u; continue
        p = os.path.normpath(os.path.join(os.path.dirname(f), urllib.parse.unquote(u.split('#')[0])))
        if os.path.exists(p): ok += 1
        else: bad.append((f, u))
print('pages', len(files))
print('leftover markup:', dict(left.most_common(15)))
for k in list(left)[:15]: print('  ', repr(k), ex[k])
print('links ok', ok, 'fallback to docs.newapi.ai', ext, 'broken', len(bad))
for f, u in bad[:15]: print('  ', f, u)
