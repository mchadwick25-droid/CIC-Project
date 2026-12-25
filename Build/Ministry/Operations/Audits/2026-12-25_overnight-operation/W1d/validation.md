# Validation of the W1d candidates

**Gates.** `validate_all.sh` runs `validate.py` on the three worlds at the same time. It loads each world's records, runs every gate in `engine.m1.gates.run_all`, lays the candidates over that copy in memory, and runs the gates again. No record on disk is changed and no model is called. Keys are unset in the script.

    bash Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1d/validate_all.sh

**Result, 2026-12-25.** No new kind of gate finding.

| World | Candidates | Findings before | Findings after | Expected, for draft status | New |
|---|---|---|---|---|---|
| ijc | 13 | 51 | 64 | 13 | 0 |
| hal | 24 | 45 | 67 | 22 | 0 |
| pahc | 19 | 44 | 57 | 13 | 2, see below |

- **The two in pahc are not new faults.** `pahc.force.alexandria-emergence` already failed the reading level (grade 15.7, ease 20.8). The candidate is easier (13.8 and 30.9) but still fails, so the gate prints new numbers.
- **Three source records drafted by W1c are laid over first,** because these candidates cite them: `hal.source.jerome-ep84`, `pahc.source.justin-second-apology` and `pahc.source.martyrdom-of-justin`. Four more are new here: `hal.source.jerome-ep48`, `hal.source.jerome-ep66`, `pahc.source.theophilus-autolycus` and `pahc.source.tatian-address`.

**Smallest edits.** `build.py` replaces only the sentences listed in the `edits_*.py` files. It stops if a sentence is not found exactly once.

**Guards.** `guard_check.py` lists every guard reworded or added. None is dropped. Three were reworded because the source proves them wrong: `hal.term.propositum`, `hal.term.monachus` and `hal.term.monasterium`.

**To rebuild**, from the repository root: `build.py`, `validate_all.sh`, `results.py`. `pool.py` made the list of records.

**What the gates do not show.** They test shape, reading level, quotation wording and links. They do not test whether a claim is true. No reviewer has read these candidates.
