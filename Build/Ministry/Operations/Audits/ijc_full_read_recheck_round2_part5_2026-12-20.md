# ijc full-read fix pass: independent recheck, round 2, part 5

Reviewer: independent Opus review, round 2 (targeted recheck)

Date: 2026-12-20. Repo `/home/claude/cic-project`, branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`. Round 1 state `2b2fa4e6`, base `09aa8fc1`.

Records: ijc.force.constantine-alliance, ijc.force.imperial-policy-oscillation, ijc.force.inherited-episcopal-church, ijc.force.leo-rejects-canon-28, ijc.force.transmission-archival, ijc.force.transmission-schism-selection, ijc.force.western-collapse, ijc.force.western-fragmentation.

VERDICT: PASS. 0 blocking findings. 0 non-blocking findings. Every round 1 finding, faulty ruling and cross-set item is fixed, or was left for the project lead by rule. No date was due to be restored, and none is missing.

## Table of round 1 items

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| R1-1 (blocking) | transmission-archival | `manifestations[0]` "kept as one body under his own name" | yes (and the same claim cut from the leo-letters locus) | npnf212 line 8998 "Leo, the Bishop, to Marcian Augustus." (Letter CIV); line 9162 "Letter CV." with title "To Pulcheria Augusta about the self-seeking of Anatolius."; line 9285 "Letter CVI." with title "To Anatolius, Bishop of Constantinople, in rebuke of his self-seeking." |
| R1-2 | constantine-alliance | `description` "the throne that had hunted the church" | yes | anf07 line 10139 (ch. XI) "So, during the whole winter, Diocletian and Galerius held councils together"; line 10198 (ch. XV) "And now Diocletian raged, not only against his own domestics, but indiscriminately against all"; line 10337 (ch. XXIV) "made it his first care to restore the Christians" |
| R1-3a | constantine-alliance | `manifestations[1]` "within Eusebius's own record" | yes | now "as Eusebius tells it"; claim unchanged on HE X.5-7 |
| R1-3b | constantine-alliance | Nicaea manifestation lacks its source entry | yes | npnf201 lines 64275-64288: "How he ordered a Council to be held at Nicæa", "he convoked a general council", "he allowed some the use of the public means of conveyance"; license public-domain matches all 14 other ijc entries for this source |
| R1-4 | inherited-episcopal-church | canons-nicaea locus line number | yes, in other words ("lines 3405-3406", not "3404-3405") | npnf214 line 3404 holds the page break and "Canon VI."; line 3405 "Let the ancient customs in"; line 3406 "Egypt, Libya and Pentapolis prevail". The fixer's range is the right one. |
| R1-5 | transmission-schism-selection | `manifestations[0]` "the window's contests" | yes | now "our contests"; Socrates II.37, npnf202 lines 8516-8560 |
| R1-6 (blocking) | western-collapse | `description` s.1, told past the close | yes | new words: "The process already plain at the sack of 410 goes on through the world's closing decades. When our years close, it has not run its course." No later event is told. Socrates VII.10, npnf202 lines 19253-19254: "at last took Rome itself, which they pillaged" |
| R1-7 (blocking) | western-collapse | `description` s.2, build talk and "312-451" | yes | new words: "So our years close inside the unraveling, not before it. As they close, we cannot know how the alliance will end." No "window", "boundary" or "Named as a force". |
| R1-8 | western-collapse | `sources` lacks Socrates VII.10 | yes | npnf202 lines 19232-19262, chapter titled "Rome taken and sacked by Alaric."; license public-domain matches all 18 other ijc entries for socrates-he |
| R1-8 | western-collapse, western-fragmentation | `confidence.divergence_note` | left for the lead by rule (not a finding) | brief: `divergence_note` fields were left for the lead |
| R1 second read | western-collapse | `manifestations[0]` "the window's final decades" | yes | now "our final decades" |
| Part 6, finding 6 | constantine-alliance | Lactantius locus "line 10339" | yes | now "line 10337"; line 10337 holds "Constantine Augustus, having assumed the government, made it his first care to restore the Christians"; line 10339 is the editor's footnote |
| Ruling | western-collapse | "conventional terminus ... AFTER the window closes" unsupported | yes (as R1-6) | as above |
| Ruling | western-collapse | "312-451 boundary is defensible" build talk | yes (as R1-7) | WORLD_ijc.md: "The world's years close at 452" |
| Ruling | western-fragmentation | `divergence_note` untrue of the sack | left for the lead by rule | as R1-8 |
| Dates to restore | all eight | none listed by round 1 | n/a | see "Dates" below |

## Findings

None.

## New and changed sentences checked

- **constantine-alliance `description`.** "The throne of Diocletian and Galerius had hunted the church. Now the emperor stands with it." Lactantius ch. XI-XV (anf07 lines 10139-10198) has Diocletian and Galerius plan and carry out the persecution; ch. XXIV (line 10337) has Constantine restore worship from his accession. The sentence no longer makes Constantine a persecutor, so entry 52 stays met. It agrees with "The legal end of persecution had already begun with Galerius's own edict of 311" (Lactantius ch. XXXIV, lines 10480-10498). The new locus clause "11-15 ... lines 10139-10198" is right: ch. XI's body starts at 10139 and ch. XV's at 10198. The source record's `work` reads "esp. ch. 44 ... and ch. 48", a focus, not a limit, so ch. 11-15 are in scope.
- **constantine-alliance `manifestations[1]`.** "as Eusebius tells it": no archivist wording left.
- **constantine-alliance new entry** `ijc.source.eusebius-vita-constantini`. One entry for this source in the record; `source_id`, `locus` and license present. The `work` is the whole Vita Constantini.
- **inherited-episcopal-church locus.** Lines 3405-3406 hold the canon's opening words.
- **transmission-archival `manifestations[0]`.** "Leo's letters to emperor, empress and see - writing as the claim's instrument". Letters CIV (to Marcian), CV (to Pulcheria), CVI (to Anatolius) stand at the cited lines. "see" for the bishop of Constantinople is fair. The leo-letters `work` names Ep. 104, 105 and 106, so the new locus is in scope. The cut locus clause "the collected letters themselves" carried the same unsupported claim, so cutting it was right.
- **transmission-schism-selection `manifestations[0]`.** "our contests": the claim is unchanged and fair (Socrates II.37). The `ijc.source.auxentius-letter-ulfila` entry is kept as it was, under its waiver; no new entry cites it.
- **western-collapse `description`.** The new first four sentences tell no event after 452, use no build talk, and call our years neither a "window" nor a "boundary". "When our years close, it has not run its course" is true inside our years: Leo's letters of 449-452 are still written to a reigning Western emperor and empress (as western-fragmentation's Ep. LVI locus shows). The kept third sentence was ruled fair in round 1. The record now reads as one whole: the 410 sack, the decline going on, and the honest limit on how the alliance will end. The cut body was a build note, not a spoken field.
- **western-collapse new entry** `ijc.source.socrates-he`, VII.10. In scope (the `work` is the whole Historia Ecclesiastica). One entry for this source in the record.

## Source record scope

Every `sources` entry in all eight records was checked against its source record's `work` line. New entries and locus clauses this round: Lactantius ch. 11-15 (focus, not a limit), Vita Constantini III.6 (whole work), Leo Ep. CIV-CVI (named in the `work`), Socrates VII.10 (whole work). No record in the set cites Augustine's Confessions, City of God, Chrysostom on Romans, Theodoret's letters, Ammianus, Ambrose's epistles beyond those named, Leo's Letter XVI, or Percival's general preface. No limit was softened; none was taken out. No new positive sentence rests on an out-of-scope passage. Possible widening for the project lead: none.

## Dates

Round 1 listed no dates to restore. I compared every year and span in the spoken fields at `09aa8fc1` and at `1c1f8d56`. All stand as before (311, 312, 313; 353-361, 359, 360, 364-378, 380; "By 312", "before 312"; "From 451 forward", "from 451"; 410) with one exception: "312-451" in western-collapse. Round 1 (finding 7) ruled it build talk naming the world's bounds, against the ruled close of 452, and asked for it to go; it is not an event's date, and the fixer listed it for the lead. Not a finding. A third "410" in western-fragmentation stood in the record body, not a spoken field, and was cut in pass 1. No two dates contradict, and no vendored ancient text contradicts a date.

## Shared shapes

- Women: transmission-archival names Leo's letter to an empress (Pulcheria); western-fragmentation has Leo asking "emperors and empresses for help". Neither says the empresses speak only through other men.
- Homoian creeds: transmission-schism-selection says "We read their creeds mostly in the books of those who opposed them" and no longer calls the Auxentius letter the one piece of self-testimony.
- Our years close at 452: no spoken sentence in the set tells what came after. The manifestation "labels that decide what later ages can read" was put to the lead in round 1 and is not re-raised.
- Callinicum, Damasus's shrine or primacy, the vigil, Julius, the Tome, the penance, Eastern singing and Ambrose's election: not told in this set, except Damasus's verse in transmission-archival, which rests on Jerome De Viris 103 and claims no shrine, primacy, inscription or secretary.

## Other checks

- Archivist and build wording in spoken fields of all eight records: searched for record, surviv, evidence, what we hold, what we kept, window, boundary, modern, scholar, come down. No hit in a spoken field.
- License lines: no duplicate entry for one source in one record; every entry has `source_id` and `locus`; every license value matches the value other ijc entries for that source carry.
- No new quoted span of 8 or more words. No telling (force records only).
- imperial-policy-oscillation, leo-rejects-canon-28 and western-fragmentation were not changed in this round (`git diff --name-only 2b2fa4e6 1c1f8d56`); their notes say so and why.

## What was searched

- `git diff 2b2fa4e6 1c1f8d56` and `git diff 09aa8fc1 1c1f8d56` for each record in the set; each record read whole at HEAD.
- The "Round 1 review fixes" section of each of the eight notes files in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/ijc/`.
- `grep -n` for each record id across all round 1 review parts: part 6 (finding 6, Lactantius line), part 7 and part 15 (named as witnesses only, no change asked).
- Lines opened: anf07 10135-10140, 10196-10215, 10336-10339 (with tags stripped for the quoted words); npnf201 64270-64290; npnf212 8998-9004, 9160-9166, 9283-9290; npnf214 3402-3407; npnf202 19232-19234, 19253-19266.
- `work:` lines of the source records for eusebius-vita-constantini, eusebius-historia-ecclesiastica, socrates-he, leo-letters, lactantius-de-mortibus, jerome-de-viris, chalcedon-acts, symmachus-memorial, canons-nicaea, sozomen-he, hilary-de-synodis.
- License values of every ijc entry for eusebius-vita-constantini and socrates-he.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
