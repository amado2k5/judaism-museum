// Centres: a map without one middle, the same places as a list, and one place in full.
import { html, page, voice, ph, src } from '../chrome.mjs';
import { mapper, landPath } from '../../../../religions-engine/prototype-kit/map.mjs';
import { az, slug, tt, langName, scriptLang, wd, ownNames, entry, moves, list, HOME } from '../words.mjs';

const LAND = '/Volumes/LaCie/religion-museums/datasets/places/natural-earth/ne_110m_land.geojson';
const C = ['/centres/', 'Centres'];
// Which side of its mark a name stands on, so that names near each other do not touch.
const SIDE = { safed: ['start', 8, -4], tiberias: ['start', 8, 8], jerusalem: ['start', 8, 8], hebron: ['end', 2, 18], alexandria: ['end', -8, 4], 'dura-europos': ['start', 8, -4], pumbedita: ['start', 8, 1], babylon: ['start', 8, 11], sardis: ['end', -8, 0], rome: ['start', 8, 4], elephantine: ['start', 8, 4] };
const LINK = { Jerusalem: '/shared/jerusalem/', Safed: '/centres/safed/' };
const NOTE = {
  Pumbedita: 'The record joins several names in one place: Misiche, Peroz-Shapur, Anbar, Pumbedita and Pallughtha. That they are one place is the record’s own view.',
  Rome: 'The record calls this point “related”: it stands for the city and does not measure it.',
};

export default function (ctx) {
  const P = ctx.content('places'), S = ctx.content('records').records.find((r) => r.kind === 'place');
  const pleiades = (p) => src({ title: `Pleiades, place ${p.pleiades_id}`, where: p.uri, licence: P.source.license.replace(' (Pleiades)', ''), checked: false });
  /** Names that the record gives in a script of their own, one line for each spelling. */
  const attested = (p) => { const seen = new Set(); return p.names.filter((n) => n.nameAttested && scriptLang(n.nameAttested) && n.nameLanguage !== 'zh' && !seen.has(n.nameAttested) && seen.add(n.nameAttested)).map((n) => [n.nameLanguage, n.nameAttested]); };
  const latin = (p) => [...new Set(p.names.flatMap((n) => [n.nameTransliterated, scriptLang(n.nameAttested) ? '' : n.nameAttested]).flatMap((s) => String(s || '').split(', ')).filter(Boolean))];
  const places = [
    ...P.places.map((p) => ({ name: p.sought, id: slug(p.sought), lat: p.latitude, lon: p.longitude, own: attested(p), latin: latin(p), source: () => pleiades(p) })),
    { name: 'Safed', id: 'safed', lat: S.coordinates.lat, lon: S.coordinates.lon, own: Object.entries(S.names_own), latin: ['Tzfat', 'Zefat', 'Ṣafad', 'Ṣəp̄aṯ'], source: () => wd(S) },
  ].map((x) => ({ ...x, link: LINK[x.name] })).sort(az((x) => x.name));
  const own = (x) => html`<ul class="own" aria-label="Names in the languages of the record">${x.own.map(([l, n]) => html`<li>${tt(n, l)} <small>${langName(l)}</small></li>`)}${x.own.some(([, n]) => scriptLang(n) === 'he') ? '' : html`<li>${ph('its name in Hebrew letters', 'the record has none')}</li>`}</ul>`;

  const m = mapper({ projection: 'miller', lon0: 20, bounds: [-20, 3, 84, 58], width: 1000 });
  const marks = places.map((x) => { const [cx, cy] = m.pt(x), [a, dx, dy] = SIDE[x.id];
    return html`<a class="pl" data-place="${x.id}" href="${x.link || '#' + x.id}" aria-label="${x.name}"><circle cx="${cx}" cy="${cy}" r="4.5"/><text x="${cx}" y="${cy}" text-anchor="${a}" style="--dx:${dx}px;--dy:${dy}px" aria-hidden="true">${x.name}</text></a>`; });

  const landing = () => html`
<section class="band mid"><h1>Centres</h1>
<p class="lede">Many places, and none of them the middle of the map.</p>
<p class="note">The ${places.length} places come from this museum’s own list of subjects. The records give their names and their points. They do not say what Jewish life each place held: that is still to come, with its sources.</p></section>
<div data-ui="map">
<section class="band" aria-labelledby="h-map"><h2 id="h-map" class="vh">The map</h2>
<figure class="centres" aria-label="Map of the places in this prototype">
<svg viewBox="0 0 ${m.width} ${m.height}" role="group" aria-label="Map with ${places.length} places. The list below holds the same places."><path class="land" d="${landPath(LAND, m, 0.4)}"/>${marks}</svg>
<div class="tools" data-map-tools hidden><button type="button" data-zoom="in" aria-label="Closer">+</button><button type="button" data-zoom="out" aria-label="Farther">−</button><button type="button" data-zoom="reset">Whole map</button></div>
</figure>
<div class="stepper">${ph('a step through the centuries: which places were centres, and when', 'the records carry no dates of Jewish life in these places')}</div>
<p class="note">Choose a mark to go to its place. With scripts you can come closer and drag the map; the names of near places then move apart. The map shows no borders of states. It leaves out much of the world: ${ph('centres in Ethiopia, Yemen, India, Central Asia, northern and eastern Europe, North Africa and the Americas', 'no points are harvested for them yet')}</p>
${src({ title: 'Land: Natural Earth, 1:110 million', licence: 'public domain' })}</section>
<section class="band" aria-labelledby="h-list"><h2 id="h-list" class="vh">The same places, in the order of the alphabet</h2><ol class="entries places">
${places.map((x) => entry({ id: x.id, place: x.id, title: x.name, url: x.link, own: own(x), body: html`<p class="point">Latitude ${x.lat.toFixed(2)}, longitude ${x.lon.toFixed(2)}</p>${NOTE[x.name] ? html`<p class="note">${NOTE[x.name]}</p>` : ''}<p>${ph('Jewish life here, and in which centuries', 'no source is harvested yet')}</p>${x.source()}` }))}
</ol></section></div>
<section class="band mid"><p>${ph('Sura in Babylonia', 'its place was looked for in the gazetteer and not found, so it has no mark')}</p>${moves()}</section>`;

  const part = 'Located at an elevation of up to 937 m (3,074 ft), Safed is the highest city in the Galilee';
  if (!S.statement.text.includes(part)) throw new Error('the sentence on Safed changed');
  const safed = () => html`
<section class="band mid"><p class="kick">A centre</p><h1>Safed</h1>${ownNames(S)}</section>
<section class="band mid" aria-labelledby="h-rec"><h2 id="h-rec">What the record states</h2>
${voice('record', html`<b>Wikipedia, in English</b>`, html`<blockquote>“${part} […]”</blockquote>${src({ title: S.statement.source, where: S.statement.url, licence: S.statement.licence, checked: false })}`)}
<p class="note">This is one part of what the record says. The rest speaks of the standing of the town today. ${ph('questions about the town today, with the voices of all sides', 'no sources are harvested yet; this museum will not settle them in half a sentence')}</p>
<p class="note">The sentence is from Wikipedia, and the names are from Wikidata. Anyone can edit both. They are leads for this prototype.</p></section>
<section class="band mid" aria-labelledby="h-where"><h2 id="h-where">Where</h2>
<p>Latitude ${S.coordinates.lat.toFixed(4)}, longitude ${S.coordinates.lon.toFixed(4)}. The record names no source for this point.</p>${wd(S)}
<p><a class="btn" href="/centres/#safed">Safed in the list of centres</a></p></section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Still to come</h2>
${list(ph('when and why Safed became a centre of Jewish life', 'no source is harvested yet'),
    ph('the teachers, printers, poets and households of Safed, women among them', 'no source is harvested yet'),
    ph('the other communities of the town, and what became of them', 'no source is harvested yet'))}
${moves()}</section>`;

  return {
    pages: {
      '/centres/': () => page({ path: '/centres/', title: 'Centres', desc: `${places.length} places on a map without one middle, and the same places as a list.`, crumb: [HOME, C], body: landing() }),
      '/centres/safed/': () => page({ path: '/centres/safed/', title: 'Safed', desc: 'Safed: its names in Hebrew and Arabic, where it lies, and what is still to come.', crumb: [HOME, C, ['/centres/safed/', 'Safed']], body: safed() }),
    },
    records: places.filter((x) => x.name !== 'Jerusalem').map((x) => ({ url: x.link || `/centres/#${x.id}`, title: x.name, kind: 'Place', desc: x.link ? '' : 'an entry in the list of centres', own: x.own, names: [x.name, ...x.own.map(([, n]) => n), ...x.latin] })),
  };
}
