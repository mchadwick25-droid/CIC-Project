Sentences read: 1 | supported+fair: 0 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 1 | held: 0

Read whole. The only spoken prose field is `bridge_line`. Its only source was unvendored (Petersen).

## Changes
- bridge_line. OLD: "the bishop just past this world's horizon, under whom its one woven Gospel gave way to the four". NEW: "the bishop just past this world's horizon, who bade every church read the Gospels set apart, not our one woven Gospel". Class: STRETCH (a completed shift, "gave way", credited to his time; the record itself marks his causal role Contested) resting only on an unvendored source. New words: "just past this world's horizon" stands on the Chronicle of Edessa, "The year 723, Rabula became bishop in Edessa" and "The year 746, Rabula, bishop of Edessa, departed from the world" (cic/texts/chronicle-of-edessa_cowper.txt, lines 145 and 161). The rule to the churches stands on Rabbula's own words as quoted in the Diatessaron translator's introduction, section 16: "Let the presbyters and deacons give heed that in all the churches there be provided and read a copy of the Distinct Gospel" (cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 1914-1920). Both loci added to `sources`.

## Checked and left as it is
Nothing else spoken in this record.

## Held claims
"its one woven Gospel gave way to the four" as a completed change under him: no vendored ancient passage shows the change completed. Searched addai_doctrine-of-addai.txt, anf02, anf08, anf09, aphrahat Parisot 1894 and Hallock 1932, barhebraeus vol3, chronicle-of-edessa_cowper.txt, ephraim_prose-refutations_mitchell, harris odes, npnf201, npnf202, npnf203, npnf208, npnf213, palladius Lausiac (Clarke) and Paradise (Budge), patrologia-syriaca pars1-t2 (named only in a source record's body), synodicon-orientale (Chabot). Theodoret's finding of two hundred copies is reported only in the same editor's introduction (anf09 lines 1921-1923); Theodoret's Haereticarum fabulae compendium is not vendored with a syr source record.

## Confidence
None changed (already B / verified-via-authority / Contested).

## Removed body (verbatim)
```
OUT-OF-WINDOW boundary figure, included so the closing transition can
be named without being smeared into the window: his episcopate
(411-435) begins after 410. His personal causal role in the
Diatessaron-to-Peshitta shift is Contested (Voobus argued the
Peshitta predates him; syr.contested.rabbula-peshitta). The voice
speaks of him only as what came after its own horizon.

names[].scholarly names him plainly ("Rabbula, bishop of Edessa
411-435"), matching every other syr figure's names[] convention (e.g.
syr.figure.ephrem's "Ephrem the Syrian (Ephraem Syrus, c. 306-373)").
That Rabbula sits just past this world's own window is stated in
`bridge_line` and `dates.floruit` above, not in the scholarly name
field, which carries no participant-facing build commentary.
```

## Not settled
- The Rabbula canon is vendored only as a quotation inside the modern translator's introduction (anf09, Hogg); "not our one woven Gospel" rests on the meaning of "Distinct Gospel", which the same introduction glosses as "not the harmonized or mixed gospel". The project lead may want Rabbula's canons (Overbeck) vendored with a source record.
- `dates.floruit` "traditionally credited with ... the suppression of the remaining Bardaisanite and Marcionite communities": the Bardaisanite part has an ancient passage only inside Nau's Latin preface, which quotes the Life of Rabbula (patrologia-syriaca pars1-t2, lines 47773-47792; no syr source record for that file); Marcionites not found. Dates field not changed.
- dates: 411-435 / 435 rest on the Chronicle's Greek years 723 and 746 with the AD equivalents from editors (Bar Hebraeus vol3 footnote, lines 3303-3312, gives 412). Left as they are.
- `voice: analytic` is a front-matter key on an emic record; not touched.

## Round 1 review fixes
- B1 (blocking), applied as worded. `bridge_line` OLD: "the bishop just past this world's horizon, who bade every church read the Gospels set apart, not our one woven Gospel". NEW: "the bishop just past this world's horizon, who bade the churches provide and read the Distinct Gospel, the Gospels set apart". Class: stretch (an editor's gloss voiced as Rabbula's word; added contrast). Passage: cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 1916-1920, Hogg's introduction, section 16: "Let the presbyters and deacons give heed that in all the churches there be provided and read a copy of the Distinct Gospel," followed by Hogg's own gloss "i.e., not the harmonized or mixed gospel." The rule names only what is to be provided and read; the contrast is Hogg's. The new wording matches syr.contested.diatessaron-name and syr.force.transmission-ending. Readability: FK 9.5, FRE 64.7. The existing locus (lines 1914-1920) already covers the passage.
- The "Not settled" item above on "not our one woven Gospel" is now settled by B1.
- Ruling on `dates.floruit` (Marcionite and Bardaisanite suppression), the 411-435 / 435 dates and `voice: analytic`: for the project lead; not acted on.
