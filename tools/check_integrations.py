"""Check the app pages against TokenHub's integration templates.

tools/integration-templates.json is exported from the TokenHub repo:

    cd <tokenhub>/web && bun run --silent integrations:export > <docs>/tools/integration-templates.json

For every template and language this checks that the page exists, that the
anchor a home-page chip links to exists, and that the page gives the address
in the form the template says (site root, /v1, or the full
/v1/chat/completions endpoint).
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = 'https://<your-tokenhub-domain>'
FORMS = {
    'root': re.compile(re.escape(HOST) + r'(?!/v1)'),
    'v1': re.compile(re.escape(HOST + '/v1') + r'(?!/chat/completions)'),
    'chat-completions': re.compile(re.escape(HOST + '/v1/chat/completions')),
}


def main():
    with open(os.path.join(ROOT, 'tools', 'integration-templates.json'), encoding='utf8') as f:
        templates = json.load(f)
    problems = []
    for t in templates:
        page, _, anchor = t['docPath'].partition('#')
        for lang in ('zh', 'en'):
            path = os.path.join(ROOT, lang, page + '.md')
            where = f"{t['id']} ({lang}/{page}.md)"
            if not os.path.exists(path):
                problems.append(f'{where}: page missing')
                continue
            with open(path, encoding='utf8') as f:
                text = f.read()
            if anchor and '{#' + anchor + '}' not in text:
                problems.append(f'{where}: heading anchor {{#{anchor}}} missing')
            if not FORMS[t['baseUrl']].search(text):
                problems.append(f"{where}: no address in the '{t['baseUrl']}' form")
    for p in problems:
        print(p)
    print(f'{len(templates)} templates checked, {len(problems)} problems')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
