# Desert full-read fix pass: independent recheck, round 2, part 7

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 saw `e9c840b9`. Base `d958f510`.

Records: desert.gravity.authority-tension, desert.gravity.diakrisis, desert.gravity.economic-embeddedness, desert.gravity.elder-authority, desert.gravity.evagrian-systematization. All five were changed in the fix round.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 3 non-blocking)

All three round 1 blocking findings are fixed in every field where the fault stood. All ten non-blocking findings were applied or rightly left for the project lead. Round 1 listed no dates to restore. The fixes are true to their passages. Three small points remain: two loci point to slightly wrong lines, and one new example in elder-authority sits uneasily beside its own `not_for` line.

## Round 1 findings, rulings and dates

| R1 item | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 (blocking) "most" sayings under an elder's name | authority-tension | yes (manifestations[0], apophthegmata locus) | Budge Syriac, header lines 34-37; saying 326 "An old man said"; brief's shared shape ("many", not "most") |
| F2 (blocking) "most" in description, manifestation, locus | elder-authority | yes (all three fields; "Many others are given only to an old man." added) | as F1 |
| F3 (blocking) over-removal of Evagrius's circle | evagrian-systematization | yes, in other words | Palladius, clarke lines 365 ("the holy Ammonius and Evagrius and their companions"), 375 ("Those who obey your teaching are dupes"), 423 ("myself and the blessed Evagrius and his companions"; "I confessed that I belonged to Evagrius' society"); chapter heads XXIV, XXVI, XXXV at lines 363, 373, 419 |
| F4 "in some respects" | authority-tension | yes ("in some ways") | Sozomen III.14, npnf202 lines 31683-31684 |
| F5 Cassian II.3 dropped as support (notes only) | authority-tension | yes (notes withdraw it; record unchanged, as asked) | notes file, "Round 1 review fixes" |
| F6 "Antony says" | diakrisis | yes (description and locus: "Moses recalls Antony teaching") | Conference II.2, npnf211 lines 27197-27245 |
| F7 close of Conference I | diakrisis | yes (manifestations[2], locus adds I.20-22) | npnf211 lines 26859, 27020, 27160-27161 |
| F8 agreed sum tied to Scetis | economic-embeddedness | yes (description as worded; manifestation in other words, "from Scetis") | Budge sayings 18 (line 88), 416 (line 902), 614 (line 1316: "seven of us went up to reap"), 414 (line 2214: "coming down from the harvest to Scete") |
| F9 Nesteros not of Scetis | evagrian-systematization | yes ("elders of the desert, Serapion of Scetis among them") | Conferences preface lines 25890-25895; Conference XI.2-3 |
| F10 Socrates VI.9 locus | evagrian-systematization | yes | npnf202 line 17785 ("Chapter IX ... Dispute between Theophilus and Peter"), lines 17836-17843 |
| F11 divergence note against description | evagrian-systematization | left for the lead (by rule) | not a finding |
| F12 archivist wording | authority-tension, elder-authority, evagrian-systematization | yes ("the Syriac collection gathers them by theme"; "sets them out by theme"; "The sayings and the Pachomian rules do not set out his worked system.") | record text |
| F13 Ethiopic "teacher" on both sides | authority-tension, elder-authority | yes, in other words (see note below; locus lines, finding 1 here) | Ethiopic rules, `pachomius_rules-ethiopic_schodde1885.txt`: PART II heading line 186, PART III heading line 208; "teacher" only at lines 218, 222, 230, 232; header line 48 "PART III MAY NOT BE ATTRIBUTED TO PACHOMIUS"; "the knowledge of the prior" lines 200, 204; Cassian Institutes IV.7, npnf211 lines 18728-18731 |
| Rulings (mother of all virtues; saying 102 unnamed; not_for guard; Sarah; learned push) | diakrisis, economic-embeddedness, elder-authority, evagrian-systematization | none found a standing sentence faulty; nothing to fix | round 1 rulings section |
| Other parts: part 5 (Rousseau locus), part 4 (Kellia and Nepheros), part 1 (Praktikos license) | authority-tension, economic-embeddedness, evagrian-systematization | handled: Rousseau and the Kellia and Nepheros entries left under the waiver; Praktikos entry now `license: cc-by-4.0` | `records/desert/source/` kinds; notes files |
| Dates to restore | none listed | n/a | round 1 "Dates to restore": none |

Note on F13. The fixer found that the "teacher" line (Ethiopic lines 214-218) stands in Part III, which the file header bars from Pachomius. That is right (PART III heading at line 208; "teacher" occurs nowhere before line 218). So both records rightly dropped the teacher. authority-tension now gives "the prior" from Part II. elder-authority now gives Cassian's elder set over ten juniors, Institutes IV.7: "he is handed over to another Elder, who is placed over ten of the juniors, who are entrusted to him by the Abbot, and whom he both teaches and governs" (npnf211 lines 18728-18731). The new sentence, "In Cassian's telling, a new brother there was given to an elder whom the Abbot set over ten juniors to teach and govern", is true to that passage. Institutes IV.1 (lines 18530-18531) says the account draws on "the rule of the Egyptians, some from that of the monks of Tabenna", so it fits "the cenobitic strand". Institutes IV is not the Palestine and Mesopotamia book the brief warns against.

Sources checks. Every changed entry has `source_id` and `locus`; each `license` line sits with its own entry; no duplicate entry; the Praktikos entry is `cc-by-4.0`; the unvendored entries (rousseau-pachomius, goehring-ascetics, kellia-excavations, nepheros-archive) carry no license, as at the base. The one new entry (`desert.source.cassian-institutes` in elder-authority) points to a vendored-kind source record. No new quoted span of 8 or more words. All five records are etic; no emic "we" field names a modern scholar.

Shared shapes. evagrian-systematization agrees with the brief's shape on the eight thoughts ("Yet in Cassian's telling its main lines were common ground. His Abbot Serapion says everybody agrees there are eight principal faults.") and with "his circle" (Palladius lines 365, 375, 423). No record in this set uses "most" sayings, the Pachomian numbers, Kellia excavations in a spoken claim, or the martyrdom link.

## Findings

### 1. NON-BLOCKING. desert.gravity.authority-tension and desert.gravity.elder-authority, `sources`, pachomian-corpus locus
Words: authority-tension: "on nothing done without 'the knowledge of the prior' (Part II; ..., lines 196, 200)". elder-authority: "nothing done without the knowledge of the prior in the Ethiopic rules (Part II; ..., line 200)".
Passage: `cic/texts/pachomius_rules-ethiopic_schodde1885.txt`, line 200: "And let no one go anywhere without the knowledge of the prior." The "nothing done" wording is line 204: "whenever anything is done let it not be done without the knowledge of the prior".
Why: the locus points to a line that holds the quoted words but not the claim "nothing done". Both lines are in Part II, so the attribution is right.
Fix: in both loci, write "lines 200-204" (authority-tension: "lines 196, 200-204").

### 2. NON-BLOCKING. desert.gravity.elder-authority, `sources`, cassian-institutes locus
Words: "Institutes IV.1 and IV.7 - from the rule of the Egyptians and of the monks of Tabenna ... (lines 18525-18527, 18727-18732)".
Passage: npnf211 lines 18530-18531: "adding some things from the rule of the Egyptians, some from that of the monks of Tabenna". Lines 18525-18527 are the opening of IV.1 and do not hold these words.
Why: wrong line range for IV.1.
Fix: "lines 18530-18531, 18727-18732".

### 3. NON-BLOCKING. desert.gravity.elder-authority, `description` against `use_note.not_for`
Words: description (new): "In Cassian's telling, a new brother there was given to an elder whom the Abbot set over ten juniors to teach and govern." not_for: "Presenting elder authority as a conferred office".
Passage: Institutes IV.7, npnf211 lines 18728-18731: the Elder "is placed over ten of the juniors, who are entrusted to him by the Abbot". The editor's note that follows calls it "The office of 'Dean' (Decanus)".
Why: the sentence is true, and it fits "set within the Rule". But the one example of elder authority in the cenobitic strand is now a post the Abbot gives. A hearer may read it against the record's own guard. A short link keeps the record whole.
Fix: after the new sentence add: "Here the Abbot gave the elder his charge. So the bond sat inside the Rule's order."

## What was searched

- Brief and world file; round 1 part 7 review; `grep` of round 1 parts 1-16 for each record id (parts 1, 4 and 5 also name records in this set).
- `git diff --word-diff e9c840b9 2cec904c` for all five records; each record read whole at HEAD; each notes file's "Round 1 review fixes" section.
- Budge Syriac sayings (`anan-isho_paradise-v2-sayings_budge1907.txt`): lines 88, 670, 902, 914, 1316, 2214.
- Ethiopic rules (`pachomius_rules-ethiopic_schodde1885.txt`): header lines 34-50; PART headings (lines 186, 206, 208); lines 170-174, 192-204, 212-218; every "teacher" and "prior".
- Palladius (`palladius_lausiac-history_clarke1918.txt`): lines 363-365, 373-375, 419-423; chapter heads; "I confessed".
- Socrates (`npnf202_...xml`): lines 17780-17790, 17836-17843.
- Cassian (`npnf211_...xml`): Institutes IV.1 lines 18516-18534; IV.7 lines 18722-18734; searches for "rule of the Egyptians", "monks of Tabenna", "placed over ten".
- Dates: round 1 listed none; no year or span changed in this round's diff for these records.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
