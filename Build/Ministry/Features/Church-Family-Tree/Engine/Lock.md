# The tradition engine lock

The tradition engine is locked at version 1, as Mark ordered on 2026-12-07 (Decision-Log, the tradition engine lock). Each page and script a tradition run uses is listed with its fingerprint. A change to any of them passes only with a change order Mark names: its id is new in `Rulings.md` in the same change, and `python checks/check_lock.py --write <id>` sets it beside each changed line. `python checks/replay.py` must still pass, or be written again under the same order.

| File | Fingerprint | Change order |
|---|---|---|
| `Bar.md` | 49c110e4f04fbf7c | V1 |
| `Focus.md` | 6c4fe0a40ff6dcfc | V1 |
| `Foundation.md` | 23724b7ed6cf7fa6 | V1 |
| `Length.md` | a1336552757ec0a6 | V1 |
| `README.md` | 8e07cba3c25df192 | V1 |
| `Rulings.md` | bafe2b24f5e13908 | V1 |
| `checks/build_notes.py` | 7a92fcfd768ec891 | V1 |
| `checks/build_page.py` | 898c88ce08a11c89 | V1 |
| `checks/check_batch.py` | 0eb37d8b852f7c9b | V1 |
| `checks/check_brief.py` | 2c1321d2ee734f2e | V1 |
| `checks/check_lock.py` | 11892d8795b00e17 | V1 |
| `checks/check_pages.py` | 9dec58084578ab5c | V1 |
| `checks/check_record.py` | 7fb52b3a161bbc96 | V1 |
| `checks/check_rulings.py` | 17e2575e3730de3a | V1 |
| `checks/replay/post-apostolic-house-church.txt` | e60c087fbfd3f3ed | V1 |
| `checks/replay/sources.txt` | 15675eed3f3b5a07 | V1 |
| `checks/replay/syriac-edessa-nisibis.txt` | 75316f665f61f3fb | V1 |
| `checks/replay.py` | 2e831811628d9b05 | V1 |
| `checks/tally.py` | d21b0d81d0360db9 | V1 |
| `checks/test_checks.py` | c3f863df4936e06b | V1 |
| `standard/accessibility.md` | c9216dc5a444e931 | V1 |
| `standard/craft.md` | 28da41128558959f | V1 |
| `standard/rigor.md` | 18ff15c867b65b26 | V1 |
| `standard/telling.md` | 4ca0907c80b86bec | V1 |
| `standard/witness-aloud.md` | fd1f9da453eb14a7 | V1 |
| `steps/ai-skeptic.md` | c852bbe3ba0336aa | V1 |
| `steps/batch.md` | be7bcd45163ebbf8 | V1 |
| `steps/card-check.md` | 1cd99e83a42abbfb | V1 |
| `steps/card.md` | 0bf8bda2a19c8813 | V1 |
| `steps/changes.md` | 3ecda044cb98da2f | V1 |
| `steps/claims-check.md` | 66034c173fe0c05a | V1 |
| `steps/coordinator.md` | e4f926205f5f7c11 | V1 |
| `steps/judged-set.md` | f00e1954b785eff7 | V1 |
| `steps/outside-review.md` | ab8a6f74a98a4c86 | V1 |
| `steps/plan.md` | 52363c14d877d006 | V1 |
| `steps/recheck.md` | 4418e008035d3a39 | V1 |
| `steps/release.md` | 4398e1b517a8ad6d | V1 |
| `steps/research-check.md` | 141c124735da5135 | V1 |
| `steps/research.md` | 1c2dbce5e41966d4 | V1 |
| `steps/seats.md` | 8f2ebc6abc145a28 | V1 |
| `steps/source-check.md` | 843a8fa27480130d | V1 |
| `steps/thread.md` | 0038d29cb2ff3819 | V1 |
| `steps/write.md` | fd76eba6974c96b0 | V1 |
| `templates/Card-Handover.md` | 5952d934f197b3cd | V1 |
| `templates/Evidence.md` | b21ae0c85d1e16a5 | V1 |
| `templates/Plan.md` | 107056e6bbfb1427 | V1 |
| `templates/Research.md` | 0be00e927841da2a | V1 |
