# don.dw.the-word-catholic-and-no-door-today

Sentences read: 33 | supported+fair: 25 | stretch: 3 | unsupported: 1 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 9 | held: 1

## Changes
1. `text`. "Both churches in every African town claimed it." to "Both churches claimed it." Stretch (universal).
2. `text`. "So we called them Caecilianists instead" to "We called them Caecilianists instead". Stretch (added causal link to the 411 ruling; the name is older: Passio Donati VIII "persecutionis etiam Caecilianensis", cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt lines 535-536; Petilian "in the name of Caecilianus", cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml line 19108).
3. `text`. "it is reported that we cut him off, and we never received him back." to "it is reported that we cut him off." Unsupported specific (OG-31). Contra ep. Parm. I.1, cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt lines 2168-2186, gives the letter and the reported condemnation ("perhibent"), nothing about reception.
4. `positions[3]`. "Our one dissenting interpreter was cut off and never taken back" to "Our one dissenting interpreter is reported to have been cut off". As item 3.
5. `tensions[0]`. OLD: "the counter-pun on catholicus reaches this telling through a modern editor's annotation of a sermon whose own full Latin has not been read here, and is attributed to that editor rather than voiced as ours". NEW: "the turn on the word catholica is one preacher's line in a single sermon, not a teaching we set down". Contradicted: the turn is the sermon's own (OG-34). Passage: Passio Donati XI-XII, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 626-651 ("ut eam vulgo dici fecisset catholicam, ubi impune committitur quicquid publico jure damnatur"). Passio locus rewritten.
6. `tensions[1]`. "in the harshest terms available" to "in harsh terms" (ranking); readability rewrite of the same line.
7. `tensions[2]`. OLD: "the absence of a documented descendant is a finding about the record rather than a demonstration that nothing survived". NEW: "we cannot show a line from us to any church today. That is a limit of what we can show, not proof that every one of us was gone". Record-talk.
8. `use_note.status` reviewed to provisional.
9. Passio Donati locus (above).

## Checked and left as it is
- Petilian and Marcellinus at the 411 conference: Gesta Collationis I.92-94, cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, lines 127508-127529 ("Ante causam inane nomen est illis ... Tum demum obtinebit hoc nomen qui fuerit inventus esse Christianus"; "Certum est post habitum conflictum eos Catholicos nuncupandos, apud quos veritas fuerit deprehensa ... formam necesse habeo sequi praeceptionis augustae"). Supported.
- The preacher's turn of the word ("named the place where wrong is done and nobody is punished"): lines 626-651 above. Fair rendering.
- Condemned by 310 bishops, driven out by judges and troops, two bishops received back: Answer to Petilian III.39.45, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml line 18842; I.10.11 (Felicianus and Praetextatus), lines 15502-15512; On Baptism I.5.7 (condemnation and restoration), lines 10903-10912. Supported (the record's own On Baptism locus carries no count; see Not settled).

## Held claims
- "and we never received him back" / "never taken back". Searched Petschenig (Contra ep. Parm.), npnf101, npnf104 and the Burkitt edition. Needed: an ancient passage that Tyconius sought or was refused readmission.

## Confidence
None.

## Removed body (verbatim)
```
Closes F3-T. The "is there a church today" variant is answered
negatively and carefully: `don.core.donatism`'s own horizon states that
"No continuous line to any present-day communion is documented at any
point, and this world's own Living Tradition Status is not confirmed" -
a statement about the record, which this witness reproduces as a
statement about the record rather than upgrading into a claim of
extinction.

The `catholicus` material is `don.term.catholicus` and
`don.story.conference-of-carthage-411`; the pun is carried with the same
attribution hedge the term record insists on ("reported by a modern
editor annotating a sermon whose own full Latin this build has not read
... should be attributed that way if it is used").

The "denominations" variant is answered with the two documented cases of
this communion meeting difference - the Maximianists and Tyconius - and
the answer names the inconsistency between them rather than resolving it.
```

## Not settled
- The count "three hundred and ten" stands in Augustine's text (Answer to Petilian III.39.45), but this record's only Augustine entry is On Baptism, whose Book I.5 gives no count (310 is in an NPNF endnote there). Left; the lead may want the Petilian locus added.
- Tyconius: the reported condemnation rests on Contra ep. Parm. I.1, a source scoped as presence only. Possible widening.
- Dates: `use_note.years`. Left.
- `positions[0]`, `positions[1]` fail readability at base; unchanged.
- `confidence.divergence_note` (not spoken) still says the pun rests on a modern editor's annotation; build field, now contradicted by OG-34; left for the lead.

## Round 1 review fixes

Non-blocking 3, applied in other words. `positions[3]`. OLD: "Our one dissenting interpreter is reported to have been cut off". NEW: "A man among us who dissented is reported to have been condemned by our council". The reviewer's "A dissenting interpreter of ours is reported to have been cut off" was fine in substance; I said "condemned by our council" to match matter 2 and Contra ep. Parm. I.1 ("concilio eorum perhibent esse damnatum", Petschenig line 2184), and shortened it to pass readability (FRE was 58.4).
Part 1 reviewer ("would not stop preaching") and matter 2, applied. `text` para 2. OLD: "When one man among us would not stop preaching that the church was spread over the whole earth, it is reported that we cut him off." NEW: "One man among us preached that the church was spread over the whole earth. Our bishop wrote to rebuke him and warned him not to dare. A council of ours is reported to have condemned him." Passage: Contra ep. Parm. I.1, cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt lines 2182-2187 ("epistulae itaque Parmeniani quam scripsit ad Tychonium reprehendens eum, quod ecclesiam praedicaret toto orbe diffusam, et ammonens ne facere auderet"; "postea uero etiam concilio eorum perhibent esse damnatum"). Parmenian's rebuke is his own act, within the source record's licence. No `sources` entry added for it (not required by a blocking finding); the condemnation clause stood before without one.
Non-blocking 7, applied. New `sources` entry `don.source.augustine-answer-to-petilian`, locus "III.39.45, the followers of Maximianus condemned by a council of 310 bishops, driven from the basilicas, and later received back with those they had baptized (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 18842-18844)", license `public-domain` (copied from the other don entries for this source). Source record kind: vendored; not on the world file's barred list.
Matter 8 checked: the text has "we" condemn in council and "then took two of its bishops back"; it does not make the council receive them. Left.
`divergence_note` on the pun ("rests on a modern editor's annotation"): against OG-34; not edited by the pass; left for the lead.

## Round 2 review fixes (applied by the build thread)

- OLD "lines 18842-18844" NEW "lines 18842-18845" Passage: npnf104 line 18845 holds "were yet again received with all honor by you, together with those whom they had baptized ... without any question respecting their baptism".
- Each change answers a round 2 recheck finding for this record; the recheck file names the passage opened for it.
