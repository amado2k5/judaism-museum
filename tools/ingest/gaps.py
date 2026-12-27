"""Writes into schema/gaps.json which records of the museum answer a row of the must-have list, or why none does.
Each order adds its own rows to HAS and LEFT. A row with a record loses its reason. Run: python3 tools/ingest/gaps.py"""
import json
from common import ROOT

P = lambda *s: ['place/' + x for x in s]
HAS = {
 'axis/regions/the-land-of-israel-and-palestine': P('jerusalem', 'hebron', 'tiberias', 'safed', 'jaffa', 'acre', 'nablus'),
 'axis/regions/babylonia-iran-central-asia': P('babylon', 'baghdad', 'mosul', 'hamadan', 'isfahan', 'shiraz', 'samarkand'),
 'axis/regions/arabia-and-yemen': P('khaybar', 'sanaa', 'aden'),
 'axis/regions/egypt-and-north-africa': P('elephantine', 'cairo', 'alexandria', 'kairouan', 'tunis', 'algiers', 'fes', 'essaouira'),
 'axis/regions/ethiopia-and-sub-saharan-africa': P('gondar', 'addis-ababa', 'johannesburg'),
 'axis/regions/iberia': P('toledo', 'cordoba', 'granada', 'barcelona', 'girona', 'lisbon'),
 'axis/regions/italy-and-greece': P('rome', 'palermo', 'venice', 'livorno', 'corfu', 'thebes', 'rhodes'),
 'axis/regions/the-ottoman-lands-and-the-balkans': P('istanbul', 'thessaloniki', 'izmir', 'edirne', 'aleppo', 'damascus'),
 'axis/regions/france-germany-britain-the-low-countries': P('narbonne', 'lunel', 'marseille', 'troyes', 'worms', 'mainz', 'speyer', 'cologne', 'hamburg', 'berlin', 'amsterdam', 'london'),
 'axis/regions/eastern-europe': P('krakow', 'vilnius', 'odesa', 'medzhybizh', 'uman', 'trakai', 'feodosiya'),
 'axis/regions/the-caucasus': P('qirmizi-qesebe', 'oguz', 'baku', 'nalchik', 'akhaltsikhe'),
 'axis/regions/india': P('kochi', 'kodungallur', 'mumbai', 'kolkata'),
 'axis/regions/china': P('kaifeng', 'harbin', 'shanghai'),
 'axis/regions/north-america': P('new-york-city', 'newport', 'charleston', 'cincinnati', 'montreal'),
 'axis/regions/latin-america-and-the-caribbean': P('recife', 'willemstad', 'paramaribo', 'kingston', 'buenos-aires'),
 'axis/regions/australia-and-new-zealand': P('sydney', 'melbourne', 'perth'),
}
LEFT = {}
T = lambda *s: ['tradition/' + x for x in s]
F = 'family/'
MID = F + 'mizrahi-and-other-communities-of-the-middle'
HAS |= {
 F + 'ashkenazi': T('ashkenazi-jews', 'lithuanian-jews'),
 F + 'ashkenazi/the-rhineland-worms-speyer-mainz': T('ashkenazi-jews') + P('worms', 'speyer', 'mainz'),
 F + 'ashkenazi/poland-and-lithuania': T('lithuanian-jews') + P('krakow', 'vilnius'),
 F + 'sephardi': T('sephardi-jews', 'spanish-and-portuguese-jews', 'crypto-jews'),
 F + 'sephardi/jews-of-medieval-spain-and-portugal': T('sephardi-jews') + P('toledo', 'cordoba', 'granada', 'barcelona', 'girona', 'lisbon'),
 F + 'sephardi/the-ottoman-lands-salonica-istanbul-izmir-sarajevo': T('sephardi-jews') + P('thessaloniki', 'istanbul'),
 F + 'sephardi/the-western-sephardim-amsterdam-london-hamburg-curacao': T('spanish-and-portuguese-jews') + P('amsterdam'),
 F + 'sephardi/conversos-and-crypto-jews-belmonte': T('crypto-jews'),
 MID: T('iraqi-jews', 'kurdistani-jews', 'iranian-jews', 'syrian-jews', 'yemenite-jews', 'bukharan-jews', 'mountain-jews', 'georgian-jews'),
 MID + '/iraq-and-kurdistan': T('iraqi-jews', 'kurdistani-jews'),
 MID + '/iran': T('iranian-jews'),
 MID + '/syria-and-aleppo': T('syrian-jews'),
 MID + '/yemen-and-aden': T('yemenite-jews'),
 MID + '/bukhara': T('bukharan-jews'),
 MID + '/mountain-jews-of-the-caucasus': T('mountain-jews'),
 MID + '/georgia': T('georgian-jews'),
 F + 'north-africa-and-egypt': T('moroccan-jews', 'algerian-jews', 'tunisian-jews', 'libyan-jews', 'egyptian-jews', 'amazigh-speaking-jews'),
 F + 'north-africa-and-egypt/morocco-algeria-tunisia-djerba-libya': T('moroccan-jews', 'algerian-jews', 'tunisian-jews', 'libyan-jews'),
 F + 'north-africa-and-egypt/egypt-and-the-cairo-geniza': T('egyptian-jews', 'damascus-covenant'),
 F + 'north-africa-and-egypt/amazigh-speaking-jews': T('amazigh-speaking-jews'),
 F + 'italkim-and-romaniote': T('italian-jews', 'romaniote-jews'),
 F + 'italkim-and-romaniote/rome-and-the-italian-rite': T('italian-jews') + P('rome'),
 F + 'italkim-and-romaniote/venice-and-its-ghetto': P('venice'),
 F + 'italkim-and-romaniote/the-romaniotes-of-greece-ioannina': T('romaniote-jews'),
 F + 'beta-israel': T('beta-israel'),
 F + 'india-and-east-asia': T('cochin-jews', 'bene-israel', 'baghdadi-jews', 'kaifeng-jews') + ['group/jewish-refugees-in-shanghai'],
 F + 'india-and-east-asia/cochin': T('cochin-jews'),
 F + 'india-and-east-asia/bene-israel': T('bene-israel'),
 F + 'india-and-east-asia/baghdadi-jews-of-bombay-calcutta-rangoon-and': T('baghdadi-jews'),
 F + 'india-and-east-asia/kaifeng': T('kaifeng-jews'),
 F + 'india-and-east-asia/refugees-in-shanghai': ['group/jewish-refugees-in-shanghai'],
 F + 'karaites': T('karaite-judaism', 'crimean-karaites'),
 F + 'karaites/karaites-of-egypt-israel-and-america': T('karaite-judaism'),
 F + 'karaites/the-karaim-of-crimea-and-lithuania-in': T('crimean-karaites'),
 F + 'samaritans': T('samaritans'),
 F + 'samaritans/mount-gerizim-and-holon-their-torah-and': T('samaritans') + P('nablus'),
 F + 'orthodox-and-haredi': T('orthodox-judaism', 'haredi-judaism'),
 F + 'orthodox-and-haredi/modern-orthodox': T('modern-orthodox-judaism'),
 F + 'orthodox-and-haredi/the-lithuanian-yeshiva-world': T('lithuanian-jews'),
 F + 'orthodox-and-haredi/mussar': T('musar-movement'),
 F + 'orthodox-and-haredi/religious-zionists': T('religious-zionism'),
 F + 'hasidism': T('hasidism'),
 F + 'hasidism/the-baal-shem-tov-and-the-early': T('hasidism') + ['person/baal-shem-tov'],
 F + 'hasidism/chabad-breslov-satmar-ger-belz-and-other': T('chabad', 'breslov', 'satmar'),
 F + 'hasidism/its-opponents-in-their-own-words': T('mitnagdim'),
 F + 'reform-liberal-and-progressive': T('reform-judaism'),
 F + 'reform-liberal-and-progressive/germany-britain-the-united-states-and-the': T('reform-judaism'),
 F + 'conservative-and-masorti': T('conservative-judaism'),
 F + 'conservative-and-masorti/the-historical-school-the-united-states-israel': T('conservative-judaism') + ['person/solomon-schechter'],
 F + 'reconstructionist-renewal-and-humanistic': T('reconstructionist-judaism', 'jewish-renewal', 'humanistic-judaism'),
 F + 'reconstructionist-renewal-and-humanistic/kaplans-circle': T('reconstructionist-judaism') + ['person/mordecai-kaplan'],
 F + 'reconstructionist-renewal-and-humanistic/havurot-and-renewal': T('jewish-renewal'),
 F + 'reconstructionist-renewal-and-humanistic/secular-humanistic-judaism': T('humanistic-judaism'),
 F + 'secular-and-cultural-jews': T('secular-jews'),
 F + 'secular-and-cultural-jews/the-bund-and-yiddish-culture': ['group/jewish-labour-bund'],
 F + 'secular-and-cultural-jews/hebrew-culture': ['person/ahad-haam'],
 F + 'secular-and-cultural-jews/people-of-jewish-descent-without-belief': T('secular-jews'),
 F + 'emerging-and-returning-communities': T('abayudaya', 'igbo-jews', 'lemba', 'bnei-menashe'),
 F + 'emerging-and-returning-communities/abayudaya-of-uganda': T('abayudaya'),
 F + 'emerging-and-returning-communities/lemba': T('lemba'),
 F + 'emerging-and-returning-communities/igbo-jews': T('igbo-jews'),
 F + 'emerging-and-returning-communities/bnei-menashe': T('bnei-menashe'),
 F + 'membership-disputed': T('black-hebrew-israelites', 'african-hebrew-israelites'),
 F + 'membership-disputed/black-hebrew-israelites-and-the-african-hebrew': T('black-hebrew-israelites', 'african-hebrew-israelites'),
 F + 'groups-of-the-past': T('pharisees', 'sadducees', 'essenes', 'therapeutae', 'damascus-covenant', 'jews-of-elephantine', 'hellenistic-jews-of-alexandria', 'jews-of-himyar', 'khazars', 'sabbatians', 'frankists'),
 F + 'groups-of-the-past/pharisees-sadducees-essenes-the-qumran-community-the': T('pharisees', 'sadducees', 'essenes', 'therapeutae', 'damascus-covenant'),
 F + 'groups-of-the-past/elephantine-and-leontopolis': T('jews-of-elephantine') + P('elephantine'),
 F + 'groups-of-the-past/himyar': T('jews-of-himyar'),
 F + 'groups-of-the-past/the-khazars-with-the-dispute-about-the': T('khazars'),
 F + 'groups-of-the-past/the-sabbatians-and-frankists': T('sabbatians', 'frankists'),
 F + 'groups-of-the-past/hellenistic-jews-of-alexandria': T('hellenistic-jews-of-alexandria'),
}
LEFT |= {
 F + 'ashkenazi/germany-bohemia-austria-hungary': 'Not chosen in this order: the small communities came first. The books of Graetz on the disk carry it.',
 F + 'ashkenazi/romania-ukraine-russia': 'Not chosen in this order: the small communities came first. The books of Dubnow on the disk carry it.',
 F + 'ashkenazi/western-yiddish-and-eastern-yiddish-worlds': 'Not chosen in this order. A history of Yiddish literature by Leo Wiener stands in the harvest.',
 F + 'sephardi/the-expulsions-and-after': 'It is an event and needs a page of the hard subjects, with its documents. The Decree of Granada stands in the harvest.',
 MID + '/afghanistan': 'No source of the harvest that was opened tells of these communities; Wikidata holds only the name.',
 F + 'beta-israel/ethiopia-before-the-migrations-the-orit-in': 'The page of Beta Israel names their book of hours. No text of the Orit in Geez with a settled licence stands in the harvest.',
 F + 'beta-israel/in-israel-today': 'Not chosen in this order. Studies on it stand in the harvest and may be cited.',
 F + 'orthodox-and-haredi/sephardi-haredim': 'The studies of the harvest name this group only in passing.',
 F + 'emerging-and-returning-communities/descendants-of-conversos-in-latin-america': 'No source of the harvest that was opened tells of them.',
 F + 'membership-disputed/messianic-jews-each-its-own-page-with': 'The page has to give the words of both sides. The one study of the harvest gives only the words of Messianic Jews in Jerusalem.',
 F + 'membership-disputed/patrilineal-descent-and-conversion-each-movement-in': 'No text of the movements on this question stands in the harvest.',
}

# --- R-07: the objects
A = 'axis/arts/'
HAS |= {
 A + 'synagogues-from-dura-and-beth-alpha-to': ["object/regensburg-synagogue-met-336256", "object/the-synagogue-met-371737", "object/synagogue-in-jerusalem-met-679878", "object/synagogue-in-london-met-744859", "object/purim-in-the-portuguese-synagogue-met-848465", "object/portuguese-synagogue-at-amsterdam-walters-13459", "object/interior-of-a-synagogue-cleveland-111691", "object/synagogue-courtyard-vilnius-cleveland-290521", "object/synagogue-in-new-york-nga-56983"],
 A + 'mosaics-micrography-illuminated-haggadot-and-ketubot': ["object/hebrew-bible-castile-met-773026", "object/ketubah-kashan-met-921046"],
 A + 'torah-scrolls-crowns-pointers-ark-curtains-wimpels': ["object/torah-crown-met-239512", "object/torah-finials-tiflis-met-239519", "object/torah-binder-met-633650", "object/torah-finials-venice-met-666301", "object/torah-ark-curtain-mantua-met-849457", "object/torah-finials-galicia-met-903518", "object/torah-pointer-met-921045", "object/torah-ark-curtain-chios-met-931405", "object/door-of-a-torah-ark-walters-18422", "object/torah-scroll-walters-37519"],
 A + 'cemeteries-and-tombstones': ["object/ossuary-walters-22346", "object/jewish-cemetery-outside-amsterdam-nga-109791"],
 A + 'theatre-film-painting-photography': ["object/the-jewish-boy-cleveland-145159", "object/synagogue-courtyard-vilnius-cleveland-290521", "object/grandmother-at-ellis-island-artic-118849", "object/sketch-of-a-polish-jew-nga-178000"],
}
LEFT |= {
 A + 'nusach-cantillation-piyyut-hazzanut-niggunim-klezmer-ladino': 'The tables of the museums hold shofars and no recordings. No recording with a settled licence was opened.',
}

# --- R-06: the feasts
B = 'axis/practice/'
FE = lambda *n: ['feast/' + x for x in n]
HAS |= {
 B + 'shabbat': FE('shabbat') + ['practice/weekly-torah-reading'],
 B + 'the-year-rosh-hashanah-yom-kippur-sukkot': FE('rosh-hashanah', 'yom-kippur', 'sukkot', 'hanukkah', 'purim', 'passover', 'shavuot', 'tisha-bav', 'sigd'),
}
LEFT |= {
 B + 'the-hebrew-calendar-and-its-computation': 'The tables of the feasts stand and were compared with other code. No source on the computation was written up in this order.',
}


def main():
    f = ROOT / 'schema' / 'gaps.json'
    d = json.loads(f.read_text())
    rows = {w['id']: w for w in d['wanted']}
    for i in [*HAS, *LEFT]:
        if i not in rows:
            raise SystemExit(f'no row {i}')
    for i, w in rows.items():
        if i in HAS:
            w['has'] = HAS[i]
            w.pop('left', None)
        elif i in LEFT:
            w['left'] = LEFT[i]
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    n = sum('has' in w for w in rows.values())
    print(f'schema/gaps.json: {len(rows)} rows, {n} with records, {sum("left" in w for w in rows.values())} with a reason, the rest open')


if __name__ == '__main__':
    main()
