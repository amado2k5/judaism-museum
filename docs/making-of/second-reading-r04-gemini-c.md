religions-build-gemini-judaism-r04-c-20261227-150000.md

# Second-Reader Report: Judaism Packet R-04-6 / R-04-7 / R-04-8

## Faults Found

### `tradition/african-hebrew-israelites`
- **Severity:** MEDIUM
- **Exact words:** `They say that they descend from the Israelites of the Bible. They do not call themselves followers of modern Judaism.1` (and footnote `1` vs `2` / `3`)
- **Why:** Footnote numbers are mismatched with the `[n]` source blocks listed below. Source `[1]` (Miller 2020) says they reject any identification with modern Jewish community or practice; source `[2]` (Esensten 2019) is the 2019 study that counts approximately 3,000 people; source `[3]` (Ben-Rafael / *From Diaspora to Religious Pluralism*, p. 10) is the one that discusses the Israeli government refusing them the right of return. On the page, the footnotes are shifted (`1` is used for the 2019 study count, `2` for the government refusing right of return).
- **Corrected sentence:**
  - `They say that they descend from the Israelites of the Bible. They do not call themselves followers of modern Judaism.[1]`
  - `The government of Israel did not accept this, and at first refused them the right of return.[3]`
  - `A study of 2019 counts about 3,000 people.[2]`

### `tradition/khazars`
- **Severity:** MEDIUM
- **Exact words:** `A scholar of his time doubted that they ever took up Judaism.2`
- **Why:** Source `[2]` (Réthelyi 2021, *Hungarian Jewish Stories of Origin*, pp. 1–4) does not mention any scholar of Samuel Kohn's time doubting that the Khazars took up Judaism in the provided lines.
- **Corrected sentence:** Remove the second sentence, or cite a source line that carries it. What source `[2]` carries is: `Samuel Kohn, a rabbi in Hungary in the nineteenth century, argued for a common origin of Hungarians and Jews dating back to the Khazar Empire.`

- **Severity:** LOW
- **Exact words:** `A study of 2026 keeps the history of the Karaites of Eastern Europe apart from theories that derive them from the Khazars.3`
- **Why:** Source `[3]` does not print a publication year (`2026`) in the provided lines.
- **Corrected sentence:** `A study keeps the history of the Karaites of Eastern Europe apart from theories that derive them from the Khazars.[3]`

### `group/jewish-refugees-in-shanghai`
- **Severity:** MEDIUM
- **Exact words:** `A study says that they settled in, although language and culture were strange to them, and that they helped the city to grow.1`
- **Why:** Source `[1]` (Terentiev, p. 8) only mentions that more than 18,000 European Jewish emigrants arrived in Shanghai in the late 1930s seeking refuge and describes the hardship of forced emigration from Nazi persecution. It does not say that language and culture were strange to them or that they helped the city to grow.
- **Corrected sentence:** `A study says that more than 18,000 European Jewish emigrants arrived in Shanghai in the late 1930s seeking refuge from Nazi persecution.[1]`

### `person/menasseh-ben-israel`
- **Severity:** MEDIUM
- **Exact words:** `1604–1657`, `A rabbi of Amsterdam`, `He asked Cromwell to let Jews live in England again.`, `Born 16041`, `Died 16571`, `Lived in Amsterdam city`, `Member of Spanish and Portuguese Jews`
- **Why:** The source excerpt `[0]` contains only the Project Gutenberg header, title (`Menasseh ben Israel's Mission to Oliver Cromwell`), author, and editor. None of the dates, his occupation as a rabbi of Amsterdam, or his membership in Spanish and Portuguese Jews are carried by the printed source lines. (From general knowledge, all of these facts are accurate.)
- **Corrected sentence:** Add the relevant lines from the introduction of `pg62562.txt` to carry the dates, places, and biographical details.

### `person/mary-antin`
- **Severity:** MEDIUM
- **Exact words:** `1881–1949`, `A writer from Polotzk who moved to the United States`, `Her book tells of her childhood in the Pale of Settlement.`, `Born 18811`, `Died 19491`, `Member of Lithuanian Jews`
- **Why:** The source excerpt `[0]` contains only the Project Gutenberg header, title (`The Promised Land`), and author. None of the dates, her origin in Polotzk, her move to the United States, or her childhood in the Pale of Settlement are carried by the printed source lines. (From general knowledge, these facts are accurate.)
- **Corrected sentence:** Add the relevant lines from chapter I of `pg20885.txt` to carry the dates and biographical details.

### `person/michael-friedlander`
- **Severity:** MEDIUM
- **Exact words:** `1833–1910`, `A teacher who wrote a handbook of the Jewish religion`, `His book explains the religion to other Jews.`, `Born 18331`, `Died 19101`
- **Why:** The source excerpt `[0]` contains only the Project Gutenberg header, title (`The Jewish religion`), and author. None of the dates or the fact that he was a teacher explaining the religion to other Jews are carried by the printed source lines. (From general knowledge, these facts are accurate.)
- **Corrected sentence:** Add the relevant lines from the preface of `pg73092.txt` to carry the dates and biographical details.

### `person/kaufmann-kohler`
- **Severity:** MEDIUM
- **Exact words:** `1843–1926`, `President of the Hebrew Union College in Cincinnati and a teacher of Reform Judaism`, `He wrote a theology for Reform Judaism.`, `Born 18431`, `Died 19261`, `Worked in Cincinnati city`, `Member of Reform and Progressive Judaism`
- **Why:** The source excerpt `[0]` contains only the Project Gutenberg header, title (`Jewish Theology, Systematically and Historically Considered`), and author. None of the dates, his presidency of Hebrew Union College, Cincinnati, or Reform Judaism are carried by the printed source lines. (From general knowledge, these facts are accurate.)
- **Corrected sentence:** Add the relevant lines from the preface of `pg32722.txt` to carry these facts.

### `person/solomon-schechter`
- **Severity:** MEDIUM
- **Exact words:** `1847–1915`, `A scholar who wrote on the history of Judaism`, `He described the view of the historical school in Judaism.`, `Born 18471`, `Died 19151`, `Related to Conservative and Masorti Judaism`
- **Why:** The source excerpt `[0]` contains only the Project Gutenberg header, title (`Studies in Judaism, First Series`), and author. None of the dates or the description of the historical school in Judaism are carried by the printed source lines. (From general knowledge, these facts are accurate.)
- **Corrected sentence:** Add the relevant lines from the introduction of `pg48890.txt` to carry these facts.

### `person/ahad-haam`
- **Severity:** HIGH
- **Exact words:** `Names Ahad Ha’am1 Arabic, also written`
- **Why:** `Ahad Ha’am` is not an Arabic spelling; it is simply the English transliteration with a curly apostrophe instead of a straight one.
- **Corrected sentence:** Remove the `Arabic, also written` label.

- **Severity:** MEDIUM
- **Exact words:** `1856–1927`, `A Hebrew essayist who wrote on the Jewish nation and its culture`, `He asked for a spiritual centre of the Jewish nation in Palestine.`, `Born 18561`, `Died 19271`
- **Why:** The source excerpt `[0]` contains only the Project Gutenberg header, title (`Ten Essays on Zionism and Judaism`), author, and translator. None of the dates or the summary of his essays are carried by the printed source lines. (From general knowledge, these facts are accurate.)
- **Corrected sentence:** Add the relevant lines from the introduction of `pg67667.txt` to carry these facts.

### `person/flavius-josephus`
- **Severity:** MEDIUM
- **Exact words:** `A historian from Judaea who wrote in the first century`, `His books describe the Pharisees, the Sadducees and the Essenes.`, `Member of Pharisees`
- **Why:** The source excerpt `[0]` contains only the Project Gutenberg header, title (`The Life of Flavius Josephus`), author, and translator. None of these facts are carried by the printed excerpt (though they are supported in the `tradition/pharisees` page's excerpt from the same book).
- **Corrected sentence:** Include section 2 of `pg2846.txt` in the source lines below this page.

### `person/mordecai-kaplan`
- **Severity:** MEDIUM
- **Exact words:** `A professor of the Jewish Theological Seminary`, `He asked what Judaism is to mean to the Jews of today.`, `Founder of Reconstructionist Judaism`
- **Why:** The source excerpt `[0]` contains only the Project Gutenberg header, title (`The Menorah Journal, Volume 1, 1915`), and `Author: Various`. It does not even mention Mordecai Kaplan.
- **Corrected sentence:** Add the relevant lines from Kaplan's essay in `pg22300.txt` to carry these facts.

### `person/baal-shem-tov`
- **Severity:** MEDIUM
- **Exact words:** `A healer and teacher from Podolia, born about 1700`, `Hasidism goes back to him and his followers.`, `Lived in Medzhybizh town`, `Founder of Hasidism`
- **Why:** The source excerpt `[0]` contains only the Project Gutenberg header, title (`History of the Jews in Russia and Poland, Volume 1`), author, and translator. None of the biographical details or relations are carried by the printed source lines. (From general knowledge, these facts are accurate.)
- **Corrected sentence:** Add the relevant lines from the chapter `"The Rise of Hasidism and Israel Baal-Shem-Tob"` in `pg41547.txt`.

### `person/benjamin-of-tudela`
- **Severity:** MEDIUM
- **Exact words:** `His book names the Jewish communities of many towns, with the number of their people.`, `Related to Acre city ... Lunel town ... See all 23`
- **Why:** The source excerpt `[0]` contains only the Project Gutenberg header, title (`The Itinerary of Benjamin of Tudela`), author (`active 12th century`), and translator. None of the 23 listed cities or the description of the book's contents are carried by the printed source lines.
- **Corrected sentence:** Include the relevant excerpts from `pg14981.txt` to carry the claim and the listed cities.

## Pages Without a Fault

- `tradition/black-hebrew-israelites`
- `tradition/pharisees`
- `tradition/sadducees`
- `tradition/essenes`
- `tradition/therapeutae`
- `tradition/damascus-covenant`
- `tradition/jews-of-elephantine`
- `tradition/hellenistic-jews-of-alexandria`
- `tradition/jews-of-himyar`
- `tradition/sabbatians`
- `tradition/frankists`
- `group/jewish-labour-bund`
- `person/isaac-pinto`
- `person/lilian-montagu`