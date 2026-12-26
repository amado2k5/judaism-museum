// People: all four in the order of the alphabet, and two pages in full.
import { html, page, voice, ph } from '../chrome.mjs';
import { az, slug, tt, wd, sentence, leads, fromFile, ownNames, entry, moves, list, table, namesOf, ownOf, HOME } from '../words.mjs';

const P = ['/people/', 'People'];
const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const when = ({ time, precision }) => { const [, y, m, d] = /^\+(\d+)-(\d\d)-(\d\d)/.exec(time); return precision === 'day' ? `${Number(d)} ${MONTHS[Number(m) - 1]} ${Number(y)}` : String(Number(y)); };
const who = (s) => (/^https:\/\/opac\.bibliothecaterraesanctae\.org/.test(s) ? 'the catalogue at opac.bibliothecaterraesanctae.org' : /^https:\/\/www\.lavanguardia/.test(s) ? null : s);
const stated = (list, kind) => { const l = list.map(who).filter(Boolean); return l.length ? l.join('; ') : `the record names no source${kind === 'date' ? ' for this date' : ''}`; };
const ROWS = [['born', 'Born', 'date'], ['place_of_birth', 'Place of birth'], ['died', 'Died', 'date'], ['place_of_death', 'Place of death'], ['occupation', 'Work']];

export default function (ctx) {
  // The name that stands first is the one closest to the person's own language in the record.
  const NAME = { Q76993: 'Glikl bas Judah Leib' }, PAGE = { Q76993: '/people/glikl/', Q107020051: '/people/gershom-soncino/' };
  const name = (r) => NAME[r.wikidata] || r.name_en;
  const all = ctx.content('records').records.filter((r) => r.kind === 'person').sort(az(name));
  const G = all.find((r) => r.wikidata === 'Q76993'), S = all.find((r) => r.wikidata === 'Q107020051');
  if (!namesOf(G).includes(NAME.Q76993)) throw new Error('the record of Glikl no longer holds this name');
  const dates = (r) => html`<dl class="facts">${[['born', 'Born'], ['died', 'Died']].flatMap(([k, w]) => r[k].map((v) => html`<dt>${w}</dt><dd>${when(v.value)} <small>(${v.stated_in.length ? 'stated in: ' : ''}${stated(v.stated_in, 'date')})</small></dd>`))}</dl>`;
  const extra = {
    Q318820: html`<p class="note">The two sources do not agree on the year of death: the sentence says 1175, and the record says 1174. Both are shown.</p>`,
    Q298184: html`<p class="note">The file of the harvest warns: the sentence calls her “Portuguese”, but she lived under two names and in several lands.</p>`,
  };

  const landing = () => html`
<section class="band mid"><h1>People</h1><p class="lede">Four people of the past, in the order of the alphabet.</p>${leads()}</section>
<section class="band" aria-label="The four people"><ol class="entries">
${all.map((r) => entry({ id: slug(r.name_en), title: name(r), url: PAGE[r.wikidata], own: ownNames(r), body: html`${r.statement ? sentence(r, { hebrewIs: r === G ? 'yi' : 'he' }) : html`<p>${ph('a sentence on his life', 'the record has none')}</p>`}${extra[r.wikidata] || ''}${dates(r)}${wd(r)}` }))}
</ol></section>
<section class="band mid"><p>${ph('many more people: women and men, scholars and workers, from every community', 'four stand here to show the pattern')}</p>${moves()}</section>`;

  const facts = (r) => table(`What the record states about ${name(r)}`, 'Each line of the record, and who states it. Where nobody is named, treat the line as a lead.', ['What', 'The record says', 'Stated in'],
    ROWS.flatMap(([k, w, kind]) => (r[k] || []).map((v, i) => html`<tr><th scope="row">${i ? html`<span class="vh">${w}</span>` : w}</th><td>${kind === 'date' ? when(v.value) : v.value}</td><td>${stated(v.stated_in, kind)}</td></tr>`)));

  const glikl = () => html`
<section class="band mid"><p class="kick">A person</p><h1>${name(G)}</h1>${ownNames(G)}
<p class="lede">A woman who wrote down her life for her children.</p><p class="note">The record’s English name for her is ${G.name_en}.</p></section>
<section class="band mid" aria-labelledby="h-words"><h2 id="h-words">In her own words</h2>
${voice('tells', html`<b>${name(G)}, her memoirs</b>`, html`<p>${ph('a passage in her own Yiddish, with a named translation', 'no edition of her memoirs is harvested yet')}</p>`)}</section>
<section class="band mid" aria-labelledby="h-rec"><h2 id="h-rec">What the record states</h2>${sentence(G, { hebrewIs: 'yi', big: true })}
${leads()}</section>
<section class="band" aria-labelledby="h-facts"><h2 id="h-facts">Line by line</h2>${facts(G)}${wd(G)}
<p class="note">Wikipedia says “c. 1646”, about 1646. The record gives the year without “about”. ${ph('the calendar in which the day of her death is given', 'the file does not say')}</p></section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Still to come</h2>
${list(ph('her family, her trade and her journeys', 'no source is harvested yet'), ph('the story of her manuscript, and where it is now', 'no source is harvested yet'))}
${moves()}</section>`;

  const soncino = () => html`
<section class="band mid"><p class="kick">A person</p><h1>${S.name_en}</h1>${ownNames(S)}
<p class="lede">A printer of books.</p><p class="note">The record has no sentence about his life. It has dates and places, and names the catalogue that states each one.</p></section>
<section class="band" aria-labelledby="h-facts"><h2 id="h-facts">Line by line</h2>${facts(S)}${wd(S)}
<p class="note">The names are from Wikidata, which anyone can edit. They are leads for this prototype. The record says “Constantinople”, and this page keeps its word.</p></section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Still to come</h2>
${list(ph('the books he printed, with the town and the year of each', 'no catalogue of his books is harvested yet'), ph('a page from one of his books', 'no picture is chosen and checked yet'), ph('his own words', 'none is harvested yet'), ph('his family, and how his life led from Soncino to Constantinople', 'no source is harvested yet'))}
${moves()}</section>`;

  const p = (path, title, desc, body) => [path, () => page({ path, title, desc, crumb: [HOME, P, ...(path === P[0] ? [] : [[path, title]])], body: body() })];
  return {
    pages: Object.fromEntries([
      p('/people/', 'People', 'Four people of the past, each with names in the languages of the record.', landing),
      p('/people/glikl/', 'Glikl bas Judah Leib', 'Glikl bas Judah Leib, called Glückel of Hameln: what the record states, line by line.', glikl),
      p('/people/gershom-soncino/', 'Gershom Soncino', 'Gershom Soncino, printer: dates and places, each with the catalogue that states it.', soncino),
    ]),
    records: all.map((r) => ({ url: PAGE[r.wikidata] || `/people/#${slug(r.name_en)}`, title: name(r), kind: 'Person', desc: PAGE[r.wikidata] ? '' : 'an entry in the list of people', own: ownOf(r),
      names: [...namesOf(r), ...({ Q76993: ['Glikl', 'Glikl bas Reb Yehude Leyb Hamil', 'Glickl Hamel', 'Glikl of Hamelin', 'גליקל בת ר׳ יהודה לייב האַמיל'], Q298184: ['Beatriz de Luna Miques', 'Doña Gracia', 'La Señora'], Q318820: ['Benjamin ben Jonah'] }[r.wikidata] || [])] })),
  };
}
