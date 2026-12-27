// The shell of "Judaism in Time": the name stands on the middle axis, three parts on each side of it. The week, six days and the seventh apart, stands only where time is the subject.
import { crumbs, findForm, navItems, themeButton, type Link, type ShellPage } from '#engine/site/design/layout.ts';
import { h, raw, type Raw } from '#engine/site/lib/html.ts';
export { crumbs };

/** One band of a page. `mid` sets it on the middle axis. */
export const band = (label: Raw | string, body: Raw | string, o: { id?: string; wide?: boolean } = {}): Raw =>
  h`<section class="band${o.wide ? '' : ' mid'}"${o.id ? h` aria-labelledby="${o.id}"` : ''}>${o.id ? h`<h2 id="${o.id}">${label}</h2>` : ''}${body}</section>`;
/** Something that the museum does not have yet, said where it is missing. */
export const toCome = (what: string, why: string): Raw => h`<p class="ph"><span class="ph-w">To come:</span> ${what}. ${why}.</p>`;

// The names of the days come from the Unicode CLDR data inside Node. No date is computed here.
const dayName = (i: number, lang: string, weekday: 'long' | 'narrow'): string => new Intl.DateTimeFormat(lang, { weekday, timeZone: 'UTC' }).format(new Date(Date.UTC(2027, 0, 3 + i, 12)));
const DAYS = Array.from({ length: 7 }, (_, i) => ({ he: dayName(i, 'he', 'long'), short: dayName(i, 'he', 'narrow'), en: dayName(i, 'en', 'long') }));
const week = (): Raw => h`<div data-ui="week"><ol class="week" aria-label="The seven days of the week">${DAYS.map((d, i) => h`<li data-day="${i}"><span class="d-he" lang="he" dir="rtl"><span class="lg">${d.he}</span> <span class="sm" aria-hidden="true">${d.short}</span></span> <span class="d-en">${d.en}</span> <span class="d-date" data-d></span></li>`)}</ol><p class="weeknote" data-weeknote hidden></p></div>`;
/** The pages whose subject is time itself. */
const timely = (url: string): boolean => url === '/' || url === '/calendar/';

const links = (list: readonly Link[]): Raw => h`${list.map(([href, words], i) => h`${i ? ' · ' : ''}<a href="${href}">${words}</a>`)}`;

export function shell(p: ShellPage): Raw {
  const f = p.foot;
  const half = Math.ceil(p.nav.length / 2);
  return h`<header class="site-head">
<div class="top"><a class="name" href="/"${p.url === '/' ? raw(' aria-current="page"') : ''}><b>Judaism in Time</b> <span>a museum of Judaism</span></a>
<nav aria-label="Parts of the museum"><ul>${navItems(p.nav.slice(0, half))}</ul><ul>${navItems(p.nav.slice(half))}</ul></nav></div>
<div class="under">${findForm({ label: 'Search a name, a word, a day', placeholder: 'A name, a word, a day', button: 'Search' })}</div>
</header>
<main id="main" tabindex="-1">
${timely(p.url) ? week() : ''}
${p.own ? p.main : h`<div class="plain-page">${p.main}</div>`}
</main>
<footer class="site-foot">
<p>${f.unchecked}</p>
<p>${links(f.about)}</p>
<p>${links([f.names, ...f.lists, ...(f.sounds ? [f.sounds] : []), ...(f.support ? [f.support] : []), ...(f.shop ? [f.shop] : [])])}${f.email ? h` · <a href="mailto:${f.email}">${f.email}</a>` : ''} · <a href="${f.code[0]}" rel="external">${f.code[1]}</a></p>
<p>Its sister museums: <a href="${f.parent.url}" rel="external">${f.parent.name}</a>${f.sisters.map((s) => h` · ${s.url ? h`<a href="${s.url}" rel="external">${s.name}</a>` : s.name}`)}</p>
<p>${f.terms}</p>
${themeButton()}
</footer>`;
}
