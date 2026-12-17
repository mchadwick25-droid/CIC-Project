# Record-talk sweep, hal: translating-a-book guard, second ordered review
Reviewer: Opus
Date: 2026-12-17
Ordered by the project lead under his cap ruling ("Apply with one review", 2026-12-17); not counted toward the cap.
Scope: one line only, `hal.story.translating-a-book` `use_note.not_for`, third entry (`records/hal/story/hal.story.translating-a-book.md`, line 65).

Before: "treating the secret Hebrew teacher as showing a fluency that anyone but Jerome tells of"
On disk now: "treating the secret Hebrew teacher, known from Jerome's own account, as showing how fluent his Hebrew was"

## 1. Accuracy
- Jerome's own account is vendored. Ep. 84.3 (`cic/texts/npnf206_jerome-principal-works.xml`, lines 19006-19011): "What trouble and expense it cost me to get Baraninas to teach me under cover of night." Jerome himself adds that he has "frequently made mention" of his teachers in his works.
- Rufinus names the teacher too, in his Apology against Jerome (`cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 49453-49461, and later uses at 50310, 50355, 50477). He calls him "Barabbas". The NPNF note there says he "perverts" the name and points to Letter 84.3, so Rufinus takes the teacher from Jerome's own telling. Jerome answers the jibe at line 51610-51611.
- The new clause says the teacher is "known from Jerome's own account". That is true. It names where the knowledge comes from; it does not say no one else mentions him. Since Rufinus's mention derives from Jerome's letter, the attribution is also the right one. The line does not make the false claim Mark flagged.
- It fits the rest of the record: `absent_detail` calls the night teacher "Jerome's own accounts of his study and ... his self-presentation", and `modern_contrast` says the same.

## 2. Record-talk and absence claims
- `PYTHONPATH=. python3 /tmp/claude-0/s/827165464361/scratchpad/tools/rt_hits.py hal` returns TOTAL 0; no hit on translating-a-book.
- No absence claim. The old "anyone but Jerome tells of" was close to one; the new line asserts only a positive source.
- "account" here means Jerome's own narrative, not the project's records. It is not record-talk.

## 3. Still guards what it should
- The guard now attaches to the use itself: the teacher may not be offered "as showing how fluent his Hebrew was". That bars the move the previous review found the old wording missed ("his secret teacher shows how deep his Hebrew went").
- It bars degree only, which is the contested point in `hal.contested.hebrew-fluency`. The voice can still tell of the teacher, the night lessons and the study, as the story's `tellable_as` does.
- The clause "known from Jerome's own account" also tells the voice why the teacher cannot measure fluency: it is his self-presentation.

## 4. Reads plainly
- 20 words, one idea, active. "his" plainly points to Jerome. No Latinate filler.

## Engine check
- `PYTHONPATH=. python3 -m engine.m10.cli records hal`: `records hal: PASS`.

Verdict: PASS
