"""Check built HTML, resources, search and feeds. No extra packages required."""
import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

root = Path(sys.argv[1] if len(sys.argv)>1 else 'public').resolve()
base = ET.parse(root/'index.xml').findtext('./channel/link')
assert base and base.endswith('/')
origin = urlsplit(base)
issues = []
targets = []
pages = {}
posts = {}

class Inspect(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.headings = 0
        self.post = False
        self.language = None
        self.alternates = {}
        self.switch = None
        self.published = None

    def handle_starttag(self, name, attrs):
        info = dict(attrs)
        classes = info.get('class', '').split()
        if name == 'html':
            self.language = info.get('lang')
        if name == 'h1' and 'post-title' in classes:
            self.post = True
        if name == 'link' and info.get('rel') == 'alternate' and 'hreflang' in info:
            self.alternates[info['hreflang']] = urljoin(base, info['href'])
        if name == 'a' and 'lang' in classes:
            self.switch = urljoin(base, info['href'])
        if name == 'time' and self.post and not self.published:
            self.published = info.get('datetime')
        if name == 'h1':
            self.headings += 1
        if 'id' in info:
            self.ids.add(info['id'])
        for key in ('href','src','data-index'):
            ref = info.get(key)
            if ref:
                targets.append((file,ref))

for file in root.rglob('*.html'):
    parser = Inspect()
    parser.feed(file.read_text('utf-8'))
    pages[file] = parser.ids
    if parser.post:
        url = parser.alternates.get(parser.language)
        if not url:
            issues.append(f'{file}: missing article URL for {parser.language}')
        else:
            posts[url] = parser
    if not parser.headings and 'http-equiv' not in file.read_text('utf-8').lower():
        issues.append(f'No h1 in {file}')

# Check actual published pages, so drafts and future translations cannot
# accidentally satisfy the bilingual publishing rule.
for url, article in posts.items():
    lang = 'en' if article.language == 'zh' else 'zh'
    translated = article.alternates.get(lang)
    partner = posts.get(translated)
    if not partner or partner.language != lang:
        issues.append(f'{url}: missing published {lang} translation')
    elif article.switch != translated or partner.switch != url:
        issues.append(f'{url}: language switch must point to the matching post')
    elif article.published != partner.published:
        issues.append(f'{url}: the two languages have different publication dates')

for file in root.rglob('*.xml'):
    ET.parse(file)

for prefix in ('','en/'):
    file = root/prefix/'index.json'
    data = json.loads(file.read_text('utf-8'))
    assert {row['lang'] for row in data} == {'zh','en'}
    for lang in ('zh','en'):
        sections = {r['url'] for r in data if r['lang'] == lang and '/categories/' in r['url']}
        assert len(sections) == 7, (lang, sections)
    targets.extend((file,r['url']) for r in data)
    feed = ET.parse(root/prefix/'index.xml')
    for item in feed.findall('./channel/item/link'):
        targets.append((file,item.text))
    for page in ('','categories/','tags/','archives/','search/','about/','posts/'):
        assert (root/prefix/page/'index.html').is_file(), prefix+page

for file,ref in targets:
    url = urlsplit(urljoin(base+file.relative_to(root).as_posix(),ref))
    if url.netloc != origin.netloc or url.scheme not in ('http','https'):
        continue
    path = unquote(url.path)
    if not path.startswith(origin.path):
        issues.append(f'{file.name}: outside base path {ref}')
        continue
    dst = root/path[len(origin.path):]
    if dst.is_dir():
        dst = dst/'index.html'
    fragment = unquote(url.fragment)
    if not dst.is_file() or (fragment and dst in pages and fragment not in pages[dst]):
        issues.append(f'{file.relative_to(root)} -> {ref}')

if issues:
    sys.exit('\n'.join(issues))
print(f'OK: {len(pages)} HTML files, {len(targets)} references, bilingual pairs={len(posts)//2}, search and RSS.')
