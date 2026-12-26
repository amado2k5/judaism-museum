// Things: one book in full, and the other objects of the list in the order of time.
import { html, page, voice, figure, ph, src } from '../chrome.mjs';
import { slug, moves, list, table, HOME } from '../words.mjs';

const T = ['/things/', 'Things'];
const BIBLE = '/things/hebrew-bible-castile/';

export default function (ctx) {
  const all = ctx.content('objects').objects.slice().sort((a, b) => Number(a.begin_year) - Number(b.begin_year) || a.title.localeCompare(b.title, 'en'));
  const B = all.find((o) => o.accession === '2018.59'), rest = all.filter((o) => o !== B);
  const LIC = { 'The Metropolitan Museum of Art': 'The Met marks the object as public domain', 'Art Institute of Chicago': 'marked as public domain', 'The Walters Art Museum': 'open data, CC0 1.0; no mark for the single object', 'Cleveland Museum of Art': 'CC0' };
  const place = (o) => { const c = o.culture_place; return !c ? null : typeof c === 'string' ? c : Array.isArray(c) ? c.join('; ') : Object.values(c).join(', '); };
  const id = (o) => slug(`${o.title}-${o.catalogue_id}`);
  const link = (o) => o.object_url_web_constructed || o.object_url;
  const noted = (o) => o.accession === '23.240' ? html`<p class="note">An ossuary is a box for bones. The record does not say that remains are in it.</p>` : o.accession === '89.4.372' ? html`<p class="note">The question mark is the museum’s own. The record does not say which community used it.</p>` : '';

  /** Exact pieces of the owners' line, without private people who may be living. */
  const PIECES = { '23.240': ['given to the  Walters Art Museum, 1987.'], '64.181': ['Ben Ezra Synagogue, Cairo [removed during renovation, ca. 1900]', 'Walters Art Museum, 2000, by purchase [in conjunction with Yeshiva University Museum, New York City].'] };
  const owners = (o) => { const p = PIECES[o.accession]; if (!p) return o.provenance; if (!p.every((x) => o.provenance.includes(x))) throw new Error('the owners of ' + o.accession + ' changed');
    return (o.provenance.startsWith(p[0]) ? '' : '[…] ') + p.join('; […] '); };

  const landing = () => html`
<section class="band mid"><h1>Things</h1><p class="lede">${all.length} objects that museums hold, in the order of time. One of them has a page.</p></section>
<section class="band mid" aria-labelledby="h-one"><h2 id="h-one">A Hebrew Bible from Castile</h2>
<p>${B.date_text}. ${B.medium}.</p>
<p>Its picture stands on its own page, behind a choice, because it may show the divine name.</p>
<p><a class="btn go" href="${BIBLE}">Open its page</a></p></section>
<section class="band" aria-labelledby="h-list"><h2 id="h-list">The other objects</h2>
${table('The other objects', `${rest.length} objects, the oldest first. Titles, dates and places are in the words of the museums. No picture is shown, because nobody has looked at them for this museum yet.`, ['Object', 'Date', 'Culture or place, as the museum states', 'Material', 'Where it is now, and the source'],
    rest.map((o) => html`<tr id="${id(o)}"><th scope="row">${o.title}</th><td>${o.date_text}</td><td>${place(o) || ph('place', 'the record gives none')}${noted(o)}</td><td>${o.medium}</td><td>${o.museum}, ${o.accession}${src({ title: link(o), licence: LIC[o.museum], checked: false })}</td></tr>`))}</section>
<section class="band mid" aria-labelledby="h-came"><h2 id="h-came">How they came there</h2>
<p>Three of these records, all of the Walters Art Museum, say something about earlier owners. Names of private people who may be living are left out, and […] shows where.</p>
${rest.filter((o) => o.provenance).map((o) => voice('record', html`<b>${o.museum}, on ${o.title}</b>`, html`<p>“${owners(o)}”</p>${src({ title: o.object_url, licence: LIC[o.museum], checked: false })}`))}
<p>${ph('the earlier owners of the other objects, and how each object left them', 'the open records of the museums give none')}</p>
<p>${ph('objects from Morocco, Iran, Ethiopia and the Ottoman lands', 'none was found in the open catalogues that were searched')}</p>
${moves()}</section>`;

  const bible = () => html`
<section class="band mid"><p class="kick">A thing</p><h1>A Hebrew Bible from Castile</h1>
<p class="lede">${B.date_text}</p></section>
<section class="band mid" aria-labelledby="h-seen"><h2 id="h-seen">What it looks like</h2>
<p>An open book. On each of two facing pages, small writing stands inside a coloured border, and a line of larger Hebrew letters runs around it.</p>
<details class="care" data-ui="care" data-care="divine-name"><summary>Show the picture. It may show the divine name.</summary>
${figure(ctx.pictures.opening)}</details>
<details class="care" data-ui="care" data-care="divine-name"><summary>One leaf, with a song set in broken lines. It shows the divine name.</summary>
${figure(ctx.pictures.song)}<p class="note">An AI agent read the lower lines as Exodus 15:20 and the verses after it, so the lines above would be the end of the song in Exodus 15. No reader of Hebrew has confirmed this.</p></details>
<p class="note">Why it stands behind a choice: nobody has yet read the words around the borders, so nobody can say that the divine name is not among them. The picture is on this page only. <a href="/about/the-name/">How this museum treats the name</a>.</p>
<p>${ph('what the words around the borders say, and what the small writing is', 'no reader of Hebrew has read them for this museum yet')}</p></section>
<section class="band mid" aria-labelledby="h-rec"><h2 id="h-rec">What its museum states</h2>
${voice('record', html`<b>${B.museum}</b>`, html`<dl class="facts"><dt>Title</dt><dd>${B.title}</dd><dt>Date</dt><dd>${B.date_text}</dd><dt>Made in</dt><dd>${B.culture_place.County}, ${B.culture_place.Country}</dd><dt>Material</dt><dd>${B.medium}</dd><dt>Size</dt><dd>${B.dimensions.split('\n').map((l) => html`<p>${l}</p>`)}</dd><dt>Number</dt><dd>${B.accession}</dd><dt>Credit</dt><dd>${B.credit_line}</dd></dl>
${src({ title: `The Metropolitan Museum of Art, open data, object ${B.catalogue_id}`, where: B.object_url, licence: LIC[B.museum], checked: false })}`)}</section>
<section class="band mid" aria-labelledby="h-own"><h2 id="h-own">Who owned it</h2>
<p>The open record names no earlier owner.</p>
<p>${ph('who owned this book from its making until 2018, and how it left each of them', 'the museum’s open data has no such line; this is the question to put to the museum, and it has not been sent yet')}</p></section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Still to come</h2>
${list(ph('who wrote it, for whom, and who read from it', 'the record does not say'), ph('why the record says “before 1366”', 'the record gives no reason'))}
<p>A leaf that its picture list gives to the same book stands on the page of <a href="/week/haazinu/">Ha’azinu</a>, also behind a choice.</p>
${moves()}</section>`;

  return {
    pages: {
      '/things/': () => page({ path: '/things/', title: 'Things', desc: `${all.length} objects that museums hold, in the order of time.`, crumb: [HOME, T], body: landing() }),
      [BIBLE]: () => page({ path: BIBLE, title: 'A Hebrew Bible from Castile', desc: 'A Hebrew Bible written in Castile in the 1300s: what its museum states, and what nobody has read yet.', crumb: [HOME, T, [BIBLE, 'A Hebrew Bible']], body: bible() }),
    },
    records: all.map((o) => ({ url: o === B ? BIBLE : `/things/#${id(o)}`, title: o === B ? 'A Hebrew Bible from Castile' : o.title, kind: 'Thing', desc: `${o.date_text}, ${o.museum}`, own: [], names: [o.title, o.object_name, o.accession].filter(Boolean) })),
  };
}
