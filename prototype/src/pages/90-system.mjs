// Pages about the museum itself: search, every page by name, how it was made, not found.
import { html, page, voice, ph, src, CLDR } from '../chrome.mjs';
import { slug, tt, scriptLang, table, HOME } from '../words.mjs';

const ORDER = ['Day', 'Text', 'Weekly reading', 'Month', 'Festival', 'Community', 'Place', 'Person', 'Thing', 'Question', 'Remembrance', 'About'];
const PLURAL = { Day: 'Days of the week', Text: 'Texts', 'Weekly reading': 'Weekly readings', Month: 'Months', Festival: 'Festivals', Community: 'Communities', Place: 'Places', Person: 'People', Thing: 'Things', Question: 'Questions', Remembrance: 'Remembrance', About: 'About the museum' };

export default function (ctx) {
  const words = { idle: 'Type a name: a community, a place, a person, a month, a thing.', loading: 'Looking through the list of names…',
    none: 'Nothing here is called “{q}”.', hint: 'Try another spelling, or the name in its own script. The list below holds everything in this prototype.',
    one: '1 entry found', many: '{n} entries found', away: 'The search is away just now. The list below still works, and holds everything in this prototype.' };
  /** The names of a record in scripts other than Latin: from the record where it says the language, else by script. */
  const scripts = (r) => { const own = r.own || (r.names || []).filter(scriptLang).map((n) => [scriptLang(n), n]); const seen = new Set(); return own.filter(([, n]) => !seen.has(n) && seen.add(n)); };
  const kinds = () => { const known = new Set(ORDER); const odd = ctx.records.find((r) => !known.has(r.kind)); if (odd) throw new Error('a kind without a place in the list: ' + odd.kind);
    return ORDER.map((k) => [k, ctx.records.filter((r) => r.kind === k)]).filter(([, l]) => l.length); };
  // Months keep the order of the year; every other kind stands in the order of the alphabet.
  const sorted = (k, l) => (k === 'Month' ? l : [...l].sort((a, b) => a.title.localeCompare(b.title, 'en')));
  const byName = (level) => kinds().map(([k, l]) => html`<section class="band" id="${slug(PLURAL[k])}" aria-labelledby="k-${slug(k)}">${level === 2 ? html`<h2 id="k-${slug(k)}">${PLURAL[k]}</h2>` : html`<h3 id="k-${slug(k)}">${PLURAL[k]}</h3>`}
<ul class="results names">${sorted(k, l).map((r) => html`<li><span class="t"><a href="${r.url}">${r.title}</a> ${r.desc ? html` <small>${r.desc}</small>` : ''}</span> <span class="s">${scripts(r).map(([lang, n]) => tt(n, lang))}</span></li>`)}</ul></section>`);

  const search = () => html`
<section class="band mid"><h1>Search</h1>
<p class="lede">Find a name in any spelling or script that our files hold.</p>
<form class="find-here" role="search" aria-label="Search the museum" action="/search/" data-ui="search" data-index="/search-index.json"><label for="q2">A name, a word, a day</label> <input id="q2" name="q" type="search" autocomplete="off"><button type="submit">Search</button></form>
<p class="note">The search runs on your own device. What you type is not sent anywhere.</p>
<div data-search-out aria-live="polite" data-words='${JSON.stringify(words)}'><p>Without scripts the search cannot run. The list below holds everything in this prototype.</p></div></section>
<section class="band mid"><h2>Everything by name</h2></section>
${byName(3)}`;

  const glossary = () => html`
<section class="band mid"><h1>Every page by name</h1>
<p class="lede">${ctx.records.length} entries, grouped by kind. Latin letters stand on the left, and names in other scripts on the right.</p>
<p class="note">The names are as the records write them. No reader of these languages has checked them. ${ph('what each word means, in plain English', 'we have no word list with an open licence yet')}</p>
<p class="moves">${kinds().map(([k]) => html`<a class="btn" href="#${slug(PLURAL[k])}">${PLURAL[k]}</a> `)}</p></section>
${byName(2)}`;

  const used = { lekef: ['/', 'the first page'], opening: ['/things/hebrew-bible-castile/', 'a Hebrew Bible from Castile'], song: ['/things/hebrew-bible-castile/', 'a Hebrew Bible from Castile'] };
  const method = () => html`
<section class="band mid"><h1>How this museum was made, and what is not checked</h1>
<p class="lede">AI agents built it. No person has checked it.</p></section>
<section class="band mid" aria-labelledby="h-who"><h2 id="h-who">Who built it</h2>
${voice('record', html`<b>This museum, about itself</b>`, html`<p>AI agents (Claude models of Anthropic) designed these pages, chose the records and wrote the words that are not quotations. A founder commissioned the work and decides what is published.</p>
<p>No person has checked the texts, the names, the dates or the pictures. No member of any community has read the page about it. Where such a reader finds a fault, the museum is wrong, not the community.</p>
<p>Nothing that you do here calls an AI model.</p>`)}</section>
<section class="band mid" aria-labelledby="h-real"><h2 id="h-real">Real or marked</h2>
<p>Every date, name, number and picture comes from a file with a named source, and the source stands beside it. What is missing is named, like this: ${ph('a prayer in its own words', 'this one is only an example')}. The reasons stand together at the end of each page. Nothing stands between the two.</p></section>
<section class="band mid" aria-labelledby="h-kinds"><h2 id="h-kinds">Kinds of sentence</h2>
<p>A word and the shape of its frame say what kind of sentence follows. Colour is never the only sign.</p>
${voice('tells', html`<b>a named text</b>`, html`<p>What a text itself says. It is not a finding about the past.</p>`)}
${voice('teaching', html`<b>a named teacher or community</b>`, html`<p>What a community or a teacher teaches.</p>`)}
${voice('finding', html`<b>named researchers</b>`, html`<p>What research or excavation has found.</p>`)}
${voice('view', html`<b>one side</b>`, html`<p>What one side holds where people differ. The other sides stand beside it.</p>`)}
${voice('witness', html`<b>a person who was there</b>`, html`<p>What a person who lived through something says about it. It is never set down as one view among others.</p>`)}
${voice('court', html`<b>a named court or commission</b>`, html`<p>What a court or a commission has established. It is a fact, never one view among others.</p>`)}
${voice('record', html`<b>a named record or report</b>`, html`<p>What a record states.</p>`)}</section>
<section class="band mid" aria-labelledby="h-texts"><h2 id="h-texts">Texts</h2>
<p>No verse was typed, completed or corrected from memory. A program copied each one from a named edition. The page of a text names its edition, its translator and its licence.</p>
<p><a href="/about/the-name/">How this museum treats the divine name</a>, on the screen and on paper.</p></section>
<section class="band mid" aria-labelledby="h-cal"><h2 id="h-cal">The calendar</h2>
<p>The names of the days and months come from ${CLDR}. Today’s date is computed by your browser, from the clock of your device. Nobody has compared either with a printed Jewish calendar.</p></section>
<section class="band" aria-labelledby="h-pic"><h2 id="h-pic">Pictures</h2>
${table('Pictures', 'The pictures of this prototype. AI agents looked at each one before use. No person has.', ['Picture', 'Made by', 'Licence', 'Shown on', 'Care'],
    Object.values(ctx.pictures).map((p) => html`<tr><th scope="row">${p.title}</th><td>${p.by}</td><td>${p.licence}</td><td><a href="${used[p.id][0]}">${used[p.id][1]}</a></td><td>${p.care.includes('divine-name') ? 'Behind a choice: it shows or may show the divine name' : 'None'}</td></tr>`))}
<p class="note">A picture was made smaller, and nothing else was changed. No picture made by AI is used.</p></section>
<section class="band" aria-labelledby="h-src"><h2 id="h-src">Sources</h2>
${table('Sources', 'What this prototype took, and from where.', ['Source', 'What was taken', 'Licence'], [
    ['Westminster Leningrad Codex, Open Scriptures Hebrew Bible', 'The Hebrew of the texts', ctx.content('genesis-1').versions[0].licence],
    [ctx.content('genesis-1').versions[1].edition, 'The English of the texts', ctx.content('genesis-1').versions[1].licence],
    ['Wikidata', 'Names, dates and one point on the map', 'CC0'],
    ['Wikipedia, in English', 'One sentence or two for each record, quoted exactly', 'CC BY-SA 4.0'],
    ['Pleiades', 'Places of the ancient world', ctx.content('places').source.license.replace(' (Pleiades)', '')],
    ['Natural Earth', 'The land on the map', 'public domain'],
    ['Four museums: the Met, the Walters, Chicago, Cleveland', 'The records of the objects', 'open data; the licence stands with each object'],
    ['The Avalon Project', 'The judgment of the International Military Tribunal', ctx.content('nuremberg').licence],
  ].map(([a, b, c]) => html`<tr><th scope="row">${a}</th><td>${b}</td><td>${c}</td></tr>`))}
<p class="note">Wikipedia and Wikidata can be edited by anyone. They are a first step, not the ground of a museum.</p></section>
<section class="band mid" aria-labelledby="h-write"><h2 id="h-write">Write to us</h2><p><a href="mailto:judaism@islam.museum">judaism@islam.museum</a></p></section>
<section class="band mid" aria-labelledby="h-not"><h2 id="h-not">Not here yet</h2>
<p>${ph('sound that someone has listened to and checked', 'until then the sounds library only says where recordings can be heard')}</p></section>`;

  const notFound = () => html`
<section class="band mid"><h1>There is no page here</h1>
<p class="lede">Go back to this week, or look for a name.</p>
<p class="moves"><a class="btn go" href="/">This week</a> <a class="btn" href="/glossary/">Every page by name</a> <a class="btn" href="/search/">Search</a></p></section>`;

  const p = (path, title, desc, body, crumb = [HOME, [path, title]]) => [path, () => page({ path, title, desc, crumb, body: body() })];
  return {
    pages: Object.fromEntries([
      p('/search/', 'Search', 'Find a community, a place, a person, a month or a thing by name.', search),
      p('/glossary/', 'Every page by name', 'Every entry of this prototype, grouped by kind, with its names in every script on file.', glossary),
      p('/about/method/', 'How this museum was made', 'AI agents built this museum. Where its words come from, and what no person has checked.', method),
      p('/404.html', 'No page here', 'There is no page at this address.', notFound, []),
    ]),
    records: [{ url: '/about/method/', title: 'How this museum was made', kind: 'About', desc: 'who built it, and what is not checked', own: [], names: ['method', 'sources', 'AI', 'about', 'pictures', 'licences'] }],
  };
}
