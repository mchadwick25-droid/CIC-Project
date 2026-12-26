# desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus

Sentences read: 9 | supported+fair: 6 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 2 | held: 0

## Changes
- `text` checked against cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 50: matches (with "(sic)" and Budge's brackets). Not changed.
- modern_lens_note. OLD: "So the answer to whether the sayings were collected long afterwards is yes, and the collection says so on its own first line: a seventh-century ..." NEW: "So the first lines already show that someone gathered and arranged the sayings after the elders spoke them: a seventh-century ..." Class: stretch (the first line says nothing about "long afterwards"; it shows only a compiler's arranging). Passage: cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 50: "And again, we begin, by the power of our Lord, the Third (sic) Part with the Counsels of the holy Old Men".
- modern_lens_note. OLD: "What that chain gives is a real transmission history with named stages." NEW: "The chain names some of its links, a bishop and the prefect he wrote for." Class: stretch ("named stages": the text names Palladius and Lausus, not the compiler) plus forbidden word "transmission". Passage: cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 52: "[A Work] Which Was Composed By Bishop Palladius For The Prefect Lausus".
- sources[0].locus: added the Chapter I heading, line 52.
- No use_note in this record, so no status change.

## Checked and left as it is
- "Read this as a title page ...", "'We begin' - a compiler is speaking", "'The Third Part' - ... a larger arrangement": supported by line 50.
- "the chapter heading that follows credits the material to a bishop's book written for a court official": supported by line 52; "court official" for the prefect is fair with Palladius's prologue, which calls Lausus "guardian of our godly and religious empire" (cic/texts/palladius_lausiac-history_clarke1918.txt, line 171).
- "What it cannot give is a saying you can date to the man whose name is on it": fair limit about dating; nothing in the vendored file dates a saying.
- modern_rendering: faithful.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
Cut whole: no sentence in it only cites the passage; each mixes in build talk. The quote checker still resolves the file from the source record's edition (quote-verbatim passes).

```
This record fills canon cell F2-E. desert.term.apophthegma alone serves this cell, and its vendored
locus reads only 'the collections as a whole (Alphabetical and Systematic)' - not a quotable line.

Reading the collection for a voice that answers the cell found the answer before the sayings start.
This is a compiler's rubric, not an elder's saying, and that is exactly why it belongs here: the cell
asks how the record holds up, and the record's own first line states its provenance.
```

## Not settled
Not settled: dates. modern_lens_note, "a seventh-century Syriac compiler arranging fourth-century Egyptian material that had already passed through a fifth-century Greek book": the centuries, "Syriac" and "Greek" rest on the vendored file's header and Budge's title (an editor's and the vendoring note), not on the ancient text. Left as it is under the dates rule; for the project lead.

## Round 1 review fixes

Finding 1 (blocking), `modern_lens_note`: applied in other words.
- Old words: "So the first lines already show that someone gathered and arranged the sayings after the elders spoke them: a seventh-century Syriac compiler arranging fourth-century Egyptian material that had already passed through a fifth-century Greek book. The chain names some of its links, a bishop and the prefect he wrote for."
- New words: "So the first lines already show that someone gathered and arranged the sayings after the elders spoke them. The arranger was a seventh-century Syriac compiler. He arranged fourth-century Egyptian sayings. The heading credits the chapter to Bishop Palladius's book for Lausus. But that book does not hold these sayings of Arsenius. So the credit is the compiler's claim, not a sure link."
- Passages: cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 52: "[A Work] Which Was Composed By Bishop Palladius For The Prefect Lausus"; line 54: "WHEN Abbâ Arsenius was in the palace"; line 56: "2. And when Arsenius was living the ascetic life in the monastery". cic/texts/palladius_lausiac-history_clarke1918.txt: "Arsenius" occurs 0 times (grep -ci); line 179: "COPY OF A LETTER WRITTEN BY PALLADIUS THE BISHOP TO LAUSUS THE CHAMBERLAIN." cic/texts/palladius_paradise-v1-syriac_budge1907.txt, line 479 (editor, not voiced): "Though Ânân-Îshô attributes all of them to Palladius, it is very doubtful if more than a few of them were collected by him."
- Why other words: the reviewer's wording dropped "seventh-century" and "fourth-century". Under the dates-stay rule (FULL_ADD item 1) those centuries stay as they stood until the project lead rules; only the unsupported "had already passed through a fifth-century Greek book" clause and the "links" sentence went out. Budge v1, line 45 gives the compiler's date ("probably early in the seventh century"). Split into short sentences to pass readability (field FK 6.6, FRE 70.8).
- `sources`: added an entry for desert.source.palladius-lausiac-history (kind vendored, license public-domain as in the other 39 citations), after the existing first entry so the quote checker still reads line 50 first.
- Not settled: dates ("seventh-century", "fourth-century") left for the project lead. The record has no `use_note`, so no status to move (for the lead).

## Round 2 review fixes (applied by the lead)
- part 14 findings 1 (blocking) and 2: modern_lens_note now says "sayings of Egyptian elders of the fourth and fifth centuries" (Budge vol. 2, line 392, has Arsenius forty years in Scete after the palace); the Lausiac History locus now says the letter stands among the opening pieces.
