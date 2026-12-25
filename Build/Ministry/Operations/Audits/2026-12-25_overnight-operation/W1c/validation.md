# Validation of the W1c candidates

**Method.** `validate.py <world>` loads a world's records with `engine.m1.loader`, runs every gate in `engine.m1.gates.run_all`, then lays the candidate files over that copy in memory and runs the gates again. It reports only the differences. No record on disk is changed, no model is called, and the four API keys are unset.

    env -u ANTHROPIC_API_KEY -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY -u ELEVENLABS_API_KEY python3 Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1c/validate.py ijc

The full results are in `validation_<world>.json`.

**Expected result.** Every candidate carries `status: draft`, as the brief requires, so the `status-ready` gate names each one that compiles into a package. The script counts these as `expected_draft_status` and does not list them as defects.

**What the gates do not show.** They test shape, reading level, quotation wording and record links. They do not test whether a claim is true. Each claim rests on the source lines given in `findings.jsonl`. No independent reviewer has read these candidates.
