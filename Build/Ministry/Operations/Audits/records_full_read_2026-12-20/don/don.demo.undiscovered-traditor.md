Sentences read: 10 | supported+fair: 7 | stretch: 2 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 3 | held: 0

# don.demo.undiscovered-traditor

## Changes
1. `exchange[1].text`. OLD: "In 320 a Roman official found that Silvanus, our bishop at Cirta, had handed over the scriptures to be burned." NEW: "In 320 a Roman official heard the old acts read and said it was clear that Silvanus, our bishop at Cirta, had been a betrayer." Class: unsupported specific. The acts read at the hearing show Silvanus, then a sub-deacon, bringing out "a silver casket and a silver candlestick"; the codices were with the lectors (Gesta apud Zenophilum, cic/texts/optatus_against-the-donatists.txt, lines 6070, 6094-6098, 6244). Nothing there has him hand over scriptures to be burned. What the official said: "From the Acts and letters which have been read aloud, it is clear that Silvanus is a Betrayer" (line 6228). The verdict itself is lost, the translator notes (line 5941), so "found" was also more than the text gives.
2. `exchange[1].text`. OLD: "Petilian, put the whole matter in a single sentence:" NEW: "Petilian, put the whole matter in a few words:" Class: stretch (two sentences follow). Passage: the two clauses, npnf104 lines 15367-15368 and 15376 (Answer to the Letters of Petilian I.2-3); the quote record `don.quote.petilian-conscience-of-the-giver` gives both.
3. `exchange[1].text`. OLD: "By that rule, a tainted hand gave nothing, whether anyone had found the taint out or not." NEW: "By that rule, a tainted hand had nothing clean to give, and whoever took from it knowingly took guilt." Class: stretch (added inference). Petilian's second clause ties guilt to knowing reception ("Nam qui fidem (sciens) a perfido sumpserit", npnf104 line 10280, the reading the quote record uses). The step to a hidden taint is Augustine's argument against him ("if he should say that it makes no matter to the recipient what amount of evil may lie concealed ...", lines 15368-15369), not Petilian's rule. The new words say what the two clauses say.
- `sources`: the `don.source.optatus-appendix-of-documents` locus now names the passage and lines (5946, 6228). No license line changed.

## Checked and left as it is
- "One of our own, Petilian": a bishop of the party (npnf104, line 15364).
- "Our rule pointed that way." Fair: Augustine draws the consequence for the baptized (Answer to the Letters of Petilian I.4-5, lines 15387, 15409).
- "No text of ours says what we did about the people he had baptized." Searched npnf104, the appendix of documents and both Monumenta files: nothing tells it. Left.
- "Optatus, who wrote against us, says the men who consecrated Majorinus at Carthage had admitted at Cirta ... that they had handed over the scriptures." Supported: Optatus I.13-15 (optatus_against-the-donatists.txt, lines 175-191), "impiously betrayed the records of the law of God ... acknowledged that they had been Betrayers ... proceeded to Carthage, and there ... made the Schism by consecrating Majorinus".
- "Their line stayed our line." Supported: Optatus I.15, "Majorinus----on whose Chair, Parmenian, you sit" (line 187).
- "No text of ours says how we fitted those two things together." A statement of what the voice can show. Left as it is.

## Held claims
None.

## Confidence
None. (`citation_specificity: B` stays.)

## Not settled
See below.

## Not settled: dates
- `exchange[1].text`, "In 320": rests on the editor's reading of the consulship (line 5946). Left.
- `exchange[3].text`, "had admitted at Cirta, years before": Optatus I.15 says the consecration came "not long after this" (line 187). That does not plainly contradict "years"; the Cirta date stays disputed (world file). Left as it is.

## Removed body (verbatim)

````
This exchange answers the scenario of communion from an undiscovered-traditor bishop: a minister who looked trustworthy and was not. `_fleet.canon.f6-p-05`'s own 'hypocrite' framing was picked as the opening participant turn because it names that identical shape, not a looser adjacent question. Both representative turns are built directly from `don.quote.petilian-conscience-of-the-giver`'s own independently re-verified verbatim text (Book II, Chapter 3, re-checked against cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 15788), extended first to the specific edge case (a taint undiscovered until after years of ministry) and then, in the second exchange pair, to its concrete institutional consequence (rebaptism of those the tainted hand had baptized), rather than a restatement of the doctrine in the abstract.
````

## Round 1 review fixes

- Finding 10 ("years before" against Optatus I.15 "It was not long after this", line 187): marked for the project lead under the dates rule; not acted on.
- Matters 7 and 14 read: "Optatus, who wrote against us, says" (not "only through Optatus"); Silvanus found a betrayer by the court (line 6228). No change in this round.

## Round 2 review fixes (applied by the build thread)

- OLD "No text of ours says what we did about the" NEW "We cannot show you what we did about the"
- OLD "No text of ours says how we fitted those two things together." NEW "We cannot show you how we fitted those two things together."
- Each change answers a round 2 recheck finding for this record; the recheck file names the passage opened for it.
