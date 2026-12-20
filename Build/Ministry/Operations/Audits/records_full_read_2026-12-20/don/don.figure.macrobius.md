# don.figure.macrobius

Sentences read: 10 | supported+fair: 6 | stretch: 0 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 3 | changed: 2 | held: 0

Fields read: bridge_line (2), names (in-world and scholarly), dates.display (1), confidence.divergence_note (5), sources locus.

## Changes
1. bridge_line, first sentence. OLD: "A bishop who wrote to the church at Carthage about two of their number put to death." NEW: "The writer of a letter to the church at Carthage about two of their number put to death." Class: rests on an editor's text. The letter never calls Macrobius a bishop. Searched the whole letter in cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt (lines 1368-1935 and the second version, lines 2197-2610) for episcop-, sacerdo-, pastor: no hit about him. Its own close names him only as "beatissimi martyris Macrobi" (lines 1930-1932). The one vendored line that makes him a bishop is Mabillon's note (lines 1496-1497: "Hujus auctor Macrobius Donatista et suorum in urbe Roma occultus Episcopus, de quo Gennadius"), which is an editor reporting Gennadius, and it places him in Rome, not at Carthage. Gennadius is not vendored. Augustine's letters name a Donatist Bishop Macrobius of Hippo about 409 (npnf104 lines 10398-10412, NPNF prolegomena), a different setting that this record itself says is not identified with him.
2. confidence.divergence_note, first sentence. OLD: "Documented as author, office and audience - he names himself, names the congregation he is writing to, and writes close in time to what he describes." NEW: "Documented as author and audience - the letter's own heading and close name him and the congregation he is writing to, and he writes close in time to what he describes. His office is not stated in the letter." Class: unsupported (office; the name stands in the rubric and explicit, lines 1368-1371 and 1930-1932, not in his own sentences).
3. sources locus extended with the close: "its close urging the readers to hurry after the two, who wait with arms stretched out from heaven (monumenta-vetera-donatistarum_migne-pl8.txt, lines 1916-1932)".

## Checked and left as it is
- bridge_line, second sentence: "He ended by telling the readers that the two were waiting for them, and that they should hurry after them." Lines 1918-1921: "Tendunt ad vos e celo jam brachia, opperientes tempus quo vobis occurrant. Properate graviter, concurrite pertinaciter, exspectant vobiscum ... accelerate quantocius". Matches OG-32.
- "two of their number put to death": Isaac dies in prison of the beating (line 1628), Maximianus is sunk alive (lines 1742-1743); fair.
- "to the church at Carthage": explicit "ad plebem Karthaginis" (lines 1930-1931); Mabillon's note line 1509-1510.
- divergence_note: the supernatural elements as his interpretation; the OCR note (build talk, unvoiced field) left.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
ONE OF THE FOUR TEXTS THAT SPEAK AS US RATHER THAN ABOUT US
(don.core.donatism cautions item 2), and the only one of the four with a
named author writing in his own voice to a named audience. That is what
puts his letter on a different evidentiary footing from the two
anonymous Passiones beside it, and it is why the story compiled from it
is tiered differently from theirs.

THE CLOSING TURN IS THE FORMATION MECHANISM, NOT A FLOURISH. He is not
filing a report; he is preparing living people for the same thing. A
participant asking what a martyr story was actually for, pastorally, in
its own moment, should be handed exactly that sentence.

DO NOT CONFLATE HIM WITH THE MACROBIUS AUGUSTINE MENTIONS. Augustine
elsewhere names a Donatist bishop Macrobius moving about with crowds of
supporters; whether that is this man is not established anywhere in this
world's own documents, and no identification is asserted here.
```

## Not settled
- names (in-world) "Macrobius, our bishop, writing to his own people" and scholarly "Macrobius, Donatist bishop", and dates.display "bishop over the Carthage congregation he addresses": "bishop" rests only on Mabillon's note (Rome, via Gennadius), and nothing in the letter makes Carthage his own see. Names and dates fields are not changed by fixers. Whether the voice may call him bishop at all is for the project lead; the same claim stands across the world (see Records outside this set).
- Dates: dates.display "the Macarian repression of 347-348" and scholarly "fl. c. 347/348": the file header and Mabillon (lines 13-15 "348 CE"; line 1935 "ANNO DOMINI 348 aut 349", OCR "avt 249") are editorial. Left under the dates rule.
- The source record don.source.passio-isaac-et-maximiani carries "Donatist bishop" in its author line; not mine to edit.

## Records outside this set that still carry the corrected claim
- don.story.macrobius-letter: text "Macrobius, a bishop of ours"; telling "Our bishop Macrobius"; a build field "he identifies himself as bishop to the specific congregation" (false of the letter).
- don.story.macrobius-letter-isaac-maximianus: tellable_as "A bishop named Macrobius"; text "Macrobius, a bishop of ours".

## Possible widening for the project lead
None.

## Round 1 review fixes

- Finding 2 (blocking), confidence.divergence_note. Applied as worded. OLD: "Documented as author and audience - the letter's own heading and close name him and the congregation he is writing to, and he writes close in time to what he describes." NEW: "Documented as author and audience. The letter's close names him and the congregation he is writing to, and he writes close in time to what he describes." Passage: cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt. The heading naming him (lines 1368-1371, "PASSIO MAXIMIANI ET ISAAC DONATiSTARUM AUCTORE ... MACROBIO.") is the printed editor's title; the manuscript's own heading, lines 1380-1381, reads "Incipit Passio SS, Martyrum Isaac et Maximiani, quie est 7 kal. septembris." and names neither. Mabillon's note, lines 1509-1511: "Scripserat autem Macrobius banc epistolam ad plebem Cartliaginis , ut ex fine hujus iustrumenti constat." The close, lines 1930-1932: "Explicit (8) epistola beatissimi martyris Macrobi ad plebem. Karthaginis de passione martyrum Isaac. et Mazimiani."
- Finding 4 (non-blocking): the homonym guard against the Macrobius Augustine mentions went with the body by rule. A figure record has no guard field, and adding one elsewhere would be new content. Left for the project lead.
- Finding 5 and ruling: in-world name "Macrobius, our bishop, writing to his own people", scholarly "Donatist bishop", dates.display "bishop over the Carthage congregation he addresses", and the 347-348 dates. `names` and `dates` fields; left for the project lead, not changed.
- Body: already empty; no change.
