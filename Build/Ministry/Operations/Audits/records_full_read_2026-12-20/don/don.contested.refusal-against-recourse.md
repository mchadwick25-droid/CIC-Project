# don.contested.refusal-against-recourse

Sentences read: 26 | supported+fair: 23 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 3 | held: 0

Register etic; contested_claim. The `claim` is voiced as the contested position and was graded as that position; its three facts stand: 313 (Anulinus's relatio, cic/texts/optatus_against-the-donatists.txt, lines 7330-7338), 361 (Answer to Petilian II.93.205, npnf104 lines 17719-17725, "why did you seek to recover the basilicas from him?"; Optatus II.16, lines 1063-1065, their petition to Julian to return), and the 390s (Answer to Petilian II.58.132, npnf104 lines 17024-17029, "making use of the edicts of the proconsul to expel your schismatics"). Its sentences "We name these three turns ... Naming it was never thought to require closing it" are the position the record contests; `held_against[0]` already says the frame is the build's. Left as they are.

## Changes

1. `held_against[2]`. OLD: "The 313 petition arises alongside the rigorist rupture rather than decades after it, so this is not a principle later compromised under pressure but a principle and its exception entering the record together". NEW: "The 313 petition arises alongside the rigorist rupture rather than decades after it, and Optatus tells it before he tells Donatus's retort that states the refusal, so the turn to the emperor is on record from the start, not as a principle later compromised under pressure". Class: stretch (the principle is not on record in 313; its stated form, Donatus's retort, comes in Optatus III.3, after the events of Book I). Passages: Optatus I.22-27 and Appendix XII (lines 7330-7338); III.3 (lines 1900-1904).
2. `held_against[4]`. OLD: "No account of the tension from this side survives at all. There is no Donatist chronicle, administrative record, or documentary self-defense of any of these acts, so nothing in the record shows this communion reasoning about the gap, defending it, or noticing it". NEW: "No account of the tension from this side survives. There is no Donatist chronicle, administrative record, or written self-defense of any of these acts in this communion's own words. Augustine reports only that at the 411 Conference its bishops boasted that their fathers had accused Caecilian before the emperor; nothing in the record shows this communion reasoning about the gap between refusal and recourse". Class: false limit (partial): Letter 185.6, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 19376-19381 ("they even venture to make it a matter of boasting that their fathers had laid a criminal indictment against Cæcilianus before the emperor").
3. `divergence_partners[1]`. OLD: "this claim rests its own frame on a single reported retort inside a hostile work". NEW: "this claim rests its own frame on reported words inside hostile works". Class: stretch (Petilian's question about the kings of this world is a second such utterance; Answer to Petilian II.92.202, npnf104 line 17610).
4. `sources`: Optatus appendix and Letter 185 loci given exact lines; new entry `don.source.augustine-answer-to-petilian` for the Julian petition and the proconsul's edicts (the record cited only On Baptism for the 390s, whose passage lies in Book II, outside that source's scope). License copied from the world's other entries. `use_note.status` reviewed to provisional.

## Checked and left as it is

- `held_against[0]`, `[1]`, `[3]`: build-attributed readings and a fair description; left.
- `concedes`: supported (Anulinus's relatio in Optatus's appendix; the Maximianist recourse in Answer to Petilian II.58.132).
- `use_note`: fair.

## Held claims

None.

## Confidence

None.

## Removed body (verbatim)

```
Built for the Table Readiness Round from the cleared Doc_04 SS3.6 (candidate T1, classified Tensional
at SS4, its Repetition, Persistence and Interaction tests all PASS) and Doc_07 SS4 and SS6. Held for
don.gravity.refusal-against-recourse; associated-with recorded reciprocally on that gravity record in
the same pass.

WHY THIS IS A SEPARATE RECORD FROM don.contested.refusal-of-imperial-legitimacy. The two are not the
same contest and Doc_04 already keeps them apart, testing T1 before G5 so that G5's own Persistence
result can be qualified by a named tension rather than smoothed into an unqualified PASS. On the
Primary's own record the three recourse episodes are material held AGAINST the refusal, as an
opponent would hold them. Here the contested question is the further one: whether the build's own
name for the gap - principled exception rather than incoherence - is a reading the record supports.
Doc_04 SS3.6 answers that question honestly in the negative on the evidence, and this record carries
that answer rather than defending the more comfortable framing.

THE CLAIM IS STATED IN THIS WORLD'S OWN VOICE AND IS THEN NOT PROTECTED. That is the discipline a
contested_claim record exists for: the claim field says what this world holds, held_against says what
the record itself will not underwrite, and concedes does not retreat to a softer version of the claim.
The softer version - that the exceptions were minor, or late, or forced - is available and is not
taken, because the record does not support it: the earliest exception is founding, and the pattern
fits advantage exactly.

A NO-RELATIONSHIP FINDING CARRIED FROM THE GRAVITY RECORDS. Doc_04 SS6 states explicitly that T1 and
T2 have no demonstrated relationship - they operate on different axes, external state relations
against internal disciplinary consistency - and both gravity records carry that as a finding rather
than an oversight. No relation to don.contested.rigor-against-reception is declared here either, for
the same stated reason. canon_cells left empty, matching this world's records generally.
```

## Not settled

- Dates: "313", "361", "the 390s", `use_note.years` 313-399.
- The On Baptism entry's locus ("the 390s invocation ... against the Maximianists") rests on Book II.11-12, outside scope; left as it is.

## Possible widening for the project lead

- On Baptism II.12.17, npnf104 lines 11519-11527: "we cite the records of the proconsular province, where more than once they quoted the same Council to justify the exclusion of the followers of Maximianus from the basilicas". Outside scope.

## Round 1 review fixes

B1 (applied as worded, carried into every field; MATTER 1). Passages: Optatus I.25, cic/texts/optatus_against-the-donatists.txt line 285, "Yet Donatus thought well to appeal. To this appeal the Emperor Constantine replied"; Answer to Petilian II.93.205, npnf104 lines 17719-17725, "on your ancestors making their petition, Constantine had given an episcopal judgment both at Rome and at Arles; and yet the first of them you accused before him, from the other you appealed to him"; Letter 185.6, npnf104 lines 19376-19381, "even after the bishops had pronounced their judgment ... they brought him in person before the above-named emperor for trial".
- `claim`: OLD "We turned to imperial and proconsular machinery three times. In 313 we petitioned Constantine." NEW "We turned to imperial and proconsular machinery more than once. In 313 we petitioned Constantine, and after Rome and Arles we appealed to him again." OLD "We name these three turns." NEW "We name these turns."
- `held_against[1]`: OLD "finds that each of the three falls at precisely" NEW "finds that each of the turns it names falls at precisely" (the count is Doc_07's; kept attributed to it without a number).
- `held_against[3]`: OLD "Whatever else the three instances are," NEW "Whatever else these instances are,".
- `concedes`: OLD "Every one of the three instances is Documented" NEW "Every one of these instances is Documented".
- `divergence_partners[0]`: OLD "What this claim carries as three dated exceptions" NEW "What this claim carries as dated exceptions" (MATTER 1 consistency; the pass had edited divergence_partners[1] of this record, this is the count only).
- `use_note.means`: OLD "the three turns to imperial machinery" NEW "the turns to imperial machinery".
- `use_note.not_for[1]`: OLD "a claim that the three turns were opportunism all along" NEW "a claim that these turns were opportunism all along". `not_for[2]`: OLD "experienced the three instances as exceptions" NEW "experienced these instances as exceptions".
- `sources[0].locus` (Optatus appendix): OLD "the earliest of the three instances" NEW "the earliest instance".
- `sources[2].locus` (On Baptism): OLD "the third instance" NEW "another instance" (count word only; whether the entry, which rests on Book II outside scope, stays is the project lead's).
No sources entry added or removed. Readability of `claim` after the change: FK 6.9, FRE 61.8.
