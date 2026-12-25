# W1b summary: lpc, don, gallic

Proposed work for Mark's review. Nothing here is approved, no independent reviewer has checked it yet, and no live record was changed.

I checked 411 of the 412 claim records in these three worlds against a cited source. One is unresolved (`lpc.figure.pontius`): its question turns on a modern literature I did not open.

| World | Records | Source opened | Correct | Faulty | Faulty, blocking or major | Root faults |
|---|---|---|---|---|---|---|
| lpc | 103 | 102 | 81 | 21 (21%) | 14 (14%) | 15 |
| don | 153 | 153 | 55 | 98 (64%) | 73 (48%) | 42 |
| gallic | 156 | 156 | 122 | 34 (22%) | 15 (10%) | 15 |

"Faulty" means at least one claim needs a change, so a record with one wrong clause counts. A root fault is counted once, however many records repeat it. There are 155 findings in all: 154 from these records, plus the gallic voice instructions (W1b-155), which were outside the 412. There are 153 candidates.

## What the numbers mean
- **Don is high because its records come in twins and chains.** 42 root faults became 98 faulty records. Eleven records repeat one mistake about who appealed to the emperor at Arles, and nine repeat one about the council of Bagai.
- **The commonest root fault, 28 of 72, is a false "we have nothing on this".** The Library holds the evidence. Quotations are mostly sound. The exceptions are eight gallic terms whose quoted words were altered (W1b-145 to 152) and the reversed one below.

## Most serious first
1. **Gallic, grace** (W1b-133). The record says Job fought "with the grace of God alone". Cassian raises that idea in order to reject it, so the world's teacher is made to say the reverse on its central question.
2. **Gallic, life at Lerins** (W1b-025 to 028, 138, 155). The voice says it has nothing. Hilary's sermon, already cited, describes it. The voice's own instructions repeat the claim.
3. **Don, the 411 letter** (W1b-089 to 093, 128, 154). The records say no written Donatist self-defence exists. The bishops' long letter stands in the acts of 411.
4. **Don, rebaptism** (W1b-096 to 101). Tyconius reports a council of 270 Donatist bishops that let people in without it. The records call the practice constant.
5. **Don, Bishop Adeodatus** (W1b-001). A complaint of terror is translated as a boast. This needs a second Latin reader.
6. **Don, the fate of rivals** (W1b-002). The voice says no text speaks of it. Petilian does.
7. **Lpc, the lapsed** (W1b-013), **what Jesus taught** (W1b-014) and **the outsiders' view** (W1b-081). All three are false silences.

The other blocking findings, and every repeat, are in `findings.jsonl` (`severity`, `dependencies`).

## Limits
- The depth varies. For the gallic terms I located each quotation, then read its passage and the record's sense. I searched for contrary evidence where a claim invited it, not for every sentence.
- For lpc forces and gravities, whose own source lines are often placeholders (already in that world's gaps file), I supplied the lines myself.
- English from poor Latin scans (the 411 acts, Hilary, Eucherius, Prosper, Faustus, Victoria's trial) is mine and needs a second Latin reader.
- Modern scholarship in copyright was not opened.
- Two candidates still miss the readability floor: `don.core.donatism` and `don.force.caecilianist-victory-selects-survivors`. See `validation.md`.
