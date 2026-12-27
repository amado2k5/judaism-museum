// The texts: one passage with its seven days, and one whole weekly reading.
import { html, raw, page, ph, src, voice, figure } from '../chrome.mjs';
import { facing, sevenDays, choices, printChoice } from '../reader.mjs';

const editions = (doc) => html`<div class="scroll" role="region" aria-label="The editions on this page" tabindex="0"><table>
<caption>The editions on this page, in the words of their files</caption>
<thead><tr><th scope="col">Language</th><th scope="col">Edition</th><th scope="col">Translator</th><th scope="col">Licence</th><th scope="col">Where the file comes from</th></tr></thead>
<tbody>${doc.versions.map((v) => html`<tr><th scope="row">${v.lang === 'he' ? 'Hebrew' : 'English'}</th><td>${v.edition}</td><td>${v.translator && v.translator !== 'None' ? v.translator : 'none: this is the original'}</td><td>${v.licence}</td><td>${v.source_url}</td></tr>`)}</tbody></table></div>`;
import { moves } from '../words.mjs';

export default function (ctx) {
  const gen = ctx.content('genesis-1'), haz = ctx.content('haazinu'); const days = sevenDays(gen);
  const commentary = voice('teaching', html`<b>${ph('the commentator, with place and years', 'we have no commentary yet')}</b>`, html`<p>${ph('the comment on this verse, in its own language and in a named translation', 'the commentaries of Rashi, Ibn Ezra, Nahmanides and others are on our list, with their editions and licences still to be checked')}</p>`);
  return {
    pages: {
      '/texts/': () => page({ path: '/texts/', title: 'Texts', desc: 'The texts of this prototype: Hebrew on the right, a named translation on the left.', crumb: [['/', 'This week'], ['/texts/', 'Texts']],
        body: html`<section class="band mid"><h1>Texts</h1><p class="lede">Hebrew on the right, a named translation on the left, the number between them.</p></section>
<section class="band"><ul class="cells">
<li><h2 class="h3"><a href="/texts/genesis-the-seven-days/">Genesis 1:1–2:3: the seven days</a></h2><p>${gen.versions[0].lines.length} verses in Hebrew and in the English of ${gen.versions[1].translator}.</p></li>
<li><h2 class="h3"><a href="/week/haazinu/">Ha’azinu: Deuteronomy 32</a></h2><p>${haz.versions[0].lines.length} verses. Our own notes call it one whole weekly portion.</p></li>
</ul>
<p class="note">${ph('the Mishnah, the two Talmuds, the prayer book, the commentaries, and texts in Judeo-Arabic, Ladino and Yiddish', 'we do not have them yet')}</p></section>` }),

      '/texts/genesis-the-seven-days/': () => page({ path: '/texts/genesis-the-seven-days/', title: 'Genesis 1:1–2:3: the seven days', desc: 'The first 34 verses of Genesis in Hebrew and English, set as facing pages.', crumb: [['/', 'This week'], ['/texts/', 'Texts'], ['/texts/genesis-the-seven-days/', 'Genesis 1:1–2:3']],
        body: html`<section class="band mid"><p class="kick">${gen.reference_system}</p><h1>Genesis 1:1–2:3</h1>
<p class="lede">Six days, and a seventh that stands apart.</p>
<ol class="seven" aria-label="The seven days">${days.map((d) => html`<li><a href="#${d.id}"><bdi lang="he" dir="rtl">${d.he}</bdi> <span>${d.en}</span> <small>from ${d.ref}</small></a></li>`)}</ol>
${choices(gen)}${printChoice()}</section>
<section class="band">${facing(gen, { parts: days, book: 'Genesis', voices: { '1:1': commentary } })}</section>
<section class="band" aria-labelledby="h-how"><h2 id="h-how">How to read this page</h2>
${voice('record', html`<b>This museum</b>`, html`<p>The Hebrew is the text of one named edition, copied by a program, letter for letter. The headings of the seven days are this museum’s; their words are taken from the verses themselves. “Letters only” and “with vowels” are made by leaving marks of the edition out; they do not show the spelling of any one scroll.</p>`)}
${voice('record', html`<b>Our own notes</b>`, html`<p>${gen.warnings[1]}</p>`)}
<p class="note">${ph('what the single letters at the end of some Hebrew verses mean', 'they are marks of the edition; we have no source that explains them yet')} ${ph('where the weekly reading that begins here ends', 'we have no table of the weekly readings yet')}</p>
<p class="note">Notes of the Hebrew edition on these verses: ${gen.notes_of_the_hebrew_edition.map(([r, n], i) => html`${i ? ' ' : ''}<b>${r}</b> ${n}`)}</p>
${editions(gen)}${moves('')}</section>` }),

      '/week/haazinu/': () => page({ path: '/week/haazinu/', title: 'Ha’azinu: Deuteronomy 32', desc: 'One whole weekly reading in Hebrew and English: Deuteronomy 32, of which verses 1 to 43 are a song.', crumb: [['/', 'This week'], ['/texts/', 'Texts'], ['/week/haazinu/', 'Ha’azinu']],
        body: html`<section class="band mid"><p class="kick">A weekly reading · ${haz.reference_system}</p><h1>Ha’azinu <bdi lang="he" dir="rtl">${raw(haz.versions[0].lines[0][1].split(/\s+/)[0].replace(/[\u0591-\u05AF\u05BD]/g, ''))}</bdi></h1>
<p class="lede">Deuteronomy 32:1–52.</p>
<div class="warn"><b>This text holds the divine name.</b> The Hebrew shows a short form in its place. Below you can choose to see it as the edition writes it. The English writes “the LORD”, as its translators did. <a href="/about/the-name/">How this museum treats the name</a>.</div>
<p>${ph('in which week of the year this portion is read, and how each community reads it', 'we have no table of the weekly readings yet')}</p>
${choices(haz)}${printChoice()}</section>
<section class="band">${facing(haz, { book: 'Deuteronomy' })}</section>
<section class="band" aria-labelledby="h-song"><h2 id="h-song">A song on the page</h2>
${voice('record', html`<b>Our own notes</b>`, html`<p>${haz.title}.</p><p>${haz.warnings[0]}</p>`)}
<p class="note">So this page does not yet set the song in two columns: ${ph('the layout of the song in a Torah scroll, with a source', 'the rule is to be cited before it is shown')}</p>
<p class="note"><a href="/things/hebrew-bible-castile/">A medieval leaf with another song set in broken lines</a>.</p>

<p class="note">Notes of the Hebrew edition on these verses: ${haz.notes_of_the_hebrew_edition.map(([r, n], i) => html`${i ? ' ' : ''}<b>${r}</b> <bdi lang="he" dir="rtl">${n}</bdi>`)}</p>
<h2>Sound</h2>
<p>The <a href="/sounds/">sounds library</a> says where you can hear a short example of Torah chant.</p>
<p>${ph('this reading chanted, in the ways of several communities, each with the reader’s name, the place and the year', 'we have no recording of a reading of this length yet')}</p>
${editions(haz)}${moves('')}</section>` }),
    },
    records: [
      { url: '/texts/genesis-the-seven-days/', title: 'Genesis 1:1–2:3: the seven days', kind: 'Text', desc: 'Hebrew and English, facing', names: ['Genesis', gen.versions[0].lines[0][1].split(/\s+/)[0], 'seven days', 'creation'] },
      { url: '/week/haazinu/', title: 'Ha’azinu: Deuteronomy 32', kind: 'Weekly reading', desc: 'Hebrew and English, facing', names: ['Haazinu', 'Ha’azinu', haz.versions[0].lines[0][1].split(/\s+/)[0], 'Deuteronomy 32'] },
    ],
  };
}
