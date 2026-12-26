# alx full-read fix pass: independent review, round 2 (targeted recheck), part 13

Reviewer: independent Opus review, round 2 (targeted recheck)

Diff read: `ef6f6dd8` to `310dbeba` for the nine records in `alx_A13.txt`; dates checked from `6a47f10f` to `310dbeba`. HEAD confirmed as `310dbeba`.

VERDICT: PASS (0 blocking, 0 non-blocking; 6 of 6 round 1 findings fixed; 0 dates to restore; 1 extra change checked and sound)

## Round 1 items and their state

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | not_for line 2, "beyond doubt" set against Origen's "unmistakeable" | alx.quote.a-doctrine-they-would-not-have-taught | yes, as worded | anf04 lines 41593-41594 |
| 2 | reads_differently_today, "of the rising" lost in trim | alx.quote.a-doctrine-they-would-not-have-taught | yes, other words | anf04 lines 41593-41597 |
| 3 | not_for line 3, guard left "why Origen left" with less than the texts give | alx.quote.demetrius-accused-him-bitterly | yes, as worded, plus new sources entry | anf09 lines 24667, 24669, 24727-24735 |
| 4 | not_for line 1 pointed to a caveat the record no longer showed | alx.quote.gregory-spark | yes, other words | anf06 lines 2290-2297; npnf203 lines 40782-40786 |
| 5 | sources.open pointer "(Rufinus)" against the record's own notes | alx.quote.no-sun-no-moon-no-sky | yes, as worded | anf04 lines 33010, 33869, 34120 |
| 6a | whose_view record-talk "a record of" | alx.quote.clement-possessions | yes, as worded; same fault in not_for line 3 ("evidence of") also fixed | anf02 lines 56548-56558 |
| 6b | whose_view record-talk "dominate the record" | alx.quote.a-doctrine-they-would-not-have-taught | yes, other words | card setting locus (Caesarea) |
| Extra | reading_card.setting "a law student from Pontus" | alx.quote.gregory-spark | yes, sound | anf06 lines 2805-2830; npnf201 lines 36568-36570, 36681-36684; npnf203 lines 40776-40778 |
| Dates | none listed to restore | all nine | n/a; no year or span removed since `6a47f10f` | `git diff 6a47f10f 310dbeba` per record |

Round 1 made no faulty rulings on fixers' unsettled items in this set. Items it put to the project lead (dates; the `work` field of `alx.source.origen-de-principiis`; the Nautin note in `alx.source.gregory-address-to-origen`) are not re-raised.

## Checks on each fix

1. a-doctrine, `use_note.not_for` line 2. New: "the argument as proof for everyone, when Origen gives it as his own judgment ('I hold') against a critic". anf04 lines 41593-41594: "But a clear and unmistakeable proof of the fact I hold to be the undertaking of His disciples". "I hold" is there; the guard no longer sets itself against "unmistakeable". Fixed.

2. a-doctrine, `reading_card.reads_differently_today`. New: "Nobody dies for a made-up story. That shows belief, not that it happened. Origen calls it clear proof of the rising." The object is restored, and "it" now plainly refers to the argument. anf04 lines 41593-41597: "a clear and unmistakeable proof of the fact ... had they invented the resurrection of Jesus from the dead". Fixed. `historians_conclude` "replying to" became "answering": same meaning.

3. demetrius, `use_note.not_for` line 3. New: "a claim that outside persecution drove Origen from Alexandria, when he himself speaks of a storm in Alexandria and an enemy's hostile writings". anf09 lines 24727-24735: "the obstacles presented by the storm in Alexandria ... We emerged from the storm, we were brought out of Egypt ... when the enemy assailed us with all bitterness by his new writings, so directly hostile to the Gospel, and stirred up against us all the winds of wickedness in Egypt". "storm in Alexandria" matches exactly. The guard does not name the enemy or say Demetrius drove him out, so it claims no more than the text. It agrees with the record's `modern_lens_note` ("not persecution from outside"). New `sources` entry: `source_id` `alx.source.origen-comm-john`, `locus`, `license`, exactly three keys. Division right: Book VI div3 at line 24667, Chapter I div4 at line 24669; the source record names this file. Line span right (line 24727 begins "proceeded as far as the fifth volume", line 24735 holds "stirred up against us all the winds of wickedness in Egypt"). Fixed.

4. gregory-spark, `use_note.not_for` line 1. New: "c. 238 as a year the Address itself gives, when later editors supply it". anf06 line 2297: "[<i>Circa</i> a.d. 238.]", in the editor's bracketed heading note (lines 2290-2297). The Address gives no year. The old dangling guard is gone, and `means` still says "ascribed to Gregory Thaumaturgus". Jerome supports the ascription (npnf203 lines 40784-40786: "Theodorus, on his departure, wrote a panegyric of thanks to Origen, and delivered it before a large assembly, Origen himself being present"). Fixed. The date 238 and "usually dated c. 238" stand.

5. no-sun, `reading_card.sources.open`. Now "alx.source.origen-de-principiis, De Principiis IV.1.19, anf04 line 33869". Line 33869 lies between the Greek heading at line 33010 and the Latin heading at line 34120. The pointer now agrees with `divergence_note` and `historians_conclude`. Fixed.

6a. clement-possessions, `reading_card.whose_view`: "One teacher speaking to the wealthy, not how ordinary Christians used money." `use_note.not_for` line 3: "a picture of how ordinary Alexandrian Christians actually handled money, rather than one teacher's sermon". Both true of Quis Dives XVI (anf02 lines 56548-56558), one teacher's address. No record-talk left. Body removed (allowed for quote records). `status` moved to provisional. Fixed.

6b. a-doctrine, `reading_card.whose_view`: "Origen's case, made outside Alexandria. Much of what we have is his, so it is not automatically the community's." "Much" is milder than the reviewer's "Most" and makes no ranking. "outside Alexandria" stands on the card's setting locus (Contra Celsum written at Caesarea). Fixed.

Extra. gregory-spark, `reading_card.setting`. New: "Gregory, a young law student who later became a bishop in Pontus, in his farewell thanks to Origen at Caesarea, usually dated c. 238."
- "law student": Address V, anf06 lines 2805-2830 ("my education in the laws"; "my purpose to learn our laws"). Supported.
- "young": Jerome, De Viris 65, npnf203 line 40777 ("while yet a very young man"); Eusebius VI.30, npnf201 line 36682 ("although they were still young"). Supported.
- "later became a bishop in Pontus": Jerome, npnf203 lines 40776-40777 ("afterwards called Gregory, bishop of Neocæsarea in Pontus"); Eusebius, npnf201 lines 36681-36684 ("Remaining with him five years ... both of them were honored with a bishopric in the churches of Pontus"). Supported.
- The old "from Pontus" is gone. Jerome says he "went from Cappadocia to Berytus" (npnf203 line 40778), so the change removes a claim the ancient text sits uneasily with.
- New `sources.setting` loci: each line span checked and holds the words named. "anf06 editor's heading, c. 238 (line 2297)" correctly marks the date as the editor's.
- Self-consistency: `source_says` "Gregory gave up law, homeland and friends" and `not_for` line 4 (study at Caesarea) agree with the new setting.

## Second read of each changed record, whole

- a-doctrine: no two fields disagree. `divergence_note` ("a proof he 'holds'") and the new not_for line agree. Card 119 words by my count.
- clement-possessions: consistent. Card 119 words.
- demetrius: `modern_lens_note`, `open` and the new guard tell one story: an internal rupture reported by Eusebius; Origen's own account names a storm and an enemy, not a bishop. Card 118 words.
- gregory-spark: consistent, as above. Card 111 words.
- no-sun: consistent; the Greek-division reading now holds in every field that speaks of it.

The four records the round left untouched (clement-instructor, clement-rash-martyrdom, origen-scripture-senses, the-grades-here-in-the-church) had no round 1 findings; their diff from `ef6f6dd8` to `310dbeba` is empty.

## Dates

No date was listed to restore. `git diff 6a47f10f 310dbeba` on all nine records shows no AD year or span removed. The only date-bearing lines touched are gregory-spark's setting, which keeps "usually dated c. 238", and its new not_for line, which names c. 238 as the editors'. `years` fields are unchanged in all nine.

## Findings

None.

## What was searched

- Brief `REVIEW_FULL_R2_ALX.md`; round 1 review part 13; assignment list `alx_A13.txt`.
- `git diff --name-only ef6f6dd8 310dbeba -- records/alx`; `git diff ef6f6dd8 310dbeba` for the five changed records in this set; `git diff 6a47f10f 310dbeba` for all nine, grepped for years.
- Each changed record read whole at HEAD; "Round 1 review fixes" sections of the five notes files in `records_full_read_2026-12-20/alx/`.
- anf04 lines 41588-41600 (Contra Celsum II.55-56).
- anf09 line 24667 (Book VI), line 24669 (Chapter I heading), lines 24722-24738 (Commentary on John VI.1); source record `alx.source.origen-comm-john`.
- anf06 lines 2295-2299 (editor's heading note, c. 238), lines 2800-2832 (Address V).
- npnf201 lines 36564-36572 and 36678-36686 (Eusebius VI.30).
- npnf203 lines 40770-40787 (Jerome, De Viris 65).
- Reading-card word counts for four changed cards, by a short local script over the YAML.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
