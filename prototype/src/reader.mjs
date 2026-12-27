// The reader of "Judaism in Time": facing pages. Hebrew stands on the right, a named translation on the left,
// the verse number between them. The Hebrew is the edition's text, letter for letter; the visitor chooses how
// much of its pointing is shown. Commentators come below a verse as dated voices (none is harvested yet).
import { html, raw, hebrew, ph } from './chrome.mjs';

const ACC = /[\u0591-\u05AF\u05BD]/g;
export const plainHebrew = (s) => s.replace(ACC, '').replace(/[\u05C3\u05C0]/g, '').trim();

/** The seven days of Genesis 1:1–2:3, found in the text itself: a day ends where the translation says
 *  "there was evening and there was morning". Labels are the text's own words, never typed here. */
export function sevenDays(doc) {
  const he = doc.versions[0].lines, en = doc.versions[1].lines;
  const parts = []; let start = 0;
  en.forEach(([ref, text], i) => {
    const m = /there was evening and there was morning, (.+?)\.\s*$/.exec(text);
    if (!m) return;
    const words = he[i][1].replace(/\s+[פס]\s*$/, '').trim().split(/\s+/).slice(-2).join(' ');
    parts.push({ id: 'day-' + (parts.length + 1), from: start, to: i, ref: en[start][0], en: m[1], he: plainHebrew(words) });
    start = i + 1;
  });
  if (parts.length !== 6) throw new Error('the six days were not found in the translation: ' + parts.length);
  const j = en.findIndex(([r, text], i) => i >= start && /on the seventh day/.test(text));
  if (j < 0) throw new Error('the seventh day was not found');
  const toks = he[j][1].split(/[\s\u05BE]+/);
  const k = toks.findIndex((w) => w.replace(/[\u0591-\u05C7]/g, '') === 'השביעי');
  if (k < 1) throw new Error('the Hebrew words of the seventh day were not found');
  parts.push({ id: 'day-7', from: start, to: en.length - 1, ref: en[start][0], en: 'the seventh day', he: plainHebrew(toks[k - 1] + ' ' + toks[k]), seventh: true });
  return parts;
}

export const choices = (doc) => html`<fieldset class="layers" data-choice="layer" hidden><legend>The Hebrew is shown</legend>
<label><input type="radio" name="layer" value="letters"> letters only</label>
<label><input type="radio" name="layer" value="vowels"> with vowels</label>
<label><input type="radio" name="layer" value="accents" checked> with vowels and accents, as the edition has it</label>
</fieldset>
${(doc.care_flags || []).includes('divine-name') ? html`<fieldset class="layers" data-choice="name" hidden><legend>The divine name is shown</legend>
<label><input type="radio" name="name" value="edition" checked> as the edition writes it</label>
<label><input type="radio" name="name" value="short"> as <bdi lang="he" dir="rtl">ה׳</bdi></label>
</fieldset>` : ''}
<p class="live" data-choice-live aria-live="polite"></p>`;

/** doc: a sample file of the harvest ({ title, versions: [hebrew, translation] }). */
export function facing(doc, { parts = [], from = 0, to = null, one = false, book = '', voices = {} } = {}) {
  const [H, E] = doc.versions; const end = to === null ? H.lines.length - 1 : to;
  const startOf = Object.fromEntries(parts.map((p) => [p.from, p]));
  const rows = [];
  for (let i = from; i <= end; i++) {
    const [ref, he] = H.lines[i]; const en = E.lines[i][1];
    if (E.lines[i][0] !== ref) throw new Error('the two versions do not have the same verse at line ' + i);
    const p = startOf[i];
    if (p && !one) rows.push(html`<h2 class="part${p.seventh ? ' seventh' : ''}" id="${p.id}"><bdi lang="he" dir="rtl">${p.he}</bdi> · ${p.en}</h2>`);
    rows.push(html`<div class="v" id="v${ref.replace(':', '-')}" data-seg="${ref}"><p class="n"><a href="#at=${ref}" data-ref aria-label="${book} ${ref}">${ref}</a></p><p class="he" lang="he" dir="rtl" data-hebrew>${hebrew(he)}</p><p class="tr" lang="${E.lang}">${en}</p></div>`);
    if (voices[ref]) rows.push(html`<div class="voices">${voices[ref]}</div>`);
  }
  return html`<div class="facing tanakh${one ? ' one' : ''}"${raw(one ? '' : ` data-ui="reader" data-title="${book}" data-say-at="At ${book} {ref}"`)}>
${one ? '' : html`<div class="hd">
<div class="he" data-version="he" data-align="ref" data-cite="${H.edition}. ${H.licence}"><b>Hebrew</b> ${H.edition} · ${H.licence}<br><button class="cite" type="button" data-copy-cite>Copy the reference</button></div>
<div class="n"></div>
<div class="tr" data-version="${E.lang}" data-align="ref" data-cite="${E.edition}. Translated by ${E.translator}. ${E.licence}"><b>English</b> ${E.edition} · translated by ${E.translator} · ${E.licence}<br><button class="cite" type="button" data-copy-cite>Copy the reference</button></div>
</div>
<p class="live" data-live aria-live="polite"></p>`}
${rows}
</div>`;
}

export const printChoice = () => html`<p class="note printchoice" hidden><label><input type="checkbox" data-print-hebrew> Print the Hebrew too.</label> Unless you tick this, a printed copy of this page leaves the Hebrew out. <a href="/about/the-name/">Why</a>.</p>
${printNote()}`;

/** What a printed copy says where the Hebrew was left out. It is not seen on the screen. */
export const printNote = () => html`<p class="printnote">The Hebrew of this text was left out of this printed copy on purpose: it holds divine names. The page on the screen says how to print it and why this museum asks first.</p>`;
