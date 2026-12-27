"""Check built routes, page anchors, translations, search entries and math."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import json
import re
import sys

HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)


class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.ids = set()
        self.links = []
        self.equations = 0
        self.feed(file.read_text(encoding='utf8'))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'math':
            self.equations += 1
        for key in ['src', 'href']:
            if attrs.get(key):
                self.links.append(attrs[key])


def check():
    root = Path('public')
    docs = {str(f.relative_to(root)):Page(f) for f in root.rglob('index.html')}
    errors = []
    count = 0
    def verify(path, link):
        nonlocal count
        parsed = urlsplit(urljoin('/'+path, link))
        if parsed.netloc or parsed.scheme:
            return
        count += 1
        dest = unquote(parsed.path).lstrip('/')
        if parsed.path.endswith('/'):
            dest += 'index.html'
        if not (root/dest).is_file():
            errors.append((path,link,'missing file'))
        elif parsed.fragment and dest in docs and unquote(parsed.fragment) not in docs[dest].ids:
            errors.append((path,link,'missing anchor'))
    for path, doc in docs.items():
        for link in doc.links:
            verify(path, link)
    translations = {}
    for lang, prefix in [('en', ''), ('zh', 'zh/')]:
        index = prefix + 'index.json'
        results = json.loads((root / index).read_text())
        actual = {entry['url']: entry['book'] for entry in results}
        expected = {}
        for entry in results:
            verify(index, entry['url'])
        for section in sorted((Path('content') / lang).glob('*/_index.md')):
            book = section.parent.name
            settings, _ = json.JSONDecoder().raw_decode(section.read_text().lstrip())
            for page in sorted(section.parent.glob('*.md')):
                if page == section:
                    continue
                source = page.read_text().lstrip()
                meta, offset = json.JSONDecoder().raw_decode(source)
                slug = meta.get('slug', page.stem.lower())
                url = f'/{prefix}{book}/{slug}/'
                route = url.lstrip('/') + 'index.html'
                if page.stem != settings.get('detail'):
                    expected[url] = book
                if route not in docs:
                    errors.append((route, 'Not generated'))
                    continue
                key = meta.get('translationKey', f'{book}/{page.stem}')
                translations.setdefault(key, []).append((route, url))
                body = HTML_COMMENT.sub('', source[offset:])
                body = re.sub(r'`[^`]*`', '', body)
                equations = len(re.findall(r'\$\$[\s\S]*?\$\$|\$[^$\n]+\$', body))
                if docs[route].equations != equations:
                    errors.append((route, equations, docs[route].equations))
        if actual != expected or len(actual) != len(results):
            errors.append((index, 'Search entries do not match content'))
    for versions in translations.values():
        for route, _ in versions:
            for other, url in versions:
                if other != route and url not in docs[route].links:
                    errors.append((route, url, 'missing language link'))
    print(f'{len(docs)} pages, {count} local links, {sum(d.equations for d in docs.values())} equations, {len(errors)} errors')
    if errors:
        print(*errors[:15], sep='\n')
        sys.exit(1)


if __name__ == '__main__':
    check()
