# Recheck of the ijc full-read fix pass, round 2, part 6

Reviewer: independent Opus review, round 2 (targeted recheck)

Range: round 1 saw `2b2fa4e6`; fix round head `1c1f8d56`; base `09aa8fc1`. Branch `claude/records-full-read-ijc`. Set (8): `ijc.figure.ambrose`, `ijc.figure.constantine`, `ijc.figure.constantius`, `ijc.figure.damasus`, `ijc.figure.eusebius-caesarea`, `ijc.figure.julius`, `ijc.figure.justina`, `ijc.figure.leo`. The fix round changed four of them: Ambrose, Constantine, Damasus, Julius. The other four are unchanged since `2b2fa4e6`.

VERDICT: PASS. 0 blocking, 0 non-blocking. Every round 1 finding with a concrete fix is fixed. Both blocking findings are fixed in every field where the fault stood. No date was to be restored, and no date was lost. The new sentences and loci hold against the passages.

## Round 1 items

| # | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| F1 (non-blocking) | ijc.figure.constantine | `bridge_line` "gave the church back its worship" leans toward sole credit | yes | Lactantius ch. 24, anf07 lines 10336-10337 |
| F2 (blocking) | ijc.figure.ambrose | `bridge_line` "governor to bishop in about a week" | yes | Paulinus, Vita ch. 5, 6, 8, 9, lines 3112-3114, 3191-3200, 3306-3328 |
| F3 (blocking) | ijc.figure.julius | `bridge_line` "Among the letters we hold" (archivist wording) | yes | world file, ruling of 2026-12-16; Athanasius, Apol. c. Ar. 35, npnf204 lines 23549-23551 |
| F4 (non-blocking) | ijc.figure.julius | Victor and Stephen rest on HE V and VII, outside scope | left for the project lead, as round 1 directed; not re-raised | fixer's notes, "Possible widening for the project lead" |
| F5 (non-blocking) | ijc.figure.damasus | Jerome locus line 41380 is the heading | yes | npnf203 lines 41380-41383 |
| F6 (non-blocking, outside set) | ijc.force.constantine-alliance | Lactantius locus line 10339 | yes (outside my set) | line 18 of that record now reads "line 10337" |
| Ruling | ijc.figure.julius | "Among the letters we hold" faulty | yes | same as F3 |
| Ruling | ijc.figure.damasus | `dates.floruit` "martyr-epigram program" | left for the project lead (dates key) | not re-raised |
| Ruling | ijc.figure.ambrose | `dates.floruit` build talk | left for the project lead (dates key) | not re-raised |
| Ruling | ijc.figure.justina | `dates.floruit` "attested" | left for the project lead (dates key) | not re-raised |
| Ruling | ijc.figure.constantine | `dates.*`, `names` tag | left for the project lead | not re-raised |
| Cross-set (parts 12, 14) | ijc.figure.damasus | body "epigraphic program (witnessed by Jerome, his own sometime secretary)" | yes, body cut | record now has no body |
| Cross-set (parts 3, 4) | ijc.figure.damasus | `dates.floruit` "martyr-epigram program" | left for the project lead (dates key) | not re-raised |
| Dates to restore | none listed | | n/a | `git diff 09aa8fc1 1c1f8d56` on all eight records: no year, span or date key removed |

## What I checked, record by record

### ijc.figure.ambrose (changed)
- NEW `bridge_line`: "He was a governor when the people called him to be their bishop. By his Vita's telling, he was made bishop on the eighth day after his baptism. Later, in a church the court wanted taken, he told the people that the emperor is within the Church, not above it."
  - Governor: Paulinus ch. 5, `cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 3112-3114: "he received the dignity of the consulship so that he should rule over the provinces of Liguria and Aemilia, and he came to Milan."
  - The people called him: ch. 6, lines 3197-3200: "the voice of a child is said to have suddenly cried out among the people: 'Ambrose Bishop.' At the sound of this voice the mouths of all the people were changed, all crying: 'Ambrose Bishop.'" He was then still the governor, come "to quell sedition" (lines 3194-3196).
  - Eighth day after baptism: ch. 9, lines 3326-3328: "on being baptized he is said to have fulfilled all the ecclesiastical offices and on the eighth day was consecrated bishop". The old joining of the two periods is gone. The report to the emperor and the time in hiding (lines 3306-3307, 3314-3316) are no longer skipped over. This matches the world shape: not made bishop "in about a week" from governor.
  - "By his Vita's telling" keeps the Tier 3 attribution on the eight-day point, where Paulinus himself says "is said to have".
  - Third sentence unchanged; round 1 found it supported (npnf210 lines 42655-42663).
- NEW `sources` locus clause on the existing Paulinus entry: "ch. 5-6 and 8-9 ... lines 3108-3114, 3190-3200, 3306-3328". Lines exist and fit the divisions named (ch. 5 begins 3108; ch. 6 begins 3191; the relation to the emperor of ch. 8 is at 3306-3307; ch. 9 runs 3314-3328). The Paulinus source record's `work` covers "Ambrose's whole life", so these chapters are in scope. No second entry was added. `license: referenced-only` stays on its own entry and matches the six other ijc entries for this source.
- Whole read: the record now has no body. `dates.floruit` still says "baptized and consecrated within about a week", which is true of baptism to consecration and agrees with the new line. Other `sources` unchanged; Augustine locus "IX.7" is in scope.

### ijc.figure.constantine (changed)
- NEW `bridge_line` first sentence: "He was the emperor who gave the Christians in his lands back their worship and began to fund the church." This is round 1's own wording.
  - Lactantius ch. 24, anf07 line 10337: "Constantine Augustus, having assumed the government, made it his first care to restore the Christians to the exercise of their worship and to their God". He took up his father's share (line 10336), so "in his lands" is true and no longer leans toward sole credit.
  - Funding: Eusebius HE X.6, npnf201 lines 50766-50772, "to certain ministers of the legitimate and most holy catholic religion, to defray their expenses ... three thousand folles". "Fund the church" is fair synthesis. HE X lies within the source record's Books VIII-X.
- `sources` unchanged in this round. Lactantius locus line 10337 exact. No hunting of the church anywhere in the record (entry 52 holds).
- Whole read: consistent. No body.

### ijc.figure.damasus (changed)
- `sources` Jerome locus now "lines 41382-41383". The notice runs from line 41382 ("bishop of Rome, had a fine talent") to 41383 ("for making verses and published many brief works in heroic metre"). Correct; giving both lines is better than round 1's one.
- `bridge_line` unchanged. It names no shrine, inscription, primacy or secretary. It agrees with the world shape on Damasus.
- Body cut. That removes the "epigraphic program" and "his own sometime secretary" lines raised by parts 12 and 14. `dates.floruit` keeps "the martyr-epigram program", which is a dates key left for the project lead; not re-raised.
- Whole read: consistent apart from that dates key.

### ijc.figure.julius (changed)
- NEW second sentence: "Of the letters we tell, his is the first to voice that claim." "We tell" is the community's own wording the brief allows. The ranking stands on Athanasius, Apol. c. Ar. 35, npnf204 lines 23549-23551: "Are you ignorant that the custom has been for word to be written first to us, and then for a just decision to be passed from this place". No new ranking was added; "first" for "earliest" says the same.
- The first sentence agrees with the Julius shape: he wrote as if the custom were old, and it does not say he spoke first.
- Third sentence unchanged and left for the project lead (F4). The fixer listed HE V.24 and VII.5 under "Possible widening for the project lead", as rule (b) asks. No new `sources` entry cites them.
- Whole read: consistent. No body.

### Unchanged records (ijc.figure.constantius, eusebius-caesarea, justina, leo)
- `git diff 2b2fa4e6 1c1f8d56` shows no change. Their `sources` cite no out-of-scope locus that the brief names (no Leo Letter XVI, no Ambrose Ep. LVII, no Confessions outside IX.7 and VIII). None cites `ijc.source.auxentius-letter-ulfila`.
- `ijc.figure.justina`, "We know her words only as her enemies told them." This is a line about Justina, not about empresses in general, so it does not say what the women shape forbids. Round 1 found it true; no vendored text gives her own words. Not a finding.
- None of the four speaks of Callinicum, the vigil, the penance, Homoian creeds, the Tome's "one Tome", Ambrose as the only bishop to stand against an emperor, or events after 452 in a way that breaks a world shape.

## Findings

None.

## What was searched

- `git diff 2b2fa4e6 1c1f8d56` for each of the eight records, and `--name-only` and `--stat` for `records/ijc`.
- `git diff 09aa8fc1 1c1f8d56` for each of the eight records, filtered for changed keys, to check dates.
- Notes files, section "Round 1 review fixes", for Ambrose, Constantine, Damasus and Julius.
- `grep` of all round 1 review parts for each of my eight ids (hits only for Damasus, parts 3, 4, 12, 14).
- Passages read in place: Paulinus kaniecka1928 lines 3104-3116, 3186-3202, 3300-3330; anf07 lines 10334-10338; npnf203 lines 41378-41384; npnf201 lines 50764-50773; npnf204 lines 23548-23552.
- Source record `work` lines for Paulinus, Lactantius and Jerome De Viris; license lines on every ijc entry for Paulinus.
- `grep` for "10337" and "10339" across `records/ijc` (F6 check in `ijc.force.constantine-alliance`).
- The `sources` and `bridge_line` of the four unchanged records.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
