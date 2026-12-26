// Ask: hard questions. What a court has established is stated as fact. Where people differ, each voice is named.
import { html, page, voice, ph, src } from '../chrome.mjs';
import { list, table, HOME } from '../words.mjs';

const Q = ['/questions/', 'Ask'];
const HOLO = '/questions/the-holocaust/', WHO = '/questions/who-belongs/';

export default function (ctx) {
  const J = ctx.content('nuremberg'); const par = new Map(J.paragraphs);
  /** An exact quotation of the Tribunal. It must stand in the extract letter for letter, or nothing is built. */
  const tribunal = (n, text, cut = '') => { if (!par.get(n)?.includes(text)) throw new Error(`not in paragraph ${n} of the judgment: ${text}`);
    return voice('record', html`<b>The Tribunal speaks</b> · paragraph ${n} of our extract`, html`<blockquote>“${text}${cut}”</blockquote>`); };
  const judgment = () => src({ title: J.title, by: J.issued_by, where: J.source_url, licence: J.licence, checked: false });

  const landing = () => html`
<section class="band mid"><h1>Ask</h1><p class="lede">Hard questions, and who answers them.</p>
<p>What courts and commissions have established is stated here as fact. Where people differ, each voice is named and speaks for itself. The museum gives no verdict.</p></section>
<section class="band" aria-label="The questions of this prototype"><ul class="cells">
<li><h2><a href="${HOLO}">What does the record of the Holocaust state?</a></h2><p>Established facts, in the words of the International Military Tribunal. No picture is shown.</p></li>
<li><h2><a href="${WHO}">Who is a Jew, and who says so?</a></h2><p>The frame of the answer: which voices will stand there, each in its own words.</p></li>
</ul></section>
<section class="band mid" aria-labelledby="h-come"><h2 id="h-come">Questions still to come</h2>
${list(ph('blood libel: a lie that killed', 'the sources are not harvested yet'),
    ph('the massacres of 1096', 'the sources are not harvested yet'),
    ph('Zionism, Israel and Palestine: Jewish and Palestinian voices, each labelled, without a verdict', 'the sources are not harvested yet'),
    ph('how Jews left Arab lands, and why', 'the sources are not harvested yet'),
    ph('women, leadership and divorce', 'the sources are not harvested yet'),
    ph('abuse in communities, and what commissions found', 'the sources are not harvested yet'))}
<p class="moves"><a class="btn" href="/calendar/">Around the year</a></p></section>`;

  const holocaust = () => html`
<section class="band mid"><p class="kick">Established fact</p><h1>The Holocaust</h1>
<div class="warn"><b>Before you read.</b> This page is about the murder of Jewish women, men and children. It holds short passages from the judgment of a court. It has no picture. You can leave it at any time: <a href="/questions/">back to the questions</a>.</div>
<p>The persecution and murder of the Jews of Europe is an established fact. In 1946 the International Military Tribunal at Nuremberg set out what had been proved before it. This page quotes the Tribunal, and nobody else.</p>
<p class="note">The words are the English of 1946. Spelling and spacing are as in our extract. The title and the date of the judgment are still to be compared with the printed volume.</p></section>
<section class="band mid" aria-labelledby="h-proved"><h2 id="h-proved">What was proved</h2>
${tribunal(2, 'The persecution of the Jews at the hands of the Nazi Government has been proved in the greatest detail before the Tribunal. It is a record of consistent and systematic inhumanity on the greatest scale.')}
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
<p class="note">This number was stated in 1946, for one region and three months. ${ph('the number established by later research', 'no modern research is harvested yet')}</p>
${judgment()}</section>
<section class="band mid" aria-labelledby="h-people"><h2 id="h-people">The people</h2>
<p>A judgment speaks about crimes. It does not tell who the people were. That is the greatest gap on this page.</p>
${list(ph('names of women, men and children who were murdered, and their lives before', 'no list of names is harvested yet'),
    ph('survivors in their own words', 'no testimony is harvested yet'),
    ph('Sephardi and North African victims, from Salonica to Tunisia', 'no source is harvested yet'),
    ph('resistance and rescue', 'no source is harvested yet'),
    ph('how many people were murdered, land by land, as modern research has established it', 'no modern research is harvested yet'),
    ph('how communities remember, and on which days', 'no source is harvested yet'))}</section>
<section class="band mid" aria-labelledby="h-how"><h2 id="h-how">How this page was made</h2>
<p class="note">Our extract also holds the words of perpetrators and other figures of 1946. They are not quoted here. Later research has revised some findings of that year, and a modern source must stand beside them first.</p>
<p class="note">What churches and Christians did, and failed to do, is told by the sister museum of Christianity. ${ph('a link to its page', 'that museum has no public address yet')}</p>
<p class="moves"><a class="btn" href="/questions/">Ask</a></p></section>`;

  const VOICES = ['Conservative and Masorti', 'Haredi', 'Hasidic', 'Humanistic', 'Modern Orthodox', 'Reconstructionist', 'Reform, Liberal and Progressive', 'Secular and cultural'];
  const whoPage = () => html`
<section class="band mid"><p class="kick">A question with many answers</p><h1>Who is a Jew, and who says so?</h1>
<p class="lede">This page shows the frame only. No voice speaks here yet.</p>
<p>Each movement will answer in its own words, with a name, a place and a year. The order is the alphabet. The museum gives no answer of its own, and never decides whether a person is a Jew.</p></section>
<section class="band" aria-labelledby="h-voices"><h2 id="h-voices">Voices of the movements</h2>
<div class="sides">${VOICES.map((v) => voice('view', html`<b>${v}</b>`, html`<p>${ph('its own words on birth, on descent through mother or father, and on conversion', 'no document of the movement is harvested yet')}</p>`))}</div></section>
<section class="band mid" aria-labelledby="h-more"><h2 id="h-more">Other voices</h2>
${list(ph('people who were asked to prove that they belong, in their own words', 'no testimony is harvested yet'),
    ph('people who converted, in their own words', 'no testimony is harvested yet'),
    ph('what the laws of states have said', 'no law is harvested yet'),
    ph('groups whose membership is disputed: how each sees itself, and who disagrees', 'only the frame of one such page exists'))}
<p>That one page is about the <a href="/communities/karaites/">Karaites</a>.</p>
<p class="moves"><a class="btn" href="/communities/">Communities</a> <a class="btn" href="/questions/">Ask</a></p></section>`;

  return {
    pages: {
      '/questions/': () => page({ path: '/questions/', title: 'Ask', desc: 'Hard questions: what courts have established as fact, and who answers where people differ.', crumb: [HOME, Q], body: landing() }),
      [HOLO]: () => page({ path: HOLO, title: 'The Holocaust', desc: 'Established facts, in the words of the International Military Tribunal. No picture is shown.', crumb: [HOME, Q, [HOLO, 'The Holocaust']], body: holocaust() }),
      [WHO]: () => page({ path: WHO, title: 'Who is a Jew, and who says so?', desc: 'The frame of a question that each movement will answer in its own words.', crumb: [HOME, Q, [WHO, 'Who belongs']], body: whoPage() }),
    },
    records: [
      { url: HOLO, title: 'The Holocaust', kind: 'Question', desc: 'established facts, in the words of a court', own: [], names: ['Holocaust', 'International Military Tribunal', 'Nuremberg'] },
      { url: WHO, title: 'Who is a Jew, and who says so?', kind: 'Question', desc: 'the frame only', own: [], names: ['who belongs', 'conversion', 'descent', 'membership'] },
    ],
  };
}
