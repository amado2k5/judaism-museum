"""Shared parts of the scripts that write the lists of ingest/selected/.

Nothing is typed from memory: a quotation is cut out of a file of the harvest between two groups of words and is written
letter for letter; line ends inside it become one space, and the marks of the text file that are not of the
book's words go: the underscores around words in italics, and the numbers of notes. A group of words that stands twice, or not at all, stops the script.
The harvest is read from the folder in MUSEUM_HARVEST_COPY (a copy on the Mac's own disk), else from the folders of museum.json.
"""
import csv, gzip, hashlib, io, json, os, re, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CONFIG = json.loads((ROOT / 'museum.json').read_text())
OWN = Path(os.environ.get('MUSEUM_OWN_RAW', '/Volumes/religions-build/_work/judaism/own'))
BOOKS = 'texts/gutenberg/gutenberg-books.zip'
MODEL = 'claude-opus-5-6'
BY = 'The session religions-build, an AI. No person has checked it.'


def harvest(path):
    """The file of a harvest path: in the copy, in the museum's harvest, or in the shared one."""
    roots = [os.environ.get('MUSEUM_HARVEST_COPY'), CONFIG['raw'], CONFIG['raw_shared'], str(OWN)]
    for r in roots:
        if r and (Path(r) / path).exists():
            return Path(r) / path
    raise SystemExit(f'the harvest has no file {path}')


_books = {}


def book(number):
    """The text of one book of Project Gutenberg, with single line ends."""
    if number not in _books:
        with zipfile.ZipFile(harvest(BOOKS)) as z:
            name = [n for n in z.namelist() if re.search(rf'(^|/|pg){number}(-0|-8)?\.txt$', n)]
            if len(name) != 1:
                raise SystemExit(f'book {number}: {len(name)} files')
            _books[number] = z.read(name[0]).decode('utf-8').replace('\r', '')
    return _books[number]


def _find(text, words, start, where):
    pat = re.compile(r'\s+'.join(re.escape(w) for w in words.split()))
    hits = list(pat.finditer(text, start))
    if not hits:
        raise SystemExit(f'{where}: "{words}" does not stand there')
    return hits


def cut(text, begin, end, where):
    """The words from `begin` to `end`, both inside. `begin` must stand once in the text."""
    hits = _find(text, begin, 0, where)
    if len(hits) != 1:
        raise SystemExit(f'{where}: "{begin}" stands {len(hits)} times')
    a = hits[0].start()
    b = _find(text, end, a, where)[0].end()
    words = re.sub(r'\s+', ' ', text[a:b])
    if len(words) > 700:
        raise SystemExit(f'{where}: {len(words)} characters from "{begin}"')
    return a, words


def quote(number, begin, end):
    """A quotation of a book, and its place: the printed page where the file marks pages, and the line of the text file."""
    text = book(number)
    a, words = cut(text, begin, end, f'book {number}')
    page = None
    for m in re.finditer(r'\[(?:p\. ?|Pg ?|Page )(\d+)\]', text[:a]):
        page = m.group(1)
    line = text.count('\n', 0, a) + 1
    words = re.sub(r'\s?\[\d+\]|(?<=[\w.,;:”"])\(\d+\)', '', words).replace('_', '')
    return words, (f'p. {page}; ' if page else '') + f'line {line} of the text file'


def write_list(name, about, records):
    """ingest/selected/<name>.json"""
    ids = [r['id'] for r in records]
    twice = {i for i in ids if ids.count(i) > 1}
    if twice:
        raise SystemExit(f'{name}: twice {sorted(twice)}')
    out = {'v': 1, 'about': about, 'by': BY, 'model': MODEL, 'records': records}
    (ROOT / 'ingest' / 'selected' / f'{name}.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    print(f'ingest/selected/{name}.json: {len(records)} records')


def own_line(path, data, line):
    """Writes a cut of the harvest into the folder of the museum's own files, and its line into ingest/own-manifest.jsonl."""
    f = OWN / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(data)
    row = {**line, 'local_path': path, 'sha256': hashlib.sha256(data).hexdigest(), 'file_size_bytes': len(data), 'timestamp_utc': '2026-12-27T12:00:00Z'}
    man = ROOT / 'ingest' / 'own-manifest.jsonl'
    rows = [json.loads(l) for l in man.read_text().splitlines() if l]
    rows = [r for r in rows if r['local_path'] != path] + [row]
    man.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))
