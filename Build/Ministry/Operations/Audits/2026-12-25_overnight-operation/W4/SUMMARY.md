# W4, Church Family Tree: summary

Proposed work for Mark's review. No live text was changed. The ten blocking findings are one reviewer's claims and need an independent check before anyone acts on them.

## The main result

**The short "documented stories" are the weak point.** Of 511, 463 carry the note "primary text not yet read". That pattern was known. What is new is how often the primary text, now in the Library, contradicts them. The errors sit mostly in eras 1 to 7, in vivid details: who did it, why, and how it ended. The people profiles are much better. In three cases the tree's own profile is right and its story is wrong (Apollinaris, Victor of Tunnuna, Ulfila).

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

## Counts

47 findings in 36 texts: 10 blocking, 21 major, 16 minor. 42 have a source or the text itself behind the correction or need only arithmetic; five rest on general knowledge and are marked `examined`. 18 editorial items are kept apart. 32 texts or scenes were checked and found right, most of them only in part.

| Era | Texts | Read or checked | Findings |
|---|---|---|---|
| 1 | 83 | 34 | 3 |
| 2 | 128 | 57 | 8 |
| 3 | 147 | 63 | 13 |
| 4 | 129 | 44 | 4 |
| 5 | 78 | 72 | 6 |
| 6 | 65 | 60 | 3 |
| 7 | 103 | 59 | 6 |
| 8 | 128 | 77 | 3 |
| 9 | 173 | 38 | 1 |
| 10 | 165 | 29 | 0 |

"Read" means read with judgment, not checked line by line. `status.csv` gives the word for each text.

## Other patterns

- **Lost sentences.** Ten stories have a sentence missing, so "he" or "it" has no owner. Basil the Bogomil is never introduced.
- **Text about the text.** About 25 source notes say "the page states both", and one narration says "the text gives both".
- **No sources shown** on 107 texts, 95 of them traditions.
- **Reading level.** 619 texts are past the hard limits, which is known. All 259 people profiles pass.

## Six improved drafts

Sabas, Victor, Ashot, Migault, Arbaleste and Rabban Sauma, with claim-to-source tables. All pass the hard limits of `check_brief.py`. Three score under grade 8, which it flags for a reader's ear. Five would need a new recording; Ashot's is already hidden as out of date.

## Not done, and limits

- Screened by script only: 138 stories of eras 9 and 10, 250 people, 12 councils, and most traditions of eras 4 and 7 to 10. One story was held as a blind review.
- Several checks rest on a Latin or English version, not the original. The Life of Sabas is the weakest.
- The quotation search covers printed wording only. A low score often means our own rendering, not a fault.

## Suggested next step

Have a fresh hand confirm the ten blocking findings, and then check every remaining "not yet read" story whose primary text is in the Library, eras 1 to 7 first.

Files: `corrections/Corrections.md` (start here), `findings.jsonl`, `editorial.jsonl`, `examined-correct.jsonl`, `improved-drafts/Claim-Tables.md`, `inventory.csv`, `screening.csv`, `quote-match.jsonl`, `scripts/`.
