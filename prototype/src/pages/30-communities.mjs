// Communities: all six in the order of the alphabet, two pages in full, and one with very little on file.
import { html, page, voice, ph, src } from '../chrome.mjs';
import { az, slug, wd, sentence, leads, ownNames, entry, moves, list, namesOf, ownOf, tt, HOME } from '../words.mjs';

const C = ['/communities/', 'Communities'];
const PAGE = { Q202812: '/communities/beta-israel/', Q208398: '/communities/karaites/', Q2265699: '/communities/romaniotes/' };

export default function (ctx) {
  const all = ctx.content('records').records.filter((r) => r.kind === 'community').sort(az((r) => r.name_en));
  const by = (q) => all.find((r) => r.wikidata === q);
  const B = by('Q202812'), K = by('Q208398'), R = by('Q2265699');
  const countries = (r) => r.countries.length ? html`<p>Countries that Wikidata names: ${r.countries.join(', ')}.</p>` : html`<p>${ph('where the community lives today', 'Wikidata names no country')}</p>`;
  const cbs = () => src({ title: 'The Population of Ethiopian Origin in Israel, 26 November 2024, no. 371/2024', by: 'Central Bureau of Statistics of Israel', where: 'https://www.cbs.gov.il/he/mediarelease/DocLib/2024/371/11_24_371e.pdf', licence: 'told in our own words', checked: false });
  const inIsrael = () => html`<p>At the end of 2023, 171,600 people of Ethiopian origin lived in Israel. About 93,600 of them were born in Ethiopia, and 78,000 in Israel.</p>`;
  const jta = () => src({ title: 'Background Report: 2,000 Years of Isolation', by: 'Jewish Telegraphic Agency, 7 January 1985', where: 'https://www.jta.org/archive/background-report-2000-years-of-isolation', licence: 'told in our own words', checked: false });
  const kja = (title, where) => src({ title, by: 'The Karaite Jews of America', where, licence: 'told in our own words', checked: false });
  const notes = {
    Q1105126: html`<p class="note">That the community arrived in the time of King Solomon is its own tradition. It is not a proven date. ${ph('the tradition as the community tells it', 'we have no source from inside the community yet')}</p>`,
    Q628490: html`<p>They call themselves Juhuro, and their language Juhuri. About 200,000 people speak it, most of them now in Israel and the United States.</p>${src({ title: 'Juhuri: From the Caucasus to New York City', by: 'Habib Borjian and Daniel Kaufman, International Journal of the Sociology of Language 237, 2016', where: 'https://bahasawan.com/wp-content/uploads/2019/11/Juhuri-from-the-Caucasus-to-New-York-CIty.pdf', licence: 'told in our own words', checked: false })}<p>${ph('the name Juhuro in the letters they write it in', 'we have no source from inside the community yet')}</p>`,
    Q208398: html`<p class="note">The page on the Karaites begins with their own account.</p>`,
    Q202812: html`${inIsrael()}${cbs()}`,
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
${head(B, 'Beta Israel', 'A Jewish community from Ethiopia. Its own account is still to come.')}
<section class="band mid" aria-labelledby="h-own"><h2 id="h-own">In its own words</h2>
${voice('teaching', html`<b>${ph('a teacher or an elder of Beta Israel, by name', 'we have no source from inside the community yet')}</b>`, html`<p>${ph('how Beta Israel tell their own beginning, and what they hold', 'we have no source from inside the community yet')}</p>`)}</section>
<section class="band mid" aria-labelledby="h-rec"><h2 id="h-rec">What other sources say</h2>
${sentence(B, { big: true })}
<p class="note">[…] marks a cut. The next sentence there said where most of the community lives. It was out of date.</p>
${voice('finding', html`<b>The Central Bureau of Statistics of Israel</b>`, html`${inIsrael()}<p>More than a third of them live in the centre of the country, and more than a quarter in the south. The town with the most is Netanya, with about 12,900.</p>${cbs()}<p>A year later the number was 177,600, as a news agency reports from the same office.</p>${src({ title: 'Israel’s Jewish-Ethiopian population reached 177,600 in 2024', by: 'Jewish News Syndicate, 17 November 2025', where: 'https://www.jns.org/israel-news/israels-jewish-ethiopian-population-reached-177600-in-2024', licence: 'told in our own words', checked: false })}`)}
${voice('record', html`<b>Wikidata</b>`, html`${countries(B)}${wd(B)}`)}
${leads()}</section>
<section class="band mid" id="doubted" aria-labelledby="h-doubt"><h2 id="h-doubt">When others doubted them</h2>
${voice('finding', html`<b>Jewish Telegraphic Agency</b>, a report of 1985`, html`<p>The rabbinate of Israel did not recognise them as Jews until 1973. In that year the Sephardi Chief Rabbi, Ovadia Yosef, ruled that they descend from the tribe of Dan.</p>
<p>In 1975 the government of Israel recognised them as Jews. Under the Law of Return they could come and become citizens.</p>
<p>The rabbinate still asked the men for a new ritual circumcision, and then for a symbolic one, as part of a conversion. Later it asked only for immersion in water. A speaker of the community found this degrading: it put in doubt that they are Jews.</p>${jta()}`)}
<p>${ph('Beta Israel on these years, in their own words', 'we have no testimony yet')}</p>
<p>${ph('what the rabbinate asks today', 'the report is from 1985, and we have no newer source yet')}</p></section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Still to come</h2>
${list(ph('the Orit, their scripture in Ge’ez', 'we have no edition yet'),
    ph('the kessim, and prayer in the community', 'we have no source yet'),
    ph('the days that the community keeps in its year', 'we have no source yet'),
    ph('life before and after the migrations, told by women, men and children who lived it', 'we have no testimony yet'),
    ph('names that outsiders used, explained as history', 'we have no source yet'))}
${moves(null, '/questions/who-belongs/')}</section>`;

  const kar = () => html`
${head(K, 'Karaites', 'First how Karaites describe themselves, then what other sources say, then who disagrees. The museum gives no verdict.')}
<section class="band mid" aria-labelledby="h-own"><h2 id="h-own">How Karaites describe themselves</h2>
${voice('teaching', html`<b>The Karaite Jews of America</b>, a community in California`, html`<p>They call themselves Karaite Jews, and their way Karaite Judaism.</p>
<p>They look for the plain meaning of scripture. They ask each reader to search it well.</p>
<p>For them the Talmud does not come from heaven. It is the work of wise people who explained the Torah, and people can be wrong. A Karaite may still read it and learn from it.</p>${kja('Karaite Customs and Traditions', 'https://karaites.org/karaite-customs-and-traditons/')}${kja('Questions and Answers', 'https://karaites.org/questions-answers/')}`)}
<p>${ph('the Karaites of Egypt and Israel, and the Karaim of Crimea and Lithuania, each in their own description', 'we have no source from them yet')}</p></section>
<section class="band mid" aria-labelledby="h-rec"><h2 id="h-rec">What other sources say</h2>
${sentence(K, { big: true })}
${voice('record', html`<b>Wikidata</b>`, html`${countries(K)}${wd(K)}`)}
${leads()}</section>
<section class="band mid" aria-labelledby="h-dis"><h2 id="h-dis">Who disagrees</h2>
<p>Rabbinic Judaism teaches that an oral Torah was given together with the written one. Karaites do not accept this.</p>
${src({ title: 'Karaites', by: 'Jewish Virtual Library', where: 'https://jewishvirtuallibrary.org/karaites', licence: 'told in our own words', checked: false })}
<p>The Karaites are not the only community that others have doubted. See <a href="/communities/beta-israel/#doubted">Beta Israel</a>.</p>
<div class="sides">
${voice('view', html`<b>${ph('rabbinic authorities, each by name, place and year', 'we have no ruling yet')}</b>`, html`<p>${ph('what they hold about the standing of Karaites, and about marriage with them', 'we have no ruling yet')}</p>`)}
${voice('view', html`<b>${ph('Karaite teachers, each by name, place and year', 'we have no source on this from them yet')}</b>`, html`<p>${ph('what they answer', 'we have no source on this from them yet')}</p>`)}
</div>
${moves(null, '/questions/who-belongs/')}</section>`;

  const rom = () => html`
${head(R, 'Romaniote Jews', 'A Greek-speaking community, one of the oldest Jewish communities. We have only a few lines here so far.')}
<section class="band mid" aria-labelledby="h-rec"><h2 id="h-rec">What other sources say</h2>
${sentence(R, { big: true })}
${voice('record', html`<b>Wikidata</b>`, html`${countries(R)}${wd(R)}`)}
${leads()}</section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Everything else is to come</h2>
${list(ph('the community in its own words, in Greek and in Hebrew', 'we have no source from inside it yet'),
    ph('its prayer book and its melodies', 'we have no edition and no recording yet'),
    ph('Ioannina and other towns, and what happened to their people', 'we have no source yet'))}
${moves(null, '/questions/who-belongs/')}</section>`;

  const at = (r, title) => [HOME, C, [PAGE[r.wikidata], title]];
  return {
    pages: {
      '/communities/': () => page({ path: '/communities/', title: 'Communities', desc: 'Six Jewish communities in the order of the alphabet, each with its names in its own scripts.', crumb: [HOME, C], body: landing() }),
      [PAGE.Q202812]: () => page({ path: PAGE.Q202812, title: 'Beta Israel', desc: 'Beta Israel: the names, how many live in Israel, and how others doubted them.', crumb: at(B, 'Beta Israel'), body: beta() }),
      [PAGE.Q208398]: () => page({ path: PAGE.Q208398, title: 'Karaites', desc: 'Karaites: how they describe themselves, what other sources say, and who disagrees.', crumb: at(K, 'Karaites'), body: kar() }),
      [PAGE.Q2265699]: () => page({ path: PAGE.Q2265699, title: 'Romaniote Jews', desc: 'Romaniote Jews: their names, a few lines, and what is still to come.', crumb: at(R, 'Romaniote Jews'), body: rom() }),
    },
    records: all.map((r) => ({ url: PAGE[r.wikidata] || `/communities/#${slug(r.name_en)}`, title: r === K ? 'Karaites' : r.name_en, kind: 'Community', desc: PAGE[r.wikidata] ? '' : 'an entry in the list of communities', own: ownOf(r),
      names: [...namesOf(r), ...({ Q202812: ['Ethiopian Jews'], Q208398: ['Karaism', 'קראים', 'qaraʾīm'], Q1105126: ['Malabar Jews', 'Kochinim', 'Yehudey Kochin'], Q628490: ['Juhuro', 'Juhuri'], Q2265699: ['Romaniotes', 'Rhōmaniôtes', 'Romanyotim'], Q657993: ['Yemeni Jews', 'Temanim', 'Yehudei Teman', 'اليهود اليمنيون'] }[r.wikidata] || [])] })),
  };
}
