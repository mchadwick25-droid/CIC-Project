# Open questions for Mark — the Edessa flood of 201 (story)

## 1. The written brief runs past a story's top of one part (after the write step, 2026-12-07)

**What the step pages say.** `Length.md`: a part runs up to about 3:30, which is 525 words; a story's usual and top is one part; "Nothing is ever cut for length: if the weighted story does not fit, it gets another part"; "A plan that needs more than its top goes to Mark with the reason."

**What happened.** The plan set one part of about 520 words and passed its test (seeker and skeptic: story, match yes). In writing, the author reported that the weighted story needs about 600 words and cut nothing. The brief is written as two parts: part 1, 410 words; part 2, 214 words (624 in all). Both parts at grade 7.7, ease 74; no hard limit broken.

**Choices.**
- A. Keep two parts (410 and 214), past a story's top of one.
- B. One part of about 620 words (about 4 minutes), past the 525-word part length; the author joins the two with no row lost. (Coordinator's recommendation.)
- C. The author plans again with the true length, and the plan is tested again.

**Mark's answer** (typed in the Antioch thread on 2026-12-07 and relayed to this thread by the Antioch coordinator, word for word): "that is fine legth for a story, dont break it". Read as choice B: one part of 624 words, nothing cut.

## Note: change order M9 applies to this run's plan test (2026-12-07)

Relayed from the Antioch coordinator, from the CFT parent coordinator: Mark's change order M9 (a plan that fails its second plan test no longer stops for him; the author writes from it with the seats' lines as notes, and the full check tests the brief). Mark's ruling, as recorded in PR #1938 (branch `claude/engine-plan-auto`, open; not yet on `main` or on this branch): "as i review the process i dont think my input is needed for the first stop, we should be able to auto the recomondation and move on without my clicking the button." M9 applies to this run. It made no difference here: the plan passed its first test (`PASS: plan 1 of 2`).

## Note: the run takes `main` (M11–M14), after the recheck and before the outside review is pasted (2026-12-07)

Relayed from the Antioch coordinator and checked on `main`'s Decision-Log (8305e295c): M11 locks the tradition engine (`Engine/Lock.md`); M12 moves every brief out of `Engine/work/`, so this folder moved from `Engine/work/edessa-flood-201/` to `Tradition-Briefs/syriac-edessa-nisibis/stories/edessa-flood-201/` (Antioch's closed folder moved unchanged to `Tradition-Briefs/antiochene-church-third-century/`); M13 and M14 add `Engine/kinds/story.md`, which the planner, author and source checker of a story read. Everything before this point (research to AI-skeptic) ran without `kinds/story.md`; it applies from the outside mend on. After the move, `check_record.py` and `check_brief.py` run clean on the new path, `check_lock.py` prints "122 locked files match Lock.md" and `replay.py` "2 standards replay exactly as locked". Lengths are provisional (Mark has ordered a study of length): every number is a guide, and nothing is cut to reach one.

## Note: the outside review (2026-12-07)

Mark pasted the outside review into the Antioch thread; the Antioch coordinator relayed it to this thread, and it is saved word for word as `Outside-Review.md`. It reached this thread through the Antioch thread, not from Mark here directly.

## 2. The blind reading against the live text (2026-12-07)

The live tree text and the engine's brief were set as X and Y in a randomly drawn order. Meanwhile, another thread had run the length study's ear step on the flood (the engine's brief as B, beside a 298-word telling as A), where Mark chose B. Asked for his X/Y verdict, Mark: "B no more comparisons needed". The X/Y reading is not taken; the key was never shown and is discarded. The first measure for this run rests on his length-study verdict for the engine's brief.
