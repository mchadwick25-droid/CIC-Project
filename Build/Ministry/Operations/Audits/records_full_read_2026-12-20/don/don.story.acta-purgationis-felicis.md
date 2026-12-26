Sentences read: 42 | supported+fair: 35 | stretch: 3 | unsupported: 1 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 0 | changed: 6 | held: 1

# don.story.acta-purgationis-felicis

## Changes
1. `text`, first sentence. OLD: "The whole schism turns, at its root, on a single accusation: that Felix, ..." NEW: "Our case against Caecilian turns, at its root, on a single accusation: that Felix, ..." Class: stretch (ranking/universal; Optatus gives the schism several causes). Passage: cic/texts/optatus_against-the-donatists.txt, Book I ch. XIX, line 211 ("the Schism was brought to birth by the anger of a disgraced woman, was fed by ambition, and received its strength from avarice") and line 217 ("Nothing could at that time be got up against him by all these enemies of his; they imagined, however, that he might be blackened by his Consecrator being falsely alleged to have been a Betrayer"). The milder claim (our case against Caecilian) stands on line 217. New `sources` entry added for don.source.optatus-against-the-donatists (I.19 and I.27; license copied from that source's other entries, public-domain).
2. `narrative_tier_justification`. OLD: "a forged-letter confession under threat of torture" NEW: "a confession, under threat of torture, to adding false lines to a genuine letter". Class: stretch (open item: Ingentius as a forger of a letter). Passage: cic/texts/optatus_against-the-donatists.txt, Appendix I (Acta Purgationis Felicis), lines 5663-5705 (Caecilianus at line 5669, Ingentius at 5705): Caecilianus "As far as this. The rest is a forgery" and Ingentius "I have sinned. I did add to this letter, through my grief on account of Maurus my guest."
3. `absent_detail`. OLD: "Nothing tells us what Felix himself said, or what Ingentius said before the threat was made. No account of this inquiry from our own side exists at all - not a defense of the accusation, not a challenge to the proceeding, not an explanation of who sent Ingentius or on whose authority." NEW: "Felix himself does not speak in this inquiry. Ingentius said that no one sent him, and we are not told what his later questioning found. We tell little of how our own side answered the inquiry." Class: false limit (three parts). (a) Ingentius spoke before the threat: Appendix I, lines 5595-5631 ("No one sent me", the Maurus story, "let Augentius also be called"). (b) "who sent Ingentius": line 5609, "No one sent me." (c) "no account ... from our own side ... not a challenge to the proceeding": contradicted by passages outside this record's sources (see Possible widening), so softened to what we tell. Felix's silence checked: he never speaks in the Acta (lines 5485-5770). "Later questioning": line 5785, the proconsul commits Ingentius to gaol "for stricter examination"; the Acta end there.
4. `modern_contrast`. OLD: "...That is a real reason to hold the finding loosely, and it is not the reason our own tradition eventually gave for holding it loosely - which was, rather, that the wider traditio dispute involved far more people and incidents across that founding decade than this one proceeding settles, and that the principle at stake did not stand or fall on one man's case. Both things can be said at once. What cannot honestly be said..." NEW: "...That is a real reason to hold the finding loosely. What cannot honestly be said is that the inquiry found in our favor." Class: unsupported (a reason our tradition gave, found in no vendored passage). Held; see below.
5. `use_note.not_for`, line 2. OLD: "a claim that anyone can show an account of the inquiry from the Donatist side" NEW: "a claim about how our own side answered the inquiry". Class: false limit forced by the guard (see widening passages).
6. `use_note.status` reviewed to provisional (spoken fields changed).

## Checked and left as it is
- Constantine ordered the inquiry; Aelianus heard named witnesses (Alfius Caecilianus, Claudius Saturianus, Superius, Ingentius): Optatus I.27, line 299; Appendix I, lines 5485-5541.
- Ingentius a town councilor: Appendix I, line 5745 ("I am a decurion of the Ziquenses").
- The letter read aloud; closing lines not dictated: lines 5559-5577 and 5663-5687.
- Under threat of torture he admitted adding to the letter out of grief over Maurus: lines 5699-5705.
- Apronianus's charge of travel through Numidia and Mauritania; Ingentius denied Numidia: lines 5715-5735, and line 5593 ("sent by the other side as ambassador through Mauritania and Numidia").
- "With the forgery exposed" in `text`: the Acta's own word, line 5663 ("The rest is a forgery") and the proconsul's "Is it then certain that the letter is a forgery?" (line 5769) Left.
- The ruling: line 5785 ("it is manifest that Felix the holy Bishop has been cleared ... since no one has been able to prove anything against him").
- `telling`, `tellable_as`: every sentence checked against the same lines; no change.

## Held claims
- `modern_contrast`: "it is not the reason our own tradition eventually gave for holding it loosely - which was, rather, that the wider traditio dispute involved far more people and incidents across that founding decade than this one proceeding settles, and that the principle at stake did not stand or fall on one man's case. Both things can be said at once." Searched: optatus_against-the-donatists.txt (Book I, Appendix I), the Petschenig volume (Contra ep. Parm., grep "Aptug/Felicis"), npnf101 letters, npnf104, pl11. No passage gives this as our tradition's reason. What is found (out of scope) goes the other way: our side said Felix was convicted (Contra Cresconium III.80) or that Caecilian's case stayed open (Breviculus III). Would need a vendored, in-scope passage giving our side's reason.

## Confidence
None.

## Removed body (verbatim)
No body text.

## Not settled
- Not settled: dates. `use_note.years` 314 to 315 and the source locus "(314/315)" rest on the editor's introduction (line 5471, "The date is a.d. 314"). Left under the dates rule.
- `divergence_note` says the proceeding "is preserved inside Optatus's own appendix" (build field, not changed).
- Possible widening for the project lead:
  - Augustine, Contra Cresconium III.80, cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 50448-50456: the Donatist Cresconius said Felix of Aptunga was convicted of betrayal in the proconsul's court ("Felicem Aptugnensem commemorasti in iudicio proconsulis ab Ingentio nescio quo de traditione conuictum"). Contra Cresconium is presence-only in this world.
  - Augustine, Letter 88.4, cic/texts/npnf101_augustine-confessions-letters.xml, lines 36600-36630: the Donatist Maximus alleged Ingentius was racked for claiming to be a decurion, and the Donatists "day after day persist in their complaints". Letter 88 is outside the correspondence source's read letters (43, 87).
  - Augustine, Breviculus collationis III, Petschenig volume, lines 65915-65932: at 411 our bishops read Constantine's letter to Probianus to argue that Caecilian's case was still open after this inquiry. No source record in this world covers the Breviculus.

## Round 1 review fixes

Review: don_full_read_review_round1_part14_2026-12-20.md.

- Finding 1 (blocking), `text`, first sentence. OLD: "Our case against Caecilian turns, at its root, on a single accusation: that Felix," NEW: "At the root of our case against Caecilian lay an accusation: that Felix," Applied as worded. Passage: cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt, lines 2144-2148 (Acta Saturnini): "idoneum sceleris sui ministrum diaconum suum elegit Caecilianum; idemque lora et flagra cum armatis ante fores carceris posuit" (a second charge against Caecilian himself, in a text with a source record here, marked contested); Optatus I.19, cic/texts/optatus_against-the-donatists.txt line 217: "Nothing could at that time be got up against him ... they imagined, however, that he might be blackened by his Consecrator being falsely alleged to have been a Betrayer" (the consecrator charge as the one raised at that hour). No new sentence rests on the Acta Saturnini; it only removes the universal "a single".
- `retrieval.retrieve_when` still says "the root of the whole dispute"; retrieval is not edited; for the project lead.
- Dates to restore: none. `divergence_note` "is preserved inside Optatus's own appendix": build field, for the project lead.
