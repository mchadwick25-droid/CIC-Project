# lpc.witness.days-before-the-sun

Record: records/lpc/doctrinal_witness/lpc.witness.days-before-the-sun.md. Report lead: Build/Ministry/Operations/Audits/records_stretch_reach_check_2026-12-19/.

## 1. Changes
- `tensions[0]` and `text`. OLD: "He named the difficulty honestly rather than explaining it away." NEW: "He named the difficulty plainly." followed (after the "beyond the reach of our senses" / "must believe it" lines) by "Then he offered two ways it might be read, without choosing between them. It might have been a bodily light. Or the light might stand for the holy city of the angels. He also read morning and evening as figures for how creatures come to know and praise their Maker." Class: stretch (selective contrast). Passage: cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml, lines 20404-20440, City of God XI.7: "For either it was some material light, whether proceeding from the upper parts of the world ... or under the name of light the holy city was signified, composed of holy angels and blessed spirits" and "For the knowledge of the creature is, in comparison of the knowledge of the Creator, but a twilight; and so it dawns and breaks into morning when the creature is drawn to the praise and love of the Creator".
- `tensions[0]`. OLD quoted span: "we must unhesitatingly believe it," NEW: we "must unhesitatingly believe it." Class: quotation not matching the file (the file reads "and yet must unhesitatingly believe it", line 20409). The quote marks now hold only the file's words.
- `tensions[0]` and `text`. OLD: "not 6,000 years had yet passed since the world began." (text) NEW: "not 6,000 years had yet passed." Class: unsupported specific. Passage: npnf102 line 22597-22598, XII.10: "reckoning by the sacred writings, we find that not 6000 years have yet passed" (no starting point). The Latin, cic/texts/augustine_civitate-dei-1-13-lat_hoffmann-csel40-1.txt, lines 32545-32548, reckons "ab institutione hominis", from the making of man, not from the world's beginning. The tensions field already lacked the phrase; its sentence was split in two and the dash removed.
- `tensions[0]`: the dash in "a different Genesis-adjacent claim -- some histories held" replaced by a period (wording rule). No change of claim.
- `sources[0].locus`: line range widened from 20392-20404 to 20392-20440 and the description now names the two readings, so the added sentences are cited.
- `use_note.status`: reviewed to provisional (spoken fields changed).

## 2. Checked and left as it is
- `positions[0]` and the opening of `text` (ordinary days have morning and evening by the sun; the first three days were before the sun): npnf102 lines 20398-20402, "our ordinary days have no evening but by the setting, and no morning but by the rising, of the sun; but the first three days of all were passed without sun".
- "highly mendacious" and the histories claiming many thousands of years: npnf102 lines 22565-22598.
- `use_note.means` ("less than 6,000 years had passed") stands on line 22597-22598 and names no starting point.
- `use_note.not_for` "a claim that Augustine explained how those first days worked" left: he offers either-or readings and says the matter is beyond our senses; he does not settle how they worked.

## 3. Held claims
None.

## 4. Confidence
None.

## 5. Removed body (verbatim)
```
Grounded directly in Augustine, City of God XI.7 and XII.10 -- both verified against the vendored XML at the line numbers above. City of God engages the Genesis-as-science question directly, twice, in material this world's own corpus already carries -- this fully answers F2-T together with lpc.witness.scripture-above-councils. Augustine held the world was under 6,000 years old by Scripture's own reckoning, and rejected histories claiming far more than that -- not the reverse.
```

## 6. Not settled
None.

## Round 1 review fixes

Review: lpc_stretch_fix_review_round1_part2_2026-12-20.md.

- F4 (non-blocking), applied in other words, in `tensions[0]` and `text`. Class: stretch (misplaced claim).
  - OLD "He also read morning and evening as figures for how creatures come to know and praise their Maker." NEW "He also read evening as a figure for knowing created things, and morning as the creature turning to praise and love its Maker."
  - Passage: cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml, City of God XI.7, lines 20419-20433: "For the knowledge of the creature is, in comparison of the knowledge of the Creator, but a twilight; and so it dawns and breaks into morning when the creature is drawn to the praise and love of the Creator" and "the knowledge of created things contemplated by themselves is, so to speak, more colorless ... morning returns when the creature returns to the praise and love of the Creator". I did not use the reviewer's "what creatures know of themselves", since it reads as self-knowledge; the passage speaks of knowing created things.
- F4 optional point, applied. `tensions[0]` and `text` OLD "not 6,000 years had yet passed." NEW "not 6,000 years had yet passed since man was made." Passage: same file, City of God XII.12, lines 22684-22688: "why man was not created ... and came into being so lately that, according to Scripture, less than 6000 years have elapsed since He began to be"; and the Latin of XII.10, cic/texts/augustine_civitate-dei-1-13-lat_hoffmann-csel40-1.txt, lines 32545-32548: "cum ex litteris sacris ab institutione hominis nondum conpleta annorum sex milia conputemus". Added a source entry: "Book XII, Chapter 12, less than 6000 years since man "began to be" ... lines 22684-22688" ("began to be" matches line 22688). `use_note.means` left as it is (still true).
