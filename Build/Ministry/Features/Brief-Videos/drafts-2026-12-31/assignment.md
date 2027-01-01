# Assignment for the drafting threads, 2026-12-31

This is the common part of the assignment. Your opening message names the piece.

## What Mark asked for

He is away for about six hours. His words: "can you move the story proposals forward for the next several sets and build them through first draft. do 5 at a time [...] i will have my phone so i can approve if needed once in a whil. but if you do the research and story outline, have independent reviews per our standards".

So for this piece you do **not** wait for his approval of the plan. Go from research to a reviewed first draft, then stop. He reads the draft when he is back. Everything else that needs his word still needs it: recording, publishing, a pull request, a merge, any paid service.

Do not ask a question and wait. Make the sensible choice, write it down in `plan.md` under "For Mark to decide", and go on.

## What governs the piece, in this order

1. This assignment and your opening message.
2. This branch's `CLAUDE.md` and its `reviewer`.
3. `launch.md`: what you may and may not open, the two benchmarks, what Mark's edits have taught us, the rules for the draft and the limits. It was written for a tradition profile. For a person, a council or a story, use the description and length in `CLAUDE.md` and adapt the rest.
4. `independent-review-standard.md`, in the same folder as this file: the review standard.

## The steps

1. **Research** (`research.md`). Open the sources. Library first, then the open web. Note address and rights.
2. **Research review.** A fresh subagent, as the standard's Stage 1. Act on what matters.
3. **Plan** (`plan.md`, one page): the question; two or three ways in and your choice; the central experience in one sentence; the turn; the ending; what must be in it; what belongs elsewhere; what is uncertain; the target length; "For Mark to decide".
4. **Plan review.** Another fresh subagent, as Stage 2. It reads the research and forms its own view before it opens the plan. Settle the structure before you write prose.
5. **First draft** (`narrative.md`) and **Reference Brief** (`reference-brief.md`).
6. **Draft review**, two fresh subagents, as Stage 3. Reviewer A gets the narrative alone, answers the first-hearing questions, and only then opens the rest. Reviewer B is this branch's `reviewer`, with the narrative, the Brief and the sources.
7. **One revision.** Then have reviewer B verify the changed wording. If the structure changed a great deal, get one new first-time reader, who has not seen it before.

Give reviewers the standard and the files they need. Do not give them your reasoning, your own assessment, or earlier praise. They change no files. Never call your own check independent, and never call a reading a listening test. If a subagent cannot be started, say so in `review.md`.

`review.md` holds each review in full, with who reviewed, what they were given, what was withheld, and what you did about each consequential finding: historical correction, essential context, structure, accessibility, optional, or declined with the reason.

That is five or six subagents for a piece, and one round of revision. Do not add more. If a serious problem remains, stop and name it for Mark. All these threads share one weekly allowance.

## What today's work taught us

- *The Praying Children of Silesia*: the first version cut the history that made the story matter. Listeners must know what these people had lost or stood to lose.
- *Benjamin Lay*: the next version put so much in that Mark said, "it is hard to follow and there are things left haning". Of its last lines he asked, "like what does it mean those remaining?" **Say plainly what each thing means, the first time we hear it.** One thread to follow. Few dates, few names, few meetings. Nothing introduced and then dropped.
- Pieces have been running long. The first five drafts of this evening came out at 1,280 to 1,460 words, about nine minutes, and the density shows. Count 142 spoken words a minute. **Plan for about 1,000 words, and finish at or under 1,150 (a tradition or a council) or 1,050 (a person or a story). Count before you commit the draft. Reviewers usually ask for additions: when one goes in, something of the same length comes out. If the piece still cannot fit, leave it at the limit and tell Mark in `plan.md` what you left out and why it matters.** Get there by choosing fewer episodes and people at the plan stage, not by squeezing sentences afterwards.
- A new name, date, place or meeting costs the listener something each time. Leave a person unnamed when the name is not needed again.
- Tell the listener where we are and who is speaking. Avoid stacks of "he says" and "it is said".

## Mechanics

- Work only in `work/<name>/`, and commit and push only to your own branch, after every step, so that nothing is lost.
- Your settings do not allow messages to the coordinating thread. It watches your branch instead. Begin the subject line of your last commit with **`DRAFT READY:`** and the title. If you cannot go on, use **`BLOCKED:`** and the reason.
- Avoid commands that stop for approval while Mark is away, such as `rm -rf` or a forced push.
- Do not put any model's name in files or commits.
- End with a short message to Mark in your thread: the title and length; the story in two sentences; the choices that are his; anything a reviewer still objects to; then the full draft.
