// Small helpers that the pages of the records share: names in their scripts, exact quotations, source lines.
import { html, raw, esc, src, ph, voice } from './chrome.mjs';

export const az = (key) => (a, b) => key(a).localeCompare(key(b), 'en');
export const slug = (s) => String(s).normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

const MORE = { ota: 'Ottoman Turkish', grc: 'Ancient Greek', hbo: 'Ancient Hebrew', heb: 'Hebrew', arb: 'Arabic', akk: 'Akkadian', sux: 'Sumerian', egy: 'Ancient Egyptian', cop: 'Coptic', arc: 'Aramaic', cana: 'Canaanite' };
const dn = new Intl.DisplayNames('en', { type: 'language' });
export const langName = (l) => (l ? MORE[l] || dn.of(l) : 'not stated');

/** A name in its language. The direction is read from the letters, so no name can stand the wrong way round. */
export const tt = (text, lang, cls = '') => raw(`<bdi${cls ? ` class="${cls}"` : ''} lang="${esc(lang)}" dir="${/[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufeff]/.test(text) ? 'rtl' : 'ltr'}">${esc(text)}</bdi>`);
/** The language of a name for marking only, read from its script. */
export const scriptLang = (s) => (/[\u0590-\u05ff\ufb1d-\ufb4f]/.test(s) ? 'he' : /[\u0600-\u06ff]/.test(s) ? 'ar' : /[\u0370-\u03ff\u1f00-\u1fff]/.test(s) ? 'el' : /[\u0400-\u04ff]/.test(s) ? 'ru' : /[\u1200-\u137f]/.test(s) ? 'am' : /[\u0d00-\u0d7f]/.test(s) ? 'ml' : /[\u2c80-\u2cff\u03e2-\u03ef]/.test(s) ? 'cop' : /[\u4e00-\u9fff]/.test(s) ? 'zh' : null);

/** An exact text with every run of another script marked with its language and direction. No letter is changed. */
const RUN = /([\u0590-\u05ff]+(?:\s+[\u0590-\u05ff]+)*|[\u0600-\u06ff]+(?:\s+[\u0600-\u06ff]+)*|[\u0370-\u03ff\u1f00-\u1fff]+)/;
export const marked = (text, hebrewIs = 'he') => String(text).split(RUN).map((s, i) => { if (i % 2 === 0) return s; const l = scriptLang(s); return tt(s, l === 'he' ? hebrewIs : l); });

export const wd = (r) => src({ title: `Wikidata, ${r.wikidata}, revision ${r.wikidata_revision}`, licence: 'CC0', checked: false });
export const wikiSrc = (s) => src({ title: s.source, where: s.url, licence: s.licence, checked: false });
/** The sentence of a record, whole, as Wikipedia has it. */
export const sentence = (r, { hebrewIs, big = false } = {}) => voice('record', html`<b>Wikipedia, in English</b>`,
  html`${big ? html`<blockquote>“${marked(r.statement.text, hebrewIs)}”</blockquote>` : html`<p>“${marked(r.statement.text, hebrewIs)}”</p>`}${wikiSrc(r.statement)}`);
export const leads = () => html`<p class="note">The sentences in quotation marks are from Wikipedia, and the names are from Wikidata. Anyone can edit both. They are leads for this prototype. The museum’s own records will rest on better sources.</p>`;
export const fromFile = (text) => voice('record', html`<b>The file of the harvest</b>`, html`<p>${text}</p>`);

/** The names of a record in their own scripts, for the right side of an entry or the head of a page. */
export const ownNames = (r) => html`<ul class="own" aria-label="Names in the languages of the record">${Object.entries(r.names_own).map(([l, n]) => html`<li>${tt(n, l)} <small>${langName(l)}</small></li>`)}${(r.names_missing || []).map((l) => html`<li>${ph(`its name in ${langName(l)}`, 'the record has none')}</li>`)}</ul>`;
/** One entry of a list: the name, the names in their own scripts on the right, the text on the left. */
export const entry = ({ id, title, url, own, body, place }) => html`<li class="entry" id="${id}"${raw(place ? ` data-place="${esc(place)}"` : '')}><h2>${url ? html`<a href="${url}">${title}</a>` : title}</h2>${own}<div class="body">${body}</div></li>`;

/** The three moves of this museum. A page without a day of its own leaves the first one out. */
export const moves = (day, ask = '/questions/') => html`<p class="moves">${day ? html`<a class="btn" href="${day}">To its day</a> ` : ''}<a class="btn" href="/calendar/">Around the year</a> <a class="btn" href="${ask}">Ask</a></p>`;
export const list = (...items) => html`<ul class="plain">${items.map((x) => html`<li>${x}</li>`)}</ul>`;
export const table = (label, caption, heads, rows) => html`<div class="scroll" role="region" aria-label="Table: ${label}" tabindex="0"><table class="${heads.length > 4 ? 'wide' : 'fit'}"><caption>${caption}</caption>
<thead><tr>${heads.map((h) => html`<th scope="col">${h}</th>`)}</tr></thead><tbody>${rows}</tbody></table></div>`;
export const namesOf = (r) => [r.name_en, ...Object.values(r.names_own || {})];
export const ownOf = (r) => Object.entries(r.names_own || {});
export const HOME = ['/', 'This week'];
