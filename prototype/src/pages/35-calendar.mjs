// Around the year: the months, one festival, and the month of today.
import { html, page, voice, ph, src, CLDR } from '../chrome.mjs';
import { slug, tt, wd, sentence, leads, ownNames, moves, list, table, namesOf, ownOf, HOME } from '../words.mjs';

const Y = ['/calendar/', 'Calendar'];

/** The months of Hebrew years as this build's Intl data has them. The days are counted one by one from a fixed
 *  civil day, never from the clock. */
function years(wanted) {
  const f = (loc, o) => new Intl.DateTimeFormat(loc, { timeZone: 'UTC', ...o });
  const en = f('en-u-ca-hebrew', { month: 'long' }), he = f('he-u-ca-hebrew', { month: 'long' }), yr = f('en-u-ca-hebrew', { year: 'numeric' });
  const out = Object.fromEntries(wanted.map((y) => [y, []]));
  for (let i = 0; i < 800; i++) {
    const d = new Date(Date.UTC(2025, 8, 1 + i, 12)); const list = out[parseInt(yr.format(d), 10)]; if (!list) continue;
    const name = en.format(d); const last = list[list.length - 1];
    if (!last || last.en !== name) list.push({ en: name, he: he.format(d), days: 1 }); else last.days++;
  }
  return out;
}

export default function (ctx) {
  const S = ctx.content('records').records.find((r) => r.kind === 'festival');
  const data = years([5786, 5787]); const A = data[5786], B = data[5787];
  if (A.length !== 12 || B.length !== 13) throw new Error(`the calendar data changed: ${A.length} and ${B.length} months`);
  const extra = B.filter((m) => !A.some((a) => a.en === m.en)), gone = A.filter((m) => !B.some((b) => b.en === m.en));
  const words = (ms) => ms.map((m, i) => html`${i ? ' and ' : ''}${m.en} ${tt(m.he, 'he')}`);
  const calSrc = () => src({ title: `Names and lengths of the months: ${CLDR}`, checked: false });

  const year = () => html`
<section class="band mid"><h1>The calendar</h1>
<p class="lede">The months of the Hebrew year. In this data the number of the year changes with ${A[0].en}, so the list begins there.</p></section>
<section class="band" aria-labelledby="h-months"><h2 id="h-months" class="vh">The months</h2>
<ol class="months">
${A.map((m, i) => html`<li id="${slug(m.en)}"><h3>${tt(m.he, 'he')} <span>${m.en}</span></h3>${i === 0 ? html`<p><a href="/calendar/sukkot/">Sukkot</a> ${tt(S.names_own.he, 'he')}</p><p class="note">From day 15, as the record states. ${ph('its other days', 'not harvested yet')}</p>` : html`<p>${ph('its days', 'not harvested yet')}</p>`}</li>`)}
</ol>
<div class="mid">${calSrc()}
<p class="note">The data writes “${A[0].en}”. The record of Sukkot writes “Tishrei”. It is the same month in two spellings.</p></div></section>
<section class="band mid" aria-labelledby="h-leap"><h2 id="h-leap">A year with a month more</h2>
${voice('record', html`<b>The calendar data</b>`, html`<p>In this data the year 5786 has ${A.length} months, and the year 5787 has ${B.length}. In 5787, ${words(extra)} stand where 5786 has ${words(gone)}.</p>${calSrc()}`)}
<p>${ph('why some years have a month more, and how the years are chosen', 'no source on the reckoning of the calendar is harvested yet')}</p>
<p><a class="btn go" href="/month/">The month of today</a> <a class="btn" href="/questions/">Ask</a></p></section>`;

  const names = [...new Map([...A, ...B].map((m) => [m.en, m])).values()];
  const len = (ms, n) => ms.find((m) => m.en === n)?.days;
  const order = B.flatMap((m) => m.en === extra[0].en ? [...gone, m] : [m]);
  if (order.length !== names.length) throw new Error('a month was lost in the table');
  const month = () => html`
<section class="band mid"><p class="kick">The calendar</p><h1>The month of today</h1>
<p class="today" data-ui="calendars" data-cals="hebrew,gregorian" data-names='{"hebrew":"Hebrew calendar","gregorian":"Civil calendar"}'>With scripts on, today’s date in the Hebrew calendar stands here. Without them, the names of the months stand below.</p>
<p class="note">Your browser computes this date from the clock of your device. Nobody has compared it with a printed Jewish calendar yet. ${ph('from what hour the Jewish day is counted, with its source', 'no source for the reckoning of the day is harvested yet')}</p></section>
<section class="band mid" aria-labelledby="h-names"><h2 id="h-names">The months by name</h2>
${table('The months in two years', 'The months in two years, one after the other, with the days that the calendar data gives to each. A dash means that the year has no month of that name.', ['Month', 'In Hebrew', 'Days in 5786', 'Days in 5787'],
    order.map((m) => html`<tr><th scope="row"><a href="/calendar/#${slug(gone.concat(extra).some((x) => x.en === m.en) ? gone[0].en : m.en)}">${m.en}</a></th><td>${tt(m.he, 'he')}</td><td>${len(A, m.en) ?? '–'}</td><td>${len(B, m.en) ?? '–'}</td></tr>`))}
${calSrc()}
<p>${ph('what begins and ends a month, and why some have 29 days and some 30', 'no source on the reckoning of the calendar is harvested yet')}</p>
${moves('/')}</section>`;

  const sukkot = () => html`
<section class="band mid"><p class="kick">A festival · ${A[0].en} ${tt(A[0].he, 'he')}</p><h1>Sukkot</h1>${ownNames(S)}
${moves(`/calendar/#${slug(A[0].en)}`)}</section>
<section class="band mid" aria-labelledby="h-rec"><h2 id="h-rec">What the record states</h2>
${sentence(S, { big: true })}${wd(S)}
${leads()}</section>
<section class="band mid" aria-labelledby="h-text"><h2 id="h-text">What the texts tell</h2>
${voice('tells', html`<b>${ph('the verses of the Torah on this festival, with their numbers', 'these verses are not harvested yet')}</b>`, html`<p>${ph('the verses in Hebrew, with a named translation', 'only two passages of the Torah are harvested so far')}</p>`)}</section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Still to come</h2>
${list(ph('how communities keep the festival, each in its own words', 'no source from any community is harvested yet'),
    ph('whether every community counts the same number of days', 'no source from any community is harvested yet'),
    ph('what children, women and men do in these days, at home and in the synagogue', 'no source is harvested yet'),
    ph('its songs and readings, with sound', 'no recording is harvested yet'),
    ph('its dates in the civil calendar', 'the calendar arithmetic is not compared with a printed calendar yet'))}</section>`;

  return {
    pages: {
      '/calendar/': () => page({ path: '/calendar/', title: 'The calendar', desc: 'The months of the Hebrew year by name, and the days that this prototype holds.', crumb: [HOME, Y], body: year() }),
      '/month/': () => page({ path: '/month/', title: 'The month of today', desc: 'Today in the Hebrew calendar, and the names of the months.', crumb: [HOME, Y, ['/month/', 'The month']], body: month() }),
      '/calendar/sukkot/': () => page({ path: '/calendar/sukkot/', title: 'Sukkot', desc: 'Sukkot: its names in three languages, what the record states, and what is still to come.', crumb: [HOME, Y, ['/calendar/sukkot/', 'Sukkot']], body: sukkot() }),
    },
    records: [
      { url: '/calendar/sukkot/', title: 'Sukkot', kind: 'Festival', desc: 'a festival in the month of Tishri', own: ownOf(S), names: [...namesOf(S), 'Feast of Tabernacles', 'Feast of Booths'] },
      ...A.map((m) => ({ url: `/calendar/#${slug(m.en)}`, title: m.en, kind: 'Month', desc: '', own: [['he', m.he]], names: [m.en, m.he, ...(m === A[0] ? ['Tishrei'] : []), ...(m.en === gone[0].en ? extra.flatMap((x) => [x.en, x.he]) : [])] })),
    ],
  };
}
