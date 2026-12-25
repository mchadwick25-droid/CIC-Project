# W1c summary: ijc, hal, pahc, rzg, witt

Proposed work for review. Nothing here is approved. Details: `findings.jsonl`, `candidates/`, `examined-correct.jsonl`, `fault-rate.json`, `validation.md`.

**Main pattern.** The quotations hold up. What fails is the speaker's statement that something is missing. A world tells a visitor "we have no such thing", and a source it already cites, or one the corpus map gives it, has it. These often fall on personal questions: grief, divorce, forgiving, unbelief, slavery, women and the Jews.

## Fault rate

| World | Source opened | Held | Faulty | Root faults | Other records repeating a fault | Records about nothing (missing) |
|---|---|---|---|---|---|---|
| ijc | 44 | 25 | 19 | 19 | 8 | 0 |
| hal | 36 | 17 | 19 | 16 | 5 | 1 |
| pahc | 53 | 26 | 27 | 27 | 10 | 1 |
| rzg | 42 | 21 | 20 | 16 | 7 | 1 |
| witt | 42 | 24 | 18 | 15 | 8 | 0 |
| All | 217 | 113 | 103 | 93 | 38 | 3 |

One rzg record is faithful in its own quotation and repeats a fault, so it is counted in neither column.

**Do not read this as "half the records are wrong".** I opened sources first for the records most likely to fail, so the rate for all records should be lower; I have not measured it. "Faulty" also runs from a wrong word to a false statement. "Held" means the claims named in `examined-correct.jsonl` match the source. It does not mean that every line of the record was checked.

109 findings: 27 blocking, 66 major, 16 minor. Eleven were already logged as open, fully or in part. Severity is my own judgment.

## Most serious

1. **Published site text.** The ijc page says Constantine "had once persecuted" the church. Lactantius says his first act as emperor was to restore Christian worship. The records repeat it (`ijc.story.vision-and-alliance`, `ijc.figure.constantine`, `ijc.force.constantine-alliance`).
2. `hal.demo.marriage-ending` and `hal.dw.marriage-ending` tell a visitor there was no ruling on remarriage. Jerome's Letter 55 is that ruling.
3. `hal.demo.suffering` tells a grieving visitor that weeping was never called faithless. Jerome called it "unbelieving".
4. `pahc.witness.prayer-and-struggle` says the manual has nothing on someone who will not be reconciled. Its first chapter says to bless those who curse you and pray for your enemies.
5. `pahc` says no enslaved person and no woman speaks in its texts. In the account of Justin's trial, Euelpistus and Charito both do.
6. `pahc.demo.lament-suffering` says no answer was ever given on why God allows suffering. Justin gives one.
7. `ijc.demo.woman-authority` says no woman held a church office. Chalcedon canon 15 regulates ordaining deaconesses.
8. `ijc.limit.earlier-windows` says martyrdom was not sought in these years. Sozomen and Socrates tell of a woman at Edessa who hurried to it with her child.
9. `rzg.gravity.council-led-authority-vs-consistorial-independence` says the two cities' ways of discipline "never had occasion to meet". In 1553 Calvin asked Zurich for support on exactly this.
10. `rzg.witness.defending-the-anabaptist-suppression` admits "civil force" and never says it meant drowning. The council's sentence on Felix Manz (January 1527) is in the Library. No voiced record tells that Geneva burned Servetus. `rzg.witness.triple-refusal` also says only "civil force".
11. `witt.demo.the-way-in` explains how a person joined and leaves out baptism. `witt.limit.record-thinnest` says it cannot report what the parish visits found; Luther did.
12. No record of `pahc` or `hal` tells what their writers said against the Jews.

## Needs a decision before use

- `pahc.gravity.martyrdom-meaning` and `pahc.gravity.boundary-drawing` rest on "only two witnesses" and "no other voice". Polycarp, Justin and Hermas supply more. The "Strand A only" labels depend on those claims, so I drafted nothing for them.
- The 1543 limit (`witt`) sits under an existing ruling. The candidate adds letters and does not describe the treatise.
- `ijc.dw.baptism-threshold` needs the Confessions licence widened by one chapter (IX.6).
- The two new records on the Jews, and the Servetus story, are new content, not corrections. They are left as they were.
- Katharina Zell's writings are in the Library. Entry OG-1 places her outside `witt`, and I left that boundary alone.

## Coverage

| World | Records | Screened | Findings | Candidates |
|---|---|---|---|---|
| ijc | 158 | 88 | 21 | 21 |
| hal | 163 | 101 | 20 | 26 |
| pahc | 151 | 102 | 29 | 27 |
| rzg | 122 | 84 | 21 | 24 |
| witt | 263 | 155 | 18 | 20 |

"Records" includes quotes and sources, which were not screened. Candidate counts include new source records.

- **Read in full:** all witness, contested, limit, story and figure records in the five worlds, all force and gravity records outside `witt`, and the `pahc` terms.
- **Read in part:** `witt` force and gravity descriptions, first part only. The 72 `witt` terms were only searched for sentences that claim something is absent or unique.
- **Source not opened:** `fault-rate.json` gives the count by record type. The gaps are largest in terms, forces, gravities and figures. Claims that rest on modern scholarship not held in the Library, such as most dating disputes, could not be checked.

## Limits

- No independent reviewer has read these findings or candidates.
- Repeats in world cores, facilitator briefs and site text are listed under `dependencies` where I found them. That was a phrase search, so a repeat in other words may be missed.
- Candidates add no new gate defects beyond the expected draft status. The gates do not test whether a claim is true.
