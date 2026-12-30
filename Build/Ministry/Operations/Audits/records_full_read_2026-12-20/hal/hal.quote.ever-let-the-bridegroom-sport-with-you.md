Sentences read: 9 | supported+fair: 6 | stretch: 1 | unsupported: 2 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 3 | held: 2

Record hal.quote.ever-let-the-bridegroom-sport-with-you (quote, emic).

## Changes
- modern_lens_note. OLD: "'Sport' translates a verb of play, not of sex; the erotic charge is real and is scriptural, taken wholesale from the Song. Written by a man in his forties to a girl in her teens, which is part of what a reader should see." NEW: "The erotic charge is real and is scriptural, taken from the Song. Jerome wrote this as counsel to a young girl, which is part of what a reader should see."
  - "'Sport' translates a verb of play, not of sex": unsupported specific (a claim about the Latin verb); no vendored Latin of Ep. 22, and the only note at the word is the editor's "Cf. Gen. xxvi. 8" (cic/texts/npnf206_jerome-principal-works.xml, line 6223). Held.
  - "taken wholesale": stretch; the passage quotes Song verses (endnote Cant. v. 2, 4, 8; lines 6224-6228). Now "taken from the Song".
  - "a man in his forties to a girl in her teens": unsupported specifics (ages). Ep. 22 calls its readers "us who are but young girls" (sec. 13, line 6251) and has Eustochium say "I am a girl delicately reared" (sec. 32, line 6532); Jerome writes as one whose "experience gives me a right to advise" (sec. 8, 6253-6254). Kept as "counsel to a young girl".
- use_note.status: reviewed to provisional.

## Checked and left as it is
- text: matches cic/texts/npnf206_jerome-principal-works.xml, Ep. 22 sec. 25, lines 6222-6228 (straight quotes and closing ellipsis as recorded; quote-verbatim check reports 0).
- modern_rendering: faithful ("sport" as "take his delight" is a fair rendering).
- modern_lens_note first sentence: Bridegroom imagery from the Song; prayer and reading as speaking and being spoken to (6224-6225). Supported.
- use_note.means: "young Eustochium" stands on line 6251; Song imagery on 6224-6228. "384" is a date.
- not_for: three fair cautions; the 'sport' line names a claim the quote does not carry.

## Held claims
- "'Sport' translates a verb of play, not of sex". Searched npnf206 for "sport" (lines 6223, 11509, 12712, others) and the world's other vendored files: no passage explains the word. Would need a vendored Latin text of Ep. 22 sec. 25 with a source record.
- "a man in his forties" and "a girl in her teens". Searched Ep. 22 (lines 5417-6971) for age words: none gives either age. Would need a passage giving their ages.

## Confidence
None.

## Removed body (verbatim)
```
Opened for C-T, which hal.dw.was-jesus-god served alone with no quote. That witness
cites this exact locus for "devotion to Christ as Lord and Bridegroom" and could not show it.

Chosen over the Apology against Rufinus, which the same witness also cites, because the Apology is
Jerome defending his orthodoxy under attack and this is Jerome saying what Christ was to the people
he was forming. A cell asking who Jesus was should be voiced by devotion rather than by a
disclaimer.

The spoken form is a modern-English translation, not a summary; the original wording stays as text, shown at Level 3.

No stray literal backslash character appears before the closing quote
mark in `text`. The quote ends at "I am sick of love" marked with a
trailing ellipsis: the source's sentence continues into an extended
Song-of-Songs dialogue (the Bridegroom's own reply, then a further
meditation on not seeking Him in the streets), a different, larger
argument this record isn't citing for. The record's gloss is
specifically about prayer and reading as the two halves of a
conversation with Christ, complete at "I am sick of love".
```

## Not settled
- Dates: use_note.means "Jerome's 384 letter", years 384. Left as is.
- confidence.divergence_note ("in this circle means a public document with an argument to win") is unvoiced metadata and generalizes beyond a passage. Left for the project lead.

## Round 1 review fixes
- Finding 2 (part 14), applied as worded. Field use_note.not_for[0]. Old words: "a claim that 'sport' carries a sexual meaning". New words: "a claim about what the Latin word behind 'sport' means". Passage: cic/texts/npnf206_jerome-principal-works.xml, line 6223, Ep. 22 sec. 25: "let the Bridegroom sport with you within." with the editor's note "Cf. Gen. xxvi. 8". No vendored Latin of Ep. 22 with a source record in this world, so the voice may claim nothing about the word's sense either way; the old line ruled out a sense while the lens note says "The erotic charge is real".
- Finding 3 (part 14), declined. The reviewer asks for "lines 6221-6227". grep -n shows "Ever let the privacy of your chamber guard you" stands on line 6222 and "of love.” ... Then He will reply:" on line 6228. Line 6221 is a blank line and line 6220 ends sec. 24 ("heavenly Jerusalem."). The existing locus "lines 6222-6228" is right and stays.
- Dates to restore (part 14): not restored, per the task message. Old words in modern_lens_note: "Written by a man in his forties to a girl in her teens, which is part of what a reader should see." No passage gives either age (Ep. 22, lines 5417-6971, has "my Eustochium, daughter", 6269, and "I am a girl delicately reared", 6532, no ages), and the reviewer notes the usual chronology would make Jerome under forty in 384. Left for the project lead; "Jerome wrote this as counsel to a young girl" stands.
- divergence_note generalization: left for the project lead.
