# ijc full-read fix pass: independent review, round 2 (targeted recheck), part 10

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`. Round 1 saw `2b2fa4e6`; base `09aa8fc1`. Set: 8 records (ijc_J10). The fix round changed 6 of them (woman-authority, earlier-windows, f5-ordinary-day, inner-life, jesus-to-you, reading-alone). It left later-questions and marriage-money unchanged.

VERDICT: PASS (0 blocking, 0 non-blocking; 5 of 5 round 1 findings fixed; 0 dates to restore)

## Round 1 findings, rulings, cross-set items and dates

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| R1-1 | BLOCKING, Book 8 claim (fig tree) | ijc.limit.inner-life | yes | npnf101 lines 13083-13102 (VIII.12.28); lines 13764-13771 (IX.7.15) |
| R1-2 | BLOCKING, Book 8 claim (put on the Lord Jesus Christ) | ijc.limit.jesus-to-you | yes | npnf101 lines 13110-13135 (VIII.12.29) |
| R1-3 | BLOCKING, Book 8 claim, and second confessions entry | ijc.limit.reading-alone | yes | npnf101 lines 13083-13135; lines 13764-13771 |
| R1-4 | NON-BLOCKING, duplicate socrates-he entry | ijc.limit.earlier-windows | yes | record `sources`; npnf202 III.15, IV.18 (as round 1 read them) |
| R1-5 | NON-BLOCKING, "the emperor Theodosius" ambiguous | ijc.limit.f5-ordinary-day | yes | npnf212 lines 7200-7240 (Ep. LVI) |
| Part1 l.132 | soften "cannot tell you" (marriage) | ijc.limit.marriage-money | declined; sound | brief rule (a): "we cannot give you" is a sound limit; IX.9 is outside the confessions scope; round 1 part 10 ruled it fair |
| Part2 l.125 | Book 8 locus said added | ijc.limit.f5-ordinary-day | nothing to fix | record's confessions locus reads "Confessions IX.7" only |
| Part9 l.77 | reading-alone "two moments" vs demo "one standoff" | ijc.limit.reading-alone | yes | ijc.demo.reading-confusion line 23 "What we do tell is one standoff" |
| Part9 l.78 | "public worship glimpsed once, under siege" | ijc.limit.jesus-to-you | yes (other words) | field now "public worship, such as the singing under siege" |
| Part11 l.129 | Book 8 entries ground a limit only | inner-life, jesus-to-you, reading-alone | yes | each locus now reads "grounds the limit only" |
| Part14 l.91 | ranking "closer than anything else in the record" | ijc.limit.jesus-to-you | yes (other words) | field now "comes close to a direct address"; "in the record" gone |
| Women shape | "at least twice" for Galla Placidia | ijc.demo.woman-authority | yes | npnf212 lines 7234-7236 (Ep. LVI) |
| Dates | none listed | all | n/a | `git diff 09aa8fc1 1c1f8d56`: no year or span removed; `use_note.years` {312, 451} and "predates 312" stand |

## Findings

None.

## What each fix now says, and why it holds

- ijc.limit.inner-life. `statement` now: "they tell little of how any of them prayed alone. Two things we can say." The three Augustine sentences are gone. `use_note.means`: "We say little of how our writers prayed alone". `why_sources_cannot_answer` no longer has the "licensed exception" sentence. The confessions locus reads "VIII.12.28 (npnf101 lines 13083-13102), grounds the limit only; IX.7.15 (lines 13764-13771), hymns and psalms sung in the besieged basilica". The softened limit stays under rule (a): VIII.12.28 has Augustine alone and weeping, "solitude was fitter for the business of weeping" (line 13088-13089), so the old "do not tell us" was false. "they kept watch in the church" matches IX.7.15, "The pious people kept guard in the church" (lines 13764-13765), and "so that sorrow would not wear them down" matches "lest the people should pine away" (line 13771). Rule (c) is kept: no sentence tells what Book 8 says.
- ijc.limit.jesus-to-you. `statement` keeps "Most of what we can give you is the church's public words about him" and drops the private-hour sentences. `means` and the locus are cut back to match. "Most of" is the limit VIII.12.29 grounds: "in silence read ... put ye on the Lord Jesus Christ ... all the gloom of doubt vanished away" (lines 13128-13135). The unspoken field names the passage only as the reason for "most". No ranking remains.
- ijc.limit.reading-alone. `statement`: "What we can give you is a moment when scripture met fear directly. During the siege of our basilica ..." One `augustine-confessions` entry now, locus "Confessions IX.7; VIII.12.28-29 (npnf101 lines 13083-13135), grounds the limit only". No duplicate. Agrees with ijc.demo.reading-confusion ("one standoff") and with the vigil shape.
- ijc.limit.earlier-windows. One `ijc.source.socrates-he` entry, locus "IV.29; III.15 (...); IV.18 (...)", license public-domain, the value all 18 socrates-he entries in ijc carry. No spoken field changed this round.
- ijc.limit.f5-ordinary-day. "to the emperor Theodosius in the East, the younger one." Ep. LVI: "To the Lord Theodosius, Conqueror and Emperor, her ever august son, Galla Placidia ... perpetual Augusta and mother" (lines 7206-7212). She writes from Rome, "on our very arrival in the ancient city ... the most blessed Apostle Peter" (lines 7213-7215), and names "Flavianus, the bishop of Constantinople" (line 7227). "Son" makes him the younger Theodosius; the wording matches the brief's women shape.
- ijc.demo.woman-authority. "Yes, at least twice by our own telling, and in both cases the cost was steep." The count no longer closes at two, which Ep. LVI would contradict ("we pray your clemency to oppose such disturbances with the Truth, and to order the Faith of the catholic religion to be preserved without spot", lines 7234-7236). "That is two cases, not a pattern" speaks of the two told here and still reads true. The change is in `exchange`, not a recorded `telling`. "We know both women only through men" speaks of Justina and Pulcheria only, not of empresses in general, so it does not break the women shape.

## Whole-record read after the fixes

All 8 records read whole at HEAD. Each is self-consistent. No duplicate `source_id` in any record. Every license value matches the others for its source (leo-letters, socrates-he, augustine-confessions, sozomen-he, leo-sermons, ambrose-epistles all public-domain). No new `ijc.source.auxentius-letter-ulfila` entry. No new quoted span of 8 or more words. No telling in this set. A grep for "record", "survive", "evidence", "what we hold", "what we kept", "modern", "window", "boundary" and "scholar" finds hits only in `why_sources_cannot_answer`, which is not spoken. No spoken sentence tells anything after 452. Source scope: the only Book 8 loci in the set (inner-life, jesus-to-you, reading-alone) each say "grounds the limit only", and no positive sentence rests on them. No passage in scope was removed: IX.7.15 still grounds the siege sentences in inner-life and reading-alone, and Ep. LVI still grounds f5-ordinary-day.

## For the build thread (outside this set, not a finding here)

- ijc.demo.ordinary-day line 30 still reads "to the emperor Theodosius." It does not say "in the East, the younger one", unlike ijc.limit.f5-ordinary-day, which that demo says it uses directly. Its own reviewer should judge whether to match.

## Possible widening for the project lead (carried from the fixers' notes)

- Confessions VIII.12.28-29, npnf101 lines 13083-13135 (garden, fig tree, the silent reading of Romans 13). This would let inner-life, jesus-to-you and reading-alone each tell one private hour.
- Confessions IX.9.19, npnf101 lines 13969-14009 (Monica's married life), for marriage-money.

## What was searched

- `git diff 2b2fa4e6 1c1f8d56` and `git diff 09aa8fc1 1c1f8d56` for all 8 records; each record read whole at HEAD.
- The "Round 1 review fixes" section of all 8 notes files.
- `grep -n "<id>"` over every round 1 review part for each record: part1 l.132, part2 l.125, part7 l.46, part9 l.27, 49, 53, 55, 77, 78, part11 l.129, part14 l.91.
- Passages opened: npnf212 lines 7198-7240 (Ep. LVI); npnf101 lines 13748-13772 (IX.7.15), 13083-13102 (VIII.12.28), 13110-13136 (VIII.12.29).
- ijc.demo.reading-confusion line 23 and ijc.demo.ordinary-day line 30 for consistency.
- License values for six sources across records/ijc; duplicate `source_id` scan of the set; record-talk and date grep over the set.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
