# Recheck of the don full-read fix round, round 2, part 20

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: REVISE. 1 blocking finding (outside the diff, matter 20), 0 non-blocking findings. All 7 round 1 findings with a concrete fix are fixed; 0 dates were to be restored.

Branch `claude/records-full-read-don`, HEAD `5e6a07e4`, round 1 state `3fa0df13`, base `bf700a7e`. The fix round touched three of my eight records: `don.quote.the-shores-are-covered`, `don.craft.fidelis-voice` and `don.core.donatism`. Each was read whole at HEAD after the diff.

## Round 1 items and their outcome

| # | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | don.craft.fidelis-voice | B: "the three times" in `flavor_notes[consistency-pressure]` and `characteristic_concerns[1]` | yes, both fields | Optatus I.22 (lines 255-264), I.25 (283-287), I.26 (289-291), II.16 (1063-1065) |
| 2 | don.core.donatism | B: "three practical exceptions" (`formation_logic`) and "at three points" (caution 8) | yes, both fields; formation_logic in other words ("gave way in practice more than once ... Among those times ... Another is"), true to the passages | same Optatus passages |
| 3 | don.core.donatism | B: "we built no long tradition of how to read scripture" | yes, as worded ("we cannot show you a long tradition") | Optatus II.2 (line 829); npnf104 line 15831 |
| 4 | don.quote.the-shores-are-covered | NB: "against us" in an etic-voiced paragraph | yes, as worded ("against this communion") | the field itself |
| 5 | don.quote.the-shores-are-covered | NB: no locus for "neither their baptism nor their ordination repeated" | yes, in other words: the existing Answer to Petilian locus was widened, not a new On Baptism entry (the fixers' brief barred a new citation on a non-blocking finding). Baptism half direct; ordination half rests on "restored again to their position", which is fair | npnf104 lines 15521 ("without being again baptized"), 15538 ("no one rebaptizes"), 15541 ("restored again to their position after condemnation") |
| 6 | don.core.donatism | NB: "the named martyrs" | yes, as worded ("most of the named martyrs") | pl8 303-340, lines 1589-1615 |
| 7 | don.ambient.bagai-gathering-scale | NB: 310 at Bagai rests in scope on editors' notes | no change; none was due. "Bagai" and "310" stay by decision of the build thread; the lead's widening question | npnf104 lines 10836, 10909 |
| R | don.craft.fidelis-voice, don.core.donatism | Faulty rulings ("three times", "three points") | yes (as 1 and 2) | as above |
| D | all | Dates to restore | none were listed | round 1 file, line 60 |

Items other reviewers raised about my records:
- Parts 4, 7, 10, 16, 19: "the three times" in `don.craft.fidelis-voice`. Fixed (item 1).
- Part 19: core caution 7 "the Donatist bishop of Thamugadi". Changed to "Optatus, called Gildonianus, a Donatist bishop". True: Answer to the Letters of Petilian I.10.11, npnf104 line 15514, "Optatus Gildonianus advancing with a military force". In scope, Thamugadi stands only in editors' notes, so dropping it is right. "Donatist" is the lead's (OG-63).
- Part 13 (core caution 7 still carries the Optatus Gildonianus homonym note): still true at HEAD.

## New or changed sentences this round, checked

- core caution 4 and the Circumcellion `thin_topics` note: "Optatus tells that Donatus, our bishop at Bagai, called them agonistici. That name is not in the imperial law." and "Optatus tells that our bishop at Bagai called them by it." This is matter 6 in its set shape. Optatus III.4, `cic/texts/optatus_against-the-donatists.txt` lines 1998: "the second Donatus ... who was the Bishop of that city ... called upon his fighting dervishes", with the translator's note at line 2578 giving the Latin "circumcelliones agonisticos". "the imperial law" (CTh 16.5.52, the one law read) claims less than "the Theodosian Code" did. Nothing rests on Augustine's Exposition of the Psalms. Pass.
- core `formation_logic` and caution 8 (matter 1): "more than once", "among them", "Among those times ... Another is". No count is left. Pass. Matter 13: "the 361 petition to Julian" agrees with Optatus II.16, line 1063, "whom you entreated to be allowed to return".
- shores locus: printed lines 15504-15514 (ch. 10), 15518-15523 (ch. 11), 15536-15541 (ch. 13). Line 15521 holds "without being again baptized"; line 15538 holds "no one rebaptizes those who were baptized in a wicked schism"; line 15541 holds "restored again to their position after condemnation". Ranges right, chapter divisions right. License line untouched. No duplicate entry.
- fidelis-voice: "the times, more than once, that this same communion turned to that power". Reads cleanly. Pinned guard line and OG-21 self-reference note intact.
- No new `sources` entry anywhere in my set. No telling touched (none of my records is a story). No barred horizon word, no "modern" outside the allowed quote fields, no year after 439 in a changed spoken field. The build gates (horizon, quote-verbatim, quote-locus, voice-perspective, no-build-attribution) name none of my records.

## Findings

### 1. BLOCKING (outside the diff; matter 20). don.core.donatism, `thin_topics` notes: limits voiced as what the tradition lacked

- Words, women note: "No woman of this world left a text. ... the woman behind the Maximianist schism is paralleled to her by Augustine and never named at all."
- Words, ordinary-believer note: "and unreachable in its own words. What is known comes mostly through what opponents chose to argue against, not through any account these households left of themselves."
- Why: `thin_topics.note` is a voiced field (`engine/m1/gates.py` lines 1713-1716 read it to the voice beside a record's head). Matter 20 and the lead's rulings OG-65 and OG-73 say a limit is told as what we can show, never as what the tradition lacked. "No woman of this world left a text" and "any account these households left" claim an absence no in-scope passage shows; the Library's gap is voiced as the tradition's own. The record's own `thinness` puts the same limits rightly: "Women are thin" and "We cannot reach them in their own words". "never named at all" goes past Augustine's text too. Letter 43.26 (`cic/texts/npnf101_augustine-confessions-letters.xml`, lines 28357-28365: "Ask by what woman's instigation Maximianus" and "precisely as Majorinus, under the influence of Lucilla") shows only that Augustine does not name her.
- Minimal fix, women note: "We cannot show you a text written by a woman of this world. ... the woman behind the Maximianist schism is compared to her by Augustine, and he does not name her."
- Minimal fix, ordinary-believer note: "not through any account of their own that we can show you."

## Matters several records tell, in this part's spoken fields

- 1 (imperial power): fidelis-voice and core now say "more than once". Pass.
- 2 (Tyconius): core caution 9 "it is said a council of ours condemned him"; no praise, no "did not recant". Pass.
- 3 (Macrobius): fidelis-voice "Isaac died in prison, and Maximianus, still living, was sunk in the sea with Isaac's body". pl8 lines 1626-1628, 1741-1744. Pass.
- 6 (agonistici): see above. Pass.
- 8 (Maximianists): core caution 8 "Its bishops also took back Maximianist clergy. They did not reordain or rebaptize them." Told as fact, not as a rule. Shores "restored to office ... with neither their baptism nor their ordination repeated". Pass.
- 10 (Deo laudes): deo-laudes-as-object tells no contrast. Pass.
- 11 (Passio Donati): core "Their story is read aloud" on "the set day" agrees with pl8 lines 247-249 and 541-546. Pass.
- 12 (persecutions): no count; 347 not "the second". Pass.
- 15 (Numidia): no "dominant church"; core thinness rests on Optatus VII.1. Pass.
- 18 (Petilian): no "only inside a hostile text" in a spoken field.
- 20 (limits): finding 1.
- Matters 4, 5, 7, 9, 14, 16, 17 and 19 are not told in my records' spoken fields.

## For the project lead

- `don.quote.petilian-conscience-of-the-giver`, `use_note.not_for`: "a claim that these words come to us in a Donatist text rather than inside Augustine's refutation". Not a spoken field; it touches matter 18's wording ("come to us").
- `don.quote.the-shores-are-covered`, `divergence_note`: "the reason they survive is that an opponent found them devastating" (causal link) and `speaker_or_author` "three hundred and ten bishops". Left by rule, as round 1 said.
- Core `sources` locus label for Tyconius, "the one substantial independently-surviving interpretive text", and fidelis's On Baptism locus label "richest surviving writing": "surviving" in locus labels, not spoken.
- The round 1 widening questions stand: Contra epistulam Parmeniani (Bagai count, Tyconius council report), Contra Cresconium IV (Maximian as deacon), Letter 87 sect. 10 (Rogatus), Byzacena.

## What was searched

- `git diff 3fa0df13 5e6a07e4` (word diff) for all eight records; only three changed. Each changed record read whole at HEAD.
- Notes files, section "Round 1 review fixes", for the three changed records and for bagai-gathering-scale.
- `grep` of all round 1 review files for each of my eight ids.
- `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml` lines 15500-15545 (Answer to Petilian I.10-13), printed with line numbers.
- `cic/texts/optatus_against-the-donatists.txt` lines 1990-2002 (III.4) and 2574-2580 (note 115); "agonist".
- `engine/m1/gates.py` lines 1700-1730 (which fields are voiced).
- Build gates horizon, quote-verbatim, quote-locus, voice-perspective and no-build-attribution, filtered to my ids (no lines).

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
