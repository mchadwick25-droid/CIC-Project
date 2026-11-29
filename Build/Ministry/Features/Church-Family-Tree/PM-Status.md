# Church Family Tree: project manager status, 2026-11-29 (hand-over 7, about 18:15 UTC)

For the project manager's first turn and each hand-over (`Brief-Kit/roles/project-manager.md`). Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## How the work runs now

- One planned stop per batch, at the finished drafts ([#1873](https://github.com/mchadwick25-droid/CIC-Project/pull/1873)). Thread context line 200,000 tokens ([#1871](https://github.com/mchadwick25-droid/CIC-Project/pull/1871)). No dollar caps on batch sessions. Recording runs: 25,000 credits, in Mark's words. Mark waived the sample-first stop for the batch 14 run only.
- Watch sessions by `get_session` numbers only; never read transcripts. Report a session past 200,000 tokens to Mark and stop nothing.
- Merging a session's own PR when CI is green is fine. No PRs for small status notes.
- The tree goes live when a PR merges into `main`. The container cannot reach churchfamilytree.com; Mark checks by eye.
- Mark's way: short messages; a link every time a PR, page or session is named; no defending or explaining; no new checks, limits or rules without his ruling; do not guess he is the holdup; one question at a time, only when blocked; report once when things finish.

## Done

- Batch 14: briefs [#1867](https://github.com/mchadwick25-droid/CIC-Project/pull/1867), recordings [#1874](https://github.com/mchadwick25-droid/CIC-Project/pull/1874) merged.
- Batch 15 traditions merged: Danubian [#1877](https://github.com/mchadwick25-droid/CIC-Project/pull/1877), Bardaisanite [#1878](https://github.com/mchadwick25-droid/CIC-Project/pull/1878), Modalist [#1879](https://github.com/mchadwick25-droid/CIC-Project/pull/1879).
- 64 KB card limit removed: [#1880](https://github.com/mchadwick25-droid/CIC-Project/pull/1880) merged 17:49 UTC (Mark: "Who said it must be under 64 kb that's crap made up stuff to make things harder"). Session https://claude.ai/code/session_01JMNsS9d3gCBFUWj6Nvwdwd is done.

## Running (numbers at about 18:00 UTC)

- **Era 1 brief, stage 5**, https://claude.ai/code/session_01JMNsSCfe2bkQJSmS4RbGCQ: 188,410 tokens (200,000 line close), $67.03. Waiting on [#1881](https://github.com/mchadwick25-droid/CIC-Project/pull/1881); it merges when green. Seen at 18:0x: all checks passed except Validate world-census (about 24 minutes), Engine test suite and Library validators, still running. Era brief not live until it merges.
- **Card session 2**, https://claude.ai/code/session_01JMNsS9Yf1QaNTLCiheWr2P: **435,283 tokens, past the 200,000 line**, $123.76. Working: Valentinian and Palestinian cards, then the six era 1 river cards (Latin West recheck running; Greek East list sent to the Library session). River cards are ON HOLD until Mark approves a river template, https://claude.ai/artifact/LZaQPJmyKJPkzcAgXu2oga .
- **Library session**, https://claude.ai/code/session_01JMNsSDAFUP2ggLTb8evd25: **478,778 tokens, past the 200,000 line**, $46.82. Proposing historians per river with rights status; writes nothing to the repo. Pages: https://claude.ai/artifact/LwfkHT7M8b2u4oo3Bc9TxX and https://claude.ai/artifact/AXi42vyrXUHEefA3NSmm6U .

## River cards: Mark's direction

A river card tells the whole river's story and timeline (not cut into eras), lists the most influential traditions and people and when, and its short description names the ways people know the river (Catholic, Eastern Orthodox, Early Church). The sweep may use summaries by several respected historians from inside the tradition plus one or more covering all rivers; outside voices kept to a minimum; where no clear inside voice exists, an expert who writes as an expert, not a critic, may stand in. Short credited quotations and paraphrase of in-copyright works are fine ("we can do research just like any other person").
Six era 1 rivers: Early Church (census lane on main still reads "Origin — before the lanes divide"; Mark says renamed, not confirmed in the file), Non-Nicene Traditions, Africa, Syriac East & Asia, Greek East & Orthodoxy, Latin West & Catholicism. Africa's river card (`Build/Ministry/Operations/Audits/2026-11-26_era1-cards/river-africa.layout.json`) exists but is era-bound and unreleased. The era 1 card itself is done (released 2026-11-26); no more work on it.

## Open with Mark

- Rule for "most influential" (A documented links and held sources only, recommended; B census counts; C writer's judgment checked), and how long each river's list runs.
- River template approval.
- Open-Gaps 456, 464, 467, 468-477.
- "Option b" for the era brief: no entry says what it is.
- Palladius, Modalist and Avida documented stories; Libya in Modalist modernCountries (Open-Gaps entries from the batch 15 releases).
- Stage Two Kit section 4 conflict: person briefs "wait for a new voice" vs Alice, which Mark has used.
- Unnamed-figure and vague-inference check ("a bishop without a name"): batch 15 only, or a standing review rule via kit change order. Not chosen.
- Whether to speed or trim the 24-minute census validation CI job.

## Remaining work, in order

1. Confirm #1881 merged and the era 1 brief live.
2. Valentinian and Palestinian cards (card session 2).
3. River cards, after template approval and the Library page.
4. Batch 15 recordings (three traditions and the era brief), all in Daniel, each under 25,000 credits once Mark names the cap; then the era recording player (the narration manifest is keyed by entry, so nothing plays an era recording yet; small code session, before the era brief is recorded).
5. Era 1 close-out: check against the definition (Decision-Log 2026-11-26 and 2026-11-28); Mark looks at the site; plan page https://claude.ai/artifact/VTgkTRdEJ2LZFXxcmcqqib updated; hand-over.

## Archived, do not touch

Card session 1; batch 15 stages 2, 3, review 2, research, slate, recording run; PM 5 and PM 6 sessions; previous manager `session_01JMNsSDQ5vsYZXqYHoF2ryn` does no further work.

## Standing cautions

- Quote only Mark's own words as his; check any rule a hand-over attributes to him against the Decision-Log.
- Say what is known from a record and what is a guess.
- Hand over before the manager's own context passes 200,000 tokens.

## Usage dashboard

"Church Family Tree use", https://claude.ai/artifact/DGSeJPe9pGmkCvoZ1zLj8P. Refresh: `python3 tools/cft_usage_report.py <outdir> 60`, upload `cft_usage.json` as an asset, point every dataset's `source.url` at it.

## Open items

| Item | Branch | Where it stands |
|---|---|---|
| Clement rework | `claude/cft-rework-clement` | Set aside: C or better not upgraded this pass. |
| `praat-parselmouth` | none | Recording sessions must `pip install praat-parselmouth` for `Build/tools/check_narration_chunk.py`. |
