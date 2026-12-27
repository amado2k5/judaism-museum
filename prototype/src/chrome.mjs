// The page shell of "Judaism in Time". The name stands on the middle axis, the parts of the museum on both sides of it.
// The week (six days and the seventh apart) stands only where time is the subject; other pages have one line with today.
// Pages are bands on a middle axis: Hebrew to the right, Latin letters to the left.
import { html, raw, esc, str, t, ph, src, head, setGapWord, gapReasons } from '../../../religions-engine/prototype-kit/kit.mjs';
export { html, raw, esc, str, t, ph, src };
setGapWord('To come:');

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
const week = () => html`<ol class="week" data-week aria-label="The seven days of the week">
${DAYS.map((d, i) => html`<li data-day="${i}"><span class="d-he" lang="he" dir="rtl"><span class="lg">${d.he}</span> <span class="sm" aria-hidden="true">${d.heShort}</span></span> <span class="d-en">${d.en}</span> <span class="d-date" data-d></span></li>`)}
</ol>`;

/** A sentence with its kind. tells: what a text tells; teaching: what a community or a teacher teaches;
 *  finding: what research or excavation finds; view: one side's view; record: what a record or a report states;
 *  witness: what a person who lived through it says; court: what a court or a commission has established as a fact. */
const KIND = { tells: 'The text tells', teaching: 'Teaching', finding: 'Finding', view: 'One view', record: 'A record states', witness: 'A witness tells', court: 'A court found' };
export const voice = (kind, who, body) => html`<div class="voice" data-kind="${kind}"><div class="who"><span class="kind">${KIND[kind]}</span> ${who}</div>${body}</div>`;

/** Hebrew of a sacred text, as raw HTML: every word that is the four-letter divine name is marked, so that the
 *  visitor's choice of how it is shown, and the rules for print, can find it. The page shows the short form; the word
 *  of the edition waits in data-full, letter for letter, until the visitor asks for it. */
const MARKS = /[\u0591-\u05BD\u05BF\u05C1\u05C2\u05C4\u05C5\u05C7]/g;
export function hebrew(text) {
  return raw(String(text).split(/(\s+|\u05BE)/).map((tok) => {
    const sk = tok.replace(MARKS, '').replace(/[\u05C0\u05C3]/g, '');
    const m = /^([ולבמכהש]{0,2})יהוה$/.exec(sk);
    if (!m) return esc(tok);
    return `<span data-name data-full="${esc(tok)}">${m[1]}ה׳${tok.endsWith('\u05C3') ? '\u05C3' : ''}</span>`;
  }).join(''));
}

/** A picture with everything that must stand beside it. */
export function figure(p, { lazy = true } = {}) {
  return html`<figure${raw(p.care && p.care.includes('divine-name') ? ' data-care="divine-name"' : '')}><img src="/pictures/${p.file}" width="${p.w}" height="${p.h}" alt="${p.alt}"${raw(lazy ? ' loading="lazy" decoding="async"' : '')}>
<figcaption><b>${p.title}</b> ${p.kept ? html` · Where it is now: ${p.kept}` : ''} · Picture: ${p.by}, ${p.licence}${p.note ? html` · ${p.note}` : ''}</figcaption></figure>`;
}

/** Pages whose subject is time itself. */
const timely = (path) => path === '/' || /^\/(calendar|month|week)\/$/.test(path);

export function page({ path, title, desc, body, crumb = [] }) {
  const cur = NAV.find(([u]) => path.startsWith(u)); const main = html`${body}`, gaps = gapReasons(main);
  const side = (from, to) => html`<ul>${NAV.slice(from, to).map(([u, w]) => html`<li><a href="${u}"${raw(cur && cur[0] === u ? ' aria-current="true"' : '')}>${w}</a></li>`)}</ul>`;
  return html`${head({ title, site: SITE, desc, css: ['/assets/fonts/fonts.css', '/assets/site.css'], path })}<body>
<a class="skip" href="#main">Skip to the page</a>
<header>
<div class="top">
<a class="name" href="/"${raw(path === '/' ? ' aria-current="page"' : '')}><b>Judaism in Time</b> <span>a museum of Judaism</span></a>
<nav aria-label="Parts of the museum">${side(0, 3)}${side(3, 6)}</nav>
</div>
<div class="under">
${timely(path) ? '' : html`<p class="todayline"><a href="/month/">Today</a> <span data-ui="calendars" data-cals="hebrew" data-names='{"hebrew":""}'>in the Hebrew calendar</span></p>`}
<form class="find" role="search" action="/search/" data-ui="search" data-index="/search-index.json"><label class="vh" for="q">Search a name, a word, a day</label> <input id="q" name="q" type="search" placeholder="A name, a word, a day" autocomplete="off"><button type="submit">Search</button></form>
</div>
${timely(path) ? html`${week()}
<p class="weeknote" data-weeknote hidden></p>` : ''}
</header>
<main id="main">
${crumb.length ? html`<p class="crumb">${crumb.map(([u, w], i) => html`${i ? ' › ' : ''}<a href="${u}">${w}</a>`)}</p>` : ''}
${main}
${gaps.all ? html`<section class="gaps band mid" aria-labelledby="gaps"><h2 id="gaps">Still to come on this page</h2><ul>${gaps.reasons}</ul></section>` : ''}
</main>
<footer class="foot">
<p>AI agents built this museum. No person has checked its texts, dates or pictures. <a href="/about/method/">How it was made</a></p>
<p><a href="/about/the-name/">How the divine name is treated here</a>, on the screen and on paper</p>
<p><a href="/glossary/">Every page by name</a></p>
<p><a href="/sounds/">Sounds library</a> · <a href="/about/support/">Support the museum</a> · <a href="mailto:judaism@islam.museum">judaism@islam.museum</a></p>
<p>Its sister museums are Buddhism, Christianity, Hinduism and <a href="https://islam.museum/">Islam</a>.</p>
<button class="theme" type="button" data-ui="theme" hidden>Theme</button>
</footer>
<script type="module" src="/ui/boot.js"></script>
<script type="module" src="/assets/judaism.js"></script>
</body></html>`;
}
