# Judaism in Time: the structure

## Page types

Any record can carry names by language, sources with licence, care flags, and "not yet checked by a person". All types are built except the last.

| Page type | Address | Purpose | Fields it needs |
|---|---|---|---|
| First screen | `/` | What time it is | today's date (from the browser); tables of readings and festivals (both missing) |
| Calendar; the month | `/calendar/`, `/month/` | The months and what each holds | months by name and length; days, and who keeps them |
| Festival, fast, day of memory | `/calendar/<slug>/` | One day or season | names; month and day in each reckoning; verses; how each community keeps it |
| Weekly reading | `/week/<slug>/` | One portion, facing pages | cycle, first and last verse, who reads it so, edition, translation, sound |
| Texts | `/texts/`, `/texts/<slug>/` | The reader | original, named translation, licence, verse numbers, dated voices under a verse |
| Communities | `/communities/`, `/communities/<slug>/` | A community by its own account | own names, self-description, records, places, who disagrees |
| Centres | `/centres/`, `/centres/<slug>/` | A place of Jewish life | names, point, precision, centuries with source (missing) |
| People | `/people/`, `/people/<slug>/` | A person | names, dates with who states them, places, own words |
| Things | `/things/`, `/things/<slug>/` | An object | holder, number, date, material, earlier owners, picture with licence and care |
| Ask | `/questions/`, `/questions/<slug>/` | A hard question | what is established and by whom; then voices with name, place, year |
| Shared subjects | `/shared/`, `/shared/<slug>/` | A subject of several museums | our part, who tells the rest, one neutral list of dates (missing) |
| Names; search | `/glossary/`, `/search/` | Any name in any script on file | read from the records |
| About | `/about/method/`, `/about/the-name/` | How it was made; the divine name | read from the data; cited sources |
| Not found | `/404.html` | Three ways on | nothing |
| Relations | `/chain/` | How records hang together | typed links with a source. **Planned** |

## Navigation

The header has six words: **Calendar, Texts, Communities, Centres, People, Ask**. Things and Shared subjects still need a link in the footer.

**From one record to the next** there are three moves:

| Move | Asks | Leads to | Today |
|---|---|---|---|
| **To its day** | When is this? | the record's month, week or day | on Sukkot and `/month/` |
| **Around the year** | What is near it in time? | the calendar at that point | always the head of `/calendar/` |
| **Ask** | What do people disagree about here? | the question that concerns it | `/questions/who-belongs/` from communities, else `/questions/` |

A record without a day leaves "To its day" out; it gets no invented one. Text pages have no moves yet. That is to be mended first.

## A page with little material

1. It opens by saying that little is on file, and that the gap is in our collecting. See `/communities/romaniotes/`.
2. What is missing is named where it is missing. The reasons stand together at the end of the page.
3. A name, a source and one fact make an entry with its own anchor (`/communities/#cochin-jews`), not a page.
4. Proposal for step 2: a page needs a voice from inside, a text, a dated object, or a place with a source for Jewish life there.

## Time

The calendar is the spine. The visitor's browser computes the date, and the page says that nobody has compared it with a printed calendar.

**More than one cycle.** The yearly cycle of readings is Babylonian; in Palestine, and in Egypt as late as 1170, the Torah was read over about
three years, in more than one arrangement (source in [01-concept.md](01-concept.md)). So a portion names its cycle. Where two are on
file they stand beside each other, with place and period, in the order of the alphabet. Neither is called the rule.

**More than one reckoning.** Karaites and Beta Israel have reckonings of their own (from general knowledge; needs a source). A
festival page therefore has a row for each community and its day, not one date with footnotes.

The prototype shows one reckoning and one portion, and nothing beside them yet.

**History** has no single line. It is reached through the centuries of a place and of a community. What a text tells and what an excavation
found never share a sentence.

## The map

`/centres/` is a list with a drawing above it; each mark is also a line of the list. The projection is Miller, cut from Rome to Babylon,
where the 11 points on file lie. It draws northern lands too large, so sizes must not be compared on it. It has no state borders, no
arrows and no origin. Step 2 needs points from Ethiopia, Yemen, India, Central Asia, the rest of Europe, North Africa and the Americas,
with dates: only then can a visitor step through the centuries.
