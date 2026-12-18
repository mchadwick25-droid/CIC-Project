# DeepSeek trial

A live test of cheaper voice models, run on 2026-12-17 at Mark's request: "remap my bedrock model from sonnet 4.5 to deepseek 3.2 and test the quality change". He approved it as `deepseek-voice-trial` with a $5.00 cap. Later rulings added Amazon Ergo 1.0, made Sonnet 4.6 the Claude arm, and added the real October Sonnet 4.5 answers as a reference. This was a test only: the live voice model and `render.yaml` were not changed.

- [Report.md](Report.md): the findings for Mark (quality, cost per turn, caching, spend, limits).
- [Rubric.md](Rubric.md): the Rigor-Comparison rubric plus readability and AI tells.
- `Reads/`: every answer (`turns_all.jsonl`, including the 2,048-token Ergo run as arm `ergo_2048`), the seeded copies, the blind key, every reader reply, the scored tables, the caching probes and this test's ledger lines. Sealed question wording is not stored here.
- `tools/`: the reading tools (export, seeds, scoring, reader briefs). They run from a work directory outside the repository, because their requests carry sealed wording.
- The harness itself is pure code in `Sandbox/DeepSeek-Trial/run_trial.py`. The Converse client it uses is `engine/provider/bedrock_converse.py`, which refuses to run outside a named, capped live test.
- Review page with every answer side by side: https://claude.ai/artifact/C86TvNvskGiCvCJHaJN5rt
- Ergo readability fix (Mark, 2026-12-17: "Let's try a modification to improve what ergo can be fixed and run again"; "Yes run the test"): arm `ergo_fix` in `Sandbox/DeepSeek-Trial/ergo_fix.py`. Ergo's voice calls get a writing note (short sentences, the grade target, no evidence labels spoken) as one more system block, and a draft that fails the NorthStar grade is redrafted once. Each call logs its draft number and grade, so one run shows the note alone (first drafts) and note plus redraft (final answers). Trial only: the live engine is not changed. Run with `--arms ergo_fix --live-test ergo-readability-trial --cap-usd 2`.
- [Ergo_Readability_Retest.md](Ergo_Readability_Retest.md): the retest of that fix (live test `ergo-readability-trial`, $2 cap, $0.58 spent), read blind beside the plain-Ergo answers. Data in `Reads/ergo_fix/`; reading script `tools/ergo_fix_read.py`.
