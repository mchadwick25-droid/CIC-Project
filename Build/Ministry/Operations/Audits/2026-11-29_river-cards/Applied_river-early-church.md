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
