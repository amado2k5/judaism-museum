// The first screen: this week, the first words of a text, and the ways in.
import type { Ctx } from '#engine/site/kit/museum.ts';
import { figure } from '#engine/site/kit/parts.ts';
import { recordView } from '#engine/site/kit/views.ts';
import { hasPage } from '#engine/site/lib/floor.ts';
import { h, type Raw } from '#engine/site/lib/html.ts';
import { byImportance, type R } from '#engine/site/lib/store.ts';
import { forms, pages } from './record.ts';
import { band, toCome } from './shell.ts';

export function home(ctx: Ctx): { title: string; main: Raw } {
  const { store } = ctx;
  const of = (cls: string) => (store.byClass.get(cls) ?? []).filter((r) => hasPage(store, r)).sort(byImportance);
  const best = (cls: string, want: (r: R) => boolean = () => true) => { const list = of(cls); return list.find(want) ?? list[0]; };
  const v = of('passage').map((r) => recordView(store, r)).find((x) => x.reader);
  const cell = (k: string, r: R | undefined): Raw | '' => {
    if (!r) return '';
    const x = recordView(store, r);
    return h`<li>${x.pictures.lead ? figure(store, x.pictures.lead, { of: r, sizes: '20rem' }) : ''}<p class="k">${k}</p><h3><a href="${r.url}">${r.label}</a></h3>${forms({ forms: x.forms.map((n) => ({ ...n, note: undefined })) })}<p>${x.desc || x.kept || x.kind}</p></li>`;
  };
  const main = h`<section class="band mid first"><p class="kick">This week</p><h1>The week, the month, the year</h1>
<p class="lede">This museum is ordered by time. Without a script the week above names its seven days; with one it shows the Hebrew date of each.</p></section>
${band('The reading of this week', h`${toCome('the weekly Torah reading and the communities that read it', 'The table of readings is not ready yet')}${v ? h`<p>Until it is, here are the first words of ${v.title}.</p>` : ''}${v ? pages(v.reader!, 1) : ''}${v ? h`<p><a class="btn go" href="${v.r.url}">Read on facing pages</a></p>` : ''}`, { id: 'h-reading' })}
${band('Ways in', h`<ul class="cells">${cell('A day', best('feast'))}${cell('A community', best('tradition', (r) => r.kind !== 'family' && Boolean(r.names?.length)))}${cell('A centre', best('place', (r) => r.slug === 'jerusalem'))}${cell('A thing', best('object', (r) => Boolean(r.img)))}${cell('A life', best('person'))}${cell('A book', best('work'))}</ul>`, { id: 'h-ways', wide: true })}`;
  return { title: 'Judaism in Time', main };
}
