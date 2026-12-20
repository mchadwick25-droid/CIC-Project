# Independent review, round 1, part 14: don full read (base bf700a7e, head 3fa0df13)

Reviewer: independent Opus review, round 1

VERDICT: REVISE. 7 changed records reviewed, 1 unchanged record second-read. 5 blocking findings, 7 non-blocking findings. Dates to restore: 0.

| Record | Sentences changed (notes' count) | Result |
|---|---|---|
| don.story.acta-purgationis-felicis | 6 | REVISE (finding 1) |
| don.story.bagai-reconciliation | 5 | PASS WITH NON-BLOCKING (finding 6) |
| don.story.conference-of-carthage-411 | 6 | PASS |
| don.story.council-of-cirta | 6 | PASS WITH NON-BLOCKING (findings 7, 8) |
| don.story.gesta-apud-zenophilum | 11 | REVISE (findings 2, 3; non-blocking 9) |
| don.story.lucilla-affair | 6 | REVISE (finding 4; non-blocking 10) |
| don.story.lucilla-consecration-dispute | 8 | PASS |

Unchanged record second-read: don.figure.tyconius (the only one in this part). REVISE (finding 5; non-blocking 11, 12).

## Findings

### Blocking

1. don.story.acta-purgationis-felicis, `text`, first sentence (new wording): "Our case against Caecilian turns, at its root, on a single accusation: that Felix, ...". The rewrite narrowed "the whole schism" but kept the universal "a single accusation". A vendored text with a source record in this world (don.source.acta-saturnini-abitinian-martyrs) carries a second charge from our side against Caecilian himself: cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt, lines 2144-2148, "idoneum sceleris sui ministrum diaconum suum elegit Caecilianum; idemque lora et flagra cum armatis ante fores carceris posuit, ut ab ingressu atque aditu cunctos qui victum potumque in carcerem martyribus afferebant ... propulsaret" (OCR normalized; the editor's note at lines 2155-2160 calls these "calumnias ... in Mensurium ... et diaconum ejus Caecilianum"). Optatus I.19 (optatus_against-the-donatists.txt line 217) supports the consecrator charge as the one raised at that hour, not "a single accusation" for our whole case. That source record is marked contested, but rule (a) applies to a contradicted universal. Minimal fix: "At the root of our case against Caecilian lay an accusation: that Felix, ...".

2. don.story.gesta-apud-zenophilum, `absent_detail` (new sentence): "His own words come only secondhand, from a witness who heard him speak in the basilica." False limit. The municipal Acts of 303, read aloud in this same hearing at Nundinarius's request (optatus_against-the-donatists.txt, Appendix II, lines 6016-6020: "Let the Acts be read ... the notary read aloud"), give Silvanus's own words as a subdeacon: lines 6062-6064, "'Silvanus and Carosus said: "All that was here we have thrown out."'"; lines 6080-6082, "'Silvanus said: "Nothing has been left behind. This is all----what we have thrown out."'". Victor confirms he was then a subdeacon (text field, "Sub-deacon, said Victor"). Minimal fix: "In this hearing his words are heard only from the older acts read aloud and from a witness who heard him speak in the basilica."

3. don.story.gesta-apud-zenophilum, `absent_detail` (kept sentence in a changed field): "Nor is there any account from our own side of what the money was for, ...". The record's own `text` gives the charge of our deacon Nundinarius, addressed to bishops of his own communion, saying what the money was for: Appendix II, line 6198, "the four hundred pieces of money, that were given by the noble woman Lucilla, for the sake of which you conspired together that Majorinus might be made Bishop". The same fixer counted this charge as "an account from inside our own side" when softening don.story.lucilla-affair (notes, change 5), so the two records now disagree. Minimal fix: "We tell little, in our own words, of what the seniors thought they were doing with the money, or what Lucilla believed she was paying for." The third `not_for` line ("a claim that anyone can show a Donatist account of what the money was for") needs the same softening, for example "a claim about what the seniors or Lucilla meant the money for".

4. don.story.lucilla-affair, `telling` (recorded audio), paragraph 4: OLD "At a crowded meeting in the basilica, Caecilian demanded that his accusers state their charge." NEW "From a crowded meeting ...". The old sentence was true: Optatus I.19, line 213, "Not one of them went to the Basilica, where all the people of Carthage had assembled with Caecilian. Then Caecilian demanded ...". Caecilian made his demand at that assembly; the old words never placed the accusers in the room. A recorded telling changes only where a sentence is wrong. Fix: restore "At a crowded meeting in the basilica". (The same change in `text` and in don.story.lucilla-consecration-dispute `text` is harmless and may stand.)

5. don.figure.tyconius (unchanged), `bridge_line`: "and he was told to stop. He would not." "He would not" is a refusal the passage does not give, and the brief bars "he did not recant". Contra epistulam Parmeniani I.1 (augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 2183-2187) gives only a sequence: "Parmenianus quidem primo eum per epistulam uelut corrigendum putauit; postea uero etiam concilio eorum perhibent esse damnatum ... ammonens ne facere auderet". Augustine's Letter 93.43-44 (npnf101_augustine-confessions-letters.xml, lines 39046-39062; outside the correspondence source's read letters, so it cannot carry a sentence but does bear on a contradiction) says Parmenian "silences him" and "effectually warned [him] not to write such things". Minimal fix: delete "He would not." The line then reads: "He argued that the church was spread through the whole earth, and he was told to stop. He is reported to have been condemned by his own side, but he never went over to the other side."

### Non-blocking

6. don.story.bagai-reconciliation, `absent_detail`, first sentence: "We tell of the Bagai council only through the decree that Augustine quotes." The record itself tells the 310 bishops and the reception, which come from Augustine's own narration, not from the decree (npnf104 lines 15505-15521; Contra ep. Parm. I.4.8, Petschenig lines 2556-2600, "trecentorum et decem"). Read literally the line understates what the voice tells. Fix: "Of our own words from the Bagai council, we can give you only the decree that Augustine quotes."

7. don.story.council-of-cirta, `absent_detail`: "Those minutes give the words that were spoken. They do not tell what the men who said "reserved to the Lord" meant by it". The quoted span is Optatus's report (I.14, line 183, "a case of this kind ought to be reserved to the Lord"), not the minutes, which give "They have God, to whom they must render their account" (Appendix XI, line 7320). Set right after "Those minutes", the quote reads as the minutes' words. "give the words that were spoken" also vouches for an opponents' text more than needed. Fix: "Those minutes set down what was said there. They do not tell what the three bishops meant when they left the case to God, or what the assembly thought it was doing when it sat down."

8. don.story.council-of-cirta, `sources[0].locus` (new): "... Purpurius turns on him, all sit down". Appendix XI ends with "You know and God knows. Sit down." and "Thanks be to God" (lines 7324-7328); the sitting down is in Optatus I.14 (line 183), already cited in the second entry. Fix: "... Secundus bids them sit".

9. don.story.gesta-apud-zenophilum, `text`, first sentence (new): "a formal inquiry was opened into what had caused the split among Christians." Zenophilus does ask Victor this (Appendix II, line 5972), and the `telling` now says just that ("asked what had caused the split among Christians"), which is exact. But the hearing's own heading frames it as the proceeding "by which it becomes clear that Silvanus ... was a Betrayer" (line 5944), and the questioning turns on that. Fix for `text`: "In 320 the consular official Zenophilus opened a formal hearing by asking what had caused the split among Christians."

10. don.story.lucilla-affair, `telling`, paragraph 1: "She kept the bone of a martyr with her, and she kissed it before she took the cup at communion." The `text` was hedged to "was said to kiss" (Optatus I.16, line 199, "It was said that she kissed a bone"), but the recorded telling still states it as fact. The fixer rightly left the telling alone; the gap is for the project lead (see below).

11. don.figure.tyconius, `bridge_line`: "The one theologian among us whose own book we have entire." A ranking that holds on what I searched (no other Donatist book stands whole in the vendored files; Petilian's and Parmenian's letters stand only in Augustine's quotation), so not wrong. It could be softer: "A theologian among us whose own book we can give you entire."

12. don.figure.tyconius, `sources[2].locus`: "the later Catholic reception of the seven Rules". The De Doctrina III source record is scoped to Tyconius's influence on Augustine only. Fix: "Augustine's own use of the seven Rules".

## Dates to restore

None. No AD year or span was removed or changed in this part's diffs. Years left in place and listed by the fixers: 314/315 (acta), 393 and 394 (bagai), 411 (conference), 305 to 307 (Cirta, world decision), 320 (gesta), 311 to 312 and "about fifty years later" (Lucilla records), and the Tyconius `names` and `dates.display` years.

## Rulings on the fixers' unsettled items

- acta-purgationis-felicis, dates (314/315): policy, under the dates rule; for the project lead.
- acta-purgationis-felicis, `divergence_note` "is preserved inside Optatus's own appendix": build field; for the project lead.
- bagai-reconciliation, "In 393", "in 394", "the next year": dates rule; for the project lead.
- bagai-reconciliation, "Cebarsussi" in `text` and `telling`: not contradicted. Inside this world's scope it stands only in the NPNF editor's endnote (npnf104 line 10836); Augustine's own Contra Cresconium has it ("apud Cebarsussi", Petschenig line 55754) but that work is presence-only. Ruling: unsupported within scope, true by an out-of-scope primary text. Leave; for the project lead with matter 8 below.
- bagai-reconciliation, On Baptism locus "II.11.16" outside the Book I scope: existing entry; for the project lead.
- conference-of-carthage-411, counts 279 and 286: fair as hedged. 279 rests on the volume's editorial summary (pl11 file line 134382, "Donatistae vero ducenti septuaginta novem convenissent", and line 73364); 286 agrees with the acts' tally of 266 subscribed plus 20 not yet subscribed (line 124991, "ducenti sexaginta sex, exceptis his ... qui dicunt necdum subscripsisse"). "by one count" stands. Whether the 279 were names on the mandate rather than bishops seated is not settled by what I read; leave.
- conference-of-carthage-411, `divergence_note` still says the verdict "is NOT part of what was read": build field; the sentence is printed at pl11 lines 130444-130545 ("Caeciliani innocentia", "Donatistarum conventicula ... prohibere contendant"). For the project lead.
- conference-of-carthage-411, Monceaux tome 6 entry ("the two principal Donatist voices"): existing entry past the chapter-headings scope; for the project lead.
- council-of-cirta, dates: world decision (date stays disputed). No change.
- gesta-apud-zenophilum, dates (320): dates rule; for the project lead.
- gesta-apud-zenophilum, "Nor is there any account from our own side of what the money was for": contradicted; see blocking finding 3.
- gesta-apud-zenophilum, `retrieval.retrieve_when` "two independent sources": retrieval is not edited; for the project lead.
- lucilla-affair, dates and `divergence_note` "No account ... by anyone on our own side survives": for the project lead (the note is now at odds with the softened `absent_detail`).
- lucilla-consecration-dispute, dates and the waived unvendored entry: leave; for the project lead.
- figure.tyconius, `dates.display` "never suppressed": I found no vendored passage for it; `dates` is the lead's field. For the project lead.

## Second read of unchanged records

The part has one unchanged record, don.figure.tyconius; I read every sentence of `bridge_line` (the spoken field) against Contra ep. Parm. I.1 (Petschenig lines 2120-2215) and checked the loci.
- "He argued that the church was spread through the whole earth": supported, line 2139, "uidit ecclesiam dei toto terrarum orbe diffusam", and lines 2185-2186, "quod ecclesiam praedicaret toto orbe diffusam".
- "he was told to stop": fair, line 2187, "ammonens ne facere auderet".
- "He would not.": blocking finding 5.
- "He is reported to have been condemned by his own side": supported and hedged, line 2184, "perhibent esse damnatum".
- "he never went over to the other side": fair. Augustine still calls him "sed tamen Donatistam" (line 2130), and Letter 93.44 says he "was an adherent of the party of Donatus".
- Scope: Parmenian's rebuke is "Parmenian's own position", which the Contra ep. Parm. source record's body licenses, while the world file calls that work presence-only. The existing sentence is not changed by this pass; listed for the project lead.
- The record body is a build note, not spoken; not reviewed sentence by sentence.

## Consistency and the matters several records tell

- Matter 2 (Tyconius): the passage bears out the warning and the reported condemnation, nothing more. Augustine says Tyconius did NOT draw the conclusion that the Africans belong to the worldwide church: Petschenig lines 2152-2154 (continuing at the top of the next page), "non uidit quod consequenter uidendum fuit, illos uidelicet in Africa christianos pertinere ad ecclesiam toto orbe diffusam". No record in this part says he did. "He would not" (finding 5) goes past the passage.
- Matter 4 (silver or money): Appendix II, line 6198, "four hundred pieces of money"; editor's note 40 (line 6942), "de quadringentis follibus". Every record in this part now says "money". The Mensurius treasury "gold and silver" in the Lucilla records is a different matter (Optatus I.17) and is right.
- Matter 5 (411 counts): see the ruling above. The 411 record's `use_note.means` now matches OG-32.
- Matter 7 (Cirta): borne out that it is not told only through Optatus. Augustine's Letter 43 (in scope) tells it (npnf101 lines 27617, 27666, 27700, 27825), and the printed minutes in Appendix XI are, by the editor's own note, his translation of Augustine's Contra Cresconium III.27 (Optatus file line 7234). The Cirta record's new `divergence_note` is true to this.
- Matter 8 (Maximianists): the Bagai record does not claim reordination was ever our rule ("Neither was baptized again or ordained again" speaks of the two men). "310 bishops" stands in Contra ep. Parm. I.4.8 (in the source's license for the Maximianists' conciliar sentences) and in the NPNF endnotes. Maximian "the deacon" stands only in editors' endnotes (npnf104 line 10836, npnf106 line 12468); I found no in-scope primary text calling him a deacon. "Cebarsussi" as ruled above. These are unchanged sentences; for the project lead.
- Matter 14 (Silvanus, Purpurius): both of Purpurius's letters say the charge is true (line 6204, "I know that the things which were written in the bill of accusation ... are true"; and the letter to the clergy, "What is contained in the bill of accusation is true"). The gesta telling ("In the same letter he said he knew the charges were true") is right. Silvanus handed over a silver casket and candlestick (line 6070); the codex was brought by Catullinus (line 6090). No record in this part says Silvanus handed over scriptures.
- Gesta against Lucilla-affair: the two records now treat Nundinarius's charge differently (finding 3).
- Acta against lucilla-consecration-dispute: the latter now says "From the start, though, Caecilian's foes also said that the man who made him bishop had given up the scriptures", which fits finding 1's fix better than the acta's "single accusation".
- Lucilla-affair `text` against its own `telling` on the kissed bone (finding 10).
- Context-row citation in this part: don.story.lucilla-consecration-dispute's new entry for the Donatist correspondence (Letter 43.17-18). The passage is inside scope (Letter 43 is one of the two read letters; npnf101 lines 28058-28080, "bribed ... by the money of Lucilla", "urged on by a woman's spite"). The sentence resting on it is voiced as our opponents' ("Augustine later says much the same. Both wrote against us."). The entry is needed, since the sentence names Augustine.
- New `sources` entries: acta-purgationis-felicis adds Optatus I.19 and I.27 (license public-domain, as the 25 other don entries for that source); lucilla-consecration-dispute adds the correspondence (license public-domain, as the other don entries). No duplicate entries, none missing `source_id` or `locus`. No new or changed locus in this part gives line numbers.
- Front matter: no confidence mark raised; `use_note.status` is provisional in all seven; bodies are empty in all seven (lucilla-consecration-dispute's build line was cut); each `means` is one sentence; no `not_for` exceeds four lines. No record-talk word, "modern" or post-439 year was added to an emic spoken field ("modern" stands only in `modern_contrast`).

## For the project lead

- Whether Appendix XI of the vendored Optatus (the Cirta minutes, which the editor translated from Augustine's Contra Cresconium III.27) may carry sentences under the Optatus appendix source record, when Contra Cresconium itself is presence-only here.
- Whether Contra ep. Parm. I.1 (Parmenian's rebuke of Tyconius) is inside scope: the source record's body licenses "Parmenian's own position", the world file calls the work presence-only.
- Build fields now at odds with corrected spoken fields: conference-of-carthage-411 `divergence_note` ("The verdict is NOT part of what was read") and `retrieval.prefer_instead`; gesta-apud-zenophilum `retrieval.retrieve_when` ("two independent sources"); lucilla-affair `divergence_note` ("No account ... survives"); bagai-reconciliation `divergence_note` ("no account of the affair from our own side survives"); lucilla-consecration-dispute `retrieval.prefer_instead` ("the same treasury grievance", while the Zenophilus hearing turns on Silvanus as betrayer).
- Recorded telling of don.story.lucilla-affair states Lucilla's kissing of the bone as fact where Optatus says "It was said" (finding 10). Whether a hedge there counts as a correction under the telling rule is yours.
- Possible widenings the fixers listed and I confirmed exist: Contra Cresconium III.80 and Breviculus III on our side's answer to the Felix inquiry; Letter 88.4; Contra ep. Parm. I.4.9 and II.3.7 on why the Maximianist bishops were received ("pro pace"); Letter 93.43-44 on Tyconius.
- Maximian "the deacon" and "Cebarsussi" rest on editors' notes inside this world's scope (matter 8).

## For the build thread: same fault elsewhere

- The fixers' notes name no record outside this part with the same fault. From finding 3: any record that says no account from our own side tells what Lucilla's money was for should be read against Appendix II line 6198.

## What was searched

- Diffs of all seven changed records (git diff bf700a7e 3fa0df13) and each notes file.
- cic/texts/optatus_against-the-donatists.txt: Book I chs. XIV-XXVII (lines 180-300), Appendix I (lines 5590-5790), Appendix II (lines 5929-6440, notes 6936-7008), Appendix XI (lines 7225-7330).
- cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt: grep for Caecilian in all spellings; the Acta Saturnini passage at lines 2140-2160; Optatus I.19 Latin at lines 230-250.
- cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml: On Baptism I.1.2 and I.5.7 (lines 10830-10912), Answer to Petilian I.10.11-I.11.12 (lines 15503-15522); grep for "deacon" near Maximian and for Cebarsussi/Cabarsussi across cic/texts.
- cic/texts/npnf101_augustine-confessions-letters.xml: Letter 43.17-18 (lines 28055-28082), Cirta mentions in Letter 43; Letter 93.43-44 (lines 39040-39070).
- cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt: lines 124018-124030, 130305-130312, 130440-130545; grep for 279, 286, 266 and their Latin forms (lines 73364, 124991, 134382).
- cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt: Contra ep. Parm. I.1 (lines 2120-2215).
- Source records: optatus-against-the-donatists, optatus-appendix-of-documents, acta-saturnini-abitinian-martyrs, augustine-donatist-correspondence, migne-pl11-collatio-carthaginiensis, gesta-collationis-carthaginiensis(-411), augustine-contra-epistulam-parmeniani, tyconius-liber-regularum, augustine-de-doctrina-christiana-iii; license values for the two sources given new entries.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
