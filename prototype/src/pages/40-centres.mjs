// Centres: a map without one middle, the same places as a list, and one place in full.
import { html, page, voice, ph, src } from '../chrome.mjs';
import { mapper, landPath } from '../../../../religions-engine/prototype-kit/map.mjs';
import { az, slug, tt, langName, scriptLang, wd, ownNames, entry, moves, list, HOME } from '../words.mjs';

const LAND = new URL('../../content/land-110m.json', import.meta.url); // Natural Earth, public domain
const C = ['/centres/', 'Centres'];
// Which side of its mark a name stands on, so that names near each other do not touch.
const SIDE = { safed: ['start', 9, -7], tiberias: ['start', 9, 4], jerusalem: ['start', 9, 10], hebron: ['end', -1, 18], alexandria: ['end', -8, 4], 'dura-europos': ['start', 8, -4], pumbedita: ['start', 8, 1], babylon: ['start', 8, 11], sardis: ['end', -8, 0], rome: ['start', 8, 4], elephantine: ['start', 8, 4] };
const LINK = { Jerusalem: '/shared/jerusalem/', Safed: '/centres/safed/' };
// The names of the living cities, from Wikidata (CC0). The gazetteer of ancient places has them in Latin letters only, or not at all.
const CITY = { Jerusalem: ['Q1218', [['he', 'ירושלים'], ['ar', 'القدس']]], Hebron: ['Q168225', [['he', 'חברון'], ['ar', 'الخليل']]] };
const NOTE = {
  Hebron: 'The names are those of the city. The point is that of the old site, which our gazetteer of ancient places also calls Tel Hebron, the mound of Hebron.',
  Pumbedita: 'Our gazetteer of ancient places joins several names in one place: Misiche, Peroz-Shapur, Anbar, Pumbedita and Pallughtha. That they are one place is its own view.',
  Rome: 'This point stands for the city. It was not measured.',
};

export default function (ctx) {
  const P = ctx.content('places'), S = ctx.content('records').records.find((r) => r.kind === 'place');
  const pleiades = (p) => src({ title: `Pleiades, place ${p.pleiades_id}`, where: p.uri, licence: P.source.license.replace(' (Pleiades)', ''), checked: false });
  /** Names that the record gives in a script of their own, one line for each spelling. */
  const attested = (p) => { const seen = new Set(); return p.names.filter((n) => n.nameAttested && scriptLang(n.nameAttested) && n.nameLanguage !== 'zh' && !seen.has(n.nameAttested) && seen.add(n.nameAttested)).map((n) => [n.nameLanguage, n.nameAttested]); };
  const latin = (p) => [...new Set(p.names.flatMap((n) => [n.nameTransliterated, scriptLang(n.nameAttested) ? '' : n.nameAttested]).flatMap((s) => String(s || '').split(', ')).filter(Boolean))];
  const places = [
    ...P.places.map((p) => ({ name: p.sought, id: slug(p.sought), lat: p.latitude, lon: p.longitude, own: [...(CITY[p.sought]?.[1] || []), ...attested(p).filter(([l]) => !(CITY[p.sought] && l === 'he'))], latin: latin(p), source: () => html`${pleiades(p)}${CITY[p.sought] ? src({ title: `Wikidata: ${p.sought}, ${CITY[p.sought][0]}`, where: `https://www.wikidata.org/wiki/${CITY[p.sought][0]}`, licence: 'CC0', checked: false }) : ''}` })),
    { name: 'Safed', id: 'safed', lat: S.coordinates.lat, lon: S.coordinates.lon, own: Object.entries(S.names_own), latin: ['Tzfat', 'Zefat', 'Ṣafad', 'Ṣəp̄aṯ'], source: () => wd(S) },
  ].map((x) => ({ ...x, link: LINK[x.name] })).sort(az((x) => x.name));
  const own = (x) => html`<ul class="own" aria-label="Names in their own languages">${x.own.map(([l, n]) => html`<li>${tt(n, l)} <small>${langName(l)}</small></li>`)}${x.own.some(([, n]) => scriptLang(n) === 'he') ? '' : html`<li>${ph('its name in Hebrew letters', 'our source has none')}</li>`}</ul>`;

  const m = mapper({ projection: 'miller', lon0: 20, bounds: [-20, 3, 84, 58], width: 1000 });
  const marks = places.map((x) => { const [cx, cy] = m.pt(x), [a, dx, dy] = SIDE[x.id];
    return html`<a class="pl" data-place="${x.id}" href="${x.link || '#' + x.id}" aria-label="${x.name}"><circle cx="${cx}" cy="${cy}" r="4.5"/><text x="${cx}" y="${cy}" text-anchor="${a}" style="--dx:${dx}px;--dy:${dy}px" aria-hidden="true">${x.name}</text></a>`; });

  const landing = () => html`
<section class="band mid"><h1>Centres</h1>
<p class="lede">Many places, and none of them the middle of the map.</p>
<p class="note">The ${places.length} places come from this museum’s own list of subjects. Our sources give their names and their points on the map. What Jewish life each place held is still to come.</p></section>
<div data-ui="map">
<section class="band" aria-labelledby="h-map"><h2 id="h-map" class="vh">The map</h2>
<figure class="centres" aria-label="Map of the places in this prototype">
<svg viewBox="0 0 ${m.width} ${m.height}" role="group" aria-label="Map with ${places.length} places. The list below holds the same places."><path class="land" d="${landPath(LAND, m, 0.4)}"/>${marks}</svg>
<div class="tools" data-map-tools hidden><button type="button" data-zoom="in" aria-label="Closer">+</button><button type="button" data-zoom="out" aria-label="Farther">−</button><button type="button" data-zoom="reset">Whole map</button></div>
</figure>
<div class="stepper">${ph('a step through the centuries: which places were centres, and when', 'our sources give no dates of Jewish life in these places')}</div>
<p class="note">Choose a mark to go to its place. With scripts you can come closer and drag the map; the names of near places then move apart. The map shows no borders of states. It leaves out much of the world: ${ph('centres in Ethiopia, Yemen, India, Central Asia, northern and eastern Europe, North Africa and the Americas', 'we have no points for them yet')}</p>
${src({ title: 'Land: Natural Earth, 1:110 million', licence: 'public domain' })}</section>
<section class="band" aria-labelledby="h-list"><h2 id="h-list" class="vh">The same places, in the order of the alphabet</h2><ol class="entries places">
${places.map((x) => entry({ id: x.id, place: x.id, title: x.name, url: x.link, own: own(x), body: html`<p class="point">Latitude ${x.lat.toFixed(2)}, longitude ${x.lon.toFixed(2)}</p>${NOTE[x.name] ? html`<p class="note">${NOTE[x.name]}</p>` : ''}<p>${ph('Jewish life here, and in which centuries', 'we have no source yet')}</p>${x.source()}` }))}
</ol></section></div>
<section class="band mid"><p>${ph('Sura in Babylonia', 'our gazetteer of ancient places does not have it, so it has no mark')}</p>${moves()}</section>`;

  const part = 'Located at an elevation of up to 937 m (3,074 ft), Safed is the highest city in the Galilee';
  if (!S.statement.text.includes(part)) throw new Error('the sentence on Safed changed');
  const safed = () => html`
<section class="band mid"><p class="kick">A centre</p><h1>Safed</h1>${ownNames(S)}</section>
<section class="band mid" aria-labelledby="h-rec"><h2 id="h-rec">What Wikipedia says</h2>
${voice('record', html`<b>Wikipedia, in English</b>`, html`<blockquote>“${part} […]”</blockquote>${src({ title: S.statement.source, where: S.statement.url, licence: S.statement.licence, checked: false })}`)}
<p class="note">This is one part of the sentence. The rest speaks of the standing of the town today. ${ph('questions about the town today, with the voices of all sides', 'we have no sources yet; this museum will not settle them in half a sentence')}</p>
<p class="note">The sentence is from Wikipedia, and the names are from Wikidata. Anyone can edit both. They must still be checked.</p></section>
<section class="band mid" aria-labelledby="h-where"><h2 id="h-where">Where</h2>
<p>Latitude ${S.coordinates.lat.toFixed(4)}, longitude ${S.coordinates.lon.toFixed(4)}. Wikidata names no source for this point.</p>${wd(S)}
<p><a class="btn" href="/centres/#safed">Safed in the list of centres</a></p></section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Still to come</h2>
${list(ph('when and why Safed became a centre of Jewish life', 'we have no source yet'),
    ph('the teachers, printers, poets and households of Safed, women among them', 'we have no source yet'),
    ph('the other communities of the town, and what became of them', 'we have no source yet'))}
${moves()}</section>`;

  return {
    pages: {
      '/centres/': () => page({ path: '/centres/', title: 'Centres', desc: `${places.length} places on a map without one middle, and the same places as a list.`, crumb: [HOME, C], body: landing() }),
      '/centres/safed/': () => page({ path: '/centres/safed/', title: 'Safed', desc: 'Safed: its names in Hebrew and Arabic, where it lies, and what is still to come.', crumb: [HOME, C, ['/centres/safed/', 'Safed']], body: safed() }),
    },
    records: places.filter((x) => x.name !== 'Jerusalem').map((x) => ({ url: x.link || `/centres/#${x.id}`, title: x.name, kind: 'Place', desc: x.link ? '' : 'an entry in the list of centres', own: x.own, names: [x.name, ...x.own.map(([, n]) => n), ...x.latin] })),
  };
}
