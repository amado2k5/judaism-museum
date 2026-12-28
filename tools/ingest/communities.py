"""R-04: writes ingest/selected/communities.json: the communities, and the people whose words stand on their pages.

A row of C: slug, kind, label, Wikidata number, the description and the row of `src` that carries it, the sources, the
sentences, the places, other connections. The sources of a row, in their order (0 is always Wikidata, the source of the names):
  Q(book, first words, last words)  a quotation, cut out by common.quote
  A(article, place)                 a study that is cited and not copied
  O(post, first words, last words)  words of a page of the Open Siddur Project whose licence lets them be copied
  L(source, place)                  a page or file that is cited only
The sentences: (kind, row of src, speaker or None, words). The words are None where the row of `src` is a quotation: then they are cut.
`found` holds the museum's own short sentence of what a study says. No number of members is given without its year and its source.
Run: python3 tools/ingest/communities.py
"""
import gzip, html, json, re
from common import ROOT, cut, harvest, quote, write_list
from sources import add, article_rows, book_rows, slug

Q = lambda *a: ('q',) + a
A = lambda *a: ('a',) + a
O = lambda *a: ('o',) + a
L = lambda *a: ('l',) + a
ZIP = 'texts/gutenberg/gutenberg-books.zip'
T = 'tradition/'
P = 'place/'

C = [
 # --- Judaism itself, and the families
 ('judaism', 'family', 'Judaism', 'Q9268', None, None,
  [A('869e7fadf9cb', 'p. 1'), A('161ccfe02d71', 'pp. 1–2'), Q('73092', 'The latter are, nevertheless, called Oral', 'committed to writing.'), O('50717', 'Thou hast willed that we should teach', 'in Thee alone.')],
  [('taught', 3, 'person/michael-friedlander', None), ('taught', 4, 'person/lilian-montagu', None),
   ('found', 1, None, 'Who belongs is disputed for some groups. Hebrew Israelites say that they are the Israelites of the Bible; a study quotes a scholar who writes that this seems unacceptable to those he calls the “whites” of the Jewish community of the world.'),
   ('found', 2, None, 'The State of Israel counts the Samaritans as Jews. A rabbinic decree of 1985 ruled that by Jewish law they are not.')], [], []),
 ('ashkenazi-jews', 'family', 'Ashkenazi Jews', 'Q34069', 'Jews whose families come from Central, Western and Eastern Europe', 0,
  [Q('57911', 'entirely separate communities, worshipping in different', 'of the ancient language in common.'), Q('64574', 'A second congregation, of Polish and German', 'in Montreal in 1846,')],
  [('found', 1, None, 'In Holland the Ashkenazi and the Sephardi communities had synagogues, schools and prayer books of their own.'), ('record', 2, None, None)], ['worms', 'speyer', 'mainz', 'cologne', 'krakow', 'montreal', 'amsterdam#1'], [('part_of', T + 'judaism', 0)]),
 ('sephardi-jews', 'family', 'Sephardi Jews', 'Q102251', 'Jews whose families lived in Spain and Portugal', 1,
  [A('493c8fb0205b', 'p. 1'), Q('62562', 'our Nation at the present is spread all about', 'Island.')],
  [('found', 1, None, 'Judeo-Spanish was a language of every day. Ladino, in this study, is the language that was used in the sixteenth and seventeenth centuries to translate religious texts from Hebrew word for word.'),
   ('view', 2, 'person/menasseh-ben-israel', None)], ['toledo', 'cordoba', 'granada', 'barcelona', 'girona', 'lisbon', 'corfu', 'thessaloniki', 'istanbul', 'amsterdam'], [('part_of', T + 'judaism', 0)]),
 ('spanish-and-portuguese-jews', 'family', 'Spanish and Portuguese Jews', 'Q18707533', 'Communities of Jews from Spain and Portugal in Western Europe and the Americas', 1,
  [Q('56048', 'By the close of the sixteenth century a settlement', '_Tros Rutulusve fuat, nullo discrimine habebo_.’'), O('33113', 'In Europe, the Spanish and Portuguese Jews', 'Translation in English,')],
  [('record', 1, None, None), ('witness', 2, 'person/isaac-pinto', None)], ['amsterdam'], [('part_of', T + 'sephardi-jews', 0)]),
 ('crypto-jews', 'family', 'Conversos and crypto-Jews', 'Q1468229', 'People who were made Christians, and those among them who kept Jewish ways in secret', 1,
  [Q('43900', 'Many of the north African towns, such as', 'hated cordially.'), A('0e285d8624d1', 'p. 1')],
  [('found', 2, None, 'A study of 2015 names two groups in Portugal, in Belmonte and in the district of Bragança, and the Chuetas of Mallorca.')], ['algiers#1'], [('related_to', T + 'sephardi-jews', 1)]),
 ('lithuanian-jews', 'family', 'Lithuanian Jews', 'Q1421205', 'Jews with roots in what is now Belarus, Lithuania, Latvia and lands near them', 0,
  [Q('20885', 'When I was a little girl, the world was divided', 'called Russia.'), Q('15921', 'But surpassing all the yeshibot', 'townlet of Volozhin.')],
  [('witness', 1, 'person/mary-antin', None), ('record', 2, None, None)], ['vilnius'], [('part_of', T + 'ashkenazi-jews', 0)]),
 # --- the Middle East and Central Asia
 ('iraqi-jews', 'family', 'Iraqi Jews', 'Q1517398', 'The Jews of Babylonia and Iraq, and their descendants', 1,
  [Q('14981', 'In Bagdad there are about 40,000 Jews', 'about 40,000 Jews'), A('79f180f6c679', 'pp. 1–2')],
  [('record', 1, None, None), ('found', 2, None, 'A study of 2022 follows writers and thinkers of Baghdad whose culture was both Arab and Jewish. Its author argues that this culture is now coming to its end.')], ['baghdad', 'mosul'], [('part_of', T + 'judaism', 0)]),
 ('kurdistani-jews', 'family', 'Jews of Kurdistan', 'Q1750102', 'Jews who lived among the Kurds; almost all of them moved to Israel', 1,
  [A('d1e30b0e973b', 'p. 1')],
  [('found', 1, None, 'There is more solid evidence of them from the sixteenth century on. In Israel they have largely kept their customs.')], [], [('part_of', T + 'judaism', 0)]),
 ('iranian-jews', 'family', 'Iranian Jews', 'Q2309935', 'Jews of Persia and Iran', 0,
  [A('3e3ee8d0a389', 'pp. 1–2'), Q('14981', 'The only national monument which the Jews in Persia', 'from time immemorial.')],
  [('record', 2, None, None), ('found', 1, None, 'The shah of Iran visited the Alliance Israélite Universelle in Paris on his journey of 1873. Afterwards he issued a decree for schools of the Alliance in Iran.')], ['hamadan', 'isfahan', 'shiraz'], [('part_of', T + 'judaism', 0)]),
 ('syrian-jews', 'family', 'Syrian Jews', 'Q1840268', 'Jews of Aleppo, Damascus and other towns of Syria', 1,
  [Q('14981', 'Thence it is two days to Haleb (Aleppo)', 'Nur-ed-din.')],
  [('record', 1, None, None)], ['aleppo', 'damascus'], [('part_of', T + 'judaism', 0)]),
 ('yemenite-jews', 'family', 'Yemenite Jews', 'Q657993', 'Jews of Yemen and the south of Arabia', 0,
  [Q('43337', 'They were numerously represented, however, in southern Arabia', '(Yemen),'), Q('14981', 'Many of these Jews of the land of Aden', 'and Egypt')],
  [('found', 1, None, 'Heinrich Graetz writes that the Jews of old Arabia were few in Mecca and many in Yemen.'), ('record', 2, None, None)], ['sanaa', 'aden'], [('part_of', T + 'judaism', 0)]),
 ('bukharan-jews', 'family', 'Bukharan Jews', 'Q44949', 'Jews of Central Asia, most of whom lived in Uzbekistan and Tajikistan until the end of the Soviet Union', 1,
  [A('005718ab0e8f', 'pp. 2 and 5')],
  [('found', 1, None, 'Almost all have left the region. Large communities live in Israel, New York, Austria and Germany.')], ['samarkand#1'], [('part_of', T + 'judaism', 0)]),
 ('mountain-jews', 'family', 'Mountain Jews', 'Q628490', 'Jews of the eastern Caucasus, who call themselves Juhuri', 1,
  [A('ffef62cb1b9c', 'p. 1')],
  [('found', 1, None, 'Their language is called Judeo-Tat. Their main centres in Azerbaijan are Baku and Krasnaya Sloboda in the district of Quba.')], ['qirmizi-qesebe', 'baku', 'oguz', 'nalchik'], [('part_of', T + 'judaism', 0)]),
 ('georgian-jews', 'family', 'Georgian Jews', 'Q2075566', 'Jews of Georgia, who spoke Georgian', 1,
  [A('39efcc6dfd8d', 'pp. 1–2'), A('fd6f0a55323d', 'p. 10')],
  [('found', 2, None, 'Most of their family names are formed from the Georgian language.'), ('found', 1, None, 'Zvi Kasdoi, a Jewish traveller from Russia, wrote in 1912 that they descend from the ten lost tribes. A study calls this a legend.')], ['akhaltsikhe'], [('part_of', T + 'judaism', 0)]),
 # --- North Africa and Egypt
 ('moroccan-jews', 'family', 'Moroccan Jews', 'Q16152214', 'Jews of Morocco: some families were there of old, others came from Spain', 1,
  [A('478b94ac4fc5', 'pp. 1–2'), A('bdfed6b4bb50', 'p. 4')],
  [('found', 1, None, 'The Jews of the south describe themselves in contrast to the families who were expelled from Spain. All of them have left the southern regions.'), ('found', 2, None, 'Under the Alawid sultans they became the largest group of Jews in a Muslim country.')], ['fes', 'essaouira'], [('part_of', T + 'judaism', 0)]),
 ('amazigh-speaking-jews', 'family', 'Amazigh-speaking Jews', 'Q2152757', 'Jews who lived among the Amazigh, or Berbers, of North Africa and shared their languages', 0,
  [A('478b94ac4fc5', 'p. 1')],
  [('found', 1, None, 'In the oases of southern Morocco they worked in small rural settlements, in close contact with the Berbers around them.')], [], [('related_to', T + 'moroccan-jews', 1)]),
 ('algerian-jews', 'family', 'Algerian Jews', 'Q2076740', 'Jews of Algeria, who lived under French rule from 1830', 2,
  [Q('43900', 'The distinguished rabbi, Isaac ben Sheshet-Barfat', 'all the communities.'), A('8872f8639053', 'p. 1')],
  [('record', 1, None, None), ('found', 2, None, 'In the French period they had many identities at the same time. A historian sees in this both the wealth of the community and a matter of dispute.')], ['algiers'], [('part_of', T + 'judaism', 0)]),
 ('tunisian-jews', 'family', 'Tunisian Jews', 'Q2916034', 'Jews of Tunisia; the community of Kairouan was a centre of learning in the early Middle Ages', 1,
  [Q('43337', 'Outside of the Gaonate, in Egypt and Kairuan', 'every year.')],
  [('record', 1, None, None)], ['kairouan', 'tunis'], [('part_of', T + 'judaism', 0)]),
 ('libyan-jews', 'family', 'Libyan Jews', 'Q1276856', 'Jews of Libya, most of them in Tripoli and in Cyrenaica', 1,
  [A('e0a21c8fa364', 'p. 1')],
  [('found', 1, None, 'A study counts 6,500 to 7,000 people in the first half of the twentieth century, and says that Italy treated them with discrimination. This grew under General Pietro Badoglio, who denied them the rights that the Jews of Italy had.')], [], [('part_of', T + 'judaism', 0)]),
 ('egyptian-jews', 'family', 'Egyptian Jews', 'Q2600128', 'Jews of Egypt; under the Persian kings a garrison of Jews stood at Elephantine', 2,
  [Q('14981', 'Two large synagogues are there', 'the land of Babylon.'), Q('58245', 'Recently a fortunate accident has disclosed', 'Jewish history.')],
  [('record', 1, None, None), ('record', 2, None, None)], ['cairo', 'alexandria', 'elephantine#2'], [('part_of', T + 'judaism', 0)]),
 # --- Italy and Greece
 ('italian-jews', 'family', 'Italian Jews', 'Q2605053', 'Jews of Italy, with old communities in Rome and other towns', 1,
  [Q('43900', 'At about this time the Roman Jews had made', 'intellectual culture.')],
  [('record', 1, None, None)], ['rome', 'venice', 'palermo'], [('part_of', T + 'judaism', 0)]),
 ('romaniote-jews', 'family', 'Romaniote Jews', 'Q2265699', 'Jews of Greece and the lands of the eastern Mediterranean', 0,
  [A('6a9704866ad8', 'p. 10'), O('68587', 'A full alphabetical acrostic version', 'Maḥzor Romaniote.')],
  [('found', 2, None, 'Their old prayer book was printed in Venice in 1523. It has a form of the morning prayer Barukh she-Amar whose lines follow the alphabet.'), ('found', 1, None, 'In the town of Trikala some people describe their community as Romaniote, and others as Sephardi.')], [], [('part_of', T + 'judaism', 0)]),
 # --- Ethiopia, India, China
 ('beta-israel', 'family', 'Beta Israel', 'Q202812', 'Jews of Ethiopia; the greater part of them moved to Israel by 1991', 2,
  [A('fd6ee018b1fe', 'pp. 1–4'), A('2403caf4fe67', 'p. 2'), O('69791', '"Meṣḥafe Se‘atāt" means a', 'horologion).')],
  [('found', 1, None, 'Sharon Shalom, whose grandfather was Abba Djan Mengesha, writes that in Ethiopia the days before Yom Kippur were called "Days of Joy".'), ('record', 3, None, None)], ['gondar', 'addis-ababa'], [('part_of', T + 'judaism', 0)]),
 ('cochin-jews', 'family', 'Cochin Jews', 'Q1105126', 'Jews of the coast of Malabar in the south-west of India', 1,
  [Q('43057', 'An otherwise unknown person, Joseph Rabban by name', 'under Firuz.'), O('30274', 'It is the only major Jewish community to speak', 'language.')],
  [('found', 1, None, 'Heinrich Graetz, in a history printed in 1893, sets the coming of Joseph Rabban and many families to Malabar in the year 490. He tells that the king of Cranganor gave them rights, and that these were written on a copper table. This is his telling; the museum has not seen the table or a study of its date.'), ('record', 2, None, None)], ['kochi', 'kodungallur'], [('part_of', T + 'judaism', 0)]),
 ('bene-israel', 'family', 'Bene Israel', 'Q817287', 'The largest of three groups of Jews in India, at home in the Konkan in Maharashtra', 1,
  [A('ca5966a47fbb', 'pp. 8–9')],
  [('found', 1, None, 'For centuries they had little contact with other Jews. On the day after Yom Kippur they keep the festival of Shila San, when the souls of the ancestors departed, and they give alms to the poor.')], ['mumbai'], [('part_of', T + 'judaism', 0)]),
 ('baghdadi-jews', 'family', 'Baghdadi Jews', 'Q1112405', 'Jews from Iraq who settled in Bombay and Calcutta from the late eighteenth century', 1,
  [A('ca5966a47fbb', 'p. 8')], [], ['mumbai', 'kolkata'], [('part_of', T + 'judaism', 0), ('grew_from', T + 'iraqi-jews', 1, 'evidence')]),
 ('kaifeng-jews', 'family', 'Kaifeng Jews', 'Q2167231', 'Jews of the Chinese city of Kaifeng, whose synagogue stood from 1163 to 1841', 1,
  [A('4de1d449cb44', 'pp. 2–3'), A('23d943d0836b', 'p. 1')],
  [('found', 1, None, 'Scholars do not agree on when and by which road they came. Four inscribed stones, of 1489, 1512, 1663 and 1679, are the main texts about them.')], ['kaifeng'], [('part_of', T + 'judaism', 0)]),
 # --- Karaites and Samaritans
 ('karaite-judaism', 'movement', 'Karaite Judaism', 'Q208398', 'Jews who take the Hebrew Bible as their authority, and do not hold the Oral Law of the rabbis to be binding', 1,
  [A('6e7ea79abd10', 'p. 2'), L('source/karaite-haggadah-2014', 'the page "About This Edition"'), L('source/karaite-calendar-2026', 'the title page in English'), Q('31960', 'the proper way of determining the beginning', 'visible new moon.')],
  [('record', 4, None, None), ('found', 2, None, 'The Karaite Jews of America, in Daly City in California, print a Passover Haggadah of their own.'), ('found', 3, None, 'The Religious Council of Universal Karaite Judaism, in Ramla in Israel, gives out a calendar for each year, with the days of the new moon and the festivals.')], ['trakai', 'feodosiya', 'damascus'], [('part_of', T + 'judaism', 0)]),
 ('crimean-karaites', 'family', 'Karaites of Crimea and Lithuania', 'Q720982', 'Karaite communities of Eastern Europe, whose language, Karaim, belongs to the Turkic family', 2,
  [A('a42434cd99e4', 'p. 1'), A('6e7ea79abd10', 'p. 2'), A('04f202975e3a', 'p. 2')],
  [('found', 1, None, 'One study says that their ancestors were Jews who took up the Karaite form of Judaism, and that the communities of Lithuania came from Crimea.'), ('found', 3, None, 'Some national leaders of the Karaites of Crimea hold that theirs is an independent religion, based on the Bible.')], ['feodosiya', 'trakai'], [('part_of', T + 'karaite-judaism', 1)]),
 ('samaritans', 'family', 'Samaritans', 'Q182651', 'A community that takes its origin from ancient Israel, and has its centre on Mount Gerizim by Nablus', 1,
  [A('161ccfe02d71', 'pp. 1–2'), Q('14981', 'contains about 1,000 Cuthim', 'Samaritans.'), Q('2848', 'the Jews saying that, according to the laws', 'built at Gerizzim.'), A('8dd1f969f6f3', 'p. 1')],
  [('found', 1, None, 'They explain their name by a Hebrew word for "keepers": the keepers of the Law. A study of 2020 counts about 810 people, in Holon and on Mount Gerizim.'),
   ('record', 3, None, None),
   ('found', 1, None, 'The State of Israel counts them as Jews and has given them the right to return since 1950. A rabbinic decree of 1985 ruled that they are not Jews by Jewish law.'),
   ('found', 4, None, 'Their scripture is the Samaritan Pentateuch, in Samaritan Hebrew.')], ['nablus', 'damascus'], [('related_to', T + 'judaism', 1)]),
 # --- the movements
 ('orthodox-judaism', 'movement', 'Orthodox Judaism', 'Q80970', 'Jews who hold the written Torah and the Oral Law of the rabbis to be binding', 1,
  [Q('32722', 'Orthodox Judaism, then, accepted', 'to Moses on Mt. Sinai'), Q('54045', 'The want of an orthodox book', 'may be of service.')],
  [('view', 1, 'person/kaufmann-kohler', None), ('found', 2, None, 'A cookery book for young Jewish households, in its edition of 1897, calls itself orthodox. Its authors say that they fitted it to the dietary laws and kept it cheap.')], [], [('part_of', T + 'judaism', 0)]),
 ('modern-orthodox-judaism', 'movement', 'Modern Orthodox Judaism', 'Q1771622', 'Orthodox Jews who keep Jewish law and take part in modern, secular learning', 1,
  [A('e8f1ffbdef4e', 'p. 3')], [], [], [('part_of', T + 'orthodox-judaism', 1)]),
 ('haredi-judaism', 'movement', 'Haredi Judaism', 'Q212912', 'Orthodox Jews who keep the commandments strictly', 1,
  [A('53c3a78a45ea', 'p. 1'), A('5b7462feede9', 'p. 3')],
  [('found', 2, None, 'A study names three main groups in Israel: Lithuanians, Hasidim and Sephardim.'), ('found', 1, None, 'Many historians see its beginning in the nineteenth century, as an answer to the Jewish Enlightenment and to Reform. This study argues that its ways are older.')], [], [('part_of', T + 'orthodox-judaism', 0)]),
 ('religious-zionism', 'movement', 'Religious Zionism', 'Q1577041', 'Orthodox Jews for whom Zionism is a central part of Judaism', 0,
  [Q('70865', 'The “_Mizrachi_” of America comprises', 'twenty-four synagogues.')],
  [('record', 1, None, None)], [], [('related_to', T + 'orthodox-judaism', 0)]),
 ('musar-movement', 'movement', 'Musar movement', 'Q1955480', 'A movement of the nineteenth century among Orthodox Jews of Lithuania, founded by Israel Salanter', 0,
  [], [], [], [('part_of', T + 'orthodox-judaism', 0), ('related_to', T + 'lithuanian-jews', 0)]),
 ('hasidism', 'movement', 'Hasidism', 'Q171201', 'A movement that began in Podolia in the eighteenth century with Israel Baal Shem Tov', 1,
  [Q('41547', 'It is necessary for man constantly to bear in mind', 'is present everywhere.'), A('07b4102b385b', 'p. 2')],
  [('taught', 1, 'person/baal-shem-tov', None), ('found', 2, None, 'A study names the family line of its leaders, and the memory of the fathers of that line, among the central foundations of Hasidism.')], ['medzhybizh'], [('founded_by', 'person/baal-shem-tov', 1)]),
 ('chabad', 'movement', 'Chabad-Lubavitch', None, 'A Hasidic movement that goes back to Shneur Zalman, and had its seat in Ladi and Lubavitch', 0,
  [Q('15729', 'In White Russia the sceptre lay', 'Ladi and Lubavichi.'), A('a7a3cb3a8bac', 'p. 2')],
  [('record', 0, None, None), ('found', 1, None, 'Menachem Mendel Schneerson, its seventh Rebbe, took over the leadership in 1950.')], [], [('part_of', T + 'hasidism', 0)]),
 ('breslov', 'movement', 'Breslov Hasidism', 'Q2915139', 'The Hasidim of Nahman of Bratzlav, who died in Uman', 1,
  [Q('41547', 'Down to this day his grave serves', '"Bratzlav Hasidim."'), A('d74578f83d21', 'p. 1')],
  [('record', 1, None, None), ('found', 2, None, 'In his tale of the clever man and the simple man, Nahman praises a simple life of trust.')], ['uman'], [('part_of', T + 'hasidism', 1)]),
 ('satmar', 'movement', 'Satmar', 'Q3490215', 'The Hasidic community of Rabbi Yoel Teitelbaum, named after Satu Mare in Romania', 1,
  [A('aa0d59f0eba7', 'pp. 2–5')],
  [('found', 1, None, 'Rabbi Yoel Teitelbaum came to America on 27 September 1946 and built the community anew there.')], ['new-york-city#1'], [('part_of', T + 'hasidism', 1)]),
 ('mitnagdim', 'movement', 'Mitnagdim', 'Q742796', 'Rabbis and communities of Lithuania and White Russia who opposed Hasidism', 1,
  [Q('41547', 'The rabbis of Lithuania, assembling in 1781', 'burying their dead.')],
  [('record', 1, None, None)], ['vilnius'], [('related_to', T + 'hasidism', 1)]),
 ('reform-judaism', 'movement', 'Reform and Progressive Judaism', 'Q1133485', 'A movement that holds that Judaism grows and changes with time', 1,
  [Q('32722', 'For in my opinion the Jewish religion has never', 'growth and development.'), A('3589c152858c', 'p. 3')],
  [('view', 1, 'person/kaufmann-kohler', None), ('found', 2, None, 'It is one of the largest streams of Judaism today, above all in North America. A study of 2025 describes how its rabbis in Israel open ceremonies to people with disabilities.')], ['hamburg'], [('part_of', T + 'judaism', 0)]),
 ('conservative-judaism', 'movement', 'Conservative and Masorti Judaism', 'Q205644', 'A movement that keeps Jewish law and lets it answer to its time', 2,
  [Q('48890', 'It is not the mere revealed Bible that is of first importance', 'interpreted by Tradition.'), A('d494dc6028a0', 'pp. 2–5'), A('c94c0a19a337', 'pp. 1–2')],
  [('view', 1, 'person/solomon-schechter', None), ('found', 3, None, 'The name "Masorti" is a Hebrew word for "traditional". The movement reached Argentina in the late 1950s.')], ['buenos-aires#3'], [('part_of', T + 'judaism', 0)]),
 ('reconstructionist-judaism', 'movement', 'Reconstructionist Judaism', 'Q339284', 'A movement that goes back to Mordecai Kaplan', 0,
  [Q('22300', 'Jews must know not so much what Judaism meant', 'mean to us of today.')],
  [('view', 1, 'person/mordecai-kaplan', None)], [], [('part_of', T + 'judaism', 0), ('founded_by', 'person/mordecai-kaplan', 0)]),
 ('jewish-renewal', 'movement', 'Jewish Renewal', 'Q27712', 'A movement that uses the Kabbala, Hasidic teaching, music and meditation', 0,
  [A('50dd4d33a2fe', 'p. 9'), A('fb923214b259', 'pp. 8–10')],
  [('found', 1, None, 'Rabbi Zalman Schachter-Shalomi founded it in the early 1970s.'), ('found', 2, None, 'Groups in Israel take ideas from the North American movement.')], [], [('part_of', T + 'judaism', 0)]),
 ('humanistic-judaism', 'movement', 'Humanistic Judaism', 'Q951353', 'A movement of the 1960s that offers a Jewish life without belief in God', 0,
  [], [], [], [('part_of', T + 'judaism', 0)]),
 ('secular-jews', 'family', 'Secular Jews', 'Q6190131', 'Jews who do not live by religious law, or do not believe', 1,
  [A('6c873dea6116', 'pp. 1–2'), Q('67667', '“In Palestine,” I wrote, “we can', '_spiritual centre of our nationality_.”')],
  [('found', 1, None, 'Nine secular Jews in Queensland told a researcher that they join in religious events of the community, though religion has little place at home.'), ('view', 2, 'person/ahad-haam', None)], [], [('part_of', T + 'judaism', 0)]),
 # --- communities that joined or returned
 ('abayudaya', 'family', 'Abayudaya', 'Q305721', 'A community of the Baganda who practise Judaism', 0, [], [], [], [('part_of', T + 'judaism', 0)]),
 ('igbo-jews', 'family', 'Igbo Jews', 'Q729287', 'Igbo of Nigeria who say that they are of Jewish ancestry and practise Judaism', 1,
  [A('fa0552092db1', 'p. 12'), A('bf10fee2622b', 'pp. 3–9')],
  [('found', 1, None, 'In 2006 two institutions of the United States, one of them a synagogue of Black Jews, paid for a journey to meet their communities.')], [], [('related_to', T + 'judaism', 1)]),
 ('lemba', 'family', 'Lemba', 'Q167577', 'A people of Zimbabwe and South Africa', 0,
  [A('0e285d8624d1', 'p. 12'), A('bf10fee2622b', 'p. 13')],
  [('found', 1, None, 'Studies with the titles "Y chromosomes traveling south" and "The Lemba: A Lost Tribe of Israel in Southern Africa?" ask where they come from. The museum has not read them.')], [], [('related_to', T + 'judaism', 1)]),
 ('bnei-menashe', 'family', 'Bnei Menashe', 'Q2914516', 'A group of Jews from India', 0, [], [], [], [('part_of', T + 'judaism', 0)]),
 # --- belonging is disputed
 ('african-hebrew-israelites', 'family', 'African Hebrew Israelites of Jerusalem', 'Q2390424', 'A community of African Americans who have lived in Israel since 1969, with their centre in Dimona', 1,
  [A('869e7fadf9cb', 'p. 1'), A('ddb65c5744b9', 'p. 1'), A('fa0552092db1', 'p. 10')],
  [('found', 2, None, 'They say that they descend from the Israelites of the Bible. They do not call themselves followers of modern Judaism.'),
   ('found', 3, None, 'The government of Israel did not accept this, and at first refused them the right of return.'),
   ('found', 2, None, 'A study of 2019 counts about 3,000 people.')], [], [('related_to', T + 'judaism', 1), ('part_of', T + 'black-hebrew-israelites', 1)]),
 ('black-hebrew-israelites', 'movement', 'Hebrew Israelites', 'Q2415143', 'Groups of African Americans who say that they are the Israelites of the Bible', 1,
  [A('869e7fadf9cb', 'p. 1'), A('fa0552092db1', 'pp. 10–12')],
  [('found', 1, None, 'Such groups have existed since the end of the nineteenth century at the latest. A study says that other Jews do not accept most of them as Jews.'), ('found', 2, None, 'Some congregations of Black Jews have rabbis of their own and work together with other Jews.')], [], [('related_to', T + 'judaism', 1)]),
 # --- groups of the past
 ('pharisees', 'movement', 'Pharisees', 'Q26403', 'A group of Jews in the time of the Second Temple that handed on customs beside the laws of Moses', 1,
  [Q('2848', 'the Pharisees have delivered to the people', 'the laws of Moses;'), Q('2846', 'being now nineteen years old', 'of the Pharisees,')],
  [('record', 1, 'person/flavius-josephus', None), ('witness', 2, 'person/flavius-josephus', None)], [], [('part_of', T + 'judaism', 0)]),
 ('sadducees', 'movement', 'Sadducees', 'Q182682', 'A group of Jews in the time of the Second Temple that held only to the written law', 1,
  [Q('2848', 'the Sadducees reject them, and say', 'of our forefathers.')],
  [('record', 1, 'person/flavius-josephus', None)], [], [('part_of', T + 'judaism', 0)]),
 ('essenes', 'movement', 'Essenes', 'Q189204', 'A group of Jews in the time of the Second Temple, known from the books of Josephus', 1,
  [Q('2848', 'The doctrine of the Essens is this', 'striven for;')],
  [('record', 1, 'person/flavius-josephus', None)], [], [('part_of', T + 'judaism', 0)]),
 ('therapeutae', 'movement', 'Therapeutae', 'Q383820', 'A community near Alexandria that Philo described', 1,
  [Q('70401', 'The community of Therapeutae, according', 'far from Alexandria.')],
  [('record', 1, None, None)], ['alexandria#1'], [('part_of', T + 'judaism', 1)]),
 ('damascus-covenant', 'movement', 'The community of the Damascus covenant', None, 'A Jewish community known from a book that was found in Cairo in 1896', 0,
  [Q('31960', 'Among the Hebrew manuscripts recovered in 1896', 'University Library, England,'), Q('31960', 'they who dug it are the captivity', 'the land of Damascus,')],
  [('record', 0, None, None), ('record', 1, None, None)], [], [('part_of', T + 'judaism', 0)]),
 ('jews-of-elephantine', 'family', 'The Jews of Elephantine', None, 'A garrison with a temple of its own on an island in the Nile, in the fifth century BCE', 1,
  [Q('58245', 'Recently a fortunate accident has disclosed', 'Jewish history.'), Q('56444', 'Not only was there a Jewish colony at', 'temple to')],
  [('record', 0, None, None)], ['elephantine#0'], [('part_of', T + 'egyptian-jews', 0)]),
 ('hellenistic-jews-of-alexandria', 'family', 'Hellenistic Jews of Alexandria', 'Q1602777', 'Jews of Alexandria who lived in the Greek language', 1,
  [Q('43056', 'Under Alexander, many Judæans had settled', 'in the new land.')],
  [('record', 1, None, None)], ['alexandria#1'], [('part_of', T + 'egyptian-jews', 1)]),
 ('jews-of-himyar', 'family', 'Jews of Himyar', 'Q289577', 'Jews, and kings who took up Judaism, in the south of Arabia before Islam', 1,
  [Q('43337', 'Especially memorable, however, in the history', 'king of Yemen.')],
  [('record', 1, None, None)], [], [('related_to', T + 'yemenite-jews', 1)]),
 ('khazars', 'family', 'Khazars', 'Q173282', 'A Turkic people of the early Middle Ages; whether they took up Judaism is disputed', 2,
  [Q('41547', 'The conversion of the Khazars to Judaism', 'Arabic travelers:'), A('515d6b501a15', 'pp. 1–4'), A('6e7ea79abd10', 'p. 2')],
  [('record', 1, None, None), ('found', 2, None, 'Samuel Kohn, a rabbi in Hungary in the nineteenth century, linked the origin of Hungarian Jews to them. Another scholar of his time, Gyula Nagy, criticised his argument and his method.'), ('found', 3, None, 'A study of 2026 keeps the history of the Karaites of Eastern Europe apart from theories that derive them from the Khazars.')], [], [('related_to', T + 'judaism', 1)]),
 ('sabbatians', 'movement', 'Sabbatians', 'Q269348', 'Followers of Sabbatai Zevi, who called himself the Messiah in the seventeenth century', 0,
  [Q('38327', 'comes _Sabatai Sevi_ to _Smyrna_', 'was ill receiv\'d,')],
  [('record', 1, None, None)], ['izmir#1'], [('related_to', T + 'judaism', 1)]),
 ('frankists', 'movement', 'Frankists', 'Q5491116', 'Followers of Jacob Frank in Poland in the eighteenth century', 1,
  [Q('41547', 'In 1759 the Frankists were busily engaged', 'conversion to Christianity.')],
  [('record', 1, None, None)], [], [('grew_from', T + 'sabbatians', 1, 'evidence')]),
]

# The people whose words stand on the pages: slug, label, first year, last year, description, tie, book, place in the book, connections.
PEOPLE = [
 ('menasseh-ben-israel', 'Menasseh ben Israel', 1604, 1657, 'A rabbi of Amsterdam', 'He asked Cromwell to let Jews live in England again.', '62562', 'the title, and the introduction, lines 366–391 of the text file; the years as Project Gutenberg gives them', [('member_of', T + 'spanish-and-portuguese-jews'), ('lived_in', P + 'amsterdam')]),
 ('mary-antin', 'Mary Antin', 1881, 1949, 'A writer from Polotzk who moved to the United States', 'Her book tells of her childhood in the Pale of Settlement.', '20885', 'the title, and lines 333–441 and 5105–5188 of the text file; the years as Project Gutenberg gives them', [('member_of', T + 'lithuanian-jews')]),
 ('michael-friedlander', 'Michael Friedländer', 1833, 1910, 'The author of a handbook of the Jewish religion, who signed its preface at Jews’ College', 'He wrote the book so that his fellow Jews may have the good that he had from the religion.', '73092', 'the title, and the preface, lines 61–130 of the text file; the years as Project Gutenberg gives them', [('related_to', T + 'judaism')]),
 ('kaufmann-kohler', 'Kaufmann Kohler', 1843, 1926, 'President of the Hebrew Union College in Cincinnati and a teacher of Reform Judaism', 'He wrote a theology for Reform Judaism.', '32722', 'the title, and the preface, lines 39–166 of the text file; the years as Project Gutenberg gives them', [('member_of', T + 'reform-judaism'), ('worked_in', P + 'cincinnati')]),
 ('solomon-schechter', 'Solomon Schechter', 1847, 1915, 'A scholar who wrote on the history of Judaism', 'He described the view of the historical school in Judaism.', '48890', 'the title, and the introduction, lines 225–234 of the text file; the years as Project Gutenberg gives them', [('related_to', T + 'conservative-judaism')]),
 ('ahad-haam', "Ahad Ha'am", 1856, 1927, 'A Hebrew essayist who wrote on the Jewish nation and its culture', 'He asked for a spiritual centre of the Jewish nation in Palestine.', '67667', 'the title, the note at line 531 and line 4078 of the text file; the year of death as Project Gutenberg gives it', [('related_to', T + 'secular-jews')]),
 ('flavius-josephus', 'Flavius Josephus', None, None, 'A historian from Judaea who wrote in the first century', 'His books describe the Pharisees, the Sadducees and the Essenes.', '2846', 'the title, and section 2, lines 91–103 of the text file', [('member_of', T + 'pharisees')]),
 ('mordecai-kaplan', 'Mordecai M. Kaplan', None, None, 'A professor of the Jewish Theological Seminary', 'He asked what Judaism is to mean to the Jews of today.', '22300', 'lines 3914 and 11800 of the text file', [('related_to', T + 'judaism')]),
 ('baal-shem-tov', 'Israel Baal Shem Tov', None, None, 'A healer and teacher from Podolia, born about 1700', 'Hasidism goes back to him and his followers.', '41547', 'lines 6767–6851 of the text file', [('founder_of', T + 'hasidism'), ('lived_in', P + 'medzhybizh')]),
]
# Two people who are known from a prayer of the Open Siddur Project.
PRAYERS = [
 ('isaac-pinto', 'Isaac Pinto', 'A translator of prayers in the British colonies of America', 'He put the prayers for the Sabbath and the High Holy Days into English in 1766.', '33113', [('member_of', T + 'spanish-and-portuguese-jews')]),
 ('lilian-montagu', 'Lilian Helen Montagu', 'A writer of prayers', 'Her prayers for Jewish working girls were printed in 1895.', '50717', [('related_to', T + 'judaism')]),
]
GROUPS = [
 ('jewish-refugees-in-shanghai', 'community', 'Jewish refugees in Shanghai', None, 'Jews from Harbin and from Europe who fled to Shanghai in the Second World War', 'They found a refuge in China when they had to leave their homes.', 0,
  [A('23d943d0836b', 'p. 1'), A('8529def0bcc5', 'p. 8')], [('found', 1, None, 'A study says that they settled in, although language and culture were strange to them, and that they helped the city to grow.')], ['shanghai#0'], []),
 ('jewish-labour-bund', 'political-party', 'The Jewish Labour Bund', 'Q647460', 'A league of Jewish workers in Lithuania, Poland and Russia, formed in 1897', 'It asked for public rights for the language that the Jews spoke.', 1,
  [Q('47212', 'The first secret convention of the "League"', 'Congress at Basle.'), Q('47212', 'the convention of the "Bund," held in 1905,', 'language spoken by the Jews.')], [('record', 1, None, None), ('record', 2, None, None)], [], [('founded_in', P + 'vilnius', 1), ('related_to', T + 'secular-jews', 2)]),
]
# The page of 69791 has a name of Beta Israel in its title that the community refuses.
LABELS = {'69791': 'Meṣḥafe Se‘atāt, a horologion of Beta Israel, translated by Joseph Halévy (1875)'}
BOOKS = '64574 20885 22300 2846 2848 2850 31960 32722 38327 43056 48890 54045 56048 56444 57911 58245 62562 67667 70401 70865 73092 15921 41547 15729 14981 43057 43337 43900'.split()
# Who keeps a feast, by the source that says so: community, source, place in it, feasts. A community that no source names here is not on file.
FRIED = 'the chapters on the festivals and the fasts, and the calendar at the end, lines 11106–11960 and 14365–14472 of the text file'
KEEPS = {
 'judaism': [((slug('73092'), FRIED), 'rosh-hashanah fast-of-gedaliah yom-kippur sukkot shemini-atzeret hanukkah tenth-of-tevet tu-bishvat fast-of-esther purim shushan-purim fast-of-the-firstborn passover second-passover lag-baomer shavuot seventeenth-of-tammuz tisha-bav tu-bav selichot shabbat')],
 'karaite-judaism': [(('source/karaite-calendar-2026', 'pp. 66–67'), 'rosh-hashanah yom-kippur sukkot shemini-atzeret tenth-of-tevet purim passover shavuot')],
 'samaritans': [((slug('14981'), 'p. 33 of the edition, line 1322 of the text file'), 'passover')],
 'beta-israel': [(('source/article-73c8da00f3db', 'p. 5'), 'sigd yom-kippur')],
}
# Whose own words a source holds. The books and pages were written by members, for their own community.
INSIDE = {
 slug('62562'): ['spanish-and-portuguese-jews', 'sephardi-jews'], slug('20885'): ['lithuanian-jews', 'ashkenazi-jews'], slug('32722'): ['reform-judaism'], slug('48890'): ['conservative-judaism'],
 slug('73092'): ['judaism'], slug('54045'): ['orthodox-judaism'], slug('22300'): ['reconstructionist-judaism'], slug('67667'): ['secular-jews'], slug('2846'): ['pharisees'],
 'source/article-fd6ee018b1fe': ['beta-israel'], 'source/opensiddur-33113': ['spanish-and-portuguese-jews'], 'source/opensiddur-30274': ['cochin-jews'], 'source/opensiddur-68587': ['romaniote-jews'],
 'source/opensiddur-50717': ['judaism'], 'source/opensiddur-69791': ['beta-israel'], 'source/karaite-haggadah-2014': ['karaite-judaism'], 'source/karaite-calendar-2026': ['karaite-judaism'],
}
CITED = [
 {'id': 'source/karaite-haggadah-2014', 'kind': 'book', 'label': 'Passover Haggadah According to the Custom of the Karaite Jews', 'desc': 'The Karaite Jews of America, Daly City, 2014', 'lic': 'link-only', 'url': 'https://www.karaites.org/uploads/7/4/1/3/7413835/new_haggadah_kja-_no_pic.pdf', 'publisher': 'The Karaite Jews of America'},
 {'id': 'source/karaite-calendar-2026', 'kind': 'document', 'label': 'Karaite calendar for 2026 and 2027', 'desc': 'The Religious Council of Universal Karaite Judaism, Ramla', 'lic': 'link-only', 'url': 'https://www.kjuonline.ch/post/karaite-jewish-calendar-2026-2027', 'publisher': 'Universal Karaite Judaism'},
]
MIXED = {'33113': 'cc0', '46325': 'cc0', '50717': 'cc0', '69791': 'cc0', '30274': 'cc-by-sa', '68587': 'cc-by-sa'}
LANGS = {'he': 'he', 'yi': 'yi', 'am': 'am'}
# Yiddish and Amharic names stand only where the community speaks the language. A Hebrew name of Wikidata is left out where it names something else, or is a name that others gave.
YIDDISH = {'judaism', 'ashkenazi-jews', 'lithuanian-jews', 'haredi-judaism', 'hasidism', 'breslov', 'satmar', 'jewish-labour-bund'}
NO_HEBREW = {'lithuanian-jews', 'jews-of-himyar', 'black-hebrew-israelites', 'african-hebrew-israelites', 'crypto-jews'}


def entities(numbers):
    """The entries of Wikidata, and the file each stands in."""
    out = {}
    for k in range(48):
        if len(out) == len(numbers):
            break
        path = f'wikidata/entities/part-{k:05d}.jsonl.gz'
        with gzip.open(harvest(path), 'rt', encoding='utf-8') as fh:
            for l in fh:
                m = [n for n in numbers if f'"{n}"' in l]
                if not m:
                    continue
                d = json.loads(l)
                e = d.get('entity', d)
                if e.get('id') in numbers:
                    out[e['id']] = (path, e)
    missing = set(numbers) - set(out)
    if missing:
        raise SystemExit(f'no entry of Wikidata for {sorted(missing)}')
    return out


def prayer(post, begin, end):
    d = json.loads(harvest(f'texts/opensiddur/{post}.json').read_text())
    text = html.unescape(re.sub(r'<[^>]+>', ' ', d['content_raw']))
    return cut(text, begin, end, f'prayer {post}')[1]


def prayer_row(post, manifest):
    d = manifest[f'texts/opensiddur/{post}.json']
    return {'id': f'source/opensiddur-{post}', 'kind': 'web-page', 'label': LABELS.get(str(post)) or re.sub(r'\s+', ' ', html.unescape(d['title']).replace('\U0001F4D6', '')).strip(' ;'), 'desc': 'A page of the Open Siddur Project', 'lic': MIXED[post], 'url': d['source_url'], 'publisher': 'The Open Siddur Project'}


def main():
    manifest = {}
    for l in ''.join(harvest(f'manifests/harvest_manifest-{m}.jsonl').read_text() for m in ('samples', 'git', 'documents')).splitlines():
        d = json.loads(l)
        manifest[d['local_path']] = d
    ent = entities({r[3] for r in C + [g[:4] for g in GROUPS] if r[3]})
    ties = {r['id'][6:]: r['src'][-1] for r in json.loads((ROOT / 'ingest' / 'selected' / 'places.json').read_text())['records'] if r['id'].startswith(P)}
    records, articles, posts = [], set(), set()
    rows = [('tradition', *r[:5], None, *r[5:]) for r in C] + [('group', *r) for r in GROUPS]
    for cls, s, kind, label, q, desc, tie, dsrc, sources, said, places, rel in rows:
        src, words = [], {}
        rec = {'id': f'{cls}/{s}'}
        if q:
            path, e = ent[q]
            rec['file'] = path
            src.append({'id': 'source/wikidata', 'loc': f'{q}, revision {e["lastrevid"]}', 'url': f'https://www.wikidata.org/w/index.php?title={q}&oldid={e["lastrevid"]}'})
        for x in sources:
            n = len(src)
            if x[0] == 'q':
                w, loc = quote(*x[1:])
                words[n] = w
                src.append({'id': slug(x[1]), 'line': ZIP, 'loc': loc, 'url': f'https://www.gutenberg.org/ebooks/{x[1]}'})
                if not q and n == 0:
                    rec['file'] = ZIP
                    del src[n]['line']
            elif x[0] == 'a':
                articles.add(x[1])
                src.append({'id': f'source/article-{x[1]}', 'loc': x[2]})
            elif x[0] == 'o':
                posts.add(x[1])
                words[n] = prayer(*x[1:])
                src.append({'id': f'source/opensiddur-{x[1]}', 'line': f'texts/opensiddur/{x[1]}.json', 'loc': 'the text of the page', 'url': manifest[f'texts/opensiddur/{x[1]}.json']['source_url']})
            else:
                src.append({'id': x[1], 'loc': x[2]})
        rec.update({'kind': kind, 'label': label})
        if q:
            names = []
            for k, lang in LANGS.items():
                if (k == 'yi' and s not in YIDDISH) or (k == 'he' and s in NO_HEBREW) or (k == 'am' and s != 'beta-israel'):
                    continue
                t = (e['labels'].get(k) or {}).get('value')
                if t and re.search(r'[\u0590-\u05ff\u1200-\u137f]', t) and not re.search(r'[\u0400-\u04ff\u0600-\u06ff]', t):
                    names.append({'t': t, 'lang': lang, 's': 0})
            if names:
                rec['names'] = names
        if desc:
            rec['desc'] = desc
            rec['x'] = {'s': {'desc': dsrc, **({'tie': len(src) - 1} if tie else {})}}
        if tie:
            rec['tie'] = tie
        if said:
            rec['said'] = [{'k': k, **({'by': by} if by else {}), 't': t or words[n], 's': n} for k, n, by, t in said]
        edges = [[r[0], r[1], {'s': r[2], **({'basis': r[3]} if len(r) > 3 else {})}] for r in rel]
        for p in places:
            # "place#n": the row n of this record says it; else the source that ties the place to the museum.
            p, _, n = p.partition('#')
            if not n:
                t = ties[p]
                same = [i for i, x in enumerate(src) if x['id'] == t['id'] and x.get('loc') == t['loc']]
                if not same:
                    src.append(t)
                n = same[0] if same else len(src) - 1
            edges.append(['lived_in', P + p, {'s': int(n)}])
        for (sid, loc), feasts in KEEPS.get(s, []):
            src.append({'id': sid, 'loc': loc})
            if sid.startswith('source/article-'):
                articles.add(sid[15:])
            edges += [['keeps', 'feast/' + f, {'s': len(src) - 1}] for f in feasts.split()]
        rec['rel'] = edges
        if not rec['rel']:
            del rec['rel']
        rec['src'] = src
        records.append(rec)
    for s, label, a, b, desc, tie, n, loc, rel in PEOPLE:
        rec = {'id': 'person/' + s, 'file': ZIP, 'kind': 'person', 'label': label, 'desc': desc, 'tie': tie}
        if a:
            rec['start'], rec['end'] = {'y': a}, {'y': b}
        rec['rel'] = [[p, t] for p, t in rel]
        rec['src'] = [{'id': slug(n), 'loc': loc, 'url': f'https://www.gutenberg.org/ebooks/{n}'}]
        records.append(rec)
    for s, label, desc, tie, post, rel in PRAYERS:
        records.append({'id': 'person/' + s, 'unfiled': 'Only the name of the author and the year of the prayer were taken from the page of the Open Siddur Project.', 'kind': 'person', 'label': label, 'desc': desc, 'tie': tie, 'rel': [[p, t] for p, t in rel],
                        'src': [{'id': f'source/opensiddur-{post}', 'loc': 'the head of the page'}]})
    write_list('communities', 'The communities, and the people whose words stand on their pages (R-04). Names of Wikidata; words from the named books, prayers and studies.', records)
    articles.add('78f9a554ace1')  # Sigd, cited by feasts.py
    rows = book_rows(BOOKS) + article_rows(sorted(articles)) + [prayer_row(p, manifest) for p in sorted(posts)] + CITED
    for r in rows:
        if r['id'] in INSIDE:
            r['inside'] = [T + t for t in INSIDE[r['id']]]
    add(rows)


if __name__ == '__main__':
    main()
