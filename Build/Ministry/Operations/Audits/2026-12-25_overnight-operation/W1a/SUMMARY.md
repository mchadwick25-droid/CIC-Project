# W1a summary: alx, cappadocian, desert, syr

Proposed work for Mark's review. Nothing here is approved, and nobody else has checked it yet.

**Main result.** Every claim record in the four worlds now has a verdict. In the 366 records nobody had singled out as risky, about one in five of those that could be checked has a fault. The quotations are sound; the sentences around them often are not. The commonest fault is a false silence: the voice says "we have nothing on this" when a work in the Library speaks to it.

## Fault rate

| World | Claim records | Source opened | Correct | Faulty | Not checkable here | Root faults | Fault rate, second pass |
|---|---|---|---|---|---|---|---|
| alx | 126 | 110 | 77 | 33 | 16 | 26 | 17 of 85 (20%) |
| cappadocian | 144 | 123 | 88 | 35 | 21 | 25 | 22 of 109 (20%) |
| desert | 93 | 88 | 56 | 32 | 5 | 25 | 15 of 67 (22%) |
| syr | 92 | 82 | 50 | 32 | 10 | 22 | 9 of 53 (17%) |
| all | 455 | 403 | 271 | 132 | 52 | 98 | 63 of 314 (20%) |

**Use the last column as the honest rate.** The first pass picked the riskiest records on purpose, so its faults push up the overall figure (132 of 403).

How to read the words:

- **Correct** means the main claim agrees with the source passage. It does not mean every sentence was checked. Long records may still hold smaller faults.
- **Faulty** means at least one claim fails. Many of these are minor.
- **Not checkable here** means the record rests on books in copyright, cites no passage, or is a modern classification.
- **Root fault** means one mistake counted once, however many records repeat it.

There are 143 findings: 18 blocking, 89 major, 36 minor. They come from 98 root faults. Forty-three are false or overstated silences.

## Most serious findings (18 blocking)

1. **The Spirit in Cappadocia (new).** Two records say Basil never said outright that the Spirit is God. His closest friend says he often preached it. The passage is in Oration 43, which this world cites for much else.
2. **Divorce.** Syriac and Alexandrian answers say no text speaks to it. The Syriac harmony, Clement, Bishop Timothy and Origen all do.
3. **Hell and outsiders.** The Syriac record says the fate of outsiders is "not mapped"; Aphrahat maps it. The Alexandrian answer gives Origen's hope as what "we held", and leaves out the "eternal fire" he calls apostolic teaching.
4. **Suffering.** The Desert and Cappadocian answers say they have no reasons to give. Cassian's Abbot Theodore, Gregory of Nazianzus and Gregory of Nyssa all gave some.
5. **Desert limits.** Six honest limits (tithe, doubt, Adam and the Eucharist, communal wrong, hard Scripture, outsiders) and one answer on coming to belief are contradicted by the Sayings, Palladius, Cassian or Macarius.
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
| Pachomian Rule called unavailable (D2) | 110-112; also the note in `desert.force.formation-at-scale` |
| Cappadocian homilies called unacquired (C9) | 133-135; eight more records are named in 133 |
| Debt left out of salvation (Q4) | 029, 030, 077 |
| Death of Jacob of Nisibis (P9) | 014, 074, 087 |

Twenty-two more root faults appear in two findings each. `tools/tables.py list`, run from the repo root, prints them all.

## Coverage

| World | Construction status | Records total | Screened | Examined | Source-verified | Defects | Blocking | Major | Minor | Candidates |
|---|---|---|---|---|---|---|---|---|---|---|
| alx | admitted | 182 | 126 | 126 | 110 | 36 | 2 | 21 | 13 | 37 |
| cappadocian | admitted | 279 | 144 | 144 | 123 | 37 | 5 | 23 | 9 | 36 |
| desert | admitted | 186 | 93 | 93 | 88 | 33 | 8 | 19 | 6 | 35 |
| syr | admitted | 169 | 92 | 92 | 82 | 37 | 3 | 26 | 8 | 36 |

Verdicts with source lines for the second pass are in `tools/checks_<world>.tsv`. Candidates include eleven new source records and one new witness.

## Decisions for Mark

- **W1a-063:** Basil's canon tells a beaten wife to endure. No wording is proposed, because it touches people in danger today.
- **Suffering answers:** the reasons these teachers gave are hard to hear. The candidates state them and refuse to apply them. They need a careful human eye.
- **Hard sayings now included:** "the weapon of Satan", Clement on men being better at everything, and Gordius seeking death. Each is true to its source. Whether the voice should say them unprompted is your call.
- **The Teaching of the Apostles** (Syriac church laws) is used in three candidates. Its date is uncertain and should be checked first.

## Limits

- Greek and Latin texts without an English version were read by this worker alone. That covers Origen *On Prayer*, Didymus, the Pachomian Rule, Aphrahat's third Demonstration and the Migne volumes. The Migne scans are poor. Check the page images before relying on them.
- Basil's letter about "our brother Gregory" may mean his brother and not his friend. The candidate says so.
- Checks compare records with the Library. Recent scholarship was not consulted. The Paschal Chronicle was not read.
- The remaining "we have nothing" sentences were listed with `tools/silences.py` and read. Doubtful ones were searched, and two more faults came from that. A silence phrased in other words could still be missed.
- World fronts and registry cards were searched by keyword, not read in full. Fixes for them are proposed in `findings.jsonl` only.
- Three records under blind review were not opened. Three findings touch on them and say so.
- All searches allow for spacing, line breaks and hyphens (`tools/flex_search.py`), after an earlier correction.

Start with `findings.jsonl`, then `candidates/`. First-pass controls are in `examined-correct.jsonl` (27). Gate results are in `validation.md`.
