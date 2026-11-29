# Applied: river-early-church.new.layout.json (checker findings 1 to 38)

Card writer (Sonnet), 2026-11-29. Source of findings: `/tmp/s2/Check_river-early-church.new.md` (Opus). Edited only the card JSON and `River_EarlyChurch_Draft_Notes.md`, and wrote this file. Nothing committed. The 24 flags for Mark were not acted on. The title stays "Early Church".

## Status of the 38 findings

Applied word for word (the old text matched exactly in every case; the script stops on any mismatch): 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38.

Applied with a note:
- **2 (Pella).** Applied. Eusebius's words "a certain town of Perea called Pella" hold at E 15291-15294. The new card note "Perea is the land east of the Jordan" is a gloss from the editor's endnote (E 15293-15296: "Pella was a town situated beyond the Jordan, in the north of Perea"), not a quotation. Notes say so.
- **26 (Hermas).** Applied. E 14753-14754, 14854, 14859-14860 hold the quoted words; the checker's range is kept.
- **34 (Josephus title).** Applied. The vendored file's header says "Antiquities of the Jews"; "Jewish Antiquities" is Josephus's own title and the file's body uses it (line 138284). Applied as the checker gave it.
- **37 (glosses).** Applied. "The bread of the Lord's Supper", "the list of Scripture" and "the bishops of each province's chief city" are plain-words glosses with no held line; the notes say so. Supported by held lines: Eucharist as thanksgiving (A1 8274-8281, E 31660-31662 for "peace"), Thecla (A3 57780-57782), Cataphrygians (E 66072-66079), Cathari as Novatians (N3 40887-40891), Faustus the Manichaean (the file's own title, AUG4 line 4260).
- **38 (shortDescription).** Applied on its condition: no census or page text gives "Early Church" yet. If Mark's rename lands, restore "known as the Early Church".
- **29 (Lampe).** Removed from the JSON and from the notes (the item and its 4a support row). Later `uncertain` items shift up one place.
- **27 (Socrates).** Entry removed from the JSON and the notes.

Not applied: none.

## Quote check

Every fragment changed or added (44 fragments across Josephus, Eusebius, Ignatius and 1 Clement, Tertullian, Jerome, Duchesne, Sozomen, Harnack in the 2026-11-29 archive.org text at `/tmp/ec/h/`) was searched inside its stated lines, with tags, footnotes and OCR marks removed and line-end hyphens joined. Result: 44 of 44 hold. (Four first failed only because of footnote tags inside the sentence, a stray OCR mark and a one-line range slip, then held.) The notes record the lines for each.

Duchesne P2.9: the card now says "about the middle", "as in the East" and keeps the protest he finds no trace of; all in DUCH 3393-3401. P5.8 pages: 10582-10583 are on p. 289, confirmed by the "290" running head at 10598.

## JSON

Parses. Same key order and layout. Title unchanged.

## Reading level (grade 10 and ease 60 are hard limits)

All running text together (3,744 words): grade 8.0, names out 6.4, ease 73.5, 13.6 words a sentence. Line texts and notes alone: grade 7.6, ease 72.3. `shortDescription` alone: grade 10.7, names out 8.2, ease 63.1 (passes; a warning only, as Mark's 10.1 ruling allows). Longer sentences come from the checker's exact wording and are kept as given: P2.9 text has one sentence of 37 words, P8.6 text one of 38, and a few others run 26 to 29. Mark may want these shortened in a later pass.

## Counts after the changes

- Periods: 9
- Timeline lines: 61
- Influential entries: 13 (6 traditions, 7 people)
- Also: `uncertain` 9 items, `briefSources` 19, `modernWorks` 14, `legacy` 4.

## Round 2 (checker recheck, 15 findings)

Source: `/tmp/s2/Check_river-early-church.new.r2.md`. Before keeping any quote with a supplied held line, the line was opened in `cic/texts/` (tags stripped) or the Harnack scan in `/tmp/ec/h/`. All matched the words and line numbers the checker gave. The `title` stays "Early Church". No flags were acted on.

- **1 (P1.2 Perea reference; `briefSources` Josephus title).** Applied. JOS 108321-108329 confirmed ("the length of Perea is from Macherus to Pella ... its eastern limits reach to Arabia"). The Eusebius range is now 15291-15293. Note: the checker numbers `briefSources` from 0 and the Jewish Antiquities entry is [14] here too, so no shift.
- **2 (P2.3 Eucharist gloss).** Applied. A1 16444-16446 confirmed ("Εὐχαριστία [Literally, thanksgiving]").
- **3 (P2.9 split).** Applied. Grade 9.3, longest sentence 24 (profile module).
- **4 (P5.7).** Applied. A1 16433-16436 confirmed. Text now "the bread and wine of the thanksgiving".
- **5 (P5.10 `when`).** Applied: "from Victor to Stephen, in Duchesne’s account".
- **6 (P7.6).** Applied: split into two sentences, "Just before it".
- **7 (P8.4 reference).** Applied. N14 3803 confirmed ("The Cathari or Novatians were the followers of Novatian").
- **8 (P8.6 `when`, text, reference; `briefSources` Nicaea title).** Applied with a note. HARN 29534, 29586-29601 and N14 9797-9800 confirmed. The checker wrote `briefSources[12]`; the Nicaea canons entry is index 11 on this card (12 is the Jerome-Augustine letters), so it was changed by title. The new P8.6 text alone reads grade 12.1 (names out 10.7), ease 56.1, longest sentence 23; this is above the single-line target but the card as a whole stays inside the limits. Applied word for word as asked.
- **9 (P8.7 reference).** Applied. N4 68716-68720, 68772-68773 confirmed.
- **10 (P9.3 reference).** Applied. AUG4 4260 is the div2 title attribute "Reply to Faustus the Manichæan" (held in the tag, not in visible text).
- **11 (`datesNote`).** Applied.
- **12 (`shortDescription`).** Applied. Grade 9.0 (names out 6.7), ease 67.1, longest sentence 13, 34 words, matching the checker.
- **13 (Paraclete; `briefSources[4]`).** Applied. A3 51117 confirmed ("the Holy Ghost, the Paraclete").
- **14 (`uncertain[1]`).** Applied.
- **15 (`uncertain[3]`).** Applied.

Result: 15 applied (one with a note, finding 8), 0 not applied.

Corrections to the Round 1 entries above, as the checker asked: finding 34's basis is the Kit rule (a work is given its own title, "Jewish Antiquities", not "Antiquities of the Jews"), not JOS 138284, which is Whiston quoting Origen. The three finding-37 glosses are held: "the thanksgiving meal" (A1 16444-16446), "the list of Scripture" (N4 68716-68720, 68772-68773), "the bishops of each province’s chief city" (N14 9797-9800); the "bread of the Lord’s Supper" gloss is replaced (finding 4). P1.2's Perea gloss rests on Josephus, not the editor's endnote.

Checks: JSON parses; key order and layout kept (only the changed lines differ). Whole-card running text, recomputed: grade 8.7, names out 7.5, ease 66.5 (a wider field set than the Round 1 figure of 8.0 / 73.5, so the two are not directly comparable). Notes rows updated for P1.2, P2.3, P2.9, P5.7, P7.6, P8.4, P8.6, P8.7, P9.3 and the P8.6 `when`.
