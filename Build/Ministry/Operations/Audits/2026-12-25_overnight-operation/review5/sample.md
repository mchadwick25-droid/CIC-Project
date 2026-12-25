# Sample

- Findings: all 41 (4 blocking, 14 major, 23 minor), so no sampling.
- Controls: 15 texts that W4d rated and passed. Pool: 169 rated texts with no finding. Seed `20261225`; one text drawn from each of the 10 eras, then 5 from the rest. Script: `scripts/sample.py`.
- `scripts/rate.py` works out the rates: (faulty texts + 169 × share of controls with a fault) ÷ 203, with a 95% Wilson range on the share. Weighting by era instead gives about the same (27% and 12%).
- “Read” in `controls.jsonl` means the main text. The stories and side notes were read only where a question led there. The rates are for main texts.
- In the Montanism and Alexandria texts, lines naming the Easter question were filtered out by script and not read.

Drawn: alexandria-catechetical, montanism-the-new-prophecy, persian-church-of-the-east-early, british-welsh-christianity, coptic-christianity-under-early-islam, the-franciscan-movement, hesychasm-and-the-palamite-synthesis, the-bosnian-church, puritanism, church-of-the-desert-huguenots, st-thomas-christians-two-obediences, transylvanian-unitarian-church-1660-1906, christian-science, catholic-lay-renewal-worlds-catholic-worker-foco, the-anglican-communion-twentieth-century.
