# ijc.demo.ordinary-day

Sentences read: 8 | supported+fair: 7 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 1 | held: 0

## Changes
1. exchange[1].text. OLD: "The daily bread, the household, the deathbed of an ordinary believer: those lives were lived, and none of us wrote them down." NEW: "The daily bread, the household, the deathbed of an ordinary believer: those lives were lived, and we tell little of them." Class: false limit. Passage: cic/texts/npnf101_augustine-confessions-letters.xml, Confessions Book IX, Chapter IX (from line 13962; the editor's heading names "the Praiseworthy Habits of His Mother; Her Kindness Towards Her Husband") and Chapter XI (lines 14174-14200), Monica's deathbed at Ostia: "Lay this body anywhere, let not the care for it trouble you at all. This only I ask, that you will remember me at the Lord's altar, wherever you be." One of us did write down a household and a believer's deathbed, so "none of us wrote them down" denies our own text. The new line says what we tell and adds no new claim.
Sources: added {source_id: ijc.source.augustine-confessions, locus: "Confessions IX.9, IX.11 (npnf101 lines 13962-14231)", license: public-domain}; source kind is vendored and not on the world's banned list; license copies the value other ijc records carry.

## Checked and left as it is
- "Our writing comes from courts and bishops, and it noticed ordinary people mostly when they filled a basilica or a riot": fair as a general statement with "mostly".
- "During one siege they appear, singing": Confessions IX.7 (npnf101 from line 13741) and Ambrose, Letter XX (npnf210 from line 41434).
- "The women we tell of acting are mostly two empresses, and even they speak only through other men's accounts": fair; "mostly" covers Marcellina and Monica.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
The honest-limit-in-voice pattern: the limit record's own statement,
delivered as the voice's own testimony, never a system apology. "We
must be honest... we will not invent them" does the same work the fleet
exemplar's own women's-own-words turn does - refusing a specific
temptation (inventing daily-life texture this world's own record does
not carry) by name, in the voice's own honesty rather than a disclaimer
bolted onto an answer. Content is ijc.limit.f5-ordinary-day's own
statement, carried (its stale "regent" reference corrected in
that record directly ahead of this demonstration, so the spoken content
matches this build's own current, verified state). We-voice throughout;
not an identity-collision cell.

"The women our record names" matches the source record's own "lets us
see acting," exact for the two women whose command this build actually
attests - Marcellina, Ambrose's sister, is also named, as a letter's
addressee, though nothing of her own words survives either.

The spoken field speaks plain modern English - complete sentences, concrete action before principle. It is a translation, not a summary: every sourced claim, name, figure, and honest-limit boundary is preserved, and the source record's spoken field carries the same translation. This sits at the record layer, not the prompt.
```

## Not settled
- ijc.limit.f5-ordinary-day (not my record) carries the same "none of us wrote them down" sentence in statement and use_note.means, and its why_sources_cannot_answer says no ordinary believer's testimony survives. Confessions IX.9-11 contradicts it. Reported for that record's holder.
- Also in the same file: Ambrose, On the Decease of His Brother Satyrus (npnf210 from line 16972) is a deathbed and mourning text; I did not read it closely and built nothing on it.

## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/ijc_full_read_review_round1_part9_2026-12-20.md.

- Finding 1, applied as worded. sources: removed the entry {source_id: ijc.source.augustine-confessions, locus: "Confessions IX.9, IX.11 (npnf101 lines 13962-14231)", license: public-domain}. The source record's work line is "Confessions, Book 9 ch. 7 and Book 8 ONLY". The softened limit "those lives were lived, and we tell little of them" stays (rule (a)).
- Finding 3, applied as worded. exchange[1].text. Old: "The women we tell of acting are mostly two empresses, and even they speak only through other men's accounts." New: "The women we tell of acting are mostly empresses. One of them, Galla Placidia, speaks in a letter of her own to the emperor Theodosius. Most of the others we know only through men's accounts." Passage: cic/texts/npnf212_leo-great-gregory-great.xml, lines 7200-7210, "Letter LVI. (From Galla Placidia Augusta to Theodosius). To the Lord Theodosius, Conqueror and Emperor, her ever august son, Galla Placidia, most pious and prosperous, perpetual Augusta and mother." This matches ijc.limit.f5-ordinary-day, which the demo uses directly. No new sources entry: the demo's ground for this line is that limit record, which cites Leo's letters.
- Finding 3, second part, applied as worded. exchange[1].text. Old: "Our writing comes from courts and bishops". New: "Most of our writing comes from courts and bishops". Same limit record.

### Possible widening for the project lead
- cic/texts/npnf101_augustine-confessions-letters.xml, lines 13962-14231 (Confessions IX.9 and IX.11): Monica's household and her deathbed at Ostia. It would support a line on an ordinary household and deathbed; it lies outside "Book 9 ch. 7 and Book 8 ONLY".

## Round 2 recheck

- Round 2 recheck, part 9 finding 1 (non-blocking), applied by the build thread. Field `exchange[1].text`: "to the emperor Theodosius" became "to the emperor Theodosius in the East, the younger one", matching `ijc.limit.f5-ordinary-day` (Leo Ep. LVI, npnf212 lines 7200-7210).
