# E10S-6 evidence packs: review round 3 (targeted recheck, the last under the cap)

2026-12-17. Independent Opus review. No model API calls. Scope: only the items Round 2 left open (R2-B1, R2-M1 to R2-M6), each marked "Round 2 change", and anything the revision introduced. Read against: `Review_Round2.md`; the era 10 sweep `Merged_Record.md` and `Outcomes.json` (`Build/Ministry/Operations/Audits/2026-12-10_era10-sweep/`); `cic-website/data/world-census.json` (release 65); and the Library files at the lines cited.

**Quote check for the changed items.** The 33 `packs/quotes.json` entries for E-115 (19), E-21 (10) and E-10 (4) were rerun with both methods: a whitespace-removed substring test, and a word-sequence test on `\w+` tokens. All pass at their lines.

## Round 2 findings

| Finding | Status | Evidence |
|---|---|---|
| R2-B1.1 VIII.4 → E-116 | **Resolved** | Merged_Record line 2789 reads "Church of the Nazarene \| Named in the era 9 Holiness row's legacy \| NA: NA-10 \| E-116", exactly as quoted. `Outcomes.json` gives E-116 ruled (a), "A row per family as each gets a base", and E-116 sits in group F (line 2412). The census has only one era 10 edge from the-holiness-movement: `gave rise to` IX.1 azusa-street (1906-1920). "None yet" is gone. Whether one named church continues the row is put to Mark as a question, as Round 2 asked. |
| R2-B1.2 VIII.47 → IX.48 under E-99 (a) | **Resolved** | E-99 is in group E (line 2306, "Labels and search names (3)"), and the row now says so. `Outcomes.json` gives E-99 ruled (a): "Move the start to 1906 and rename the row 'American Orthodoxy'", quoted exactly. The census still has IX.48 from 1970, so "not yet carried out" is right. The only era 10 edge is `gave rise to` IX.48. |
| R2-M5 VIII.7 (China, India) | **Resolved** | The census edges are `gave rise to` IX.5 (1920-2010), `influenced` IX.4 and `gave rise to` IX.26, as listed. The row now says IX.5 "may carry the China strand in part", and that India has no named successor yet. E-130 for West Africa and E-17 for the Pacific are labelled as the drafter's judgment. |
| R2-M1 Waldensians | **Resolved in substance** (but see R3-M1) | Lines 21877-21888 read "a group of delegates belonging to ... the Waldensian Church of Italy and the Belgian Missionary Church, recognises ...", read by Prof. Choisy. I read on to the next heading (Carl Heath, line 21925): no names follow, so "unsigned" is right. "Signatory" is gone from all three files. The counts agree in `WE-H5_Pass.md` (line 7, line 109), `Successors.md` (line 79) and `Handover.md` (line 22): own voice 2 (Anglo-Catholics, Moravians), delegates' joint statement 1 (Waldensians), witnesses only 3 (Salvation Army, Brethren, Lutheran free churches), none 1 (Christadelphians). There are 19 quotes across 6 bodies with held lines (3+4+3+4+2+3), which matches `quotes.json`. |
| R2-M2 E-21 | **Resolved** | Cautions now read "agree on 1894 for the start and differ on the first meeting". Lagerheim-Björck 904-912 gives home meetings from 1894, and Burgess 6036-6040 gives "that first meeting" on 9 June 1895. Both are checked. The Round 1 change note keeps its old "not a disagreement" wording, but it is a dated change log, and the Round 2 note below it supersedes it. |
| R2-M3 Handover's E-35 sentence | **Resolved** (one wording point, R3-M2) | Line 15 now reads "named in the pass's evidence but in no contested_claim record". The record's E-35 evidence (line 1020) lists both readings as [S]. |
| R2-M4 E-10 | **Resolved** | "Republished" is gone. The row now reads "resolved to publish the chronicle itself, to be a household book", as Round 2 worded it. The added parenthesis, "the 1923 edition is its first printing", is the drafter's inference and not in the held lines. It fits Round 2's own reading and Wolkan's "das Hauptwerk zu veröffentlichen". It is not a defect. |
| R2-M6 Successors.md §4 | **Resolved** | The second bullet now says the judgments in section 2 are the drafter's, given row by row, and left for Mark. That agrees with the section 2 method. |

## New findings

### Blocking

None.

### Minor (mechanical; no further review round needed)

**R3-M1. The Waldensian row in the `Successors.md` section 3 table lost a cell.** Line 75 has 3 cells, but the table has 4 columns.
- **The effect.** The held-text description ("delegates' joint statement ...") renders under "Proposed named successor", and the "Held" column is empty. The row no longer names E-115 as the proposed successor.
- **Not blocking.** The section introduction names E-115 for all seven bodies, and `WE-H5_Pass.md` gives "Named successor: E-115 (Waldensians), named; ... the link needs a new era 8-9 row first". So no judgment is misstated.
- **The fix.** Insert the missing cell: "E-115, named; needs a new era 8-9 row first". The fix can be checked by counting the row's cells.

**R3-M2. Handover line 15 calls E-35's two readings "unheld secondary sources".** In the record, [S] means a search result, a snippet or an unopened item (Sweep_Brief line 65). One of the two readings is the church's own page.
- **The fix.** "Unopened online items ([S])" would be exact. The substance is right: neither reading is held, and neither has a contested_claim record.
- **A related point, not a finding.** `packs/E-35.md` line 33 still says "Found in the pass, not in a record". Round 2 accepted that wording.

### Carried forward, not a finding

VIII.24 (Sunday school and Bible institute movement) still reads "none yet". It has the same gap against Q11 (a) that VIII.4 had. Round 2 raised it only as a note, and it should go to Mark as a question with the Nazarene question. It belongs in Open-Gaps, not in another revision round.

## Verdict

**Approved to proceed**, once the R3-M1 cell is restored. That fix and R3-M2 are mechanical and need no review round.

R2-B1 is resolved, and so are all six of Round 2's minor findings. This round raises no blocking finding, so the three-round cap is not reached as an unresolved tension. This is a per-document "Approved to proceed". Nothing closes here.
