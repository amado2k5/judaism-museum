"""Adds the sources of the lists to schema/sources.json. Titles, authors and addresses come from the files of the harvest."""
import html, json, re
from common import ROOT, harvest

BOOKS = '14981 43056 43057 43337 43900 45085 13678 41547 15729 47212 64574 26170 52779 27901 58245 48890 57911'.split()
SLUG = {}


def slug(number):
    return f'source/gutenberg-{number}'


def book_rows(numbers):
    rows = {}
    for l in harvest('texts/gutenberg/books.jsonl').read_text().splitlines():
        d = json.loads(l)
        rows[d['id']] = d
    out = []
    for n in numbers:
        d = rows[n]
        who = '; '.join(a.split(' [')[0] + (' (' + a.split(' [')[1].rstrip(']').lower() + ')' if ' [' in a else '') for a in d['authors'].split('; '))
        out.append({'id': slug(n), 'kind': 'book', 'label': ' '.join(d['title'].split()), 'desc': f'{who}. The text of Project Gutenberg, book {n}', 'lic': 'pd', 'url': d['url'], 'publisher': 'Project Gutenberg'})
    return out


def add(rows):
    p = ROOT / 'schema' / 'sources.json'
    d = json.loads(p.read_text())
    new = {r['id']: r for r in rows}
    d['sources'] = [new.pop(s['id'], s) for s in d['sources']] + list(new.values())
    d['about'] = 'The sources of the museum.'
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    print(f'schema/sources.json: {len(d["sources"])} sources')


def article_rows(paths):
    """Articles of the harvest: title, authors, journal, year and DOI of the manifest line."""
    lines = {}
    for l in harvest('manifests/harvest_manifest-articles.jsonl').read_text().splitlines():
        d = json.loads(l)
        lines[d['local_path'].split('/')[-1][:-4]] = d
    out = []
    for k in paths:
        d = lines[k]
        # The museum has no typeface for Cyrillic or Arabic: a journal with such a name is found by its DOI.
        plain = lambda t: not re.search(r'[\u0400-\u06ff]', t)
        who = ', '.join(a for a in d.get('authors') or [] if plain(a))
        parts = [who] if who else []
        parts.append(f'{d["journal"]}, {d["year"]}' if plain(d['journal']) else str(d['year']))
        # One title has a Cyrillic letter in the place of a Latin C.
        title = d['title'].replace('\u0421ultural', 'Cultural')
        row = {'id': f'source/article-{k}', 'kind': 'article', 'label': ' '.join(re.sub(r'</?i>', '', html.unescape(title)).split()), 'desc': '. '.join(parts),
               'lic': 'link-only', 'url': 'https://doi.org/' + d['doi'] if d.get('doi') else d['source_url']}
        if plain(d['journal']):
            row['publisher'] = d['journal']
        out.append(row)
    return out
