# don full-read review, round 1, part 16 (demonstration records)

Reviewer: independent Opus review, round 1

VERDICT: REVISE. 3 blocking findings, 7 non-blocking findings, 0 dates to restore, 8 records changed, 0 records left unchanged.

Range reviewed: `git diff bf700a7e 3fa0df13`, working tree at HEAD `3fa0df13`.

| Record | Sentences changed | Result |
|---|---|---|
| don.demo.came-to-believe | 3 spoken, 2 source entries | Pass. One non-blocking locus label (finding 4) |
| don.demo.death-wish | 5 spoken, 3 source entries | Pass. Two non-blocking (findings 5, 6) |
| don.demo.did-the-empire-change-you | 2 spoken, 2 source entries | Revise. Two blocking (findings 1, 2), two non-blocking (findings 8, 9) |
| don.demo.mostly-legend | 2 spoken, 2 source entries | Pass |
| don.demo.never-settled | 4 spoken, 2 source entries | Pass. Non-blocking (findings 4, 7) |
| don.demo.power-against-dissenters | 4 spoken, 3 source entries | Revise. One blocking (finding 3) |
| don.demo.someone-like-me | 6 spoken, 4 source entries | Pass. Non-blocking locus label (finding 4) |
| don.demo.undiscovered-traditor | 3 spoken, 1 locus | Pass. Non-blocking (finding 10) |

All eight records: bodies are now empty; no confidence mark changed; no `status`, `relations`, `canon_cells` or `retrieval` change; no duplicate `source_id` in any record; every new `license:` is `public-domain`, which is the only value the other don entries carry for each of these six sources (answer-to-petilian 41, passio-marculi 25, passio-isaac-et-maximiani 22, passio-donati-sermon 22, optatus-appendix-of-documents 37, optatus-against-the-donatists 47). Every newly cited source record is `kind: vendored`. These demonstration records carry no `use_note`. No new quoted span of 8 or more words. No record-talk word, "modern", scholar's name or year after 439 in any changed spoken sentence. The one suicide-question record in the set (`don.demo.death-wish`) changed only to match its passages; no verdict, comfort or new framing was added.

## Findings

### Blocking

1. `don.demo.did-the-empire-change-you`, `exchange[1].text`, last paragraph: "Three times we used the same machinery we denied had standing: when we asked for judges at the start, when we asked a later emperor for our confiscated basilicas back, and when we turned the law against heretics onto our own breakaway party."
   The count is contradicted. Optatus I.22 gives the petition for judges (cic/texts/optatus_against-the-donatists.txt, lines 263-265). Then I.25 (lines 285-287): "Yet Donatus thought well to appeal. To this appeal the Emperor Constantine replied ... 'A Bishop has thought fit to appeal to us'". That is a further turn to the emperor, and so the list has at least four. This record's own source witness, `don.dw.the-emperor-and-the-church`, was changed in this pass to "More than once we used the same machinery we denied had standing. We asked Constantine for judges, and we appealed to him again." So the demonstration now disagrees with the witness it says it compresses.
   Minimal fix: "More than once we used the same machinery we denied had standing: when we asked for judges at the start and appealed again after the ruling, when we asked a later emperor for our confiscated basilicas back, and when we turned the law against heretics onto our own breakaway party."

2. `don.demo.did-the-empire-change-you`, `exchange[1].text`, third paragraph: "and both ruled against us, and we refused both, because a court convened, staffed and enforced by a power that had already decided which side was the church was not the church judging itself."
   The "because" clause adds a reason that no passage gives, and our own acts tell against it. We asked the emperor for those judges ourselves: "we beseech thee that thy piety may command that we be granted judges from Gaul" (Optatus I.22, line 263). After Rome, Donatus appealed to the same emperor (I.25, lines 285-287). A party that asked that power for the court and then appealed to it again did not refuse the court because that power convened it. The fixer of the source witness `don.dw.the-emperor-and-the-church` removed the same reason as an added cause (its notes, item 5 and item 9) and wrote "After each ruling we appealed again, to the emperor himself."
   Minimal fix: "and both ruled against us, and we would not accept either. After each ruling we appealed again, to the emperor himself."

3. `don.demo.power-against-dissenters`, `exchange[1].text`, second paragraph: "It was done in the proconsul's courts, and it is told in the same writings that give our doctrine at its hardest. If you want to press us on inconsistency, you do not need a hostile witness to do it. You need our own minutes."
   The fixer rightly replaced "It sits in the acts of our councils" because no act of a council of ours that records the reception or the turn to the courts can be shown (notes, change 3). But the two sentences after it still make the same claim. The "writings" that tell it are Augustine's Answer to the Letters of Petilian (npnf104, lines 15514, 15547-15548, 15600-15601, 16199-16201, 17035), which is a hostile witness. What is truly ours in them is the Bagai sentence he quotes word for word (line 15511: "Seeing that the shipwrecked members of certain men have been dashed by the waves of truth upon the sharp rocks"). As it stands the paragraph says the matter is told by an opponent and then says no hostile witness is needed. That misleads the hearer about where the matter is told.
   Minimal fix: replace "you do not need a hostile witness to do it. You need our own minutes." with "set our own council's words at Bagai beside what we did after them."

### Non-blocking

4. `don.demo.came-to-believe`, `don.demo.someone-like-me` and `don.demo.never-settled`, new `don.source.augustine-answer-to-petilian` locus: "Book I, chs. 1-2 ... (lines 15367-15368)". Lines 15367-15368 stand inside Chapter 1 (the div opens at the "Chapter 1.—1." paragraph; Chapter 2 begins with "Chapter 2.—3. Whence, then, is a man to be cleansed"). The cited words are inside the lines and the range does not begin in an earlier chapter, so the lines are right; only the label is wider than the lines. Fix: "Book I, ch. 1 (section 2)".

5. `don.demo.death-wish`, new `don.source.passio-marculi` locus: "the four days at the fort of Nova Petra beside the cliff ... lines ... 1010-1015". The word for the fort, "ad castellum", stands at line 990 (column B: "statim eum secum ad castellum"); lines 1010-1015 carry "Novae-Petrae, quod ardui montis praecipitio" and "quatriduum illud". Nothing cited is false. Fix: add 990 to the lines.

6. `don.demo.death-wish`, `exchange[1].text`: "His last four days he was held at a fort beside the cliff." Supported (Passio Marculi, lines 1010-1015). But "the cliff" has no earlier mention in the turn or the question, so the hearer meets a definite cliff out of nowhere. Fix: "beside a cliff". The rest of the changed sentences are borne out: "turned his back on worldly learning and the law courts" (lines 899-904, "mundanas literas respuens, forense exercitium ... calcavit, et a calumniosis tribunalium septis ... transiens"); the fast on the last day (lines 1048-1050, "ultimum quatridui illius diem jejunio terminavit"); the vision in the night (lines 1076-1087); "one of ours" for Macrobius (the letter names him "testium Christi testis indignus", line 1386, and "beatissimi martyris Macrobi", lines 1930-1931; "Episcopus" appears only in Mabillon's note, line 1497). "long before persecution" is fair: the closing praise sets a course from the first days of faith through the clergy to the bishop's office before the martyrdom.

7. `don.demo.never-settled`, `exchange[1].text`: "and we were not hiding it: the exception is told in the same writings that give the doctrine at its most absolute." Both halves are true of Augustine's Book I (Petilian's clause, lines 15367-15368; the Bagai decree and Optatus Gildonianus's soldiers, lines 15511-15514, 15547-15548). But "the same writings" are an opponent's, so they do not show by themselves that we did not hide it. What shows that it was done openly is the soldiers. Fix, if wanted: "and it was not done in secret: one of our bishops brought soldiers, and Augustine tells it in the same book that gives our doctrine at its most absolute."

8. `don.demo.did-the-empire-change-you`, `exchange[1].text`, last paragraph: "We hid none of it. It sits in the same texts that state the doctrine at its hardest." The source witness changed the same claim to "Our opponents set these down beside our hardest words against kings", because Optatus II.16 expects us to deny the Julian petition ("If you deny that you sent such entreaties, we reply that we have read them", line 1065). Not contradicted outright, since Optatus only puts a case. Fix for consistency: "Our opponents set these down beside our hardest words against kings."

9. `don.demo.did-the-empire-change-you`, `exchange[1].text`: "putting it to the emperor's commissioners". Optatus III.3 says Paul and Macarius were first sent "to be his almoner" (line 1900), and the source witness was changed to "the men the emperor sent with alms". Not untrue, since they later enforced unity, but the two records now differ. Fix for consistency: "putting it to the men the emperor sent with alms".

10. `don.demo.undiscovered-traditor`, `exchange[3].text`: "Optatus, who wrote against us, says the men who consecrated Majorinus at Carthage had admitted at Cirta, years before, that they had handed over the scriptures." The words "years before" sit inside what the voice says Optatus says. Optatus says "It was not long after this" (I.15, line 187). It is not a clean contradiction, and the span rests on dating that the dates rule leaves to the lead. It is listed under "For the project lead". If the lead rules, the minimal true wording is "had admitted earlier, at Cirta, that they had handed over the scriptures."

## Dates to restore

None. No AD year or span was removed or changed in this set. "In 320" (`don.demo.power-against-dissenters`, `don.demo.undiscovered-traditor`), "in the first year" (`don.demo.did-the-empire-change-you`) and "for a century" / "a century" (`don.demo.never-settled`, `don.demo.power-against-dissenters`) all stand as before.

## Rulings on the fixers' unsettled items

- `don.demo.death-wish`: `don.story.macrobius-letter` calls Macrobius "our bishop". Ruling for this record: "one of ours" is supported; the letter itself never calls him a bishop (lines 1380-1390, 1930-1931). Only Mabillon's note does (line 1497, "Macrobius Donatista et suorum in urbe Roma occultus Episcopus"). The story record is outside this set; listed below.
- `don.demo.never-settled`: whether Contra Cresconium holds a Donatist explanation of the reception. Spoken sentence: "We can show you no line from anyone on our side explaining how those two acts fit together." Ruling: fair within what the world may use. The in-scope texts give the reason only as Augustine's charge ("if on behalf of the peace of Donatus they were ready to pardon", npnf104 line 15548; Letter 185 sec. 17, "to maintain the peace of Donatus", line 19495), not as a line of ours. Contra Cresconium is presence-only, so I did not read it for this. That is for the lead.
- `don.demo.never-settled` and `don.demo.someone-like-me`: "Three hundred and ten of our bishops" and "Bagai". Policy (a possible widening); under "For the project lead". The spoken sentences were unchanged.
- `don.demo.never-settled`: De Doctrina III.30, "unwilling to give them up altogether". Policy; under "For the project lead". The spoken "He did not leave us" stands on Contra epistulam Parmeniani I.1, "hominem ... sed tamen Donatistam" (Petschenig file, lines 2129-2131), which the cited story record already uses.
- `don.demo.power-against-dissenters`: Contra epistulam Parmeniani on the council entered into proconsular acts (lines 3198-3203). Policy; under "For the project lead".
- `don.demo.did-the-empire-change-you`, "in the first year": dates rule; stays.
- `don.demo.undiscovered-traditor`, "In 320": dates rule; stays. "years before": see finding 10 and the lead section.

## Second read of unchanged records

The unchanged list for part 16 is empty, so there was nothing to second-read. Because of that, I read every sentence of all eight changed records against the passages, not only the changed ones. The unchanged sentences that fail are findings 1, 2, 3, 8 and 9 (each shows up because of a change made in this pass, in this record or in its source witness).

## Matters several records tell (in this set)

- 1, appeals to imperial power: Optatus I.22 (petition), I.25 (Donatus's appeal after Rome, lines 285-287), II.16 (Julian, line 1065), and Augustine, Answer to Petilian II.93 (basilicas, line 17670) bear out "more than once"; a count of three is too low. `don.demo.did-the-empire-change-you` still says "Three times" (finding 1). `don.demo.power-against-dissenters` says "three turns" only in a `sources` locus, which is not spoken.
- 2, Tyconius (`don.demo.never-settled`): Contra epistulam Parmeniani I.1 (Petschenig file, lines 2126-2187) bears out each new sentence: the argument from Scripture ("multis et magnis et manifestis sanctarum scripturarum testimoniis", lines 2150-2151), the letter of rebuke and warning ("reprehendens eum ... et ammonens ne facere auderet", lines 2186-2187), "sed tamen Donatistam" (line 2131), and "concilio eorum perhibent esse damnatum" (line 2184). The record makes no ranking, no "never received back" and no "did not recant". It does not say Tyconius drew the conclusion about the Africans; Augustine says he did not see it ("non uidit quod consequenter uidendum fuit", line 2152). Scope: the record cites only `don.story.tyconius-condemnation`, which already cites Contra epistulam Parmeniani I.1 for Parmenian's letter. No new source entry was added. The scope tension is listed for the lead.
- 3, Macrobius (`don.demo.death-wish`): agrees with the letter. To the plebs of Carthage (lines 1930-1931), the two martyrs of the church at Carthage (line 1420), arms stretched from heaven and the call to hurry (lines 1918-1921). No bishop title.
- 4, money (`don.demo.power-against-dissenters`): "four hundred pieces of money" matches the Gesta (Optatus appendix, line 6198).
- 8, Maximianists (`don.demo.never-settled`, `don.demo.someone-like-me`, `don.demo.power-against-dissenters`): all three tell the condemnation first and the reception "afterwards" or "later", which agrees with Letter 185 sec. 17 ("But afterwards", npnf104 line 19493). "Without baptizing or ordaining either one again" is borne out by Letter 185 sec. 17 ("received by them without degradation from their orders; and they did not venture to baptize a second time", lines 19493-19494). "310" and "Bagai" rest in scope only on NPNF editor notes; see the lead section.
- 11, Passio Donati (`don.demo.did-the-empire-change-you`): "We keep the day ... every year" matches ch. IX ("anniversalis dies religiosa devotione ... celebratur", lines 541-542). "Eyes shut" matches ch. VIII ("clausis admodum oculis", line 533). There is no kneeling.
- 14, Silvanus and Purpurius (`don.demo.undiscovered-traditor`, `don.demo.power-against-dissenters`): Zenophilus's words are "From the Acts and letters which have been read aloud, it is clear that Silvanus is a Betrayer" (line 6228). The acts show him bringing out a silver casket and candlestick, not scriptures (line 6070). The letter that says the charge is "true" is Purpurius's to Silvanus (lines 6202-6204). Both records now tell it this way.
- 16, Marculus (`don.demo.death-wish`): "Novae Petrae" stands in the Passio's own text ("ad castellum", line 990; "Novae-Petrae, quod ardui montis praecipitio", line 1010), not only in editors' notes.

## For the project lead

- Scope of Contra epistulam Parmeniani. The world file lists "Contra Parmenianum" as presence or dating only. The source record `don.source.augustine-contra-epistulam-parmeniani` says in its body that it is "Licensed for the Maximianist schism's own conciliar sentences as Augustine quotes them, and for Parmenian's own position". `don.story.tyconius-condemnation` cites I.1 for Parmenian's letter, and `don.demo.never-settled` rests on that story record. A ruling on which reading governs would settle the Tyconius sentences and the possible widenings below.
- Possible widenings the fixers named, which I confirmed exist in the vendored file: "trecentis decem Bagai considentibus" (Petschenig file, lines 7588-7589); "damnati a trecentis et decem coepiscopis suis ... pro pace suscepti sunt, nec quisquam rebaptizandos putavit" (lines 2594-2600, per the fixer; not re-read by me); the council entered into proconsular acts (lines 3198-3203, per the fixer). These would carry "310" and "Bagai" in `don.demo.never-settled`, `don.demo.someone-like-me` and `don.demo.power-against-dissenters`, which today rest in scope only on NPNF editor notes.
- De Doctrina III.30, Tyconius "unwilling to give them up altogether" (npnf102, lines 53019-53022): outside that source's scope. A possible widening for "He did not leave us".
- Dates rule: "years before" in `don.demo.undiscovered-traditor` is spoken inside Optatus's report, but Optatus says "not long after this" (line 187). See finding 10.
- `use_note`-style fields are absent from these demonstration records, so no `divergence_note` or `use_note.years` disagreement arises in this set.

## For the build thread: same fault elsewhere

- "three times" as the count of turns to imperial power (finding 1): `don.witness.one-formation-aim` (line 65, "we set aside three times"), `don.witness.refusal-and-recourse` (lines 52, 58, 65, 68), `don.contested.refusal-against-recourse` (line 39, "three times"), `don.contested.refusal-of-imperial-legitimacy` (line 53), `don.craft.fidelis-voice` (line 50, "the three times").
- The refusal reason "a court convened ... was not the church judging itself" (finding 2): check any record outside this set that still carries it. The source witness dropped it.
- `don.story.macrobius-letter`: "our bishop" for Macrobius (the death-wish fixer's note).
- `don.story.tyconius-condemnation`: line 67 "His own bishop tells him never to preach it again. He neither gives in", and `use_note.means` (line 107) "forbade him to preach it, and he neither recanted nor left". These are the forms this pass removed from `don.demo.never-settled`.

## What was searched

- Diffs: `git diff bf700a7e 3fa0df13` for each of the eight records. I read each record whole at HEAD and each notes file in full.
- Passages opened and printed by line: npnf104 (lines 15340-15380, 15509-15515, 15545-15549, 15598-15602, 16197-16202, 17033-17036, 19490-19496); optatus_against-the-donatists.txt (lines 181-190, 255-310, 855-858, 1062-1066, 1228-1250, 1305-1316, 1838-1845, 1898-1906, 5941, 5946, 6068-6071, 6198-6228); monumenta-vetera-donatistarum_migne-pl8.txt (lines 344-351, 497-548, 619-623, 872-905, 990, 1000-1016, 1046-1124, 1240-1268, 1376-1392, 1418-1422, 1496-1497, 1914-1932); Petschenig file (lines 2126-2190).
- Greps: "circumcell" in theodosianus-16, codex-theodosianus_latinlibrary, tyconius_liber-regularum, and pl11-zeno-optatus-collatio (only CTh 16.5.52 is a law; the PL11 hits are Optatus and editors' notes). This supports "the one text we can give you that does not argue against them". "castell" and "Petr" in the Monumenta file. "three times", "more than once" and "three turns" across records/don. "Episc", "sacerdo" and "Macrob" in the Macrobius letter.
- Source records read for scope: augustine-contra-epistulam-parmeniani, acta-saturnini-abitinian-martyrs (marked contested, which bears on whether its martyrs' words count against "We cannot show you a page of that from any one of us"; I judged the new limit fair), passio-marculi, passio-isaac-et-maximiani, passio-donati-sermon, augustine-answer-to-petilian, optatus-appendix-of-documents, optatus-against-the-donatists.
- License tally: every `license:` attached to each newly cited source across records/don.
- Not checked: Contra Cresconium for a Donatist explanation of the reception (presence-only); Contra epistulam Parmeniani lines 2594-2600 and 3198-3203 (read only as the fixers quote them).

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
