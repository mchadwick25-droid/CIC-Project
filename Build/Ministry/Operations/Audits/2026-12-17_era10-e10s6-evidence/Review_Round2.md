# E10S-6 evidence packs: review round 2 (targeted recheck)

2026-12-17. Independent Opus review. No model API calls. Scope: only the Round 1 findings (B1-B4, M1-M13) and anything the revision introduced. Read against: `Review_Round1.md`; the era 10 sweep `Merged_Record.md` (sections 3 E and F, Q2, section 7) and `Outcomes.json`; `cic-website/data/world-census.json` (release 65, 2026-12-16); the E10S-5 E-60 pack; and the Library files at the lines cited.

**Quote check, rerun independently.** `packs/quotes.json` holds 165 entries (146 in the packs plus 19 for E-115). Two methods were run: a whitespace-removed substring test, and a word-sequence test on `\w+` tokens. All 165 are found word for word in their files at their lines. The per-item counts match `packs/index.md`, and the slice totals add up: ENTER 15, LINK 4, WAIT 16, 146 held lines.

## Round 1 findings

| Finding | Status | Evidence |
|---|---|---|
| B1 (Lutheran free churches) | **Resolved** | See the note below. `WE-H5_Pass.md` (lines 7, 87-89, 105), `Successors.md` (section 3 table and line 184) and `Handover.md` now say "witnesses only". The Counts read 3 / 3 / 1. The Augustana and Lutheran Free Church rows are marked as not VIII.41 bodies. |
| B2 (E-18) | **Resolved** | E-18 is WAIT in the pack and in the index (EM: WAIT 5). Section 3 names the unmet half ("Section A read on the vendored serial"). The "describe the break differently" sentence is gone. Section 1 is relabelled as background lines. |
| B3 (S-20) | **Resolved** | `Successors.md` (S-20 row and line 124) and `Handover.md` give E-60 as the ruled successor, WAIT. It waits on a Welsh chapel voice and on the S-20 row. It is stronger than stated: E-60's own ruled option in `Outcomes.json` is "(a) The Welsh chapel row (S-20)". E-60 holds 3 quotes in the E10S-5 `quotes.json`, which matches. |
| B4 (Q11 rule) | **Partly resolved: see R2-B1** | The rule is corrected, and the list is right in membership (below). Two of the five newly judged rows misstate the record. |
| M1 (E-17 year) | Resolved | Line 182 ("MADE AT SIOTA, OCTOBER-NOVEMBER, 1921") is cited and passes. 25 October was a Monday in 1926 and a Tuesday in 1921 and 1927, checked. It is stated as "pointing to 1921, not settled". |
| M2 (E-17 two dates) | Resolved | Now "two events, both Steward's", under cautions. |
| M3 (E-21 1894/1895) | Resolved, with one overcorrection (R2-M2) | Burgess 6001-6003 is cited and passes. "At Soatanana" is now attributed correctly. |
| M4 (Q12 "own finds") | Resolved, with one wording slip (R2-M3) | E-22, E-32 and E-39 are moved to cautions. The E-11 sentence is dropped. E-35 is kept in section 4. |
| M5 (quotes short of their claims) | Resolved | E-10 now runs to 9327 ("forty-nine") and 102 ("zum Hausbuche"). E-13 reaches "427 votes to 129" and 1872/1884/1906, and Moore's dates are marked as his. See R2-M4 for a wording point that is now visible. |
| M6 (E-15 heading) | Resolved | The quote starts at 611 and reads "The Church of Scotland and the United Free Church of Scotland". |
| M7 (E-16 date) | Resolved | Line 11454 is cited and passes. The header note is removed. |
| M8 (E-06 rights) | Resolved | It now says "out of reach as lending-only, not barred", and the E10S-1 no-renewal result is given (intake record line 28). |
| M9 (E-117 placement) | Resolved | E-01 lines 8, 53 and 58, plus `Handover.md`, give the ruled home as E-01 and E-02. IX.7 only as a change order. E-02 line 40 adds the Latino Pentecostal lines, with nothing held. |
| M10 (Successors table) | Resolved | VIII.16 is a line under Q4 (b), with no row and no held line. E-129 is a neighbour. The method text and VIII.18 agree (`living: false`). |
| M11 (E-39) | Resolved | `Handover.md` line 20 says "a gap story outside any row". |
| M12 (witness descriptions) | Resolved, but see the Waldensian question below (R2-M1) | Jensen: "the first of the addresses at the closing service". Soucek: named from the page head, which is at line 14618 (the pass is right, and Round 1's "14619" was one line off). ECU: the link is the pass's own step. The Stockholm Army line (2917-2920) is added as a witness. |
| M13 (E-22 author) | Resolved | It now reads "an unnamed writer of the Catholic side". |

### The Q11 list, checked against the census

I recomputed the list from release 65. There are 62 era 9 entries with no `kind`. Of these, 29 have an end of 1900 or later, are living, and have no `continuesAs` field or `continued as` edge into era 10. That is exactly the 29 rows listed, and the count of 29 is right.

**VIII.3 kept off: right.** Its only era 10 edges are `gave rise to` IX.41 (Churches of Christ, 1906-) and IX.42 (Disciples, 1906-). The edge notes describe the movement's own split ("The Stone-Campbell movement split in two in the early 1900s"). These are its own branches, from 1906.

**The five judged rows.**
- **VIII.34 → E-116: right.** The only edge is `gave rise to` IX.4, which starts in 1880. E-116 names Methodists, and the record's section 7 maps the United Methodist Church to E-116.
- **VIII.51 → E-33: right.** IX.12 starts in 1945, and the record's section 7 maps the Russian Baptists to E-33.
- **VIII.4: wrong as stated.** See R2-B1.
- **VIII.47: misdescribed.** See R2-B1.
- **VIII.7: defensible in part.** See R2-M5.

### Is "own or signatory text" right for the Waldensians?

**Not as worded.** Lines 21877-21888 read: "a group of delegates belonging to the Protestant Churches of Switzerland, … the Waldensian Church of Italy and the Belgian Missionary Church, recognises …", and "Prof. Choisy read the following statement".

- **Nothing is signed.** The text names no signatories and no church that adopted it.
- **The authors are delegates.** It is the statement of a group of delegates, not of the six churches.

**What the pass gets right.** The distinction from the Lutheran rows is sound. Here the Waldensian delegates are among the authors of the words, while a delegate list only records attendance. So this is more than a witness. The table row is also accurate ("not that church's own act").

**What it gets wrong.** "Signatory", and the count that puts the Waldensians beside the Moravian synod acts and the signed ECU Declaration, overstate it. See R2-M1.

## New or remaining findings

### Blocking

**R2-B1. Successors.md misstates the record for two of the rows added under B4.**

1. **VIII.4, the Holiness movement.** The row says "none yet: no E-item names the holiness churches after 1906". The record does name one:
   - Section 7 of the era 10 Merged_Record, line 2789, reads: "Church of the Nazarene | Named in the era 9 Holiness row's legacy | NA: NA-10 | E-116".
   - Q11 (a) asks that each row get "a named successor (in group F if nothing is held)", and Round 1's fix asked for "VIII.4 (named, group F)".
   - **Fix.** Name E-116 (group F, ruled (a), "a row per family"), citing line 2789. Drop the "no E-item names" sentence. If the drafter thinks the Nazarene mapping too thin to continue the Holiness row, put that to Mark as a question. Do not write "none yet".
2. **VIII.47, the Alaskan mission.** The row calls E-99 "a row span, group F label" and "a label named in group F". Both parts are wrong:
   - **The group.** E-99 is in group E (Labels and search names, Merged_Record line 2306), not group F.
   - **The ruling.** E-99 is ruled. `Outcomes.json` gives option (a): "Move the start to 1906 and rename the row 'American Orthodoxy'". Under that ruling IX.48 itself runs from 1906. The row's judgment ("IX.48 continues the same church but not from 1906") therefore describes a state the ruling has already decided to change.
   - **Fix.** State the ruling. The successor is IX.48 as moved to 1906 under E-99 (a), not yet carried out.

Both are text fixes in one file. They are blocking because each misstates the record, the very thing a proposal for review must get right. They do not reopen the rule or the list.

### Minor

**R2-M1. Waldensians: "signatory" is the wrong word.** Correct it in `WE-H5_Pass.md` (lines 7 and 105), `Successors.md` (section 3 table and line 184) and `Handover.md`. Say that Waldensian delegates join a statement of a group of Reformed delegates from six churches (Lausanne 1927), which is not the church's own act. Either count the Waldensians in their own category ("delegates' joint statement"), or keep them under "own voice" with that qualifier stated in the count itself.

**R2-M2. E-21 now says the sources show "not a disagreement". Round 1 found a residual difference, and the record does too.**
- **What the sources say.** Lagerheim-Björck has small home meetings under Rainisoalambo beginning in 1894 at Ambatoreni (lines 904-912). Burgess has "that first meeting" on 9 June 1895 (lines 6036-6040).
- **The difference.** Round 1 said the sources "agree on 1894 as the start, and differ only on when the first meeting took place". The follow-up row quoted in the same pack calls them "in conflict on the first meeting".
- **Fix.** Keep it in cautions, but say they agree on 1894 for the start and differ on the first meeting (1894 home meetings against 9 June 1895).

**R2-M3. Handover.md, line 15, is imprecise about E-35.** It says the packs mark disagreements "found in held lines that the record does not name". E-35's Synod dates are not in a held line: both readings are [S]. The record's E-35 evidence does list both (line 1020). The pack's own wording, "Found in the pass, not in a record", is acceptable only if "record" means a contested_claim record.
- **Fix.** Say "named in the pass's evidence but in no contested_claim record".

**R2-M4. E-10 row 3, now that the quote reaches "zum Hausbuche".** The claim "the Americans republished it as a household book" goes past the line.
- **What Wolkan says.** Beck's book was spread in America. When the Brethren heard it was out of print, they thought to publish the main work (the Gemeinde-Geschichtsbuch) so that it would become a household book.
- **Why "republished" misleads.** It was a first printing of the chronicle, not a reprint.
- **Fix.** Say "the Brethren resolved to publish the chronicle itself, to be a household book".

**R2-M5. VIII.7: the judgment covers two of the row's four regions.**
- **The row.** The census row names Serampore and India, Sierra Leone and the Niger, the Pacific Islands, and the China coast and CIM.
- **The China strand.** `gave rise to` IX.5, the Chinese church (indigenous, 1920-), is arguably the continuation of the China strand, not "an offshoot in another tradition".
- **The India strand.** It has no named successor.
- **Fix.** Say that IX.5 carries the China strand in part, and that India has no named successor yet.

**R2-M6. Successors.md section 4 contradicts the revised method.** The second bullet still says the file "does not judge whether a `gave rise to` or `continued as` edge is an adequate successor". The revised method now judges exactly that, row by row.
- **Fix.** Say the judgments are the drafter's, given per row, and left for Mark.

**Note, not a finding of this revision.** VIII.24 (Sunday school and Bible institute movement, to c. 1900) still reads "none yet". This row was not changed and Round 1 did not raise it. It has the same gap against Q11 (a) as VIII.4, and is worth putting to Mark as a question in the same pass.

## Verdict

**Revise.**
- **What is resolved.** B1, B2 and B3 are resolved, and all thirteen minor findings are resolved in substance. The quote set passes both checks.
- **What remains.** B4's rule and list are right, but two of the newly judged rows misstate the record (R2-B1).
- **What is needed.** R2-B1 and the minor findings R2-M1 to R2-M6 are text fixes in `Successors.md`, `WE-H5_Pass.md`, `Handover.md`, E-21 and E-10. A round 3 check of those lines only is enough. Under the cap, round 3 is the last before escalation.
