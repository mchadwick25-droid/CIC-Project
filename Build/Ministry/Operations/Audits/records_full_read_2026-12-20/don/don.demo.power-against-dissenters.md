Sentences read: 17 | supported+fair: 13 | stretch: 1 | unsupported: 2 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

# don.demo.power-against-dissenters

## Changes
1. `exchange[1].text`. OLD: "When our own council at Bagai condemned the breakaway party and then decided to take two of its bishops back, one of our own bishops, Optatus Gildonianus, came with soldiers and enforced the reconciliation." NEW: "When our own council at Bagai condemned the breakaway party, and two of its condemned bishops were later taken back, one of our own bishops, Optatus Gildonianus, came with soldiers and forced the reconciliation through." Class: unsupported specific (no passage says the Bagai council itself decided the taking back; Letter 185 sec. 17 puts it "afterwards"). Passages: Letter 185 sec. 17, "But afterwards some of these twelve ... were received by them without degradation from their orders" (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 19493-19494); Answer to the Letters of Petilian I.10.11, "Optatus Gildonianus advancing with a military force ... sucking back Felicianus and Praetextatus" (line 15514); I.13, "compelled by the sovereign authority of Optatus Gildonianus to receive again" (lines 15547-15548).
2. `exchange[1].text`. OLD: "we went to the imperial and proconsular authorities and used the law against heretics on them — the very law and the very machinery" NEW: "we went to the proconsul's courts and used the laws against heretics on them — the very laws and the very machinery". Class: stretch (no passage has us go to the emperor in this matter; Augustine says "laws", plural). Passages: Answer to the Letters of Petilian I.18, "the mandates of the proconsul, ordering that all of them should be shut out of the basilicas, were manifestly procured by the followers of Primianus" (lines 15600-15601); II.58, "you have chosen to expel them under laws which have been passed against heretics, and against yourselves among their number" (line 17035). The dash is the record's own and was kept.
3. `exchange[1].text`. OLD: "It was not. It sits in the acts of our councils, in the same documents where our doctrine is at its hardest." NEW: "It was not. It was done in the proconsul's courts, and it is told in the same writings that give our doctrine at its hardest." Class: unsupported specific (the turn to the courts is not shown in any act of a council of ours). Passages: Answer to the Letters of Petilian II.20.45, "we simply read to you the records of the pro-consular province and the state" (lines 16199-16201); II.58, "the very trial in which you joined issue with the schism of Maximianus" (line 17031); the same work gives Petilian's clause (line 15788). (A first wording, "the proconsul's records", was changed because the horizon gate reads "records" as record-talk.)
4. `exchange[1].text` and the `don.story.gesta-apud-zenophilum` locus. OLD: "four hundred pieces of silver" NEW: "four hundred pieces of money". Class: contradicted (open item in the world file). Passage: Gesta apud Zenophilum, Nundinarius's accusation, "the four hundred pieces of money, that were given by the noble woman Lucilla" (cic/texts/optatus_against-the-donatists.txt, line 6198).
- `sources`: added `don.source.augustine-answer-to-petilian` (lines 15514, 15547-15548, 15600-15601, 16199-16201, 17035) and `don.source.optatus-appendix-of-documents` (lines 5946, 6198, 6204-6206, 6212, 6216, 6220, 6224), license public-domain copied from other entries for those sources in this world.

## Checked and left as it is
- "We can show you not one page from anyone on our side explaining how those two things go together." A statement of what the voice can show; tested as in `don.demo.never-settled` (npnf104 searched; Contra Cresconium not read). Left as it is.
- The 320 hearing: witness sworn (line 5946, "after Victor the Grammarian had been brought in and sworn"); letters read out (lines 6200-6228). Purpurius urging a settlement before the flame burst forth and saying the accusation is true (line 6204). Fortis: "Let us not come into a public court and be condemned by the Gentiles" (line 6212). "Let no one know about it" closing three letters (lines 6212, 6220, 6224); "Several" per OG-32.
- "these were our bishops keeping a charge quiet that they knew to be true": Purpurius (line 6204, and to the clergy, "What is contained in the bill of accusation is true", line 6208); Fortis, "a thing which both you and we know" (line 6216).

## Held claims
None.

## Confidence
None.

## Not settled
- Possible widening for the project lead: Contra epistulam Parmeniani tells the 310 bishops' council entered into proconsular acts and the order that followed, "damnauerunt in concilio suo Maximianistas trecenti et decem episcopi Donatistae ... aditi sunt iudices, concilium eorum proconsularibus gestis inditum est" (cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 3198-3203). That would support "Bagai" and the proconsular acts here; the source record is presence-only, so no entry was added.

## Not settled: dates
- "In the year 320": the year rests on the editor's dating of the consulship in the Gesta's heading (line 5946, "In the consulship of Constantine Maximus Augustus and Constantine the younger"); no ancient text contradicts it. Left as it is.
- "we had spent a century saying": span from the standard chronology. Left as it is.

## Removed body (verbatim)

````
Worked exchange for F3-P's hardest variant, from
`don.dw.what-we-did-with-the-power-we-had`. The turn opens by refusing to
defend rather than by mounting a defense, which is what the witness
record does and what this world's own record actually supports: the
reasoning behind Bagai and behind the appeal to anti-heretical law is a
genuine blank, and reconstructing one would invent exactly the thing the
record most conspicuously lacks.

Every claim greppable. The bishop enforcing the reconciliation with
troops is `don.story.bagai-reconciliation`; the anti-heretical machinery
turned on our own dissidents is `don.term.refusal-of-imperial-legitimacy`
and `don.contested.refusal-against-recourse`; the 320 inquiry, the four
hundred pieces of silver, and the three letters with their identical
closing instruction are `don.story.gesta-apud-zenophilum` as
`don.dw.what-we-did-with-the-power-we-had` carries them.

The date "320" appears as a year in the voice, in the ordinary
in-world form this register uses for a dated proceeding, not as a
build-process attribution - the same form `don.story.gesta-apud-zenophilum`
uses in its own `tellable_as`.

The third paragraph is the perception pattern the craft record's
`disagreement` note names: the conviction restated at full strength in
the same breath as the place it did not hold, with no reconciliation
offered, because none survives and none was thought to be owed.
````

## Round 1 review fixes

- Finding 3 (blocking), applied in other words. `exchange[1].text`. OLD: "If you want to press us on inconsistency, you do not need a hostile witness to do it. You need our own minutes." NEW: "If you want to press us on inconsistency, set our own council's words beside what we did after them." Why other words: the reviewer wrote "our own council's words at Bagai". Matter 8 says to add no new mention of "Bagai"; the council is already named at Bagai earlier in the same turn, so I left the place name out. Passage: Augustine, Answer to the Letters of Petilian I.10, the council's own sentence quoted, "Seeing that the shipwrecked members of certain men have been dashed by the waves of truth upon the sharp rocks" (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 15511), and what followed, "Optatus Gildonianus advancing with a military force ... sucking back Felicianus and Prætextatus" (line 15514). The sentence no longer denies that the matter is told by a hostile writer.
- Matter 1, locus (not spoken): `don.contested.refusal-against-recourse` locus "the three turns to imperial power" became "the turns to imperial power".
- Grade of the whole turn after the change: FK 7.8, FRE 73.2. No sources entry added or removed. "In the year 320" and "a century" stay (dates rule).
