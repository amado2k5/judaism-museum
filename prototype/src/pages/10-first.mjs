// The first screen: this week.
import { html, raw, page, ph, src, figure, CLDR } from '../chrome.mjs';
import { facing, sevenDays, printNote } from '../reader.mjs';

export default function (ctx) {
  const gen = ctx.content('genesis-1'); const days = sevenDays(gen);
  const recs = ctx.content('records').records;
  const com = recs.filter((r) => r.kind === 'community'), ppl = recs.filter((r) => r.kind === 'person');
  return { pages: { '/': () => page({ path: '/', first: true, title: 'This week', desc: 'A museum of Judaism that is ordered by time: the week, the month and the year. It begins with today.',
    body: html`
<section class="band mid">
<p class="kick">This week</p>
<h1>The week, the month, the year</h1>
<p class="lede">This museum is ordered by time. It begins with today, and with the reading of this week.</p>
<p class="today" data-ui="calendars" data-cals="hebrew,gregorian" data-names='{"hebrew":"Hebrew calendar","gregorian":"Civil calendar"}'>With scripts on, today’s date in the Hebrew calendar stands here.</p>
<p class="note">The dates on this page are computed by your browser. Nobody has compared them with a printed Jewish calendar yet. </p>
<p class="note">The Jewish day is counted from evening to evening. Your browser changes the date at midnight, so in the evening the Hebrew date here is one day behind. ${src({ title: '“Day”, Jewish Encyclopedia, vol. 4, p. 475', where: 'https://www.jewishencyclopedia.com/articles/5007-day', licence: 'told in our own words', checked: false })}</p>
</section>

<section class="band mid" aria-labelledby="h-reading">
<h2 id="h-reading">The reading of this week</h2>
<p>${ph('the name and the limits of this week’s Torah reading, and which communities read it this week', 'the table of the weekly readings is not harvested yet')}</p>
<p class="note">Until it is, here are the first words of the book of Genesis, and the seven days that follow them.</p>
${facing(gen, { from: 0, to: 0, one: true, book: 'Genesis' })}
${printNote()}
<p class="note">${src({ title: `Hebrew: ${gen.versions[0].edition}, ${gen.versions[0].licence}. English: ${gen.versions[1].edition}, translated by ${gen.versions[1].translator}, ${gen.versions[1].licence}` })}</p>
<ol class="seven" aria-label="The seven days of Genesis 1:1 to 2:3">
${days.map((d) => html`<li><a href="/texts/genesis-the-seven-days/#${d.id}"><bdi lang="he" dir="rtl">${d.he}</bdi> <span>${d.en}</span> <small>from ${d.ref}</small></a></li>`)}
</ol>
<p><a class="btn go" href="/texts/genesis-the-seven-days/">Read the seven days</a> <a class="btn" href="/week/haazinu/">One whole weekly reading: Ha’azinu</a></p>
</section>

<section class="band mid" aria-labelledby="h-next">
<h2 id="h-next">The next festival</h2>
<p>${ph('the next festival, the days until it, and its date in the Hebrew calendar', 'no table of the festivals is harvested yet, and the calendar arithmetic is not tested')}</p>
<p><a class="btn" href="/calendar/">The calendar</a> <a class="btn" href="/calendar/sukkot/">One festival: Sukkot</a></p>
</section>

<section class="band" aria-labelledby="h-ways">
<h2 id="h-ways">Ways in</h2>
<ul class="cells">
<li><h3><a href="/communities/">Communities</a></h3><p>${com.length} communities stand in this prototype, each with its own name in its own script: ${com.map((c, i) => html`${i ? ', ' : ''}${c.name_en}`)}.</p></li>
<li><h3><a href="/people/">People</a></h3><p>${ppl.map((c, i) => html`${i ? ', ' : ''}${c.name_en}`)}.</p></li>
<li>${ctx.pictures.lekef ? figure(ctx.pictures.lekef) : ''}<h3><a href="/centres/">Centres</a></h3><p>A map without one middle. This prototype holds places from Rome to Babylon only.</p></li>
<li><h3><a href="/things/hebrew-bible-castile/">A thing: a Hebrew Bible from Castile</a></h3><p>A book of 476 leaves, written between 1300 and 1350, as its museum states.</p></li>
<li><h3><a href="/questions/">Ask</a></h3><p>Hard questions, each answered with the voices that answer it, and with what courts and commissions have established as fact.</p></li>
<li><h3><a href="/shared/jerusalem/">Jerusalem</a></h3><p>A subject that this museum shares with its sister museums. Each tells it in its own words.</p></li>
</ul>
</section>`,
  }) }, records: [{ url: '/texts/genesis-the-seven-days/#v2-1', title: 'Shabbat, the seventh day', kind: 'Day', desc: 'the seventh day in Genesis 2:1–3', names: ['Shabbat', 'Sabbath', new Intl.DateTimeFormat('he', { weekday: 'long', timeZone: 'UTC' }).format(Date.UTC(2026, 11, 26))] }] };
}
