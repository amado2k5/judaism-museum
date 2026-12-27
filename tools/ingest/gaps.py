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
