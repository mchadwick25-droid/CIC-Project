# lpc full-read fix pass: independent review, round 2 (targeted recheck), part 7

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-lpc`, HEAD `6e31db8d`. Round 1 saw `81991cc6`. Base of the pass `ff184f9a`.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 2 non-blocking findings. All 4 round 1 blocking findings are fixed. All 8 dates are back.

## Status of every round 1 item

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking), Inquisition reading | compel-coercion-development | yes | npnf104 line 10741; line 565 ("New York, June, 1887"); lexicon entry lpc.term.compel-them-to-come-in lines 46-48 (names both questions). See finding 1 below on who wrote the preface. |
| Finding 2 (blocking), false limit on the Donatist side | compel-coercion-development | yes | PL 11 Gesta, lines 129600-129603 and 129671-129674 ("episcopi veritatis catliolicae, quye persecutionem palitur, non qu;e fa- cit"; OCR) |
| Finding 3 (blocking), Pontius dating | cyprian-death-genre | yes, in claim and concedes | Harnack 1913, lines 367-381 |
| Finding 4 (blocking), Chapman's position | de-unitate-recensions | yes, in held_against[0] and [1] | von Soden 1904, lines 1856-1863, 7060-7066, 11318-11321 |
| Finding 5, Felicissimus | de-unitate-recensions | yes | Monceaux tome 2, lines 14227-14228 and 16913-16917 |
| Finding 6, sermons of the silent century | latin-pastoral (world_core) | yes, in horizon, thinness, cautions 2, thin_topics | Morin 1930, lines 32679-32681, 56031-56034, 58971-58975 |
| Finding 7, day of Augustine's death | latin-pastoral (world_core) | yes | Prosper (Mommsen 1892), lines 54201-54208 |
| Finding 8, Carthage next to Rome | latin-pastoral (world_core) | declined; outcome sound | The only support is the NPNF Prolegomena (npnf101 lines 3509-3512), a modern editor. The horizon is an emic field, so he may not be voiced there. The removed "largest Latin Christian city" stays out, which is true to the texts. |
| Finding 9, Berber | latin-pastoral (world_core) | yes, thin_topics note only | Monceaux tome 1, line 2595, "dévotions puniques et berbères"; keywords now agree |
| Finding 10, Proceedings 31 | grace-pelagius-characterization | yes | npnf105 lines 9990-10000 and 10671-10676 |
| Finding 11, span between the two bishops | font-twice-answered / world_core | yes, by the date restorations | world_core line 172 "Nearly a century and a half later"; demonstration now agrees |
| Ruling, chapter 5 (De Unitate) | de-unitate-recensions | yes, in use_note.means, claim, held_against[2], concedes, the de-unitate source locus; one locus left (finding 2 below) | ANF V lines 42263-42278; von Soden line 7061 "im 4. Kapitel" |
| Ruling, chapter 5, world_core caution 7 | latin-pastoral (world_core) | yes | as above |
| Date 1, "a century and a half apart" | font-twice-answered | yes | ff184f9a wording |
| Date 2, "Nearly a century and a half lay between the two answers." | font-twice-answered | yes | ff184f9a wording |
| Date 3, "earlier in his own episcopate" (claim) | compel-coercion-development | yes | ff184f9a claim lines 50-51 |
| Date 4, "early in Augustine's episcopate" (concedes) | compel-coercion-development | yes | ff184f9a line 73 |
| Date 5, "around 251" (concedes) | de-unitate-recensions | yes | ff184f9a line 64 |
| Date 6, "four to five years" (held_against[2]) | de-unitate-recensions | yes | ff184f9a line 59 |
| Date 7, "early in his time as bishop" (cautions 4) | latin-pastoral (world_core) | yes | ff184f9a line 228 |
| Date 8, "28 August 430" (horizon) | latin-pastoral (world_core) | yes, now with Prosper named as the source of the day | ff184f9a line 75; Prosper lines 54201-54208 |

No restored date contradicts another restored date or a vendored ancient text. Prosper gives the year by consuls ("Theodosio XIII et Valentiniano III", with the editor's margin "a. 430") and the day ("moritur V. kl. Sept."), which matches 28 August 430.

## New sentences and loci checked

- compel, held_against[1]: "At the conference of 411 the Donatist bishops also called their own church the one that suffers persecution and does not inflict it (Gesta of the Conference of Carthage)." True to PL 11 lines 129600-129603: "Januarianus et caeteri episcopi veritatis catliolicae, quye persecutionem palitur, non qu;e fa- cit" (OCR for "catholicae, quae persecutionem patitur, non quae facit"). The new source entry for lpc.source.lancel-actes-de-la-conference-de-carthage-411 has the right lines and paraphrases them fairly. That source record's body still says it is "Not currently licensed for a specific claim beyond the Conference's own ordinary, undisputed date". Round 1 already put this use to the project lead (its item 3), so it is not raised here.
- compel, held_against[3] and concedes end: see finding 1. Naming the editors is allowed here, because the record is etic.
- cyprian-death-genre, claim and concedes: "Harnack, in 1913, dated the account to within a year of the death, and called that the common view." Harnack lines 371-381: "sie kann aber auch schwerlich später als ein Jahr nach dem Martyrium Cyprians niedergeschrieben sein ... das Jahr 259 als Jahr der Abfassung feststellt (dies ist auch die herrschende Ansicht)." Fair. Etic record, so naming Harnack is allowed. New locus lines exist and match.
- de-unitate, held_against[0] and [1]: von Soden line 1857-1862, "Cyprian änderte in dem (mit «fp. 54) nach Rom gesandten Exemplar ... den Text des 4. Kapitels so, daß er eine Spitze gegen Novatian erhielt ... hat Chapman ... m. E. ausreichend l»egründet. Auch Harnack ist ihm beigetreten". Every part of the two new sentences is in the passage. Etic record. New von Soden and Monceaux loci have the right lines (Monceaux's Felicissimus words are at 16913-16917, inside the cited 16912-16917).
- de-unitate, claim, reworded for chapter 4 and for the reading gate: same position as before, plainer, and now says chapter 4 only. Nothing added.
- grace, held_against[2]: "At the time he judged in Pelagius's favor (On the Proceedings of Pelagius 31). Later, reading Pelagius's books, he judged the reverse (On the Grace of Christ I.3)." npnf105 lines 9997-9998, "it is quite evident that he really means the grace which is preached in the Church of Christ"; line 10671, "is proved, notwithstanding, to hold, in the books which he has published on the freedom of the will ... no other sentiments than those which he seemingly condemned." The extended locus matches.
- world_core, horizon and the three short forms: "One sermon in our collections, perhaps more, has been restored by modern editors to Optatus of Milevis, a bishop of those years." Morin 1930 line 56031-56034, "Optato Milevitano ep. restitutum ex vetere codice Floriacense ... Optati revera eum esse paullo post demonstravit D. Bernardus Capelle"; lines 58971-58975, a fourth-century African Easter sermon, "De Optato haud sine quadam verisimilitudine cogitavit editor." Supported. The emic field speaks of "modern editors" without naming one, so the rule against voicing a named scholar in an emic field is kept. The new Morin locus calls the first sermon "the Christmas sermon"; line 56030 heads it "in natale domini", so that is fair, though the Fleury title at line 32674 is "IN NAT : INFANTORUM".
- world_core, horizon: "He died in the city on 28 August 430, while the siege went on. The chronicler Prosper gives that day." Prosper is an ancient teller, so naming him in an emic field is not the modern-scholar case. Locus lines exist and match.
- world_core, thin_topics note: "Punic and Berber" matches Monceaux tome 1 line 2595 and the entry's own keywords.

Each changed record was read whole after the fixes. No field now says the opposite of another field. The three unchanged records (lpc.demo.compel-three-phase, lpc.demo.who-is-jesus-to-us, lpc.craft.datus-voice) and lpc.demo.road-back-examined are untouched between 81991cc6 and 6e31db8d. The restored "earlier in his own episcopate" agrees with compel-three-phase.

## Findings

### 1. NON-BLOCKING. lpc.contested.compel-coercion-development, held_against[3]: the preface is the translator's, not the editors'

Record: "Nineteenth-century editors read this warrant as an ancestor of later persecution. The preface to the 1887 English edition of his anti-Donatist writings says his principles of coercion found their natural development in the intolerance of the Papacy and the horrors of the Inquisition."

Source: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 557 (the Editor's Preface): "The literary introduction of Dr. Hartranft, in connection with the translator's historical preface, will place the reader in the situation of the controversy". The Preface at lines 10701-10741 is that historical preface. Line 555 names the translator: "These were well translated by the Rev. J. R. King, of Oxford". Line 10741 has the quoted words: "yet found their natural development in the despotic intolerance of the Papacy, and the horrors of the Inquisition."

Why: the second sentence is exact. The first sentence calls the readers "editors". The words are in the translator's preface, printed in an edited volume. Schaff, the volume's editor, makes a like charge in npnf101 (Prolegomena, lines 2444-2450), so "editors" is not false. It is only loose. The same item's locus sits under the lpc.source.augustine-answer-to-petilian entry; that is the same vendored volume, so it is acceptable.

Fix: "Nineteenth-century English scholars read this warrant as an ancestor of later persecution. The translator's preface in the 1887 English edition of his anti-Donatist writings says his principles of coercion found their natural development in the intolerance of the Papacy and the horrors of the Inquisition."

### 2. NON-BLOCKING. lpc.contested.de-unitate-recensions, sources, Chapman locus: "De Unitate 4-5" is left

Record (line 34): "the 1902-03 study of the two forms of De Unitate 4-5, named in this world's own Registry; unvendored and not read by this build".

Source: cic/texts/vonsoden_cyprianische-briefsammlung-deu_1904.txt, lines 1858-1859: "den Text des 4. Kapitels so, daß er eine Spitze gegen Novatian erhielt" (of Chapman's thesis); lines 7060-7062: "die berühmte Interpolation oder richtiger Korrektur im 4. Kapitel ... wie Chapman ausführlich gezeigt hat".

Why: the fixer changed "4-5" to chapter 4 everywhere else in the record, and left this locus because the study is unread. But the record now cites von Soden on what Chapman's study treats, and von Soden says chapter 4. The locus is not voiced, so nothing spoken is wrong. It is the last place the record says 4-5.

Fix: "the 1902-03 study of the two forms of De Unitate 4, named in this world's own Registry; unvendored and not read by this build".

## What was searched

- `git diff 81991cc6 6e31db8d` (word diff) for the six changed records in this set; `git diff --name-only` for the whole world, to confirm the four other records in this set were not touched.
- `git show ff184f9a:` for the compel, de-unitate and world_core records, to check each restored date's base words.
- Each record's "Round 1 review fixes" section in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/lpc/.
- npnf104: lines 537-565 (Editor's Preface and date), 10695-10745 (the anti-Donatist Preface), grep for "Inquisition" and "1887".
- PL 11 Gesta: lines 129596-129606 and 129668-129676.
- records/lpc/source/lpc.source.lancel-actes-de-la-conference-de-carthage-411.md whole; kind lines of the Harnack, von Soden, Monceaux tome 2 source records.
- records/lpc/term/lpc.term.compel-them-to-come-in.md, lines 40-52.
- Harnack 1913, lines 362-384.
- von Soden 1904, lines 1852-1864, 7055-7068, 11314-11323.
- Monceaux tome 2, lines 14225-14233 and 16904-16918; tome 1, lines 2592-2597.
- npnf105, lines 9988-10014 and 10668-10677.
- Morin 1930, lines 32674-32683, 56022-56036, 58962-58977.
- Prosper (Mommsen 1892), lines 54199-54209.
- grep for "4-5", "chapters 4", "Chapters 4", "unitate" and "century" in the de-unitate and world_core records.
- Not rechecked: the round 1 items left for the project lead (the 411 Gesta use, Morin 1917 and PL 38 records, the dates rule, the 1,798 count, the Delehaye entry).


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix or in closer words (commit e6c9df51); each record's notes file has a section "Round 2 recheck fixes". Parts 2 and 9 held one blocking finding each, so the round 2 fixes across all nine parts went to one round 3 recheck, the last the three-round cap allows: `lpc_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
