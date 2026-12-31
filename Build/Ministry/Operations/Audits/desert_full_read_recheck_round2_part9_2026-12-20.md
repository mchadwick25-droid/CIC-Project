# Desert full-read fix pass: independent review, round 2 (targeted recheck), part 9

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 state `e9c840b9`. Base `d958f510`.
Round 1 file rechecked: `desert_full_read_review_round1_part9_2026-12-20.md`.

VERDICT: PASS. 0 blocking, 0 non-blocking.

Records in this part: desert.story.angel-hands-the-tablet, desert.story.antony-call,
desert.story.antony-secret-burial, desert.story.antony-tomb-combat, desert.story.antony-withdrawal,
desert.story.arsenius-flee. The fix round changed four of them (angel-hands-the-tablet,
antony-secret-burial, antony-tomb-combat, arsenius-flee). antony-call and antony-withdrawal are
unchanged between `e9c840b9` and `2cec904c`. No other round 1 part names any of these records with a
fault (part 14 line 43 names antony-tomb-combat only as the target of another record's cross-reference;
part 11 lines 98 and 133 find no fault in antony-call).

## Round 1 findings, rulings and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 (blocking) | arsenius-flee, `absent_detail` | yes | Budge vol. 2, `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt` line 392 |
| F2 (blocking) | angel-hands-the-tablet, `modern_contrast` | yes, in other words | Schodde lines 168-170, 182; Palladius (clarke1918) lines 399, 405 |
| F3 (non-blocking) | angel-hands-the-tablet, `absent_detail` and `not_for[1]` | yes, in other words | Jerome PL 23 file lines 4344-4347, 4521 (as cited by round 1) |
| F4 (non-blocking) | antony-tomb-combat, `tellable_as` | yes | npnf204 lines 31476-31477, 31519-31520 |
| F5 (non-blocking) | antony-secret-burial, `sources` | yes | npnf206 lines 29750-29752 |
| F6 (non-blocking) | antony-secret-burial, `modern_contrast` "(SS92)" | yes | record text at HEAD |
| F7 (non-blocking) | antony-withdrawal, `confidence.divergence_note` | declined, left for the lead | `divergence_note` is reserved to the project lead by rule; not a finding |
| Ruling | arsenius-flee, missing `license` | yes | `license: public-domain` added; desert.source.apophthegmata-patrum is `kind: vendored` |
| Ruling | angel-hands-the-tablet, faulty `modern_contrast` sentences 2-4 (same as F2) | yes | as F2 |
| Dates | none listed for this part | n/a | no year or span changed in the four diffs |

## Detail of the checks

- F1. New `absent_detail`: "Our sayings tell that he lived forty years in the palace, in the days of
  the great king Theodosius. In the world he dressed more finely than anyone." Line 392 (saying 165):
  "He lived in the world, in the palace, for forty years, in the days of Theodosius, the great king"
  and "when he lived in the world, his apparel was finer than that of anyone else". True. No tutor role
  added; `not_for[2]` still bars it. The `sources[0].locus` addition quotes the same line fairly.
- F2. New `modern_contrast` drops the inside-versus-outside contrast and the federation's
  authorship. "Palladius tells the angel and the tablet as the start of the rule's story": clarke1918
  line 399 ("to him as he sat in his cave an angel appeared ... he gave him a brass tablet on which this
  was inscribed"). "The Ethiopic rule opens with the same telling, though its tablet is iron where his
  is brass": Schodde lines 168-170 ("In the name of the holy Trinity. The ordinance which the angel of
  the Lord commanded to Abba Pachomius." ... "he handed him a tablet of iron"). "In both, the rule comes
  as something received, not drafted": both passages have the angel give the rule. The fixer's reason
  for not saying "in nearly the same words" (Schodde line 148, "though not verbally") is sound. "modern"
  in `modern_contrast` is allowed for this world. No new ranking, universal, link or scheme.
- F2, new `sources` entry: desert.source.palladius-lausiac-history (`kind: vendored`), locus ch. XXXII
  1-7, lines 397-405, `license: public-domain`. Lines exist and hold the passage (397 heading, 399 [1],
  403 [7]; line 405 runs on to [8]-[10], a harmless overrun). Not a duplicate.
- F3. `absent_detail` now ends its limit at "No text of ours dates that opening against the commands."
  The dropped clause was the limit Jerome's Latin rule could break. `not_for[1]` narrowed to "claiming
  from this text". Both true; no false limit left.
- F4. "and not overcome" matches line 31519 ("hast not been worsted") and no longer clashes with lines
  31476-31477 ("he could not stand up on account of the blows"). It agrees with the record's `text`
  ("were not overcome") and `telling` ("lay unable to stand").
- F5. New entry desert.source.jerome-life-of-paulus (`kind: vendored`), `license: public-domain`. Lines
  29750-29752: "Amathas and Macarius, two of Antony's disciples, the former of whom laid his master in
  the grave". Supports the unchanged `absent_detail` sentence 2. Not a duplicate.
- F6. "(SS92)" is gone; the sentence otherwise stands as before.
- Removed bodies (angel-hands-the-tablet): the cut text is kept verbatim in the notes. A body cut is not
  a finding.

## Whole-record read after the fixes

- angel-hands-the-tablet, checked whole against `d958f510` (the pass left it unchanged; the fix round
  changed it). `text`, `telling`, `absent_detail`, `modern_contrast` and `use_note` now agree with each
  other and with Schodde Part I and Palladius XXXII. The new `modern_contrast` sets the two tellings
  side by side but keeps the iron and brass tablets apart, so it does not break `not_for[2]` ("Merging
  it with Palladius's brass-tablet account"). The inside-versus-outside wording still stands in
  `confidence.divergence_note` and `narrative_tier_justification`; the first is the lead's by rule and
  the fixer listed both for the lead. Not a finding.
- arsenius-flee: `text`, `telling`, `absent_detail`, `modern_contrast` and `not_for` agree. No archivist
  wording in spoken fields.
- antony-tomb-combat and antony-secret-burial: consistent; no section markers or record ids left in
  spoken fields; no archivist wording.
- antony-call and antony-withdrawal: no change this round; nothing to recheck beyond F7 above.

## Numbered findings

None.

## What was searched

- The brief, the world file, the round 1 part 9 review, and `grep` of every round 1 part for the six
  record ids.
- `git diff e9c840b9 2cec904c` for the six records (four changed), and the whole of
  angel-hands-the-tablet at `2cec904c` against `d958f510`.
- The six notes files, section "Round 1 review fixes".
- Schodde, Ethiopic Rules, lines 166-184 and "iron"/"brass" over the file.
- Palladius (clarke1918), lines 397-406.
- Budge vol. 2 sayings, lines 54, 56, 392.
- npnf206 (Jerome), lines 29750-29752.
- Source records palladius-lausiac-history, jerome-life-of-paulus, apophthegmata-patrum (`kind`).
- Spoken fields of the four changed records for "SS", record ids, "surviv", "our record", "evidence",
  "came down", "modern".

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
