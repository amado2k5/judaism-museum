// Communities: all six in the order of the alphabet, two pages in full, and one with very little on file.
import { html, page, voice, ph, src } from '../chrome.mjs';
import { az, slug, wd, sentence, leads, ownNames, entry, moves, list, namesOf, ownOf, tt, HOME } from '../words.mjs';

const C = ['/communities/', 'Communities'];
const PAGE = { Q202812: '/communities/beta-israel/', Q208398: '/communities/karaites/', Q2265699: '/communities/romaniotes/' };

export default function (ctx) {
  const all = ctx.content('records').records.filter((r) => r.kind === 'community').sort(az((r) => r.name_en));
  const by = (q) => all.find((r) => r.wikidata === q);
  const B = by('Q202812'), K = by('Q208398'), R = by('Q2265699');
  const countries = (r) => r.countries.length ? html`<p>Countries that the record names: ${r.countries.join(', ')}.</p>` : html`<p>${ph('where the community lives today', 'the record names no country')}</p>`;
  const notes = {
    Q1105126: html`<p class="note">That the community arrived in the time of King Solomon is its own tradition. It is not a proven date. ${ph('the tradition as the community tells it', 'no source from inside the community is harvested yet')}</p>`,
    Q628490: html`<p class="note">The file of the harvest warns that Wikidata’s own description of this group is doubtful. It is left out here.</p>`,
    Q208398: html`<p class="note">“Sect” is Wikipedia’s word, not this museum’s. The page on the Karaites begins with their own account.</p>`,
  };

  const landing = () => html`
<section class="band mid"><h1>Communities</h1>
<p class="lede">Six communities, in the order of the alphabet. None is the standard, and none is a footnote.</p>
${leads()}</section>
<section class="band" aria-label="The six communities"><ol class="entries">
${all.map((r) => entry({ id: slug(r.name_en), title: r.name_en, url: PAGE[r.wikidata], own: ownNames(r), body: html`${sentence(r)}${notes[r.wikidata] || ''}${wd(r)}` }))}
</ol></section>
<section class="band mid" aria-labelledby="h-more"><h2 id="h-more">Not here yet</h2>
<p>${ph('the many other communities and movements, each with its own names and its own words', 'six stand here to show the pattern; a community that is missing is not less a community')}</p>
${moves(null, '/questions/who-belongs/')}</section>`;

  const head = (r, title, lede) => html`<section class="band mid"><p class="kick">A community</p><h1>${title}</h1>${ownNames(r)}<p class="lede">${lede}</p></section>`;

  const beta = () => html`
${head(B, 'Beta Israel', 'What the record states stands here. The community’s own account is still to come.')}
<section class="band mid" aria-labelledby="h-own"><h2 id="h-own">In its own words</h2>
${voice('teaching', html`<b>${ph('a teacher or an elder of Beta Israel, by name', 'no source from inside the community is harvested yet')}</b>`, html`<p>${ph('how Beta Israel tell their own beginning, and what they hold', 'no source from inside the community is harvested yet')}</p>`)}</section>
<section class="band mid" aria-labelledby="h-rec"><h2 id="h-rec">What the record states</h2>
${sentence(B, { big: true })}
${voice('record', html`<b>Wikidata</b>`, html`${countries(B)}${wd(B)}`)}
${leads()}</section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Still to come</h2>
${list(ph('the Orit, their scripture in Ge’ez', 'no edition is harvested yet'),
    ph('the kessim, and prayer in the community', 'no source is harvested yet'),
    ph('the days that the community keeps in its year', 'no source is harvested yet'),
    ph('life before and after the migrations, told by women, men and children who lived it', 'no testimony is harvested yet'),
    ph('names that outsiders used, explained as history', 'no source is harvested yet'))}
${moves(null, '/questions/who-belongs/')}</section>`;

  const kar = () => html`
${head(K, 'Karaites', 'First how Karaites describe themselves, then the record, then who disagrees. The museum gives no verdict.')}
<section class="band mid" aria-labelledby="h-own"><h2 id="h-own">How Karaites describe themselves</h2>
${voice('teaching', html`<b>${ph('a Karaite teacher or community, by name', 'no Karaite source is harvested yet')}</b>`, html`<p>${ph('who Karaites are, in their own words', 'no Karaite source is harvested yet')}</p>
<p>${ph('the Karaites of Egypt, Israel and America, and the Karaim of Crimea and Lithuania, each in their own description', 'no source from any of them is harvested yet')}</p>`)}</section>
<section class="band mid" aria-labelledby="h-rec"><h2 id="h-rec">What the record states</h2>
${sentence(K, { big: true })}
<p class="note">“Sect” is Wikipedia’s word, not this museum’s.</p>
${voice('record', html`<b>Wikidata</b>`, html`${countries(K)}${wd(K)}`)}
${leads()}</section>
<section class="band mid" aria-labelledby="h-dis"><h2 id="h-dis">Who disagrees</h2>
<p>Our files say one thing about this: Rabbinic authorities and Karaites disagree about standing and marriage. They hold the words of neither side.</p>
<div class="sides">
${voice('view', html`<b>${ph('Rabbinic authorities, each by name, place and year', 'no ruling is harvested yet')}</b>`, html`<p>${ph('what they hold about the standing of Karaites, and about marriage with them', 'no ruling is harvested yet')}</p>`)}
${voice('view', html`<b>${ph('Karaite teachers, each by name, place and year', 'no Karaite source is harvested yet')}</b>`, html`<p>${ph('what they answer', 'no Karaite source is harvested yet')}</p>`)}
</div>
${moves(null, '/questions/who-belongs/')}</section>`;

  const rom = () => html`
${head(R, 'Romaniote Jews', 'There is very little on file about this community. That is a gap in our collecting. It says nothing about the community.')}
<section class="band mid" aria-labelledby="h-rec"><h2 id="h-rec">What the record states</h2>
${sentence(R, { big: true })}
${voice('record', html`<b>Wikidata</b>`, html`${countries(R)}${wd(R)}`)}
${leads()}</section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Everything else is to come</h2>
${list(ph('the community in its own words, in Greek and in Hebrew', 'no source from inside it is harvested yet'),
    ph('its prayer book and its melodies', 'no edition and no recording is harvested yet'),
    ph('Ioannina and other towns, and what happened to their people', 'no source is harvested yet'))}
${moves(null, '/questions/who-belongs/')}</section>`;

  const at = (r, title) => [HOME, C, [PAGE[r.wikidata], title]];
  return {
    pages: {
      '/communities/': () => page({ path: '/communities/', title: 'Communities', desc: 'Six Jewish communities in the order of the alphabet, each with its names in its own scripts.', crumb: [HOME, C], body: landing() }),
      [PAGE.Q202812]: () => page({ path: PAGE.Q202812, title: 'Beta Israel', desc: 'Beta Israel: the names, what the record states, and what is still to come.', crumb: at(B, 'Beta Israel'), body: beta() }),
      [PAGE.Q208398]: () => page({ path: PAGE.Q208398, title: 'Karaites', desc: 'Karaites: how they describe themselves, what the record states, and who disagrees.', crumb: at(K, 'Karaites'), body: kar() }),
      [PAGE.Q2265699]: () => page({ path: PAGE.Q2265699, title: 'Romaniote Jews', desc: 'Romaniote Jews: a page with very little on file, and what is still to come.', crumb: at(R, 'Romaniote Jews'), body: rom() }),
    },
    records: all.map((r) => ({ url: PAGE[r.wikidata] || `/communities/#${slug(r.name_en)}`, title: r === K ? 'Karaites' : r.name_en, kind: 'Community', desc: PAGE[r.wikidata] ? '' : 'an entry in the list of communities', own: ownOf(r),
      names: [...namesOf(r), ...({ Q202812: ['Ethiopian Jews'], Q208398: ['Karaism', 'קראים', 'qaraʾīm'], Q1105126: ['Malabar Jews', 'Kochinim', 'Yehudey Kochin'], Q2265699: ['Romaniotes', 'Rhōmaniôtes', 'Romanyotim'], Q657993: ['Yemeni Jews', 'Temanim', 'Yehudei Teman', 'اليهود اليمنيون'] }[r.wikidata] || [])] })),
  };
}
