# alx full-read recheck, round 2, part 5 (term records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-alx`, HEAD `310dbeba`. Round 1 state `ef6f6dd8`. Base `6a47f10f`.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 1 non-blocking finding. All 11 round 1 findings fixed. 0 dates to restore.

## Round 1 items checked

| Round 1 item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking): "Origen says" a view he faults | alx.term.ekklesia, senses.personal and Origen locus | yes | anf09 lines 36209-36247 |
| Finding 2 (blocking): "Each year ... from the forty days" | alx.term.ekklesia, senses.evidential and Festal Letters locus | yes | npnf204 lines 64843-64854, 65106; every "fast of forty days" hit |
| Finding 3: "such a fast" tied to the wrong fast | alx.term.fasting, senses.evidential | yes | npnf204 lines 64694-64719 |
| Finding 4: reported view voiced as Clement's own | alx.term.restoration, senses.translational and II.22 locus | yes (other words, "some of our writers") | anf02 lines 34660-34675, 47634-47636 |
| Finding 5: "Greek-preserved" | alx.term.apokatastasis, senses.evidential | yes | Philocalia XXVII, line 436 |
| Finding 6: "The sources show less" | alx.term.catechetical-school, senses.translational | yes | record's own plain_meaning |
| Finding 7: "attests" | alx.term.scripture-as-address, senses.evidential | yes | wording only |
| Finding 8 (optional): Didymus as teacher | alx.term.catechetical-school, senses.evidential and Socrates locus | yes (other words, Evagrius named) | npnf202 lines 13626-13636, 13666-13672 |
| Finding 9: "universalist apokatastasis" | alx.term.restoration, use_note.not_for | yes | alx.term.apokatastasis false_friend and plain_meaning |
| Finding 10: staged scheme in retrieval | alx.term.sophia, retrieval.prefer_instead | yes | anf02 lines 46681-46688 |
| Finding 11: citation talk in a spoken field | alx.term.methexis, senses.evidential and loci | yes | npnf204 lines 18740-18745, 43542-43577, 43841-43852, 49711-49730 |
| Faulty rulings (Greek-preserved, sources, attests) | apokatastasis, catechetical-school, scripture-as-address | yes | same as findings 5 to 7 |
| Dates to restore | none listed | n/a | `git diff 6a47f10f 310dbeba`; every `use_note.years` unchanged |

Notes on the checks:

- Finding 1. New words: "Paul told the church not to eat with one named a brother who lives in grave sin. Origen weighs a reading in which such a one is not rightly called a brother." anf09 lines 36218-36220 give Paul: "If any one that is named a brother be a fornicator, or covetous, or an idolater, etc., with such an one not to eat". Lines 36214-36217 give the second reader ("But another ... will say, that he who commits those great sins is not a brother"). Lines 36235-36236 ("This would seem to be very harsh") and 36246-36247 ("the following seems to me to have been overlooked by both of them") show Origen weighing and faulting it. "Weighs" is true. The new locus, "then faults it", is true.
- Finding 2. New words: "Athanasius's Festal Letters called the whole community to one shared fast and feast, through to Pentecost. Many of them set a fast of forty days." Letter I.10 (lines 64845-64854) sets six days and counts "all the seven weeks" to Pentecost. "We begin the fast of forty days" or the like stands at lines 65106, 65367, 66094, 66460, 66911, 67447, 67784, 68367, with the charge to proclaim it at 67503-67512. "Many" is fair. No universal is left.
- Finding 3. "a fast kept with the soul as well as the body" matches line 64696-64697, "not only with the body should we fast, but with the soul", and "such a fast as this ... prepares the saints, and raises them above the earth" (lines 64717-64719).
- Finding 4. "He also agrees with some of our writers, who say the likeness comes later". Line 34672 reads "For is it not thus that some of our writers have understood"; Clement sets it beside Plato's "likeness to God" with approval. "Some" is closer to the text than round 1's own wording.
- Finding 8. The words "the great and enlightened teacher Didymus" (line 13671-13672) sit inside the quotation from Evagrius's The Gnostic (line 13634, "And in that which he called The Gnostic he says"). Crediting Evagrius, "in words Socrates gives", is more exact than round 1's fix.
- Finding 11. Every new clause matches: "For He was made man that we might be made God" (lines 18743-18744, On the Incarnation 54.3); "man had not been deified if joined to a creature, or unless the Son were very God" (49729-49730, section 70 opens at 49711); "the so called sons from virtue and grace ... received the Spirit by participation ... they were not sons by nature" (43573-43577, section 37 opens at 43542); "because of our relationship to His Body we too have become God's temple" (43851-43852, section 43 opens at 43841). No modern editor is named in the emic field. use_note.status moved to provisional.

## Findings

### 1. NON-BLOCKING. alx.term.catechetical-school, senses.evidential: "the three" now follows a fourth name

Record words: "Socrates, Palladius and Jerome praise Didymus for his learning. Evagrius, in words Socrates gives, calls him a great and enlightened teacher. None of the three names him head of the school."

Source: npnf202 lines 13666-13672, "'Exercise thyself continually,' said the great and enlightened teacher Didymus". Nothing in the quoted Evagrius names a school.

Why: the added sentence puts a fourth writer between the list of three and "None of the three". A hearer may count Evagrius among "the three", or wonder whether Evagrius named him head. The claim stays true either way, since Evagrius names no school. It is a clarity point only.

Fix: "None of them names him head of the school."

## Self-consistency after the fixes

Each of the eight changed records (apokatastasis, catechetical-school, ekklesia, fasting, methexis, restoration, scripture-as-address, sophia) was read whole. No field now contradicts another. restoration's not_for now matches apokatastasis ("hope", not "universalist"). sophia's retrieval line no longer sets knowledge as a stage before wisdom, in line with its informational sense. ekklesia's personal sense and its not_for ("saying that being named a brother settles belonging") agree. No record in this set speaks of "knowledge for all" or "not an elite", and none denies the equality of the baptized. Every `sources` entry has exactly `source_id`, `locus`, `license`; no duplicates. No emic spoken field or contested claim has "modern", a modern scholar's name, or a year past the window.

The five records the fix round did not touch (homoiosis, lapsi, metanoia, photismos, pneuma-hagion) show no diff from `ef6f6dd8` to `310dbeba`. Their notes say no change. Round 1 passed them.

## What was searched

- The round 1 review file, read whole.
- `git diff ef6f6dd8 310dbeba` (word diff) for all thirteen records; `git diff --name-only` for the term folder.
- "Round 1 review fixes" in all thirteen notes files under `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/alx/`.
- `git diff 6a47f10f 310dbeba` for the eight changed records, scanned for years and spans. Every `use_note.years` matches base. The base body of apokatastasis held "the 553 condemnation is OUT OF HORIZON"; the first pass emptied the body by rule. 553 lies outside the world's window and was not listed to restore, so it is not a finding.
- Passages opened at their lines: anf09 36205-36250; npnf204 18740-18745, 43474, 43542-43582, 43841-43853, 49711-49731, 64694-64720, 64840-64856, 65100-65122, and all "forty days" hits; npnf202 13626-13640, 13666-13674; anf02 34660-34680; Philocalia line 436.
- All thirteen records scanned for: elite, for all, not in all, few, modern, scholar. One hit (pneuma-hagion retrieval, "modern Pentecostal sense"), untouched by either round and not spoken.
- `sources` entries checked by YAML parse for keys and duplicates.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
