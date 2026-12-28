"""Compare the museum's days with published festival dates, outside Israel."""
from datetime import date
from pathlib import Path
import json

CALENDARS = Path(__file__).resolve().parents[2] / 'calendars'
# Dates read in the Canadian Jewish Archives table for 2026–2030.
# Each entry is the first day of observance. For a range, include the last day.
ARCHIVE = {
    'rosh-hashanah': ['09-12/09-13','10-02/10-03','09-21/09-22','09-10/09-11','09-28/09-29'],
    'yom-kippur': ['09-21','10-11','09-30','09-19','10-07'],
    'sukkot': ['09-26/10-02','10-16/10-22','10-05/10-11','09-24/09-30','10-12/10-18'],
    'shemini-atzeret': ['10-04','10-24','10-13','10-02','10-20'],
    'hanukkah': ['12-05/12-12','12-25/01-01','12-13/12-20','12-02/12-09','12-21/12-28'],
    'passover': ['04-02/04-09','04-22/04-29','04-11/04-18','04-01/04-07','04-19/04-25'],
    'shavuot': ['05-22/05-23','06-11/06-12','05-31/06-01','05-20/05-21','06-07/06-08'],
    'tu-bishvat': ['02-02','01-23','02-12','01-31','01-19'],
    'purim': ['03-03','03-23','03-12','03-01','03-19'],
    'lag-baomer': ['05-05','05-25','05-14','05-03','05-21'],
    'tisha-bav': ['07-23','08-12','08-01','07-21','08-08'],
}
# The calendar describes the evening before the first day. Use the first daytime date.
CHABAD = {
    'fast-of-gedaliah': ['10-04','09-24','09-12'],
    'fast-of-esther': ['03-22','03-09','02-28'],
    'second-passover': ['05-21','05-10','04-29'],
    'seventeenth-of-tammuz': ['07-22','07-11','07-01'],
    'tu-bav': ['08-18','08-07','07-27'],
}
# Chabad's dedicated pages give the evening of the first day and the last day.
CHABAD_LONG = {
    'passover': ['04-22/04-29','04-11/04-18','03-31/04-07','04-18/04-25'],
    'tisha-bav': ['08-12','08-01','07-22','08-08','07-29'],
}

def compare(slug, values, start, name):
    file = CALENDARS / (slug + '.json')
    table = json.loads(file.read_text())
    days = {int(r['on'][:4]):r for r in table['days'] if r.get('where')!='Israel'}
    matches, differences = 0, []
    for year, value in enumerate(values, start):
        if year not in days:
            continue
        row = days[year]
        observed = row.get('until', row['on'])[5:] if slug == 'shemini-atzeret' else row['on'][5:]
        if '/' in value:
            observed += '/' + row['until'][5:]
        if value == observed:
            matches += 1
        else:
            differences.append(year)
    summary = f'{name}, outside Israel: {matches+len(differences)} observances compared, {len(differences)} differ.'
    if differences:
        summary += ' The difference is in ' + ', '.join(map(str,differences)) + '.'
    table['tested'] = [v for v in table['tested'] if not v.startswith(name)] + [summary]
    if slug in ('passover','tisha-bav'):
        note = ('In 2029 the Canadian table gives 1 April for the first day. Chabad gives the evening of 30 March, so the first day is 31 March. In 2030 the Canadian table starts on 19 April. Chabad gives the evening of 17 April, so the first day is 18 April.' if slug=='passover' else 'In 2029 the Canadian table gives 21 July. Chabad gives the evening of 21 July through 22 July. The fast is postponed for the Sabbath.')
        if note not in table['limits']:
            table['limits'].append(note)
    file.write_text(json.dumps(table,ensure_ascii=False,indent=1)+'\n')
    print(slug, summary)
if __name__ == '__main__':
    for slug, dates in ARCHIVE.items():
        compare(slug, dates, 2026, 'Canadian Jewish Archives, 2026–2030')
    for slug, dates in CHABAD.items():
        compare(slug, dates, 2027, 'Chabad, 2027–2029')

    for slug, dates in CHABAD_LONG.items():
        compare(slug, dates, 2027, 'Chabad, 2027–' + str(2026+len(dates)))
