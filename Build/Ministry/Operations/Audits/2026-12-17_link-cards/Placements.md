# Placements: the three new rows and E-30 (2026-12-17)

Every field set, with its basis. "Pack" means the item's pack under `2026-12-17_era10-e10s6-evidence/packs/`. "Pattern" means an existing census row of the same kind, named. Nothing here is a ruling; each row is a change order into frozen era 10 under Mark's 2026-12-17 ruling (option B).

## Fields common to the three rows

| Field | Value | Basis |
|---|---|---|
| era | 10 | Pack E-06, E-08, E-34: "a new era 10 row". |
| atlasId | IX.74 (E-06), IX.75 (E-08), IX.76 (E-34) | The census's highest era 10 number is IX.73; the three follow in pack order. |
| beyondFloor, status, chip, glyph | false, "Pre-Survey Candidate", "psc", "psc" | Pattern: every era 10 church body, for example IX.70 and the Library-added row III.24. |
| living | true | Pattern: IX.70, IX.12 (church bodies with no recorded end). Each tradition named is alive today. |
| overlayCurrent, c2, entry | false, null, null | Pattern: IX.70. |
| floorNote | "" | Pattern: III.24 (a row with no text yet). No source opened speaks to the Nicene Creed for these rows. |
| longDescription, voices, legacy, experienceToday, documentedStories, people | empty | The coordinator's rule: no brief unless the validator requires one. The validator does not (four earlier rows, III.23-25 and II.19, have none). Pattern: III.24. |
| peopleNote | "The Library does not yet hold words of their own from the people its story names." | Pattern: IX.70's own note, which is the census's usual line for an empty `people` list. |
| reviewStatus | "AI-checked" | Pattern: every row. |
| `meta.totalEntries`, `statusCounts["Pre-Survey Candidate"]` | each plus 3 | Three entries added. |
| `meta.release` | 67, 2026-12-17; `license.credit` matches | The ruling: one release for the whole change. |

## E-06, "Catholics Under Communism in Central Europe" (IX.74)

| Field | Value | Basis |
|---|---|---|
| id, name | catholics-under-communism-in-central-europe; "Catholics Under Communism in Central Europe" | Pack: the ruled option's own words, "Catholics under communism in Central Europe". |
| shortName, informalName | "Catholics, 1945-89"; "The Catholic Church under communist rule" | Built from the name and dates; shortName kept to 20 characters (validator). |
| dates, start, end | "1945-1989", 1945, 1989 | Pack title: "1945 to 1989". The row's two lines are dated 1949 and 1950. |
| region, placeLabel | "Hungary, Czechoslovakia, Yugoslavia"; "Hungary · Czechoslovakia and beyond" | Pack: the three legs. The validator allows two named places on the label, so Yugoslavia stays in the region text only. |
| modernCountries | Hungary (Q28), Czech Republic (Q213) and Slovakia (Q214), both with place Czechoslovakia (Q33946) | Pattern: IX.70, III.24. Q33946 read at wikidata.org on 2026-12-17 (label Czechoslovakia). No Yugoslav country listed, since the label cannot carry a third place. |
| regions | North Europe | Pattern: IX.70 (Poland), the Czech rows. |
| lane, laneLabel, laneOrder | 5 Latin West & Catholicism | Pack: neighbours IX.70 (5), IX.21 (3.5) and IX.12 (3.5); the row is Catholic, so the Catholic lane, as IX.70 is. |
| statusWord | "Researched — viable, secondary" | Pack: "a new Tier 2 row"; pattern: every Tier 2 row. |
| statusDescription | Tier 2; sources read online; Yugoslavia named, no line | Pattern: IX.12 and IX.21 wording; the last clause states the gap. |
| sourcing, relationsSummary, why, teaser | Sentences drawn only from the two cited sources and the neighbours named in the pack | Pack for the neighbours (IX.70, IX.21, IX.12); the lines for the facts. |
| sources | Acerrimo moerore (Holy See, Latin); Vlček, Securitas Imperii 19 | The two sources the lines use, each with url and accessed date. |
| livingEvidence | L-2, "an episode ... ended in 1989", no dated source after 2010 | Pattern: IX.12 (communist-era persecuted churches, window ends 1991, same wording). |
| timeline | 1949: Pius XII's letter. 1950: Operation K (Czechoslovakia) and the Hungarian night of 8 June | Pack section 3's follow-up rows, each re-read at its page (Lines.md). |
| edges | none | `Successors.md` lists no era 9 predecessor for E-06. |

Left out on purpose: the Yugoslav leg has no line. The pack names Stepinac's wartime conduct and Tiso as contested and says a contested_claim record must come before any sentence on them. The Jandrić study was opened and gives the trial's dates (indictment 23 September, trial from 30 September, sentence 11 October 1946, 16 years), but its sources for the other side (Serbian Orthodox accounts) were not opened, so no record can be built and no sentence is written. Open: build the Stepinac and Tiso records, then the Yugoslav line.

## E-08, "Vietnamese Catholicism After 1906" (IX.75)

| Field | Value | Basis |
|---|---|---|
| id, name | vietnamese-catholicism-after-1906; "Vietnamese Catholicism After 1906" | Pack: "a new era 10 Catholic row now"; the title "Vietnamese Christianity after 1906" is the item, the row ruled is the Catholic one. |
| dates, start, end | "1906-c. 2010", 1906, 2010 | Era-wide general wording. No source opened for this row dates anything. 2026-12-04 date rule: general where sources are unclear, listed below. |
| region, placeLabel, modernCountries, regions | Vietnam; Vietnam; Vietnam (Q881); Greater Asia | Pattern: VIII.60's regions (Greater Asia). Q881 from Wikidata. |
| lane, laneOrder | 5 | Pack: continues VII.45 and VIII.60, both laneOrder 5. |
| statusWord, statusDescription | "Added for the Library, not yet researched"; says no source after 1906 has been opened | Pattern: III.24's words. The pack's tier is not stated for E-08, and nothing was opened. |
| sourcing, relationsSummary, why, teaser | Plain statements of what is and is not opened; the Evangelical Church and the Hmong named as not yet assessed | Pack: "Evangelical Church and Hmong as lines marked not yet assessed". |
| sources | Keith, Catholic Vietnam (2012), secondary, "named from an earlier check, not reopened" | Pack section 3: "Keith (2012) ... earlier-verified, not reopened". Title as the pack gives it. |
| timeline | none | The follow-up "did not reach this item" (pack). The one held line is the Alliance's (Protestant), which the pack says does not carry the Catholic row. |
| edge | VIII.60 continued as IX.75 (Inferential-Thin, secondary, "named-not-rechecked", specificity E) | `Successors.md`: E-08 is the successor of VIII.60. The only source in the pack is the Keith study, named and not reopened, so the grade is the lowest the evidence allows. |
| continuesAs on VIII.60 | vietnamese-catholicism-after-1906 | Pattern: VII.45's continuesAs. Edit to a frozen era 9 row, part of the change order. |

## E-34, "The Maronite Church After 1906" (IX.76)

| Field | Value | Basis |
|---|---|---|
| id, name | maronite-church-after-1906; "The Maronite Church After 1906" | Pack title. |
| dates, start, end | "1906-c. 2010", 1906, 2010 | Era-wide general wording. The sources are 1919 and 2003-06. |
| region, placeLabel, modernCountries, regions | Lebanon; Lebanon (Q822); Middle East | Pattern: VIII.55 (Mount Lebanon, Beirut; Middle East; Lebanon Q822). Kept to the country, since no source opened places the church in a smaller place. |
| lane, laneOrder | "1 Syriac East & Asia", 1 | Pack: VIII.55 is the predecessor; its laneOrder is 1. |
| statusWord, statusDescription | Tier 2 | Pack: "a new Tier 2 row". |
| why, teaser, sourcing, relationsSummary | The synod of 2003-06 and its 23 texts; the Hoyek letter; Melkites named, not told | Pack section 3 (the follow-up rows) and the successor note: "the Melkites are named under this ruling (Q11 a)". |
| sources | The synod texts (Maronite Heritage site); Hobeika 1931 | The two sources the lines use. |
| livingEvidence | L-1, no dated source after 2010 | Pattern: IX.70, IX.51 (same wording). The synod's preface dates to 2006. |
| timeline | 1919 Hoyek to Clemenceau; the synod's three rounds and its end | Pack section 3, each re-read at its page. |
| edge | VIII.55 continued as IX.76 (Inferential-Thin, primary read online) | `Successors.md`: VIII.55 is the predecessor. The only source for continuity is the Patriarch's own claim in his 2006 preface, so the grade is Inferential-Thin. |
| continuesAs on VIII.55 | maronite-church-after-1906 | Pattern: VII.45. |
| Melkites after 1911 | named in the row's `relationsSummary` and `statusDescription`; no edge | Q11 (a) says VIII.52 "gets a named successor". A `continued as` edge from the Melkite church to the Maronite row would say one church became the other, which is false. No edge type says "named in". If Mark wants an edge, it needs a new rule. |

## E-30, the Gerardi story on IX.62

| Field | Value | Basis |
|---|---|---|
| contested_claim record | `Contested_Claims.json` in this folder | The CFT keeps no `records/` file for a contested claim (the records folders belong to the conversation worlds). The existing CFT form is `contested_claims` (claim, sides) in the Who-Profiles `records.json`, plus the Contested confidence level. The record follows that form, with the side's words and where they stand. It was built before the line was written. |
| sides shown | REMHI's wording; intent left open; the Convention's definition and its limit; the army's stated aim as REMHI's footnote quotes Amnesty | All from the REMHI volumes opened at archive.org. |
| not opened | any later report, court ruling or study; any army or state account other than the Amnesty quotation | Stated in the record. Nothing is settled. |
| card | a period "1998" on IX.62 with two lines: the murder (Widely Accepted) and the "genocidal characteristics" passage (Contested) | Pack: the sourced lines. |
| `uncertain` on IX.62 | one entry setting the sides in words, no verdict | The card's Open Questions section. |
| not done | the Maya row | Pack: "stays enter once" until a dated Maya own text is held. |

## Fields left general, or left out, because no source settles them

- E-08 and E-34: start 1906 and end 2010 ("1906-c. 2010") are the era's own bounds, not dates a source gives for these churches.
- E-34: Lebanon is the region of the church from the predecessor row; no source opened places it more narrowly, and the diaspora (the synod's "Countries of Expansion") is not shown.
- E-08: every prose field is a statement of what is not opened. `why` says only that the entry begins where the earlier one ends.
- E-06: the end year 1989 is the pack's own; the start 1945 likewise. The Yugoslav leg has no line and no country.
- All three: `longDescription`, `legacy`, `voices`, `shortDescription`, `briefSources`, `quotationOriginals` are not written. No recording, no brief, no hand for the Brief Engine to pick up yet.
- E-06 and E-34: `shortName` is a short form of the name; it carries no claim.
