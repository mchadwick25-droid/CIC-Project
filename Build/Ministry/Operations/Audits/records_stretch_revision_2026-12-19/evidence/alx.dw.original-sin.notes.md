# Notes: alx.dw.original-sin

## Removed body commentary
Verbatim body of the current record (to be relocated to a build log):

```
The F1-T cell (original sin / bread-and-cup / faith-alone questions
share the cell; eucharistia's senses carry the second, and the
faith-works question is answered inside the faith-to-gnosis material).
```

## What changed
- The record no longer says "We did not speak of guilt at birth". It now says the teachers did not all say how far the root wrong reached a newborn, and gives each voice: Origen (a newborn "has sin"; the church's apostolic tradition of baptizing little children; Comm. Rom. V.9 and Contra Celsum VII.50), Clement (how has a newborn who has done nothing fallen under Adam's curse; Strom. III.16), and Origen's other line (liable to sin once reason wakes; De Princ. I.3.6).
- Added the positive ground the old record asserted without a passage: Origen's Adam's-loins reading of Rom 5:12 (Comm. Rom. V.1) and Athanasius's account of death and corruption over the whole race (De Incarn. 4-5).
- Dropped "no one reached God unwounded", "What stayed constant was the direction", "The wound was real, universal, and inherited in its effects", and "The doctor's imagery outweighed the courtroom's". Physician and judge are now both given (Paed. I.2).
- "signs onto" / "ratified" replaced by what the passages say: free will (Preface 5) and liability to sin once reason shows good and evil (I.3.6).
- Kept "Origen wondered ... as open inquiry, not doctrine": his own words of reserve support it (II.8.4, I.6.1). Now also says what he wondered (whether the soul cooled and fell from a better state, II.8.3).
- Added a tension: Origen's two answers on infants (I.3.6 vs Comm. Rom. V.9 and C. Cels. VII.50).
- `use_note.not_for`: "original sin as inherited guilt" narrowed to the phrase; "which they received as custom" removed; added "a claim that all our teachers agreed about a newborn's sin".
- `use_note.years`: 180-254 -> 180-373, because Athanasius's De Incarnatione (in or shortly before 318, per its source record) is now a source. If the lead prefers to keep this record pre-Nicene, remove the Athanasius sentence from `text` and its source entry, and set years back to 180-254; nothing else depends on it.
- `use_note.status`: reviewed -> provisional.
- `retrieval`, `canon_cells`: unchanged. No `relations` or `claim_guards` keys in this record.
- Sources: origen-de-principiis and clement-paidagogos kept with precise loci; added origen-comm-romans, origen-contra-celsum, clement-stromateis, athanasius-de-incarnatione (all have alx source records; licenses public-domain as elsewhere in alx).

## Held claims
- "Our teachers spoke of inherited ... weakness": "weakness" as an inherited state was not found in the passages read (Comm. Rom. V.1, V.9; C. Cels. VII.50; De Princ. Preface, I.3, II.8; De Incarn. 3-5; Paed. I.2; Strom. III.16). Would need a passage naming an inherited weakness (as distinct from death and corruption). Dropped, not held for later.

## False limits corrected
- "We did not speak of guilt at birth" (text) and "...without speaking of guilt at birth" (use_note.means). Contradicted by Origen, Comm. Rom. V.9, `cic/texts/origen_commentarii-in-epistolam-ad-romanos-libri-1-5-lat_lommatzsch1836.txt` lines 24215-24218: "Numquid nuper editus par- / vulus peccare jam ?) potuit? Et tamen ! ?) habet peccatum, / pro quo hostia jubetur offerri; ἃ quo mundus negatur / quis esse, et!!) si unius diei fuerit vita ejus." (my English: "Could a child just born already have sinned? And yet it has sin, for which an offering is commanded, from which no one is said to be clean, even if his life be of one day.") and by Contra Celsum VII.50, `cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml` lines 59666-59668: "a sacrifice for sin was offered even for new-born infants, as not being free from sin." (Note: neither passage uses a word for "guilt"; Origen's words are "sin" and "stains of sin". The limit fails because the teachers did speak of a newborn's sin, not because they used the later term.)
- "a defined theology of infant baptism, which they received as custom" (use_note.not_for). Contradicted by Comm. Rom. V.9, same file, lines 24222-24226: "Pro hoc et ecclesia ab Apostolis / traditionem suscepit, etiam. parvulis baptismum dare. Scie- / bant enim illi, quibus mysteriorum secreta commissa sunt / divinorum, quod essent in omnibus genuinae sordes pec- / cati, quae per aquam et Spiritum ablui deberent" (my English: "For this the church also received from the apostles the tradition of giving baptism even to little children. For they to whom the secrets of the divine mysteries were entrusted knew that there were in all inborn stains of sin, which had to be washed away through water and the Spirit.") Origen calls it apostolic tradition and gives its reason.

## Confidence
- citation_specificity: B -> A. Every locus names a division and lines, read this session.
- verification_state: verified-via-authority -> verified-direct. Every remaining claim checked against vendored text in this pass. No quoted spans in spoken fields.
- evidentiary_weight: load-bearing -> load-bearing (unchanged).
- formation_confidence: Widely Accepted -> Documented. What the record now claims (who said what, and that they differ) is documented in the texts. The difference itself is stated, not hidden.
- divergence_note: null -> note on the disagreement, on Rufinus's mediation, and on the reviser's own English for the Latin-only passages. The original-language passages (Comm. Rom.; Strom. III) are the evidence; the record's English is a summary of them.

## New source record needed
None (all six sources have alx source records). Note that `alx.source.origen-comm-romans` says in its own body that the corpus map treats it as an original-language witness only and that a record citing it should say the Latin is Rufinus's and label English as a rendering. The draft's loci say "Rufinus's Latin"; the spoken text gives Origen's point in plain English without quotation marks.

## Sibling records repeating a changed claim (not edited)
- records/alx/term/alx.term.hamartia.md, plain_meaning: "The soul turned away from God and pointed at lesser goods: more a wound than only a debt owed or a law broken." and quick_meaning: "...a wound more than only guilt for breaking a rule." and use_note.means: "...more a wound than only a debt owed or a law broken." (same physician-over-courtroom ranking as "The doctor's imagery outweighed the courtroom's"; Paed. I.2 gives both)
- records/alx/term/alx.term.hamartia.md, false_friend: "guilt before a judge who requires payment" (sits close to the removed "did not speak of guilt" line; Clement calls the Word "judge", Paed. I.2)
- records/alx/term/alx.term.hamartia.md, senses.translational: "The penalty of death was real, but the need was to be turned back, not only forgiven." (fine as far as it goes; check it does not imply no teacher spoke of a newborn's sin)
- records/alx/doctrinal_witness/alx.dw.jesus.md, text: "His death is the doctor entering the sickness." (physician image only; not changed here, but the record set should not read as if the judge image were absent)

## Contested claim (proposal; not written)
A `contested_claim` record is warranted on "Is a newborn touched by Adam's sin?" Two vendored voices inside the window answer differently, and Origen answers both ways:
- Origen, Comm. Rom. V.9 (R 24209-24226) and C. Cels. VII.50 (A 59665-59672): a newborn has sin; infant baptism is apostolic tradition for inborn stains of sin.
- Origen, De Princ. I.3.6 (A 23704-23710): liability to sin begins when reason can tell good from evil.
- Clement, Strom. III.16 (C 36874-36882): a newborn who has done nothing has not fallen under Adam's curse; one conceived in sins is not himself in sin (said against those who call birth evil).
Both Origen works on the "has sin" side are in Rufinus's Latin (Romans) or Greek-based English (Contra Celsum), so the Rufinus caveat does not explain the split away.

## Open questions for the project lead
- Keep Athanasius (years to 373) or keep the record pre-Nicene (180-254)? See "What changed".
