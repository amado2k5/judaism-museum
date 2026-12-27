// The lists. An entry has Latin letters on the left and the names in their own scripts on the right; the centres stand on a map without a middle; the feasts stand in the order of the alphabet until the tables of days are ready.
import { landCredit, placeMap } from '#engine/site/design/map.ts';
import { rows, type ListSheet, type NamesSheet } from '#engine/site/design/layout.ts';
import { name } from '#engine/site/kit/parts.ts';
import type { Row } from '#engine/site/kit/views.ts';
import { langName } from '#engine/site/lib/labels.ts';
import { h, type Raw } from '#engine/site/lib/html.ts';
import { band } from './shell.ts';

const entry = (x: Row, map: boolean): Raw => h`<li class="entry"${map ? h` data-place="${x.r.slug}"` : ''}><h3>${x.url ? h`<a href="${x.url}">${x.label}</a>` : x.label}</h3>${x.names.length ? h`<ul class="own">${x.names.map((n) => h`<li>${name(n.text, n.lang)} <small>${langName(n.lang)}</small></li>`)}</ul>` : ''}<div class="body"><p class="point">${[x.kind, x.when].filter(Boolean).join(' · ')}</p>${x.desc ? h`<p>${x.desc}</p>` : ''}</div></li>`;

export function list(p: ListSheet): Raw {
  const { store, cls, page } = p;
  const first = h`<section class="band mid first"><p class="kick">${p.count}</p><h1>${p.list.title}</h1><p class="lede">${p.list.lede}</p></section>`;
  const map = cls === 'place' && page.n === 1 ? placeMap(store, p.items, { projection: 'miller', lon0: 20, bounds: [-20, 3, 84, 58], tol: 0.25, label: 'Map with the centres of the museum. The list below holds the same places.', words: { closer: '+', farther: '−', whole: 'Whole map' } }) : '';
  const groups = p.kinds.length > 1 ? p.kinds.map((k) => ({ label: k.label, rows: k.rows })) : [{ label: 'A to Z', rows: page.rows }];
  const body = h`${groups.map((g) => band(g.label, h`<ul class="entries">${g.rows.map((x) => entry(x, cls === 'place'))}</ul>`, { id: `h-${g.rows[0]!.r.kind}`, wide: true }))}${p.pager}`;
  return h`${p.crumbs}${first}${map ? h`<div data-ui="map">${band('The map', h`<figure class="centres map">${map}</figure><p class="note">Choose a mark to open its page. With scripts you can come closer, and drag the map. ${landCredit}</p>`, { id: 'h-map', wide: true })}${body}</div>` : body}`;
}

export const names = (p: NamesSheet): Raw => h`${p.crumbs}
<section class="band mid first"><p class="kick">${p.count}</p><h1>${p.title}</h1><p class="lede">${p.lede}</p>${p.letters}</section>
${p.parts.map((x) => band(x.letter, rows(p.store, x.rows), { id: `h-l-${x.letter.toLowerCase()}` }))}${p.pager}`;
