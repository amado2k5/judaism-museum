#!/usr/bin/env python3
"""Order R-07: the chosen objects of the museum.

The choice stands in the table below: the number of the holder, the kind, one sentence that says why the
object is here, and what it is tied to. Number, date, maker, material, size, origin and the way into the
collection are read from the holder's own data (copy of the harvest). A question mark of the holder stays.
Names of private persons in the history of an object are left out; the page says so.

    MUSEUM_HARVEST_COPY=<folder> python3 tools/ingest/objects.py
"""
import csv, io, json, re, tarfile

from common import harvest, write_list
from sources import add

T, P, F = 'tradition/', 'place/', 'feast/'
JUDAICA = 'The Metropolitan Museum of Art lists it under Judaica.'

# number: kind, short name for the address, sentence, relations
MET = {
 189075: ('plate', 'first-born-plate', 'A plate for the ceremony of the redemption of the first-born child.', []),
 189093: ('plate', 'plate-with-hebrew', 'A plate with Hebrew inscriptions, listed by the holder under Judaica.', []),
 189110: ('plate', 'pewter-plate', JUDAICA, []),
 192064: ('lamp', 'hanukkah-lamp', 'A lamp for the festival of Hanukkah.', [('made_in', P + 'hamburg')]),
 193555: ('vessel', 'cup-with-hebrew', 'A cup with Hebrew inscriptions, listed by the holder under Judaica.', []),
 193714: ('jewellery', 'betrothal-ring', 'The holder calls it a Jewish betrothal ring.', []),
 201744: ('plate', 'holiday-dish', JUDAICA, []),
 208949: ('plate', 'purim-plate', 'A plate for the festival of Purim.', []),
 217388: ('textile', 'towel', JUDAICA, []),
 226254: ('textile', 'ritual-lace', 'The holder calls it Hebrew ritual lace.', [('related_to', T + 'italian-jews')]),
 226266: ('textile', 'ritual-lace-round', 'The holder calls it Hebrew ritual lace, one part of a set.', [('related_to', T + 'italian-jews')]),
 230367: ('textile', 'velvet-fragment', JUDAICA, []),
 232047: ('statue', 'jewish-woman-of-algiers', 'A French sculptor named his bust a Jewish woman of Algiers.', [('related_to', T + 'algerian-jews'), ('related_to', P + 'algiers')]),
 239519: ('ritual-object', 'torah-finials-tiflis', 'A pair of finials for a Torah scroll.', [('related_to', T + 'georgian-jews')]),
 239725: ('glass', 'glass-jug', 'A glass jug with Jewish symbols.', []),
 334259: ('drawing', 'jewish-woman-of-algiers-seated', 'A French painter drew a Jewish woman of Algiers.', [('related_to', T + 'algerian-jews'), ('related_to', P + 'algiers')]),
 336256: ('print', 'regensburg-synagogue', 'It shows the entrance hall of the synagogue of Regensburg. The print is of 1519.', [('related_to', T + 'ashkenazi-jews')]),
 336668: ('print', 'jewish-bride-in-tangier', 'A French painter showed a Jewish bride in Tangier.', [('related_to', T + 'moroccan-jews')]),
 337389: ('print', 'musician-in-mogador-costume-print', 'A French magazine showed a Jewish musician in the dress of Mogador in Morocco.', [('related_to', T + 'moroccan-jews')]),
 368232: ('print', 'jewish-family-at-the-stove', 'A German artist showed a Jewish family at home by the stove.', []),
 371737: ('print', 'the-synagogue', 'Rembrandt gave a scene of a synagogue in this print.', []),
 372626: ('print', 'jews-quarter-amsterdam', "It shows the Jews' quarter of Amsterdam in 1889.", [('depicts', P + 'amsterdam')]),
 373051: ('print', 'ephraim-bueno', 'A portrait of the Jewish physician Ephraim Bueno by Rembrandt.', []),
 437974: ('painting', 'jewish-quarter-of-constantine', 'A French painter showed a scene in the Jewish quarter of Constantine.', [('related_to', T + 'algerian-jews')]),
 442927: ('ritual-object', 'phylactery', 'A phylactery (tefillin), a case with a scroll and a strap.', [('related_to', T + 'egyptian-jews')]),
 444796: ('lamp', 'lamp-with-jewish-symbols', 'A clay lamp with Jewish symbols, found in Egypt.', [('related_to', T + 'egyptian-jews')]),
 449848: ('seal', 'seal-with-hebrew', 'A seal with a Hebrew inscription, excavated in Nishapur in Iran.', [('related_to', T + 'iranian-jews')]),
 465921: ('glass', 'gold-glass-bowl', 'Fragments of a glass bowl with a menorah, a shofar and a Torah ark.', []),
 465957: ('glass', 'pilgrims-jar', "A pilgrim's jar with a Jewish symbol.", []),
 467077: ('glass', 'glass-jug-tall', 'The holder gives the culture of this glass jug as Jewish.', []),
 469064: ('glass', 'glass-jug-large', 'The holder gives the culture of this glass jug as Jewish.', []),
 469067: ('glass', 'glass-jug-small', 'The holder gives the culture of this glass jug as Jewish.', []),
 500994: ('musical-instrument', 'shofar-mumbai', 'A shofar, a horn. The holder names Mumbai as its place, and India with a question mark.', [('related_to', P + 'mumbai')]),
 500995: ('musical-instrument', 'shofar-europe', 'A shofar, a horn, from Europe.', []),
 502076: ('musical-instrument', 'shofar-long', 'A shofar, a horn. The holder gives its culture as Jewish.', []),
 502916: ('musical-instrument', 'shofar-russia', 'A shofar, a horn, from Russia.', []),
 503949: ('musical-instrument', 'shofar-ram', "A shofar made of a ram's horn. The holder gives its culture as Jewish.", []),
 505748: ('musical-instrument', 'shofar-small', 'A shofar, a horn. The holder gives its culture as Jewish.', []),
 633650: ('textile', 'torah-binder', 'A long band for binding a Torah scroll. The holder names Miriam Foa as its maker.', [('related_to', T + 'italian-jews')]),
 666301: ('ritual-object', 'torah-finials-venice', 'A pair of finials for a Torah scroll.', [('made_in', P + 'venice'), ('related_to', T + 'italian-jews')]),
 679878: ('photograph', 'synagogue-in-jerusalem', 'It shows a synagogue in Jerusalem and what lay around it.', [('depicts', P + 'jerusalem')]),
 706551: ('print', 'preparation-for-the-passover', 'Christian artists showed how Israel made ready for the first Passover.', [('related_to', F + 'passover')]),
 719480: ('bookbinding', 'cover-of-a-pentateuch', 'The silver cover of a book with the Five Books of Moses and the Five Scrolls.', []),
 744859: ('print', 'synagogue-in-london', 'It shows a synagogue in a book of views of London.', [('related_to', P + 'london')]),
 747536: ('drawing', 'musician-in-mogador-costume', 'A French painter drew a Jewish musician in the dress of Mogador in Morocco.', [('related_to', T + 'moroccan-jews')]),
 751313: ('lamp', 'baraffael-hanukkah-lamp', 'A lamp for the festival of Hanukkah, named after the Baraffael family.', [('made_in', P + 'rome'), ('related_to', T + 'italian-jews')]),
 773026: ('manuscript', 'hebrew-bible-castile', 'A Hebrew Bible that was written in Castile in Spain.', [('related_to', T + 'sephardi-jews')]),
 848465: ('print', 'purim-in-the-portuguese-synagogue', 'It shows the festival of Purim in the Portuguese synagogue of Amsterdam.', [('depicts', P + 'amsterdam'), ('related_to', T + 'spanish-and-portuguese-jews')]),
 849457: ('textile', 'torah-ark-curtain-mantua', 'A curtain for a Torah ark.', [('related_to', T + 'italian-jews')]),
 889186: ('lamp', 'hanukkah-lamp-turin', 'A lamp for the festival of Hanukkah.', [('related_to', T + 'italian-jews')]),
 900497: ('print', 'josiah-celebrating-passover', 'Christian artists showed King Josiah as he keeps the Passover.', [('related_to', F + 'passover')]),
 903518: ('ritual-object', 'torah-finials-galicia', 'A pair of finials for a Torah scroll.', [('related_to', T + 'ashkenazi-jews')]),
 906341: ('painting', 'man-with-a-hebrew-tablet', 'A portrait of a man with a tablet in Hebrew.', []),
 906820: ('vessel', 'wedding-cup', 'A wedding cup, listed by the holder under Judaica.', [('made_in', P + 'london')]),
 909646: ('plate', 'purim-plate-pewter', 'A plate for the festival of Purim.', []),
 910446: ('box', 'circumcision-box', 'A box for the instruments of circumcision.', []),
 910534: ('bookbinding', 'cover-of-a-mahzor', 'The silver cover of a mahzor, a prayer book.', [('made_in', P + 'rome'), ('related_to', T + 'italian-jews')]),
 912983: ('plate', 'seder-plate', 'A plate for the seder of Passover.', [('related_to', F + 'passover'), ('related_to', T + 'italian-jews')]),
 912984: ('lamp', 'hanukkah-lamp-berlin', 'A lamp for the festival of Hanukkah.', [('made_in', P + 'berlin')]),
 912985: ('vessel', 'fish-spice-container', 'A container for spices (besamim), in the form of a fish.', []),
 921046: ('document', 'ketubah-kashan', 'A ketubah, a Jewish marriage certificate, from Kashan in Iran.', [('related_to', T + 'iranian-jews')]),
 926689: ('scroll', 'esther-scroll-italy', 'A scroll of the Book of Esther in a gold case.', [('related_to', T + 'italian-jews')]),
 928696: ('lamp', 'hanukkah-lamp-leeuwarden', 'A lamp for the festival of Hanukkah.', []),
 937064: ('lamp', 'sabbath-lamp', 'A lamp for the Sabbath.', [('made_in', P + 'amsterdam')]),
 921045: ('ritual-object', 'torah-pointer', 'A yad, a pointer for reading from the Torah scroll.', []),
 931405: ('textile', 'torah-ark-curtain-chios', 'A curtain for a Torah ark, from Chios in Greece.', []),
 239369: ('vessel', 'spice-tower', 'A tower for spices (besamim), listed by the holder under Judaica.', []),
}
HISTORY = 'The data of the holder does not say how it left its place.'
WALTERS = {
 4202: ('coin', 'shekel-of-the-first-revolt', 'A silver shekel that was struck in Judaea in the fourth year of the war against Rome.', [('related_to', P + 'jerusalem')], 'The holder says that it came from Henry Walters in 1931, and that it is not known how he got it.'),
 102754: ('coin', 'coin-of-the-bar-kochba-war', 'A bronze coin that was struck in Judaea in the war of Bar Kochba against Rome.', [], 'The holder names sales from 1963 on. It does not say where the coin was found.'),
 6897: ('jewellery', 'marriage-ring', 'A ring that was made for a Jewish wedding.', [], 'The holder names owners from 1968 on. It does not say where the ring came from before.'),
 8477: ('jewellery', 'menorah-pin', 'A bronze pin with a menorah. The holder says that a Jewish woman may have worn it.', [], 'The holder names owners from 1997 on. It does not say where the pin was found.'),
 9095: ('artefact', 'menorah-token', 'A small lead token with a menorah.', [], 'The holder bought it in 1993. It does not say where the token was found.'),
 11016: ('jewellery', 'wedding-ring', 'The holder calls it a Jewish wedding ring.', [], 'The holder names owners from 1962 on. It does not say where the ring came from before.'),
 13459: ('painting', 'portuguese-synagogue-at-amsterdam', 'It shows a sermon in the Portuguese synagogue of Amsterdam in 1866.', [('depicts', P + 'amsterdam'), ('related_to', T + 'spanish-and-portuguese-jews')], 'The holder says that it was in the Walters collection before 1878, and that it is not known how it came there.'),
 15703: ('drawing', 'at-the-western-wall', 'A French artist drew Jews at the Western Wall in Jerusalem.', [('depicts', P + 'jerusalem')], 'William T. Walters bought it from the artist in 1864.'),
 18422: ('door', 'door-of-a-torah-ark', 'A panel of the door of a Torah ark, from the Ben Ezra Synagogue in Cairo.', [('related_to', P + 'cairo'), ('related_to', T + 'egyptian-jews')], 'The holder says that it was removed from the Ben Ezra Synagogue about 1900, when the building was renewed. It came to an auction house in Florida, and the museum bought it in 2000 together with the Yeshiva University Museum.'),
 22346: ('box', 'ossuary', 'A stone box for the bones of a dead person, with a name in Hebrew letters.', [], 'The holder names a gallery in New York, and a gift in 1987. It does not say where the box was found.'),
 23200: ('manuscript', 'proverbs-in-hebrew-and-judaeo-arabic', 'Leaves of Proverbs in Hebrew and in the Judaeo-Arabic translation of Saadia Gaon.', [('related_to', T + 'yemenite-jews')], 'It was in the collection of David Solomon Sassoon and was bought at a sale of that collection. The holder does not say how it left its place.'),
 29930: ('vessel', 'scroll-jar', 'A clay jar for scrolls. The holder says that it was found at Ein Feshkha by the Dead Sea.', [], 'The holder bought it in 1952 from the Government of Jordan, through the Palestine Archaeological Museum at Jerusalem.'),
 35527: ('glass', 'flask-with-menorah', 'A glass flask with a menorah.', [], 'The holder names owners from the time before 1987 on. It does not say where the flask was found.'),
 37519: ('scroll', 'torah-scroll', 'A Torah scroll of about 1600.', [], 'The holder names owners from 1981 on, one of them in Krakow. It does not say how the scroll left its place.'),
}
CLEVELAND = {
 98209: ('scroll', 'esther-scroll', 'A scroll of the Book of Esther for the festival of Purim.', []),
 111691: ('painting', 'interior-of-a-synagogue', 'An Italian painter, who was not Jewish, painted a service in a synagogue.', [('related_to', T + 'italian-jews')]),
 145159: ('statue', 'the-jewish-boy', 'An Italian sculptor named this head of a child The Jewish Boy.', []),
 670274: ('photograph', 'jewish-woman-in-algeria', 'A photographer in Algeria took this picture of a Jewish woman.', [('related_to', T + 'algerian-jews')]),
 290521: ('photograph', 'synagogue-courtyard-vilnius', 'It shows the courtyard of a synagogue in Vilnius in the years 1935 to 1938.', [('depicts', P + 'vilnius'), ('related_to', T + 'lithuanian-jews')]),
}
CMA_HISTORY = {
 111691: 'The holder names a sale in Paris in 1928 and three owners after it. The museum got it in 1930.',
 145159: 'The holder says that it came from the family of the artist, and that the museum bought it in London in 1970.',
}
ARTIC = {
 118849: ('photograph', 'grandmother-at-ellis-island', 'It shows a Jewish grandmother at Ellis Island in 1926.', []),
 179254: ('drawing', 'hebrew-manual-training-school', 'The plan of the front of a Jewish school in Chicago.', []),
}
NGA = {
 8473: ('print', 'jewish-quarters-in-amsterdam', 'It shows the Jewish quarter of Amsterdam.', [('depicts', P + 'amsterdam')]),
 56983: ('drawing', 'synagogue-in-new-york', 'It shows a synagogue in New York.', [('depicts', P + 'new-york-city')]),
 58071: ('print', 'jewish-woman-of-algiers-and-a-street', 'A French painter showed a Jewish woman of Algiers and a street of the town.', [('depicts', P + 'algiers'), ('related_to', T + 'algerian-jews')]),
 59522: ('print', 'a-jewish-rabbi', 'A British artist named this print after Rembrandt A Jewish Rabbi.', []),
 109791: ('print', 'jewish-cemetery-outside-amsterdam', 'It shows the Jewish cemetery outside Amsterdam. The print is of 1670.', [('related_to', P + 'amsterdam')]),
 127799: ('drawing', 'karaite-in-the-crimea', 'A French artist drew a Karaite in the Crimea in 1837; the words on the sheet say so.', [('related_to', T + 'crimean-karaites')]),
 131864: ('print', 'fishmarket-in-the-jewish-quarter', 'It shows a fish market in the Jewish quarter of Amsterdam.', [('depicts', P + 'amsterdam')]),
 153753: ('print', 'jewish-quarter-in-amsterdam', 'It shows the Jewish quarter of Amsterdam.', [('depicts', P + 'amsterdam')]),
 163335: ('photograph', 'western-wall', 'An early photograph of the Western Wall in Jerusalem.', [('depicts', P + 'jerusalem')]),
 178000: ('painting', 'sketch-of-a-polish-jew', 'An American painter named this portrait Sketch of a Polish Jew.', []),
 182749: ('print', 'the-rabbi', 'A French artist showed a rabbi with a book.', []),
}
NGA_HISTORY = {
 56983: 'The holder says that it was a gift in 1979.',
 127799: 'The holder names Prince Demidoff as an owner. It bought the sheet in Paris in 2003.',
 131864: 'The holder names owners in Hamburg and Washington. It was a gift in 2012.',
 153753: 'The holder names a sale in Hamburg in 1985. It was a gift in 2012.',
 163335: 'The holder names a sale in London in 1992. It was a gift in 2012.',
 178000: 'The holder says that it was with the artist until 1828 at least, and in Boston after that. It came to the holder in 2014.',
 182749: 'The Corcoran Gallery of Art had it from 1927. It came to the holder in 2015.',
}
HOLDERS = {
 'met': ('metropolitan-museum-of-art', None, 'met-open-access', 'datasets/museums/MetObjects.csv'),
 'walters': ('walters-art-museum', 'The Walters Art Museum', 'walters-open-data', 'datasets/museums/walters-art.csv'),
 'cleveland': ('cleveland-museum-of-art', 'The Cleveland Museum of Art', 'cleveland-open-access', 'datasets/museums/cleveland-data.json'),
 'artic': ('art-institute-of-chicago', 'The Art Institute of Chicago', 'artic-open-data', 'datasets/museums/artic-api-data.tar.bz2'),
 'nga': ('national-gallery-of-art', 'National Gallery of Art, Washington', 'nga-open-data', 'datasets/git/NationalGalleryOfArt__opendata.tar.gz'),
}
SOURCES = [
 {'id': 'source/walters-open-data', 'kind': 'museum-collection', 'label': 'The Walters Art Museum, open data', 'lic': 'cc0', 'url': 'https://github.com/WaltersArtMuseum/api-thewalters-org', 'publisher': 'The Walters Art Museum'},
 {'id': 'source/cleveland-open-access', 'kind': 'museum-collection', 'label': 'The Cleveland Museum of Art, Open Access data', 'lic': 'cc0', 'url': 'https://github.com/ClevelandMuseumArt/openaccess', 'publisher': 'The Cleveland Museum of Art'},
 {'id': 'source/artic-open-data', 'kind': 'museum-collection', 'label': 'The Art Institute of Chicago, data of its collection', 'lic': 'cc0', 'url': 'https://github.com/art-institute-of-chicago/api-data', 'publisher': 'The Art Institute of Chicago'},
 {'id': 'source/nga-open-data', 'kind': 'museum-collection', 'label': 'National Gallery of Art, open data of its collection', 'lic': 'cc0', 'url': 'https://github.com/NationalGalleryOfArt/opendata', 'publisher': 'National Gallery of Art'},
]


def one(v):
    return re.sub(r'\s+', ' ', str(v or '').replace('\r', ' ').replace('\n', ' ')).strip(' |')


def dates(shown, a, b):
    """The years as the holder gives them; "about" when the words of the holder say so, or name a span."""
    a, b = int(a), int(b)
    if a == b:
        return {'start': {'y': a, **({'p': 'circa'} if re.search(r'ca\.|c\.|\?|about', shown) else {})}}
    return {'start': {'y': a, 'p': 'circa'}, 'end': {'y': b, 'p': 'circa'}}


# The file of Chicago has two licences: descriptions CC BY 4.0, all other data CC0. No description is copied here.
PART = {'artic': {'lic': 'cc0', 'note': 'all other data CC0'}}


def record(holder, number, row, label, url, shown, span, facts, history):
    kind, slug, tie, rel = row[:4]
    name, _, source, path = HOLDERS[holder]
    rec = {'id': f'object/{slug}-{holder}-{number}', 'file': path, 'kind': kind, 'label': label, 'tie': tie}
    if holder == 'met' and number == 706551:
        rec['flags'] = ['prophet-depiction']
    if holder == 'met' and number in (193714, 719480, 849457, 900497):
        # Disjoint or compound dates cannot be expressed as a single continuous range.
        span = {}
    if holder == 'met' and number == 502076:
        facts.append(('measurement note', 'The holder’s figures give a wider opening than the length of the tube. The measurements are uncertain.'))
    if span:
        rec |= span
    rec['rel'] = [['held_by', f'holder/{name}']] + [list(r) for r in rel]
    all_facts = [*facts, ('date in the words of the holder', shown or 'The holder gives no date.'), ('history', history)]
    rec['facts'] = [{'k': k, 'v': one(v)} for k, v in all_facts if one(v)]
    rec['src'] = [{'id': f'source/{source}', 'loc': f'object {number}', 'url': url}]
    return rec | PART.get(holder, {})


def met_rows(numbers):
    csv.field_size_limit(10**9)
    with open(harvest('datasets/museums/MetObjects.csv'), encoding='utf-8-sig', newline='') as f:
        return {int(d['Object ID']): d for d in csv.DictReader(f) if d['Object ID'].isdigit() and int(d['Object ID']) in numbers}


def main():
    out = []
    for h, (slug, label, source, path) in HOLDERS.items():
        if label:
            out.append({'id': f'holder/{slug}', 'file': path, 'kind': 'museum', 'label': label,
                        'src': [{'id': f'source/{source}', 'loc': 'the name of the museum in its open data'}]} | PART.get(h, {}))
    found = met_rows(set(MET))
    for n, row in MET.items():
        d = found[n]
        origin = one(d['Culture'])
        place = ', '.join(x for x in (one(d['City']), one(d['County']), one(d['Country'])) if x)
        if place:
            origin = '; '.join(x for x in (origin, f"{one(d['Geography Type'])} {place}".strip()) if x)
        makers = [x.strip() for x in d['Artist Display Name'].split('|') if x.strip()]
        out.append(record('met', n, row, one(d['Title']), f'https://www.metmuseum.org/art/collection/search/{n}', one(d['Object Date']),
            dates(d['Object Date'], d['Object Begin Date'], d['Object End Date']),
            [('accession number', d['Object Number']), ('maker', '; '.join(makers)), ('material', d['Medium']), ('dimensions', d['Dimensions']),
             ('origin', origin), ('came to the museum', d['AccessionYear'])], HISTORY))
    with open(harvest('datasets/museums/walters-art.csv'), encoding='utf-8-sig', newline='') as f:
        rows = {int(d['ObjectID']): d for d in csv.DictReader(f) if d['ObjectID'].isdigit()}
    for n, row in WALTERS.items():
        d = rows[n]
        out.append(record('walters', n, row, one(d['Title']), d['ResourceURL'], one(d['DateText']), dates(d['DateText'], d['DateBeginYear'], d['DateEndYear']),
            [('accession number', d['AccessionNumber']), ('material', d['Medium']), ('dimensions', d['Dimensions']), ('culture', d['Culture'])], row[4]))
    data = {d['id']: d for d in json.loads(harvest('datasets/museums/cleveland-data.json').read_text()) if d['id'] in CLEVELAND}
    for n, row in CLEVELAND.items():
        d = data[n]
        out.append(record('cleveland', n, row, one(d['title']), d['url'], one(d['creation_date']), dates(d['creation_date'], d['creation_date_earliest'], d['creation_date_latest']),
            [('accession number', d['accession_number']), ('maker', '; '.join(' '.join(x for x in (c['qualifier'], c['description']) if x) for c in d['creators'])),
             ('material', d['technique']), ('dimensions', d['measurements']), ('origin', '; '.join(d['culture']))], CMA_HISTORY.get(n, HISTORY)))
    data = {d['id']: d for d in (json.loads(l) for l in harvest('datasets/museums/artic-artworks.jsonl').read_text().split('\n') if l.strip()) if d['id'] in ARTIC}
    for n, row in ARTIC.items():
        d = data[n]
        a, _, b = d['date_display'].partition('/')
        b = a[:-len(b)] + b if b else a
        out.append(record('artic', n, row, one(d['title']), f'https://www.artic.edu/artworks/{n}', d['date_display'], dates(d['date_display'], a, b),
            [('accession number', d['main_reference_number']), ('maker', d['artist_display']), ('material', d['medium_display']), ('origin', d['place_of_origin'])], HISTORY))
    with tarfile.open(harvest('datasets/git/NationalGalleryOfArt__opendata.tar.gz'), 'r|gz') as t:
        table = next(t.extractfile(m).read().decode('utf-8-sig') for m in t if m.name.endswith('data/objects.csv'))
    data = {int(d['objectid']): d for d in csv.DictReader(io.StringIO(table, newline='')) if d['objectid'].isdigit() and int(d['objectid']) in NGA}
    for n, row in NGA.items():
        d = data[n]
        shown = one(d['displaydate'])
        out.append(record('nga', n, row, one(d['title']), f'https://www.nga.gov/artworks/{n}', shown, dates(shown, d['beginyear'], d['endyear']),
            [('accession number', d['accessionnum']), ('maker', d.get('attribution')), ('material', d.get('medium')), ('dimensions', d.get('dimensions')),
             ('words on the sheet', d.get('inscription') if n == 127799 else '')], NGA_HISTORY.get(n, HISTORY)))
    write_list('objects', 'Order R-07: objects of five museums, chosen by title, department, date and place of the record of the holder. Those with a reviewed picture come first.', out)
    add(SOURCES)
    print(sum(r['id'].startswith('object/') for r in out), 'objects')


if __name__ == '__main__':
    main()
