# Judaism in Time: the design system

The source of the values is `site/design.json`. On 26 December 2026 a program compared its 24 colours with `prototype/assets/site.css`: all
are equal.

## Idea

A middle axis runs down the page. The name of the museum stands on it, with three parts on each side, on a phone too: Hebrew to its right, Latin letters to its left, the verse
number between. Content lies in bands with a hairline between them.
Six cells, and a seventh set apart, stand only where time is the subject: the first page, the calendar, the month. Every other page has one line with today.

## Colour

| | Light | Dark |
|---|---|---|
| Ground, second ground | `#EFE6F1`, `#E3D7E8` | `#2A1533`, `#372043` |
| Words, quiet words | `#1C1426`, `#4A3F58` | `#F1EAF5`, `#C7BAD2` |
| Links, main button | `#7A1FA2` | `#D7A0FF` |
| Words on that button | `#FFFFFF` | `#2A1533` |
| Visited | `#8A1F5A` | `#F0A6C8` |
| Frames; hairline | `#76688A`; `#C9B9D2` | `#9886AB`; `#5A4168` |
| Focus | `#0B5C7A` | `#FFD27A` |
| Marked verse or entry | `#FBEFC2` | `#55461F` |

Lowest contrast of any text: 5.95 to 1 (light), 7.15 to 1 (dark), both for links on the second ground; WCAG AA asks 4.5. The colours are
those of dusk, when the Jewish day begins. The purple is not called *tekhelet*, a shade that is debated (sources for both in
[01-concept.md](01-concept.md)). Today is the filled cell, and its date stands in words above it. The seventh cell keeps its double frame on every day.

## Type

| For | Typeface | Used now |
|---|---|---|
| Latin, reading | Gelasio | yes |
| Latin, interface | Reddit Sans, for its transliteration letters | yes |
| Hebrew, Yiddish, Ladino, Aramaic | Frank Ruhl Libre | yes |
| Biblical Hebrew with accents | Noto Serif Hebrew | yes |
| Commentators | Noto Rashi Hebrew | no: no commentary is collected |
| Arabic, Ethiopic, Greek, Cyrillic, Malayalam, Coptic | system faces | yes; they differ by device |

Base 19.5 px, scale 1.3, measure 62 characters, line height 1.7. Hebrew is set larger than the Latin beside it: 1.16 times with line height 1.8,
biblical text 1.34 times with 2.05, to leave room for points and accents. From 1600 px width all sizes grow in four steps, to 2.45
times at 3840 px.

**Budget:** 11 font files, 325,112 bytes; an English page loads 68,964 bytes of Latin faces, and 14,132 more where
Hebrew stands. Each family's licence lies beside its files.

## Shapes, spacing, texture, motion

- Corners: 10 px on controls, 6 px on panels, 3 px on pictures. No shadow, no gradient.
- The months stand seven in a row, then four, then two as the screen narrows.
- Buttons, fields and header links are at least 2.75 rem high.
- One texture: the double frame of the seventh cell. No star, candlestick, scroll, letter or divine name as ornament.
- Edges and grounds change in 140 ms. No motion carries meaning; with "reduce motion" there is none.

## Kinds of sentence

A word in a frame stands before the speaker's name: **The text tells** (a line under it), **Teaching** (double), **Finding** (thin),
**One view** (dotted), **A record states** (filled), **A witness tells** (a bar at each side), **A court found** (filled, with square corners).

**A gap** is named in one short phrase, after the word "To come:". The reasons stand once, at the end of the page. A person who lived through something has a kind of their
own (**Witness**), so that nobody who was harmed stands under "One view".

A warning before a hard page stands between two lines on the axis, in words, without a box. The map of centres is an outline and nothing else.

## Signature interactions

1. **The week:** on the pages about time it takes on this week's dates in the Hebrew calendar and marks today.
2. **The reader:** letters, vowels or accents, and the divine name in short form first, or as printed. The letters of the edition are kept in the page and never changed.
3. **The verse in the address:** `#at=32:4` marks it, and a button copies the reference.
4. **Print asks first:** the Hebrew of a sacred text goes to paper only if a box is ticked.

Without scripts the texts, lists and links remain; dates and choices are gone.

## Sizes

See `religions-engine/docs/engineering/03-four-designs-compared.md`.
