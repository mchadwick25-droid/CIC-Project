# W1a summary: alx, cappadocian, desert, syr

Proposed work for Mark's review. Nothing here is approved. An independent reviewer checked 106 of the findings (`claude/overnight-review`) and tested the fault rate. Two correction passes followed. The texts changed in the second pass, and the findings the reviewer did not reach, have not been re-checked.

**Main result.** Every claim record in the four worlds now has a verdict. In the 366 records nobody had singled out as risky, about one in five of those that could be checked has a fault of some kind, and about one in ten has a serious one. The quotations are sound; the sentences around them often are not. The commonest fault is a false silence: the voice says "we have nothing on this" when a work in the Library speaks to it.

## Fault rate

| World | Claim records | Source opened | Correct | Faulty | Not checkable here | Root faults | Any fault, second pass | Serious fault, second pass |
|---|---|---|---|---|---|---|---|---|
| alx | 126 | 110 | 76 | 34 | 16 | 27 | 18 of 85 (21%) | 9 (11%) |
| cappadocian | 144 | 123 | 86 | 37 | 21 | 26 | 24 of 109 (22%) | 12 (11%) |
| desert | 93 | 88 | 55 | 33 | 5 | 24 | 17 of 67 (25%) | 7 (10%) |
| syr | 92 | 80 | 47 | 33 | 10 | 23 | 11 of 53 (21%) | 7 (13%) |
| all | 455 | 401 | 264 | 137 | 52 | 100 | 70 of 314 (22%) | 35 (11%) |

**Use the last two columns as the honest rates.** "Any fault" is a floor. "Serious" means graded blocking or major. The first pass picked the riskiest records on purpose, so its faults push up the overall figure (137 of 401). Two Syriac records on hold are left out.

How to read the words:

- **Correct** means the main claim agrees with the source passage. It does not mean every sentence was checked. Long records may still hold smaller faults.
- **Faulty** means at least one claim fails. Many of these are minor.
- **Not checkable here** means the record rests on books in copyright, cites no passage, or is a modern classification.
- **Root fault** means one mistake counted once, however many records repeat it.

There are 150 standing findings: 13 blocking, 90 major, 47 minor. They come from 100 root faults. Forty-two are false or overstated silences. One finding (W1a-044) is withdrawn.

### Random sample

"Correct" rests on the main claim, so I tested how much that misses. I drew 12 records per world at random from those marked correct (seed 20261225, list in `tools/sample_2026-12-25.txt`) and went through each one sentence by sentence. Statements I could tie to a passage were compared with it. For some long records I relied on passages read earlier in the night and did not reopen them, so this check is closer than the first but still not complete. Interpretive glosses, and dates from modern studies, were not judged.

| World | Sampled | Fault missed |
|---|---|---|
| alx | 12 | 0 |
| cappadocian | 12 | 1 |
| desert | 12 | 0 |
| syr | 12 | 2 |

That is 3 of 48, about 6%, all minor. The sample is small: the true figure could be anywhere from about 1% to 17%. Those three are now counted in the table above. So one in five is a floor. The reviewer then tested 20 other records marked correct: none had a serious fault, and five had a small one. Those five are now counted too. Three were stale notes about sources, and the same kind of note stands in several records still marked correct (listed in W1a-133).

(No record was left unopened to sample from, except those that cannot be checked here.)

## After the independent review

The reviewer agreed that the fault is real in 105 of the 106 findings it checked, though it lowered some grades and asked for changes to some texts. Each reply is in the `review_response` field.

- **Withdrawn: W1a-044** (Desert, outsiders condemned). It rested only on the Macarian homilies, which this world's own source record gives to a neighboring milieu. Half of W1a-039 and half of W1a-040 fell for the same reason. The old draft is in `withdrawn/`.
- **On hold: W1a-018, 071 and 072**, until the date of the Teaching of the Apostles is checked. The drafts for 071 and 072 are in `on-hold/`. The draft for 018 no longer uses that text.
- **Regraded:** W1a-041, 057, 137 and 138 are major, not blocking. W1a-092, 110 and 115 are minor.
- **Years widened: W1a-051.** The event is about 415 and the record covered 330 to 360. The reviewer accepts the wider years.
- **Source fit:** where a silence is disproved by a work the world's records do not already cite, the `source_fit` field says why it belongs. One needs a decision: Palladius's *Dialogue* (W1a-118) is mapped to other worlds, not to Desert.

- **Guards restored.** Some drafts had dropped limits from the original records (the `not_for` lines). Seventeen drafts carry them again, and four more have a new guard because they bring in hard words (on suffering, the Jews and women). All are listed in `tools/guards.py`. The wording follows the reviewer's list where it gave one (`review/dropped-guards.md`). Two are safety-related, on self-chosen death: `alx.term.martys` and `cappadocian.dw.not-a-death-wish`. A guard was left out only where the finding shows it to be wrong, or where a new line covers the same ground.

## Most serious findings (13 blocking, with the major ones closest to them)

1. **The Spirit in Cappadocia (major).** Three records tell of Basil's silence and leave out his closest friend's account. In Oration 43, section 68, Gregory of Nazianzus says Basil held back "the exact term" in public for a time. In section 69 he says Basil often preached this truth when he could, and swore to it in private.
2. **Divorce.** Syriac and Alexandrian answers say no text speaks to it. The Syriac harmony, Clement, Bishop Timothy and Origen all do.
3. **Hell and outsiders.** The Syriac record says the fate of outsiders is "not mapped"; Aphrahat maps it. The Alexandrian answer gives Origen's hope as what "we held", and leaves out the "eternal fire" he calls apostolic teaching.
4. **Suffering.** The Desert and Cappadocian answers say they have no reasons to give. Cassian's Abbot Theodore, Gregory of Nazianzus and Gregory of Nyssa all gave some.
5. **Desert limits.** Five honest limits (tithe, doubt, the Eucharist, communal wrong, hard Scripture) and one answer on coming to belief are contradicted by the Sayings, Palladius or Cassian.
6. **Slavery.** Syriac hymns address enslaved believers; the limit says there is nothing.
7. **Cappadocian power and Eucharist.** Gregory of Nazianzus asked officials to punish rival Christians; the record says little is known. Gregory of Nyssa explained the change of the bread; the record says no one did.

## Major findings from the second pass

- **syr:** The acts of the synod of 410 were never opened. They use the title Catholicos and tell how the persecution ended. Aphrahat calls woman "the weapon of Satan", and names Marcion and Mani. Ephrem also argues like a philosopher.
- **alx:** Athanasius describes the city's churches. Clement joins martyrdom and contemplation, defines wisdom as knowledge, and allows one repentance after baptism. Origen's *On Prayer* and a book by Didymus are in the Library. Alexandria itself condemned Origen's books in 400.
- **desert:** Pachomius's Rule required everyone to read and to learn the Psalms and New Testament. The Rule in Jerome's Latin, and an account of the raid on Nitria, are in the Library but unused. The sayings often mention markets and wages.
- **cappadocian:** Standing at Sunday prayer was written law, in canon XX of Nicaea. Basil praised a martyr who gave himself up, and allowed just anger. Letters of his to Gregory survive.

## Faults repeated across records

Codes are in the `root_fault` field of `findings.jsonl`. Numbers are finding numbers.

| Fault | Records |
|---|---|
| Edessa's chronicle under-read (P7) | 009-012, 075, 086 |
| Secret teaching denied (Q3) | 025-028 |
| Sunday standing called unwritten (C5) | 128, 129, 140, 141; also `cappadocian.term.paradosis` |
| Basil's silence on the Spirit (C11) | 137-139 |
| Scripture in the desert "a few verses" (D1) | 107-109 |
| Pachomian Rule called unavailable (D2) | 110-112, 149; also the note in `desert.force.formation-at-scale` |
| Cappadocian homilies called unacquired (C9) | 133-135, 151; more records are named in 133 |
| Debt left out of salvation (Q4) | 029, 030, 077 |
| Death of Jacob of Nisibis (P9) | 014, 074, 087 |

Other repeated root faults appear in two or three findings each. `tools/tables.py list`, run from the repo root, prints them all.

## Coverage

| World | Construction status | Records total | Screened | Examined | Source-verified | Defects | Blocking | Major | Minor | Candidates |
|---|---|---|---|---|---|---|---|---|---|---|
| alx | admitted | 182 | 126 | 126 | 110 | 37 | 2 | 20 | 15 | 38 |
| cappadocian | admitted | 279 | 144 | 144 | 123 | 39 | 2 | 26 | 11 | 38 |
| desert | admitted | 186 | 93 | 93 | 88 | 34 | 6 | 18 | 10 | 36 |
| syr | admitted | 169 | 92 | 92 | 82 | 40 | 3 | 26 | 11 | 37 |

Verdicts with source lines for the second pass are in `tools/checks_<world>.tsv`. Candidates include eleven new source records and one new witness.

## Decisions for Mark

- **W1a-063:** Basil's canon tells a beaten wife to endure. No wording is proposed, because it touches people in danger today.
- **Suffering answers:** the reasons these teachers gave are hard to hear. The candidates state them and refuse to apply them. They need a careful human eye.
- **Self-chosen death (W1a-127):** the draft on Gordius praises a martyr who gave himself up. The reviewer warns that a visitor who asks may be at risk. Decide the wording with the Facilitator's part settled.
- **Hard sayings now included:** "the weapon of Satan", Clement on men being better at everything, and Gordius seeking death. Each is true to its source. Whether the voice should say them unprompted is your call.
- **The Teaching of the Apostles** (Syriac church laws): its date must be settled before W1a-071 and 072 can be used.
- **Words about the Jews (W1a-033):** what the voice says here is your decision, as the reviewer notes.

## Limits

- Greek and Latin texts without an English version were read by this worker alone. That covers Origen *On Prayer*, Didymus, the Pachomian Rule, Aphrahat's third Demonstration and the Migne volumes. The Migne scans are poor. Check the page images before relying on them.
- Basil's letter about "our brother Gregory" may mean his brother and not his friend. The candidate says only that it "may" speak of his friend.
- Checks compare records with the Library. Recent scholarship was not consulted. The Paschal Chronicle was not read.
- The remaining "we have nothing" sentences were listed with `tools/silences.py` and read. Doubtful ones were searched, and two more faults came from that. A silence phrased in other words could still be missed.
- World fronts and registry cards were searched by keyword, not read in full. Fixes for them are proposed in `findings.jsonl` only.
- Three records under blind review were not opened. Findings that touch on them say so.
- All searches allow for spacing, line breaks and hyphens (`tools/flex_search.py`), after an earlier correction.

Start with `findings.jsonl`, then `candidates/`. First-pass controls are in `examined-correct.jsonl` (27). Gate results are in `validation.md`.
