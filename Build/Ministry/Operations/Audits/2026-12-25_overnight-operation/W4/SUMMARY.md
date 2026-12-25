# W4, Church Family Tree: summary

Proposed work for Mark's review. No live text was changed. The night's independent reviewer confirmed all ten blocking findings, one of them (W4-022) with a change of wording. W4-018 and W4-039 were corrected as the reviewer asked, and so were two of the drafts.

## The main result

**The short "documented stories" are the weak point.** Of 511, 463 carry the note "primary text not yet read". That pattern was known. What is new is how often the primary text, now in the Library, contradicts them. The errors sit mostly in eras 1 to 7, in vivid details: who did it, why, and how it ended. The people profiles are much better, and a random sample now bears that out (see “Fault rate”). In three cases the tree's own profile is right and its story is wrong (Apollinaris, Victor of Tunnuna, Ulfila).

## Most serious (all with replacement wording; Dunstan’s recording is already hidden, the rest are live)

1. **Jean Migault** (era 7). The story says he refused to sign away his faith. His journal confesses that he signed. It also invents a miscarriage as the cause of his wife's death.
2. **Charlotte Arbaleste** (era 7). Her escape from Paris is largely invented, down to a rosary she never showed.
3. **Victor of Tunnuna** (era 3). A quotation from his chronicle is not in it, and three more are loose or invented.
4. **Sabas** (era 3). The story says the emperor lifted the tax. The Life says he was talked out of it.
5. **Dunstan** (era 4). The branding of a queen is credited to a writer who does not tell it.
6. **Sichar** (era 3). A killing is given to the wrong side.
7. **The bishops at Ariminum** (era 2). A bishop's blame is reported as admiration.
8. **Theodoric** (era 3). "Earlier than anyone on the Catholic side" is false: Tertullian and Lactantius said it first.
9. **Apphianus** (era 1). A motive is invented for Eusebius.

## Fault rate of the parts nobody had verified

Random samples, seed 20261225, drawn from texts only screened or read before. Each group stands alone.

| Group | Sampled | Could be rated | With a fault | Rate (95% range) | With a major fault |
|---|---|---|---|---|---|
| People profiles | 30 | 30 | 3 | 10% (3 to 26) | 1 |
| Traditions | 24 | 18 | 7 | 39% (20 to 61) | 3 |
| Councils | 12 of 12 | 12 | 1 | 8% (1 to 35) | 1 |

These are the reviewer's rates; two of the faults are ones I missed. **All are minimums.** About half the sentences of the people profiles were confirmed in a source, and somewhat more than a quarter of those of the traditions and councils. `fault-rate/Report.md` has the detail.

## Counts

60 findings in 48 texts: 10 blocking, 25 major, 25 minor. 54 have a source or the text itself behind the correction or need only arithmetic; five rest on general knowledge and are marked `examined`, and one (W4-058) is not settled. 20 editorial items are kept apart. In 81 texts or scenes no fault was found in the parts checked.

| Era | Texts | Read or checked | Findings |
|---|---|---|---|
| 1 | 83 | 40 | 4 |
| 2 | 128 | 73 | 9 |
| 3 | 147 | 75 | 15 |
| 4 | 129 | 55 | 8 |
| 5 | 78 | 73 | 7 |
| 6 | 65 | 60 | 4 |
| 7 | 103 | 62 | 6 |
| 8 | 128 | 80 | 4 |
| 9 | 173 | 41 | 2 |
| 10 | 165 | 32 | 1 |

"Read" means read with judgment, not checked line by line. `status.csv` gives the word for each text.

## Other patterns

- **Lost sentences.** Ten stories have a sentence missing, so "he" or "it" has no owner. Basil the Bogomil is never introduced.
- **Text about the text.** About 25 source notes say "the page states both", and one narration says "the text gives both".
- **No sources shown** on 107 texts, 95 of them traditions.
- **Reading level.** 619 texts are past the hard limits, which is known. All 259 people profiles pass.

## Six improved drafts

Sabas, Victor, Ashot, Migault, Arbaleste and Rabban Sauma, with claim-to-source tables. All pass the hard limits of `check_brief.py`. Three score under grade 8, which it flags for a reader's ear. Five would need a new recording; Ashot's is already hidden as out of date.

## Not done, and limits

- Screened by script only: 138 stories of eras 9 and 10, 220 people, and most traditions of eras 4 and 7 to 10. One story was held as a blind review.
- Several checks rest on a Latin or English version, not the original. The Life of Sabas is the weakest.
- The quotation search covers printed wording only. A low score often means our own rendering, not a fault.

## Suggested next step

Correct the ten confirmed blocking faults first. After the stories, check the traditions that show no sources: the sample finds at least one in three with a fault.

Files: `corrections/Corrections.md` (start here), `findings.jsonl`, `editorial.jsonl`, `examined-correct.jsonl`, `improved-drafts/Claim-Tables.md`, `inventory.csv`, `screening.csv`, `quote-match.jsonl`, `scripts/`.
