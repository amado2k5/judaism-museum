#!/usr/bin/env python3
"""Order R-05: the passages. Cuts each passage out of the harvest into one file of the museum's own folder, and writes
the plan of the texts and the list of the records.

No letter is typed: the words come from Sefaria's export, from pages of the Open Siddur Project and from a sample of the
harvest. Marks and notes of a web page (tags, foot notes, marks of direction) are taken out, and spaces and line ends become one space;
nothing else changes. The licence of each version is the one that its file gives, and stands in the line of the new file.

    MUSEUM_HARVEST_COPY=<folder> python3 tools/ingest/texts.py
"""
import html, json, re, zipfile

from common import ROOT, harvest, own_line, quote, write_list
from sources import add, slug

F = '73092'
BOOK = 'texts/gutenberg/gutenberg-books.zip'
J = 'tradition/judaism'


def clean(s):
    s = re.sub(r'\[foot\].*?\[/foot\]', '', s, flags=re.S)
    s = re.sub(r'[\u200e\u200f\u202a-\u202e]', '', s)
    s = re.sub(r'\[\d+\]', '', s)  # the page numbers that the web page put in
    s = re.sub(r'<br\s*/?>', ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()


def sefaria(pack, title, version):
    """One version of the export: its text, and what its file says of it."""
    with zipfile.ZipFile(harvest(f'texts/sefaria/{pack}.zip')) as z:
        names = [n for n in z.namelist() if n.startswith(title + '/') and version in n]
        if len(names) != 1:
            raise SystemExit(f'{pack}, {title}, {version}: {len(names)} files')
        return json.loads(z.read(names[0]))


def picked(doc, path, wanted, ref):
    """Lines of a version: `path` leads to the list, `wanted` are the places in it, `ref` names a place."""
    t = doc['text']
    for p in path:
        t = t[p]
    out = [[ref(i), clean(t[i])] for i in wanted]
    empty = [r for r, w in out if not w]
    if empty:
        raise SystemExit(f'{doc["title"]}, {doc["versionTitle"]}: no words at {empty}')
    return out


def from_sefaria(pack, title, version, path, wanted, ref, lang, edition, translator, licence):
    d = sefaria(pack, title, version)
    want = {'pd': ('Public Domain', 'PD'), 'cc0': ('CC0',)}[licence[0]]
    if d['license'] not in want:
        raise SystemExit(f'{title}, {version}: the file says {d["license"]}')
    return {'lang': lang, 'dir': d['direction'], 'edition': edition, 'translator': translator, 'licence': licence[1],
            'source_url': d['versionSource'] if d['versionSource'].startswith('http') else 'https://www.sefaria.org', 'lines': picked(d, path, wanted, ref)}


def siddur(post, langs, licence, editions):
    """The rows of the table of a page of the Open Siddur Project: one version for each language."""
    page = json.loads(harvest(f'texts/opensiddur/{post}.json').read_text())
    if licence.split(' (')[0].replace('CC BY-SA 4.0', 'by-sa/4.0').replace('CC0 1.0', 'zero/1.0') not in json.dumps(page['custom_fields']):
        raise SystemExit(f'{post}: the page gives another licence')
    body = page['content_raw'].split('<tbody>')[1].split('</tbody>')[0]
    rows = []
    for tr in re.findall(r'<tr>(.*?)</tr>', body, re.S):
        cells = {}
        for lang in langs:
            m = re.findall(rf'<div class="[^"]*" lang="{lang}"[^>]*>(.*?)</div>', tr, re.S)
            cells[lang] = clean(' '.join(m))
        rows.append(cells)
    out = []
    for lang, (code, dirn, edition, translator) in zip(langs, editions):
        lines = [[str(i + 1), r[lang]] for i, r in enumerate(rows) if r[lang]]
        out.append({'lang': code, 'dir': dirn, 'edition': edition, 'translator': translator, 'licence': licence, 'source_url': f'https://opensiddur.org/?p={post}', 'lines': lines})
    return out


PD = lambda why: ('pd', f'Public Domain, as Sefaria marks the version; {why}')
CC0 = ('cc0', 'CC0 1.0, as Sefaria marks the version')
SA = 'CC BY-SA 4.0 (the page of the Open Siddur Project)'
S = 'Sefaria Community Translation'


def tanakh(book, name, chapter, a, b, yiddish='cc0'):
    ref = lambda i: f'{chapter}:{i + 1}'
    r = range(a - 1, b)
    return [
        from_sefaria('tanakh__pd', book, "Ta'amei", [chapter - 1], r, ref, 'he', "Tanach with Ta'amei Hamikra, from tanach.us, in the export of Sefaria", None, PD('statement of Sefaria')),
        from_sefaria('tanakh__pd', book, 'JPS 1917', [chapter - 1], r, ref, 'en', 'The Holy Scriptures: A New Translation, Jewish Publication Society, 1917', "the Jewish Publication Society's board of editors", PD('published in 1917')),
        from_sefaria('tanakh__cc0', book, 'Yehoyesh', [chapter - 1], r, ref, 'yi', "Yehoyesh's Yiddish Tanakh Translation, 1941", 'Yehoyesh', CC0),
    ]


def sources():
    s = lambda i, label, desc, lic, url, inside, kind='scripture': {'id': f'source/{i}', 'kind': kind, 'label': label, 'desc': desc, 'lic': lic, 'url': url, 'publisher': 'Sefaria', 'inside': inside}
    add([
        s('sefaria-tanach', "Tanach with Ta'amei Hamikra", 'The Hebrew text of tanach.us with vowels and accents, in the export of Sefaria', 'pd', 'http://www.tanach.us/Tanach.xml', [J]),
        s('sefaria-jps-1917', 'The Holy Scriptures: A New Translation (1917)', 'The translation of the Jewish Publication Society, in the export of Sefaria', 'pd', 'https://www.sefaria.org', [J]),
        s('sefaria-yehoyesh', "Yehoyesh's Yiddish Tanakh Translation (1941)", 'In the export of Sefaria, from the Yehoyesh Project', 'cc0', 'http://opensiddur.org/praxes/study/yehoyeshs-yiddish-translation-of-the-tanakh/', ['tradition/ashkenazi-jews']),
        s('sefaria-mishnah-1913', 'Mishnah, ed. Romm, Vilna 1913', 'In the export of Sefaria', 'pd', 'https://www.nli.org.il/he/books/NNL_ALEPH001741739', [J]),
        s('sefaria-community', S, 'English translations by the users of Sefaria', 'cc0', 'https://www.sefaria.org', [J]),
        s('sefaria-kuzari-arabic', 'Kitab al Khazari', 'The Judeo-Arabic text of the Kuzari, in the export of Sefaria', 'pd', 'http://www.cs.toronto.edu/~yuvalf/kuzari.html', [J], 'book'),
        s('sefaria-kuzari-1905', 'Kitab al Khazari, translated by Hartwig Hirschfeld (1905)', 'In the export of Sefaria', 'pd', 'http://www.sacred-texts.com/jud/khz/index.htm', [J], 'book'),
        s('sefaria-gabirol-1923', 'Selected Religious Poems of Solomon Ibn Gabirol (1923)', 'The Hebrew text of Israel Davidson and the translation of Israel Zangwill, in the export of Sefaria', 'pd', 'https://www.nli.org.il/he/books/NNL01', [J], 'book'),
        s('sefaria-haggadah', 'Pesach Haggadah', 'The Hebrew text of the site Daat, in the export of Sefaria', 'pd', 'http://www.daat.ac.il/daat/shabat/pesach/hagada-2.htm', [J]),
        s('sefaria-haggadah-1862', 'Pesach Haggadah, Mendes, London, 1862', 'In the export of Sefaria', 'pd', 'https://www.sefaria.org', [J]),
        {'id': 'source/opensiddur-32116', 'kind': 'web-page', 'label': "Prayer of a mother on her daughter's wedding day, by Fanny Neuda (1855)", 'desc': 'A page of the Open Siddur Project', 'lic': 'cc-by-sa', 'url': 'https://opensiddur.org/?p=32116', 'publisher': 'The Open Siddur Project', 'inside': ['tradition/ashkenazi-jews']},
    ])


def passages():
    """slug: title, reference system, kind, versions with (id, source), why they stand beside each other, notes, record."""
    r = lambda c: (lambda i: f'{c}:{i + 1}')
    marks = 'The marks and the notes of the web page were taken out. No letter was changed.'
    tan = [('he-tanach', 'sefaria-tanach'), ('en-jps-1917', 'sefaria-jps-1917'), ('yi-yehoyesh', 'sefaria-yehoyesh')]
    vers = 'Each of the editions prints the chapter and the verses with the same numbers.'
    lev = 'book, chapter:verse (Jewish numbering)'
    yield ('haazinu-deuteronomy-32', None, None, 'chapter', None, [('he-wlc', 'wlc'), ('en-jps-1917', 'jps-1917')], 'The English edition of 1917 is made after the Masoretic Text and prints its verse numbers.', ['The Hebrew carries vowels and accents; Torah scrolls have neither.'],
        {'label': "Deuteronomy 32, Ha'azinu", 'work': 'work/deuteronomy', 'rel': []})
    yield ('leviticus-23-1-to-22', 'Leviticus 23:1–22', lev, 'section', tanakh('Leviticus', 'Leviticus', 23, 1, 22), tan, vers, [marks],
        {'label': 'Leviticus 23:1–22', 'work': 'work/leviticus', 'rel': ['feast/shabbat', 'feast/passover', 'feast/shavuot'], 'desc': 'The seasons of the year: Sabbath, Passover and the Feast of Weeks'})
    yield ('leviticus-23-23-to-44', 'Leviticus 23:23–44', lev, 'section', tanakh('Leviticus', 'Leviticus', 23, 23, 44), tan, vers, [marks],
        {'label': 'Leviticus 23:23–44', 'work': 'work/leviticus', 'rel': ['feast/rosh-hashanah', 'feast/yom-kippur', 'feast/sukkot', 'feast/shemini-atzeret'], 'desc': 'The seasons of the seventh month'})
    yield ('mishnah-pesachim-10', 'Mishnah Pesachim 10, the Passover meal', 'chapter:mishnah', 'chapter', [
        from_sefaria('mishnah__pd', 'Mishnah Pesachim', 'Romm', [9], range(9), r(10), 'he', 'Mishnah, ed. Romm, Vilna 1913', None, PD('published in 1913')),
        from_sefaria('mishnah__cc0', 'Mishnah Pesachim', S, [9], range(9), r(10), 'en', S, 'users of Sefaria', CC0)],
        [('he-vilna-1913', 'sefaria-mishnah-1913'), ('en-sefaria', 'sefaria-community')], 'Both versions number the nine parts of the chapter in the same way.', [marks, 'Words in square brackets are additions of the translators.'],
        {'label': 'Mishnah Pesachim 10, the Passover meal', 'work': 'work/mishnah', 'rel': ['feast/passover'], 'desc': 'The evening of Passover: four cups, the questions of the child, and the story of the way out of Egypt'})
    yield ('shabbat-31a-hillel-and-shammai', 'Babylonian Talmud, Shabbat 31a', 'leaf and side, paragraph of the edition', 'section', [
        from_sefaria('talmud__cc0', 'Shabbat', S, [60], range(4, 9), lambda i: f'31a:{i + 1}', 'en', S, 'users of Sefaria', CC0)],
        [('en-sefaria', 'sefaria-community')], None, [marks, 'The Aramaic and Hebrew text is not shown: the copy in the harvest names a licence without its version.'],
        {'label': 'Shabbat 31a: Hillel and Shammai', 'work': 'work/babylonian-talmud', 'rel': [], 'desc': 'Three people ask Shammai and then Hillel to convert them'})
    yield ('gifts-to-the-poor-10-7-to-14', 'Mishneh Torah, Gifts to the Poor 10:7–14', 'chapter:halakhah', 'section', [
        from_sefaria('halakhah__cc0', 'Mishneh Torah, Gifts to the Poor', S, [9], range(6, 14), r(10), 'en', S, 'users of Sefaria', CC0)],
        [('en-sefaria', 'sefaria-community')], None, [marks, 'The Hebrew text is not shown: the copy in the harvest names a licence without its version.'],
        {'label': 'Eight levels of charity', 'work': 'work/mishneh-torah', 'rel': [], 'desc': 'Maimonides sets eight ways of giving in an order'})
    kr = lambda i: f'1:{i - 5}'
    yield ('kuzari-1-19-to-25', 'Kuzari 1:19–25', 'essay:statement, as the English edition of 1905 numbers them', 'section', [
        from_sefaria('jewish-thought__pd', 'Kuzari', 'jrb', [0], range(24, 31), kr, 'jrb', 'Kitab al Khazari, the Judeo-Arabic text of the site of Yuval F., in the export of Sefaria', None, PD('statement of Sefaria')),
        from_sefaria('jewish-thought__pd', 'Kuzari', 'Hirschfeld', [0], range(24, 31), kr, 'en', 'Kitab al Khazari, 1905', 'Hartwig Hirschfeld', PD('published in 1905'))],
        [('jrb-kuzari', 'sefaria-kuzari-arabic'), ('en-hirschfeld-1905', 'sefaria-kuzari-1905')], 'The export of Sefaria sets both versions beside each other, statement by statement.', [marks, 'The English edition prints the number of each statement in its words.'],
        {'label': 'Kuzari 1:19–25', 'work': 'work/kuzari', 'rel': ['tradition/khazars'], 'desc': 'The parable of the king of India, in Arabic written with Hebrew letters'})
    kt = lambda i: f'1:{i + 1}'
    yield ('keter-malkhut-1', 'Keter Malkhut, the first part', 'part:line of the export of Sefaria', 'hymn', [
        from_sefaria('liturgy__pd', 'Keter Malkhut', 'Davidson', [0], range(15), kt, 'he', 'Mahberet miShire Kodesh, ed. Israel Davidson, Jewish Publication Society, Philadelphia, 1923', None, PD('published in 1923')),
        from_sefaria('liturgy__pd', 'Keter Malkhut', 'Zangwill', [0], range(15), kt, 'en', 'Selected Religious Poems of Solomon Ibn Gabirol, Jewish Publication Society, Philadelphia, 1923', 'Israel Zangwill', PD('published in 1923'))],
        [('he-davidson-1923', 'sefaria-gabirol-1923'), ('en-zangwill-1923', 'sefaria-gabirol-1923')], 'The two versions stand in one book of 1923, line beside line.', [marks],
        {'label': 'Keter Malkhut, the first part', 'work': 'work/keter-malkhut', 'rel': [], 'desc': 'The opening of the “Royal Crown” of Solomon ibn Gabirol'})
    hg = ['Magid']
    he = sefaria('liturgy__pd', 'Pesach Haggadah', 'Hebrew/')
    en = sefaria('liturgy__pd', 'Pesach Haggadah', 'Mendes')
    both = [('Ha Lachma Anya', 'This is the bread'), ('Four Questions', 'The four questions')]
    pick = lambda d: [[f'{n + 1}:{i + 1}', clean(w)] for n, (k, _) in enumerate(both) for i, w in enumerate(d['text']['Magid'][k]) if clean(w)]
    for d in (he, en):
        if d['license'] != 'Public Domain':
            raise SystemExit('Haggadah: another licence')
    yield ('haggadah-the-four-questions', 'Passover Haggadah: the bread of affliction and the four questions', 'part:line of the export of Sefaria', 'section', [
        {'lang': 'he', 'dir': 'rtl', 'edition': 'Pesach Haggadah, from the site Daat, in the export of Sefaria', 'translator': None, 'licence': PD('statement of Sefaria')[1], 'source_url': he['versionSource'], 'lines': pick(he)},
        {'lang': 'en', 'dir': 'ltr', 'edition': 'Pesach Haggadah, London, 1862', 'translator': 'Mendes', 'licence': PD('published in 1862')[1], 'source_url': 'https://www.sefaria.org', 'lines': pick(en)}],
        [('he-daat', 'sefaria-haggadah'), ('en-mendes-1862', 'sefaria-haggadah-1862')], None, [marks, 'The two versions come from two books. Their lines are not set beside each other.', 'Small lines tell the family what to do.'],
        {'label': 'Haggadah: the bread of affliction and the four questions', 'work': 'work/passover-haggadah', 'rel': ['feast/passover'], 'desc': 'The youngest at the table asks why this night is different'})
    yield ('kaddish-shalem-cochin', 'Kaddish Shalem in the custom of the Jews of Cochin', 'row of the page of the Open Siddur Project', 'prayer', siddur('30274', ['heb-Hebr', 'eng-Latn'], SA, [
        ('arc', 'rtl', 'Kaddish Shalem after prayer books printed for the Jews of Cochin, Open Siddur Project', None), ('en', 'ltr', 'Open Siddur Project', 'Isaac Gantwerk Mayer')]),
        [('arc-cochin', 'opensiddur-30274'), ('en-open-siddur', 'opensiddur-30274')], 'The page sets the two versions beside each other in one table.', [marks, 'The Kaddish is in Aramaic, with parts in Hebrew.'],
        {'label': 'Kaddish Shalem of Cochin', 'rel': ['tradition/cochin-jews'], 'desc': 'A long form of the Kaddish, from prayer books printed for the Jews of Cochin'})
    yield ('barukh-sheamar-romaniote', 'Barukh she-Amar in the old Romaniote rite', 'row of the page of the Open Siddur Project', 'prayer', siddur('68587', ['heb-Hebr', 'eng-Latn'], SA, [
        ('he', 'rtl', 'Barukh she-Amar after the Romaniote prayer book printed at Venice in 1523, Open Siddur Project', None), ('en', 'ltr', 'Open Siddur Project', 'Isaac Gantwerk Mayer')]),
        [('he-romaniote', 'opensiddur-68587'), ('en-open-siddur', 'opensiddur-68587')], 'The page sets the two versions beside each other in one table.', [marks],
        {'label': 'Barukh she-Amar, Romaniote rite', 'rel': ['tradition/romaniote-jews', 'feast/shabbat'], 'desc': 'A morning prayer for the Sabbath whose lines follow the alphabet'})
    yield ('neuda-prayer-of-a-mother', "Prayer of a mother on her daughter's wedding day", 'row of the page of the Open Siddur Project', 'prayer', siddur('32116', ['deu-Latn', 'eng-Latn'], SA, [
        ('de', 'ltr', 'Fanny Neuda, 1855, Open Siddur Project', None), ('en', 'ltr', 'Open Siddur Project', None)]),
        [('de-neuda', 'opensiddur-32116'), ('en-open-siddur', 'opensiddur-32116')], 'The page sets the two versions beside each other in one table.', [marks],
        {'label': "A mother's prayer on her daughter's wedding day", 'rel': ['tradition/ashkenazi-jews'], 'desc': 'A prayer in German by Fanny Neuda, of 1855'})
    yield ('montagu-wednesdays-prayer', "Wednesday's Prayer", 'row of the page of the Open Siddur Project', 'prayer', siddur('50717', ['eng-Latn'], 'CC0 1.0 (the page of the Open Siddur Project)', [
        ('en', 'ltr', 'Lilian Helen Montagu, Prayers for Jewish Working Girls, 1895, Open Siddur Project', None)]),
        [('en-montagu', 'opensiddur-50717')], None, [marks],
        {'label': "Wednesday's Prayer", 'rel': ['person/lilian-montagu'], 'desc': 'A prayer in English for working girls, by Lilian Montagu, of 1895'})


def book_src(a, b):
    words, loc = quote(F, a, b)
    return words, {'id': slug(F), 'line': BOOK, 'loc': loc, 'url': f'https://www.gutenberg.org/ebooks/{F}'}


# id: label, kind, desc, tie, words of the book of Friedländer that carry it (begin, end), relations
WORKS = [
 ('work/mishnah', 'Mishnah', 'legal-work', 'A collection of laws in six orders', 'Michael Friedländer describes it as the part of the Talmud that holds the traditional laws.', ('The Talmud—which exists in two different recensions', 'finally settled.'), []),
 ('work/babylonian-talmud', 'Babylonian Talmud', 'legal-work', 'One of the two forms of the Talmud', 'Michael Friedländer names it as one of the two forms of the Talmud, which holds laws and narratives.', ('Following the example of the Pentateuch, the Talmud includes', 'moral sayings.'), [['related_to', 'work/mishnah']]),
 ('work/mishneh-torah', 'Mishneh Torah', 'legal-work', 'A code of law by Moses Maimonides, in fourteen books', 'Michael Friedländer counts it among the two most important codes of the laws of the Talmud.', ('These laws, as finally settled, were again codified,', '(sixteenth century).'), [['related_to', 'work/babylonian-talmud']]),
 ('work/kuzari', 'Kuzari', 'treatise', 'A book by Judah Halevi', 'Judah Halevi sets out the case for the Jewish religion in it, as a talk with the king of the Khazars.', ('R. Judah hallevi, in his “Kuzari,”', 'Divine revelation.'), [['related_to', 'tradition/khazars']]),
 ('work/keter-malkhut', 'Keter Malkhut', 'poem', 'A poem by Solomon ibn Gabirol, called the “Royal Crown” in English', 'Michael Friedländer quotes it for what the poet says of the soul and of faith.', ('The poet and philosopher Solomon ibn Gabirol,', 'fall and ruin.'), []),
 ('work/passover-haggadah', 'Passover Haggadah', 'book', 'The book for the first evenings of Passover', 'It holds the service of the Seder.', ('The first two evenings of Passover', 'called Haggadah.'), [['related_to', 'feast/passover']]),
]


def main():
    sources()
    plan = json.loads((ROOT / 'ingest' / 'texts.json').read_text())
    plan['passages'] = [p for p in plan['passages'] if p['passage'] == 'passage/genesis-1-1-to-2-3']
    records = []
    for name, book in (('deuteronomy', 'Deuteronomy'), ('leviticus', 'Leviticus')):
        file = 'texts/passages/' + ('haazinu-deuteronomy-32' if name == 'deuteronomy' else 'leviticus-23-1-to-22') + '.json'
        src = 'source/jps-1917' if name == 'deuteronomy' else 'source/sefaria-jps-1917'
        records.append({'id': f'work/{name}', 'file': file, 'kind': 'text', 'label': book, 'desc': 'A book of the Torah, as the edition of 1917 orders it', 'src': [{'id': src, 'loc': f'the book {book}'}], 'tie': 'The edition of 1917 prints it among the holy scriptures.'})
    for i, label, kind, desc, tie, (a, b), rel in WORKS:
        words, src = book_src(a, b)
        src.pop('line')
        records.append({'id': i, 'file': BOOK, 'kind': kind, 'label': label, 'desc': desc, 'tie': tie, 'src': [src], 'said': [{'k': 'record', 't': words, 's': 0}], **({'rel': rel} if rel else {})})
    for slug_, title, system, kind, versions, ids, why, notes, rec in passages():
        path = f'texts/passages/{slug_}.json'
        if versions is None:
            old = json.loads(harvest('texts/samples/haazinu-deuteronomy-32.json').read_text())
            data = {k: old[k] for k in ('title', 'reference_system')}
            data['versions'] = old['versions']
            data['versions'][0]['licence'] = 'Public domain (the Hebrew text: statement of the Open Scriptures Hebrew Bible)'
            data['versions'][1]['licence'] = 'Public domain (published 1917; stated by eBible.org)'
        else:
            data = {'title': title, 'reference_system': system, 'versions': versions}
        lics = []
        for v in data['versions']:
            # Cite the HTTPS export that supplied the text when its edition link is HTTP.
            if v['source_url'].startswith('http://'):
                v['source_url'] = 'https://www.sefaria.org'
            l = v['licence'].lower()
            lics.append('cc0' if l.startswith('cc0') else 'cc-by-sa' if l.startswith('cc by-sa') else 'pd')
        note = ' | '.join(dict.fromkeys(v['licence'] for v in data['versions']))
        own_line(path, (json.dumps(data, ensure_ascii=False, indent=1) + '\n').encode(), {
            'source': 'museum-cut', 'source_id': slug_, 'source_url': data['versions'][0]['source_url'], 'license': 'Each version has its own licence', 'license_class': 'mixed',
            'license_note': note + ' | Cut by tools/ingest/texts.py from files of the harvest.', 'kind': 'passage', 'title': data['title']})
        vs = [{'id': i, 'version': n, 'lic': lics[n], 'source': f'source/{s}', 'note': data['versions'][n]['licence']} for n, (i, s) in enumerate(ids)]
        refs = [[l[0] for l in v['lines']] for v in data['versions']]
        if why and any(x != refs[0] for x in refs):
            raise SystemExit(f'{slug_}: the versions do not have the same lines')
        plan['passages'].append({'passage': f'passage/{slug_}', 'file': path, 'versions': vs, 'aligned': [{'versions': [i for i, _ in ids], 'why': why, 'source': f'source/{ids[-1][1]}'}] if why else [], 'notes': notes})
        rel = ([['passage_of', rec['work']]] if rec.get('work') else []) + [['related_to', x] for x in rec['rel']]
        records.append({'id': f'passage/{slug_}', 'file': path, 'lic': lics[0], 'note': data['versions'][0]['licence'], 'kind': kind, 'label': rec['label'], **({'desc': rec['desc']} if rec.get('desc') else {}),
                        **({'rel': rel} if rel else {}), 'src': [{'id': f'source/{ids[0][1]}', 'loc': data['title'] if versions is None or slug_.startswith(('lev', 'mish', 'kuz', 'ket', 'hag')) else title}]})
        size = sum(len(w.encode()) for v in data['versions'] for _, w in v['lines'])
        print(f'  {slug_}: {len(ids)} versions, {[len(x) for x in refs]} lines, {size} bytes')
    for r in records:
        if r['id'] in ('passage/kuzari-1-19-to-25', 'passage/haggadah-the-four-questions'):
            translations = next(item['versions'] for item in plan['passages'] if item['passage'] == r['id'])
            r['src'].append({'id': translations[1]['source'], 'loc': r['src'][0]['loc']})
            r['x'] = {'s': {'desc': 0}}
            r['rel'] = [edge + [{'s': 0}] for edge in r['rel']]
        if r['id'] in ('work/deuteronomy', 'work/leviticus'):
            l = next(x for x in plan['passages'] if x['file'] == r['file'])['versions'][1]
            r.update({'lic': l['lic'], 'note': l['note']})
    (ROOT / 'ingest' / 'texts.json').write_text(json.dumps(plan, ensure_ascii=False, indent=1) + '\n')
    write_list('texts', 'Order R-05: the passages of ingest/texts.json and the works that they come from.', records)


if __name__ == '__main__':
    main()
