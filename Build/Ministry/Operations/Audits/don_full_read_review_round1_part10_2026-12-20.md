# Don full-read review, round 1, part 10 (2026-12-20)

Reviewer: independent Opus review, round 1

Range read: `git diff bf700a7e 3fa0df13`, working tree at HEAD `3fa0df13`. Changed set: `don_R10_changed.txt` (6 records). Unchanged set: `don_R10_unchanged.txt` (2 records, both second-read).

VERDICT: REVISE. Blocking 4. Non-blocking 4. Dates to restore 0. Rulings 4.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| don.force.oscillating-imperial-policy | 1 (description) and 1 locus | Passes |
| don.force.sustained-purity-and-rebaptism | 4 (description) and 1 locus | Passes |
| don.force.sustained-purity-rebaptism-practice | 4 (description) and 1 locus | Passes; 1 non-blocking |
| don.force.transmission-caecilianist-victory | 4 (description), 1 manifestation, 1 locus, 1 new entry | 1 blocking (ruling on an unsettled sentence) |
| don.force.transmission-hostile-manuscript-tradition | 4 (description), 1 locus, 1 new entry | 1 blocking |
| don.force.transmission-through-hostile-hands | 4 (description), 1 locus, 1 new entry | 2 blocking; 1 non-blocking |

Front matter on all six: no confidence mark moved; no `status`, `relations`, `canon_cells` or `retrieval` change; bodies now empty (0 lines after the closing marker in each); force records carry no `use_note`. Licenses: the new `don.source.acta-saturnini-abitinian-martyrs` entries carry `public-domain`, as do `don.dw.the-books-they-came-for` and `don.term.persecutio`; the new `don.source.augustine-de-doctrina-christiana-iii` entry carries `public-domain`, as do its 4 other don entries. No duplicate entries; no entry lacks `source_id` or `locus`. No new or changed locus gives line numbers.

## Findings

### 1. BLOCKING. don.force.transmission-hostile-manuscript-tradition, `description`
Words: "Yet some of this world's writers did say why they wrote. The teller of the Abitinian martyrs' acts says they were written down so that they would not fade as the ages passed. He bids readers who would tell holy communion from profane to read them."
Passage: the Latin is right. `cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt`, lines 1268-1272: "ut Ecclesiam catholicam teneat, sanctamque communionem ἃ profana discernat, acta martyrum legat, qui necessorio in. arehivo memori conscripta sunt, ne sæeulis transeuntibus obsolesce-".
Why: the sentence makes the teller one of "this world's writers". The source record it newly cites says the opposite is open. `records/don/source/don.source.acta-saturnini-abitinian-martyrs.md`, `attribution_status`: "whether the surviving text is a Donatist or a Catholic transmission is not settled. Step0_Movement_Scope_Confirmation.md SS3 B2 directs that it be treated as contested, not as a clean witness for either party." Its `evidentiary_weight` is `contested` and `verification_state` is `named-not-rechecked`. This is a misattribution against the source record.
Minimal fix: "Yet the acts of the Abitinian martyrs do say why they were written, though their teller may not have been of this world. They were written down so that they would not fade as the ages passed. Readers who would tell holy communion from profane are bidden to read them."

### 2. BLOCKING. don.force.transmission-through-hostile-hands, `description`
Words: the same three sentences as finding 1 ("Yet some of this world's writers did say why they wrote. The teller of the Abitinian martyrs' acts says ...").
Passage and why: as finding 1. This record is `register: emic`, so here the voice claims the contested teller as its own writer.
Minimal fix: "Yet the acts of the Abitinian martyrs do say why they were written, though we cannot be sure their teller was one of us. They were written down so that they would not fade as the ages passed. Readers who would tell holy communion from profane are bidden to read them."

### 3. BLOCKING. don.force.transmission-through-hostile-hands, `description` (changed sentence)
Words: "How this world lived with this condition is hard to recover from the sources that survive."
Why: the record is `register: emic` and `description` is a spoken field for forces (`engine/m1/spoken_fields.py`, lines 145-148). The changed sentence states a limit in archivist words ("sources" not followed by "of"; "survive"). The world file keeps OG-65 and OG-73: no archivist talk; a limit is said in the community's own words. The old sentence carried the same words, but the fixer rewrote this sentence and the brief makes such wording in a changed sentence a finding.
Minimal fix: "How we lived with this is hard for you to see now."

### 4. BLOCKING. don.force.transmission-caecilianist-victory, `description` (ruling on the fixer's unsettled item)
Words: "In the end, the Caecilianist party won the contest for the institution. That victory decided what got copied."
Why: the first sentence stands (Boyd, `cic/texts/boyd_ecclesiastical-edicts-theodosian-code_1905.txt`, lines 6790-6816: the 411 decision "in favor of the Catho-lics", the laws of 414 and 415). The second adds a causal link no vendored text states. The nearest passage, Answer to Petilian II ch. 1 (`cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`, line 15763), says Petilian's letter "was afterwards found and copied by our brethren, and sent to us with the view that we should answer it". That shows who copied, not that the victory decided it. The fixer kept it only to match the record's `name`, which may not be changed. A Stretch (added causal link).
Minimal fix: "Its people copied nearly all the writings that came down from the quarrel." (This matches the twin records' own kept sentence: "Nearly all the texts that survive from this world passed through Catholic hands.") The `name` goes to the project lead.

### 5. NON-BLOCKING. don.force.transmission-through-hostile-hands, `description`
Words: "Together they are a rare and valuable kind of evidence."
Why: the ranking fix is right, but the rewritten emic sentence keeps the record-talk word "evidence". Nothing in it is untrue.
Minimal fix: "Together they are rare and of great worth to us."

### 6. NON-BLOCKING. don.force.sustained-purity-rebaptism-practice, `sources`
Words (new locus clause): "Book I ch. 11 (those whom Felicianus and Praetextatus baptized with Maximianus kept in communion without being baptized again)", added under `don.source.petilian-of-constantina-letters-quoted`.
Passage: lines 15520-15521 of the NPNF 4 file are Augustine's own words, not Petilian's ("For those whom Prætextatus and Felicianus baptized while they were yet in communion with Maximianus are now retained among them ... without being again baptized"). The source record's `work` line ("Petilian's own letters, as quoted and answered inside Augustine's Answer") is wide enough to hold it, so this is not out of scope. But the spoken sentence says "Augustine says", and the twin cites the same passage under `don.source.augustine-answer-to-petilian`. The locus would read truer as "Augustine's answer, Book I ch. 11 (...)".

### 7. NON-BLOCKING (second read). don.figure.augustine, `bridge_line`
Words: "After the Conference went wrong for us, he wrote the defense of using the state against us."
Passage: the sentence is true of Letter 185. But Augustine defended the laws before 411 too: Answer to Petilian II ch. 93 (NPNF 4, lines 17720-17725: "why was it ... that you offered a petition to Julian ... Constantine ordered that the basilicas should be taken from you"), and Letter 51.3 to Crispinus (NPNF 1, `cic/texts/npnf101_augustine-confessions-letters.xml`, lines 29536-29545: "you harshly persecuted the Maximianists by the help of judges"). The sentence does not deny this, but a hearer could take it to mean his defense began only after 411.
Minimal fix: "He had long defended the laws against us. After the Conference went wrong for us, he wrote his fullest defense of using the state against us."

### 8. NON-BLOCKING (second read). don.force.vandal-capture-of-carthage, `sources`
Words (locus): "the Roman-imperial, Catholic-aligned adjudicating power whose removal in 439 closes this window", cited to `don.source.optatus-against-the-donatists`.
Why: Optatus (c. 366 to 385) can carry the adjudicating power, but nothing about its removal. The one in-world vendored text that ties the end of the conflict to the Vandals is Boyd, lines 6813-6816: "The conflict continued until the invasion of Africa by the Vandals." Boyd is not cited here. The spoken sentences are true; only the citation trail is thin. Note that Boyd's next sentence ("obliterated the rivalry of Donatist and Catholic") is outrun by Gregory's letters of the 590s, which the record rightly follows.

## Dates to restore
None. No AD year or span was removed or changed in this set. In `don.force.oscillating-imperial-policy`, "in 313" became "in 313 and the years just after"; that widens a stretch fix and keeps the year.

## Rulings on the fixers' unsettled items
1. don.force.oscillating-imperial-policy: "With the Edict of Unity in 405 the laws pressed us again". SUPPORTED. Boyd, lines 6768-6772: "In 405 Honorius ... also declared the Donatists to be heretics, confiscated their places of assembly". The name "Edict of Unity" is the source record's own `work` line ("the 405 Edict of Unity"); its text, CTh 16.11.2 ("Edictum, quod de unitate", line 91406 of the Mommsen file), lies past the world file's "only 16.5.52 is read". The wording can stand on Boyd; the widening goes to the project lead.
2. don.force.transmission-caecilianist-victory: "That victory decided what got copied." STRETCH (added causal link). See finding 4.
3. don.force.transmission-through-hostile-hands: the emic record speaks from outside ("this world", "survives", "reaches us"). Policy, for the project lead; the one changed limit sentence is finding 3.
4. don.figure.augustine: Gesta chapters 265, 267 and 272 in the PL 11 locus. Not a spoken sentence. I could not check it either (OCR too broken to find the chapter numbers).
Dates items (oscillating, both purity twins, Vandal 429 and 439): left under the dates rule. No ruling.
Divergence notes (oscillating, hostile-manuscript, hostile-hands): build fields; listed below.

## Second read of unchanged records
The unchanged list holds two records; I read both whole.
- don.force.vandal-capture-of-carthage. Each `description` sentence read. "That capture removed the Roman power that had judged between the two churches and sided with our rivals": fair on Boyd 6790-6816. "Our whole refusal of the emperor's standing in the church was defined against that power": fair (Optatus III.3, line 1904, Donatus's question). "No writing of ours that we hold tells what it meant to our people": a true limit in the community's words; I grepped the world's Monumenta Vetera files, Optatus, NPNF 1 and 4, Tyconius and Gregory for "Vandal" and found it only in editors' and Boyd's prose. The `manifestations` "590s" and "Byzantine" are not a spoken field for forces. Finding 8 only.
- don.figure.augustine. `bridge_line` three sentences read; `names` read. "He quoted more of our own arguments than anyone else did": fair (Petilian's letters clause by clause in Answer to Petilian I to III against Optatus's fewer quotations of Parmenian). Finding 7 only. The On Baptism locus ("seven books ... at its most direct") runs past the world file's limit (Book I chs. 1 and 5); not spoken; listed for the lead.

## Consistency and matters several records tell
- Item 1 (appeals to imperial power). Opened Optatus: I.22 to 25 (lines 263-287: the petition of "Lucianus, Dignus, Nasutius, Capito, Fidentius"; "Yet Donatus thought well to appeal"); Appendix V (lines 7133-7137: "How often have they been crushed already by myself in a reply, which, by their most shameless approaches to me, they have deservedly brought upon themselves"); III.3 (line 1825: "Donatus of Carthage had appealed to the Emperor"). Answer to Petilian II ch. 93 (Julian). The passages bear out more than three turns. The fixer's "in 313 and the years just after, in 361 and in the 390s" is true. Appendix V lies inside `don.source.optatus-appendix-of-documents` ("Constantine's letters"). Records outside this set still say "three times" (below).
- Item 8 (Maximianists). Answer to Petilian I ch. 11 (lines 15520-15521) and III ch. 40 (line 18855: "why was it received by you in those whom they baptized as though it were the baptism of Christ?") bear out the two purity twins' new sentences, voiced as Augustine's report. The twins now agree with each other word for word.
- Item 2 (Tyconius). The caecilianist-victory manifestation ("whose rules Augustine set out and weighed in De doctrina christiana III") adds no ranking and stays inside the De Doctrina III scope (NPNF 2, lines 53015-53016: "Chapter 30. The Rules of Tichonius the Donatist Examined"). Etic record; the emic gate does not apply.
- Item 17 (Acts of Saturninus, contested). Two of my records now voice the acts' teller as this world's writer: findings 1 and 2. The caecilianist-victory change ("Nor, in those years, did they say ...") stays true however the acts are assigned.
- Twins: hostile-manuscript and hostile-hands read the same on every corrected point; both purity twins read the same.
- The emic purity record's "To come to us from the other side was to be washed again" sits two paragraphs before Augustine's report that some were not. "The other side" reads as the rival church, and the Maximianists were our own schism, so I do not count it a contradiction.

## For the project lead
- The `name` of don.force.transmission-caecilianist-victory ("the Caecilianist Party's Own Institutional Victory Determines What Survives") carries the causal thesis of finding 4.
- Possible widening: CTh 16.11.2 (Mommsen file line 91406) as the 405 edict's own text; the source record's work line already names it.
- Possible widening: the acts of Saturninus as one of "the small remainder" that came down on their own (named by the caecilianist-victory fixer); this waits on how the contested source is to be voiced.
- don.force.transmission-through-hostile-hands is emic but written from outside; whether to read it as an etic twin.
- Divergence notes now at odds with corrected fields: hostile-hands ("does not show its own actors reflecting on this condition at all", against Answer to Petilian III ch. 40); hostile-manuscript and hostile-hands ("central evidentiary problem"); oscillating ("no Donatist chronicle ... survives", consistent).
- don.figure.augustine: the On Baptism locus speaks of seven books; the world file limits On Baptism to Book I chs. 1 and 5.

## For the build thread: same fault elsewhere
- "three times" (appeals): `don.witness.refusal-and-recourse` (lines 58, 65, 68), `don.witness.one-formation-aim` (line 65), `don.contested.refusal-of-imperial-legitimacy` (line 53), `don.contested.refusal-against-recourse` (line 39), `don.craft.fidelis-voice` (line 50).
- `don.force.maximianist-fracture` line 70: "It bent the purity doctrine but did not break" (the purity twins dropped "came through without breaking" as contradicted).
- `don.force.martyr-cult-commemoration` divergence_note line 17 (martyr texts outside the "manuscript channel"); build field.

## What was searched
- Diffs of all six changed records, bf700a7e to 3fa0df13; each record read whole in the working tree; each notes file read.
- `cic/texts/optatus_against-the-donatists.txt`: lines 263-287, 1825, 1954-1956, 7120-7140 and the appendix headings.
- `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`: lines 15368, 15520-15521, 15568, 15760-15764, 15777, 15788, 17720-17725, 18855-18864.
- `cic/texts/npnf101_augustine-confessions-letters.xml`: lines 29536-29545.
- `cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml`: lines 53012-53022.
- `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`: lines 815-832 (Mabillon's note on the codices).
- `cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt`: lines 1262-1274, 1330-1337.
- `cic/texts/boyd_ecclesiastical-edicts-theodosian-code_1905.txt`: lines 6766-6816.
- Source records: optatus-appendix-of-documents, optatus-against-the-donatists, codex-theodosianus-book-16, boyd, augustine-answer-to-petilian, augustine-answer-to-letters-of-petilian, petilian-of-constantina-letters-quoted, passio-marculi, passio-isaac-et-maximiani, augustine-de-doctrina-christiana-iii, acta-saturnini-abitinian-martyrs.
- `engine/m1/spoken_fields.py` lines 140-155 (force spoken fields: `name`, `description`).
- Greps over `records/don` for "three times", "manuscript", "without breaking", "did not break", "central evidentiary", "single most valuable", and for license values of the new entries.
- Not checked: the Gesta chapter numbers in the don.figure.augustine PL 11 locus (OCR too broken).

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
