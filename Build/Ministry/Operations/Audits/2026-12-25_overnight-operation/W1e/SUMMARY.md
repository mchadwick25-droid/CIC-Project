# W1e summary: the rest of rzg and witt

Proposed work for Mark's review. Nothing here is approved, and no reviewer has read it. Details are in `findings.jsonl`, `examined-correct.jsonl`, `candidates/` and `validation.md`.

**Every claim record in these two worlds has now had a source opened,** counting W1c's work. I took the 133 that W1c had left.

## How many have a fault

| World | Records opened | Held | Any fault | Serious fault | Separate mistakes |
|---|---|---|---|---|---|
| rzg | 31 | 10 | 21 (68%) | 13 (42%) | 18, of which 4 repeat W1c's |
| witt | 102 | 66 | 36 (35%) | 23 (23%) | 22, of which 8 repeat W1c's |
| **Both** | **133** | **76** | **57 (43%)** | **36 (27%)** | **40** |

- These are all the records that were left, not a sample. "Serious" means blocking or major. One is blocking and 35 are major.
- By type, the witt terms hold up best: 51 of 62 are right. The rzg forces are worst: 10 of 13 have a fault.
- A script looked for 809 quoted passages of the witt records in the Library and found 702. I read the list of the other 107: they are mostly the build's own words, or quotations that were trimmed or reworded.

**Main pattern.** Same as W1c. The quotations are sound. The faults are sentences that say "we have only this" or "we never did that". In witt, many come from not using the Book of Concord volume, Luther's letters or Kidd. In rzg, the forces mostly list no source at all.

## Most serious

1. `witt.demo.someone-like-me` (blocking) and `witt.core.witt`: "we did not drive anyone toward it by force". Luther's 1529 preface says that people who refuse to learn should lose the Supper and their food, and be told that the government would banish them.
2. `rzg.limit.marburg-bolsec-perrinist-narrative`: says only Calvin's letters survive for Bolsec. The Library has the acts of his trial, with his own requests from prison.
3. `rzg.term.providence`: says Zwingli's book on providence is not held. It is, in English.
4. `rzg.force.1541-ecclesiastical-ordinances-consistory-founding`: says the Consistory was independent from the start. The councils' final text says the reverse.
5. `rzg.force.wars-of-kappel-zwinglis-death`: invents the reason why the Second Helvetic Confession was written.
6. `witt.gravity.justified-by-faith-alone`: says that after 1531 the teaching lives on only in hymns and Table Talk. The Smalcald Articles of 1537 call it the first and chief article.
7. `witt.dw.scripture-judges-every-other-voice`: says no text speaks of Genesis and the origin of the world. Two do.
8. `witt.term.pope-and-antichrist` and `witt.term.conscience`: their guards forbid the voice to say things that the sources do say.

## Candidates

- 46 changed records and 5 new source records. 36 mend this pass's serious faults. The other 10 carry W1c's wording from its sample (125 to 134). All are the smallest edit to the original, in draft.
- Gates: nothing new in either world. Two long records stay above the reading limit, as they were before, and now score better.
- 9 guards are added where new text brings in banishment, execution, martyrdom or election. Six are reworded because the finding proves them wrong. None is dropped.
- The 21 minor faults have wording but no candidate. The Marburg contradiction in `witt.term.sacrament-of-the-altar` is recorded as W1e-058 and is not counted in the rates.

## Limits

- I read each cited passage with a few lines around it, not whole works. For the 51 terms that held, a script found the quotations and I read the text around them.
- Kidd's report of executions at Geneva in 1555 is his summary of registers that the Library does not hold.
- I did not check the `source`, `quote` or `voice_craft` records.
- How to speak of the 1543 treatise and of Servetus is still held for Mark (W1c-058, 041).
