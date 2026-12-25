# W1e summary: the rest of rzg and witt

Proposed work for Mark's review. Nothing here is approved. This is the corrected version, after the fourth review (`claude/overnight-review4` at `3e08f826`). Details are in `findings.jsonl`, where each finding carries both grades and the reviewer's reasons, and in `candidates/`, `on-hold/` and `validation.md`.

## How many have a fault

**About one record in five has a serious fault, and about two in five have some fault.** I opened sources for all 133 claim records that W1c had left.

| World | Records | Serious, as reviewed | Serious, as I first graded | Any fault |
|---|---|---|---|---|
| rzg | 31 | 10 (32%) | 13 (42%) | 21 (68%) |
| witt | 102 | 18 (18%) | 23 (23%) | 36 (35%) |
| **Both** | **133** | **28 (21%)** | **36 (27%)** | **57 (43%)** |

- The reviewer read all 36 serious findings. None was a false alarm. Eight were lowered to minor.
- **One more was missed.** I had passed `witt.term.images` as correct, and the reviewer found a serious fault in it. With it the count is 29 serious (22%) and 58 with any fault (44%), from 41 separate mistakes.
- **These are floors.** The reviewer checked 12 of the 76 records I had passed. The other 64 have had no second reader.

**Main pattern.** The quotations are mostly sound. The faults are sentences that say "we have only this" or "we never did that". In witt, many come from not using the Book of Concord volume, Luther's letters or Kidd. In rzg, most forces list no source at all.

## Most serious

1. `witt.demo.someone-like-me` (blocking) and `witt.core.witt`: "we did not drive anyone toward it by force". Luther's 1529 preface says that people who refuse to learn should lose the Supper and their food, and be told that the government would banish them.
2. `witt.term.images`: forbids saying that Wittenberg smashed images. The volume it cites says that a crowd tore them down and burned them in 1522, and that Luther preached against it.
3. `rzg.limit.marburg-bolsec-perrinist-narrative` and `rzg.force.bolsec-controversy`: say only Calvin's letters survive, or leave out the prison and banishment. The Library has the trial papers, with Bolsec's own requests from prison.
4. `rzg.force.1541-ecclesiastical-ordinances-consistory-founding`: says the Consistory was independent from the start. The councils' final text says the reverse.
5. `rzg.force.wars-of-kappel-zwinglis-death`: invents the reason why the Second Helvetic Confession was written.
6. `witt.gravity.justified-by-faith-alone`: says that after 1531 the teaching lives on only in hymns and Table Talk. The Smalcald Articles of 1537 call it the first and chief article.
7. `witt.dw.scripture-judges-every-other-voice`: says no text speaks of Genesis and the origin of the world. Two do.

## Candidates

- **Ready for review: 43 changed records and 5 new source records.** 26 mend serious faults, 7 mend faults now graded minor, and 10 carry W1c's wording from its sample (125 to 134).
- **On hold: four**, in `on-hold/`, with the reviewer's reasons: confession, conscience, martyr and prayer (W1e-038, 039, 041, 043). Their findings stand; the wording does not.
- **Changed after review:** W1e-011 now says that the executions at Geneva rest on an editor's summary. W1e-027 cites two lines only, clear of Luther's words against the Jews. W1e-035 now runs to 1580 throughout.
- **Not yet reviewed:** those three changes, the images candidate and the 10 with W1c's wording.
- **Guards:** none is dropped. Eight are added and five reworded because the finding proves them wrong. The images guard now bars saying that Wittenberg's *teaching* called for smashing images.
- **Gates:** nothing new in either world.

## Limits

- I read each cited passage with a few lines around it, not whole works.
- The corpus map's row for Calvin's volume 8 covers the Servetus papers, not Bolsec's trial. It needs a new row before those papers are cited.
- The fullest account of the 1522 image-breaking is the modern editor's. Luther's sermon points the same way.
- I did not check the `source`, `quote` or `voice_craft` records.
- How to speak of the 1543 treatise and of Servetus is still held for Mark (W1c-058, 041).
