# I. The whole Library: catalogue, witnesses and tests

1 January 2027. This follows [the executive briefing](A_Executive_Briefing.md), which was written from a 42-book sample. Here the work covers every file. All figures come from saved results in `evaluation/`. AI models did the reading, translating and grading. **No historian has checked any of it.**

## What now exists

| | What it is | State |
|---|---|---|
| Catalogue | One entry for each of 3,375 source files: what it is, who wrote it, when, where, in which tradition, whose voice, what it is good for, and what to be careful of. With 12,174 passages picked out, each at its exact place in the original | Complete. One further file is an invented test text and is left out |
| Witnesses | 1,939 passages translated in full, or given as they stand when in English, each with its original words, its setting and its limits | Each was checked against the original by a second reader |
| Private site | [The Historical Library](https://claude.ai/artifact/DPMJYaLyJ66EHsiU5QUe1U), where a person can browse, search and read all of it | Working |
| Search | Any question, over all 3,424,413 passages, in the languages of the sources | Working from code; not connected to the site |
| Transfer package | The whole Library as plain files that any computer can check and search | Built and verified |

## 1. How much of the text can a question reach?

We took 300 passages at random from the whole Library. Nobody had chosen them. About 22% of the text, by weight, held nothing a person would ask about: indexes, running heads, broken scans. For the other 233 we wrote one question each, as a person might ask it. A separate writer restated each question without seeing the passage. Then we looked for the passage among 3.4 million.

Share of passages found in the first 100 results:

| Way of searching | English | Latin | French | Greek | German | Other | Whole Library |
|---|---:|---:|---:|---:|---:|---:|---:|
| The question as asked | 41% | 4% | 9% | 0% | 8% | 17% | **21%** |
| Restated several ways in English | 71% | 2% | 31% | 0% | 16% | 27% | **36%** |
| Restated in the sources' languages too | 60% | 44% | 63% | 46% | 68% | 63% | **56%** |
| The same, allowing for word endings | 62% | 47% | 66% | 54% | 72% | 66% | **59%** |
| The same, with meaning search | 62% | 49% | 51% | 46% | 68% | 63% | **57%** |
| The same, with the catalogue | 62% | 42% | 54% | 46% | 72% | 63% | **56%** |

**What this shows**

- **Most of the Library was shut to an English question.** About 61% of passages are not in English. Before today a question reached almost none of the Latin and Greek.
- **Asking in the sources' own languages opens it.** It needs no preparation of the books. Latin goes from 2% to 47%.
- **Meaning search and the catalogue add nothing to reach.** The meaning index used here is a small, fast one. A stronger one did help on 42 books and has not been tried on the whole Library.
- **English loses a little,** from 71% to 62%, because the languages share one list. Giving English its own places would mend that. We have not tuned it on this test.
- **About three in ten were found by no method** in the first 100. Some of those questions have other good answers in the Library, so the true loss is smaller. We cannot say by how much.

**What we did not do.** We did not describe every passage in advance. On 42 books that added nothing once a question was restated, and here restating in other languages did the work at no cost.

## 2. Does it answer people's questions?

Ninety-one questions that no method had seen: 43 that a general visitor might ask, 18 in families where small changes need different evidence, 15 that only make sense after earlier talk, and 15 where the obvious passage is the wrong one. Three ways of searching, the same reader for each, and one judge who did not know which way found what.

| Questions with direct evidence in the first five | General (43) | Families (18) | After earlier talk (15) | Misleading (15) | All (91) |
|---|---:|---:|---:|---:|---:|
| Restated in English | 37 | 14 | 7 | 10 | **68** |
| In the sources' languages, with word endings | 39 | 14 | 8 | 9 | **70** |
| The same, with the catalogue | 38 | 16 | 8 | 9 | **71** |

These three are level: the differences are within chance. What changes is **whose voices answer.**

| | Direct passages | From how many books | Not in English | Never picked out by the catalogue |
|---|---:|---:|---:|---:|
| Restated in English | 184 | 116 | 5 | 180 |
| In the sources' languages | 187 | 149 | **120** | 187 |
| The same, with the catalogue | 205 | 163 | 105 | 185 |

- **The answers come from the whole text, not from what we chose.** Nine in ten had never been picked out.
- **Questions that depend on earlier talk are the weakest:** about half. "And if he was only a boy?" still fails. This corrects our earlier small test, where all 8 succeeded.
- **The reader rarely overclaims.** When it said "answered", the judge agreed 95% of the time.
- Of the passages the readers kept, about one in seven was only related, or came from the wrong time, place or speaker.

**Recommendation.** Search in the sources' languages with word endings, keep the catalogue as an added way in, and let neither limit the other.

## 3. How these questions relate to the original 100

The project's original 100 questions are frozen. **28 are sealed. We have never opened them.** The other 72 are open, and we put them to the whole Library once, unchanged:

- 46 answered, 14 partly, 12 not. Most of the 12 ask about the service itself, which no source can answer.
- The evidence was 309 passages from 189 books.

Those questions were written for another purpose. They test how a voice answers, and they name no correct passages. So the 72 show breadth, not a score against the original test, and nothing was tuned on them. The 91 questions above are separate. Of these, 43 began as visitor questions kept by the project. We kept only what each one asks, in plain words, and left behind everything about the setting they were written for.

## 4. Is the catalogue sound?

An independent reader checked 120 entries against what the cataloguer had seen. We drew 20 from each language group, spread over eight periods, all scan qualities and 17 kinds of writing.

| | Sound | Usable, with faults | Misleading |
|---|---:|---:|---:|
| 120 entries | 102 | 16 | 2 |

- **The two misleading entries had one cause: they had been filed under the wrong book.** We then tested all entries for that fault, found 14 in four groups, and wrote all 14 again. A tool now checks for it (`catalogue/misplaced.py`).
- Three more entries had one serious error each. They are corrected.
- **Most entries have some small fault:** 95 of the 120. The commonest are words left out of a short translation without a mark, a place listed because the book is *about* it, and a work dated too broadly.
- Results were even across languages and scan quality. English did best (19 of 20 sound), Greek and Latin a little lower (16 of 20).
- A separate check of 100 short translations found 93 sound, 6 with minor faults and 1 seriously wrong.

**So treat a short translation as a pointer.** To quote, go to the original, or to a witness, where the whole passage was translated and checked.

## 5. The witnesses

1,939 passages. The first 869, described here, were chosen for real experience, for people seldom heard, and for what a well-read historian might not know. Each keeps five things apart: the original words, their exact place, the translation, what is uncertain, and what the check found. In a translation, "[unclear]" marks what the scan has ruined and "[...]" marks what was left out. Guesses are not offered as readings.

They come from 555 books in 23 languages. 448 are from books not mainly in English. A second reader checked each against the original: 458 were sound as first written and 414 were corrected, most often in the note on limits or the setting. In 92 the English itself was changed. Three repeats were then removed. Every check is in `evaluation/quality/witness_checks.jsonl`.

**Everyday life.** The first rounds leaned toward conflict and suffering. So we asked 60 questions about joy, play, work, friendship, food, music, children, disability, hospitality and forgiveness. We searched the original text in many languages and set aside everything already chosen. For 58 of the 60 a reader found something worth having: 181 passages, 180 of which passed the check, and 127 of them not in English. Nothing good enough was found on how servants found time to pray, or on icons and processions in village trouble. The witnesses are now grouped in 23 collections, among them joy and laughter, friends, work, giving, forgiving, and losing a child.

**Works with no known English.** 1,070 more passages come from 454 books that we had found no English for when we chose them. [The wider Library](J_The_Wider_Library.md) describes them.

## 6. Where the Library is strong, and where it is thin

Counts are of files, by where and when they were written. A file can count more than once.

**Strong:** England, France, North America, Italy and Germany after 1500; Egypt, North Africa, Syria and the Greek world before 600; Roman Catholic, early church and Reformed writing.

**Thin, and worth seeking first**

| Gap | What is there now |
|---|---|
| Ethiopia and Nubia | 58 files, and only 4 mainly in Ge'ez |
| Black churches | 16 files |
| Pentecostal and Holiness | 15 files |
| Africa south of the Sahara, in African languages | 90 files on the region, nearly all written by missionaries or visitors |
| China, Japan and Korea, in their own languages | 93 files, 2 mainly in Chinese or Japanese |
| Anabaptists and Quakers | 37 and 36 files |
| The years 600 to 1050 | 200 files, against 989 for 1500 to 1650 |
| Armenian and Georgian originals | 82 files on the region, 4 mainly in Armenian |
| Scandinavia before 1500 | 13 files |

## 7. What remains out of reach

- **Ruined text.** 48 files say they hold Greek, Hebrew or another script and barely contain it. In 55 more the sample could not be read. In the random Greek passages, 11 of 40 were damaged by scanning. Only a new scan or a better edition will help.
- **About four passages in ten, by the best single way of searching,** and three in ten by any way, as section 1 shows.
- **Chinese and Japanese.** Word search does not divide these languages well. Few files are affected, but both Chinese questions in our first tests failed.
- **Three small groups of passages were not translated** because the service's own content filter stopped the work. We did not try to get round it. They are simply missing.
- **Languages with few readers,** such as Old Irish, Mohawk, Guaraní and Ge'ez. Fable translated from them, and we have no independent way to say how well. Treat those as provisional.

## 8. The transfer package

**Verified on this machine.** The package holds every original byte for byte (4.3 GB in all), a list of editions with fingerprints, rights and origin, all 3.4 million passage addresses, the catalogue, the witnesses, these documents and the code.

- **Nothing is missing or changed.** All 3,376 originals match their fingerprints, and all 14,113 quoted passages match the originals word for word. When we altered one file by a single letter, the check named it.
- **It rebuilds.** From the package files alone, with only Python, its search was rebuilt over all 3,424,413 passages in about six minutes and answered a question.
- **The site rebuilds.** Made again from the package alone, it came out identical, file for file.
- **The check earned its keep.** Its first run found two witnesses whose original text still held computer markup, and rights statements that had been cut short. Both were corrected at the source.

The private site is made from two of its files, the catalogue and the witnesses, and the list of collections, with `code/catalogue/site.py`. Losing the site loses nothing.

The package is made on request and is too large for this branch. Everything in it that is new is saved here, and `D_Running_the_Experiments.md` gives the one command that makes it again. A copy is kept in private storage outside GitHub: see `preservation/RECOVERY.md`.

The project's 2,644 research records stay where they are, with a copy in the `source` folder of the preserved version, and [an address for each citation](inventory/record_addresses.csv) ties them to the same originals.

## 9. What is verified, provisional and open

| Verified | Provisional | Open |
|---|---|---|
| Every file has an entry. Every quoted passage matches its original exactly. The package checks and rebuilds | Every date, author, description, translation and grade, until a historian has looked | Who could check the grading. A second copy of the originals. Real questions from real people |
