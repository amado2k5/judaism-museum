"""R-03: writes ingest/selected/places.json, and cuts the chosen rows out of GeoNames.

A row: slug, kind, label, "gn:<number>" or "pl:<number>", the tie, and the source of the tie:
  Q(book, first words, last words)  a quotation, cut out by common.quote and shown under "Voices"
  A(article, place)                 a study that is cited and not copied
`other` holds English names that the source of the tie uses for the place. `rel` holds connections.
Run: python3 tools/ingest/places.py
"""
import csv, gzip, io, json, zipfile
from common import harvest, own_line, quote, write_list
from sources import BOOKS, add, article_rows, book_rows, slug

Q = lambda *a: ('q',) + a
A = lambda *a: ('a',) + a
B, G2, G3, G4, G5, AB, D1, D2, AM, M1, KA, RA = '14981 43057 43337 43900 45085 13678 41547 15729 64574 26170 27901 58245'.split()
SEEN = 'Benjamin of Tudela, a traveller of the twelfth century, wrote that'

PLACES = [
 # the Land of Israel and Palestine
 ('hebron', 'city', 'Hebron', 'gn:285066', 'Benjamin of Tudela wrote in the twelfth century of the tombs that are called those of Abraham and Sarah, Isaac and Rebekah, Jacob and Leah here.', Q(B, 'Here there is the great church called St. Abram', 'Jacob and Leah.')),
 ('tiberias', 'city', 'Tiberias', 'gn:293322', f'{SEEN} about fifty Jews lived here.', Q(B, 'In Tiberias there are about', 'and R. Isaac.')),
 ('safed', 'city', 'Safed', 'gn:293100', 'Teachers of the Kabbala had their centre here in the sixteenth century.', Q(AB, 'He found a congenial home in Safed', 'sixteenth century.')),
 ('jaffa', 'quarter', 'Jaffa', 'gn:293253', f'{SEEN} one Jewish dyer lived here.', Q(B, 'or Jaffa, which is on the', 'lives here.')),
 ('acre', 'city', 'Acre', 'gn:295721', f'{SEEN} about 200 Jews lived here.', Q(B, "One day's journey brings one to Acre", 'land of Israel.')),
 ('nablus', 'city', 'Nablus', 'gn:282615', f'{SEEN} about 1,000 Samaritans lived here, between Mount Gerizim and Mount Ebal.', Q(B, 'contains about 1,000 Cuthim', 'Samaritans.'), ['Nablous', 'Shechem']),
 # Babylonia, Iran, Central Asia
 ('baghdad', 'city', 'Baghdad', 'gn:98182', f'{SEEN} about 40,000 Jews and ten academies were here.', Q(B, 'In Bagdad there are about 40,000 Jews', 'about 40,000 Jews'), ['Bagdad']),
 ('fallujah', 'city', 'Fallujah', 'gn:99454', None, None),
 ('mosul', 'city', 'Mosul', 'gn:99072', f'{SEEN} about 7,000 Jews lived here.', Q(B, 'Thence it is two days to Mosul', 'seed of David')),
 ('hamadan', 'city', 'Hamadan', 'gn:132144', 'Karpeles’s and Adler’s books tell of the tomb here that is called that of Esther; Jews of Persia went to it as pilgrims.', None),
 ('isfahan', 'city', 'Isfahan', 'gn:418863', f'{SEEN} about 15,000 Jews lived here, and that their chief rabbi had authority over the rabbis of Persia.', Q(B, 'The Chief Rabbi is Sar Shalom', 'kingdom of Persia.'), ['Ispahan']),
 ('shiraz', 'city', 'Shiraz', 'gn:115019', f'{SEEN} 10,000 Jews lived here.', Q(B, 'Four days onward is Shiraz', '10,000 Jews live there')),
 ('samarkand', 'city', 'Samarkand', 'gn:1216265', f'{SEEN} some 50,000 Jews lived here. The number is his.', Q(B, 'Thence it is five days to Samarkand', 'their appointed head.')),
 # Syria
 ('aleppo', 'city', 'Aleppo', 'gn:170063', f'{SEEN} 5,000 Jews lived here.', Q(B, 'The city has 5,000 Jewish inhabitants', 'R. Seth.'), ['Haleb', 'Aram Zoba']),
 ('damascus', 'city', 'Damascus', 'gn:170654', f'{SEEN} 3,000 Jews and 100 Karaites lived here, and 400 Samaritans, and that they did not intermarry.', Q(B, 'One hundred Karaites dwell here', 'not intermarry.')),
 # Arabia and Yemen
 ('khaybar', 'city', 'Khaybar', 'gn:104979', 'Heinrich Graetz wrote that Jews lived in this district of northern Arabia, as a commonwealth of their own.', Q(G3, 'To the north of Yathrib was situated the district of Chaibar', 'separate commonwealth.'), ['Chaibar', 'Kheibar']),
 ('sanaa', 'city', 'Sanaa', 'gn:71137', 'The notes to Benjamin of Tudela name a Jewish community here, which Joseph Halevi visited on his journey of 1869.', Q(B, 'Joseph Halevi made many valuable discoveries', 'in 1869.')),
 ('aden', 'city', 'Aden', 'gn:415189', f'{SEEN} many Jews lived in the mountains of the land of Aden.', Q(B, 'The country is mountainous. There are many', 'yoke of the Gentiles')),
 # Egypt and North Africa
 ('cairo', 'city', 'Cairo', 'gn:360630', f'{SEEN} about 7,000 Jews lived here, with two large synagogues, one of the rite of the land of Israel and one of that of Babylon.', Q(B, 'Two large synagogues are there', 'land of Babylon.')),
 ('alexandria', 'city', 'Alexandria', 'gn:361058', f'{SEEN} about 3,000 Jews lived here.', Q(B, 'There are about 3,000 Jews in Alexandria.', 'Alexandria.')),
 ('kairouan', 'city', 'Kairouan', 'gn:2473449', 'Heinrich Graetz wrote that a large Jewish population lived here from the founding of the city.', Q(G3, 'in which city there had existed ever since its foundation', 'Jewish population.'), ['Kairuan']),
 ('tunis', 'city', 'Tunis', 'gn:2464470', 'The astronomer Abraham Zacuto found a refuge here after he left Spain.', Q(G4, 'Two eminent Spanish Jews, the aged historian', 'refuge at Tunis.')),
 ('algiers', 'city', 'Algiers', 'gn:2507480', 'Rabbi Isaac ben Sheshet settled here after he fled from Spain.', Q(G4, 'The distinguished rabbi, Isaac ben Sheshet-Barfat', 'all the communities.')),
 ('fes', 'city', 'Fes', 'gn:2548885', 'Heinrich Graetz wrote of a community of five thousand Jewish families here, about the time when Jews were expelled from Spain.', Q(G4, 'At Fez, where there existed a community', 'monopolized most trades'), ['Fez']),
 ('essaouira', 'city', 'Essaouira', 'gn:2549263', 'Moses Montefiore visited the Jews of this port on his journey to Morocco, and spoke for more room in their quarters.', Q('52779', 'Other measures were discussed, such as the enlargement', 'favourable consideration.'), ['Mogador']),
 # Ethiopia and sub-Saharan Africa
 ('gondar', 'city', 'Gondar', 'gn:336014', 'Families of the Zera Beta Israel lived here for years while they waited to go to Israel.', A('5070b66e6da3', 'p. 6 and p. 8')),
 ('addis-ababa', 'city', 'Addis Ababa', 'gn:344979', 'Migrants of the Zera Beta Israel stayed in transit camps here before they went to Israel.', A('5070b66e6da3', 'p. 6')),
 ('johannesburg', 'city', 'Johannesburg', 'gn:993800', 'The first Zionist conference of South Africa met here in 1905.', A('fcd446569d4c', 'p. 177')),
 # Iberia
 ('toledo', 'city', 'Toledo', 'gn:2510409', 'Heinrich Graetz called its Jewish congregation the most famous of more than eighty in the land.', Q(G3, 'In these provinces there were over eighty Jewish', '72,000 Jews.')),
 ('cordoba', 'city', 'Córdoba', 'gn:2519240', 'A school of the Talmud here made the Jews of Spain independent of the academies of Babylonia, as Heinrich Graetz tells it.', Q(G3, 'Thus Cordova became the seat of an important school', 'Gaonate.'), ['Cordova']),
 ('granada', 'city', 'Granada', 'gn:2517117', 'Samuel Ibn Nagdela stood at the head of the Jewish community here in the eleventh century, and was a minister of the ruler.', Q(AB, 'Half a century after Chasdai', 'in Granada.')),
 ('barcelona', 'city', 'Barcelona', 'gn:3128760', 'The poet Charisi called the congregation here one of princes and nobles.', Q(G3, 'Barcelona was pompously termed by the poet', 'princes and nobles')),
 ('girona', 'city', 'Girona', 'gn:3121456', f'{SEEN} there was a small congregation of Jews here.', Q(B, 'Thence it is a day and a half to Gerona', 'congregation of Jews'), ['Gerona']),
 ('lisbon', 'city', 'Lisbon', 'gn:2267057', 'The scholar and statesman Isaac Abrabanel was born here in 1437.', Q(G4, 'Don Isaac ben Judah Abrabanel (born in Lisbon', 'died in Venice 1509)')),
 # Italy and Greece
 ('rome', 'city', 'Rome', 'gn:3169070', f'{SEEN} about 200 Jews lived here in an honourable position and paid no tribute.', Q(B, 'Rome is the head of the kingdoms', 'pay no tribute')),
 ('palermo', 'city', 'Palermo', 'gn:2523920', f'{SEEN} about 1,500 Jews lived here.', Q(B, 'Palermo contains about 1,500 Jews', 'about 1,500 Jews')),
 ('venice', 'city', 'Venice', 'gn:3164603', 'The rabbis Leo Modena and Simone Luzzatto belonged to the rabbinate of the ghetto here.', Q(G5, 'The Ghetto of Venice must have been', 'members of the rabbinate.')),
 ('livorno', 'city', 'Livorno', 'gn:3174659', 'Moses Montefiore was born here.', Q(M1, 'Sir Moses Montefiore was born at Leghorn', 'event took place.'), ['Leghorn']),
 ('corfu', 'city', 'Corfu', 'gn:2463679', 'Jews who were expelled from Spain came to this island.', Q(G4, 'The Greek islands of Corfu, Candia', 'slaves there.')),
 ('thebes', 'ancient-city', 'Thebes', 'pl:541138', f'{SEEN} about 2,000 Jews lived here, and that they were the best makers of silk and purple cloth in Greece.', Q(B, 'They are the most skilled artificers in', 'throughout Greece.')),
 ('rhodes', 'city', 'Rhodes', 'gn:400666', f'{SEEN} about 400 Jews lived here.', Q(B, 'From Samos it is three days to Rhodes', 'and R. Elijah.')),
 # the Ottoman lands and the Balkans
 ('istanbul', 'city', 'Istanbul', 'gn:745044', 'Heinrich Graetz wrote that Jews who fled from Spain and Portugal made its community the largest in Europe, with about thirty thousand people.', Q(G4, 'The capital, Constantinople, held within', 'thirty thousand souls.'), ['Constantinople']),
 ('thessaloniki', 'city', 'Thessaloniki', 'gn:734077', 'Heinrich Graetz wrote that this city had more Jews than Gentiles in the sixteenth century.', Q(G4, 'Salonica, in fact, became a Jewish town', 'than Gentiles.'), ['Salonica']),
 ('izmir', 'city', 'Izmir', 'gn:311046', 'Sabbatai Zevi, whom many Jews of the seventeenth century took for the Messiah, came from here.', Q(G5, 'of Smyrna, in Asia Minor, was of', 'Spanish descent'), ['Smyrna']),
 ('edirne', 'city', 'Edirne', 'gn:747712', 'Joseph Karo learned the Kabbala here from Solomon Molcho, as Heinrich Graetz tells it.', Q(G4, 'At Adrianople Molcho converted to the Kabbala', 'Talmudic learning.'), ['Adrianople']),
 # France, Germany, Britain, the Low Countries
 ('narbonne', 'city', 'Narbonne', 'gn:2990919', f'{SEEN} 300 Jews lived here, and that the Torah went out from here to all countries.', Q(B, 'which is a city pre-eminent for learning;', 'all countries.')),
 ('lunel', 'town', 'Lunel', 'gn:2997116', f'{SEEN} the congregation here studied the Law day and night.', Q(B, 'From Montpellier it is four parasangs to Lunel', 'day and night.')),
 ('marseille', 'city', 'Marseille', 'gn:2995469', f'{SEEN} two congregations with about 300 Jews were here.', Q(B, 'One congregation dwells below on the shore', 'castle above.'), ['Marseilles']),
 ('troyes', 'city', 'Troyes', 'gn:2971549', 'Rashi, who wrote the best known commentary on the Bible and the Talmud, was born here in 1040 and died here in 1105.', Q(AB, 'Solomon, the son of Isaac, best known as', 'in Champagne.')),
 ('worms', 'city', 'Worms', 'gn:2806142', 'Heinrich Graetz called its Jewish community the oldest in Germany.', Q(G4, 'Next came the turn of Worms', 'community in Germany.')),
 ('mainz', 'city', 'Mainz', 'gn:2874225', 'The school that Gershom founded here drew students from Germany and Italy.', Q(G3, 'In Mayence, Gershom founded a school', 'and Italy.'), ['Mayence']),
 ('speyer', 'city', 'Speyer', 'gn:2830582', 'Bishop Rüdiger gave Jews homes and rights here when he made the town larger.', Q(G3, 'When Bishop Rüdiger Huozmann, of Speyer', 'dwellings therein.')),
 ('cologne', 'city', 'Cologne', 'gn:2886242', 'A Jewish congregation was here already in the time of the Roman colony, as Heinrich Graetz tells it.', Q(G3, 'It is certain that a Jewish congregation existed', 'by Constantine.')),
 ('hamburg', 'city', 'Hamburg', 'gn:2911298', 'About fifty families formed the Reform Temple Union here.', Q(G5, 'About fifty families joined, and thus arose', 'in Hamburg.')),
 ('berlin', 'city', 'Berlin', 'gn:2950159', 'David Friedländer and Itzig Daniel Itzig ran a Jewish free school here.', Q(G5, 'The Free School, conducted by David', 'ideal plan.')),
 ('amsterdam', 'city', 'Amsterdam', 'gn:2759794', 'Jews from Portugal formed a community of more than four hundred members here.', Q(G4, 'The Amsterdam Portuguese community, consisting', 'seat of commerce.')),
 ('london', 'city', 'London', 'gn:2643743', 'Manasseh ben Israel came here in 1655 to ask that Jews might live in England again.', Q(G5, 'Not till the end of the Tishri festivals', 'to the world.')),
 # Eastern Europe
 ('prague', 'city', 'Prague', 'gn:3067696', None, None),
 ('krakow', 'city', 'Kraków', 'gn:3094802', 'King Casimir confirmed here in 1344 a charter for the Jews and extended it to all provinces of his kingdom.', Q(D1, 'he ratified, in Cracow, the charter', 'provinces of the kingdom.'), ['Cracow']),
 ('vilnius', 'city', 'Vilnius', 'gn:593116', 'It became a centre of the Haskalah, the Jewish movement of enlightenment.', Q(D2, 'A more favorable soil for cultural endeavors', 'Haskalah movement.'), ['Vilna', 'Wilna']),
 ('odesa', 'city', 'Odesa', 'gn:698740', 'It became a centre of the Haskalah, the Jewish movement of enlightenment.', Q(D2, 'Odessa, the youthful capital of New Russia', 'Haskalah movement.'), ['Odessa']),
 ('medzhybizh', 'town', 'Medzhybizh', 'gn:701425', 'The Baal Shem Tov, the first teacher of Hasidism, settled here about 1740.', Q(D1, 'About 1740 Besht chose for his permanent residence', 'Medzhibozh.'), ['Medzhibozh']),
 ('uman', 'city', 'Uman', 'gn:690688', 'Hasidim of Bratslav visit the grave of their founder here once a year.', Q(D2, 'adopted the custom of visiting once a year', 'near his tomb.')),
 ('trakai', 'town', 'Trakai', 'gn:593871', 'Karaites who came from the Crimea settled in this district.', Q(D1, 'Aside from the Rabbanite Jews there existed in Lithuania', 'Troki and Lutzk.'), ['Troki']),
 ('feodosiya', 'city', 'Feodosiya', 'gn:709161', 'A traveller of the years 1394 to 1427 wrote of two kinds of Jews with two synagogues here.', Q(D1, 'If the testimony of the traveler Schiltberger', 'two synagogues'), ['Kaffa', 'Theodosia']),
 # the Caucasus
 ('qirmizi-qesebe', 'town', 'Qırmızı Qəsəbə', 'gn:585793', 'It is one of the main centres of the Mountain Jews.', A('ffef62cb1b9c', 'p. 1'), ['Krasnaya Sloboda']),
 ('oguz', 'town', 'Oğuz', 'gn:585333', 'It is one of the main centres of the Mountain Jews in Azerbaijan.', A('ffef62cb1b9c', 'p. 1'), ['Oghuz', 'Vartashen']),
 ('baku', 'city', 'Baku', 'gn:587084', 'It is one of the main centres of the Mountain Jews; most of its Jews speak Russian.', A('ffef62cb1b9c', 'p. 1 and p. 2')),
 ('nalchik', 'city', 'Nalchik', 'gn:523523', 'Mountain Jews had a settlement here, and later a registered religious community.', A('8cc813d84e31', 'p. 2')),
 ('akhaltsikhe', 'town', 'Akhaltsikhe', 'gn:615860', 'The traveller Zvi Kasdoi saw the Passover meal of Georgian Jews here and wrote about it.', A('39efcc6dfd8d', 'p. 20 of the file')),
 # India
 ('kochi', 'city', 'Kochi', 'gn:1273874', 'Jews from Cranganore settled near here, at the place that was called Jews’ Town.', Q(G2, 'Cranganor was destroyed, many of the Jews', "Jews'-town."), ['Cochin']),
 ('kodungallur', 'town', 'Kodungallur', 'gn:1266385', 'Jews lived here before they moved to Cochin.', Q(G2, 'the remainder settled in Mattachery', "Jews'-town."), ['Cranganor']),
 ('mumbai', 'city', 'Mumbai', 'gn:1275339', 'Jews from Baghdad settled here from the late eighteenth century.', A('ca5966a47fbb', 'p. 8'), ['Bombay']),
 ('kolkata', 'city', 'Kolkata', 'gn:1275004', 'Jews from Baghdad settled here from the late eighteenth century.', A('ca5966a47fbb', 'p. 8'), ['Calcutta']),
 # China
 ('kaifeng', 'city', 'Kaifeng', 'gn:1804879', 'A Jewish community had a synagogue here from 1163 to 1841, as Jordan Paper dates it.', A('4de1d449cb44', 'p. 2, after Paper 2012')),
 ('harbin', 'city', 'Harbin', 'gn:2037013', 'Jews from Russia and Europe had a community here from 1903 to 1963.', A('23d943d0836b', 'p. 1')),
 ('shanghai', 'city', 'Shanghai', 'gn:1796236', 'Many Jews from Harbin and from Europe fled here in the Second World War.', A('23d943d0836b', 'p. 1')),
 # North America
 ('new-york-city', 'city', 'New York City', 'gn:5128581', 'Jews who had to leave Recife came here in September 1654, when it was New Amsterdam.', Q(AM, 'In September, 1654, the year in which', 'by its Dutch founders)'), ['New Amsterdam']),
 ('newport', 'city', 'Newport', 'gn:5223593', 'The Jews of Newport spoke to President Washington when he visited in August 1790.', Q(AM, 'The congregation was, however, still in existence when', 'as follows')),
 ('charleston', 'city', 'Charleston', 'gn:4574324', 'The first synagogue of the congregation Bet Elohim was founded here in 1750.', Q(AM, 'About the middle of the eighteenth century the number of Jews in Charleston', 'established in 1750.')),
 ('cincinnati', 'city', 'Cincinnati', 'gn:4508722', 'The first Jewish congregation in the Ohio Valley was formed here.', Q(AM, 'A typical instance was that of Cincinnati', 'was formed.')),
 ('montreal', 'city', 'Montréal', 'gn:6077243', 'A second congregation, of Polish and German Jews, was organised here in 1846.', Q(AM, 'A second congregation, of Polish and German', 'for a short time.'), ['Montreal']),
 # Latin America and the Caribbean
 ('recife', 'city', 'Recife', 'gn:3390760', 'The first real Jewish community of the New World was here, under Dutch rule.', Q(AM, 'did not prevent the establishment there of the first real', 'New World.')),
 ('willemstad', 'city', 'Willemstad', 'gn:3513090', 'Peter Wiernik called the Jewish settlement on the island of Curaçao one of the early ones that still flourish.', Q(AM, 'Another early settlement on Dutch territory', 'Dutch West Indies.')),
 ('paramaribo', 'city', 'Paramaribo', 'gn:3383330', 'Its Jewish community was growing in 1792.', Q(AM, 'while the community in Paramaribo was growing', 'in that year.')),
 ('kingston', 'city', 'Kingston', 'gn:3489854', 'Its two synagogues were the only ones in Jamaica when Peter Wiernik wrote.', Q(AM, 'The two Synagogues in Kingston are the only', 'of Jamaica.')),
 ('buenos-aires', 'city', 'Buenos Aires', 'gn:3435910', 'A report for 1909 estimated that 40,000 Jews lived here.', Q(AM, 'The report of the Jewish Colonization Association for 1909', 'at 15,000 more.'), ['Buenos Ayres']),
 # Australia
 ('sydney', 'city', 'Sydney', 'gn:2147714', 'Jewish life in Australia began here in 1788, with Jewish prisoners in the British penal colony.', A('b693496f04ce', 'p. 6')),
 ('melbourne', 'city', 'Melbourne', 'gn:2158177', 'A Jewish community grew here with the wealth of the goldfields.', A('b693496f04ce', 'p. 6')),
 ('perth', 'city', 'Perth', 'gn:2063523', 'A Jewish community grew here with the wealth of the goldfields; many Jews from South Africa came later.', A('b693496f04ce', 'p. 6')),
]
# The first records of Pleiades are in the list `first`; these are the schools of Babylonia.
REPLACE = {
 'hamadan': ('Jews of Persia went to a tomb here as pilgrims; it is called the tomb of Esther.', Q(B, 'The only national monument which the Jews in Persia', 'time immemorial.')),
 'fallujah': (None, None), 'prague': (None, None),
}
PEOPLE = 'person/benjamin-of-tudela'
GEO = 'datasets/places/geonames-chosen-rows.tsv'
COLUMNS = 'geonameid name asciiname alternatenames latitude longitude feature_class feature_code country_code cc2 admin1 admin2 admin3 admin4 population elevation dem timezone modification_date'.split()


def geonames(numbers):
    """The chosen rows, as a file of the museum's own harvest. It leaves out the column of other names, which names no language."""
    rows = {}
    with zipfile.ZipFile(harvest('datasets/places/geonames/allCountries.zip')) as z, z.open('allCountries.txt') as f:
        for line in io.TextIOWrapper(f, encoding='utf-8'):
            n = line.split('\t', 1)[0]
            if n in numbers:
                rows[n] = dict(zip(COLUMNS, line.rstrip('\n').split('\t')))
    lost = set(numbers) - set(rows)
    if lost:
        raise SystemExit(f'GeoNames has no {lost}')
    keep = [c for c in COLUMNS if c != 'alternatenames']
    text = '\t'.join(keep) + '\n' + ''.join('\t'.join(rows[n][c] for c in keep) + '\n' for n in sorted(rows, key=int))
    own_line(GEO, text.encode(), {'source': 'geonames', 'source_id': 'chosen rows', 'source_url': 'https://download.geonames.org/export/dump/allCountries.zip', 'license': 'CC BY 4.0 (GeoNames)', 'license_class': 'cc-by', 'license_note': 'Rows of allCountries.zip of the harvest, sha256 e7f337eb44ab903d2dc13a6218d84fbedfb415c2e5f3ddd321c7741180de85d1, chosen by tools/ingest/places.py; the column of alternate names is left out.', 'kind': 'gazetteer', 'count': len(rows)})
    return rows


def pleiades(numbers):
    out = {}
    with gzip.open(harvest('datasets/places/pleiades-places.csv.gz'), 'rt', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            if r['id'] in numbers:
                out[r['id']] = r
    return out


def main():
    rows = [(*p, []) if len(p) == 6 else p for p in PLACES]
    rows = [(s, k, l, g, *(REPLACE[s] if s in REPLACE else (t, q)), o) for s, k, l, g, t, q, o in rows]
    rows = [r for r in rows if r[4]]
    gn = geonames([g[3:] for _, _, _, g, *_ in rows if g[:3] == 'gn:'])
    pl = pleiades([g[3:] for _, _, _, g, *_ in rows if g[:3] == 'pl:'])
    records, articles = [], []
    for s, kind, label, g, tie, src, other in rows:
        n = g[3:]
        if g[:3] == 'gn:':
            r = gn[n]
            first = {'id': 'source/geonames', 'loc': n, 'url': f'https://www.geonames.org/{n}'}
            geo, file = [float(r['latitude']), float(r['longitude'])], GEO
            if label not in (r['name'], r['asciiname']) and s not in ('gondar', 'cologne', 'thessaloniki', 'medzhybizh', 'kodungallur'):
                raise SystemExit(f'{s}: GeoNames says {r["name"]}')
        else:
            r = pl[n]
            first = {'id': 'source/pleiades', 'loc': n, 'url': f'https://pleiades.stoa.org/places/{n}'}
            geo, file = [float(r['reprLat']), float(r['reprLong'])], 'datasets/places/pleiades-places.csv.gz'
        rec = {'id': f'place/{s}', 'file': file, 'kind': kind, 'label': label, 'geo': geo, 'geop': 'exact', 'tie': tie}
        names = [{'t': o, 'lang': 'en', 's': 1} for o in other]
        if names:
            rec['names'] = names
        if src[0] == 'q':
            words, loc = quote(*src[1:])
            rec['said'] = [{'k': 'record', 't': words, 's': 1}]
            second = {'id': slug(src[1]), 'line': 'texts/gutenberg/gutenberg-books.zip', 'loc': loc, 'url': f'https://www.gutenberg.org/ebooks/{src[1]}'}
            if src[1] == B and tie.startswith(('Benjamin', SEEN)):
                rec['rel'] = [[ 'related_to', PEOPLE, {'s': 1}]]
        else:
            articles.append(src[1])
            second = {'id': f'source/article-{src[1]}', 'loc': src[2]}
        rec['src'] = [first, second]
        rec['x'] = {'s': {'geo': 0, 'tie': 1}}
        records.append(rec)
    records.append({'id': PEOPLE, 'file': 'texts/gutenberg/gutenberg-books.zip', 'kind': 'person', 'label': 'Benjamin of Tudela',
                    'desc': 'A traveller of the twelfth century, who wrote down the Jewish communities on his way',
                    'tie': 'His book names the Jewish communities of many towns, with the number of their people.',
                    'src': [{'id': slug(B), 'loc': 'the whole book', 'url': f'https://www.gutenberg.org/ebooks/{B}'}]})
    write_list('places', 'The places that the records of the museum need (R-03). Points of GeoNames and Pleiades; ties from the named books and studies.', records)
    add(book_rows(BOOKS + ['52779']) if '52779' not in BOOKS else book_rows(BOOKS))
    add(article_rows(sorted(set(articles))))
    add([{'id': 'source/geonames', 'kind': 'gazetteer', 'label': 'GeoNames', 'desc': 'A gazetteer of places of the whole world', 'lic': 'cc-by', 'url': 'https://www.geonames.org/', 'publisher': 'GeoNames'}])


if __name__ == '__main__':
    main()
