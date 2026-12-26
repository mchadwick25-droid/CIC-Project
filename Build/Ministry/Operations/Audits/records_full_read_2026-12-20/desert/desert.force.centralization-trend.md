# desert.force.centralization-trend: full read notes

Sentences read: 4 | supported+fair: 1 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 2 | changed: 3 | held: 1

Fields read: `description` (2 long sentences), `manifestations` (2 items).

## Changes

1. `description`, first sentence (split for readability; claim and dates kept).
   OLD: "The broader trajectory of increasing conciliar and episcopal authority over monastic doctrine and practice continues well past this world's own c. 430 closing boundary, toward the Council of Chalcedon (451) and beyond, of which the Origenist controversy is one early instance."
   NEW: "A broader trend ran on past this world's own c. 430 closing boundary, toward the Council of Chalcedon (451) and beyond. Bishops and their councils claimed more say over what monks held and how they lived. The Origenist controversy is one early instance of it. Later tellers say that Theophilus, bishop of Alexandria, condemned Origen's books when monks pressed him. They say he then had synods of bishops condemn the books as well."
   Class: the part after this world's window rests on the standard chronology (see Not settled: dates). The old sentence failed the readability gate (FK 16.0, FRE 30.8); it now reads FK 6.6, FRE 70.9. The early instance is now given from a passage, voiced as later tellers.
   Passage: Socrates VI.7, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 17563-17690: the monks say "anathematize Origen's book"; Theophilus answers "I will readily do what you require"; he made Dioscorus bishop "by the exercise of his authority as bishop". Socrates VI.10, lines 17853-17900: Epiphanius "assembled a council of bishops in that island, he caused a prohibition to be therein made of the reading of Origen's works"; Theophilus "himself also assembled a great number of bishops" and "caused a like sentence of condemnation to be pronounced on the writings of Origen".

2. `description`, second sentence.
   OLD: "Not directly attested within this world's own closing boundary - this force names a trend this world's own participants could not have recognized as a completed pattern, since it continues past their own world's own span, rather than constructing an experience they could not have had."
   NEW: "Within this world's own span only such instances can be seen, not the whole pattern. This force names a trend this world's own participants could not have recognized as complete, since it ran past their span. It does not build an experience they could not have had."
   Class: false limit. "Not directly attested within this world's own closing boundary" is denied by Socrates VI.7 and VI.10 (above), which tell the episcopal and synodal condemnation of Origen's books inside the window. The narrowed sentence says only that the completed pattern cannot be seen within it.

3. `manifestations[1]` held (removed).
   OLD: "the later, more centrally governed, civically assertive federation model associated with Shenoute's White Monastery, explicitly excluded from this world's own core scope"
   Class: rests only on editors' text. Shenoute appears in this world's vendored files only in Robertson's editorial introduction to the Life of Antony (`cic/texts/npnf204_athanasius-select-works-letters.xml`, lines 30912, 30933, a note and a remark on "persons like Senuti") and in Budge's own introduction (`cic/texts/palladius_paradise-v1-syriac_budge1907.txt`, line 509). Neither calls it centrally governed or civically assertive, and both are modern editors.

Sources: added `socrates-historia-ecclesiastica` (kind vendored), Book VI chapters 7 and 10, with lines. The record had no sources.

## Checked and left as it is
- `manifestations[0]` "the Origenist controversy itself, as one early instance of a longer trend rather than an isolated event". Supported as an instance by Socrates VI.7 and VI.10; "longer trend" is the record's own frame.

## Held claims
- The Shenoute manifestation (searched every vendored file the desert source records name, for Shenout, Shenud, Schenut, Senuti and White Monastery; found only the two editors' passages above).

## Confidence
None changed. Note: `divergence_note` (not a spoken field) still names Shenoute and the 399-400 date; left as it is.

## Removed body (verbatim)
```
Re-derived from the prior build's cleared Doc_08 Cell 3A-ii. Named here
as context for this world's own closing synthesis
(desert.force.authority-tension-vulnerability), not claimed as having a
directly traceable formation impact on any specific gravity within this
corpus's own evidence base - no relations[] are declared for that
reason, matching Doc_08's own Layer 3 treatment ("named here as
context... not claimed as having a directly traceable formation
impact"). No dedicated source record exists in this corpus for the
general historical trend itself (as distinct from the Origenist
controversy, which desert.force.origenist-controversy covers with its
own registered source); this is general historical background, carried
via Doc_01 SS2.3 rather than a desert-corpus source record, matching the
Doc_01-routing discipline already applied at desert.force.martyrdom-unavailable's
own Layer-1 background citation - that record registers
desert.source.athanasius-vita-antonii for its own world's-own-experience
half and routes only general historical background to Doc_01 SS7; the
precedent being matched here is the routing, not an empty sources[],
which that record does not have.

kind: ending maps Doc_08's own Cell 3A (ending/external); the cell code
is carried in this record's own name, per the convention established
at desert.force.martyrdom-unavailable's own body note.

The parallel with desert.force.martyrdom-unavailable is the Doc_01-routing
of general background specifically, not an absent source registration -
that record's own sources[] is not empty.
```

## Not settled
- Not settled: dates. `description`: "c. 430 closing boundary" (the world's build boundary) and "toward the Council of Chalcedon (451) and beyond" rest on the standard chronology, not on a vendored ancient text with a source record here. Kept per the addendum.
- The trend after this world's window ("Bishops and their councils claimed more say ...", as it ran on toward Chalcedon) has no passage in this world's source records. `cic/texts/npnf214_seven-ecumenical-councils.xml` is vendored and holds the canons of Chalcedon (division "The XXX Canons of the Holy and Fourth Synods, of Chalcedon" at line 20611; not read further in this pass) but has no source record in this world. A possible new source record for the project lead.

## Round 1 review fixes
Review: `desert_full_read_review_round1_part5_2026-12-20.md`. No other review part names this record.

- Finding 3 (non-blocking), applied as worded. `description`. Old: "Later tellers say that Theophilus, bishop of Alexandria, condemned Origen's books when monks pressed him. They say he then had synods of bishops condemn the books as well." New: "Later tellers say that Theophilus, bishop of Alexandria, promised to condemn Origen's books when monks pressed him. They say he then had synods of bishops condemn the books." Passages: Socrates VI.7, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 17604-17609: "'I will readily do what you require: and be ye not angry with me, for I myself also disapprove of Origen's works ...' Thus he succeeded in appeasing and sending away the monks at that time"; VI.10, lines 17893-17897: "himself also assembled a great number of bishops. In that convention, pursuing the same course as Epiphanius, he caused a like sentence of condemnation to be pronounced on the writings of Origen". The locus already says "agreeing to anathematize" and is left as it is.
- Ruling (the sentence "Bishops and their councils claimed more say ..."): reviewer found it fair; no change.
- Finding 5 (non-blocking): `divergence_note` still grades the held Shenoute claim. Not applied: `divergence_note` is left for the project lead.
- Dates: none to restore; "c. 430" and "(451)" stand.
- Sources check: one entry, three keys; sound. Readability: `description` FK 6.7, FRE 70.2. Body already empty.
