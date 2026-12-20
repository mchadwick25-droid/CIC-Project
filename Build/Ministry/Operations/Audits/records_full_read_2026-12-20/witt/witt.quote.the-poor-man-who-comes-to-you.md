# witt.quote.the-poor-man-who-comes-to-you

Sentences read: 13 | supported+fair: 11 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

Quote `text` checked against cic/texts/luther_large-catechism_bente-dau1921.txt, lines 1946-1956, Seventh Commandment (heading at line 1782): matches word for word. Locus right.

## Changes
1. `modern_lens_note`. OLD: "...in the sharpest language this household book uses anywhere: \"beware... as of the devil himself.\"" NEW: "...in sharp language: \"beware... as of the devil himself.\"" Class: stretch (ranking). Nothing was checked across the whole Large Catechism to make it the sharpest, and the record's own `not_for` already denies that claim ("a claim that this is the sharpest warning in the whole household book, which we have not checked"), so the note contradicted its own guard. Passage: "then beware (I say again) as of the devil himself" (lines 1952-1953).
2. `modern_lens_note`. OLD: "we name instead a household duty toward whoever among the neighbors is poor, and a warning fixed on the household's own pride and harshness, not on wealth itself as a category." NEW: "we name instead a duty toward the poor man who comes to us, and a warning fixed on the pride and harshness of whoever turns him away, not on wealth itself as a category." Class: stretch (unsupported specific: the passage does not fix the warning on "the household"; the paragraphs around it speak to sellers and traders in the market, lines 1904-1917, where the poor are overcharged at market, and the warning is to whoever is harsh to the poor man). Passage: "When the poor man comes to you ... and you are harsh to him ... and, besides, with pride and haughtiness turn him off to whom you ought to give for nothing" (lines 1946-1950).
3. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- The first three sentences of `modern_lens_note` (abstract principle; "This passage is not abstract"; it names a specific figure and threatens the one who turns him away): supported, lines 1946-1956. Quoted spans with ellipses match the file in each piece.
- "We do not, in this passage, call any named person among us rich": true of lines 1946-1956.
- `modern_rendering`: faithful to `text`.
- `use_note.means`: fair ("day-labourer" for "must buy with the penny of his daily wages"; "God's vengeance" for "will not allow them to go unavenged"). Its British spelling "labourer" is existing wording, not mine; left.
- `not_for` lines: true.

## Held claims
None.

## Confidence
None.

## Not settled
- Dates: `use_note.means` "(1529)" rests on the source record's edition line; left as it is.
- `retrieval.prefer_instead` line "our library names no individual by wealth" is a limit I did not test (retrieval out of scope unless forced).

## Removed body (verbatim)
```
Verified verbatim at this step (Answer-the-Canon pass, inserted between B-7a and B-8) directly against
the vendored cic/texts/luther_large-catechism_bente-dau1921.txt. `grep -n "when the poor man comes to
you\|as of the devil himself\|will reach Him who takes care of the poor"` returns "But beware of this:
When the poor man comes to you (of whom there are" at line 1946, "one he will cry and call to heaven, --
then beware (I say again) as of" at line 1952, and "will have a weight that will prove too heavy for you
and all the / world. For it will reach Him who takes care of the poor sorrowful" at lines 1954-1955.
`sed -n '1944,1970p'` confirms the passage read in its own paragraph: the prior sentence closing at 1944
("nevertheless have enough, and you injure yourself more than another.") left outside `text`; the quoted
span opening at "But beware of this" (line 1946) and closing at "will not allow them to go unavenged."
(line 1956); the paragraph continues afterward (1957-1959, "But if you despise this and become defiant...
call God and me a liar") into a second warning this record does not need and leaves out, cutting cleanly
at a full stop. No word added, dropped, substituted, or reordered within the quoted span.

Ground for witt.dw.the-poor-man-at-the-door (F5-T: money and poverty). This world's own library was not
searched beyond this one locus for money-and-poverty material by this authoring pass -- disclosed at
illustrative weight and single-work citation_specificity rather than claimed as fuller coverage than one
grep pass into one commandment's explanation can support. Reciprocal associated-with declared on
witt.dw.the-poor-man-at-the-door.
```

## Round 1 review fixes

Review: witt_full_read_review_round1_part16-17_2026-12-20.md.

- Finding 1, applied as worded. Field `use_note.means`. Old: "The Large Catechism's Seventh Commandment (1529) warns the household that turning away a day-labourer with harshness and pride brings God's vengeance, as dangerous as the devil." New: "The Large Catechism's Seventh Commandment (1529) warns that whoever turns away a poor day laborer with harshness and pride will face God's vengeance, as dangerous as the devil." Passage: cic/texts/luther_large-catechism_bente-dau1921.txt, lines 1946-1956, "When the poor man comes to you ... who must buy with the penny of his daily wages ... with pride and haughtiness turn him off ... will not allow them to go unavenged"; the paragraph before (lines 1904-1906) speaks to sellers "where the poor are daily overcharged", so the warning is to whoever turns him away, not to "the household". American spelling "laborer". The year 1529 is kept (dates stay). The sentence scores FK 12.9 (the old one scored 13.6); `means` must stay one sentence, and the gates do not flag it.
- Finding 2, applied as worded. Field `retrieval.prefer_instead[0]`. Old: "participant wants our own account of a specific rich or poor person -- our library names no individual by wealth". New: "participant wants our own account of a specific rich or poor person -- this passage names no one". The old limit is contradicted by cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 4912-4915 (Open Letter to the Christian Nobility, source record witt.source.luther-open-letter-to-the-christian-nobility): "we must put a bit in the mouth of the Fuggers and similar corporations. How is it possible that in the lifetime of a single man such great possessions, worthy of a king, can be piled up". The passage at lines 1946-1956 names no person.
- Ruling (date "(1529)"): policy, left for the lead; unchanged.
- Divergence_note: not touched (left for the lead).
- Cross-set: witt.dw.the-poor-man-at-the-door (not in my set) still frames the warning as aimed at "the household"; this record now does not. Left for the build thread to settle one reading.
