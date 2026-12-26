# Recheck of the don full-read fix pass, round 2, part 15

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-don`, HEAD `5e6a07e4`. Fix round read with `git diff 3fa0df13 5e6a07e4`; dates checked with `git diff bf700a7e 5e6a07e4`. Each of the eight records was read whole at HEAD, with its notes section "Round 1 review fixes".

VERDICT: REVISE. 1 blocking finding, 4 non-blocking findings. Round 1: 13 findings checked (13 fixed or rightly declined), 0 faulty rulings, 0 dates to restore. Other reviewers' items on these records: 8 checked, all fixed.

## Round 1 items and how they stand

| # | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| R1-1 | macrobius-letter-isaac-maximianus | Maximianus sunk alive lost (`text`) | yes | pl8 lines 1741-1744 "vivum pariter cum defuncto, marinis fluctibus mergi"; 1763-1765 "Maximianum ... superstes est modice tempore reservatus" |
| R1-2 | both Macrobius records | "The night before" (`text`, `telling`) | yes, in all three fields | pl8 lines 1464-1465 "ante diem passionis ... pridie" |
| R1-3 | both Macrobius records | Macrobius called our bishop (`text`, `telling`, `tellable_as`; also `modern_contrast` of the draft twin) | yes, in every spoken field | pl8 lines 1930-1931 "epistola beatissimi martyris Macrobi"; 1496-1497 (editors' note only) |
| R1-4 | passio-donati-sermon | ch. VII range 524-530 | yes, now 526-529 | pl8 lines 526-529 "Quamquam Honoratum ... jugulum tribuni gladius etsi non penetravit, tamen compunxit" |
| R1-5 | tyconius-condemnation | Augustine's inference voiced flat (`text`) | yes | Petschenig lines 2152, 2174-2178 |
| R1-6 | tyconius-condemnation | "as God had promised", sin clause (`text`, `telling`) | yes, both removed | Petschenig lines 2139-2148 |
| R1-7 | tyconius-condemnation | "did not recant" (`text`, `telling`, `tellable_as`, `use_note.means`) | yes, in all four | Petschenig lines 2183-2187; `absent_detail` now agrees |
| R1-8 | tyconius-condemnation | "too well supported" ranking (`text`) | yes | Petschenig lines 2149-2152 |
| R1-9 | bagai-unresolved | Letter 51 claim in our voice (non-blocking) | declined, rightly | npnf101 lines 29567-29569, 29581-29585 |
| R1-10 | baptism-threshold | "remembered" (non-blocking) | yes, both turns | no passage needed; claim removed |
| R1-11 | passio-donati-sermon | Advocata bishop's purpose (non-blocking) | yes | pl8 lines 621-624 "Carthaginem hospes adveniens" |
| R1-12 | macrobius-letter | `absent_detail` last clause (non-blocking) | yes | pl8 lines 1640-1642, 1759-1761 |
| R1-13 | tyconius-condemnation | "strong support" in telling (non-blocking) | yes, dropped | Petschenig lines 2149-2152 |
| Rulings | passio-donati-sermon, tyconius-condemnation and policy items | none found faulty | n/a | round 1 file |
| Dates | all eight | "Dates to restore": none | n/a | `git diff bf700a7e 5e6a07e4`: "In 393", "the next year", "twelfth of March", "some twenty years later" and every `use_note.years` stand |
| Others | parts 1, 3, 11, 12, 16 | "night before", "bishop", "did not recant", "never to preach it again" (`tellable_as`), "neither recanted" | yes | as above |
| Others | part 17 | "condemned him for it" in tyconius-condemnation | not present | record read whole |
| Others | part 13 | Contra ep. Parm. scope for tyconius-condemnation | for the lead | n/a |

## Findings

### 1. BLOCKING. don.story.macrobius-letter-isaac-maximianus and don.story.macrobius-letter, `sources[0].locus`, new range for the crown in the cup

Words (both records, added this round): "the cup and the crown the day before (lines 1463-1467)".

cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt: lines 1463-1467 give the day and the cup: 1465 "Nam fuerat ei pridie cum quibusdam frauibus", 1467 "viviui , qui cum calicem potaturus acciperet". The crown comes after the range: 1468 "non subinde miscuisset, ecce protinus se corona de-", 1469 "scendens intra calicis oras infudit", and its blood and light at 1471-1473 "sic splendido sanguincoque colore diffulgens, ut instar passionis in sanguine et splendore". The range stops before the crown it names.

Fix in both records: "the cup and the crown the day before (lines 1463-1473)".

### 2. NON-BLOCKING. don.demo.bagai-unresolved, turn 4, "a man named Maximian"

Words: "In 393 a man named Maximian was made a rival primate". At `bf700a7e` the turn read "In 393 a deacon named Maximian". FIX_FULL_DON.md matter 8 and this round's brief say "the deacon Maximian" stays wherever it stood before this pass. The first pass removed it and this round did not put it back. Nothing is untrue either way. Fix: "In 393 a deacon named Maximian was made a rival primate".

### 3. NON-BLOCKING. don.story.tyconius-condemnation, `telling`, a sentence that leaves the condition

Words (unchanged this round): "If he was right, the Christians of Africa belonged to that church, and the African churches still in communion with the rest had lost nothing by staying. Those who had left that communion, his own party among them, had broken away from something real."

Petschenig lines 2174-2182 give this as the consequence Augustine says followed, which Parmenian refused. `text` keeps it inside one conditional sentence ("If that was true, ... were the ones who had separated themselves"). In the telling the second sentence stands alone, so a hearer may take it as our own verdict. The flow makes the condition the likely hearing, so this is non-blocking. Fewest words if the build thread chooses to change it: "would then have broken away from something real." Otherwise leave the recorded telling.

### 4. NON-BLOCKING. don.story.tyconius-condemnation, `text` and `telling`, "again"

Words: `text` "warning him not to dare do it again"; `telling` "He warned him never to dare do it again."

Petschenig line 2187: "et ammonens ne facere auderet", "warning him not to dare do it". The letter has no "again" and no "never". Matter 2 gives "warned him not to dare". `tellable_as` and `use_note.means` now say it this way. Fix in `text`: "warning him not to dare do it." Leave the recorded telling, since nothing in it is false enough to require a change.

### 5. NON-BLOCKING (outside the diff). don.story.macrobius-letter-isaac-maximianus, `absent_detail`, "reported speech"

Words: "Isaac's own cry to the traditores is given as reported speech, not as his exact words."

pl8 lines 1640-1642: "proclamabat : Traditores (in Corb. traditoribus), venite , salvate vestram unitatis insaniam ( in Corb. satiate vestra, crudelitatis insaniam)". The letter gives the cry as Isaac's own words, in direct speech. The two copies differ on some words, so "not as his exact words" can stand, but "reported speech" is not how the letter gives it. The twin record says it rightly ("crying, in the letter's words"). Fix: "The letter gives Isaac's cry in his own words, but its copies differ, so we cannot be sure of the exact words."

## Checks that passed (new or changed sentences)

- Macrobius, both records: "Macrobius, one of ours" in `text` and `tellable_as`; "Our Macrobius" in the telling. "The day before" in all three places (line 1465 "pridie"). The draft twin now says "Isaac was dead, and Maximianus was still alive" (lines 1742-1743, 1763-1765). Loci 1741-1744, 1762-1765 and 1930-1931 hold their words. "A man writing" in `modern_contrast` is fine. Matter 3 is told one way in every spoken field: Isaac's dream before his end, Maximianus's sign the day before, Isaac's cry from among the brothers and his flogging after it, his death in prison, both thrown into the sea, the close urging readers to hurry after them (lines 1918-1921 "Tendunt ad vos e celo jam brachia ... Properate").
- Passio Donati: matter 11 is now told rightly. "The sermon we preached", "We preached this sermon for that day, which we keep every twelfth of March" (ch. IX, lines 541-543 "anniversalis dies religiosa devotione ... celebratur"), "The sermon says such accounts are read each year" (ch. I, lines 247-249 "anniversaria solemnitate leguntur"). No sentence says this sermon itself was read each year. Hands stretched out and eyes closed stand (lines 521-523, 532-533). New loci 526-529, 541-543 and 621-624 hold their words. "Witness" in place of "evidence" removes record talk.
- Passio Marculi: "Then our martyr told the brothers of a vision" and the `tellable_as` rest on lines 1084-1086 ("gaudio recentis visionis incensus") and 1105-1112 ("praesentium fratrum fideli sermone patefecit. Videbam, inquit, ... poculum ... coronam ... palmam"). The new locus range 1103-1112 holds them. The telling ("There, the account says, he fasted and was given a vision") was rightly left: it ties the vision to the account, and the Passio itself says it was shown him (lines 1076-1077 "revelatione caelesti ante passionem suam premium fuerit passionis ostensum").
- Tyconius: "We cannot tell you what Tyconius answered. He did not leave us." and the telling's "We cannot say what Tyconius answered, but he did not leave" match matter 2 and the record's `absent_detail`. "It followed, he says," puts the conclusion with Augustine. "Would not let stand" rests on lines 2183-2187. "At length" rests on line 2149 "uehementer copioseque dissereret". No praise or ranking of him stays in our voice. The condemnation stays "reported" (line 2184 "perhibent"). Telling changes are the fewest words needed.
- Bagai: turn 4 "without a new ordination, and the people they had washed were not washed again" agrees with turn 2 and with Letter 51.4 (npnf101 lines 29581-29585 "returned with the same standing as bishops ... without any repetition of their baptism, all those whom they had baptized"). It no longer implies the two would themselves be washed again. "Our party took two of those very men back", not "the council" (matter 8). The decree's "followers of Maximianus" stands on npnf104 line 15512.
- Baptism-threshold: both "remembered" sentences are gone; "That is what we can show you" is in the community's own words.
- Born-again: "one sentence out of a sermon we preached for a day we keep each year" matches matter 11.
- No new spoken sentence uses archivist wording, "modern" outside the allowed fields, or a year after 439. No new `sources` entry; no duplicate entry; every entry has `source_id`, `locus` and a license line.

## For the project lead

- Build fields still out of step: both Macrobius `narrative_tier_justification` fields say Macrobius names his office as bishop; the twin's `divergence_note` says "Macrobius names himself"; the tyconius `divergence_note` says "no account from our own side survives".
- Contra ep. Parm. I.1 carries the whole Tyconius story; whether Parmenian's letter and the reported condemnation count as "Parmenian's own position" is yours to rule. Lines 2139-2148 stay a possible widening.
- Draft duplicate `don.story.macrobius-letter-isaac-maximianus` (OG-33): retirement is yours.
- "The fourth of the Ides of March, in the sermon's own reckoning" rests on the heading and Mabillon (dates rule).

## What was searched

- `git diff 3fa0df13 5e6a07e4` and `git diff bf700a7e 5e6a07e4` for all eight records; each record read whole at HEAD; each notes file's "Round 1 review fixes".
- Round 1 files: part 15 in full; grep of every part for the eight ids (parts 1, 3, 11, 12, 13, 16, 17 hits read).
- cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt: lines 240-250, 450-463, 518-548, 616-630 (Passio Donati); 1060-1115 (Passio Marculi); 1430-1500, 1620-1660, 1738-1768, 1855-1933 (Macrobius).
- Petschenig (augustini_scripta-contra-donatistas): lines 2126-2190.
- npnf101: Letter 51, lines 29563-29590. npnf104: lines 15505-15516.
- Duplicate-entry and license-line count for every record in the set.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
