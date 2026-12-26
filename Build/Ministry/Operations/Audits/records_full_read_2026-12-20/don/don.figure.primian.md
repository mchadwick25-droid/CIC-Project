Sentences read: 3 | supported+fair: 2 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 1 | held: 0

# don.figure.primian

## Changes
- `bridge_line`, sentence 1. OLD: "The primate of Carthage whom a rival council deposed and a larger one restored." NEW: "The primate of Carthage whom a rival council deposed and a larger one cleared." Class: stretch (an implied event: "restored" says he lost the see and got it back; no passage says he was ever out of it). Passage: Augustine, Letter 43, section 26, cic/texts/npnf101_augustine-confessions-letters.xml, lines 28354-28389: Maximianus "having gathered a faction of bishops, he pronounced sentence against Primianus in his absence, and had himself ordained as a rival bishop in his place"; "when Primianus was delivered by the other bishops of his communion in Africa from the sentence pronounced by the faction of Maximianus"; the faction of Maximianus was small "when compared with that of Primianus". On Baptism I.5.7 (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 10898-10918) tells the condemnation of the party of Maximianus by "their own Council" and its later restoration, and names "those Donatists who hold communion with Primianus".
- New `sources` entry for `don.source.augustine-donatist-correspondence` (kind vendored; not on the world's barred list; Letter 43 is read in full and in scope; 43.26 is that letter's section on the Maximianist council against Primian). Its `license: public-domain` copies the value other entries for this source carry in this world (for example `don.story.gesta-apud-zenophilum`).
- Body cut (below).

## Checked and left as it is
- Sentence 2, "At the great Conference of 411 he was named first of our seven pleaders." SUPPORTED. Gesta Collationis, I.148, the mandate read into the record, cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, lines 122188-122197: "... coepiscopis nostris" after "Primiano, Petiliano, Emerito, Protasio, Montano, Gaudentio, Adeodato" (OCR "Pri- iniano, Peliliano, Enierilo, Prolasio, Montan, Caudentio, Adeodato").
- Sentence 3, "Emeritus and Petilian did most of the arguing." FAIR SYNTHESIS. In the Gesta's speeches (lines 113000-131000), Petilian's and Emeritus's names stand far more often than Primian's; Primian speaks once ("Primianus episcopus dixit. Damus etiam", near line 125208). OCR makes exact counts loose, so the sentence stays as a general statement only.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
THE PRIMATE THROUGH THIS COMMUNION'S HARDEST INTERNAL PASSAGE AND ITS
FINAL PUBLIC ONE. The Maximianist schism is a rupture against him
personally: a council at Cebarsussi deposed him in 393 and set up a rival
primate, and a council at Bagai of three hundred and ten bishops
condemned that party in 394 and kept him. What followed - the reception
of two condemned Maximianist bishops without rebaptism or reordination -
is the sharpest internal tension in this world's whole record. See
don.story.bagai-reconciliation.

HIS SILENCE AT 411 IS A READING, NOT A FACT. His name heads the mandate
read into the transcript, so his authority is on the record; the
argument was carried by Emeritus and Petilian. Monceaux reads that as a
considered strategy of silence, in deliberate contrast to their advocacy.
That is a secondary judgment about a negative - a man not speaking - and
it is recorded here as Monceaux's reading rather than adopted as this
world's own account of his conduct.

THE WOMAN BEHIND THE SCHISM AGAINST HIM IS NEVER NAMED. Augustine
parallels her to Lucilla, by name, in the same paragraph, and leaves her
nameless - see don.figure.lucilla's own body note.
```

## Not settled
- Dates: `names` scholarly "(from c. 391/392; still primate in 411)" and `dates.display` ("about 391 or 392", "deposed by the council of Cebarsussi in 393 and vindicated by the council of Bagai in 394"). The years 393 and 394 and the place names stand in an editor's notes (npnf104 endnotes, lines 10836, 10909, 11510), not in Augustine's text. Left under the dates rule.
- The existing On Baptism locus says "the rival primate at Cebarsussi against him, and the reception afterward". On Baptism I.5.7, the only part in scope, does not name Cebarsussi or a rival primate; that claim now rests on Letter 43.26. I left the locus as it is (sentence unchanged by that entry).
- `confidence.divergence_note` (not voiced) rests on Monceaux's tome 6 reading of a "strategy of silence"; tome 6 is in scope for chapter headings only. Not voiced; the Monceaux `sources` entry already stood and was not touched.

## Round 1 review fixes
- Finding 2 (non-blocking, part 13): applied in other words (the reviewer's wording, with the passage's own word "restoration" and the exact lines added in the record's other loci style).
  - `sources[0].locus` (On Baptism entry). OLD: "the Maximianist affair - the rival primate at Cebarsussi against him, and the reception afterward". NEW: "On Baptism I.5.7 - the condemnation of the party of Maximianus, in the words of their own council, and their restoration afterward (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 10906-10910)". Class: unsupported specific in a locus. Passage: line 10906 "7. And yet this point ...", lines 10906-10907 "For the condemnation of the party of Maximianus, and their restoration after they had been condemned, together with those whom they had sacrilegiously, to use the language of their own Council," and line 10910 "baptized in schism, settles the whole question in dispute". Neither "Cebarsussi" nor a rival primate stands in Augustine's text; Bagai and "310 Donatist bishops" stand only in the editor's endnote 1157 (line 10909). The rival ordination rests on the Letter 43.26 entry.
- No spoken field changed. Matter 8: the bridge_line names no Cebarsussi, Bagai or reception by the council; agrees.
- For the lead (not acted on): `dates.display` (393, 394, Cebarsussi, Bagai rest on editor's notes); `divergence_note` ("reaches us", Monceaux reading).
