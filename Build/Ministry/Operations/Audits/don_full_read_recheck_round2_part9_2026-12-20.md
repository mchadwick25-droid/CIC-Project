# Recheck of the don full-read fix pass, part 9 (eight force records), round 2

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: PASS. 9 round 1 findings rechecked (5 blocking, 4 non-blocking): 9 fixed. 0 dates to restore. 1 item from another reviewer (part 10) rechecked: fixed. 0 new findings (0 blocking, 0 non-blocking).

Branch `claude/records-full-read-don`, diff `3fa0df13..5e6a07e4` for the round, `bf700a7e..5e6a07e4` for dates. The working tree matches `5e6a07e4` for `records/don/force`. All eight records were read whole at HEAD. Five changed in this round (the two Diocletianic records, felix-accusation-majorinus-consecration, macarian-repression, maximianist-fracture). Three did not (institutional-attrition, martyr-cult-commemoration, martyr-cult-confessor-memory); they were read again against the 20 matters.

## Table of round 1 findings, other reviewers' items and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| R1-1 (blocking) | don.force.diocletianic-persecution-traditio-demand, `description` p5, "first pressed" | yes | Optatus I.19, `optatus_against-the-donatists.txt` lines 213-217; Cyprian Ep. 67, `anf05` lines 37509-37513 (round 1) |
| R1-2 (blocking) | don.force.diocletianic-traditio-demand, `description` p5, same sentence | yes | same passages |
| R1-3 (blocking) | don.force.macarian-repression, `description` p4, "had already brought" | yes | `monumenta-vetera-donatistarum_migne-pl8.txt` lines 326-328; world file (sermon dating Contested) |
| R1-4 (blocking) | don.force.diocletianic-persecution-traditio-demand, `sources` passio-marculi range | yes | `monumenta-vetera-donatistarum_migne-pl8.txt` lines 956-962 printed |
| R1-5 (blocking) | don.force.diocletianic-traditio-demand, `sources` passio-marculi range | yes | same lines |
| R1-6 (non-blocking) | both Diocletianic records, "It also taught us to see persecution as a war declared on the church" | yes (other words) | `monumenta-vetera-donatistarum-303-340_migne-pl8.txt` lines 1290-1291; matter 17 |
| R1-7 (non-blocking) | don.force.felix-accusation-majorinus-consecration, `description` p4, "we came to refuse" | yes (other words) | Optatus III.3, lines 1898-1904; matter 19 |
| R1-8 (non-blocking) | don.force.maximianist-fracture, `sources` petschenig label "IX.18 to X.19" | yes | `augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt` lines 64372, 64407-64416 |
| R1-9 (non-blocking) | don.force.diocletianic-persecution-traditio-demand, `sources` acta-saturnini range | yes | `monumenta-vetera-donatistarum-303-340_migne-pl8.txt` lines 2209-2215 |
| Part 10 item | don.force.maximianist-fracture, `description` p4, "but did not break it" | yes (dropped) | Answer to Petilian I.11.12, `npnf104` lines 15520-15521 |
| Matter 8 rewrite (fixer's own) | don.force.maximianist-fracture, `description` p2 and p3, `manifestations` 4 | yes, true | On Baptism I.1.2, `npnf104` lines 10830-10838; Answer to Petilian I.10.11 to I.11.12, lines 15504-15521 |
| Rulings | dates, Acta Saturnini, Cebarsussi, Bagai, the deacon | no faulty ruling to fix | left as ruled; lead items not re-raised |
| Dates to restore | none listed | n/a | year sets at `bf700a7e` and `5e6a07e4` compared for all eight records: identical (the new numbers 326, 328 and 310 are line numbers and the council count) |

## Checks of each fix

### R1-1 and R1-2. "first pressed"

Both records now read: "When we parted from Caecilian, we pressed our teaching on a pure ministry through that charge." The priority claim is gone. Optatus I.19 (line 217) bears the new words: "It was by these three that the accusations were concocted against Caecilian, so that his Consecration might be declared void", and the same chapter says they "imagined, however, that he might be blackened by his Consecrator being falsely alleged to have been a Betrayer". The sentence speaks of "that charge", the traditor charge, so it does not move the charge from Felix onto Caecilian (OG-72). The wording is the reviewer's own. Fixed in both fields where it stood.

### R1-3. "had already brought"

Now: "An earlier persecution, under Leontius and Ursacius, also gave us a text of remembrance: the sermon on the Passio Donati." No order of writing is claimed. Lines 326-328 set the events under "Leontio comite, duce Ursatio". Matter 12 holds: "an earlier persecution", no count. Fixed.

### R1-4, R1-5 and R1-9. Line ranges

Printed: line 956 is blank; line 957 "eodem ) scilicet Macario et Paulo, execrandum pror-"; line 962 "cogeretur. Sed Macarius". Both passio-marculi entries now read "lines 957-962". Correct.

Printed: line 2213 "nicaverit, nobiscum partem in regnis. celestibus. von"; line 2214 "habebit, Et hanc sententiam". The acta-saturnini entry now reads "lines 2211-2214 and 2284". Correct.

### R1-6. "taught us to see persecution as a war"

Both records now read: "The acts of the Abitinian martyrs tell this persecution as a war declared on Christians. We cannot be sure their teller was one of us." The Acta's words are "bellum diabolus Christianis indixit" (`monumenta-vetera-donatistarum-303-340_migne-pl8.txt`, lines 1290-1291), so "on Christians" is closer to the text than the reviewer's "on the church". The hedge is the exact shape matter 17 asks for. The causal "taught us" is gone. The next sentence, "Our account of Marculus tells the Macarian repression the same way", stands on lines 957-958 ("execrandum prorsus ac dirum Ecclesiae certamen indictum est"); it was not changed. The fixer's words are true to the passage and better fit matter 17. Fixed.

### R1-7. "we came to refuse"

Now: "whose claim over the church our bishop Donatus came to refuse." Optatus III.3 (lines 1898-1904) names "Donatus of Carthage" and gives "'What has the Emperor to do with the Church?'". The Donatus of paragraph 1 ("From about 313 Donatus succeeded him") is the same Donatus of Carthage, so matter 19 is not crossed: the record does not tie this Donatus to the appeal after the Rome judgment. The fixer's note says the reviewer's "would later refuse" failed the horizon gate; the new words carry no relative-time phrase. The reading of a settled refusal by the whole church ever after is gone. Fixed.

### R1-8. Breviculus label

Now: "Breviculus collationis, third day, ch. IX.18 (... lines 64407-64413)". Line 64372 opens "18. Deinde ibi commemoratum est"; lines 64408-64409 carry "ibi commemorata est etiam causa Maximianistarum totiens iam illis obiecta"; X.19 opens at line 64415, outside the range. Correct.

### Part 10 item and the matter 8 rewrite in don.force.maximianist-fracture

- p2: "Later we took Felicianus and Praetextatus back with their rank. We did not ordain them again, and those they had baptized were not baptized again." This is the matter 8 shape. On Baptism I.1.2 (`npnf104` lines 10831-10838): "those who return, having been ordained before their secession, are certainly not ordained again ... they are not ranked with the laity. For Felicianus ... was not held by the Donatists themselves to have lost either the sacrament of baptism or the sacrament of conferring baptism. For now he is a recognized member of their own body, in company with those very men whom he baptized". Answer to Petilian I.11.12 (line 15521): "those whom Prætextatus and Felicianus baptized while they were yet in communion with Maximianus are now retained among them ... without being again baptized". "Later" fits: the council's decree (lines 15504-15520) comes first, the return after. "We did not ordain them again" is told as a fact, not as our rule, as the brief allows.
- p3: "Yet when we took those men back, we did not repeat the rebaptism we otherwise insisted on." The subject is now "we", not "our own councils", so the barred "the council took them back" is gone. True on the same lines.
- p4: "It bent the purity doctrine." The contradicted "but did not break it" is gone, in line with the part 10 item.
- `manifestations` 4 agrees with p2.
- Unchanged and allowed by decision: "the deacon Maximian", "Cebarsussi", "Bagai". No spoken field says a Cebarsussi sentence is quoted.

## Read of each record whole

- don.force.diocletianic-persecution-traditio-demand: self-consistent. Paragraph 4 ("Our founders pressed this at the very start, when Caecilian was made bishop") and the new paragraph 5 sentence say the same thing from two sides; no conflict. Every `sources` entry has `source_id`, `locus` and the one license value other don entries for that source carry; no duplicate.
- don.force.diocletianic-traditio-demand: self-consistent; same check of `sources`.
- don.force.felix-accusation-majorinus-consecration: self-consistent; one Donatus throughout.
- don.force.macarian-repression: self-consistent. "Macrobius's letter to the church at Carthage" carries no "bishop" (matter 3).
- don.force.maximianist-fracture: self-consistent. "Another time we turned to the state's power" is no count (matter 1).
- No new or changed spoken sentence carries "modern", a year after 439, a scholar's name, or archivist wording ("our record", "survives", "evidence", "has come down to us").
- No new `sources` entry in this round. No new quoted span of 8 or more words.

## The 20 matters, all eight records, spoken fields (`name`, `description`)

- Matter 1 (appeals): felix-accusation ("at the very start, we already turned to the emperor") and maximianist-fracture ("another time") give no count. Agree.
- Matter 3 (Macrobius): macarian-repression names no rank for him and says "the church at Carthage". Agrees.
- Matter 8 (Maximianists): see above. Agrees.
- Matter 11 (Passio Donati sermon): martyr-cult-commemoration says the martyr texts "were read there" on the yearly day; martyr-cult-confessor-memory likewise. Neither says this sermon itself was read every year; neither names its preacher. Agree.
- Matter 12 (persecutions): the Diocletianic records, macarian-repression and the two martyr-cult records give no count of two and do not call 347 "the second". Agree.
- Matter 17 (Acta Saturnini): both Diocletianic records now hedge in the voice's own words. Agree.
- Matter 19 (the two Donatuses): felix-accusation agrees (see R1-7).
- Matter 20 (limits): institutional-attrition, unchanged, reads "What it was like to live through it is told here only from our opponents' books." That is a limit said as what is told, not what "survives". Agrees.
- Matters 2, 4, 5, 6, 7, 9, 10, 13 to 16 and 18 are not touched by these records' spoken fields.

## Numbered findings

None.

## For the project lead

The same matters in unspoken or lead-owned fields, listed once:
- don.force.maximianist-fracture, `divergence_note`: "attested directly in Augustine's own quotation of the Cebarsussi and Bagai sentences" (matter 8: no text in scope quotes a Cebarsussi sentence) and "No account of the affair from the Donatist side survives" (matter 20). The fixer listed both; left by rule.
- don.force.diocletianic-traditio-demand, `divergence_note`: "no Donatist-authored account of these events survives" (matter 20).
- don.force.institutional-attrition, `divergence_note`: "not by any surviving Donatist voice" (matter 20).
- don.force.diocletianic-traditio-demand, `manifestations` 4: "persecution read as a war declared on the church" still rests on the Acta Saturnini without the matter 17 hedge. A force record speaks only `name` and `description`, so this is not a finding.
- don.force.martyr-cult-commemoration, `manifestations` 2: "with devout observance" stands in quotation marks though that English is not in the Latin (line 541), as the fixer noted. Unspoken; not a finding.
- Round 1's open questions stand and are not re-raised here: "Cebarsussi", "Bagai" and "the deacon"; the Acta Saturnini voiced as ours; the Breviculus cited through the petschenig source record.

## What was searched

- `git diff 3fa0df13 5e6a07e4 -- records/don/force/` (whole), and `git diff --name-only` for my eight ids.
- Year sets of all eight records at `bf700a7e` and `5e6a07e4` (`git show`, grep for three-digit years).
- `git diff --quiet 5e6a07e4 -- records/don/force` (working tree matches HEAD).
- Each record whole at HEAD (`cat -n`).
- Each notes file's "Round 1 review fixes" section under `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/`.
- `grep -n "<id>"` for all eight ids across `don_full_read_review_round1_part*_2026-12-20.md`: hits only in part 10 (lines 97, 98), part 18 (line 59) and part 7 (line 46). Part 10 line 97 was applied; part 10 line 98, part 18 line 59 and part 7 line 46 concern `divergence_note`, scope or `relations` (lead items).
- `grep -rn "first pressed\|956-961\|IX.18 to X.19" records/don`: no hits.
- Lines printed and read:
  - `cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt`: 1288-1304, 2209-2215, 2282-2285.
  - `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`: 955-963.
  - `cic/texts/optatus_against-the-donatists.txt`: 205-229, 1898-1904.
  - `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`: 10830-10838, 15504-15521.
  - `cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt`: 64372, 64407-64416.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
