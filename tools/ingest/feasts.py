#!/usr/bin/env python3
"""Order R-06: the feasts, and their days from the table of the harvest.

The days come from texts/samples/hebrew-calendar-5787-5796.json (made with Hebcal, no code copied). Before a
table is written, the Hebrew date of each of its lines is worked out again by the calendar of ICU (the Unicode
library that Node carries), which is other code. The table says how many lines were compared and how many differ.
The Karaite calendar for 2026-27 is cited for single days; no table of it is copied.

    MUSEUM_HARVEST_COPY=<folder> python3 tools/ingest/feasts.py
"""
import json, re, subprocess

from common import ROOT, harvest, quote, write_list
from sources import add, slug

TABLE = 'texts/samples/hebrew-calendar-5787-5796.json'
UNFILED = 'The harvest gives this file the class permissive (BSD-2-Clause) since 27 December 2026, and the engine has no such class yet. The record holds names and dates and no copied words.'
MAKER = {'name': 'Hebcal', 'url': 'https://github.com/hebcal', 'terms': 'BSD-2-Clause and GPL-2.0-or-later; run to make the table, no code copied'}
EVE = 'A day begins at sunset on the evening before the date given.'
F, K = '73092', 'source/karaite-calendar-2026'
KP = 'pp. 66–67'
CAL = 'The Jewish Calendar'
# id: kind, label, Hebrew name of the table, name in Latin letters, description, first line, last line, rule, quotations (begin, end), found
FEASTS = [
 ('rosh-hashanah', 'feast', 'Rosh Hashanah', 'רֹאשׁ הַשָּׁנָה', 'Rosh Hashana', 'The new year, on the first two days of Tishri', r'Rosh Hashana 57\d\d', 'Rosh Hashana II',
  'Rosh Hashanah is kept on 1 and 2 Tishri of the rabbinic calendar.', [('we devote the first ten days of the year as an offering to the Lord;', 'virtuous, and godly life.')],
  'The Karaite calendar of 2026–27 calls the day Yom Teruah and sets it on 13 September 2026.'),
 ('fast-of-gedaliah', 'fast', 'Fast of Gedaliah', 'צוֹם גְּדַלְיָה', 'Tzom Gedaliah', 'A fast in memory of the murder of Gedaliah', 'Tzom Gedaliah', None,
  'The fast is kept on 3 Tishri, and a day later when that day is a Sabbath.', [('There are four days kept as fast-days in commemoration of events', 'murder of Gedaliah (3rd of Tishri).')],
  'The Karaite calendar of 2026–27 sets the fast of the seventh month on 6 October 2026, which is 24 Tishri.'),
 ('yom-kippur', 'fast', 'Yom Kippur', 'יוֹם כִּפּוּר', 'Yom Kippur', 'The Day of Atonement, a day of rest, fasting and prayer', 'Yom Kippur', None,
  'Yom Kippur is kept on 10 Tishri of the rabbinic calendar.', [('The Day of Atonement is therefore a day of resting, fasting, prayer,', 'and spiritual improvement.')],
  'The Karaite calendar of 2026–27 sets the day on 22 September 2026.'),
 ('sukkot', 'feast', 'Sukkot', 'סֻכּוֹת', 'Sukkot', 'The Feast of Tabernacles, seven days in booths', 'Sukkot I', r'Sukkot VII \(Hoshana Raba\)',
  'Sukkot begins on 15 Tishri of the rabbinic calendar and lasts seven days.', [('During the Festival the succah is our', 'enjoy rest and sleep.')],
  'The Karaite calendar of 2026–27 lets the feast begin on 27 September 2026.'),
 ('shemini-atzeret', 'feast', 'Shemini Atzeret and Simchat Torah', 'שְׁמִינִי עֲצֶרֶת', 'Shmini Atzeret', 'The feast of the eighth day, and the end and new beginning of the Torah readings', 'Shmini Atzeret', 'Simchat Torah',
  'Shemini Atzeret is kept on 22 Tishri of the rabbinic calendar. Outside Israel it has a second day, 23 Tishri, which is called Simchat Torah.', [('The second day is, in addition, called “Rejoicing of the', 'completed and recommenced.')],
  'The Karaite calendar of 2026–27 sets Shemini Atzeret on 4 October 2026.'),
 ('hanukkah', 'feast', 'Hanukkah', 'חֲנוּכָּה', 'Chanukah', 'The Feast of Dedication, eight days with lights', 'Chanukah: 2 Candles', 'Chanukah: 8th Day',
  'Hanukkah begins on 25 Kislev of the rabbinic calendar and lasts eight days. The first light is lit on the evening before the date given.', [('Only a small cruse of pure oil was found', 'could be procured.')], None),
 ('tenth-of-tevet', 'fast', 'Fast of the Tenth of Tevet', 'עֲשָׂרָה בְּטֵבֵת', 'Asara B’Tevet', 'A fast in memory of the day when the siege of Jerusalem began', 'Asara B’Tevet', None,
  'The fast is kept on 10 Tevet of the rabbinic calendar.', [('There are four days kept as fast-days in commemoration of events', 'murder of Gedaliah (3rd of Tishri).')],
  'The Karaite calendar of 2026–27 sets its fast of 10 Tevet on 20 December 2026, the same day.'),
 ('tu-bishvat', 'feast', 'Tu BiShvat', 'ט״וּ בִּשְׁבָט', 'Tu BiShvat', 'The new year for trees, on 15 Shevat', 'Tu BiShvat', None,
  'Tu BiShvat is 15 Shevat of the rabbinic calendar.', [], None),
 ('fast-of-esther', 'fast', 'Fast of Esther', 'תַּעֲנִית אֶסְתֵּר', 'Ta’anit Esther', 'A fast before Purim', 'Ta’anit Esther', None,
  'The fast is kept on 13 Adar, and in a leap year in the second Adar. It is kept earlier when that day is a Sabbath.', [('The 13th of Adar, being the day appointed for the', 'Fast of Esther.”')], None),
 ('purim', 'feast', 'Purim', 'פּוּרִים', 'Purim', 'The Feast of Lots, with the reading of the Book of Esther', 'Purim', None,
  'Purim is kept on 14 Adar, and in a leap year in the second Adar.', [('The Feast is called Purim, that is, “lots,” because', 'plans.')],
  'The Karaite calendar of 2026–27 gives the first day of Purim as 22 March 2027 for Israel, and as 21 March for San Francisco.'),
 ('shushan-purim', 'feast', 'Shushan Purim', 'שׁוּשָׁן פּוּרִים', 'Shushan Purim', 'The day after Purim, named after the town of Shushan', 'Shushan Purim', None,
  'Shushan Purim is 15 Adar, and in a leap year it is in the second Adar.', [('The 15th of Adar is called Shushan Purim, because the Jews in Shushan', 'Purim on the 15th.')], None),
 ('purim-katan', 'commemoration', 'Purim Katan', 'פּוּרִים קָטָן', 'Purim Katan', 'A small Purim in the first Adar of a leap year', 'Purim Katan', None,
  'Purim Katan is 14 Adar of the first Adar in a leap year. Years without a leap month do not have it.', [], None),
 ('fast-of-the-firstborn', 'fast', 'Fast of the Firstborn', 'תַּעֲנִית בְּכוֹרוֹת', 'Ta’anit Bechorot', 'A fast before Passover', 'Ta’anit Bechorot', None,
  'The fast is kept on 14 Nisan, the day before Passover, and earlier when that day is a Sabbath.', [], None),
 ('passover', 'feast', 'Passover', 'פֶּסַח', 'Pesach', 'The feast of unleavened bread, in memory of the way out of Egypt', None, None, None,
  [('The name Pesach, “Passover,”', 'before they left Egypt.')], 'The Karaite calendar of 2026–27 sets the first day on 23 April 2027 for Israel, and on 22 April for San Francisco.'),
 ('second-passover', 'commemoration', 'Second Passover', 'פֶּסַח שֵׁנִי', 'Pesach Sheni', 'A day one month after the eve of Passover', 'Pesach Sheni', None,
  'The Second Passover is 14 Iyyar of the rabbinic calendar.', [], None),
 ('lag-baomer', 'feast', 'Lag BaOmer', 'ל״ג בָּעוֹמֶר', 'Lag BaOmer', 'The thirty-third day of the counting of the Omer', 'Lag BaOmer', None,
  'Lag BaOmer is 18 Iyyar of the rabbinic calendar.', [], None),
 ('shavuot', 'feast', 'Shavuot', 'שָׁבוּעוֹת', 'Shavuot', 'The Feast of Weeks, seven weeks after Passover', 'Shavuot( I)?', 'Shavuot II',
  'Shavuot is 6 Sivan of the rabbinic calendar. Outside Israel it has a second day, 7 Sivan.', [('The Feast of Weeks, the 6th and the 7th of Sivan, commemorates also an', 'Mount Sinai.')],
  'The Karaite calendar of 2026–27 sets the feast on a Sunday, 13 June 2027.'),
 ('seventeenth-of-tammuz', 'fast', 'Fast of the Seventeenth of Tammuz', 'צוֹם י״ז בְּתַמּוּז', 'Tzom Tammuz', 'A fast in memory of the breach in the wall of Jerusalem', 'Tzom Tammuz', None,
  'The fast is kept on 17 Tammuz, and a day later when that day is a Sabbath.', [('There are four days kept as fast-days in commemoration of events', 'murder of Gedaliah (3rd of Tishri).')],
  'The Karaite calendar of 2026–27 sets the fast of the fourth month on 9 Tammuz, 14 July 2027 for Israel.'),
 ('tisha-bav', 'fast', 'Tisha b’Av', 'תִּשְׁעָה בְּאָב', 'Tish’a B’Av', 'A day of fasting and mourning for the destruction of the Temple', r'Tish’a B’Av( \(observed\))?', None,
  'Tisha b’Av is 9 Av of the rabbinic calendar. It is kept a day later when that day is a Sabbath.', [('The 9th of Ab is kept as a day of', 'destruction of the Temple.')],
  'The Karaite calendar of 2026–27 has two fasts in this month, on 7 Av and on 10 Av: 10 and 13 August 2027.'),
 ('tu-bav', 'feast', 'Tu B’Av', 'ט״וּ בְּאָב', 'Tu B’Av', 'The fifteenth day of Av', 'Tu B’Av', None, 'Tu B’Av is 15 Av of the rabbinic calendar.', [], None),
 ('new-year-of-animals', 'commemoration', 'New Year for the Tithe of Animals', 'רֹאשׁ הַשָּׁנָה לְמַעְשַׂר בְּהֵמָה', 'Rosh Hashana LaBehemot', 'The first day of Elul in the table of Hebcal', 'Rosh Hashana LaBehemot', None,
  'The day is 1 Elul of the rabbinic calendar.', [], None),
 ('selichot', 'commemoration', 'Selichot', 'סְלִיחוֹת', 'Selichot', 'Nights of prayers for forgiveness before the new year', 'Leil Selichot', None,
  'The table gives the first night of the Ashkenazi custom, a Saturday night before Rosh Hashanah.', [], None),
 ('chag-habanot', 'feast', 'Chag HaBanot', 'חַג הַבָּנוֹת', 'Chag HaBanot', 'The Festival of the Daughters, during Hanukkah', 'Chag HaBanot', None,
  'The table of Hebcal sets the day on the first day of Tevet, or on 30 Kislev where Kislev has 30 days.', [], None),
]
# Own words for the small days, from the calendar that Friedländer prints at the end of his book.
SMALL = {
 'tu-bishvat': ('11. Shebhat.', 'New-year for trees.”', 'The calendar of Michael Friedländer, of 1900, lists the day as the new year for trees.'),
 'fast-of-the-firstborn': ('14th: ‏ערב פסח‎', 'First-born.', 'The calendar of Michael Friedländer, of 1900, sets it on the eve of Passover.'),
 'second-passover': ('2. Iyar.', 'ix. 9 sqq.).', 'The calendar of Michael Friedländer, of 1900, points to Numbers 9:9 for this day.'),
 'lag-baomer': ('18th: ‏ל״ג', 'feast.”', 'The calendar of Michael Friedländer, of 1900, calls it the feast of the scholars.'),
 'tu-bav': ('15th: ‏חמשה עשר באב', 'Judges xxi.).', 'The calendar of Michael Friedländer, of 1900, links the day to the peace between Benjamin and the other tribes in Judges 21.'),
 'selichot': ('6. Ellul.', '‏ראש השנה‎', 'The calendar of Michael Friedländer, of 1900, says that the Spanish rite begins on the first day of Elul, and the German rite on a Sunday before the new year.'),
}
UNDATED = [
 {'id': 'feast/shabbat', 'kind': 'day-of-rest', 'label': 'Shabbat', 'desc': 'The seventh day of the week, a day of rest',
  'said': [('taught', 'person/michael-friedlander', F, 'We keep it as a day of rest by not', 'reading the Bible.')]},
 {'id': 'feast/sigd', 'kind': 'feast', 'label': 'Sigd', 'desc': 'A feast of Beta Israel, fifty days after Yom Kippur',
  'found': [('73c8da00f3db', 'p. 5', 'In Ethiopia the community met on a mountain, fasted, prayed and renewed the covenant with God and the Torah.'),
            ('78f9a554ace1', 'p. 1', 'In Israel the day is kept on 29 Heshvan.')]},
]


def icu(days):
    """The Hebrew date of each day by ICU: day, name of the month, year."""
    code = "const f=new Intl.DateTimeFormat('en-u-ca-hebrew',{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'});const o={};for(const d of JSON.parse(require('fs').readFileSync(0)))o[d]=Object.fromEntries(f.formatToParts(new Date(d+'T00:00:00Z')).map(p=>[p.type,p.value]));console.log(JSON.stringify(o))"
    return json.loads(subprocess.run(['node', '-e', code], input=json.dumps(days), capture_output=True, text=True, check=True).stdout)


MONTHS = {'Tishrei': 'Tishri', 'Cheshvan': 'Heshvan', "Sh'vat": 'Shevat', 'Iyyar': 'Iyar'}


def plain(hebrew):
    d, m, y = re.fullmatch(r"(\d+) (.+) (\d{4})", hebrew).groups()
    return d, MONTHS.get(m, m), y


def table(f, rows, other):
    fid, _, label, _, _, _, first, last, rule, _, _ = f
    days, compared, differ = [], 0, 0
    for land in ('diaspora', 'israel'):
        mine = [r for r in rows if r['land'] == land]
        for i, r in enumerate(mine):
            if not re.fullmatch(first, r['name']):
                continue
            d = {'feast': f'feast/{fid}', 'on': r['date'], 'local': r['hebrew']}
            ends = [e for e in mine[i + 1:] if last and re.fullmatch(last, e['name']) and (int(e['date'][:4]) * 366 + int(e['date'][5:7]) * 31 + int(e['date'][8:])) - (int(r['date'][:4]) * 366 + int(r['date'][5:7]) * 31 + int(r['date'][8:])) < 14]
            if ends:
                d['until'] = ends[0]['date']
            for e in [r, *ends[:1]]:
                compared += 1
                o = other[e['date']]
                differ += (o['day'], MONTHS.get(o['month'], o['month']), o['year']) != plain(e['hebrew'])
            d['land'] = land
            days.append(d)
    if differ:
        raise SystemExit(f'{fid}: {differ} of {compared} lines differ from ICU')
    key = lambda d: (d['on'], d.get('until'), d['local'])
    both = {key(d) for d in days if d['land'] == 'israel'} & {key(d) for d in days if d['land'] == 'diaspora'}
    out = []
    for d in days:
        land = d.pop('land')
        if key(d) in both:
            if land == 'diaspora':
                out.append(d)
        else:
            out.append({**d, 'where': 'Israel' if land == 'israel' else 'outside Israel'})
    out.sort(key=lambda d: (d['on'], d.get('where', '')))
    years = f"{out[0]['on'][:4]} to {out[-1]['on'][:4]}"
    limits = ['Karaites and Samaritans count differently. Their days are not in this table.', 'The table was not compared with a printed calendar.']
    data = {'v': 1, 'id': fid, 'calendar': 'hebrew', 'title': f'{label}, {years}', 'rule': f'{rule} {EVE}', 'source': 'source/hebcal', 'maker': MAKER,
            'tested': [f'The Hebrew calendar of ICU, the Unicode library, which is other code: {compared} dates compared, {differ} differ'], 'limits': limits, 'days': out}
    (ROOT / 'calendars' / f'{fid}.json').write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
    return len(out), compared


def main():
    data = json.loads(harvest(TABLE).read_text())
    rows = data['festivals']
    other = icu(sorted({r['date'] for r in rows} | {r['date'] for r in data['sabbaths']}))
    wrong = [r for r in rows + data['sabbaths'] if (other[r['date']]['day'], MONTHS.get(other[r['date']]['month'], other[r['date']]['month']), other[r['date']]['year']) != plain(r['hebrew'])]
    print(len(rows) + len(data['sabbaths']), 'lines of the harvest compared with ICU,', len(wrong), 'differ')
    out, lines = [], 0
    for f in FEASTS:
        fid, kind, label, he, latin, desc, first, _, _, quotes, found = f
        if first:
            n, c = table(f, rows, other)
            lines += n
            print(f'  {fid}: {n} lines, {c} compared')
        src = [{'id': 'source/hebcal', 'loc': f'the lines named {latin}'}]
        said = []
        for a, b in quotes:
            words, loc = quote(F, a, b)
            src.append({'id': slug(F), 'line': 'texts/gutenberg/gutenberg-books.zip', 'loc': loc, 'url': f'https://www.gutenberg.org/ebooks/{F}'})
            said.append({'k': 'taught', 'by': 'person/michael-friedlander', 't': words, 's': len(src) - 1})
        if fid in SMALL:
            a, b, own = SMALL[fid]
            _, loc = quote(F, a, b)
            src.append({'id': slug(F), 'line': 'texts/gutenberg/gutenberg-books.zip', 'loc': loc, 'url': f'https://www.gutenberg.org/ebooks/{F}'})
            said.append({'k': 'found', 't': own, 's': len(src) - 1})
        if found:
            src.append({'id': K, 'loc': KP})
            said.append({'k': 'found', 't': found, 's': len(src) - 1})
        many = len(src) > 1
        d = 1 if many and not fid.startswith(('purim-katan', 'new-year', 'chag')) else 0
        rec = {'id': f'feast/{fid}', 'unfiled': UNFILED, 'kind': kind, 'label': label,
               'names': [{'t': he, 'lang': 'he', **({'s': 0} if many else {})}] + ([{'t': latin, 'lang': 'he-Latn', **({'s': 0} if many else {})}] if latin != label else []),
               'desc': desc, 'src': src}
        if said:
            rec['said'] = said
        if many:
            rec['x'] = {'s': {'desc': d}}
        out.append(rec)
    for u in UNDATED:
        src, said = [], []
        for k, by, n, a, b in u.pop('said', []):
            words, loc = quote(n, a, b)
            src.append({'id': slug(n), 'line': 'texts/gutenberg/gutenberg-books.zip', 'loc': loc, 'url': f'https://www.gutenberg.org/ebooks/{n}'})
            said.append({'k': k, 'by': by, 't': words, 's': len(src) - 1})
        for key, loc, own in u.pop('found', []):
            src.append({'id': f'source/article-{key}', 'loc': loc})
            said.append({'k': 'found', 't': own, 's': len(src) - 1})
        rec = {**u, 'said': said, 'src': src}
        if len(src) > 1:
            rec['x'] = {'s': {'desc': 0}}
        if any('line' in s for s in src):
            rec['file'] = src[0].pop('line')
        else:
            rec['unfiled'] = 'The page cites two articles whose licence has no version. No words of them are copied.'
        out.append(rec)
    portions = [{'k': f"{p['number']} · {p['name']}", 'v': f"{p['book']} {p['from']}–{p['to']}"} for p in data['portions']]
    out.append({'id': 'practice/weekly-torah-reading', 'unfiled': UNFILED, 'kind': 'worship', 'label': 'The weekly reading of the Torah',
                'desc': 'The Torah is read in 54 portions in the course of a year', 'facts': portions,
                'rel': [['related_to', 'feast/shabbat']], 'src': [{'id': 'source/hebcal', 'loc': 'the 54 portions'}]})
    write_list('feasts', 'Order R-06: the feasts of the table of the harvest, two feasts without a table, and the 54 portions of the Torah.', out)
    print(len(out), 'records,', lines, 'lines of days')


if __name__ == '__main__':
    main()
