# Validation of the W1d candidates

**Gates.** `validate_all.sh` runs `validate.py` on the three worlds at the same time. It loads each world's records, runs every gate in `engine.m1.gates.run_all`, lays the candidates over that copy in memory, and runs the gates again. No record on disk is changed and no model is called. Keys are unset in the script.

    bash Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1d/validate_all.sh

**Result, 2026-12-25, after review 4.** No new kind of gate finding. The six files in `on-hold/` are left out.

| World | Candidates | Findings before | Findings after | Expected, for draft status | New |
|---|---|---|---|---|---|
| ijc | 10 | 51 | 61 | 10 | 0 |
| hal | 22 | 45 | 66 | 21 | 0 |
| pahc | 18 | 44 | 56 | 12 | 2, see below |

- **The two in pahc are not new faults.** `pahc.force.alexandria-emergence` already failed the reading level (grade 15.7, ease 20.8). The candidate is easier (13.8 and 30.9) but still fails, so the gate prints new numbers.
- **Three source records drafted by W1c are laid over first,** because these candidates cite them: `hal.source.jerome-ep84`, `pahc.source.justin-second-apology` and `pahc.source.martyrdom-of-justin`. Three more are new here: `hal.source.jerome-ep66`, `pahc.source.theophilus-autolycus` and `pahc.source.tatian-address`.

**Smallest edits.** `build.py` replaces only the sentences listed in the `edits_*.py` files. It stops if a sentence is not found exactly once.

**Guards.** `guard_check.py` lists every guard reworded or added. None is dropped. Three were reworded because the source proves them wrong: `hal.term.propositum`, `hal.term.monachus` and `hal.term.monasterium`.

**To rebuild**, from the repository root: `build.py`, `validate_all.sh`, `results.py`. `pool.py` made the list of records.

**What the gates do not show.** They test shape, reading level, quotation wording and links. They do not test whether a claim is true. Review 4 read the candidates for the serious findings (`review4-verdicts.json`), but not the ones for W1c-112 to 124.
