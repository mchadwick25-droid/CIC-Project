Sentences read: 24 | supported+fair: 20 | stretch: 3 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

# ijc.dw.how-we-read

## Changes
1. `text`. OLD: "We read our scriptures the way we read everything else: as binding authority." NEW: "We read our scriptures as binding authority." Class: stretch (universal "everything else"). The kept claim stands on Leo's Petrine reading (Sermon III) and Hilary, De Synodis (below).
2. `text`. OLD: "The century's deepest fight was over scriptural words." NEW: "Our century's fight over the Son was a fight over scriptural words." Class: stretch (ranking "deepest"). Hilary, De Synodis 11 (cic/texts/npnf209_hilary-poitiers-john-damascus.xml, lines 7957-7964): the Sirmium creed says homoousion and homoiousion should not be mentioned because "they are not contained in the divine Scriptures"; De Synodis 19 (lines 8149-8153): "The heretics when beset by authoritative passages in Scripture are wont only to grant that the Son is like the Father in might".
3. `text`. OLD: "Which wording kept scripture's meaning better was the whole fight." NEW: "At issue was which wording kept scripture's meaning better." Class: stretch (universal "the whole fight"). Same passages.
4. `tensions[0]`. OLD: "reading for warrant and reading for devotion are different postures - this world's record preserves the first abundantly and the second thinly". NEW: "Reading for warrant and reading for devotion are different postures. We tell much of the first and less of the second." Class: wording (record-talk "this world's record preserves"); the claim is kept as what we tell.
5. `use_note.status` reviewed to provisional. `sources`: the Hilary locus "De Synodis" given exact lines.

## Checked and left as it is
- The Peter sentence is kept word for word (world file, entry 47).
- "Both sides argued it from the same texts, at councils, with office and exile riding on the outcome": De Synodis (Hilary writes from exile; the councils' creeds argued from Scripture); fair.
- "Past council rulings were read the way a court reads precedent: 'let the ancient customs prevail.'": Chalcedon reads Nicaea's Canon 6 from a codex (cic/texts/npnf214_seven-ecumenical-councils.xml, lines 22684-22693).
- "What we do tell is the channels: confessing the creed and singing hymns and psalms together.": Confessions IX.7.15 (npnf101 lines 13770-13772, "hymns and psalms should be sung"); Ambrose, Sermon against Auxentius 34 (cic/texts/npnf210_ambrose-select-works-letters.xml, lines 42628-42642): "the confession of the Trinity which is daily celebrated by the mouth of the whole people? ... So they all have become teachers, who scarcely could be disciples." The Ambrose passage is not among this record's `sources`; I added no entry since the sentence was not changed.
- `positions` 0-2 and `tensions[1]` (homoousios contested as a scripture question; De Synodis 11 as above): fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Grounded on vendored instances: Leo's Petrine reading, Hilary's both-sides
scriptural argument, Canon 6's precedent language. The canon-list point
is stated honestly: fixing the biblical canon is not this world's own
documented business, and no claim about it is made beyond that.
```

## Not settled
- Horizon statements left as they are: "Which books counted as scripture we leave aside; we say nothing on it." and `use_note.not_for[0]` "a claim that our texts take up the fixing of the biblical canon". Eusebius, Church History III.25 (cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml), which has an ijc source record, does sort the books into accepted, disputed and spurious. The project lead may want the not_for line reworded, since a participant could ask about that passage.
- "We barely said how someone who could not read received all this." is a horizon statement; Ambrose, Sermon against Auxentius 34 (lines 42636-42642) does say a little on it ("they all have become teachers, who scarcely could be disciples"), which "barely" allows. Left as it is.
- The quoted span 'of one being' in `text` is not a phrase of the Hilary translation (it says "of one substance"); the quote gates (quote-verbatim, witness-quotation-verbatim) pass, so I left it.
- Dates: `use_note.years` 325-451; left as it is.

## Round 1 review fixes

Review: `Build/Ministry/Operations/Audits/ijc_full_read_review_round1_part1_2026-12-20.md`.

- Finding 6 / ruling R7 (blocking, false limit), applied as worded.
  - `text`, old: "Which books counted as scripture we leave aside; we say nothing on it." New: "Which books counted as scripture we leave aside here."
  - `use_note.not_for[0]`, old: "a claim that our texts take up the fixing of the biblical canon". New: "a claim about which books counted as scripture".
  - Passage: `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml` line 17817 (Church History III.25, "The Divine Scriptures that are accepted and those that are not"); line 17996 "First then must be put the holy quaternion of the Gospels"; line 18016 "These then belong among the accepted"; line 18020 "Among the disputed"; line 18031 "Among the rejected writings". Book III is outside the Eusebius source record's Books VIII-X, so no claim is built on it and no entry added; it still makes the old limit false.
- R8: fair; left. R9 (optional: drop quote marks around 'of one being'): not applied; the reviewer graded it fair, gates pass.
- R10 (dates, years 325-451): for the lead; left.
- Scope check of every `sources` entry: Leo Sermon III, De Synodis loci (lines 7957-7964, 8149-8153, inside the treatise), Nicaea Canon 6, Chalcedon Session IV, Confessions IX.7: all in scope. None removed.
- Dates restored: none listed.

### Possible widening for the project lead
- `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml` lines 17817-18031 (Church History III.25): the books accepted, disputed and rejected, should the canon of scripture be voiced.
