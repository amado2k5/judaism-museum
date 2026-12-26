// Shared subjects: what more than one museum tells, and Jerusalem as this museum tells it.
import { html, page, voice, ph, src } from '../chrome.mjs';
import { tt, langName, scriptLang, moves, list, table, HOME } from '../words.mjs';

const S = ['/shared/', 'Shared subjects'];
const JER = '/shared/jerusalem/';
const MUSEUM = { judaism: 'this museum', christianity: 'the museum of Christianity', hinduism: 'the museum of Hinduism' };

export default function (ctx) {
  const rows = ctx.content('shared-subjects').rows;
  const P = ctx.content('places'), J = P.places.find((p) => p.sought === 'Jerusalem');
  const PAGE = { Jerusalem: [JER, 'Jerusalem'], 'The Holocaust': ['/questions/the-holocaust/', 'The Holocaust'], 'Samaritans, Karaites': ['/communities/karaites/', 'Karaites'], 'Beta Israel': ['/communities/beta-israel/', 'Beta Israel'], 'The Jews and the Christians of Kerala': ['/communities/#cochin-jews', 'Cochin Jews'] };
  const who = (r) => {
    if (r.subject === 'The Holocaust') return 'This museum. The museum of Christianity tells what churches and Christians did, and failed to do';
    if (r.subject === 'Jesus of Nazareth') return 'The museum of Christianity. This museum tells the history of Jewish views';
    if (/^none/.test(r.home) || /^each its own/.test(r.home)) return 'Each museum has a full page of its own';
    if (/tells the victims/.test(r.home)) return 'This museum tells the history of the victims. The museum of Christianity tells the teaching and its authors';
    const home = Object.keys(MUSEUM).find((k) => r.home === k); if (!home) throw new Error('unknown home: ' + r.home);
    const other = Object.keys(MUSEUM).filter((k) => k !== home && r.also.includes(k));
    return html`${home === 'judaism' ? 'This museum' : 'The museum of Christianity'}${other.length ? html`. ${other.map((k) => MUSEUM[k]).join(' and ').replace(/^t/, 'T')} ${other.length > 1 ? 'have' : 'has'} a page of its own` : ''}`;
  };
  const sisters = () => html`
<div class="sides">
<div class="voice"><div class="who"><b>The museum of Christianity</b></div><p>It tells the city as Christians hold it. ${ph('a link to its page', 'that museum has no public address yet')}</p></div>
<div class="voice"><div class="who"><b>Islam</b></div><p>Islam’s own account is told at <a href="https://islam.museum/">islam.museum</a>, in its own words. It is not retold here.</p></div>
</div>`;

  const landing = () => html`
<section class="band mid"><h1>Shared subjects</h1><p class="lede">Some subjects belong to more than one faith. No museum tells one faith’s account for another.</p>
<p>Islam’s view of any of these is told at <a href="https://islam.museum/">islam.museum</a>. This museum links to it and does not retell it.</p>
<p><a class="btn go" href="${JER}">Jerusalem</a></p></section>
<section class="band" aria-labelledby="h-list"><h2 id="h-list">Who tells what</h2>
${table('Who tells what', 'The plan of the sister museums, first version. It says where the full page of a subject stands. It says nothing about the subject itself.', ['Subject', 'Where it is told', 'Page here'],
    rows.map((r) => html`<tr><th scope="row">${r.subject}</th><td>${who(r)}</td><td>${PAGE[r.subject] ? html`<a href="${PAGE[r.subject][0]}">${PAGE[r.subject][1]}</a>` : ph('page to come', 'not built yet')}</td></tr>`))}
${src({ title: 'The list of shared subjects of the sister museums, first version, 26 December 2026' })}</section>`;

  const seen = new Set();
  const names = J.names.flatMap((n) => { const text = n.nameAttested, lat = n.nameTransliterated.split(', ')[0]; const key = `${n.nameLanguage}|${text}|${lat}`; if (seen.has(key)) return []; seen.add(key); return [{ lang: n.nameLanguage, text, lat }]; });
  const hebrewNames = names.filter((n) => (n.lang === 'hbo' || n.lang === 'heb') && /^Y/.test(n.lat));
  const others = names.filter((n) => !hebrewNames.includes(n)).sort((a, b) => (a.lang ? langName(a.lang) : '~').localeCompare(b.lang ? langName(b.lang) : '~', 'en'));
  const rowsOf = (l) => l.map((n) => html`<tr><th scope="row">${n.lat}</th><td>${n.text && scriptLang(n.text) ? tt(n.text, n.lang) : '–'}</td><td>${langName(n.lang)}${n.lang === 'hbo' && !/^Y/.test(n.lat) ? html` <small>(doubtful: the record gives the same name as Arabic too)</small>` : ''}</td></tr>`);
  const pl = () => src({ title: `Pleiades, place ${J.pleiades_id}`, where: J.uri, licence: P.source.license.replace(' (Pleiades)', ''), checked: false });
  const jerusalem = () => html`
<section class="band mid"><p class="kick">A shared subject</p><h1>Jerusalem</h1>
<p class="lede">This page is for Jerusalem as Judaism holds it. Its sister museums tell the city in their own words.</p>
<p>So far our files hold only names and a point on the map. Everything else is marked as still to come.</p></section>
<section class="band mid" aria-labelledby="h-he"><h2 id="h-he">Its name in Hebrew</h2>
<ul class="own">${[...new Set(hebrewNames.map((n) => n.lat))].map((l) => html`<li>${l} <small>${hebrewNames.filter((n) => n.lat === l).map((n) => langName(n.lang)).join(' and ')}, in Latin letters</small></li>`)}<li>${ph('the name in Hebrew letters', 'the record gives it in Latin letters only')}</li></ul>
${pl()}</section>
<section class="band mid" aria-labelledby="h-holds"><h2 id="h-holds">As Judaism holds it</h2>
${voice('tells', html`<b>${ph('the Tanakh on Jerusalem, verse by verse', 'these verses are not harvested yet')}</b>`, html`<p>${ph('the verses in Hebrew, with a named translation', 'only two passages of the Torah are harvested so far')}</p>`)}
${voice('teaching', html`<b>${ph('teachers, prayer books and poets, each by name', 'none is harvested yet')}</b>`, html`<p>${ph('what they teach about the city, and how it stands in prayer and in the year', 'no such text is harvested yet')}</p>`)}
${voice('finding', html`<b>${ph('archaeologists and historians, each by name', 'no study is harvested yet')}</b>`, html`<p>${ph('what excavation has found, kept apart from what the texts tell', 'no study is harvested yet')}</p>`)}</section>
<section class="band" aria-labelledby="h-names"><h2 id="h-names">Other names in the same record</h2>
${table('Other names of the city', 'The names that the record holds besides the Hebrew one. The language is as the record states it.', ['In Latin letters', 'In its own script', 'Language, as stated'], rowsOf(others))}
${pl()}
<p>Latitude ${J.latitude.toFixed(4)}, longitude ${J.longitude.toFixed(4)}. <a href="/centres/#jerusalem">In the list of centres</a></p></section>
<section class="band mid" aria-labelledby="h-sis"><h2 id="h-sis">The city in the sister museums</h2>${sisters()}</section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Still to come</h2>
${list(ph('one list of dates that all the museums share, in neutral words', 'it is planned for all of them together and is not written yet'),
    ph('the Jewish people who live and have lived in the city', 'no source is harvested yet'),
    ph('questions about the city today, with the voices of all sides', 'no sources are harvested yet'))}
${moves()}</section>`;

  return {
    pages: {
      '/shared/': () => page({ path: '/shared/', title: 'Shared subjects', desc: 'Subjects that this museum shares with its sister museums, and who tells what.', crumb: [HOME, S], body: landing() }),
      [JER]: () => page({ path: JER, title: 'Jerusalem', desc: 'Jerusalem as Judaism holds it: its names so far, and the ways to the sister museums.', crumb: [HOME, S, [JER, 'Jerusalem']], body: jerusalem() }),
    },
    records: [{ url: JER, title: 'Jerusalem', kind: 'Place', desc: 'a subject shared with the sister museums', own: names.filter((n) => scriptLang(n.text)).map((n) => [n.lang, n.text]), names: [...new Set(J.names.flatMap((n) => [n.nameAttested, ...n.nameTransliterated.split(', ')]).filter(Boolean))] }],
  };
}
