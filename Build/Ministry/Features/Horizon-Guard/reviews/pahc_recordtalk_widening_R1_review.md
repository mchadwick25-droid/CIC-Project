# Record-talk sweep, pahc: detector widening, R1 review
Reviewer: Opus
Date: 2026-12-16
Cycle reset: Mark's ruling A widened the detector after clearance (significant new material, Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
Scope: the edits logged under "## Detector widening, new cycle (Mark's ruling A, 2026-12-16)" in sweep/record-talk/ pahc.md. Text read on disk and in `git diff -- records/pahc`.

## Per-edit verdicts

**pahc.gravity.authority-consolidation, description. Sound.**
"Both regions show the same pressure: authority had to be actively organized." The claim is the same: the pressure appears in both regions. The disputed part, one overseer against a council of elders, is still named as disputed in the sentences before.

**pahc.gravity.liturgical-practice, description. Sound.**
"Ignatius shows it for Antioch and Asia Minor, and Justin shows it separately for Rome." Both witnesses, both regions, and their independence ("separately") are kept. The witnesses match the record's manifestations (Smyrnaeans 8, Philadelphians 4; Justin). 17 words.

**pahc.gravity.state-pressure, description (two sentences). Sound.**
"The danger shows on its own terms in Rome, through Tacitus's account of Nero. It shows separately in Antioch and Asia Minor, through Ignatius's own arrest." Same two regions and the same two witnesses. The limits that follow (Pliny adds an example, not a region; the joined-up picture is the disputed part) are untouched.

**pahc.story.pliny-interrogation, use_note.not_for. Sound.**
"ministrae as a sure office of deaconess". Same guard. It agrees with the telling ("It may be a title, deaconesses. We cannot be sure").

**pahc.witness.our-own-failures, use_note.means. Sound.**
"...is this world's clearest institutional conflict, which we have only from the intervening party's account." The one-sided limit is kept at full strength. 25 words.

## Gate results
- `rt_hits.py pahc`: TOTAL 0.
- `python3 -m engine.m10.cli records pahc`: PASS.

## Findings
None.

Out of scope, logged for the near-form list: the `text` of pahc.witness.our-own-failures still says "one side's account is what survived". The past tense "survived" slips past the "what survives" pattern (fleet near-forms file).

Verdict: PASS
