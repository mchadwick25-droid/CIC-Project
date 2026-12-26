Sentences read: 4 | supported+fair: 3 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 1 | held: 0

# hal.figure.fabiola

Fields read: bridge_line (2 sentences), dates.died, dates.floruit.

## Changes
1. bridge_line sentence 2. OLD: "She founded that work in Rome and never lived at Bethlehem" NEW: "She founded that work in Rome. She stayed with us only a short time, then went home to Rome" Class: FALSE LIMIT ("never lived at Bethlehem" denies the stay Ep. 77 tells). Ep. 77 sec. 7, cic/texts/npnf206_jerome-principal-works.xml, lines 17586-17589 (div v.LXXVII): "Suddenly she made up her mind ... to take ship and to come to Jerusalem. Here she was welcomed by a large concourse of people and for a short time took advantage of my hospitality." Sec. 8, lines 17625 and 17662-17668: "Whilst I was in search of a suitable dwelling for so great a lady ... Fabiola ... returned to her native land ... to bestow upon the poor before the eyes of Rome".
2. sources: the Ep. 77 locus now names the exact lines (sec. 6, 17539-17544; sec. 7, 17586-17589; sec. 8, 17662-17668).

## Checked and left as it is
- "the Roman woman who divorced and married again, did public penance": Ep. 77 secs. 3-5.
- "and then spent her fortune bringing the sick in from the streets": sec. 6, lines 17539-17544 ("sold all that she could lay hands on of her property ... She was the first person to found a hospital, into which she might gather sufferers out of the streets").
- "She founded that work in Rome": fair; sec. 6 "Even Rome was not wide enough for her pity" (line 17579) and sec. 8 "before the eyes of Rome".

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Time-limited and Rome-based by the record's own finding: a genuine node in
the network's patronage and charitable dimension, never smoothed into
equivalence with Paula's or Eustochium's Bethlehem residency. Everything
rests on Ep. 77 (the hospital included - later tradition depends on
Jerome). Her divorce-and-remarriage history, and the community's reception
of her after public penance, is this world's most direct material for the
divorce/remarriage identity-collision cell - handled at
hal.dw.marriage-ending. Death year contested
(hal.contested.chronology).
```

## Not settled
- dates.died "399 or 400 - contested; this record does not pick" is record-talk in a participant-facing field; dates.floruit "visited Bethlehem in 395" rests on the editor. `dates` may not be changed by rule.

## Round 1 review fixes
- Part 8 finding 4 (non-blocking), declined. The finding says "sold" stands on line 17538, outside the range 17539-17544. It does not. `grep -n` and `sed -n '17539p'` on cic/texts/npnf206_jerome-principal-works.xml give line 17539: "pierre à pierre-Goelzer.</p></note> and sold all that she could lay hands on" (the dash is the file's long dash), and line 17540: "of her property (it was large and suitable to her rank), and turning it". The hospital words are on 17541-17544. The range already holds every word it cites, so the locus stands.
- dates.died "this record does not pick": left for the lead.
