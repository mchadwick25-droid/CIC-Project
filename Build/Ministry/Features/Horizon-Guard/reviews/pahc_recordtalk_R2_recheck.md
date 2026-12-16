# Record-talk sweep, pahc: round 2 recheck

Reviewer: Opus. Date: 2026-12-16. Scope: R1 findings and round-2 edits.

Verdict: REVISE

## R1 findings

1. `pahc.witness.apostolic-practice` positions[1]: resolved. "...about themselves. It is not proof." is on disk.
2. `pahc.quote.melito-no-phantom` not_for: resolved. "a sure second voice, independent of Ignatius, backing his argument..." keeps "secure".
3. `pahc.story.day-under-bishop-and-presbyters` not_for: resolved. "a real person we have an account of, who lived under both patterns".
4. `pahc.force.two-ways-catechetical-inheritance` description: resolved. "The Didache's own version comes from one community..." points at the Didache.
5. `pahc.gravity.boundary-drawing` description: the three named phrases are changed ("Two more texts bear on this gap", "not a sure one", "a direct witness tells of it"). But the fix left a broken reference. See round-2 finding 1.
6. `pahc.craft.chloe-voice` identity: resolved. "as its own texts show it".
7. `pahc.quote.two-female-slaves-who-were-called-deaconesses` not_for: resolved. "the women's service" now agrees with the V7 modern_lens_note ("Whether it was an office is not settled").
8. `pahc.core.house-church` thin_topics (enslaved): resolved. "almost no enslaved voice of ours is heard (Hermas says he was once sold, though another copy differs)" agrees with the V7-fixed `pahc.limit.enslaved-voices` and `pahc.witness.what-we-never-settled`.
9. Readability: Pliny resolved (two sentences, on disk as given). Ignatius NOT resolved. See round-2 finding 2. The round-2 log says the Ignatius line was "already in the reviewer's wording from round 1". It is not: the file still has one 26-word sentence joined by a dash.

## Round-2 edits: findings

1. `pahc.gravity.boundary-drawing` `description`: "The second check is stronger." now has nothing to refer to. The R1 fix removed "have been checked" from the sentence before, so there is no first check. "Check" is also the same researcher framing R1 finding 5 removed. The paragraph before keeps the same framing, untouched: "A confirmed, independent third witness from Asia Minor could strengthen the case. None has been found, and none is assumed." "None has been found" describes a modern search, and "confirmed" grades evidence; both sit inside the passage R1 finding 5 covered. Before: "The second check is stronger." After: (unchanged). Fix: "The second text is stronger." And: "A sure third witness from Asia Minor, independent of Ignatius, would strengthen the case. We have none, and none is assumed."
2. `pahc.story.ignatius-guarded-journey` `absent_detail`: R1 finding 9 was not applied. Before: "No text of ours tells of Ignatius's arrival in Rome or his execution - the letters end before that point, and we hold no account of it." After: (unchanged). Fix: "No text of ours tells of Ignatius's arrival in Rome or his execution. The letters end before that point, and we hold no account of it."

No other round-2 edit adds or loses a fact, weakens or widens a limit, or uses a banned word. None breaks a rule on the "never do" list. No record-talk edit changes a V7 fact: the first-Clement, outsider-view, material-remains, ministrae, Hermas, enslaved-voices and apostolic-practice V7 wording is intact. The boundary-drawing manifestations[2] change in the diff is V7 fault "rival eucharist (gravity)", not a record-talk edit.

## Lister

`rt_hits.py pahc`: TOTAL 0. `python -m engine.m10.cli records pahc`: PASS. Note for the detector (not a finding): it does not catch "confirmed" used as grading ("A confirmed, independent third witness"; "It is confirmed independently in Antioch and Asia Minor" in `pahc.gravity.liturgical-practice`; "confirmed on its own terms" and "confirmed separately" in `pahc.gravity.state-pressure`; "confirmed in both regions" in `pahc.gravity.authority-consolidation`). Only the first was in this round's scope. The others were outside R1 and R2 and were not judged here.
