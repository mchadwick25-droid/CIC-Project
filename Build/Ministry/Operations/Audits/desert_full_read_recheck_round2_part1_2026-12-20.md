# Desert full-read fix pass: independent review, round 2 (targeted recheck), part 1

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`, round 1 state `e9c840b9`, base `d958f510`. Read-only review. Set: the eight `doctrinal_witness` records in `desert_D1.txt`. The fix round changed seven of them; `desert.dw.judgment-and-resurrection` was not changed.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking; 8 round 1 findings checked, 0 dates to restore)

## Round 1 findings, faulty rulings and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| R1 finding 1 (blocking) | desert.dw.grace-and-effort, `tensions[0]` and Conferences locus | Yes | npnf211 lines 36699-36745 (Part II preface: "holy brothers Honoratus and Eucherius", line 36721; "the cold of Gaul", line 36730; Castor, Helladius and Leontius set apart, lines 36738-36742); Conference XIII opens at line 37475, inside Part II |
| R1 finding 2 | desert.dw.grace-and-effort, `tensions[0]`, `use_note.not_for[0]` | Yes | npnf211 lines 36729-36730 "that he might leave this province that is frozen as it were with the cold of Gaul" |
| R1 finding 3 | desert.dw.born-again, `positions[2]` | Yes, as worded | Macarius (Mason) lines 4633, 7472; Palladius (Clarke) line 495 |
| R1 finding 4 | desert.dw.councils, `text` | Yes, as worded | npnf204 lines 32927-32928 "being summoned by the bishops and all the brethren, he descended from the mountain" |
| R1 finding 5 | desert.dw.death-wish, `positions[0]` | Yes, in other words; true | npnf204 lines 32370-32372 "And he longed to suffer martyrdom, but not being willing to give himself up, he ministered to the confessors" |
| R1 finding 6 (optional) | desert.dw.death-wish, `text`, `sources` | Added, then taken out by the build thread; put to the project lead (OG-51). Not a finding by the brief | Record read whole: no Piamun sentence, no Conferences entry left behind |
| R1 finding 7 | desert.dw.god and desert.dw.jesus, `sources` | Partly. License lines added to both Praktikos entries; SS19 and SS41 repeats removed. A like repeat of SS79 remains (finding 2 below) | `records/desert/source/desert.source.evagrius-praktikos.md` line 28 |
| R1 finding 8 | desert.dw.judgment-and-resurrection, `confidence.divergence_note` | Not applied: lead's field by rule. Not a finding | Notes file records the reviewer's words for the lead |
| Faulty ruling: judgment `divergence_note` | same as finding 8 | Same as finding 8 | |
| Cross-set item (part 12): Mark at Alexandria | desert.dw.apostolic, `text`, `sources` | Yes; new sentence true | npnf211 lines 17140-17146 (Institutes II.5), line 17143 "Evangelist Mark of blessed memory, the first to preside over the Church of Alexandria as Bishop" |
| Cross-set item (part 12): "no account of how his death saves" | desert.dw.god, desert.dw.jesus | Not needed; neither record says it | grep of both records |
| Dates to restore | none listed for this part | n/a | |

## Findings

1. **NON-BLOCKING. desert.dw.grace-and-effort, `tensions[0]`.** Words: "this teaching is Cassian's telling of Abbot Chaeremon. He wrote it down in Gaul, years after he had lived among the elders. He wrote it for two brothers, Honoratus and Eucherius". The last person named before "He" is Abbot Chaeremon, so a hearer may take "He wrote it down in Gaul" as said of Chaeremon. The passage puts the writer, not Chaeremon, in Gaul: npnf211 lines 36729-36730, "that he might leave this province that is frozen as it were with the cold of Gaul". Each sentence is true when "He" is Cassian. Round 1's wording named Cassian. Minimal fix: "this teaching is Cassian's telling of Abbot Chaeremon. Cassian wrote it down in Gaul, years after he had lived among the elders. He wrote it for two brothers, Honoratus and Eucherius".

2. **NON-BLOCKING. desert.dw.jesus, `sources`, Vita locus.** Round 1 finding 7 asked to keep one mention of each section, with lines. SS19 and SS41 now stand once. SS79 still stands twice: "SS79-80 - what the Cross changed, and Christ as the one who works the healings" (no lines) and "SS79 - since the Cross arose the knowledge of God shines, self-control and virginity appear, and death is despised (lines 33132-33149)". Not wrong, the same kind of repeat. Minimal fix: drop "SS79-80 - what the Cross changed, and Christ as the one who works the healings; " and make the later item "SS79-80 - since the Cross arose the knowledge of God shines, self-control and virginity appear, death is despised, and Christ works the healings (lines 33132-33149)", widening the lines if SS80 runs past 33149.

## Checked and found sound

- desert.dw.apostolic: the new sentence "Cassian also tells that the first monks took their way of life from Mark the Evangelist, the first bishop of Alexandria" matches Institutes II.5 (npnf211 lines 17140-17144: "when only a few, and those the best of men, were known by the name of monks, who, as they received that mode of life from the Evangelist Mark of blessed memory, the first to preside over the Church of Alexandria as Bishop"). It is Cassian's own voice, so "Cassian also tells" is right. It claims no unbroken line from Mark. The new `desert.source.cassian-institutes` entry is new against `d958f510` (absent there); its source record reads `kind: vendored` (line 23), and `license: public-domain` is right for Gibson's NPNF text. The record read whole stays consistent: "The Life of Antony does not trace such a line" is true of both the line to the apostles and a line to Mark. No telling is said to point away from Alexandria.
- desert.dw.born-again: `positions[2]` now agrees with `positions[0]` and with `text` ("put it in exactly those words once"). Palladius line 495 has the one use.
- desert.dw.councils: the summons is told once, then "Yet they sent for him." `positions[1]` ("the bishops sent for him") is still true of SS69.
- desert.dw.death-wish: "Antony longed to suffer martyrdom, but he would not give himself up" matches SS46 word for word in substance; "to the judge" is gone. OG-51 is kept: `positions[1]` and `positions[2]` tell the tie of Antony alone. Only the Vita entry stands in `sources`.
- desert.dw.god: Praktikos entry now carries `license: cc-by-4.0`; nothing else changed.
- desert.dw.grace-and-effort: the Conferences locus now names the Part II preface (lines 36709-36745), whose words fit: "one of you, presiding as he does over a large monastery", "the other has been anxious to make his way to Egypt". "In Gaul" stands, as the world brief allows. "years after he had lived among the elders" rests on the Institutes preface (npnf211 line 16457, "for so many years withdrawn from intercourse with them"), which was written before Part II, so it holds for Conference XIII too. No modern name, "modern" or late year in any spoken field. `not_for[0]` "written years later in Gaul" is true.
- desert.dw.jesus: Praktikos entry now carries `license: cc-by-4.0`; the removed SS19 and SS41 items were repeats of items kept with lines.
- All eight records: every `sources` entry has `source_id` and `locus`; no duplicate entry; no Praktikos entry marked public-domain; no license line on a wrong entry.
- Dates: no year or span in a spoken field or `use_note.years` changed in the fix round's diffs; round 1 listed none to restore.

## What was searched

- `git diff e9c840b9 2cec904c` for all eight records; `git diff --name-only` for the world (judgment-and-resurrection not touched); `git show d958f510` for desert.dw.apostolic to confirm the Institutes entry is new.
- Notes files in `records_full_read_2026-12-20/desert/` for all eight records, section "Round 1 review fixes".
- `grep` of every round 1 review part for the eight ids: only part 12 names apostolic, god and jesus (lines 105, 107).
- `npnf211_sulpitius-severus-vincent-lerins-cassian.xml`: Institutes preface lines 16450-16462; Institutes II.5 lines 17125-17150; Part II preface lines 36699-36745; Conference XIII heading lines 37470-37480.
- `npnf204_athanasius-select-works-letters.xml`: SS46 lines 32362-32376; SS69 lines 32924-32930.
- `records/desert/source/desert.source.cassian-institutes.md` (`kind`, `edition`).
- Each changed record read whole after the fixes; `sources` entries and license lines listed for all eight.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
