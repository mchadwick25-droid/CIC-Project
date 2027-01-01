# B. Library assessment

State of the collection on 2027-01-01. File-level data: `inventory/files.csv` (one row per text) and `inventory/summary.json` (the totals, each with its definition). Both come from `Sandbox/historical-library/inventory/build_inventory.py`, which writes nothing except those two files.

Counts and descriptions below are **Demonstrated** (we ran or inspected them) unless a sentence is marked **Inferred** (reasoned from what we saw), **Proposed** (a recommendation) or **Unresolved**. No outside sources were used.

## 1. The short version

The Library is large, traceable and mostly unused. It holds 3,376 files and about 600 million words, and nearly every file says where it came from and why it may be used. About a quarter of the files (928) have been used in a world record or named on the Church Family Tree. Another 1,295 have been named by nothing except the Library's own intake paperwork.

Its greatest strength is provenance. Its greatest weakness is that no existing tool searches all of it well. A live conversation cannot search the Library at all. The build-time search tool treats every word ending as English, while about 61% of the words are in files whose first language is something else.

The hardest part to replace is not the texts, most of which could be downloaded again. It is the judgment built on them: 2,644 structured records, the shelf assignments, the source dossiers, and tens of thousands of references to exact lines. Those references are also the main obstacle to moving anything, because they can break when a file changes by one line.

**Blocking: settle before any migration**

1. Line numbers are the main address for evidence. A stable passage address, and a tested conversion from the old one, must exist before any original is edited or moved.
2. The texts stand at 98% of the project's own 4 GB planning limit, inside the same repository as the live application.
3. Some scans have lost their original script or are close to unusable. They must be marked, or a search will quietly miss them.

**Not blocking: improve as work proceeds**

- Editions of the same work are seldom linked.
- 332 files are on no shelf, and 652 shelf assignments await a ruling.
- There are 33 groups of near-duplicate files, and some scans contain a second book.
- Several overview documents are out of date.

## 2. How large is it?

"How many works?" has several honest answers, because a file, a volume, an edition and a work are different things.

| Measure | Count | What it means |
|---|---:|---|
| Files | 3,376 | Text files in `cic/texts`, leaving out its own index documents |
| Editions | about 3,074 | Volumes of one set counted once. An estimate from file names |
| Works as shelved | 4,659 | Distinct author-and-title labels on the shelves. One file may hold many works. A count of labels, not a checked list of works |
| Volumes of a set | 1,343 | Files whose name carries a volume or part number |
| Translations | at least 832 | Files whose header names a translator or a translation |
| Works with editions formally joined | 45 | Entries in `WORKS.yaml` |
| Words | 605.8 million | Includes headers and scanning debris, leaves out XML tags |
| Size | 4.22 billion bytes | 4,023 MB as the project's registry tool counts it |

**Unresolved:** no one can yet say how many distinct historical works the Library holds. The label count runs too high where one work is labelled two ways, and too low where a collected volume was shelved under one label.

### Two ways of counting

| Headline | First method | Second method | Result |
|---|---|---|---|
| Files | On disk: 3,376 | Registry rows, and files tracked in git: 3,376 each | Agree |
| Words | Inventory script: 605.8 million | The standard `wc` tool, file by file: 609.1 million | Identical for all 3,338 plain-text files. The gap is XML tags, which `wc` counts as words |
| Words, cleaned | (as above) | The prototype's separate segmenter: 586.8 million | 3% lower, as cleaning would produce |
| Files on no shelf | Inventory script: 332 | The project's `corpus_map.py --coverage`: 332 | Agree |
| Files cited by records | Inventory script: 153 | The project's `source_usage.py`: the same 153 files | Agree file by file |
| Files on the Tree | Inventory script: 895 | `source_usage.py`: 984 | The same 895, plus 89 it counts only because a shelf links them |

### Why older documents say 64, 479 or 1,000

Those figures were about right when written. The collection grew past them.

| Figure | Where it belongs |
|---|---|
| 64 | About 1 September 2026, when `CORPUS-USE.md` was written |
| 451 to 479 | Late September and early October 2026 |
| About 1,000 | An October 2026 planning figure ("~1,000 files, ~2.5 GB"). A decision log of 2026-10-23 gives 1,173 |
| 2,473 to 2,491 | The November audits |
| 3,376 | Since 14 December 2026 |

Files added by month: August 57, September 408, October 1,052, November 961, December 891, undated 7. Any report written before November describes a much smaller library.

## 3. What is in it

### Languages

About half the files (1,717) list no English. Counting words by each file's first-listed language:

| Language | Words (millions) | Share | Files with no record or Tree use |
|---|---:|---:|---:|
| English | 233.8 | 39% | 1,146 of 1,570 (73%) |
| Latin | 156.9 | 26% | 274 of 539 (51%) |
| French | 59.5 | 10% | 285 of 352 (81%) |
| Greek | 39.2 | 6% | 37 of 121 (31%) |
| German | 27.5 | 5% | 150 of 185 (81%) |
| Spanish | 17.4 | 3% | 83 of 86 (97%) |
| Italian | 11.1 | 2% | not computed |
| Russian | 11.0 | 2% | 88 of 96 (92%) |

About 64 language codes appear, including Welsh, Irish, Scottish Gaelic, Syriac, Arabic, Church Slavonic and Hungarian. The shares are estimates, since a Greek and Latin volume counts under whichever comes first. The header states a language for 2,281 files. Another 1,085 state none and were assumed to be English; testing suggests six of those are not.

### Formats

| Format | Files |
|---|---:|
| Plain text | 3,303 |
| Scholarly markup (TEI) stored in `.txt` files | 35 |
| XML from the Christian Classics Ethereal Library | 37 |
| XML Bible in a different format (USFX) | 1 |

About 95% (3,205) are machine-read page scans, or do not say otherwise. Only 171 are known to be transcriptions or structured markup.

### Complete or partial

According to their headers, 3,079 files reproduce the whole item their host offered, 35 are deliberate extracts, and 262 do not say. "Whole item" means the whole scanned volume, **not** the whole work: volume 3 of a six-volume history is a whole item. Another 46 files carry a note about missing or separate parts, some of them innocent. **Unresolved:** I cannot give a count of complete works until works are joined to editions.

### Date of edition

Of the dated files, 574 were printed before 1800, 410 in 1800-49, 1,265 in 1850-99 and 1,061 in 1900-49. **Inferred:** the introductions, notes and translations mostly reflect the scholarship of that period. A historian needs to see the edition's date beside every passage.

## 4. Descriptive information

| Field | Files with it | Share |
|---|---:|---:|
| Title | 3,373 | 99.9% |
| Author or creator | 3,372 | 99.9% |
| Rights statement | 3,375 | over 99.9% |
| Publisher | 3,332 | 99% |
| Year | 3,318 | 98% |
| Host item number or web address | 3,167 | 94% |
| Language stated | 2,281 | 68% |
| Translator or editor phrase | 1,790 | 53% (not every file has one) |
| Hand-checked division plan | 54 | 1.6% |

These show that a field is filled, not that it is right. On accuracy, a project audit in November (`Build/Ministry/Operations/Audits/2026-11-16_library-year-audit/`) compared years with the hosts. Of 2,424 files, 1,996 agreed. Where 206 differed, the project's header was right 189 times and wrong 12 times, with 5 unsettled.

What is missing is the information that connects things:

- **Works and editions.** Only 45 works join their editions. Another 153 author-and-title file names exist in two or more editions.
- **Authors.** Identity rests largely on file-name spelling. John of Ephesus appears as both `john-ephesus` and `john-of-ephesus`, so one translation is held twice and its use is split between the copies.
- **Date of writing.** Only 1,067 of 5,852 shelf rows carry a date for the work itself. A printing year is a poor guide to when a text was written.
- **Speaker.** One shelf row in the whole map uses the field for whose voice a passage carries. In a collection with many hostile witnesses, that matters a great deal.

### Structure

In samples from each file, 1,491 showed no visible chapter structure, 1,133 showed chapter-type headings, 679 had sections described only in the registry's prose, and 73 had real markup. An earlier project effort tried to cut 305 plain-text files into sections: 68 cut cleanly, 186 in part and 51 not at all.

The current build-time search also cuts texts at headings. In a random sample of 70 files, the typical file had 46% of its words in sections longer than 2,000 words, too long to point a reader to the evidence. The new prototype cuts all 3,376 files into 3.42 million passages. That makes everything searchable, but does not by itself supply chapters or speakers.

## 5. Text quality

I scored each file by how many of its longer words also occur elsewhere in the Library, then compared it only with files in the same language. This is a screen for deciding what to look at, not a verdict on a book.

| Band | Files |
|---|---:|
| Usual for its language | 2,259 |
| Below | 584 |
| Far below | 357 |
| Language unrecognisable in the sample | 55 |
| Not rated (too few files in that language) | 121 |

About 412 files (12%) fall in the two worst bands. Greek is hit hardest (26 of 61 far below), then Cyrillic (28 of 120) and Latin (122 of 576). English does much better, at 106 of 1,728. The librarian's own notes call 1,421 files good, 338 poor and 103 mixed, and say nothing about 1,514. In an earlier run on English files, a "good" file outscored a "poor" one about 77% of the time, so the score is useful but loose.

Two further checks look for damage the score can miss:

- **Lost script.** Of 299 files listing a language with its own alphabet, 48 show almost none of that alphabet in the sample. They include eleven that list Syriac, four volumes of Mansi's councils, and 13 volumes of Migne's Greek Fathers. The Greek of John of Damascus and Theodore the Studite is probably not searchable in those copies. (Inferred: a few of the 48 are modern studies that only quote the language, or may print it in transliteration.)
- **Old long "s" read as "f".** 130 English files show "fuch", "thofe" and "firft" in quantity. A search for "such" or "first" misses those places. The librarian's note says "good" for 65 of them, and 64 pass my own score as usual. Neither catches this fault.

This check reads English files only. German books in old type show a similar fault and have not been checked.

### What opening files showed

I opened 34 varied files in the middle, at about 70% and at the end. They were chosen for variety and suspicion, not at random, so they show kinds of problem and not how common each one is.

| Problem | Examples seen | Effect |
|---|---|---|
| Original script destroyed, translation readable | John of Ephesus in *Patrologia Orientalis* 18 (Syriac); Cherokee constitution (syllabary); Amr ibn Matta (Arabic) | The translation can be used. The original cannot be quoted from the file |
| Greek read as Latin letters, or Latin as Cyrillic | Theophylact, PG 126; *Arkhiv Iugo-Zapadnoi Rossii*; Miklosich | Passages are present but cannot be found by searching |
| Close to unusable | O'Kearney's Irish book of 1571; Keating in Irish type; Riedemann, German 1902; Pareja in Timucua, 1613; Assemani 1725; Anna Komnene 1884 | The file proves possession, not access. It needs a better scan or fresh recognition |
| Long "s" read as "f" | Ballou 1805 ("punifhment"), though its note says good | Ordinary searches miss the word |
| Readable, but scores low | St Andrews Kirk Session (Scots); Meister Eckhart (Middle High German); Bensow (Swedish) | The score misleads |
| Notes or margins mixed into the text | Marked-up Augustine; Buchanan | An editor's note can be mistaken for the author's words |
| Clean | *Orate Fratres* 4; Grundtvig 1825; World English Bible | Ready to use |

An automatic quality cut-off would throw out sound texts in Scots, Swedish and medieval German, the kind of overlooked voice this project wants to find. **Proposed:** use scores to label and rank texts, never to exclude them unseen.

## 6. Duplicates and double volumes

No two files are identical. Comparing shared five-word runs found 33 near-duplicate groups (66 files) and 79 further pairs that overlap in part. Different translations of one work are not caught, nor are twins where one scan is very poor. Most near-duplicates are second scans or reprints, and some are worth keeping as a check on a bad reading.

Some files hold something other than what their name says:

- `polanco_chronicon-v1-lat_1894.txt` is volume 5, not volume 1. Its header and shelf entry say so, but its name does not. Volume 5 is also held under its right name. Volumes 1 and 3 are not held.
- `lucifer-cagliari_opuscula-lat_hartel1886-csel14.txt` also contains the whole of Commodian's poems, the next volume of the series, from about line 25,700.
- `perry_historical-collections-american-colonial-church-v4-maryland_1878.txt` also contains the Delaware volume from about line 20,270.

Commodian and Delaware are each held separately too, so nothing is lost. But the two headers and shelf entries do not mention the second book. A search would therefore return the same passage twice, once under the wrong title. I met these while checking overlaps, so there may be others, including second books that we do not hold elsewhere. (Inferred)

## 7. Shelves

A shelf lists the texts that belong to one tradition or other entry on the Church Family Tree. There are 310 shelves with 5,852 assignments. The typical shelf holds 9 files, the largest (the Tridentine church) holds 205, and 20 hold only one.

| Role | Assignments | | Confidence | Assignments |
|---|---:|---|---|---:|
| Tradition (its own voice) | 3,583 | | Assigned | 2,895 |
| Context (an outside witness) | 2,081 | | Provisional | 2,305 |
| Antecedent (earlier source) | 131 | | Needs a ruling | 652 |
| Transmission | 57 | | | |

Of the 3,376 files, 2,040 stand on one shelf, 688 on two, 316 on three or more, and 332 on none. Most of the unshelved files (296) arrived in December, so they look like a backlog and not a judgment.

The roles are real scholarship. Whether a text is the tradition's own voice or an opponent's report is something search software cannot reliably tell. Two cautions apply:

- **Half the assignments are not firm.** 2,957 of 5,852 are provisional or awaiting a ruling.
- **Shelves mostly work at the level of files.** Only 532 rows give a formal location within a file. A volume may be shelved for one letter while other useful pages go unmentioned.

**Proposed:** treat shelves as evidence about a text and a way to rank results, not as a wall around a search. A wall would hide the unshelved files and every unexpected connection, which is the discovery the commission asks for.

## 8. What has been used

| State | Files | Share of all words |
|---|---:|---:|
| Cited by a world record | 153 | 7% |
| Supplies at least one quotation in a record | 82 | 4% |
| Named on the Church Family Tree | 895 | not computed |
| Used by either | 928 | 38% |
| Used by neither | 2,448 | 62% |
| On a shelf, but used by no record | 2,875 | not computed |
| On a shelf, but used by no record and no Tree page | 2,125 | not computed |
| Named by no record, Tree page or working paper | 1,295 | 34% |
| The same, and on no shelf | 262 | not computed |

The word shares count whole files. They do not mean that 38% of the words have been read. In the prototype's sample of 42 files, all 441 citing records together touched 634 of 42,764 passages, or 1.5%. "Unused" does not mean "not useful" either.

Use is also concentrated. Twelve files supply 1,540 of the 3,892 links between records and files (40%), and nine of those are volumes of one Victorian series of the Church Fathers. Our records currently see the early church largely through that series. (Inferred)

The Tree links named files for 248 of 259 people, but only 157 of 353 traditions and 14 of 511 stories. Another 5,369 of its source entries name a work in words without linking a file. Matching those to files already held would be cheap, useful work. (Inferred)

### What today's tools cannot see

- **Conversations.** The live system reads prepared records. It carries 172 texts (351 MB) only to show context around passages already chosen. An experimental passage feature exists, but the code marks it "shadow only".
- **Other languages.** The build-time search (`cic/engine/corpus_index.py`) handles word endings as English. Latin, Greek and Russian words change their endings constantly, so many forms are missed.
- **Meaning.** A word search for "fear of dying" will not find "the hour of my departure".
- **Damaged text.** Nothing warns a researcher that an empty result may reflect a bad scan and not a silent source.
- **Scripture links.** The Bible reference index covers only the marked-up church-fathers volumes.

## 9. Material outside the main folder

| Location | What is there |
|---|---|
| `cic/renderings/` | The project's own English for texts not in modern English. So far it covers one book, by Groen van Prinsterer |
| `cic/texts/_intake/` | Empty apart from its instructions |
| `cic/corpus-map/_staging/` | 3,037 files staged, with 5,625 line references and the librarian's reasoning |
| `Archive/Retired-Library-Texts/` | Four texts withdrawn with written reasons |
| `Build/worlds/_cross-world/` | 118 source-readiness dossiers (294,000 words) and a 3,421-row download queue: 3,007 fetched, 390 not yet, 23 superseded |
| `Build/` source sheets | 170 sheets (992,000 words) of passages picked and cited by line |

## 10. Broken references and rights

**References.** No record, shelf or Tree entry points to a missing file. In the working papers, one dead name matters: a retired *Martyrs Mirror* scan is still named in 17 documents. Its replacement has different line numbers, so those references need checking by hand. I tested that files exist, not that every cited line says what is claimed. The project's own checks do that for verbatim quotations in records.

**Rights.** Files stated as public domain number 3,325. Another 47 carry open licences, 41 of which require adaptations to be shared on the same terms, and 3 were declared free by their owners. My script could not read the statement in one file, the World English Bible, whose permission stands at the end of the text. The project's own rights check passes every file.

Three points need a decision or a specialist. This is not legal advice.

- 23 files carry a stated year after 1930. The headers I read give specific reasons, such as an unrenewed copyright. Some rest on one fact: `luther_works-v6` (1932) depends on non-renewal alone.
- The reasoning I saw follows United States law. **Unresolved:** use elsewhere has not been assessed.
- **Proposed:** share-alike terms should travel with every passage, not only with the file.

The retired texts show the discipline working. Two were withdrawn because the scan was a modern reprint of an old book, and two because the host attached limits and a freer printing existed.

## 11. The research records

There are 2,644 world records, leaving out a test world. They are plain text files with labelled fields and can be read without any project software.

| Kind | Count | What it holds |
|---|---:|---|
| Source | 741 | What a source is, its rights and its known problems |
| Quote | 482 | Exact words, speaker, modern rendering, and a note on how modern readers may misread it |
| Term | 378 | Senses, plain meaning, and "false friends" (modern meanings that mislead) |
| Doctrinal witness | 209 | Who taught what, and where it is said |
| Force | 193 | Pressures that shaped the community |
| Story | 138 | Narratives; 132 also say what the sources do **not** tell us |
| Figure | 124 | People |
| Gravity | 104 | The convictions that organised a world |
| Demonstration | 103 | Worked examples of the world's reasoning |
| Contested claim | 73 | Where scholars disagree |
| Honest limit | 66 | What cannot be known |
| Voice, core and ambient | 33 | Mainly for the conversation product |

**Confidence.** Ratings are spread, which suggests real judgment: Documented 1,333, Widely Accepted 967, Contested 266, Inferential-Thin 54, Dominant Modern Reconstruction 24. As to checking, 1,499 were verified directly, 739 through an authority, 380 were named but not rechecked, and 26 are unverified. Those last 406 should carry a warning when exported.

**Modern scholarship.** 288 source records describe works the Library does not hold, mostly scholarship still in copyright. They are the main bridge to modern research, and moving only the texts would drop them all.

**Coverage.** Records exist for twelve worlds, against 631 entries on the Tree. They are deep and narrow, while the Library is broad and thinly described.

### What would be lost by moving only the raw texts

- Who is speaking, and whether as friend, opponent or later editor.
- How sure we are, and who disagrees.
- What was searched for, including what was **not** found. There are 118 search logs. Negative results are the easiest research to lose and the most tedious to repeat.
- The modern renderings of all 482 quotations.
- Warnings about words that changed meaning.
- Rights reasoning, including why texts were rejected.
- Dossiers, source sheets and construction studies: nearly two million words.
- About 54,000 mentions of specific lines in the working papers.

### What can be exported without the engines

| Asset | Ready? | Condition |
|---|---|---|
| Source, term, quote, story, figure, contested-claim and honest-limit records | Yes | Carry the quoted words with each address, so a passage can be found again if lines move |
| Shelf assignments and staging notes | Yes | Keep the confidence label |
| Search logs, dossiers, source sheets | Yes | Searchable as documents; line references need converting |
| Tree source entries and links | Yes | 5,369 entries need matching to files |
| Passage seeds for one world (lpc) | Partly | 119 passages for 45 of 130 sub-questions, tied to an older index. The file itself forbids using its summaries as evidence |
| Gravities, demonstrations, voice records | Later | Useful to scholars only with an explanation of the method |

Of 5,542 source rows in records, 2,483 name lines and only 5 use the newer formal address. Converting lines to stable passage addresses is the key export task.

## 12. What would obstruct moving the texts

1. **Line numbers.** Checks require each verbatim quotation to appear at its cited lines. Headers sit inside the texts, so adding one line to a header shifts every reference below it.
2. **Fixed folder names.** `cic/texts` is written directly into several engine modules, the corpus tools, the Tree's checker and build scripts.
3. **Automatic rebuilds.** Any change to the texts or shelves starts a workflow that rebuilds each affected world and opens a pull request for it.
4. **The live build.** The container build copies the entire text folder to recompile the worlds, then keeps 172 files. The README says `cic/` is never used at runtime, which is not accurate.
5. **Size.** The project's scaling plan reopens at 4 GB and is overdue at 5 GB. It prefers a separate repository for texts. At the autumn's pace, 5 GB is about a month away. (Inferred)

None of these prevents a **copy**. A separate research index can be built from the texts without touching them, as the prototype does. **Proposed:** build alongside first, and move later.

## 13. Existing components

| Component | Verdict | Evidence |
|---|---|---|
| Source files with provenance headers | **Keep** | Title and rights on 99.9%; 94% name a host item or address |
| Registry and rights discipline | **Keep** | Matches the disk exactly; four withdrawals with reasons |
| Quotation checks | **Keep** | They protect the "never invent" rule. Point them at stable addresses |
| Usage report (`source_usage.py`) | **Keep** | Matches my count file by file, and separates evidence from mere listing |
| Confidence vocabulary | **Keep** | Used across all records with a believable spread |
| Shelf map | **Improve** | Valuable roles, but half not firm and mostly file-level |
| Work and author lists | **Improve** | 45 works joined; author spellings split books |
| Build-time text search | **Improve or replace** | English word endings on a mostly non-English collection; oversized sections |
| Records, source sheets, dossiers, search logs, division plans | **Extract** | Plain files, independent of the engines, costly to recreate |
| Line numbers as the only address | **Reconsider** | Edits break them |
| Headers stored inside the texts | **Reconsider** | Description and evidence cannot change separately |
| Texts in the application's repository | **Reconsider** | 98% of the limit; each change triggers rebuilds |
| Shelves as search boundaries | **Reconsider** | Hides 332 files and cross-tradition finds |
| Hand-kept overview documents | **Reconsider** | The shelf README's roles sum to 718, now 5,852; `AUTHORS.md` covers 2,483 volumes |
| Compiled world packages, conversation engine, experiment reply logs | **Leave behind** | Products of the research, not research. They stay where they are |

## 14. Limits of this assessment

- Counts of editions, translations and completeness come from names and headers. I did not open all 3,376 files.
- The quality, script and long-s checks read samples from each file, not every page.
- The language field has small errors. Four Migne files, for example, carry a stray code for a Native American language, picked up from an ordinary English word.
- I did not open the sealed test files.
- I judged the records by structure, fields and a handful of readings. I did not re-verify their historical claims.

## 15. What surprised me

1. **How little has been touched.** 2,448 of 3,376 files have no record and no Tree use, and only 82 supply a quotation to a record. The constraint is no longer finding sources. It is reading them.
2. **How uneven the use is by language.** 83 of 86 mainly Spanish files and 88 of 96 mainly Russian files are unused. A researcher relying on our records would not know those witnesses are here.
3. **How sound the file references are.** After growth this fast I expected many dead links. In records, shelves and the Tree there were none.
4. **"Good" scans that hide words.** Half of the English files with the long-s fault are marked good. They read well enough to a person and fail silently in a search.
5. **The conversations never consult the Library.** They draw on prepared records. That protects accuracy, but very little of this collection's breadth can reach a participant.
6. **Low scores can mark the most interesting books.** Scots, Swedish and medieval German look like damage to a machine.
7. **The working notes may matter as much as the finished shelves.** Staging files and search logs record why a text was placed, doubted or rejected, and few tools make use of that reasoning today.
