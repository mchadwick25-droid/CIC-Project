# desert.limit.origins-no-single-founder

Sentences read: 19 | supported+fair: 17 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

## Changes
1. `statement`. OLD: "Antony is the one we remember best, and many call him the first." NEW: "Antony's fame spread everywhere, and many call him the first." Class: STRETCH (ranking, "best"). Passages: cic/texts/npnf204_athanasius-select-works-letters.xml, Vita SS93, lines 33566-33574: "his fame has been blazoned everywhere; that all regard him with wonder"; "how into Rome and Africa, was the man heard of"; cic/texts/npnf206_jerome-principal-works.xml, Life of Paulus prologue, lines 29742-29757: "Others, and their opinion is that commonly received, maintain that Antony was the originator".
2. `use_note.means`. OLD: "Those who wrote disagree on who began the monastic life: Antony is best remembered, Jerome sides with a claim for Paul of Thebes, Cassian points to Jerusalem, and Pachomius stands for the shared life." NEW: "... many call Antony the first, Jerome sides with a claim for Paul of Thebes, Cassian points to Jerusalem, and Pachomius stands for life under a written rule." Class: STRETCH (ranking) and an inconsistency with the statement (Piamun puts the shared life at Jerusalem; the statement ties Pachomius to life under a written rule). Passages as above and Palladius ch. XXXII (cic/texts/palladius_lausiac-history_clarke1918.txt, lines 397-401: the angel's "brass tablet" and "so legislate for them").
3. `sources`: added desert.source.athanasius-vita-antonii, SS93, lines 33566-33574 (kind vendored). `use_note.status` reviewed -> provisional.

## Checked and left as it is
- "Jerome wrote about this from the Syrian desert." Life of Paulus ch. 6, npnf206 lines 29825-29836: "I have seen and still see in that part of the desert which lies between Syria and the Saracens' country". Supported by Jerome's own words (the editor's note at 29736-29740 is not the basis).
- Jerome's views on Elijah and John, Antony "partly true", the "necessary stimulus", Amathas and Macarius naming Paul of Thebes, "this opinion has my approval also": prologue lines 29742-29757. Supported.
- Piamun: shared life from the believers at Jerusalem who held all things in common, continued unbroken "up to the time of Abbot Paul and Antony", anchorites from it: Conference XVIII.5-6, npnf211 lines 42486-42556. Supported (OG-42's passage).
- "For life together under a written rule, we tell of Pachomius and the angel with the tablet." Palladius XXXII, lines 397-401. Supported; the record's sources do not list Palladius (see Not settled).
- Limit "We cannot say which telling is right. None was written by someone who was there at the start." Tested: Jerome, Cassian, Palladius, the Vita (the prologue says Athanasius attended Antony, not that he saw the beginning), Sozomen III.14 and Socrates IV.23. None claims presence at the start. Holds.
- `not_for` lines: all four true guards.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
```
Cell F3-I: how did your tradition start, who began it, and how did it get going.
```

## Not settled
- The record (citation_specificity A) carries the Pachomius sentence without a Palladius entry in `sources`; the passage exists (Palladius XXXII, lines 397-401). I did not add it because I did not change that sentence.

## Round 1 review fixes

Review: desert_full_read_review_round1_part12_2026-12-20.md.

- Finding 8 (non-blocking). Applied in other words.
  - `statement` added after the Piamun sentences: "In another of his books, Cassian says the first monks took their way of life from Mark, the first bishop of the church of Alexandria."
  - `use_note.means` old: "Cassian points to Jerusalem" new: "Cassian points to Jerusalem and to Mark at Alexandria".
  - `why_sources_cannot_answer` added: "in the Institutes (II.5, npnf211 lines 17140-17145) Cassian also says the first monks received their mode of life from Mark, the first bishop of Alexandria".
  - `sources`: added desert.source.cassian-institutes, Book II ch. V.
  - Passage: npnf211, lines 17140-17145 (Institutes II, ch. V): "who, as they received that mode of life from the Evangelist Mark of blessed memory, the first to preside over the Church of Alexandria as Bishop". Sozomen's tellings (I.12) not added; the record does not claim completeness.
- Finding 9 (non-blocking, consistency). Applied as worded.
  - old: "You ask who started us. No single man did, and the tellings we have do not agree." new: "You ask who started us. The tellings we have do not agree on one man."
  - Passage: npnf206, lines 29752-29754 (Jerome, Life of Paulus, prologue): Paul "the leader in the movement", which Jerome approves.
- Finding 10 (non-blocking; ruling "supported"). Applied: added desert.source.palladius-lausiac-history, ch. XXXII, lines 397-401 (cic/texts/palladius_lausiac-history_clarke1918.txt, line 399: "so legislate for them;" and he gave him a brass tablet).
