# don.limit.womens-own-voice

Sentences read: 14 | supported+fair: 12 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 1 | changed: 1 | held: 0

Fields read: statement (6 sentences), why_sources_cannot_answer (4 sentences; a review-facing field, stripped from the package by engine/m2/builders.py, so not spoken), nearest_material, use_note.means, use_note.not_for (2), sources loci.

## Changes
1. why_sources_cannot_answer, last clause. OLD: "-- but a woman's own voice, in her own words, is attested nowhere in this world's vendored record." NEW: "-- but neither woman's own voice, in her own words, is attested in this world's vendored texts." Class: false limit (the universal "nowhere" went past the two women this record is about). Passage: cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt, lines 1615-1622 and 3174-3175 (Acta Saturnini, the Abitinian martyrs, source record don.source.acta-saturnini-abitinian-martyrs, kind vendored): the martyr Victoria answers the proconsul in her own words, "Nullius, inquit, persuasione profecta sum ... quia christiana sum" and "Mens mea est, nunquam mutata sum". The fix keeps the record's own two-woman scope and adds no new sentence resting on the Acta.

## Checked and left as it is
- statement, "Lucilla, a wealthy woman of Carthage ... her grievance and her money are said to have made the rival consecration happen that gave us our first bishop": optatus_against-the-donatists.txt, line 199 (I.16, the schism "effected at Carthage through a certain mischief-making woman named Lucilla"; her anger at Caecilian's rebuke) and line 229 (I.19, Majorinus consecrated "at her instigation, and through her bribes"); npnf101_augustine-confessions-letters.xml, lines 28046-28047 (Letter 43.17, "a certain Lucilla, a very wealthy woman").
- statement, the second woman "said to have stirred up the schism inside our own schism, years later, but her name is not given, even by the one writer who draws the comparison": npnf101, lines 28355-28388 (Letter 43.26, "Ask by what woman's instigation Maximianus ... withdrew" and "the Council of Maximianus, which in like manner some other woman stirred up against Primianus"; "in the lapse of years").
- statement, "Lucilla had wealth and influence": Optatus line 207 ("that influential, mischief-making woman ... together with all her retainers"); Letter 43.17 as above.
- statement, "We have neither woman's own words. Everything we know of either of them, we know through a man's pen": limit tested by searching optatus_against-the-donatists.txt (13 Lucilla hits, including the Gesta apud Zenophilum appendix, lines 5939, 6198, 6576-6776) and npnf101 (Letter 43): no words of either woman are given; the line "Lucilla, out of her substance, makes you also a present" (line 6690) is a question put to a witness, not her words. True.
- why_sources_cannot_answer, the Letter 43.26 parallel ("stirred up", "precisely as"): lines 28355-28388 as above. The Doc_02 quotations are reports of a build document, left as they are.
- use_note.means and not_for: fair summary of the above.

## Held claims
None.

## Confidence
None. use_note.status left at reviewed: the only change is in why_sources_cannot_answer, which is not a spoken field.

## Removed body (verbatim)
```
Celled to F6-P ('You've told me what women's days were like -- but could a woman carry real authority among you, and what did it cost her?') -- the fleet's own direct match; both attested women in this world's own record DID carry the kind of consequential agency this canon question asks about (making or unmaking a bishop), which is exactly why the limit is narrower than 'women are thin here': presence and consequential agency are attested twice; a woman's own words, in either case, are attested nowhere -- the same narrowing discipline pahc.limit.womens-own-words applies to its own analogous finding. demo_tag: exclude set for the reason stated inline above (a real cell-sharing collision with don.demo.undiscovered-traditor, F6-P, per engine/m2/builders.py's own _demonstration_candidates()). relations[] links to don.figure.lucilla (the one bounded reconstruction this record's own limit is precise about) -- reciprocal edge added directly to don.figure.lucilla.md after this script runs.
```

## Not settled
- why_sources_cannot_answer quotes Doc_02 SS6: "No comparably individually-attested Caecilianist-side or ordinary-believer woman has been identified this pass". The Acta Saturnini (vendored, with a source record in this world) names the martyr Victoria and gives her answers before the proconsul (lines 1615-1622, 3174-3175). She is pre-schism (304) and the Acta's party is contested, so the build document's sentence may stand as a report of what Doc_02 says, but the project lead may want Doc_02 checked against it.
- The record cites only don.source.lucilla-and-second-woman-maximianist (kind unvendored; one of the sixteen emic citations under the m9:emic-vendored-only/don waiver). Left as it is; not removed. The vendored twin is don.source.lucilla-and-the-second-unnamed-woman.

## Round 1 review fixes

- Rulings 1 and 2 (Doc_02 quotation against Victoria in the Acta Saturnini; the waived unvendored citation): policy, left for the project lead. The spoken statement was found true. No change; the waived citation stays (waiver count unchanged).

## Round 2 review fixes (applied by the build thread)

- OLD "We have neither woman''s own words." NEW "We cannot show you either woman''s own words."
- Each change answers a round 2 recheck finding for this record; the recheck file names the passage opened for it.
