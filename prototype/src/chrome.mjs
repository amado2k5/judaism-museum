// The page shell of "Judaism in Time". At the head of every page stands the week: six days and the seventh apart.
// Pages are bands on a middle axis: Hebrew to the right, Latin letters to the left.
import { html, raw, esc, str, t, ph, src, head } from '../../../religions-engine/prototype-kit/kit.mjs';
export { html, raw, esc, str, t, ph, src };

export const SITE = 'Judaism in Time: a museum of Judaism';
export const NAV = [
  ['/calendar/', 'Calendar'], ['/texts/', 'Texts'], ['/communities/', 'Communities'],
  ['/centres/', 'Centres'], ['/people/', 'People'], ['/questions/', 'Ask'],
];

// The names of the days come from the Unicode CLDR data inside this build's Node (no date is computed here).
export const CLDR = `Unicode CLDR ${process.versions.cldr}, read through Intl in Node ${process.versions.node}`;
const dayName = (i, loc, w) => new Intl.DateTimeFormat(loc, { weekday: w, timeZone: 'UTC' }).format(new Date(Date.UTC(2027, 0, 3 + i, 12)));
export const DAYS = [...Array(7)].map((_, i) => ({ he: dayName(i, 'he', 'long'), heShort: dayName(i, 'he', 'narrow'), en: dayName(i, 'en', 'long') }));

/** The week at the head of the page. Without scripts it names the seven days; with scripts it adds the dates of
 *  this week in the Hebrew calendar and marks today. */
const week = (slim) => html`<ol class="week${slim ? ' slim' : ''}" data-week aria-label="The seven days of the week">
${DAYS.map((d, i) => html`<li data-day="${i}"><span class="d-he" lang="he" dir="rtl"><span class="lg">${d.he}</span> <span class="sm" aria-hidden="true">${d.heShort}</span></span> <span class="d-en">${d.en}</span> <span class="d-date" data-d></span></li>`)}
</ol>`;

/** A sentence with its kind. tells: what a text tells; teaching: what a community or a teacher teaches;
 *  finding: what research or excavation finds; view: one side's view; record: what a record or a report states. */
const KIND = { tells: 'The text tells', teaching: 'Teaching', finding: 'Finding', view: 'One view', record: 'A record states' };
export const voice = (kind, who, body) => html`<div class="voice" data-kind="${kind}"><div class="who"><span class="kind">${KIND[kind]}</span> ${who}</div>${body}</div>`;

/** Hebrew of a sacred text, as raw HTML: every word that is the four-letter divine name is marked, so that the
 *  visitor's choice of how it is shown, and the rules for print, can find it. The letters are never changed here. */
const MARKS = /[\u0591-\u05BD\u05BF\u05C1\u05C2\u05C4\u05C5\u05C7]/g;
export function hebrew(text) {
  return raw(String(text).split(/(\s+|\u05BE)/).map((tok) => {
    const sk = tok.replace(MARKS, '').replace(/[\u05C0\u05C3]/g, '');
    const m = /^([ולבמכהש]{0,2})יהוה$/.exec(sk);
    if (!m) return esc(tok);
    return `<span data-name data-alt="${m[1]}ה׳${tok.endsWith('\u05C3') ? '\u05C3' : ''}">${esc(tok)}</span>`;
  }).join(''));
}

/** A picture with everything that must stand beside it. */
export function figure(p, { lazy = true } = {}) {
  return html`<figure${raw(p.care && p.care.includes('divine-name') ? ' data-care="divine-name"' : '')}><img src="/pictures/${p.file}" width="${p.w}" height="${p.h}" alt="${p.alt}"${raw(lazy ? ' loading="lazy" decoding="async"' : '')}>
<figcaption><b>${p.title}</b> ${p.kept ? html` · Where it is now: ${p.kept}` : ''} · Picture: ${p.by}, ${p.licence}${p.note ? html` · ${p.note}` : ''}</figcaption></figure>`;
}

export function page({ path, title, desc, body, crumb = [], first = false }) {
  const cur = NAV.find(([u]) => path.startsWith(u));
  return html`${head({ title, site: SITE, desc, css: ['/assets/fonts/fonts.css', '/assets/site.css'], path })}<body>
<a class="skip" href="#main">Skip to the page</a>
<header>
<div class="top">
<a class="name" href="/"${raw(path === '/' ? ' aria-current="page"' : '')}><b>Judaism in Time</b> <span>a museum of Judaism</span></a>
<nav aria-label="Parts of the museum"><ul>${NAV.map(([u, w]) => html`<li><a href="${u}"${raw(cur && cur[0] === u ? ' aria-current="true"' : '')}>${w}</a></li>`)}<li class="s"><a href="/search/">Search</a></li></ul></nav>
<form class="find" role="search" action="/search/" data-ui="search" data-index="/search-index.json"><label class="vh" for="q">Search a name, a word, a day</label> <input id="q" name="q" type="search" placeholder="Search a name, a word, a day" autocomplete="off"><button type="submit">Search</button></form>
<button class="theme" type="button" data-ui="theme" hidden>Theme</button>
</div>
${week(!first)}
<p class="weeknote" data-weeknote hidden></p>
</header>
<main id="main">
${crumb.length ? html`<p class="crumb">${crumb.map(([u, w], i) => html`${i ? ' › ' : ''}<a href="${u}">${w}</a>`)}</p>` : ''}
${body}
</main>
<footer class="foot">
<div><p><b>Built by AI agents.</b> No person has yet checked the texts, the dates or the pictures of this prototype. <a href="/about/method/">How it was made, and what is not checked</a>.</p></div>
<div><p><a href="/about/the-name/">How this museum treats the divine name</a>, on the screen and on paper.</p><p><a href="/glossary/">Every page by name</a> · <a href="/search/">Search</a></p></div>
<div><p>One of five sister museums. Islam is told at <a href="https://islam.museum/">islam.museum</a>, in its own words.</p></div>
</footer>
<script type="module" src="/ui/boot.js"></script>
<script type="module" src="/assets/judaism.js"></script>
</body></html>`;
}
