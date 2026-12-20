Sentences read: 8 | supported+fair: 6 | stretch: 0 | unsupported: 1 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

# don.figure.axido-and-fasir

## Changes
- `confidence.divergence_note` (not a spoken field; fixed because the world file lists it as an open item and the tracker logged it). OLD: "The names, the Octavensis killings and the priest Clarius are attested at a specific locus in this world's own licensed corpus - a Donatist petition against the Macarian persecution, reproduced inside a hostile compiler's appendix - and that locus was named by this world's own story inventory but not built into a story, because the reputation of these two men is sharply contested between the petition's own phrase for them and the hostile reading." NEW: "The names, the killings at Octavum and the priest Clarus stand in Optatus's own narrative (Against the Donatists III.4), a hostile writer's account; no Donatist petition text stands at that locus. This world's own story inventory named the passage but did not build it into a story, because the reputation of these two men is sharply contested between the title Optatus reports for them and his hostile reading." Class: contradicted (the passage is Optatus's own Book III narrative, not a Donatist petition in the appendix; the priest is "Clarus"). Passage: cic/texts/optatus_against-the-donatists.txt, lines 1996-2016, Book III ch. IV, "An account of violent deeds done by Donatists against Donatists": "in their insanity called Axido and Fasir 'Captains of the Saints'" (line 2002); "they are said to have written to Taurinus" (2006); "In the district round Octavum a large number were put to death ... the priest Clarus in the district of Subula" (2010).
- Same field. OLD: "The passage has not been read directly by this compilation step; it is carried at the specificity the inventory itself established and no further." NEW: removed. Class: unsupported (stale; the passage was read for this pass, lines above).
- `sources[0].locus` (Optatus): "the priest Clarius" to "the priest Clarus", and lines added "(cic/texts/optatus_against-the-donatists.txt, lines 1996-2016)". Printed and checked: line 1996 is the ch. IV heading, line 2010 holds Octavum and Clarus.

## Checked and left as it is
- `bridge_line` s1 "Two named leaders of the Circumcellions": Optatus III.4 (lines 1998-2002) names them as heads of the bands the second Donatus summoned; fair.
- s2 "Their followers are said to have called them captains of the saints": line 2002, "men of this sort ... called Axido and Fasir 'Captains of the Saints'" and "these fellows, who boasted that they were 'Captains of the Saints'". Supported (lowercase rendering, no quotation marks).
- s3 "The hostile writer who names them describes a reign of terror": line 2002, "A reign of terror was established." Supported.
- s4 "No word from their own side tells which is true": searched all 19 vendored files named by don source records for "Axido|Fasir". Hits only in Optatus (English, Ziwsa Latin, the Optatus excerpt in PL8 lines 2136 and 2235, PL11 lines 72074 and 91176) and Monceaux tomes 4-6 (later teller). No word of Axido, Fasir or their followers stands anywhere. Optatus reports (line 2006) that Donatist bishops "are said to have" written to Taurinus against such men; that is Optatus's report of the bishops, not a word from the side of Axido and Fasir. Left as fair.
- `divergence_note` last sentence (existence settled by law, character not): CTh 16.5.52, cic/texts/theodosianus-16_mommsen-meyer1905.txt, lines 87872-87882, "circumcelliones argenti pondo decem". Supported. Codex locus ("the only rank in the schedule assessed in silver rather than gold") checked against the same lines: every other rank is "auri pondo". Supported.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
narratable: false IS THE POINT OF THIS RECORD, and it is a deliberate
restraint rather than a gap waiting to be filled. This world's own story
inventory found these names, named the exact lines they sit at, and
declined to build a story from them - not because the material is thin
but because building it well requires handling a contested reputation
more carefully than that pass could afford. That judgment is respected
here. No story record exists for them, and none should be improvised.

THE SPLIT THAT MUST BE HELD (don.core.donatism cautions item 4). The
Circumcellions' EXISTENCE is settled independently of hostile polemic:
imperial law fines circumcelliones ten pounds of silver, the only rank in
a graduated schedule assessed in silver rather than gold, from illustres
at the top down to plebei. Their CHARACTERIZATION is substantially the
product of that polemic. Attesting the first does not attest the second,
and a Representative must never let the legislation's confirmation of
the group's reality slide into confirmation of what its opponents said
about it.

THE SELF-DESIGNATION IS CONFIRMED ABSENT. The name agonistici, given as
what these people called themselves, is confirmed absent from the
imperial legislation, and the passage in Augustine that is supposed to
supply it remains unidentified. It should not be offered as attested.

FREND'S THESIS IS CONTESTED, NOT SETTLED (don.core.donatism cautions
item 3). The native-social-protest reading of this world's rural strength
and of the Circumcellions is the most contested single argument in this
world's source base, with named counterpoints, and is flagged for
second-opinion review before it supports any specific claim. It supports
none here.

WHY A JOINT RECORD. The two names appear together and nothing
distinguishes them in what survives; separate records would assert a
distinction the evidence does not make.
```

## Not settled
- `dates.display` (a dates field this pass does not change) still says "named in a Donatist petition reproduced in Optatus's appendix material, alongside the Octavensis killings and a priest named Clarius". The passage is Optatus's own III.4 narrative and the priest is Clarus (cic/texts/optatus_against-the-donatists.txt, lines 1996-2016). For the project lead.
- `names[1]` scholarly form "(fl. c. 340s, Numidia)": rests on Optatus placing them before the Macarian mission and on Monceaux tome 6 ("vers 340", line 21687). Dates rule: left.
- Records outside my set that still speak of Axido and Fasir "petition" material: `don.contested.circumcellion-character` (line 54, "the movement's own petition material naming them") and the body of `don.figure.donatus` (unchanged, so its body stays).

## Round 1 review fixes
- Review part 11 raised no finding that asks a change to this record; no other part's review names it. Record not changed in this round. Matters several records tell (1, 3, 6, 19) checked against its spoken fields: they agree.
