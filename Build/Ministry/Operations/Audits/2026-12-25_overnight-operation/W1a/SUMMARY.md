# W1a summary: alx, cappadocian, desert, syr

Proposed work for Mark's review. Nothing here is approved, and nobody else has checked it yet.

**Main result.** The quotations are sound. The sentences around them often are not. The most common fault is a false silence: the voice says "we have nothing on this" when a work the world already cites speaks to it. Many earlier checks searched one or two works for a word, then declared the whole tradition silent.

## Most serious findings (16 blocking)

1. **Divorce.** Syriac and Alexandrian answers say no text speaks to it. The Syriac harmony, Clement, Bishop Timothy and Origen all do.
2. **Hell and outsiders.** The Syriac record says the fate of outsiders is "not mapped"; Aphrahat maps it. The Alexandrian answer gives Origen's hope as what "we held", and leaves out the "eternal fire" he calls apostolic teaching.
3. **Suffering.** The Desert and Cappadocian answers say they have no reasons to give. Cassian's Abbot Theodore, Gregory of Nazianzus and Gregory of Nyssa all gave some.
4. **Desert limits.** Six honest limits (tithe, doubt, Adam and the Eucharist, communal wrong, hard Scripture, outsiders) and one answer on coming to belief are contradicted by the Sayings, Palladius, Cassian or Macarius.
5. **Slavery.** Syriac hymns address enslaved believers; the limit says there is nothing.
6. **Cappadocian power and Eucharist.** Gregory of Nazianzus asked officials to punish rival Christians; the record says little is known. Gregory of Nyssa explained the change of the bread; the record says no one did.

Major findings include the persecution at Edessa under Valens, Basil's defense of slavery, the insults to Abba Moses as an Ethiopian, and secret teaching in Clement and Origen. Five findings are in public card or front text, where the same faults recur.

## Coverage

| World | Construction status | Records total | Screened | Examined | Source-verified | Defects | Blocking | Major | Minor | Candidates |
|---|---|---|---|---|---|---|---|---|---|---|
| alx | admitted | 182 | 126 | 126 | 26 | 17 | 2 | 11 | 4 | 16 |
| cappadocian | admitted | 279 | 144 | 144 | 16 | 16 | 3 | 13 | 0 | 14 |
| desert | admitted | 186 | 93 | 93 | 21 | 17 | 8 | 9 | 0 | 17 |
| syr | admitted | 169 | 92 | 92 | 33 | 27 | 3 | 19 | 5 | 26 |

"Examined" means read with judgment. "Source-verified" counts records with at least one claim checked in the source. Candidates include three new records: two sources and one witness (`cappadocian.dw.end-of-punishment`).

## Decisions for Mark

- **W1a-063:** Basil's canon tells a beaten wife to endure. No wording is proposed, because it touches people in danger today.
- **Suffering answers:** the reasons these teachers gave are hard to hear. The candidates state them and refuse to apply them. They need a careful human eye.
- **The Teaching of the Apostles** (Syriac church laws) is used in three candidates. Its date is uncertain and should be checked first.

## Limits

- About 360 examined records were not checked against sources. Quotations, story tellings and force records were mostly left to earlier audits.
- Checks compare records with the Library, mainly in English. Recent scholarship was not consulted. The Paschal Chronicle was not read.
- World fronts and registry cards were searched by keyword, not read in full. Fixes for them are proposed in `findings.jsonl` only.
- Three records under blind review were not opened. Two findings depend on them and say so.
- Alexandria's record on church failure now mentions words against the Jews; other Alexandrian records were not searched for the same silence.

Start with `findings.jsonl` (77), then `candidates/`. Controls are in `examined-correct.jsonl` (27). Gate results are in `validation.md`.

**Search correction.** After the first final commit, every claim resting on an empty search was run again with `tools/flex_search.py`, which allows for spacing, line breaks and hyphens. Two entries changed: the Desert limit on outsiders, and the note on Gregory of Nyssa's homily. The tithe, unresolved doubt and violence-in-Scripture searches still found nothing new in the works searched. Different wording could still have been missed.
