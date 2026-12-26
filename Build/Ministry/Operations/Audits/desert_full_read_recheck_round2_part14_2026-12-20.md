# Desert full-read fix pass: independent recheck, round 2, part 14

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 state `e9c840b9`. Base `d958f510`. Set: the eleven quote records in `desert_D14.txt`. The fix round changed three of them: desert.quote.arsenius-flee-tace-quiesce, desert.quote.christ-worketh-them-not-we and desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus. The other eight show no diff from `e9c840b9` to `2cec904c`.

VERDICT: REVISE. 1 blocking finding, 1 non-blocking finding.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| R1 finding 1 (blocking) | desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus, `modern_lens_note` | Yes for the finding (the "fifth-century Greek book" clause and the "links" sentence are gone; the credit is now called the compiler's claim). The rewrite brings a new fault: see finding 1 below. | anan-isho_paradise-v2-sayings_budge1907.txt lines 52, 54, 56, 392; palladius_lausiac-history_clarke1918.txt ("arsen" 0 hits, line 179); palladius_paradise-v1-syriac_budge1907.txt lines 45, 61, 479 |
| R1 finding 2 (non-blocking) | desert.quote.christ-worketh-them-not-we, `modern_lens_note` | Yes, as worded | npnf204, Vita 84, lines 33320-33323 |
| R1 finding 3 (non-blocking) | desert.quote.antony-not-worsted, `modern_lens_note` ("modern") | Not changed. Not a finding: "modern" in `modern_lens_note` is left for the project lead by the round 2 brief. | Round 2 brief, "Added for this world" |
| R1 finding 4 (non-blocking) | desert.quote.arsenius-flee-tace-quiesce, `modern_lens_note` | Yes. The record id and the cross-reference are gone. "modern" stays by rule (lead's question). | anan-isho v2, line 56 |
| R1 finding 5 (non-blocking) | desert.quote.charity-is-the-offspring-of-apatheia, `confidence.divergence_note` | Not changed. Not a finding: `divergence_note` is left for the lead by rule. | Round 2 brief, rule 8 |
| R1 ruling (unsupported) | composed-by-bishop-palladius, "had already passed through a fifth-century Greek book" | Yes, removed | as finding 1 row |
| Dates to restore | none listed in round 1 part 14 | Nothing to restore. No `use_note.years` changed in the set. | `git diff e9c840b9 2cec904c` for all eleven |

No other round 1 review file names any of the three changed records with a fault. Part 15 names christ-worketh only to say it agrees with desert.quote.he-healed-by-the-name; it still does.

## Findings

### 1. BLOCKING. desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus, `modern_lens_note`

Words (changed sentences): "The arranger was a seventh-century Syriac compiler. He arranged fourth-century Egyptian sayings. The heading credits the chapter to Bishop Palladius's book for Lausus. But that book does not hold these sayings of Arsenius."

Passages:
- cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 392 (the Syriac sayings themselves): "He lived in the world, in the palace, for forty years, in the days of Theodosius, the great king, who became the father of the Emperors Honorius and Arcadius, and he lived in Scete forty years, and he lived for ten years in the Troja of Babylon ... and he dwelt for three years in Canopus of Alexandria, and during the two remaining years he came to Troja again, where he died."
- cic/texts/palladius_paradise-v1-syriac_budge1907.txt, line 61 (editor): "in the second Consulate of the Emperor Theodosius the Great, i.e., in 388."
- Same file, line 479 (editor): "it is almost certain that the “Sayings” were first collected and done into writing in the fifth century".

Why: The old clause said "fourth-century Egyptian material" in general. The fix round made it "fourth-century Egyptian sayings" and set it beside "these sayings of Arsenius", the sayings that open the chapter (lines 54, 56). The Syriac text itself puts Arsenius's palace years in the days of Theodosius the Great and then gives him about fifty-five more years in Egypt. That carries his monastic life, and the two sayings this record points to, well past the fourth century. So the sentence, as it now reads, puts a date on these sayings that a vendored ancient text contradicts. The centuries themselves stay with the project lead; the fix below keeps a century and removes no date, so nothing goes to "Dates to restore".

Minimal fix: replace "He arranged fourth-century Egyptian sayings." with "He arranged sayings of Egyptian elders of the fourth and fifth centuries."

### 2. NON-BLOCKING. desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus, `sources` (new entry)

Words: "Palladius's own book for Lausus, opening with his letter to Lausus the chamberlain (cic/texts/palladius_lausiac-history_clarke1918.txt, line 179)"

Passage: same file, line 166 "PREFACE TO THE LIFE OF THE HOLY FATHERS" and line 168 "[1]  THIS book is a record of the virtuous asceticism" stand before the letter; line 179 "COPY OF A LETTER WRITTEN BY PALLADIUS THE BISHOP TO LAUSUS THE CHAMBERLAIN." The source record's own edition line puts the prologue at line 185.

Why: The book does not open with the letter; a preface comes first. The line number and the letter's heading are right. The rest of the locus is true: "arsen" has 0 hits in the file (case-insensitive). The entry cites a vendored-kind source record (`kind: vendored`), carries `license: public-domain`, and is not a duplicate, so it is well formed.

Minimal fix: "Palladius's own book for Lausus. His letter to Lausus the chamberlain stands among its opening pieces (cic/texts/palladius_lausiac-history_clarke1918.txt, line 179). The name Arsenius occurs nowhere in the book, so the Arsenius sayings that open Chapter I are not from it."

## Checks that passed

- desert.quote.christ-worketh-them-not-we. "Athanasius makes the same point later. He says it was not Antony who worked, but the Lord who healed by his means." Vita 84 (npnf204, lines 33320-33323): "it was not he himself who worked, but the Lord who showed mercy by his means and healed the sufferers." Fair; no quoted span of 3+ words is claimed as exact. Naming Athanasius in an emic field is fine (an ancient author). The locus already held SS84. The whole record reads as one: `use_note.not_for` "the narrator's own gloss on Antony's healings" governs retrieval of the quote, and the lens note only points to the gloss; `prefer_instead` sends that question to he-healed-by-the-name. No conflict.
- desert.quote.arsenius-flee-tace-quiesce. "The voice gives the reason: these things keep a man from sin." matches line 56: "for these are the fundamental causes which prevent a man from committing sin." "In our own way of speaking" is community voice, not archivist talk. "today's therapy talk usually advises" restates the old field's claim, in the lens field that speaks to today's hearer. The body now holds only the citing sentence; the removed body is saved in the notes. `use_note.status` moved to provisional. Record reads consistently with its `not_for` line "fleeing as anxious avoidance rather than a chosen discipline".
- desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus. "The heading credits the chapter to Bishop Palladius's book for Lausus" matches line 52 ("[A Work] Which Was Composed By Bishop Palladius For The Prefect Lausus"). "that book does not hold these sayings of Arsenius" is true (0 hits). "So the credit is the compiler's claim, not a sure link" is fair with Budge v1, line 479. "seventh-century" stays by the dates rule (Budge v1, line 45, "probably early in the seventh century"); round 1 put it to the lead; not a finding. No archivist wording added. No new quoted span of 8+ words.
- Unchanged records (an-old-man-in-the-next-village, antony-arians-serpents, antony-dying-daily, antony-nicene-formula, antony-not-worsted, antony-on-living-near-kin, arch-drawn-from-the-centre, charity-is-the-offspring-of-apatheia): no diff from `e9c840b9` to `2cec904c`. Nothing round 1 asked of them is still owed by the fixers, under the brief's rules.

## For the build thread

- desert.story.arsenius-flee was also changed in this round. It is not in this part's list, so I did not check it. Whoever holds it may want to check its dating against Budge v2, line 392, the same passage as finding 1.

## What was searched

- `git diff --name-only e9c840b9 2cec904c -- records/desert`, filtered to the eleven ids; `git diff e9c840b9 2cec904c` for the three changed records; `git show d958f510` of the Palladius record's `sources`.
- Notes, "Round 1 review fixes", for the three changed records in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/.
- `grep` of every round 1 review part for the three changed ids (parts 14 and 15 hit).
- cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt: lines 48-58; searched for Arcadius, Honorius, Theodosius (lines 392, 962).
- cic/texts/palladius_paradise-v1-syriac_budge1907.txt: searched Arsenius, Theodosius, "fourth century", "fifth century" (lines 61, 101, 479, 549-597).
- cic/texts/palladius_lausiac-history_clarke1918.txt: lines 160-182; case-insensitive count of "arsen" (0).
- cic/texts/npnf204_athanasius-select-works-letters.xml: lines 33318-33324.
- records/desert/source/desert.source.palladius-lausiac-history.md: `kind` and `edition`.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
