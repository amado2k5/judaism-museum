// How this museum treats the divine name: what it does, and the Jewish sources it rests on. The names themselves are
// not written on this page. Every source is a line of content/divine-name.json; paraphrases are marked as such.
import { html, page, voice, ph, src, t } from '../chrome.mjs';

export default function (ctx) {
  const S = new Map(ctx.content('divine-name').map((x) => [x.id, x]));
  const used = new Set();
  const cite = (id) => { const x = S.get(id); if (!x) throw new Error(`no source ${id}`); used.add(id); return src({ title: `${x.work}, ${x.place}`, by: x.translator || undefined, where: x.url, licence: x.licence.replace(/\.? ?Paraphrased, not quoted\.?/, ''), checked: false }); };
  const quote = (id) => { if (!S.get(id).quote_translation) throw new Error(`no open quotation ${id}`); return html`<blockquote>“${S.get(id).quote_translation}”</blockquote>${cite(id)}`; };
  const does = [
    ['On the screen', html`A sacred text stands exactly as its edition prints it. The visitor can choose to see ${t('ה׳', 'he')} in place of the four-letter name. The museum’s own sentences do not write that name, in Hebrew or in Latin letters.`],
    ['On paper', 'A printed copy leaves the Hebrew text out, and says so. The visitor can tick a box to print it. A picture that holds the name is not printed.'],
    ['In sound', 'No recording plays by itself. The four letters are never voiced by the museum.'],
    ['In the design', 'No divine name is an ornament, a sign, a background or a loading picture. No button or label lies over it.'],
    ['In pictures', 'A manuscript that may show the name stands behind a note. It is never a small preview, and it is never cut through the name.'],
    ['In English', 'The museum writes “God”. An author who writes “G-d” is quoted that way.'],
  ];
  const body = html`<div class="wide-page"><h1>How this museum treats the divine name</h1>
<p class="lede">Jewish tradition guards the names of God. They are not erased, not thrown away, and the four-letter name is not read aloud as it is written. This page says what the museum does, and why.</p>
<div class="warn"><b>No rabbi has checked this page.</b> AI agents read the sources below and drew the practice from them. It is a practice of this museum, not a ruling. ${ph('the answer of a rabbi, and of a Karaite teacher', 'nobody has been asked yet')}</div>
<h2>What the museum does</h2>
<dl class="facts">${does.map(([a, b]) => html`<dt>${a}</dt><dd>${b}</dd>`)}</dl>
<h2>Not to be erased</h2>
${voice('tells', html`<span><b>Deuteronomy 12</b>, about the names of idols, and then about God</span>`, quote(0))}
${voice('teaching', html`<span><b>The codes</b>, on seven names</span>`, html`${quote(6)}<p>The Talmud lists the names, and the codes count them a little differently.</p>${cite(1)}${cite(4)}`)}
<h2>Put away, not thrown away</h2>
${voice('teaching', html`<span><b>The Mishnah</b>, on sacred writings in any language</span>`, quote(8))}
${voice('teaching', html`<span><b>The Talmud</b>, on a name written in a loan document</span>`, html`<p>Once people wrote God’s name in such documents. The sages ended the custom: a paid document lies on a rubbish heap, and the name would be disgraced.</p>${cite(14)}`)}
<p>This is why paper asks for more care here than the screen.</p>
<h2>Not read as it is written</h2>
${voice('teaching', html`<b>The Talmud</b>`, html`<p>The four-letter name is written, and “Adonai” is read in its place.</p>${cite(20)}`)}
${voice('teaching', html`<span><b>The Mishnah</b>, on the priests’ blessing</span>`, quote(19))}
<h2>Is a screen writing?</h2>
<p>Teachers of several movements have answered. Most say that letters on a screen are not writing in this sense. Some ask for more care.</p>
${voice('view', html`<span><b>Orthodox</b>, Rabbi Jonathan Blass</span>`, html`<p>${S.get(24).says}</p>${cite(24)}`)}
${voice('view', html`<span><b>Orthodox</b>, a stricter answer</span>`, html`<p>${S.get(28).says}</p>${cite(28)}`)}
${voice('view', html`<span><b>Conservative</b>, Rabbi Avram Israel Reisner</span>`, html`<p>Letters on a screen are shifting light, and a disk holds no letters. Once the text is printed, the question returns.</p>${cite(30)}<p>${S.get(17).says}</p>${cite(17)}`)}
${voice('view', html`<span><b>Reform</b>, the responsa committee of the American rabbis</span>`, html`<p>${S.get(31).says}</p>${cite(31)}<p>${S.get(15).says}</p>${cite(15)}`)}
<p class="note">These four answers are told in our own words, not quoted.</p>
<h2>“God” or “G-d”</h2>
${voice('view', html`<span><b>For the hyphen</b>, Rabbi David Sperling</span>`, html`<p>${S.get(39).says.replace(/^FOR writing G-d: o/, 'O')}</p>${cite(39)}`)}
${voice('view', html`<span><b>Not needed</b>, Rabbi Ari Enkin</span>`, html`<p>${S.get(41).says}</p>${cite(41)}`)}
${voice('view', html`<span><b>Not needed</b>, for Conservative organisations, Rabbi Kassel Abelson</span>`, html`<p>${S.get(44).says}</p>${cite(44)}`)}
<h2>Karaite Jews</h2>
${voice('record', html`<b>The Karaite Jews of America</b>`, html`<p>${S.get(45).says}</p>${cite(45)}`)}
${voice('view', html`<span><b>A Karaite writer</b>, on an old disagreement</span>`, html`<p>Karaites have differed. Some, long ago, held that the name should not be replaced by “Adonai”. Others argued from the Bible that it must not be pronounced.</p>${cite(47)}`)}
<p>${ph('what Karaite teachers say on erasing and on putting away', 'no Karaite source on this was found')}</p></div>`;
  return { pages: { '/about/the-name/': () => page({ path: '/about/the-name/', title: 'How this museum treats the divine name', desc: 'What the museum does with the names of God on the screen, on paper, in sound and in pictures, and the Jewish sources for it.', crumb: [['/', 'This week'], ['/about/method/', 'How it was made']], body }) },
    records: [{ url: '/about/the-name/', title: 'How this museum treats the divine name', kind: 'About', desc: 'On the screen, on paper, in sound and in pictures', names: ['HaShem', 'Adonai', 'G-d', 'genizah'] }] };
}
