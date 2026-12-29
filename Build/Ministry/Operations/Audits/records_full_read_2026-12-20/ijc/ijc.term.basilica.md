# ijc.term.basilica: full read, 2026-12-20

Sentences read: 12 | supported+fair: 9 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 2 | held: 2

## Changes
1. `senses.informational`. OLD: "... under imperial and episcopal patronage - Rome's great basilica over Peter's shrine among the first - and the buildings whose possession could become the whole contest, as at Milan in 386." NEW: "... under imperial and episcopal patronage, and the buildings whose possession could become the whole contest, as at Milan in 386." Class: unsupported specific plus ranking ("among the first"). Held; see below.
2. `senses.evidential`. OLD: "These buildings are the part of this world archaeology can still touch - foundations, floors, and successor churches on the same sites; at Milan the record of a specific contested building meets the surviving fabric of the episcopal complex." NEW: "Eusebius tells what such a building was. Constantine's church at the Holy Sepulchre rose to a vast height. It had marble floors, a gilded roof, and long porticos on great columns. Ambrose uses the word for the buildings fought over at Milan. One was the Portian basilica outside the walls, and one the new basilica within them." Class: rests on modern archaeology, with no vendored text (also record-talk: "the record", "surviving", forbidden in `senses.evidential`). Passages: Eusebius, Life of Constantine III.35-37, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 65103-65145 ("a noble work rising to a vast height ... floored with marble slabs of various colors ... overlaid throughout with the purest gold ... two porticos on each side ... supported by columns of great size"; III.35, "porticos of great length"); Ambrose, Ep. XX.1, cic/texts/npnf210_ambrose-select-works-letters.xml, lines 41455-41458 ("not the Portian basilica, that is the one outside the walls, which was demanded, but the new basilica, that is the one within the walls, which is larger"). Exact loci added to both existing entries.
3. `use_note.status` reviewed to provisional. Body cut (below).

## Checked and left as it is
- plain_meaning, use_note.means: the churches Constantine paid for (Life of Constantine III.30, Constantine's letter to Macarius, npnf201 line 64957 on) and the Milan contest (Ep. XX).
- personal: the people held the church: Ambrose Ep. XX.24, npnf210 lines 41779-41782 (soldiers all round the basilica); Augustine, Confessions IX.7.15, npnf101 lines 13765-13766 ("The pious people kept guard in the church").
- translational second sentence ("the ordinary word for the great hall where the church met"): Ambrose's usage throughout Ep. XX.
- false_friend, quick_meaning: fair.

## Held claims
- "Rome's great basilica over Peter's shrine among the first". Searched: every vendored file of the world's source records (Eusebius HE and Life, Socrates, Sozomen, Theodoret, Ambrose, Leo, Chalcedon acts, Ammianus) for a church of Peter at Rome. Eusebius HE II.25 has the trophies of the apostles at the Vatican, and Ambrose's De Virginibus III.1 (in npnf210, line 38137) names "the Church of St. Peter" at Rome, but no text with a source record here says the church stood over the shrine or was among the first. Needed: an ancient text, with an ijc source record, that tells the building of St Peter's at Rome.
- The archaeology sentence (change 2). Needed: a vendored account of what is found at the sites; none of the world's files holds one.

## Confidence
None changed.

## Removed body (verbatim)
```
Rebuilt from the reviewed legacy lexicon (Doc_06 Tier 3;
Lexicon-Chunks/ijclex011_basilica.md), widened per this build's step-4
coverage work to carry the F5-E archaeological question (what would
archaeologists find - the material-culture evidence the legacy Doc_02
SS5 already registered: the Milan complex, Old St. Peter's), which the
legacy chunk's own retrieve-when did not yet serve. Material-culture
claims stay at the program level the sources support.
```

## Not settled
- Dates: "Milan in 386" (plain_meaning, informational, use_note.means). The vendored editor dates Ep. XX to 385 (npnf210 lines 700-705 and the Ep. XX heading); editor's, not ancient. Left as it is.
- `canon_cells` F5-E and `retrieval.retrieve_when` "what archaeology would show of this world's churches" were built for the archaeology sentence now held. The record now answers that cell only with Eusebius's description of the buildings. I left the retrieval line as it is; the project lead may want to drop it or find an archaeology source.
- `senses.translational` contrasts the ancient word with the papal title given to churches today. That is a statement about present usage, not about the world; no vendored text bears on it, and the horizon gate passes it. Left as it is.
- De Virginibus is in npnf210 but has no ijc source record (possible new source record).

## Round 1 review fixes

Review: ijc_full_read_review_round1_part2_2026-12-20.md.

- Finding 5 (non-blocking), applied as worded. `eusebius-vita-constantini` locus. OLD clause: "III.36-37 (npnf201 lines 65103-65145), the walls, floors, gilded roof and porticos of Constantine's church at the Holy Sepulchre". NEW: "III.35-37 (npnf201 lines 65097-65145), ..." (rest unchanged). Passage: cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, III.35, lines 65097-65100: "enclosed it on three sides with porticos of great length". I note that III.37 alone also supports "long porticos": lines 65131-65138, "two porticos on each side ... corresponding in length with the church itself ... supported by columns of great size". The wider locus covers both.
- Finding 7 (non-blocking): no fix asked; the informational sense reads correctly without a Roman example. Adding "such as the church of Peter the apostle at Rome" would add a claim, so not added (optional point). Listed for the project lead: npnf202 lines 45087-45090 (Sozomen IX.10), "he conducted her to the church of Peter the apostle".
- Brief shape ("none calls our years a window"). Field `senses.informational`. OLD: "The hall-form churches raised across this window under imperial and episcopal patronage, and the buildings whose possession could become the whole contest, as at Milan in 386." NEW: "These are the hall-form churches raised in our years under imperial and episcopal patronage. Who held such a building could become the whole contest, as at Milan in 386." Split in two because the field scored FK 14.2, FRE 41.6; now FK 8.0, FRE 63.8. No claim added or dropped; the date stays.
- Left for the project lead: `senses.translational` "the modern honor given to certain churches by the pope" ("modern" in translational; brief says leave). "Milan in 386" date. `canon_cells` F5-E and the retrieve_when line on archaeology. De Virginibus III.1 (npnf210 line 38137), no ijc source record.
- Dates: none to restore.
