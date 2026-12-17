# Voice and stance

Mark's ruling of 2026-12-16 ("A", option 5 of the rigor comparison): today's engine adopts an in-world voice-and-stance section for every world, each world going live only after a blind test shows the gain.

- [Plan.md](Plan.md): what is built, the test, and the rule for going live. Filed before any run.
- [Report.md](Report.md): each group's results and what went live.
- [questions.json](questions.json): the ten questions each later world is tested on. Sealed wording appears by hash only. alx, syr and pahc reuse `../Rigor-Comparison/questions.json`. `answer_notes_sha256.json` fixes the answer notes by hash.
- `passages/`: every reviewed passage, live or not. A live passage is also in `Build/worlds/<code>/<code>_Voice_and_Stance.md` and the world's `voice_craft` record.
- `provenance/`: the cleaning and drafting briefs, the rules they wrote to, the cleaning change tables and the Fable grounding tables. The reviews are in each world's `Review-Artifacts/`.
- `Reads/`: per round, the key, the final per-answer scores, the comparison and the cost data.
- `tools/`: the test patch (`vs_prompt.py`, `drive_vs.py`) and helpers. They run from a scratch working set outside the repository, beside the rigor comparison's `tools/`.
