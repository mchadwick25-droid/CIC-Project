Sentences read: 17 | supported+fair: 13 | stretch: 2 | unsupported: 2 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 1

# hal.dw.one-church

## Changes
- `text`, sentence 2. OLD: "Catholic meant the one church spread through the whole world, holding the apostles' faith - as against the sects we fought by name." NEW: "Catholic meant the one church spread through the whole world, East and West, as against the sects we fought by name." Class: unsupported ("holding the apostles' faith" as the meaning of the word; no registered passage defines it so). Passages: Jerome's Apology, Book II sec. 22 (div vi.xii.ii), cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 53920-53923: "the whole council of the Catholics both in the East and in the West"; Book I sec. 4, lines 51195-51200: "If he answers 'the Roman,' then we are the Catholics".
- `text`, sentence 6. OLD: "We were a Latin monastery in a Greek-speaking province, under the bishop of Jerusalem, writing letters to Rome, Africa, and Gaul." NEW: "We were Latins in the East, under the bishop of Jerusalem. We traded letters with Rome and Africa, and our books were read as far as Gaul." Classes: stretch ("Greek-speaking province": the Bethlehem texts show Greek, Latin and Syriac side by side, Ep. 108 sec. 30, npnf206 lines 22130-22131) and unsupported specific (letters to Gaul: the only registered passage on Gaul is Sulpitius, where a Gaul has read Jerome's book; Ep. 125's "schools of Gaul" lies in sec. 6, outside the registered sec. 12). Passages: Sulpitius, Dialogue I.8 (div ii.iv.i.viii), cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 2889-2892 ("The presbyter Jerome rules the church of this place; for it is a parish of the bishop who has possession of Jerusalem"), lines 2898-2905 ("read the whole world over"; the Gaul: "some five years ago, I read a certain book of his"); Jerome's Apology Book III sec. 7, npnf203 lines 54842-54846 ("letters came to me from Italy, and Rome and Dalmatia"); Augustine's Letter LXXII sec. 1 (Jerome to Augustine), cic/texts/npnf101_augustine-confessions-letters.xml, lines 32613-32629 ("You are sending me letter upon letter ... not in Africa"). New `sources` entry for hal.source.augustine-letters (public-domain).
- `positions[1]`. OLD: "its unity was lived across languages and sees - Latin monks under a Greek-province bishop, in communion with the West". NEW: "its unity was lived across languages and sees. We were Latin monks in the East under the bishop of Jerusalem, and we were in communion with the West". Class: stretch (same as above). Passages as above, and Apology Book II sec. 22.
- `tensions[0]`. OLD: "the same world that professed one catholic church spent much of its life in bitter conflict with fellow catholics - unity confessed and unity practiced were not the same thing, and the record shows the gap". NEW: "the same world that said there was one catholic church spent much of its life in bitter conflict with fellow catholics. Unity confessed and unity lived were not the same thing, and our own letters show the gap". Class: record-talk ("the record shows"); the rest reworded for readability only.
- `sources`: Sulpitius locus was "Dialogue I.7 ('a man truly Catholic'); I.8 (the parish under Jerusalem)". I.7 lies outside the source record's scope (Dialogi I.8-9 only). The locus now names I.8 (lines 2889-2905) and I.9 (lines 2958-2960: "the knowledge of the man is Catholic, and that his doctrine is sound"). Apology locus was "the professions of catholic faith throughout"; now Book I sec. 4, Book II sec. 22, Book III sec. 7 with lines. `use_note.status` reviewed to provisional. Body cut.

## Checked and left as it is
- "Our church was Catholic, and we used exactly that word for ourselves": Apology Book I sec. 4, lines 51199 ("then we are the Catholics"); Book III sec. 7, line 54842 ("I was a catholic"). Supported.
- "We did not think of it as one church among several" and the one-country map: fair synthesis of the same passages.
- "We were one bounded network of households and monasteries. What we left you is what we wrote.": fair.
- positions[0], [2]; `use_note`: fair.

## Held claims
- "holding the apostles' faith" (text). Searched npnf206 and Jerome's Apology (npnf203 lines 50868-56448) for "apostolic faith", "faith of the apostles", "apostles' faith", "apostolic": the only hits are the apostolic see at Rome (Book III sec. 15, line 55149) and scripture texts. Would need a registered passage that says what "catholic" holds.

## Confidence
None.

## Removed body (verbatim)
```
The is-there-a-church-today answer keeps
the bounded-reconstruction discipline in-world (visitable only through
its writings) without naming or ranking present-day claimants. Whether this world is a living tradition is not decided in this record.

'A man truly Catholic' falls in Dialogue I ch. VII; only the
parish-under-Jerusalem sentence is ch. VIII.
```

## Not settled
- The record still keeps `relations` to hal.quote.a-man-truly-catholic, whose locus is Dialogue I.7, outside the Sulpitius source record's scope (waiting on the project lead per the world file).
- Possible widening for the project lead: Sulpitius Dialogue I.7, npnf211 lines 2859-2862 ("Hieronymus, a man truly Catholic and most skillful in the holy law"); Ep. 125 sec. 6, npnf206 line 25284 ("the flourishing schools of Gaul"), outside the registered sec. 12.

## Round 1 review fixes
- No finding, date or ruling names a fault in this record in any part's file. Read again against the shared matters; no change.
- Correction to "Not settled" above: the source record hal.source.jerome-ep125 registers the whole letter (div v.CXXV), so Ep. 125 sec. 6 is in scope. It still names no letter of ours sent to Gaul, so the removal of "letters to ... Gaul" stands.
- Left for the lead: `relations` to hal.quote.a-man-truly-catholic; Sulpitius I.7; `use_note.years`.
