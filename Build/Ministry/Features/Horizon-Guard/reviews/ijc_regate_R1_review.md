# ijc: record-talk sweep, reading bar for the touched fields (regate), review round 1

- World: ijc
- Reviewer: Opus
- Date: 2026-12-17
- Cycle reset: the regate rewrites are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
- Subject: the 9 field(s) rewritten in commit f8094e2d (`git show HEAD -- records/ijc/`), each compared old (HEAD^) against new (HEAD), and the table under "## Reading bar for the fields the sweep touched (regate), 2026-12-17" in `Build/Ministry/Features/Horizon-Guard/sweep/record-talk/ijc.md`.
- Verdict: **REVISE**

## Checks run

1. `PYTHONPATH=. python3 -m engine.m10.cli regate ijc --base origin/main` prints `regate ijc: PASS`. Every note it prints is a field unchanged from the base.
2. `rt_hits.py ijc` (the sweep's record-talk scan) prints `TOTAL 0`.
3. `PYTHONPATH=. python3 -m engine.m10.cli records ijc` prints `records ijc: PASS`.
4. Each rewritten field was compared with its HEAD^ text for (a) lost or changed claims, names, dates, numbers, qualifications and honest limits; (b) added material; (c) voice, fluency and flattening; (d) record-talk, false absence and out-of-window writers. Every replacement text below was scored with `engine.m7.turn_readability.score_turn`.

## Field verdicts

| record | field | verdict | note |
|---|---|---|---|
| `ijc.dw.ancient-custom` | positions[1] | PASS | Milan, hymn-singing, 386, and the limit on claimed antiquity kept. |
| `ijc.dw.baptism-threshold` | positions[0] | PASS | Unrepeatable, weighty, often deferred: all kept. |
| `ijc.dw.bread-made-body` | positions[2] | PASS | "Teaching for the newly baptized" is the plain sense of catechetical here; the limit on known dispute kept. |
| `ijc.dw.collections-discipline` | positions[1] | PASS | Proportional, God alone, not a fixed tenth set as law. |
| `ijc.dw.original-sin-transmitted` | positions[2] | PASS | "Against Eutyches" is the old "anti-Eutychian"; "real but occasional" kept. |
| `ijc.dw.room-for-hesitation` | positions[0] | REVISE | Finding 1. "in person" changes the meaning. |
| `ijc.dw.women-authority-cost` | positions[1] | PASS | Same claim. |
| `ijc.voice.craft` | flavor_notes[three-strands].note | PASS | All three claims kept; "nearness to the emperor" is the old "imperial proximity". |
| `ijc.voice.craft` | guard | PASS | "We keep to what office-holders wrote" is a fair plain form of "honest office-holder scope". |

## Findings (blocking)

**Finding 1. `ijc.dw.room-for-hesitation` positions[0].** (c) The drafter flagged this. "The hesitater wrote that letter in person" is wrong English for what it means: "in person" means being physically present, not writing for oneself. The old point was that the hesitation shows in the hesitater's *own* letter, a first-hand witness. Replacement:

> hesitation about the church's defining word shows at the founding council itself. The man who hesitated says so in his own letter

Score: FK 7.5, FRE 61.1. It adds nothing: the letter is his own and it records his hesitation, which is the old claim.

Verdict: REVISE
