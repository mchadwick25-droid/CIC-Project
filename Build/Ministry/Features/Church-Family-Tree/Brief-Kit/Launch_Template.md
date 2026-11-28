# Church Family Tree stories: {NAMES} (era {ERA}, batch {BATCH}): launch

The project manager pastes this as the first message of a new batch session, once Mark has said yes to the batch. Three or four stories per session.

---

Run the Church Family Tree stories for **{NAMES}** end to end on the brief kit. Read `CLAUDE.md`, then `Build/Ministry/Features/Church-Family-Tree/Brief-Kit/Kit.md`. The kit and its role prompts in `Brief-Kit/roles/` hold every standing rule. You orchestrate on Sonnet and stay small. Send each role prompt to a fresh hand, filled in with the story header the kit describes and nothing else, and set the hand's model as the kit names it. Keep each hand's short reply, run the tools and keep only their summaries. Never read a source, an excerpt, a draft or a review file yourself. A Sonnet hand applies each exact change word for word that no role prompt assigns. At 60,000 tokens of context, hand over from the batch README. Research, writing, revision and the three reviews (outline check, brief review, final check) are each a fresh Opus hand; the card is a Sonnet hand; release is a Sonnet or Haiku hand. There are no other reviews. Run the grade's readers on all the session's drafts, then each brief review, before any revision (Kit, Part 3, step 4).

**The batch.** Mark's yes to it: {HIS WORDS, QUOTED, WITH THE DECISION-LOG ENTRY OR CHAT DATE}. **The stories.** For each: {NAME} ({KIND}), {SLUG}, its census home {TRADITION}, its card file {CARD}. {THE DECISION-LOG ENTRY WHERE MARK APPROVED IT.} {"APPROVED BEFORE THE KIT AND REVIEWED HERE", OR "NEW".} Run `python tools/list_story_status.py --write` and read era {ERA} in `Story-Ledger.md` first.

**Settled work.** Check only the text this session writes or changes; approved briefs and cards are settled (Kit, Keeping the kit clean).

**Where things go.** Each story's folder is `Build/Ministry/Operations/Audits/<date>_stories/{SLUG}/`, named for the slug as the kit's tools expect, and the grade's reads of all the drafts go in one grade folder beside them, `Build/Ministry/Operations/Audits/<date>_stories/grade-batch-{BATCH}/`. Before the first story starts, write the batch README, `Build/Ministry/Operations/Audits/<date>_stories/README.md`, in the batch folder. It lists each story's step, its open items and its rulings. Keep it current at each step, so a fresh session can pick up from it.

**Stops for Mark**, each reported to him directly, with its one-line summary to the project manager (Kit, Part 3): the slate check (step 0), on one page; the hearts, with each story's tier and length; a BLOCKING outline finding not applied; a blocking fault the final check cannot settle; the finished briefs before release, all of the batch's on one page, which the project manager brings to Mark; a sibling or shape question; and any recording, in his own words with a credit cap.

**Release.** One pull request into `main` for each story, merged when CI is green, then check churchfamilytree.com. Open-Gaps entries at the next free number. Promotion to `live` is Mark's call. Report each story's cost from this session's record, with the cost of each hand, in its release. Start no story beyond those named here.
