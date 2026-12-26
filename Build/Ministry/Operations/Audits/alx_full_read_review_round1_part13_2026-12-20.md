# alx full-read fix pass: independent review, round 1, part 13

Reviewer: independent Opus review, round 1

Diff read: `6a47f10fec1d786618199a196adf3dbeee11e809` to `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`. HEAD confirmed as `ef6f6dd8`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 6 non-blocking, 0 dates to restore)

| Record | Sentences changed | Result |
|---|---|---|
| alx.quote.a-doctrine-they-would-not-have-taught | 4 (modern_lens_note, not_for line 2, open, reads_differently_today) | Pass, two non-blocking (findings 1, 2) |
| alx.quote.clement-instructor | 1 (open) | Pass |
| alx.quote.clement-rash-martyrdom | 3 (contributes, whose_view, open) | Pass |
| alx.quote.demetrius-accused-him-bitterly | 4 (modern_lens_note x2, not_for line 3, open) | Pass, one non-blocking (finding 3) |
| alx.quote.gregory-spark | 3 (modern_lens_note, reads_differently_today, open removed) | Pass, one non-blocking (finding 4) |
| alx.quote.no-sun-no-moon-no-sky | 4 (divergence_note, not_for line 3, historians_conclude, modern_lens_note) plus locus | Pass, one non-blocking (finding 5) |
| alx.quote.origen-scripture-senses | 2 (modern_lens_note, reads_differently_today) plus locus | Pass |
| alx.quote.the-grades-here-in-the-church | 2 (modern_lens_note, reads_differently_today) | Pass |

Front matter in all eight: no confidence mark changed; `use_note.status` set to provisional; body emptied (allowed for quote records; the checker falls back to the source record's `edition` field, `engine/m1/quote_verbatim.py` lines 604-619); `means` is one sentence; `not_for` four lines or fewer; `text`, `speaker_or_author` and `license` untouched in the diff. No changed spoken sentence carries a record-talk word.

## Findings

1. NON-BLOCKING. alx.quote.a-doctrine-they-would-not-have-taught, `use_note.not_for` line 2: "the argument as settling the rising beyond doubt, when Origen gives it as a proof he holds against a critic". Source: `cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml`, lines 41593-41594: "But a clear and unmistakeable proof of the fact I hold to be the undertaking of His disciples". The guard itself is fair. But its "when" clause sets "a proof he holds" against "beyond doubt", while Origen's own word is "unmistakeable". A voice speaking as Origen could read the guard as forbidding his own word. Minimal fix: "the argument as proof for everyone, when Origen gives it as his own judgment ('I hold') against a critic".

2. NON-BLOCKING. Same record, `reading_card.reads_differently_today`: "Nobody dies for a story they made up. That shows they believed it, not that it happened; Origen calls it clear proof." The fixer's notes give the new words as "...though Origen calls it a clear proof of the rising"; the build thread's trim cut "of the rising". Now "it" can be read as their belief rather than the argument, and what it proves is not said. Same source lines 41593-41594. Meaning not reversed, so not blocking. Minimal fix: "...not that it happened. Origen calls it clear proof of the rising."

3. NON-BLOCKING. alx.quote.demetrius-accused-him-bitterly, `use_note.not_for` line 3. Old: "a claim that outside persecution, rather than his own bishop, drove Origen from Alexandria". New: "a claim that this passage tells of persecution from outside, when it tells of his own bishop's charges". The new guard is true of VI.8.4-5 (`cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, lines 33217-33233). But the fixer searched only Eusebius VI.26 and Jerome. Origen's own Commentary on John, which has a source record in this world (`alx.source.origen-comm-john`), says why he left: `cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml`, lines 24727-24733: "the obstacles presented by the storm in Alexandria ... We emerged from the storm, we were brought out of Egypt ... when the enemy assailed us with all bitterness by his new writings ... and stirred up against us all the winds of wickedness in Egypt". He does not name the bishop, so the old "his own bishop ... drove" still goes past the texts. But the record keeps `retrieve_when` "participant asks why Origen left Alexandria", and the new guard leaves that question with less than the texts give. Minimal fix: "a claim that outside persecution drove Origen from Alexandria, when he himself speaks of a storm in Alexandria and an enemy's hostile writings".

4. NON-BLOCKING. alx.quote.gregory-spark, consistency after `reading_card.open` was removed. `use_note.not_for` line 1 still reads "the Address's authorship and dating as settled, given the caveat that goes with it". With "Nautin disputed its authorship and date" gone (rightly: a grep for "Nautin" across `cic/texts` finds nothing, confirmed by the fixer's search), the record itself no longer states any caveat. The only caveat left is in `alx.source.gregory-address-to-origen`, `work` and `divergence_note`, which rest on the same unvendored scholar. The vendored editor treats the Address as Gregory's (`cic/texts/anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml`, lines 763-765: "The Panegyric, which was his valedictory"). The guard is harmless but points to nothing the record shows. Minimal fix: "the Address's authorship and dating as settled, when the source record marks them contested". Or let the lead decide whether the source record's Nautin note stands (see For the project lead).

5. NON-BLOCKING. alx.quote.no-sun-no-moon-no-sky, `reading_card.sources.open`: "alx.source.origen-de-principiis, De Principiis IV.1.19, anf04 line 33869; work field (Rufinus)". The fixer's correction is right: line 33010 is the heading "Chapter I., Sections 1-23 translated from the Greek", and IV.1.16 (lines 33725-33732) and IV.1.19 (line 33869) both fall inside that division, which runs to line 34120 ("Sections 24-End translated from the Latin"). The ANF also prints Rufinus's version of the same sections separately, from line 31899. So the pointer "(Rufinus)" now disagrees with the record's own `divergence_note` and `historians_conclude`. The pointer is not voiced. Minimal fix: drop "work field (Rufinus)" from that pointer.

6. NON-BLOCKING. Record-talk left in reading-card fields of records in this set, of the kind the fixers removed elsewhere ("survives", "evidence"):
   - alx.quote.clement-possessions (unchanged), `reading_card.whose_view`: "One teacher addressing the wealthy, not a record of ordinary Christians' money." Fix: "One teacher speaking to the wealthy, not how ordinary Christians used money."
   - alx.quote.a-doctrine-they-would-not-have-taught (changed, this field untouched), `reading_card.whose_view`: "His writings dominate the record, so it is not automatically the community's." Fix: "Most of the writings we have are his, so it is not automatically the community's."

## Dates to restore

None. No AD year or span was removed or changed in any record in this set. The fixers listed these dates as left in place, and the diff confirms it: a-doctrine `years` 248 and "c. 248"; clement-instructor, clement-rash-martyrdom, the-grades `years` 180 to 215; demetrius `years` 231 to 232 and "writing decades later"; gregory-spark `years` 238 and "usually dated c. 238"; no-sun `years` 203 to 254 and "Third century"; origen-scripture-senses `years` 203 to 254.

## Rulings on the fixers' unsettled items

- All eight records, dates left in place: policy, not a spoken-sentence ruling. Sent to the project lead unchanged.
- alx.quote.no-sun-no-moon-no-sky, the source record's `work` field ("English of Rufinus's Latin translation") not saying that Book IV ch. 1 sections 1-23 are translated from the Greek: the fact is supported (anf04 line 33010; line 34120). That field is not in this set. Sent to the project lead and the build thread.

No fixer in this set left a spoken sentence unsettled.

## Checks on the changed sentences (summary)

- a-doctrine: modern_lens_note "Origen himself still calls it a clear and unmistakeable proof of the fact" matches lines 41593-41594 word for word. open "It argues from conduct, not eyewitness testimony" is true of lines 41593-41600. The old "Origen claims no more" was a false limit; its removal is right.
- clement-instructor: open "How far it shaped believers who did not read, the book does not say" is a limit on one book; fair. The removed "unlettered majority" and "evidence" were unsupported and record-talk.
- clement-rash-martyrdom: contributes "witness as a whole life of faith, not a rush to death" stands on anf02 lines 37788-37791 ("a witness both by life and word ... shedding faith as blood along its whole life") and line 37819 ("those who have rushed on death"). whose_view and open are true of lines 37813-37827.
- demetrius: "a few sentences earlier" is safe. The praise is in VI.8.3 (npnf201 lines 33210-33214), two sentences before the quote opens and five before "But Demetrius, having nothing else". "a church history" removes an unsupported ranking. open "Demetrius's side is known only from what others report": I found no writing of Demetrius in the world's files. His letter is reported by the Palestinian bishops in Eusebius VI.19 (npnf201 lines 35391-35394) and by Jerome (npnf203 lines 40536-40538). Supported.
- gregory-spark: the love is "to the Holy Word ... and to this man" (anf06 lines 3017-3021), not "love of learning"; the change is right. The removal of the "weakened after Origen's rupture" sentence is right: Gregory's study came after the move to Caesarea (anf06 lines 2845-2865; npnf201 lines 36327-36333).
- no-sun: divergence_note, not_for line 3 and historians_conclude stand on anf04 line 33010 and Philocalia I.17 (`origen_philocalia_lewis1911.txt`, line 82). Rufinus's admission stands on anf04 lines 22340-22343 ("we have either omitted it, as being corrupt ... or we have brought it forward agreeably to the rule"). The new modern_lens_note last sentence stands on lines 33474-33478 ("for so we name the obvious sense") and lines 33735-33737 ("the history having taken place in appearance, and not literally").
- origen-scripture-senses: "Origen's" in place of "this world's" is right; whose_view already said so. The new locus lines 33474-33486 hold IV.1.11 ("For as man consists of body, and soul, and spirit, so in the same way does Scripture"). "Echoes 1 Thessalonians 5:23" is a gloss neither text cites; it was there before and is fair.
- the-grades: "Clement's reason for them is ... his own opinion" stands on anf02 line 47889 ("according to my opinion") and lines 47895-47898 ("by promotion in glory"). προκοπαί is the footnote at line 47889. The removed "nothing a modern denomination would recognize" was an unsupported universal.
- Trims by the build thread: a-doctrine (open, reads_differently_today), no-sun (historians_conclude: "is from the Greek" for "is translated from the Greek"), origen-scripture-senses (reads_differently_today). Only the a-doctrine trim blurred the meaning (finding 2).
- Consistency within the set: two records now tell De Principiis IV.1 the same way, as English from the Greek (no-sun; origen-scripture-senses). No two records in the set tell the same matter in different ways.

## Second read of unchanged records

The list held one record, so I read it: alx.quote.clement-possessions.

- text against anf02 lines 56548-56558 (Quis Dives Salvetur XVI): matches.
- source_says "Selling all means casting out the soul's passions, not wealth. Wealth is a tool, good or bad as used.": anf02 lines 56506-56518 ("Such an instrument is wealth"; "The renunciation, then, and selling of all possessions, is to be understood as spoken of the passions of the soul"). Supported.
- historians_conclude quote "more for the sake of the brethren than his own": lines 56551-56552, exact.
- open "He also warns the rich that trusting they are saved does not save them": XXVII, lines 56875-56880 ("Let it teach the prosperous ... nor is by any means saved by trusting and believing that he shall be saved"). Fair.
- contributes, reads_differently_today, modern_lens_note ("poor in spirit" of a rich man, lines 56557-56558): fair.
- whose_view: record-talk (finding 6). No other faulty sentence.

## For the project lead

- Dates: every year and span in this set rests on an editor or standard dating and was left as it was (list above). Ruling pending.
- `alx.source.origen-de-principiis`, `work` field: it says the whole work is "English of Rufinus's Latin translation". The ANF prints Book IV ch. 1 sections 1-23 twice, once from Rufinus (anf04 line 31899) and once from the Greek (line 33010). Do you want the field to say so?
- `alx.source.gregory-address-to-origen`: its `work` and `divergence_note` carry a dispute by a modern scholar that no vendored text holds. Records citing it now guard against the dispute without being able to state it (finding 4). Keep the note or drop it?

## For the build thread: same fault elsewhere

- No fixer's notes in this set name another record with the same fault. My search for "drove", "driven out" and "drive him" in `records/alx` found no record that says Demetrius drove Origen out.
- Finding 5 depends on the source record's `work` field above.

## What was searched

- `git diff` of the eight changed records between base and HEAD; every record read whole in the working tree; the fixer's notes for all nine records.
- anf04: Contra Celsum II.55-56 (lines 41550-41600); De Principiis Book IV division headings (grep for "translated from" and `<div4`; lines 27830, 29013, 31899, 33010, 34120); IV.1.11 (lines 33465-33500); IV.1.15-16 (lines 33675-33745); Rufinus's prologue (lines 22330-22345).
- `origen_philocalia_lewis1911.txt` lines 76-78 and 82; grep for "Thess".
- anf02: Stromateis IV.4 (lines 37785-37830); VI.13 (lines 47855-47902); Quis Dives XIV-XVI and XXVII (lines 56495-56560, 56868-56885).
- npnf201: Eusebius VI.8.2-5 (lines 33205-33233), VI.19 (lines 35385-35396), VI.26 (lines 36325-36335). npnf203: Jerome, De Viris 54 (lines 40526-40540).
- anf09: grep "storm"; Commentary on John VI.1 (lines 24715-24740). Confirmed `alx.source.origen-comm-john` names anf09.
- anf06: editor's introduction (lines 625-640, 760-775), Address VI (lines 2985-3030), Gregory's closing (lines 4205-4214); source record `alx.source.gregory-address-to-origen`.
- `records/alx`: grep for "Rufinus"; for De Principiis IV with "Latin"; for "drove", "driven out", "drive him".
- `engine/m1/spoken_fields.py` (quote spoken fields) and `engine/m1/quote_verbatim.py` (path resolution). I did not run the quote checker; the fixers report it clean.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
