# W1b summary: lpc, don, gallic

Proposed work for Mark's review. Nothing here is approved, and no live record was changed.

**Donatism: 44 root mistakes repeated across 104 records.** It is not that two thirds of the world is wrong. Records come in twins and chains, and many repeats are a single clause.

The independent reviewer has covered 115 of the 165 findings, including every serious one up to W1b-155, and rejected none. I have made the text changes they asked for. Not reviewed: some minor findings, and W1b-156 to 161 from my own second look.

I checked 411 of the 412 claim records in these three worlds against a cited source. One is unresolved (`lpc.figure.pontius`): its question turns on a modern literature I did not open.

| World | Records | Source opened | Correct | Faulty | Faulty, blocking or major | Root faults |
|---|---|---|---|---|---|---|
| lpc | 103 | 102 | 78 | 24 (24%) | 16 (16%) | 17 |
| don | 153 | 153 | 49 | 104 (68%) | 73 (48%) | 44 |
| gallic | 156 | 156 | 121 | 35 (22%) | 16 (10%) | 16 |

"Faulty" means at least one claim needs a change, so a record with one wrong clause counts. A root fault is counted once, however many records repeat it. There are 165 findings in all: 164 from these records, plus the gallic voice instructions (W1b-155), which were outside the 412. There are 160 candidates. Three more texts (W1b-071, 072, 123) concern self-chosen death and are in `held-for-mark/`, because the spoken wording must fit the Facilitator's safety rules.

**Serious faults, as the reviewer gives them:** don 73 of 153 records (48%), from 33 separate serious mistakes; lpc 14 of 102 (14%); gallic 15 of 156 (10%). The table is higher by two for lpc and one for gallic, because my second look then found three more that nobody has reviewed (W1b-156, 157, 161).

## How much did I miss?
Some. Two tests looked again at records I had first judged correct.
- **Mine:** 15 per world at random (seed 20261225). Four of 45 had a fault I had missed: lpc 1, don 2, gallic 1. That is about 9%, and could be anywhere from 2% to 21%.
- **The reviewer's:** don 3 of 12, lpc 1 of 8, gallic 0 of 8, all small.

So the "correct" column is too high, most of all for don. The table already counts the faults both tests found.

## What the numbers mean
- **Don is high because its records come in twins and chains.** 44 root faults became 104 faulty records. Eleven records repeat one mistake about who appealed to the emperor at Arles, and nine repeat one about the council of Bagai.
- **The commonest root fault, 31 of 77, is a false "we have nothing on this".** The Library holds the evidence. Quotations are mostly sound. The exceptions are eight gallic terms whose quoted words were altered (W1b-145 to 152) and the reversed one below.

## Most serious first
1. **Gallic, grace** (W1b-133). The record says Job fought "with the grace of God alone". Cassian raises that idea in order to reject it, so the world's teacher is made to say the reverse on its central question.
2. **Gallic, life at Lerins** (W1b-025 to 028, 138, 155). The voice says it has nothing. Hilary's sermon, already cited, describes it. The voice's own instructions repeat the claim.
3. **Don, the 411 letter** (W1b-089 to 093, 128, 154). The records say no written Donatist self-defence exists. The bishops' long letter stands in the acts of 411.
4. **Don, rebaptism** (W1b-096 to 101). Tyconius reports a council of 270 Donatist bishops that let people in without it. The records call the practice constant.
5. **Don, Bishop Adeodatus** (W1b-001). A complaint of terror is translated as a boast. This needs a second Latin reader.
6. **Don, the fate of rivals** (W1b-002). The voice says no text speaks of it. Petilian does.
7. **Gallic, Paesius and John** (W1b-161). The two old men's answers are swapped, and the record's lesson is built on the swap. The Latin settles it.
8. **Lpc, public penance** (W1b-156, 157). The record says it is found only in Cyprian's years. Augustine points to people his hearers had seen doing it.
9. **Lpc, the lapsed** (W1b-013), **what Jesus taught** (W1b-014) and **the outsiders' view** (W1b-081). All three are false silences.

The other blocking findings, and every repeat, are in `findings.jsonl` (`severity`, `dependencies`).

## Limits
- The depth varies. For the gallic terms I located each quotation, then read its passage and the record's sense. I searched for contrary evidence where a claim invited it, not for every sentence.
- For lpc forces and gravities, whose own source lines are often placeholders (already in that world's gaps file), I supplied the lines myself.
- English from poor Latin scans (the 411 acts, Hilary, Eucherius, Prosper, Faustus, Victoria's trial, Paesius and John) is mine and needs a second Latin reader.
- Modern scholarship in copyright was not opened.
- Two candidates still miss the readability floor: `don.core.donatism` and `don.force.caecilianist-victory-selects-survivors`. See `validation.md`.
