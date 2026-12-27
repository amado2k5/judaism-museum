// The page of one record: bands on a middle axis. A text stands on facing pages: the Hebrew on the right, a named translation on the left, the number of the verse between them.
import { at, citeOf, facing, editions, link, readerNotes, tongue, versionHead, versionLine, type Block, type Version } from '#engine/site/design/blocks.ts';
import type { RecordPage } from '#engine/site/design/layout.ts';
import { cites, name } from '#engine/site/kit/parts.ts';
import type { RecordView } from '#engine/site/kit/views.ts';
import { esc, h, join, raw, type Raw } from '#engine/site/lib/html.ts';
import { langName } from '#engine/site/lib/labels.ts';
import type { Store } from '#engine/site/lib/store.ts';
import { band, toCome } from './shell.ts';

export const block = (b: Block | undefined): Raw | '' => (b ? band(b.label, b.body, { id: at(b) }) : '');
/** The names in their own letters, each with its language. */
export const forms = (v: Pick<RecordView, 'forms'>): Raw | '' => (v.forms.length ? h`<p class="forms">${join(v.forms.map((n) => h`${name(n.text, n.lang)} <span>${langName(n.lang)}</span>${n.latin ? h` ${name(n.latin, n.latinLang)}` : ''}${cites(n.note)}`), ' · ')}</p>` : '');

const MARKS = /[\u0591-\u05BD\u05BF\u05C1\u05C2\u05C4\u05C5\u05C7]/g;
/** The Hebrew of a sacred text. Every word that is the four-letter divine name is marked: the page shows the short form, and the word of the edition waits, letter for letter, until the visitor asks for it. */
export const hebrew = (text: string): Raw => raw(text.split(/(\s+|\u05BE)/).map((word) => {
  const m = /^([ולבמכהש]{0,2})יהוה$/.exec(word.replace(MARKS, '').replace(/[\u05C0\u05C3]/g, ''));
  return m ? `<span data-name data-full="${esc(word)}">${m[1]}ה׳${word.endsWith('\u05C3') ? '\u05C3' : ''}</span>` : esc(word);
}).join(''));

const anchor = (ref: string): string => `v-${ref.toLowerCase().replace(/[^a-z0-9]+/g, '-')}`;
const isHebrew = (e: Version): boolean => /^(he|arc)\b/.test(e.lang);

const choices = (): Raw => h`<div data-ui="hebrew"><fieldset class="layers" data-choice="layer" hidden><legend>The Hebrew is shown</legend>
<label><input type="radio" name="layer" value="letters"> letters only</label> <label><input type="radio" name="layer" value="vowels"> with vowels</label> <label><input type="radio" name="layer" value="accents" checked> with vowels and accents, as the edition has it</label></fieldset>
<fieldset class="layers" data-choice="name" hidden><legend>The divine name is shown</legend>
<label><input type="radio" name="name" value="short" checked> in the short form <bdi lang="he" dir="rtl">ה׳</bdi></label> <label><input type="radio" name="name" value="edition"> as the edition writes it</label></fieldset>
<p class="live" data-choice-live aria-live="polite"></p>
<p class="note printchoice" hidden><label><input type="checkbox" data-print-hebrew> Print the Hebrew too.</label> Unless you tick this, a printed copy of this page leaves the Hebrew out, because it holds divine names.</p></div>
<p class="printnote">The Hebrew of this text was left out of this printed copy on purpose: it holds divine names. The page on the screen says how to print it.</p>`;

/** Facing pages. `only` shows the first verses alone, for a first screen. */
export function pages(x: NonNullable<RecordView['reader']>, only?: number): Raw {
  const f = facing(x);
  // The Hebrew stands on the right whatever the order of the file.
  const order = f.alike.map((e, i) => ({ e, i })).sort((a, b) => Number(isHebrew(b.e)) - Number(isHebrew(a.e)));
  const [he, ...others] = order;
  if (!he) return h``;
  const cell = (o: { e: Version; i: number }, text: string | undefined, cls: string) => h`<p class="${cls}" dir="${o.e.dir}"><span lang="${o.e.lang}"${isHebrew(o.e) ? raw(' data-hebrew') : ''}>${text === undefined ? '' : isHebrew(o.e) ? hebrew(text) : text}</span></p>`;
  const shown = only ? f.rows.slice(0, only) : f.rows;
  const head = (o: { e: Version }, cls: string) => h`<div class="${cls}" data-version="${o.e.id}" data-align="ref" data-cite="${citeOf(o.e)}"><b>${tongue(o.e)}</b> ${versionHead(o.e)}</div>`;
  return h`${only ? '' : choices()}<div class="facing tanakh${only ? ' one' : ''}"${only ? '' : h` data-ui="reader" data-title="${x.title}" data-say-at="At {ref}" data-say-copied="Reference copied"`}>
${only ? '' : h`<div class="hd">${head(he, 'he')}<div class="n"></div>${others.map((o) => head(o, 'tr'))}</div><p class="live" data-live aria-live="polite"></p>`}
${shown.map((r) => h`<div class="v" id="${anchor(r.ref)}" data-seg="${r.ref}"><p class="n">${only ? r.ref : h`<a href="#${anchor(r.ref)}" data-ref><span class="vh">Verse </span>${r.ref}</a>`}</p>${cell(he, r.cells[he.i], 'he')}${others.map((o) => cell(o, r.cells[o.i], 'tr'))}</div>`)}
</div>
${only ? '' : h`${f.apart.map((e) => h`<article data-version="${e.id}" data-align="none" data-cite="${citeOf(e)}"><h3>${tongue(e)}</h3><p class="note">${versionLine(e)} A parallel text: nothing is matched verse by verse.</p>${e.lines.map(([ref, words]) => h`<p><span class="meta">${ref}</span> <span lang="${e.lang}" dir="${e.dir}">${words}</span></p>`)}</article>`)}
<details class="care"><summary>The editions, and what each says of its rights</summary>${editions(f.alike)}</details>${readerNotes(x)}`}`;
}

/** A sentence that belongs to someone: its kind is a word in a frame, and the shape of the frame says it too. */
const KIND: Record<string, string> = { told: 'tells', taught: 'teaching', found: 'finding', record: 'record', view: 'view', witness: 'witness' };
export const voices = (store: Store, list: RecordView['said']): Raw => h`${list.map((x) => h`<div class="voice" data-kind="${KIND[x.key] ?? 'record'}"><div class="who"><span class="kind">${x.kind}</span> ${x.by ? link(store, x.by) : ''}</div><p>${x.text}${cites(x.note)}</p></div>`)}`;

function missing(cls: string, v: RecordView, by: RecordPage['parts']['by']): Raw[] {
  const out: Raw[] = [];
  const need = (gone: boolean, what: string, why: string) => { if (gone) out.push(toCome(what, why)); };
  if (cls === 'tradition') need(!v.said.length && !by.account, 'what this community says of itself', 'We have no text from inside on file yet');
  if (cls === 'tradition') need(!v.dates.length, 'when it began', 'No source on file says it');
  if (cls === 'feast') need(!v.feastDays.length, 'the days of the feast in the coming years', 'The tables of days are not ready yet');
  if (cls === 'passage') need(!v.said.length, 'the voices of those who explained it, each with a date', 'We have no commentary on file yet');
  if (cls === 'place') need(!v.groups.length, 'the communities that lived here', 'No record of the museum says it yet');
  if (cls === 'object') need(!by.pictures, 'a picture of it', 'None has been chosen yet');
  if (cls === 'person') need(!v.said.length && !by.account, 'their own words', 'We have no text on file yet');
  return out;
}

export function record({ store, r, v, parts, crumbs }: RecordPage): Raw {
  const { by } = parts;
  const gaps = missing(r.cls, v, by);
  return h`${crumbs}
<section class="band mid first"><p class="kick">${[v.kind, v.area?.label, v.when].filter(Boolean).join(' · ')}</p><h1>${v.title}</h1>${forms(v)}${v.desc ? h`<p class="lede">${v.desc}</p>` : ''}${v.kept ? h`<p>${v.kept}</p>` : ''}${v.tie ? h`<p>${v.tie}</p>` : ''}${parts.notices}</section>
${v.reader ? band('Facing pages', pages(v.reader), { id: 'h-reader', wide: true }) : ''}
${block(by.days)}${block(by.pictures)}${block(by.core)}${block(by.account)}${block(by.views)}${block(by.stone)}
${v.said.length ? band('Voices', voices(store, v.said), { id: 'h-said' }) : ''}
${block(by.facts)}${block(by.names)}${block(by.stops)}${block(by.lines)}
${parts.groups.map((g) => block(g))}
${block(by.near)}${block(by.library)}
${gaps.length ? band('Still to come on this page', h`${gaps}`, { id: 'h-blanks' }) : ''}
${by.ways ? band('Go on', by.ways.body, { id: 'h-ways' }) : ''}
${block(by.ids)}${block(by.remarks)}${block(by.sources)}
${parts.end ? band('', parts.end) : ''}`;
}
