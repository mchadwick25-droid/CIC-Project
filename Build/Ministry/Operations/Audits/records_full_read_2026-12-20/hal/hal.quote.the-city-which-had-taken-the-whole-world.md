Sentences read: 8 | supported+fair: 6 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 1 | held: 0

## Changes
- `modern_lens_note`, first sentence. OLD: "This is the closest thing this world has to a dated turning point, which is why it answers a question about being born again or made new: the conversion this world can date is not an individual's but an age's." NEW: "Jerome heard this as news from the West. For him it was the fall of the city that had taken the whole world. It was a turn for a whole age, not for one soul." Class: STRETCH (ranking "closest thing ... to a dated turning point", and a universal "the conversion this world can date"). Jerome gives no year for the sack; the years 408 and 410 at this place are the editor's endnotes (lines 26316-26317, 26323-26324), and other letters of ours fix other turns (for example Paula's death in Ep. 108). Decided by Ep. 127 sec. 12, cic/texts/npnf206_jerome-principal-works.xml, lines 26314-26325: "a dreadful rumour came from the West" ... "The City which had taken the whole world was itself taken". The last sentence of the note ("A reader should notice Jerome is dictating ...") is kept: "as I dictate, sobs choke my utterance" (26320-26321).
- `use_note.status`: reviewed to provisional (a spoken field changed).

## Checked and left as it is
- `text` matches the file (lines 26320-26325, endnote markup aside).
- `modern_rendering`: faithful ("nay more" rendered "Worse").
- `use_note.means`: "dictating ... at Bethlehem": fair; Ep. 127 sec. 12 places Jerome in "Jebus" (26314) and our letters place him at Bethlehem (Ep. 108 sec. 14, lines 21405-21411).
- `not_for[0]` "Jerome wrote from news of a sack he did not see": "a dreadful rumour came from the West" (26315).
- `not_for[1]`: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Opened for F4-T, served by hal.dw.practices alone, which cites this locus for "the
fall of Rome heard as judgment" and had nothing quotable.

The cell's canon question is "were you born again - is that how you'd put what happened to you?"
and this world's own answer is oblique: the sharply dated turn it actually records is the sack of
a city, not a change in a soul. That obliqueness is the answer and the record says so rather than
supplying a tidier one.
```

The body held no sentence that only cites the passage (no `cic/texts` path), so nothing of it was kept; `engine/m1/tests/test_quote_verbatim.py` passes (83 passed) after the change.

## Not settled
- Not settled: dates. `use_note.means` "dictating in 412": the year rests on the NPNF headnote (line 25944); kept under the dates rule. The locus's "by Alaric in 410" is unvoiced.
