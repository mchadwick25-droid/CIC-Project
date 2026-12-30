# Review of the don full-read fix pass, round 1, part 15

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-don`, HEAD `3fa0df13`, base `bf700a7e`. Diffs read with `git diff bf700a7e 3fa0df13 -- <path>`. Each record was read whole in the working tree, with its notes file.

VERDICT: REVISE. 8 blocking findings, 5 non-blocking findings, 0 dates to restore, 8 changed records, 0 unchanged records.

| Record | Sentences changed (spoken and locus) | Result |
|---|---|---|
| don.story.macrobius-letter-isaac-maximianus | text 4, absent_detail 2, locus 1 | REVISE (findings 1, 2, 3) |
| don.story.macrobius-letter | text 3, telling 3, absent_detail 1, divergence_note 2, locus 1 | REVISE (findings 2, 3); changes themselves correct |
| don.story.passio-donati-sermon | text 3, modern_contrast 1, locus 1 | REVISE (finding 4) |
| don.story.passio-marculi | text 3, telling 2, absent_detail 1, locus 1 | PASS |
| don.story.tyconius-condemnation | text 4, telling 2, modern_contrast 2, sources 2 | REVISE (findings 5, 6, 7, 8) |
| don.demo.bagai-unresolved | turn 2 rewritten, turn 4 two edits, sources 2 | PASS WITH NON-BLOCKING (finding 9) |
| don.demo.baptism-threshold | turn 2 two edits, turn 4 two edits | PASS WITH NON-BLOCKING (finding 10) |
| don.demo.born-again | turn 2 two edits | PASS |

All changed records: body removed; `use_note.status` set to provisional where a `use_note` exists (the three demonstrations have none); no confidence mark raised; `use_note.means` one sentence; `not_for` at most four lines; no new quoted span of 8 or more words; no new citation of an unvendored source record; no horizon-gate word ("survives", "our record", a year after 439) added in an emic spoken field. License lines on the four new entries match other don entries for the same source (public-domain). No duplicate entry, no entry missing `source_id` or `locus`.

## Findings

### 1. BLOCKING. don.story.macrobius-letter-isaac-maximianus, `text`, Maximianus sunk alive is lost

Words now: "Isaac had seen his own end before it came, in a dream that Macrobius tells. ... The Roman proconsul, wanting neither of them venerated as relics afterward, ordered both bodies thrown into the sea, weighted down with jars filled with sand."

The fixer rightly moved the dream from Maximianus to Isaac, but in doing so cut the old words "Maximianus, still living". Nothing in the record now says Maximianus was alive, and "both bodies" reads as two dead men. The letter says the opposite: cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 1742-1744: "vivum pariter cum defuncto, marinis fluctibus mergi, ne quasi permitteret eos dignitatem martyrum venerari"; line 1764: "Maximianum ... superstes est modice tempore reservatus". OG-32 pins "Maximianus was sunk alive". The twin record `don.story.macrobius-letter` keeps it ("Maximianus, who by the letter's account was not yet dead"). This is an over-shrinking that leaves the record misleading.

Fix: "The Roman proconsul, wanting neither of them venerated as relics afterward, ordered both men thrown into the sea. Isaac was dead, and Maximianus was still alive. They were weighted down with jars filled with sand."

### 2. BLOCKING. don.story.macrobius-letter-isaac-maximianus and don.story.macrobius-letter, `text`; don.story.macrobius-letter, `telling`: "The night before"

Words (both `text` fields and the `telling`): "The night before, at a shared meal, the wine in his cup seemed to take the shape of a crown".

Passage, lines 1463-1467: "quod illi dignatus est Dominus ante diem passionis ostendere. Nam fuerat ei pridie cum quibusdam fratribus in domo laudabilis viri de sobrietate Christiana convivium". "Pridie" is "the day before". The letter gives no hour, so "night" is an unsupported specific. Not changed in this pass, but it is matter 3 of the brief, and both records in this set tell it the same wrong way. The fixer's notes call it checked (lines 1465-1474); the lines do not say night.

Fix: "The day before, at a shared meal, ..." in both `text` fields and in the `telling` (one word in the recorded telling).

### 3. BLOCKING. Both Macrobius records: Macrobius called our bishop

Words: `text` of both records: "Macrobius, a bishop of ours, wrote to the people of Carthage"; `telling` of `don.story.macrobius-letter`: "Our bishop Macrobius told the story in a letter to the people of Carthage"; `tellable_as` of both: "A bishop named Macrobius writes" / "A bishop writes".

The letter never calls him a bishop. Its closing line calls him a martyr: lines 1930-1931: "Explicit epistola beatissimi martyris Macrobi ad plebem Karthaginis". The office comes from the editor's note, lines 1496-1497: "Hujus auctor Macrobius Donatista et suorum in urbe Roma occultus Episcopus, de quo Gennadius", and Gennadius has no source record in this world. Optatus II.4 (cic/texts/optatus_against-the-donatists.txt, lines 845-859) names a Macrobius who was our bishop at Rome, but no in-scope text says he is the man who wrote this letter. Voicing the editor's identification as our own word is the fault the brief names. (The `narrative_tier_justification` of both records also says Macrobius "identifies his own office (bishop)"; that build field is for the lead.) Not changed in this pass; matter 3.

Fix: `text`: "Macrobius, one of ours, wrote to the people of Carthage". `telling`: "Our Macrobius told the story in a letter to the people of Carthage." `tellable_as`: "A man named Macrobius writes" / "Macrobius writes".

### 4. BLOCKING. don.story.passio-donati-sermon, `sources[0].locus`, chapter VII range

Words: "the tribune's sword pricking Honoratus's throat without going in (ch. VII, lines 524-530)".

Line 524 is "dabantur.", the last word of chapter VI (lines 521-524: "armantur fustibus dexterae ... fustibus truci- dabantur"). Chapter VII begins at line 526: "VII. Quamquam Honoratum sanctissimi Scilibensis episcopi jugulum tribuni gladius etsi non penetravit, tamen compunxit". Line 530 is blank. The range begins in the chapter before.

Fix: "(ch. VII, lines 526-529)".

The changed `text` sentences in this record are correct: ch. V, lines 456-459 ("pauca nos de multo consulto decerpere, et ea breviter ac verecunde proferre") supports "tells only a little of it, briefly and with restraint"; ch. VII, lines 526-528 supports "though it did not go in"; ch. I, lines 247-248 ("in honorem martyrum et aedificationem credentium anniversaria solemnitate leguntur") supports "to honor the martyrs and to build up those who believe"; lines 290-298 ("incautos ... decipi"; "fideles commemorando corroborantur") support the new `modern_contrast`. "such accounts" is fair: ch. I speaks of written acts of persecutions read at the yearly feast, and argues this one belongs with them.

### 5. BLOCKING. don.story.tyconius-condemnation, `text`, Augustine's inference voiced as our flat statement

Words: "Augustine says Tyconius himself did not see where this led. The Christians of Africa belonged to that church spread across the whole earth, connected not by anything peculiar to Africa but by communion with that same body everywhere. If that was true, ..."

The fixer was right that Tyconius did not draw this conclusion (matter 2). Contra ep. Parm. I.1, cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 2152, 2174-2178: "non uidit quod consequenter uidendum fuit, illos uidelicet in Africa christianos pertinere ad ecclesiam toto orbe diffusam ... Parmenianus autem ceterique Donatistae uiderunt hoc esse consequens". But the rewrite now states the conclusion as a plain fact in our own voice. It is the consequence Augustine says followed, which our bishop refused. The recorded `telling` puts it as a condition ("If he was right, the Christians of Africa belonged to that church"), so `text` and `telling` now disagree.

Fix: "It followed, Augustine says, that the Christians of Africa belonged to that church spread across the whole earth, joined to it by communion and not by anything peculiar to Africa. If that was true, ..."

### 6. BLOCKING. don.story.tyconius-condemnation, `text` and `telling`, new positive content from a presence-only text

Words: `text`: "that the church was spread across the whole earth, as God had promised, and that no one's sin, however great, could cancel that promise"; `telling`: "that the church was spread across the whole earth, as God had promised."

Passage: Contra ep. Parm. I.1, lines 2139-2148: "uidit ecclesiam dei toto terrarum orbe diffusam, sicut de illa tanto ante ... praedictum est ... nullius hominis quamuis sceleratum et immane peccatum praescribere promissis dei". The words are true to the passage. But the world file holds Contra Parmenianum to presence or dating only, and its source record licenses only the Maximianist conciliar sentences and Parmenian's own position. The fix the contradiction needed was the correction in finding 5. "As God had promised" and the clause on sin are new positive claims resting on Augustine's account of Tyconius, not on Parmenian's position. Rule (b) applies. In the recorded telling the added "as God had promised" also goes past the fewest words needed.

Fix: `text`: "He argued, at length and with abundant scriptural support, that the church was spread across the whole earth." `telling`: "Tyconius argued at length, with strong support from Scripture, that the church was spread across the whole earth." List lines 2139-2148 for the lead as a possible widening.

### 7. BLOCKING. don.story.tyconius-condemnation, `text`, `telling`, `tellable_as`, `use_note.means`: "did not recant"

Words: `text`: "Tyconius did not recant, and did not leave. He kept arguing what he had argued, from inside the party that had told him to stop." `telling`: "Tyconius did not take it back, and he did not leave. He went on arguing from inside the party that had told him to stop." `tellable_as`: "He neither gives in nor leaves." `use_note.means`: "and he neither recanted nor left."

No passage says how Tyconius answered the letter. Contra ep. Parm. I.1 gives only the letter (lines 2183, 2185-2187) and the reported condemnation (line 2184: "postea uero etiam concilio eorum perhibent esse damnatum"). The record's own `absent_detail` says "Nothing tells of Tyconius's own answer to the rebuke", which the text now contradicts. "Did not leave" is supported: line 2131 "sed tamen Donatistam"; De Doctrina III.30.42 (cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml, lines 53020-53023): "although a Donatist himself ... he was unwilling to give them up altogether". Matter 2 of the brief names "he did not recant" as a fault. Not changed in this pass; the fixer called it fair.

Fix: `text`: "We cannot tell you what Tyconius answered. He did not leave us." `telling`: "We cannot say what Tyconius answered, but he did not leave." `tellable_as`: "He does not leave." `use_note.means`: "and he did not leave."

### 8. BLOCKING. don.story.tyconius-condemnation, `text`, ranking in our voice

Words: "Tyconius made an argument from Scripture too well supported to simply dismiss, and it undid him from the inside."

The judgment on the strength of his case is Augustine's (lines 2149-2152: "multis et magnis et manifestis sanctarum scripturarum testimoniis oppilaret"), and here it is voiced as our own. OG-31 bars "argued well" and matter 2 bars ranking. Not changed in this pass.

Fix: "Tyconius made an argument from Scripture that his own bishop would not let stand, and it undid him from the inside."

### 9. NON-BLOCKING. don.demo.bagai-unresolved, turn 2, a claim from Letter 51 voiced as our own

Words: "It did not ordain them again. It did not wash again the people they had washed while they were cut off."

Passage: Augustine, Letter 51.4-5, cic/texts/npnf101_augustine-confessions-letters.xml, lines 29553-29585 ("in the case of none of them has the rite of baptism been repeated") and 29616 ("you restored some of them without re-ordination, and accepted their baptism as valid"). The passage is inside the source record's scope (its body licenses exactly this reception). The sentence is voiced as our own word, not as our opponent's. It agrees with the old turn 4 ("without washing them again and without a new ordination"), so nothing is wrong. Could be stronger: "Augustine pressed us that we did not wash again the people they had washed while they were cut off, and we did not."  The entry is needed for this sentence. The Answer to Petilian entry (I.1.2, line 15368, "What we look for is the conscience of the giver to cleanse that of the recipient") carries Petilian's own words and supports "what counts in baptism is the conscience of the one who gives it"; "so a washing from a condemned hand was no washing" is fair synthesis with On Baptism I.5 (in scope).

### 10. NON-BLOCKING. don.demo.baptism-threshold, turns 2 and 4, "remembered"

Words: "It was remembered." and "The whole body that kept it remembered it, and not one man's memory alone."

The fixer held "It was dated" because no passage says a baptism was dated or recorded. No passage says it was remembered either; the claim is of the same kind and stayed. It is not misleading, so it is non-blocking. Fix if wanted: drop "It was remembered." and write "That is what we can show you" after the sentence on the washing. Consistency: `don.demo.born-again` keeps "It happened once, on a day you could name". That is a weaker claim (a day that could be named, not a dated record) and can stand.

### 11. NON-BLOCKING. don.story.passio-donati-sermon, `text`, purpose of the Advocata bishop

Words: "A bishop arriving from Advocata to see what was happening was killed".

Ch. XII, lines 621-623, says only "memoratus episcopus ex Advocatensi oppido Carthaginem hospes adveniens". "To see what was happening" is a purpose the sermon does not give. Not changed in this pass. Fix: "A bishop arriving at Carthage as a guest from Advocata was killed".

### 12. NON-BLOCKING. don.story.macrobius-letter, `absent_detail`, last clause

Words: "and the letter does not report what either man said in his own words at the end."

The changed part ("The dream was Isaac's own, seen alone at night", line 1752: "sic in nocte sibi soli conspexit") is correct. The kept clause is close to the line: the letter reports Isaac's cry in direct speech (lines 1640-1642) and says one saying of his still stands, his prophecy against the world (lines 1759-1761: "Hoc solum plane de dictis ejus ... quod mundo prophetavit interitum"). "At the end" keeps it true for the hour of death, but a hearer may miss that. Fix if wanted: "and the letter gives no words of either man at the hour of his death."

### 13. NON-BLOCKING. don.story.tyconius-condemnation, `telling`, "strong support"

Words: "with strong support from Scripture". Augustine's "multis et magnis et manifestis ... testimoniis" (lines 2149-2152) is the source of the weight. "Strong" is a light ranking; `text` says "abundant", which counts rather than ranks. Leave the recorded telling unless finding 6's fix is applied; then "with much support from Scripture" would match `text`.

## Checks that passed (changed sentences)

- Macrobius, both records: Isaac cried out from among the brothers, then was handed over and flogged (lines 1546-1548 "remoto illo ... in hunc contorsit"; 1586-1588 "Laniabatur Isaac ... virgis"; 1636-1649 "inter fraternos populos ... proclamabat: Traditores ... venite, salvate vestram unitatis insaniam ... alterum tradiderunt"). The dream is Isaac's (lines 1628-1630 "ne in aliquo visionis ejus revelatio falleretur"; 1654-1656; 1691-1692; 1752-1765). "Whole" removed rightly (lines 1858-1864 say only "optata membra ... tradidit"). The variant "satisfy your madness of cruelty" is the Corbie reading (lines 1641-1642). The name as a sign: line 1586 "nomen scilicet victimae". All locus lines checked; each range starts in the right passage.
- `don.story.macrobius-letter` `telling` edits are the fewest words that fix the faults: "among the brothers watching ... He was handed over and flogged in his turn", "Isaac, Macrobius writes, had dreamed beforehand", "came up" for "came up whole". `divergence_note` edits ("Isaac's combat vision", "to the traditores") are true to the passage.
- Passio Marculi: "beaten with clubs" (lines 945-946 "dura fustium poena laniabat"; 1003-1005 "ad columnas singulas vincti ... acerbis fustium ictibus caederentur"); "the fort of Novapetra, beside a steep cliff" (lines 990, 1010-1011 "ad castellum Novae-Petrae, quod ardui montis praecipitio ei nomine et vicinitate conjunctum est"). New `absent_detail`: Augustine, Answer to Petilian II.20.46 (npnf104 line 16209: "whether they threw themselves down a precipice ... or whether they were thrown down"), and Optatus III.6 (line 2066: "Marculus and Donatus are said to have been slain ... As if no one at all ought ever to be killed in punishment"). Both source records are in the record already and in scope. Telling edits are minimal.
- Tyconius `modern_contrast`: De Doctrina III.30.42, lines 53019-53033 ("these rules ... afford considerable assistance in penetrating the secrets of the sacred writings"). The new entry `don.source.augustine-de-doctrina-christiana-iii` is inside its scope (Tyconius's influence on Augustine); the sentence is voiced as a bishop on the other side, not as our own word; the entry is needed for it. "Augustine himself marks it as less certain" and "He did not go over to the other side" stand (lines 2184, 2131). The new Contra ep. Parm. locus lines 2126-2152 and 2174-2187 begin at I.1 and end at its close.
- Bagai: "a man named Maximian" in place of "a deacon"; "Those harsh words, and the exception to the rule they defend" in place of the rankings. Letter 51 locus lines 29490-29522 (section 2) and 29553-29617 (sections 4-5) are right.
- Baptism-threshold: "Those who came to us" for "Everyone who came to us" removes a universal.
- Born-again: "a boy could be among us unbaptized" (ch. XI, lines 612-616); the cut sentence on the state's mind had no passage.

## Dates to restore

None. No AD year or span was removed or changed in this set. "In 393" and "the next year" (bagai), "twelfth of March" (passio-donati-sermon), "some twenty years later" (tyconius telling) and every `use_note.years` stand as they were.

## Rulings on the fixers' unsettled items

- don.story.passio-donati-sermon, "A bishop arriving from Advocata" (Mabillon reads Honoratus, Monceaux a second bishop): FAIR. Ch. XII, line 621, "memoratus episcopus ex Advocatensi oppido", does not name him, and "A bishop" takes neither side. (See finding 11 for the purpose clause.)
- don.story.tyconius-condemnation, `not_for` "a claim that the Donatists ever took him back": FAIR as a guard. It states no fact; nothing in the vendored files says he was taken back.
- All "Dates" items in the notes of these eight records: policy; left as they are, under "For the project lead".
- don.story.macrobius-letter-isaac-maximianus as a draft duplicate (OG-33): policy, for the lead.
- don.demo.bagai-unresolved, On Baptism II.12.17 as a possible widening: policy, for the lead.

## Second read of unchanged records

The unchanged list for part 15 (`don_R15_unchanged.txt`) is empty. No record was second-read.

## Matters several records tell (those this set touches)

- Matter 2, Tyconius. The condemnation is only reported (line 2184 "perhibent"); the record keeps the hedge. Parmenian's warning (lines 2185-2187 "ammonens ne facere auderet") lies in Contra Parmenianum, which the world holds to presence or dating; the story was built on it before this pass, so only the new additions are faulted (finding 6). Tyconius did not draw the conclusion that Africans belong to the worldwide church; Parmenian and the others did (lines 2152, 2174-2178). "Never received back" is gone; "did not recant" and the ranking remain (findings 7, 8).
- Matter 3, Macrobius. The dream is Isaac's; the crown in the cup is Maximianus's (lines 1437-1438, 1465-1474); the cup was the day before, not the night before (finding 2); Isaac died in prison (lines 1626-1628); Maximianus was sunk alive (lines 1742-1743, finding 1); Isaac cried out before his flogging. The letter does not call Macrobius a bishop; only the editor's note does (finding 3).
- Matter 8, Maximianists. "And ordain again" was never our rule in an in-scope text; Letter 51.4 is Augustine's argument that if baptism needed renewing so did ordination. "310" rests on Letter 51.2 (line 29520). "Bagai" in in-scope ancient words stands only in Contra ep. Parm. III (Petschenig line 7647, "Bagaiensi concilio"), whose source record licenses the Maximianist conciliar sentences as Augustine quotes them but notes those passages unread; elsewhere it is NPNF editors' notes (npnf104 lines 10909, 15507). "Deacon": Letter 185 ch. 4.17 (npnf104 line 19493, "a certain deacon named Maximianus") and Gesta cum Emerito 9 (Petschenig line 72501, "Maximianus quidam diaconus fuit Carthaginiensis") say it, but the Letter 185 source records license only the coercion defense and Gesta cum Emerito has no source record. The fixer's removal stands.
- Matter 11, the Passio Donati sermon. Hands stretched out, eyes closed, no kneeling (lines 521-522, 532-533): kept. "Read aloud every year" and "we keep the day" (ch. IX, lines 541-542) now stand side by side, both true.
- Matter 16, Marculus. Clubs (fustes), not whips. Novapetra is in the Passio itself (lines 990, 1010: "castellum Novae-Petrae"), so the view that it rests only on editors' notes is wrong; "the fort of Novapetra beside a steep cliff" is right.

## For the project lead

- Possible widenings, not used: Contra ep. Parm. I.1, lines 2139-2148 (Tyconius's argument on God's promise and sin), for `don.story.tyconius-condemnation`; Letter 185 ch. 4.17 and Gesta cum Emerito 9 for Maximian "the deacon"; On Baptism II.12.17 (fixer's note) for the Donatist defense of the reception.
- Contra ep. Parm. I.1 already carries this whole story, though the world file holds the text to presence or dating. Whether Parmenian's letter and the reported condemnation count as "Parmenian's own position" (the source record's licence) is yours to rule.
- The Passio Donati date: "the fourth of the Ides of March, in the sermon's own reckoning" rests on the heading and Mabillon's admonitio (lines 124, 229), not on the sermon's own words; Mabillon says the title is foreign to the sermon (lines 216-217). Dates rule: left.
- Build fields now out of step with corrected text: both Macrobius `narrative_tier_justification` fields say Macrobius names his office as bishop; the tyconius `divergence_note` says "no account from our own side survives".
- Draft duplicate `don.story.macrobius-letter-isaac-maximianus` (OG-33): retirement is yours.
- Two new context citations in this set (Letter 51 in bagai-unresolved; De Doctrina III in tyconius-condemnation): both inside scope and both needed; the gate count is the build thread's.

## For the build thread: same fault elsewhere

- `don.figure.marculus` `dates.display`: "killed at a cliff called Novapetra" (fixer's note; the Passio says a fort beside a cliff).
- `don.dw.washed-for-the-first-time`: "an enacted, dated, public act"; "the state understood perfectly well that it was our plainest refusal of the peace it wanted"; "the young" for the one catechumen (fixers' notes).
- "did not recant" or "neither recanted": `don.dw.what-we-argued-among-ourselves`, `don.dw.room-for-dissent`, `don.dw.what-we-never-settled` (grep hits; not read in full).
- "the night before" also in `don.gravity.martyr-cult-identity` and `don.dw.who-jesus-was-among-us` (grep hits; not read in full).
- "Macrobius, our bishop": `don.figure.macrobius` names.

## What was searched

- Monumenta Vetera (cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt): lines 100-130, 200-360, 440-545, 600-630 (Passio Donati); 935-1015 (Passio Marculi); 1395-1945 (Macrobius's letter); grep for "Idus".
- Petschenig (cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt): lines 2118-2192; grep "diacon" with "Maximian"; work headings before line 84000.
- npnf104: lines 15366-15369, 15513, 16205-16212, 19493; grep "Bagai", "deacon".
- npnf101: Letter 51, lines 29485-29620.
- npnf102: De Doctrina III.30.42, lines 53010-53036.
- Optatus: II.4 lines 840-862; III.6 lines 2062-2068.
- Source records: passio-isaac-et-maximiani, passio-donati-sermon, passio-marculi, augustine-contra-epistulam-parmeniani, augustine-de-doctrina-christiana-iii, augustine-letter-51-to-crispinus, augustine-answer-to-petilian, both Correction of the Donatists records; license lines of every don entry for the four newly cited sources.
- records/don grep: "night before", "Macrobius" with "bishop", "recant".

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
