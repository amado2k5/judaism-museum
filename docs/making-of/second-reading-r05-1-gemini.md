religions-build-gemini-judaism-r05-1-20261227-223400.md

# Editorial Review: Public Catalogue Packet `judaism-r05-1`

**Role:** Independent Museum Editor
**Date:** December 27, 2026
**Scope:** 12 catalogue records, 8 named sources, and 4 `tables_or_versions` entries in `judaism-r05-1.txt`.

## Verification Status & Methodology
* **Directly Inspected:** All JSON fields, internal cross-references, citations, wording, and license metadata within `judaism-r05-1.txt`.
* **Unverified External Claims:** No external source URLs were opened during this session (e.g., `gutenberg.org/ebooks/73092` line numbers, `sefaria.org`, `ebible.org`, `github.com/openscriptures/morphhb`, `tanach.us`, `opensiddur.org`, and `nli.org.il`). All claims relying on external file contents, exact line numbers, or publisher license assertions remain unverified pending direct file/URL inspection.

---

## Record-by-Record Review

### 1. `work/deuteronomy` — Deuteronomy
* **Unsupported Statements:** `desc` ("as the edition of 1917 orders it") and `tie` ("The edition of 1917 prints it among the holy scriptures") depend on `source/jps-1917`, which was not opened.
* **Necessary Corrections / Gaps:** Clarify why Deuteronomy uses `source/jps-1917` while `work/leviticus` uses `source/sefaria-jps-1917` for the same 1917 JPS translation. Add a structural note explaining the work's place as the fifth book of the Torah.

### 2. `work/leviticus` — Leviticus
* **Unsupported Statements:** Same as above, relying on unverified `source/sefaria-jps-1917`.
* **Necessary Corrections / Gaps:** Standardize the citation source with `work/deuteronomy` or document why two different repository mirrors of the 1917 JPS edition are cited as separate sources.

### 3. `work/mishnah` — Mishnah
* **Unsupported Statements:** Specific line citation (`line 4448` of `source/gutenberg-73092`) and quotation attribution to Michael Friedländer are unverified externally.
* **Necessary Corrections / Gaps:**
  * **Schema Gap:** Missing a record-level `lic` field (even though `source/gutenberg-73092` is marked `pd`).
  * **Editorial Nuance:** Friedländer's statement is a 19th-century summary. Describing the Mishnah merely as "mostly without argumentation" simplifies a text that records numerous rabbinic disputes and debates; add brief editorial context.

### 4. `work/babylonian-talmud` — Babylonian Talmud
* **Unsupported Statements:** Citation (`line 4454` of `source/gutenberg-73092`) and Friedländer quote are unverified externally.
* **Necessary Corrections / Gaps:**
  * **Schema Gap:** Missing a record-level `lic` field.
  * **Mismatch:** The quoted passage (`said`) describes the *Talmud* in general (Halachah and Agada) rather than the *Babylonian Talmud* specifically (e.g., its redaction date, language, or distinction from the Jerusalem Talmud). Replace or supplement the quote with text specific to the Babylonian Talmud.

### 5. `work/mishneh-torah` — Mishneh Torah
* **Unsupported Statements:** Citation (`line 4494` of `source/gutenberg-73092`) and Friedländer quote are unverified externally.
* **Necessary Corrections / Gaps:**
  * **Schema Gap:** Missing a record-level `lic` field.
  * **Wording / Date Precision:** "Twelfth century" is accurate but broad; standard museum catalogue practice should specify completion around c. 1170–1180 CE.

### 6. `work/kuzari` — Kuzari
* **Unsupported Statements:** Citation (`line 814` of `source/gutenberg-73092`) and Friedländer quote are unverified externally.
* **Necessary Corrections / Gaps:**
  * **Schema Gap:** Missing a record-level `lic` field.
  * **Tone / Date Gap:** Add composition date (c. 1140 CE) and original language (Judeo-Arabic). Replace "as a talk with the king" with "framed as a dialogue with the king." Note that the target of `rel` (`tradition/khazars`) is not defined in this packet.

### 7. `work/keter-malkhut` — Keter Malkhut
* **Unsupported Statements:** Citation (`line 755` of `source/gutenberg-73092`) and Friedländer quote are unverified externally.
* **Necessary Corrections / Gaps:**
  * **Schema Gap:** Missing a record-level `lic` field.
  * **Content Gap:** The `said` excerpt summarizes ibn Gabirol's view of faith and the soul but does not actually name *Keter Malkhut* or provide its date (11th century) or liturgical context (Yom Kippur).

### 8. `work/passover-haggadah` — Passover Haggadah
* **Unsupported Statements:** Citation (`line 11244` of `source/gutenberg-73092`) and Friedländer quote are unverified externally.
* **Necessary Corrections / Gaps:**
  * **Schema Gap:** Missing a record-level `lic` field.
  * **Inclusivity / Unfairness Check:** Stating "The first two evenings of Passover" reflects Diaspora practice without noting that in Israel and some Reform communities the Seder is observed on the first evening only. Amend wording to avoid presenting one custom as universal.

### 9. `passage/haazinu-deuteronomy-32` — Deuteronomy 32, Ha'azinu
* **Unsupported Statements:** Claim that "verses 1–43 are a song that Torah scrolls write in two columns" is unsourced within `source/wlc` metadata.
* **Necessary Corrections / Gaps:** Add a `desc` field for parity with other passage records.

### 10. `passage/leviticus-23-1-to-22` — Leviticus 23:1–22
* **Unsupported Statements:** Relies on unverified `source/sefaria-tanach`.
* **Necessary Corrections / Gaps:** No textual errors found internally; ensure `rel` targets (`feast/shabbat`, `feast/passover`, `feast/shavuot`) exist in the broader catalogue.

### 11. `passage/leviticus-23-23-to-44` — Leviticus 23:23–44
* **Unsupported Statements:** Relies on unverified `source/sefaria-tanach`.
* **Necessary Corrections / Gaps:** Note for clarity that `feast/rosh-hashanah` appears in Leviticus 23:24 as a day of remembrance/shouting (*zikaron teruah*), not under its later rabbinic name.

### 12. `passage/mishnah-pesachim-10` — Mishnah Pesachim 10, the Passover meal
* **Unsupported Statements:** Relies on unverified `source/sefaria-mishnah-1913`.
* **Necessary Corrections / Gaps:** Verify the license of `source/sefaria-community` (`cc0`) in `tables_or_versions` (`en-sefaria`), as community-contributed translations on Sefaria vary in license status across texts.

---

## Summary of Systemic Issues
1. **License Field Consistency:** 6 of 12 records (all records citing `source/gutenberg-73092`) omit the `lic` field.
2. **Over-reliance on a Single 19th-Century Source:** Michael Friedländer's *The Jewish Religion* (1891) is the sole source for all six rabbinic, philosophical, and liturgical `work/` records. Modern museum editing should pair historical summaries with contemporary scholarly references.
3. **Unresolved External Citations:** Line-number references in `gutenberg-73092` are brittle and unverified; section/chapter citations are more durable.
4. **Source Deduplication:** `source/jps-1917` and `source/sefaria-jps-1917` refer to the same 1917 translation and should be linked or explained.
