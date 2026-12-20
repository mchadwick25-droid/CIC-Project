# Desert full-read fix pass: review round 2 (targeted recheck), part 11 (demonstration records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 state `e9c840b9`. Base `d958f510`. Read-only review. Nothing in the repo was changed except this file.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 0 dates to restore, 0 dates missing)

## Round 1 items and what became of them

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | BLOCKING, false limit | desert.demo.identity-collision-womens-authority | yes (in other words, without Amma Talis) | Budge vol. 2, line 620, sec. 276; Talis was put to the lead by round 1 |
| F2 | BLOCKING, misattribution | desert.demo.center-jesus-as-god | yes, as worded | npnf204 Vita SS68 (lines 32906-32920), SS69 (about 32925-32940) |
| F3 | non-blocking, clash of clauses | desert.demo.lament-suffering | yes, as worded | npnf204 Vita SS8 (31450-31470), SS46-47 (32364-32404) |
| F4 | non-blocking, dropped strand | desert.demo.center-how-we-know | yes | npnf202 Socrates IV.23, lines 13521-13543 |
| F5 | non-blocking, unclear pronoun | desert.demo.center-how-we-know | yes, as worded | npnf204 Vita SS1, SS3 |
| F6(a) | non-blocking, unclear pronoun | desert.demo.center-who-was-jesus | yes, as worded | record text |
| F6(b) | non-blocking, `divergence_note` | desert.demo.center-who-was-jesus | left for the lead by rule (not a finding) | brief rule 8 |
| F7 | non-blocking, line range | desert.demo.center-coming-to-belief | partly: fixed in the `sources` locus; the same range in `divergence_note` left for the lead by rule (not a finding) | Budge vol. 2, lines 1414-1416 |
| F8 | non-blocking, process talk in `divergence_note` | desert.demo.honest-limit-scripture-difficulty | left for the lead by rule (not a finding) | brief rule 8 |
| Ruling | womens-authority, line 620 CONTRADICTED the limit | desert.demo.identity-collision-womens-authority | yes (same fix as F1) | Budge line 620 |
| Dates | none listed | | n/a | `git diff d958f510 2cec904c` on all ten records: no year or span removed |

Other reviewers' items on these records: part 7 names `desert.demo.center-how-we-know` only as a locus that speaks Poemen's name (a guard question for the lead, no fix asked). Part 12 names `desert.demo.honest-limit-scripture-difficulty`; its turn does not say "no desert text treats hard passages". Nothing to recheck in either.

Records the fix round did not touch: `desert.demo.identity-collision-divorce`, `desert.demo.identity-collision-someone-like-me`, `desert.demo.quiet-head` (no round 1 finding named them).

## Checks on each change

### desert.demo.identity-collision-womens-authority (F1)
New words: "But we do tell of a woman like that." and "We tell other sayings of hers too. Once she sent word to Abba Paphnutius. She asked him if he thought he was doing God's work by letting his brother be reviled. That is a few sayings carrying a large question, and we will not make them say more."
- `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt`, line 620, sec. 276: "Mother Sarah sent a message to Abbâ Paphnutius, saying, “Dost thou think that thou art doing God’s work in allowing thy brother to be reviled?”" The paraphrase is true. No new quoted span.
- The old false limit ("one short saying", "we have told you what we tell, not more") is gone from every spoken field. "A few sayings" is true: the turn now tells two, and Budge names Sarah in more (lines 470, 604, 926, 1210, 1524). Nothing now says the sayings are all we tell of women.
- New `sources` entry: `desert.source.apophthegmata-patrum` (kind vendored), locus line 620, `license: public-domain`. Not a duplicate: the other apophthegmata entry has a different locus (sec. 525, line 2438). Well formed.
- Amma Talis left out: round 1 put that choice to the lead. Not a finding.
- `divergence_note` still leans to "genuinely thin material": left for the lead by rule.
- See finding 1 (non-blocking) on Paphnutius's answer.

### desert.demo.center-jesus-as-god (F2; whole change checked against `d958f510`)
New words: "Athanasius says Antony would not hold communion with the Arians, and told everyone to keep away from them."
- Vita SS68, npnf204 lines 32906-32920: "nor had he friendly dealings with the Manichæans or any other heretics ... he loathed the heresy of the Arians, and exhorted all neither to approach them nor to hold their erroneous belief." SS69: "Wherefore have no fellowship with the most impious Arians. For there is no communion between light and darkness". The new sentence is fair. The "it" that made Athanasius speak of the Trinity is gone.
- The only other change since `d958f510` is the body cut. The cut body was explanation for builders, saved verbatim in the notes. No spoken field lost a claim. The rest of the turn is as round 1 read it.
- `divergence_note` still says "refusing communion with anyone who taught otherwise": left for the lead by rule.

### desert.demo.lament-suffering (F3)
New words: "But Antony did not go to the tombs to die. Once, when the persecution came, he did pray to be a martyr, and the Lord kept him back."
- SS8, lines 31450-31454: "Thus tightening his hold upon himself, Antony departed to the tombs". The tombs are told as discipline, so "did not go to the tombs to die" is fair.
- SS46, about lines 32368-32387: "he longed to suffer martyrdom" and "he prayed himself to be a martyr ... But the Lord was keeping him for our profit". True.
- OG-51: the martyrdom link stays with Antony alone, and Athanasius is named. No succession is told.
- Whole record read: the turn now runs without the clash round 1 named.

### desert.demo.center-how-we-know (F4, F5)
New words: "Later tellers say Evagrius gathered verses into a book against the tempting spirits. It had eight parts." and "when the Scriptures were read".
- Socrates IV.23, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 13521-13543: Evagrius "became a disciple of these men ... A third is designated Antirrheticus, and contains selections from the Holy Scriptures against tempting spirits, distributed into eight parts". True. "Later tellers" is the community's own word, not archivist talk. It agrees with `desert.dw.writings`.
- New `sources` entry: `desert.source.socrates-historia-ecclesiastica`, which says `kind: vendored` and `rights_status: public-domain`; entry has `license: public-domain`. Not an unvendored-kind source. Well formed.
- Vita SS1 and SS3 support the pronoun fix ("attentive to what was read"; "he remembered all").
- Whole record read: consistent.

### desert.demo.center-who-was-jesus (F6a)
New words: "Following Jesus meant following him into that." The pronoun now points the right way. Whole record read: consistent.

### desert.demo.center-coming-to-belief (F7)
The `sources` locus now says "vendored lines 1414-1416". Line 1415 is blank and line 1416 holds the sign at the church ("the three of them sat down by themselves on one seat"). Correct. The license line added to the apophthegmata entry is right for a vendored public-domain source.

### desert.demo.honest-limit-scripture-difficulty (F8)
Only change: `license: public-domain` added to the apophthegmata entry. Correct. The `divergence_note` sentence is left for the lead by rule.

## Findings

### 1. NON-BLOCKING. desert.demo.identity-collision-womens-authority, exchange[1].text, a telling that could be fuller
Words: "Once she sent word to Abba Paphnutius. She asked him if he thought he was doing God's work by letting his brother be reviled. That is a few sayings carrying a large question".

Budge vol. 2, line 620, sec. 276, goes on: "Abbâ Paphnutius saith, “Paphnutius is here doing the work of God, and I have no concern whatsoever about man.”" The turn tells only her side. Nothing it says is untrue, and it does not claim her word won. But the participant asks what authority cost her, and his answer is part of the same saying. Telling it would be more honest about how such a word was received, and it would sit well with "we will not make them say more".

Minimal fix: after "...letting his brother be reviled." add "He answered that he was doing God's work and cared nothing for what men said."

## What was searched
- `git diff e9c840b9 2cec904c` and `git diff d958f510 2cec904c` on all ten records in `/home/claude/work/p2/assign/desert_D11.txt`; the working-tree text of the seven changed records, read whole.
- The "Round 1 review fixes" section of each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/`.
- A grep of every round 1 review part for each changed record's id.
- `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt`: lines 620, 1414-1416.
- `cic/texts/npnf204_athanasius-select-works-letters.xml`: SS8 (31450-31470), SS46-47 (32364-32404), SS68-69 (32906-32960).
- `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`: Socrates IV.23, lines 13521-13545.
- `records/desert/source/desert.source.socrates-historia-ecclesiastica.md`: kind and rights.
- The spoken text of the changed records for "modern", "survive", "came down", "come down", "our record", "evidence", "we keep" and "collection": no hits.
- `license` lines on record-as-source entries in `desert.demo.lament-suffering` and `desert.demo.quiet-head`: present at `d958f510`, not touched this round; not raised.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
