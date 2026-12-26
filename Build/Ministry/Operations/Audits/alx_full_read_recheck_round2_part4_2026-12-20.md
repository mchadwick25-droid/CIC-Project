# alx full-read fix pass: independent review, round 2, part 4 (term records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-alx`, HEAD `310dbeba`. Round 1 state `ef6f6dd8`. Base `6a47f10f`. Set: the 12 term records in alx_A4.txt. The fix round changed 5 of them (baptism, episkopos, logikos, mysterion, nous). The other 7 (christological-reading, elpis, martys, oikos, salvation, thanatos, word-of-god) have no diff from `ef6f6dd8` to `310dbeba`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking)

## Table of round 1 items

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| F1 (blocking) | alx.term.logikos | `senses.evidential` "with no wider scheme of the world" | yes | anf02 Stromateis VII.2 lines 49753-49755, 49768, 49793-49794; VII.10 line 51362; Protrepticus I lines 15274-15276. Limit gone; no other field of the record carries it. |
| F2 | alx.term.baptism | `senses.translational` body and soul (over-removal) | yes | anf08 Eclogae VII-VIII lines 3927, 3934-3935, 3945-3947. Voiced as "A writing kept with Clement's works", not as Clement; fits alx.source.excerpts-of-theodotus (author "Uncertain. Traditionally bound as an appendix to Clement of Alexandria's works"). New `sources` entry well formed. |
| F3 | alx.term.baptism | `senses.informational` "The name" | yes | anf02 Paedagogus I.6 lines 19296-19297 "variously called grace, and illumination, and perfection, and washing". |
| F4 | alx.term.baptism | `senses.informational` Shepherd sentence read as plain rite | yes (other words) | anf02 Stromateis II.9 lines 32900-32911; Shepherd Sim. IX.16, anf02 line 4667 "The seal, then, is the water". See finding 1 for a side effect. |
| F5 | alx.term.episkopos | `senses.informational` fourth-century role told of the bishop in general | yes | npnf204 Apologia contra Arianos 11, lines 22506-22510; 18, lines 22753-22757. Same fix also made in `senses.translational`. |
| F6 | alx.term.logikos | `senses.evidential` Rufinus's own changes | yes | anf04 Prologue of Rufinus lines 22318-22324 "taking care not to reproduce those expressions occurring in the works of Origen which are inconsistent with and opposed to each other". Locus widened to 22318-22329. |
| F7 | alx.term.martys | Peter's memory outside `use_note.years` | declined, left for lead | Not re-raised (a `years` change, left for the lead by rule). |
| F8 | alx.term.mysterion | `senses.personal` ranking ("most formed", "most aware") | yes (other words) | anf04 De Principiis IV.1.26 (section number at line 34222), lines 34252-34256 "after having discovered certain of the objects of its research, it sees again others which have still to be sought out". Context lines 34236-34245 is the depth of God's wisdom and knowledge, so "more of God" stands. No ranking left. |
| F9a | alx.term.nous | `use_note.means` "directly" | yes | npnf204 Contra Gentes 2.3 lines 12840-12841. Now matches `plain_meaning` and `quick_meaning`. |
| F9b | alx.term.nous | `senses.evidential` "bolder and more disputed" | yes (other words) | anf04 De Principiis I.6.1 lines 24234-24236; and II.8.4 lines 26760-26764, on this very view: "these views are not be regarded as advanced by us in a dogmatic manner, but simply as opinions, treated in the style of investigation and discussion". |
| Rulings | elpis, episkopos, logikos, mysterion, oikos, word-of-god | All round 1 rulings found the sentences fair or sent them to the lead | n/a | No ruling found a sentence faulty. |
| Dates | all 12 | "Dates to restore": none | n/a | `git diff 6a47f10f 310dbeba` on all 12: no `years` line and no AD year in a spoken field changed. |

## Findings

### 1. NON-BLOCKING. alx.term.baptism, `senses.informational`, fourth sentence: unclear "He" and "it"
Record words: "Clement repeats the Shepherd's word about those who had died before Christ came. The apostles gave them the seal in the water, and they went down dead and came up alive. He says it sheds light around the mind and frees the eye of the spirit to see God."
The F4 rewrite is true to Stromateis II.9 (anf02 lines 32900-32911: "recognises certain righteous ... not only before the appearance of Christ"; "they gave them the seal of preaching. They descended, therefore, with them into the water ... those, who had fallen asleep before, descended dead, but ascended alive"). But the new sentence ends on the dead going down and coming up. Now "He says it" reads as if "it" were that water of the dead, and "He" has no near antecedent. The sentence comes from Paedagogus I.6, about the baptized (anf02 lines 19335-19338: "thus also we who are baptized ... have the eye of the spirit free, unimpeded, and full of light, by which alone we contemplate the Divine").
Fix: "Clement says baptism sheds light around the mind and frees the eye of the spirit to see God."

## Checks on new and changed sentences (no finding)

- baptism `senses.informational` "One name given to baptism is illumination." True (Paedagogus I.6, lines 19296-19297).
- baptism `senses.informational` "about those who had died before Christ came" stands on line 32902 "before the appearance of Christ". "gave them the seal in the water" is fair: Clement's quote puts the seal and the going down together ("seal of preaching. They descended, therefore, with them into the water"), and the Shepherd itself says "The seal, then, is the water" (anf02 line 4667).
- baptism `senses.translational` new sentence: the quoted span "not the body only, but the soul" matches line 3934 word for word. Not voiced as Clement.
- baptism `sources` II.9 locus rewritten to lines 32900-32911: the words it gives are on those lines.
- episkopos `senses.informational` and `senses.translational`: "In Athanasius's day" is true of Apologia 11 (Alexander's time, in Athanasius's life) and 18. Now in line with its own `not_for`.
- logikos `senses.evidential`: "builds a wider view of rational natures" adds no link from Origen to Clement. "left out words of Origen's that he judged out of line with the rest" is a fair plain form of lines 22321-22324.
- mysterion `sources`: locus "IV; IV.1.26 (...)" is one entry with three keys. Lines 34250-34256 hold the words it gives.
- nous `senses.evidential` "He offers that wider view as inquiry, not as a fixed ruling." True (II.8.4, I.6.1).
- `sources` in all 5 changed records: every entry has exactly `source_id`, `locus`, `license`; no duplicates (checked by parse).
- No new "modern", scholar's name or late year in any emic spoken field. No new ranking, universal, staged scheme or causal link.
- Clement on who has knowledge: none of the 5 changed records says "knowledge for all" or "not an elite", or denies the equality of the baptized.

## Whole-record read after fixes

baptism, episkopos, logikos, mysterion and nous were each read whole. Apart from finding 1, each reads as one account. baptism's `plain_meaning`, `quick_meaning` and `use_note.means` ("in the body") now have a passage behind them (Eclogae VII-VIII, line 3945 "the earthly water cleanses the body").

## What was searched

- `git diff ef6f6dd8 310dbeba` and `git diff 6a47f10f 310dbeba` for each of the 12 records; `git diff --stat` for the set.
- The "Round 1 review fixes" section of each notes file in records_full_read_2026-12-20/alx/ (baptism, episkopos, logikos, mysterion, nous, martys).
- anf08: Eclogae div (lines 3846-3947), and records/alx source alx.source.excerpts-of-theodotus.
- anf02: Paedagogus I.6 (lines 19294-19346); Stromateis II.9 (lines 32895-32912); Shepherd "The seal, then, is the water" (line 4667).
- anf04: Prologue of Rufinus (lines 22312-22330); De Principiis I.6.1 (24230-24238), II.8.3-4 (26694-26768), IV.1.25-27 section markers and lines 34222-34270.
- A YAML parse of `sources` in the 5 changed records.
- Round 1 checked passages for F1 and F5 (Stromateis VII.2, VII.10; Apologia 11, 18) were not reopened; the fixed text no longer makes the claims they were used against, or quotes them unchanged.

Could not check: nothing was out of reach.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
