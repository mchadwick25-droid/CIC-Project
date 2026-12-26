# don.dw.two-churches-in-one-town

Sentences read: 41 | supported+fair: 31 | stretch: 0 | unsupported: 3 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 2 | changed: 11 | held: 1

## Changes
1. `text` para 1. "two hundred and seventy-nine of ours stood up, against two hundred and eighty-six of theirs" to "by one count two hundred and seventy-nine of ours answered, against two hundred and eighty-six of theirs". Unsupported specific ("stood up"; the roll was answered by name) and the OG-32 decision ("279 bishops 'by one count'"; the acts' own tally differs from the editor's summary, as don.story.conference-of-carthage-411 records). `positions[0]` and `use_note.means` changed the same way.
2. `text` para 3. "In Numidia we were not the minority meeting quietly; we were simply the church of the village." to "In much of Africa we were not the minority meeting quietly; in many places we were simply the church of the village." Rests on an editor: the Numidia claim stands only in the NPNF prolegomena (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml line 10153). Milder form supported by Optatus VII.1, cic/texts/optatus_against-the-donatists.txt, line 4843 (the Catholic Church "was sufficient for herself also in Africa, although here she is but in few places"). `positions[2]` and `use_note.means` changed the same way. New source entry for don.source.optatus-against-the-donatists.
3. `text` para 3. "condemned a rival primate" to "condemned a rival bishop". Unsupported title. Passage: Answer to Petilian I.10.11, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 15502-15512.
4. `text` para 4. "where the other church said thanks to God, we said praise to God" to "we said praise to God". Rests on an editor's note (see don.dw.the-test-we-took-from-the-text notes, item 2).
5. `text` para 4. "people on their knees with their eyes closed, clubbed where they knelt." to "people with their hands stretched out to the Lord and their eyes closed, clubbed to death." Contradicted (OPEN item; OG-32). Passio Donati VII, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 520-534 ("Manus contra innocuas ad Dominum extensas armantur fustibus dexterae ... clausis admodum oculis caesa in media basilica necaretur"). New source entry for don.source.passio-donati-sermon.
6. `positions[0]`: also "with real disciplinary force" to "with real force", "complete duplicate hierarchy" to "a whole second hierarchy", "counted by name" to "named"; readability (the line failed at base and now passes).
7. `tensions[0]`: record-talk ("largely lost; no liturgical text of ours survives") to "we can show little of an ordinary gathering. What we can show is an acclamation on stone, a yearly reading at a grave, and one account of a gathering broken up". (The Passio Donati itself was read at the yearly gathering, so "no liturgical text" was not safe either.)
8. `tensions[1]`: record-talk ("preserved by opponents") to "told from two scenes our opponents set down".
9. `tensions[2]`: record-talk ("independent evidence") to "shows that they existed and that the law struck at them. It does not show the character our opponents give them".
10. `use_note.status` reviewed to provisional.
11. New Augustine entry for the 310 council and the two bishops received back (Answer to Petilian I.10.11; III.39.45, line 18842).

## Checked and left as it is
- Silvanus at Cirta: Gesta apud Zenophilum, cic/texts/optatus_against-the-donatists.txt, lines 6248-6268 ("Let it be another, hear us, O God"; Victor: "I myself fought against his being made Bishop"). Supported. Second scene: Caecilian chosen "by the vote of the whole people" and consecrated by Felix, Optatus I.18, line 207. Fair.
- Exile of clergy, confiscation, the circumcellions fined by rank: CTh 16.5.52, cic/texts/theodosianus-16_mommsen-meyer1905.txt, lines 87872-87896. Supported. From 405: Boyd, cic/texts/boyd_ecclesiastical-edicts-theodosian-code_1905.txt lines 6762-6766. Supported.
- The yearly reading at the grave: Passio Donati I, VIII-IX, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 247-248, 532-545. Supported.
- OG-57 set wording "That we spread far and fast is not what happened to us." kept.

## Held claims
- "In Numidia" as the place where we were the village church. Searched npnf101 and npnf104 (Augustine), Optatus, pl11, both Monumenta Vetera files. Only the NPNF editor's prolegomena says it. Needed: an ancient passage naming Numidia as ours in the majority. (The claim is kept in its milder Africa-wide form.)

## Confidence
None. (citation_specificity A / verified-direct kept; see Not settled.)

## Removed body (verbatim)
```
Closes F3-I. Four of the cell's five variants are answered from
documented material; the fifth ("what actually happened when you
gathered") is answered partially and the partiality is stated in the
voice, which is the honest handling given that no liturgical text of this
communion survives.

The "spread so far, so fast" variant is answered by refusing its premise,
which is what `don.term.ecclesia` and `don.core.donatism`'s own thinness
field require: "Donatism was, for substantial regions and periods, the
numerically dominant church, not an elite minority current." A generic
missionary-expansion answer here would invert the world's own finding.

The election material comes from `don.story.gesta-apud-zenophilum`
(Victor's deposition and the crowd at Silvanus's ordination); the counts
from `don.story.conference-of-carthage-411` and
`don.story.bagai-reconciliation`. Paired with `don.quote.deo-laudes`;
reciprocal relation declared there.
```

## Not settled
- "Bagai" as the place of the 310-bishop council and of the Deo laudes pillars: the council's place rests on editors (NPNF endnotes, {NP} lines 10909, 15506; the Migne history in pl11, lines 72544-72553; Petschenig's apparatus, line 3793); Augustine's own texts give the 310 without the place in the passages read. The record is marked A / verified-direct. Left; for the lead.
- Dates: "summer of 411", "From 405", `use_note.years`. Left.
- `positions[1]` and `positions[3]` fail readability at base; unchanged.
- `confidence.divergence_note` (not spoken) still says no liturgical text "survives"; build field, left.

## Round 1 review fixes

Non-blocking 2, applied. Passio Donati locus "VII-IX" to "VI-IX" (hands at pl8 line 521 in ch. VI).
Non-blocking 5, applied in other words. `text` para 3. OLD: "three hundred and ten bishops met at Bagai in one year, condemned a rival bishop, and later received two of his bishops back." NEW: "three hundred and ten bishops met at Bagai in one year and condemned a rival bishop. Later we received two of his bishops back." Passages: Answer to Petilian III.39.45, npnf104 lines 18842-18844; I.10.11, lines 15502-15514. "Bagai" stays (matter 8; the lead's question). Petilian locus "(line 18842)" corrected to "(lines 18842-18844)".
Matter 11, applied. `text` para 4. OLD: "because we read that aloud too: people with their hands stretched out ..." NEW: "because we told of it on a day we kept each year: people with their hands stretched out ...". Passage: Passio Donati IX, pl8 lines 541-546. The sentence before ("heard the account of the death read out again") rests on ch. I, lines 247-249 ("anniversaria solemnitate leguntur"), and stays.
Part 18 reviewer listed this record's 411 locus under "seated or sat"; the locus says "answering by name", which matches the acts ("Praesto sum"). No change.
`divergence_note` ("seated counts", "survives"): not edited by the pass; left for the lead.

## Round 2 review fixes (applied by the build thread)

- OLD "lines 18842-18844" NEW "lines 18842-18845" Passage: npnf104 line 18845 holds "were yet again received with all honor by you, together with those whom they had baptized ... without any question respecting their baptism".
- OLD "we have almost nothing" NEW "we can tell you almost nothing"
- Each change answers a round 2 recheck finding for this record; the recheck file names the passage opened for it.
