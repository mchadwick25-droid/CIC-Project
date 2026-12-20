# Desert full-read fix pass: recheck, round 2, part 4 (term records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo: /home/claude/cic-project, branch claude/records-full-read-desert, HEAD 2cec904c. Round 1 saw e9c840b9; base of the pass d958f510. Read only. Vendored texts are under cic/texts/.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 1 non-blocking finding.

Records: desert.term.kellion, desert.term.koinonia, desert.term.logismoi, desert.term.nepsis, desert.term.penthos, desert.term.puritas-cordis, desert.term.synaxis, desert.term.theoria, desert.term.xeniteia. All nine were changed by the fix round. No extra record of this set was named.

## Round 1 findings, faulty rulings and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| R1 F1 (blocking), nine men's and two women's houses | koinonia, senses.informational | yes (other words) | Palladius XXXII, clarke lines 404, 227 ("archimandrite over 3000 men"); XXXIII line 409; Ethiopic rules line 182; Sozomen III.14, npnf202 lines 31710, 31755-31760. No house count is left in any spoken field. See finding 1 for one wording point. |
| R1 F2 (blocking), "No brother kept anything, even a needle" | koinonia, senses.personal | yes (other words) | Ethiopic rules line 200 (Part II, "let no one go anywhere without the knowledge of the prior"), line 222 (Part III penalty, "even to a needle, without his teacher knowing it"), file header lines 46-50 (Part III a late homily). Now told as rules, and the needle rule as "a later rule". True. |
| R1 F3 (blocking), Kellia excavations and "No building can be tied to a named monk" | kellion, senses.evidential | yes (applied as worded) | Both sentences gone. The waived kellia-excavations entry stands as at the base (not new). No spoken field now rests on it. |
| R1 F4 (blocking), twelve Psalms "brothers in the desert" | synaxis, senses.evidential; apophthegmata locus | yes | Budge vol. 2, line 1392 (Rule of Life 14): "Certain brethren from the great monastery went forth and departed to the desert ... when the evening was come they sang twelve Psalms, and they did the same thing during the night". |
| R1 F5 (blocking by the round 1 gate), "modern" in senses.translational | logismoi, penthos, xeniteia | not applied | Left by rule. This round's brief: "modern" in `senses.translational` is the lead's open question. Not a finding. |
| R1 F6 (non-blocking), "whether a thought comes" | nepsis, senses.evidential (and logismoi Praktikos locus) | yes | Praktikos ch. 6, evagrius_praktikos_dysinger.txt line 197: "Whether these thoughts are able to disturb the soul or not is not up to us; but whether they linger or not ... that is up to us." |
| R1 F7 (non-blocking), "not to leave his cell" | kellion, senses.translational; apophthegmata locus | yes | Budge vol. 2, line 822: "If temptation cometh upon thee in the place where thou dwellest, forsake not the place in the time of temptation". |
| R1 F8 (non-blocking), "Apart from it ... seldom spoke together" | synaxis, senses.personal; Sozomen locus | yes | Sozomen VI.31, npnf202 lines 39710-39716: "each one in turn ... Except for such a cause, they seldom converse together, unless, indeed, there be one among them capable of communicating further knowledge concerning God". |
| R1 F9 (non-blocking), "He uses the word synaxis" | synaxis, senses.evidential | yes | Institutes II.10, npnf211 lines 17392-17396: "When, then, they meet together to celebrate the aforementioned rites, which they term synaxes". The limit to the semi-solitary settlements and the not_for on Nitria, Kellia and Scetis stand. |
| R1 F10 (non-blocking), Pinufius's charge | penthos, senses.informational and senses.evidential; puritas-cordis, senses.evidential; Institutes loci | yes, in every field where it stood | Institutes IV.32, npnf211 lines 19704-19716 ("The charge which the same Abbot Pinufius gave to a brother whom he admitted"); IV.43, lines 20051-20073 ("From the fear of the Lord arises salutary compunction ... By purity of heart the perfection of apostolic love is acquired"). |
| R1 F11 (non-blocking), Gregory the Just | theoria, senses.evidential; Socrates locus | yes | Socrates IV.23, npnf202 lines 13633-13637: "We have learned from Gregory the Just ... That it is the province of prudence to contemplate the sacred and intelligent powers". |
| Ruling: kellion excavation sentence unsupported | kellion | yes | as R1 F3 |
| Ruling: koinonia house count unsupported | koinonia | yes | as R1 F1 |
| Ruling: "modern" gate failures (logismoi, penthos, xeniteia) | three records | left by rule | as R1 F5 |
| Part 10, lines 89 and 118: synaxis "from Saturday into Sunday", "vigil", III.9 used for Egypt | synaxis, plain_meaning, senses.informational, quick_meaning, use_note.means, Institutes locus | yes, in every field | npnf211 line 17781 (III.1, "the rule of the monasteries of Palestine and Mesopotamia"), lines 17847-17851 (III.3, "Palestine and Mesopotamia and all the East"); III.2 lines 17808-17812 ("among them (viz., the Egyptians) ... except on Saturday and Sunday, when they meet together at the third hour for the purpose of Holy Communion"); Palladius VII line 225 ("They occupy the church only on Saturday and Sunday. There are eight priests who serve the church, in which ... no one else celebrates"). "Communion" for the semi-solitary settlements is fair synthesis on these lines. |
| Part 16, finding 8: penthos ties Cassian's compunction to penthos while the quote record no longer does | penthos | declined (noted for the build thread) | The record never says compunction is the Greek penthos; it sets Cassian's passage beside the sayings' chapter on weeping (Budge line 330 heading). Fair synthesis; not a finding. |
| World shape: eight thoughts not Evagrius's alone | logismoi, use_note.not_for and Cassian locus | yes | npnf211 lines 30914-30916: "Everybody is perfectly agreed that there are eight principal faults". New not_for "Presenting the eight-fold list as a checklist that our sayings use" agrees with the record's own limit. |
| Dates to restore | none listed for part 4 | n/a | `git diff d958f510 2cec904c` on the nine records: "By his death in 346" (koinonia), "in the 420s" and "decades later" (puritas-cordis) and every `use_note.years` stand. |

## Findings

### 1. NON-BLOCKING. desert.term.koinonia, senses.informational

Words: "Palladius counts some seven thousand men under its rule in his day, and a longer set of rules counts five thousand."

Passages: cic/texts/palladius_lausiac-history_clarke1918.txt, line 404: "Now there are a number of these monasteries which have observed this rule, amounting to 7000 men." cic/texts/pachomius_rules-ethiopic_schodde1885.txt, line 182 (Part I): "And many are the cloisters of this ordinance, and they amount to five thousand men. The first great cloister, where Pachomius himself lived ... these is Aphthonius, who is an old friend to me [i. e., Palladius]". The file header (lines 34-38) gives Schodde's note: "The first part is, as we have seen, the same as the Greek form".

Why: the five thousand stands in the Ethiopic form of Palladius's own telling (it keeps his "old friend" Aphthonius). The sentence reads as if a separate rule book made its own count. Both numbers are given and each is named, so nothing is false, and the world's shape ("do not voice one number as settled") is kept. A closer wording is free.

Minimal fix: "Palladius counts some seven thousand men under its rule in his day. The same telling, kept with a longer set of rules, counts five thousand."

## Other checks on the round's new and changed sentences

- koinonia, "By his death in 346 it had many houses, and the first, where Pachomius lived, was the parent of the others." Palladius XXXII line 404 ("the first and great monastery is that where Pachomius himself dwelt, which itself also is the parent of the other monasteries") and VII line 227 (Pachomius "archimandrite over 3000 men") support it. The year is a date-rule matter.
- koinonia, "A house of women kept the same way of life." Palladius XXXIII line 409: "it had the same constitution and the same manner of life". True.
- synaxis, "Monks who spent the days alone in their cells came together on Saturday and Sunday. They met at the church for Communion and shared a meal". Sozomen VI.31 ("first and last days of each week"), Palladius VII line 225, Budge lines 226, 262, 1500 (the meal and the service in the church at the Cells), Cassian III.2. Fair, and no settlement is named for Cassian's words.
- synaxis, "He says the Egyptians called those meetings synaxes." "Those meetings" follows the evening and night offices, which are II.10's "aforementioned rites". True.
- puritas-cordis, "In his Institutes, Abbot Pinufius charges a new brother to climb from the fear of the Lord, through compunction and humility, to purity of heart." IV.43 line list: fear, compunction, renunciation, humility, mortification, virtues, purity of heart. True as a summary.
- No new quoted span in any spoken field. No new archivist wording. No modern scholar or year after the window in an emic spoken field (the three translational "modern" sentences are left by rule).
- Sources: each record read whole. No duplicate entry; every entry has `source_id` and `locus`; Praktikos entries carry `cc-by-4.0`; the added `public-domain` lines sit on vendored apophthegmata-patrum (Budge) and pachomian-corpus (Schodde) entries; the kellia-excavations and rousseau-pachomius entries carry no license line, as at the base, and are not new. No new entry cites an unvendored-kind source record.
- Self-consistency: kellion's not_for "Tying a particular dwelling to a named monk" still stands though the excavation sentence is gone; it is a guard, not a claim, so it is fine. Its `retrieve_when` "what archaeologists actually found" and its `divergence_note` are noted by the fixer for the lead (not spoken; not findings).

## What was searched

- `git diff e9c840b9 2cec904c` and `git diff d958f510 2cec904c` for the nine records; each record read whole at HEAD; each notes file's "Round 1 review fixes" section; the round 1 part 4 review; round 1 parts 7, 10, 16 and 18 for lines naming these records.
- Passages opened: Palladius (clarke) lines 225, 227, 397-409; Ethiopic rules lines 20-55, 170-186, 196-212, 220-224, 248-251; Sozomen npnf202 lines 31700-31760, 39700-39718; Socrates npnf202 lines 13626-13640; npnf211 lines 17105-17136, 17390-17398, 17724-17732, 17779-17783, 17794-17816, 17847-17851, 19704-19722, 20048-20076, 30916; Praktikos lines 195-198; Budge vol. 2 lines 164, 226, 262, 822, 1392, 1500.
- Source record `kind` and `edition` for pachomian-corpus and apophthegmata-patrum; license lines of every `sources` entry in the nine records.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
