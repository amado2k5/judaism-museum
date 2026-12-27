// Ask: hard questions. What a court has established is stated as fact. Where people differ, each voice is named.
import { html, page, voice, ph, src } from '../chrome.mjs';
import { list, table, HOME } from '../words.mjs';

const Q = ['/questions/', 'Ask'];
const HOLO = '/remembrance/the-holocaust/', WHO = '/questions/who-belongs/';

export default function (ctx) {
  const J = ctx.content('nuremberg'); const par = new Map(J.paragraphs);
  /** An exact quotation of the Tribunal. It must stand in the extract letter for letter, or nothing is built. */
  const tribunal = (n, text, cut = '') => { if (!par.get(n)?.includes(text)) throw new Error(`not in paragraph ${n} of the judgment: ${text}`);
    return voice('court', html`<b>The Tribunal speaks</b> · paragraph ${n} of our extract`, html`<blockquote>“${text}${cut}”</blockquote>`); };
  const judgment = () => src({ title: J.title, by: J.issued_by, where: J.source_url, licence: J.licence, checked: false });

  const landing = () => html`
<section class="band mid"><h1>Ask</h1><p class="lede">Hard questions, and who answers them.</p>
<p>What courts and commissions have established is stated here as fact. Where people differ, each voice is named and speaks for itself. The museum gives no verdict.</p></section>
<section class="band" aria-label="The questions of this prototype"><ul class="cells">
<li><h2><a href="${WHO}">Who is a Jew, and who says so?</a></h2><p>The frame of the answer: which voices will stand there, each in its own words.</p></li>
</ul></section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Questions still to come</h2>
${list(ph('blood libel: a lie that killed', 'we do not have the sources yet'),
    ph('the massacres of 1096', 'we do not have the sources yet'),
    ph('Zionism, Israel and Palestine: Jewish and Palestinian voices, each labelled, without a verdict', 'we do not have the sources yet'),
    ph('how Jews left Arab lands, and why', 'we do not have the sources yet'),
    ph('women, leadership and divorce', 'we do not have the sources yet'),
    ph('abuse in communities, and what commissions found', 'we do not have the sources yet'))}
<p class="moves"><a class="btn" href="/calendar/">Around the year</a></p></section>`;

  const holocaust = () => html`
<section class="band mid"><h1>The Holocaust</h1>
<div class="warn"><b>Before you read.</b> This page is about the murder of Jewish women, men and children. It holds short passages from the judgment of a court. It has no picture. You can leave it at any time: <a href="/">back to the first page</a>.</div>
<p>The persecution and murder of the Jews of Europe is an established fact. In 1946 the International Military Tribunal at Nuremberg set out what had been proved before it. This page quotes the Tribunal. The number of the murdered comes from research today.</p>
<p class="note">The words are the English of 1946. Spelling and spacing are as in our extract. The title and the date of the judgment are still to be compared with the printed volume.</p></section>
<section class="band mid" aria-labelledby="h-proved"><h2 id="h-proved">What was proved</h2>
${tribunal(2, 'The persecution of the Jews at the hands of the Nazi Government has been proved in the greatest detail before the Tribunal. It is a record of consistent and systematic inhumanity on the greatest scale.')}
${judgment()}</section>
<section class="band mid" aria-labelledby="h-six"><h2 id="h-six">Six million</h2>
<p>About six million Jewish women, men and children were murdered. The Nazi state of Germany did this, with its allies and helpers.</p>
<p>Historians count from the documents of the murderers, and from the numbers of people who lived in each land before and after. About 2.7 million were murdered in five killing centres. About 2 million were shot. The others were murdered in camps, in ghettos and in other places.</p>
${src({ title: 'How Many People did the Nazis Murder?', by: 'United States Holocaust Memorial Museum, Holocaust Encyclopedia', where: 'https://encyclopedia.ushmm.org/content/en/article/documenting-numbers-of-victims-of-the-holocaust-and-nazi-persecution', licence: 'told in our own words', checked: false })}
<p>The Tribunal heard the same total in 1946. It came from one of the men who organised the murder.</p>
${tribunal(24, 'Adolf Eichmann, who had been put in charge of this programme by Hitler, has estimated that the policy pursued resulted in the killing of 6,000,000 Jews', ' […]')}
${judgment()}</section>
<section class="band mid" aria-labelledby="h-before"><h2 id="h-before">In Germany, before the war</h2>
${tribunal(8, 'A series of discriminatory laws were passed, which limited the offices and professions permitted to Jews; and restrictions were placed on their family life and their rights of citizenship.')}
${tribunal(8, 'Pogroms were organised which included the burning and demolishing of synagogues, the looting of Jewish businesses, and the arrest of prominent Jewish business men.')}
${judgment()}</section>
<section class="band mid" aria-labelledby="h-war"><h2 id="h-war">In the occupied lands, during the war</h2>
${tribunal(12, 'Jews were required to register, were forced to live in ghettoes, to wear the yellow star, and were used as slave labourers.')}
<p>In the next passage the Tribunal writes the murderers’ own term in quotation marks, and says what it meant.</p>
${tribunal(12, 'In the summer of 1941, however, plans were made for the " final solution" of the Jewish question in all of Europe. This " final solution " meant the extermination of the Jews', ' […]')}
<p>The next passage is about the Einsatzgruppen, special units of the German Security Police and SD.</p>
${tribunal(13, 'Altogether the Einsatzgruppen operating in the occupied Baltic States killed over 135,000 Jews in three months.')}
<p class="note">This number was stated in 1946, for one region and three months. ${ph('the number for this region from research today', 'we have no source on it yet')}</p>
${judgment()}</section>
<section class="band mid" aria-labelledby="h-people"><h2 id="h-people">The people</h2>
<p>A judgment speaks about crimes. It does not tell who the people were. That is the greatest gap on this page.</p>
${list(ph('the names of the murdered: women, men and children, and their lives before', 'we have no list of names yet'),
    ph('survivors in their own words', 'we have no testimony yet'),
    ph('Sephardi and North African victims, from Salonica to Tunisia', 'we have no source yet'),
    ph('resistance and rescue', 'we have no source yet'),
    ph('how many people were murdered, land by land', 'we have no source yet'),
    ph('how communities remember, and on which days', 'we have no source yet'))}</section>
<section class="band mid" aria-labelledby="h-how"><h2 id="h-how">How this page was made</h2>
<p class="note">The judgment also holds words of the murderers. They are not quoted here. The judgment gives a higher number for the killing centres than research does today. The total of about six million stands.</p>
<p class="note">What churches and Christians did, and failed to do, is told by the sister museum of Christianity. ${ph('a link to its page', 'that museum has no public address yet')}</p>
<p class="moves"><a class="btn" href="/questions/">Ask</a></p></section>`;

  const VOICES = ['Conservative and Masorti', 'Haredi', 'Hasidic', 'Humanistic', 'Modern Orthodox', 'Reconstructionist', 'Reform, Liberal and Progressive', 'Secular and cultural'];
  const PEOPLES = ['Beta Israel', 'Karaite', 'Mizrahi', 'Sephardi'];
  const whoPage = () => html`
<section class="band mid"><p class="kick">A question with many answers</p><h1>Who is a Jew, and who says so?</h1>
<p class="lede">This page shows the frame only. No voice speaks here yet.</p>
<p>Each movement and each community will answer in its own words, with a name, a place and a year. The order is the alphabet. The museum gives no answer of its own, and never decides whether a person is a Jew.</p></section>
<section class="band" aria-labelledby="h-voices"><h2 id="h-voices">Voices of the movements</h2>
<div class="sides">${VOICES.map((v) => voice('view', html`<b>${v}</b>`, html`<p>${ph('its own words on birth, on descent through mother or father, and on conversion', 'we have no document of the movement yet')}</p>`))}</div></section>
<section class="band" aria-labelledby="h-peoples"><h2 id="h-peoples">Voices of communities</h2>
<div class="sides">${PEOPLES.map((v) => voice('view', html`<b>${v}</b>`, html`<p>${ph('its own words on who belongs, and on who may decide it', 'we have no document of the community on this yet')}</p>`))}</div></section>
<section class="band mid" aria-labelledby="h-doubted"><h2 id="h-doubted">Communities that others have doubted</h2>
<p>More than one community has had to hear that it does not belong. Here are two of them, in the order of the alphabet.</p>
<h3><a href="/communities/beta-israel/#doubted">Beta Israel</a></h3>
<p>The rabbinate of Israel did not recognise them as Jews until 1973. In 1975 the government recognised them as Jews who may come under the Law of Return.</p>
${src({ title: 'Background Report: 2,000 Years of Isolation', by: 'Jewish Telegraphic Agency, 7 January 1985', where: 'https://www.jta.org/archive/background-report-2000-years-of-isolation', licence: 'told in our own words', checked: false })}
<h3><a href="/communities/karaites/">Karaites</a></h3>
<p>They call themselves Karaite Jews. They do not hold that the Talmud comes from heaven.</p>
${src({ title: 'Karaite Customs and Traditions', by: 'The Karaite Jews of America', where: 'https://karaites.org/karaite-customs-and-traditons/', licence: 'told in our own words', checked: false })}
<p>${ph('what the authorities of Israel have decided about Karaites', 'we have no source yet')}</p></section>
<section class="band mid" aria-labelledby="h-more"><h2 id="h-more">Other voices</h2>
${list(ph('people who were asked to prove that they belong, in their own words', 'we have no testimony yet'),
    ph('people who converted, in their own words', 'we have no testimony yet'),
    ph('what the laws of states have said', 'we have no text of a law yet'),
    ph('other groups that some doubt: how each sees itself, and who disagrees', 'we have no sources yet'))}
<p class="moves"><a class="btn" href="/communities/">Communities</a> <a class="btn" href="/questions/">Ask</a></p></section>`;

  return {
    pages: {
      '/questions/': () => page({ path: '/questions/', title: 'Ask', desc: 'Hard questions: what courts have established as fact, and who answers where people differ.', crumb: [HOME, Q], body: landing() }),
      [HOLO]: () => page({ path: HOLO, title: 'The Holocaust', desc: 'Established facts: six million murdered, and what the International Military Tribunal found. No picture is shown.', crumb: [HOME, [HOLO, 'The Holocaust']], body: holocaust() }),
      [WHO]: () => page({ path: WHO, title: 'Who is a Jew, and who says so?', desc: 'The frame of a question that each movement and community will answer in its own words.', crumb: [HOME, Q, [WHO, 'Who belongs']], body: whoPage() }),
    },
    records: [
      { url: HOLO, title: 'The Holocaust', kind: 'Remembrance', desc: 'established facts, in the words of a court', own: [], names: ['Holocaust', 'International Military Tribunal', 'Nuremberg'] },
      { url: WHO, title: 'Who is a Jew, and who says so?', kind: 'Question', desc: 'the frame only', own: [], names: ['who belongs', 'Beta Israel', 'Karaites', 'Sephardi', 'Mizrahi', 'conversion', 'descent', 'membership'] },
    ],
  };
}
