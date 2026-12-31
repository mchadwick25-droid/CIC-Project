# Era 10 completeness sweep — independent review, round 1

**Reviewed:** `Merged_Record.md` (3251 lines, E-01 to E-156, sections 1-9, questions Q1-Q12, disagreements D1-D12) and `Merged_Record.json`, in this folder.
**Read against:** `Sweep_Brief.md`, `Quality_Check.md`, `Online_Followup_Summary.md`, the six passes (`passes/{NA,WE,AF,LA,AP,EM}/candidates.json`, `candidates.md`, `Online_Followup.md`), the eras 7-9 review and `Outcomes.json`, the Atlas Decision-Log (era 10 gate 2026-11-08 and the evidence-rule change order), the CFT Decision-Log (2026-12-04 and M31, 2026-12-10), `CiC_Step0_Era10_V2_0.md` (G-16, G-17, D-P4), `Who_Scan_Era10.md`, and the tree files in `cic-website/data/` (`world-census.json`, `search-names.json`, `named-no-source.json`).
**Bar:** the CLAUDE.md review cap. A finding is blocking only if something is wrong, unsupported or misleading. "Could be stronger" is a note, not a finding.
**No model call was made.** Read only; this file is the only write; nothing committed.
**Network:** one raw fetch was tried, to archive.org. The session refused it ("connect_rejected, HTTP 403 — this session's network settings don't allow this host"). As instructed, no other host was tried. So no online item was re-fetched by me; online V states were checked against the follow-up files only.

## Verdict: Revise

The record is careful and mostly faithful. Every pass candidate is accounted for, the counts add up, the Library line checks I ran all hold, and no evidence state is raised above what the pass or follow-up gave. But nine things are wrong or misleading in ways that would mislead a ruling: two quotes or source readings are misstated, one follow-up result is overstated, one pass's marks were dropped in the merge, several items sit in the wrong kind against the brief's own order of tests, one recommendation ignores a missing mark, one cross-cutting question rests on a false premise, and several questions no longer match their own entry after the follow-up. All nine are text fixes; none needs new research.

## Blocking findings

### 1. E-09 misstates what the America Press translation does with "como a perros"

**Evidence.** E-09 (line 390) says the 1937 America Press English translation "renders a phrase as 'como a perros', which the follow-up marks as a mistranslation." The WE follow-up says the opposite: the Spanish original reads "como a perros" (like dogs) and the English renders it "hunted with dogs". The Spanish phrase is the original, not the translation's rendering. Section 5 (line 2794) repeats the loose form.
**Fix.** Line 390: "The America Press English translation of 1937. Where the Spanish says the victims were killed 'como a perros' (like dogs), the English renders it 'hunted with dogs'; the follow-up marks this as a mistranslation." Bring line 2794 and the JSON evidence string into line.

### 2. E-69 carries the pass's reading of the Patriarch's encyclical after the follow-up corrected it

**Evidence.** E-69 (line 1817) still cites "the Patriarch's encyclical against the Congress at lines 1262-1352", and line 1828 calls him "the Patriarch who objected". The AF follow-up corrected both: lines 1262-1311 of Mikhail are the Egyptian Gazette's leader, the encyclical is at 1313-1351, and its objection is "absolutely confined to the place" (Assiut) while it blesses the promoters. I read Mikhail lines 1316-1356 and the follow-up's reading holds. Leaving the pass's words in makes the Patriarch an opponent of the Congress, which the source does not say.
**Fix.** Evidence line: "the Patriarch's encyclical, lines 1313-1351 (V, follow-up AF): it objects only to holding the Congress at Assiut and blesses its promoters; lines 1262-1311 are the Egyptian Gazette's leader." Follow-up line: "Both voices opened: the Congress, and the Patriarch's objection to its place." Same in the JSON.

### 3. E-17's follow-up line overstates what was met

**Evidence.** E-17 (line 600): "Condition met: member churches' dated statements are opened." The AP follow-up says the condition is met for the pass's option (a) and only partly for the earlier ruling. Of what was opened, only the Melanesian canons of 1926 are a member church's own text; the rest are dated witnesses about the churches.
**Fix.** "Condition met for option (a); partly met for the earlier ruling. One member church's own text is opened (the Melanesian canons, 1926); the others are dated witnesses about the churches." Same in the JSON.

### 4. E-22 dropped the pass's four marks

**Evidence.** Line 717 reads "**Four marks, on what is now held:** **B1:** ..." — the heading is there, the marks are not. LA-02 gives all four: (1) the encyclical of 18 November 1926 (V); (2) the League and the Knights of Columbus, with Padilla and the ACJM (V); (3) "¡Viva Cristo Rey!" (V); (4) Meyer (earlier record). A reader of the merged record cannot see that the tradition test was met on opened sources, which is the point of the retest.
**Fix.** Restore the four marks from LA-02 with their states, before B1. Same in the JSON.

### 5. Source-less items are left in group A (Tradition), against the brief's order of tests

**Evidence.** The brief's tests put an item with no opened source of this sweep in group F, and the eras 7-9 review (finding 9) moved items that fail the tradition test there. Here:
- E-37 (Palestinian Christians): no V; the entry itself says "Nothing new was opened".
- E-42 (Australia and Aotearoa New Zealand): no V.
- E-43 (Sri Lanka): no V; earlier-record only, which Quality_Check fix 4 says never counts as this sweep's V.
- E-38 (Caribbean) and E-40 (Haiti): their own recommendation and question say "name it ... with no source held" / "as no source held yet", yet they are kind 1.
- E-44, E-45, E-46 (Nepal and its neighbours): each rests on one IRM line from 1923 or 1930, before the span they claim (1950, 1951, 1990-2010). That is background, not a source for the tradition.
- E-41 (Malaysia and Singapore Protestants) is kind 1 while its declared pair AP-14 (E-143) is in group F on the same footing.
As counted now, group A (46) and group F (55) are both wrong, so Q10 and the JSON counts mislead.
**Fix.** Move E-37, E-38, E-40, E-41, E-42, E-43 to kind 6, and E-44 to E-46 too unless an in-span source is named. Keep each earlier ruling and condition as context. Recount by kind in the record, the JSON and Q10. If the merger judges one of them does meet the tradition test, say so in the entry with the opened source; do not leave a kind 1 label with no source under it.

### 6. Other kind labels that do not follow the tests

**Evidence.**
- E-24 is labelled "1 Tradition and a gap story" — two kinds. The follow-up's own result is that the sourced part is the schools gap story (Bryce, Meriam) and the row waits for a Native own text. That is kind 3, with the row named in group F.
- E-26 is "1 Tradition (movement), or a named line", with marks 1 and 4 only at [S]. A kind label must be one kind; on what is opened it is a line, or group F.
- E-86 (WE-21) is kind 3, but every 1942 item is [S]; only a 1928 background decree is V, and the recommendation is "Add once the pastoral letter is opened". By Quality_Check fix 1's own rule that is kind 6.
- E-79 is kind 2, but the Curaray story has no opened source (the book is renewed) and the question is only whether to name it. That is kind 6.
**Fix.** E-24 → kind 3 (schools gap story), with the row named in group F. E-26 → one kind (a line in IX.47, or kind 6). E-86 → kind 6 until the pastoral letter is opened. E-79 → kind 6 for the Curaray story. Recount.

### 7. E-03 recommends entry now although the evidence rule's study half is not met

**Evidence.** For recent movements the evidence rule (Atlas Decision-Log 2026-11-08) needs both the movement's own dated texts and a standard scholarly reference work, the study counting only once its bibliographic details are confirmed. In E-03 every study (Kay and Dyer, Hollenweger, Bundy, Wakefield) is [S]. The recommendation, "Enter as a Tier 2 row ... (a) Enter now", gives only the own-text reason. E-07 is held for this same lack. Two entries on the same ground get opposite advice without saying why.
**Fix.** Either change the recommendation to "Enter once one study's details are confirmed" (matching E-07), or say in the entry why the Azusa row's study is taken to carry mark 4 here, so Mark rules on that point knowingly.

### 8. Q2 rests on a false premise

**Evidence.** Q2 opens: "The eras 7 to 9 sweep ruled era 9 rows in." The eras 7-9 `Outcomes.json` does not say that for most of the twelve it lists: S-19 hold; S-57 a gap story, option (b), waiting for S-19; S-93 hold; S-97 hold; S-99 wants list; S-100 no question, named. S-23 is a row to c. 1830 (era 8), not an era 9 row. Option (b), "Extend each era 9 row to c. 2010", is impossible for items that have no row.
**Fix.** Rewrite the opening from `Outcomes.json`: name which of the twelve were ruled in as rows and which were held, put on the wants list or named. Limit (a)-(c) to the ones that have rows, and say the others follow their own era 10 entries.

### 9. Questions and recommendations that no longer match their entries after the follow-up

**Evidence.**
- E-62 (Montgomery): the follow-up line says "Condition met (cite-and-link)" and the recommendation says add the story now, but the question still offers "(a) Wait for an opened source / (b) ... the story later" with Rec. (b).
- E-30: the question still asks whether to "Name Gerardi and the 1998 report ... as no source held yet", though the REMHI report is V in the follow-up.
- E-59: the recommendation (a story in E-05 or IX.23) contradicts its own Rec. (b) (one gap story for the whole crisis), and kind 2 contradicts (b).
- E-41, E-45, E-46: the "questions" read "With AP-14", "As SUP-14", "As SUP-15". These are not questions Mark can answer.
**Fix.** Rewrite each question from the entry's current state. E-62: "Add the story to IX.43 now, cite-and-link?" E-30: ask about the story, not about naming it as source-less. E-59: make the recommendation and kind agree with the Rec. given. E-41/E-45/E-46: write out the full question.

## Non-blocking notes

1. **E-55, the names table and Q11 (Old Catholics).** VIII.33's `longDescription` already says "In 1931 the Old Catholics and the Church of England entered full communion by the Bonn Agreement." The overlap line should say so, and Q11's "nothing after 1906" for that row is too strong.
2. **Q4.** "G-17's reason was the lack of a source" leaves out the register-cap convention (D-P4) that G-17 also cites. Add it, so Mark knows what (a) would undo.
3. **Placeholder fields.** E-67, E-84 and E-97 read "Region: the region ... River: see candidates.md", copied from the pass JSON. Fill them or drop them; they are unreadable as they stand.
4. **E-91.** "Library holds: all six people's own words" was copied from the whole EM-18 group onto one person's entry.
5. **M31.** E-77, E-78 and E-82 (Koryo-saram) are about what was done to people or about policy rather than Christians acting, speaking or suffering at the centre. By M31 they read as card lines, not stories. Worth a sentence each.
6. **E-61.** The earlier ruling is given as "V2.0 1A and 1C"; the pass says 1C only.
7. **E-01 and E-57.** The cross-merge (WE-14 / NA-01) reads as circular at first, though section 4 explains it. A one-line pointer in each entry would help.
8. **D10.** "Earliest date found 1929" is a witness that the body existed, not a founding date. Say so.
9. **E-87 (Songkhon).** Rests only on earlier-record V. By Quality_Check fix 4 that does not count as this sweep's V. Its state line should say so.
10. **E-154 (Baghdad, 2010).** The item is V yet stays in group F, which conflicts with section 1's rule that a V item moves out. Either move it or say why it stays.

## Evidence checked (fidelity sample, 58 items)

"Confirmed" means the merged record's line matches the pass or follow-up and, for Library items, the cited file and lines say what is claimed.

| # | Entry | Item | Checked against | Result |
|---|---|---|---|---|
| 1 | E-12 / Montevideo | Montevideo 1925 v1, 1634-1642: Braga president, Spanish | Library | Confirmed |
| 2 | Montevideo | v1 1922-1926: Brazil twice over | Library | Confirmed |
| 3 | E-63 | Emhardt 3312-3326: Cieplak, Budkiewicz | Library | Confirmed |
| 4 | E-63 | Emhardt 9204-9210: Petrograd, eleven to death, 22 acquitted, 59 imprisoned | Library | Confirmed |
| 5 | Living Church | Emhardt 13340-13347: 34,597 congregations, Oct 1925 | Library | Confirmed |
| 6 | Czechoslovak | Spinka 8198-8200 | Library | Confirmed |
| 7 | Orthodox | Christian East v3n4 1028-1033, 1096-1099 | Library | Confirmed |
| 8 | Finland/Estonia | Christian East v8n4 1099-1104 | Library | Confirmed |
| 9 | Orthodox | Christian East v6n1 296-312 | Library | Confirmed |
| 10 | Fellowship | Christian East v9n2 3503-3519: Fellowship of St Alban and St Sergius formed | Library | Confirmed |
| 11 | Gorazd | Christian East v2n4 3572-3580 | Library | Confirmed |
| 12 | D12 | IRM v18 1279-1284 "two American women" | Library | Confirmed |
| 13 | D12 | IRM v18 28078-28082 "three American teachers" | Library | Confirmed (D12 stands) |
| 14 | Korea 1919 | IRM v11 29776-29790: unarmed demonstration | Library | Confirmed |
| 15 | Tranquebar | IRM v9 2020-2039: Tranquebar, Azariah | Library | Confirmed |
| 16 | Madagascar | IRM v9 36591-36606: Tananarive pastors' address | Library | Confirmed |
| 17 | Lambeth | Lambeth 1930, 8631-8648 | Library | Confirmed |
| 18 | Malines | AAS v20 17550ff: Van Roey letter | Library | Confirmed |
| 19 | E-44 | IRM v19 1588-1592: Nepal sealed (1930) | Library | Confirmed, but pre-span (finding 5) |
| 20 | Himalaya | IRM v19 2195-2197, 21816 | Library | Confirmed |
| 21 | Mongolia | IRM v12 13553: Swedish Mission | Library | Confirmed |
| 22 | Leger | Leger 1907, 11888ff | Library | Confirmed |
| 23 | Samaná | Wright AME 1916, 1298-1301: Samaná 1830 | Library | Confirmed |
| 24 | Bulhoek | IRM v15 32872-32889: Israelites near Queenstown | Library | Confirmed |
| 25 | Chilembwe | IRM v6 3106-3120: Nyasaland Jan 1915, Berlin Treaty | Library | Confirmed |
| 26 | Braid | IRM v6 2876-2887 | Library | Confirmed |
| 27 | Kikuyu | IRM v3 3343-3350, 22503-22515 | Library | Confirmed |
| 28 | Elijah II | Gollock 6951ff | Library | Confirmed |
| 29 | Aggrey | Gollock 4341, 4606-4616 | Library | Confirmed |
| 30 | Madagascar | IRM v18 2128-2147: Ravelonjanahary | Library | Confirmed |
| 31 | Old Believers | Conybeare 10641: ukase of 17 April 1905 | Library | Confirmed |
| 32 | Persia | Jerusalem 1928 v8, 4697ff | Library | Confirmed |
| 33 | E-69 | Mikhail 1156-1172: Assiut congress, March, pacific | Library | Confirmed |
| 34 | E-69 | Mikhail 1262-1352 as "encyclical against" | Library + AF follow-up | Misstated (finding 2) |
| 35 | E-09 | America Press 1937 "como a perros" | WE follow-up | Misstated (finding 1) |
| 36 | E-17 | follow-up "condition met" | AP follow-up | Overstated (finding 3) |
| 37 | E-22 | LA-02 four marks | LA pass | Dropped (finding 4) |
| 38 | E-01 | Guilday V; 1919 Program V (1939 edition); Sapienti V | NA/WE follow-up | Confirmed |
| 39 | E-02 | Assemblies of God 1916 V | NA follow-up | Confirmed |
| 40 | E-03 | Confidence V; Berlin Declaration in translation V; Pethrus V | WE follow-up | Confirmed |
| 41 | E-05 | Benedict V; Ó Corráin V-s; constitution correction | WE follow-up | Confirmed |
| 42 | E-06 | Acerrimo V; Vlček V-s; Jandrić V-s; John Paul II V | follow-up | Confirmed |
| 43 | E-07 | NAE 1942 V | NA follow-up | Confirmed |
| 44 | E-10 | Hartzler | NA follow-up | Confirmed |
| 45 | E-11 | Ea semper, ASS 41 | NA follow-up | Confirmed |
| 46 | E-14 | Archambeault | NA follow-up | Confirmed |
| 47 | E-16 | Romani Pontifices V; Koonammakkal V-s | AP follow-up | Confirmed |
| 48 | E-18 / E-19 | Mariavites; Skála | WE follow-up | Confirmed |
| 49 | E-20 | Speer | LA follow-up | Confirmed |
| 50 | E-22 | González Flores reprint | LA follow-up | Confirmed |
| 51 | E-24 | Bryce; Meriam | NA follow-up | Confirmed |
| 52 | E-39 | Beckwith 1929 | LA follow-up | Confirmed |
| 53 | E-48 / E-50 | AAS 21; Hansard | follow-up | Confirmed |
| 54 | E-59 / E-62 | Murphy report mirror; King, cite-and-link | follow-up | Confirmed |
| 55 | E-67 | Andreasian | EM follow-up | Confirmed |
| 56 | E-73 / E-78 | Round Table; Lacrimabili | follow-up | Confirmed |
| 57 | E-83 / E-84 | PCT; Chambésy | follow-up | Confirmed |
| 58 | E-94 / E-95 / E-128 / E-154 | Smith; Bazin; DACB V-s; Angelus | follow-up | Confirmed |

No evidence state in the sample is higher in the merged record than in the pass or follow-up.

## Merge and count checks

- Every pass candidate is accounted for: NA-01 to 17 and H-1 to 10; WE-01 to 35 (WE-26 unused by the pass) and H-1 to 5; AF-01 to 22; LA-01 to 21; AP-01 to 31; EM-01 to 28. Where one candidate feeds two entries, section 4 explains it.
- JSON `counts_by_kind` (46 / 36 / 6 / 10 / 3 / 55 = 156) matches the list as labelled. Finding 5 and 6 will change it.
- Section 8's 89 not-reached entries match the JSON. Q10's 55 and Q1's 27 re-scores and 19 new Who are right. None of the 19 is in `Who_Scan_Era10.md` (the Temple and Bell hits there are other people).
- Quality_Check's six fixes are applied, except where findings 5 and 6 show fix 1 not carried through.

## Tree checks (24 claims)

| Claim in the record | Result |
|---|---|
| Merton named once (IX.8, Solentiname) | Confirmed |
| No United Church of Canada row | Confirmed |
| "Montgomery" only as Montgomeryshire (Beuno, era 4) | Confirmed |
| Selma only in era 7 | Confirmed |
| Billy Graham in Lausanne and Fundamentalism rows | Confirmed |
| Not told: McPherson, Fátima, Lateran (era 10), Mit brennender Sorge, Galen, Le Zoute, Kikuyu, Chilembwe | Confirmed (8 checks) |
| Not told: Meletios (era 10), Musa Dagh / Andreasian, Cieplak, Kagawa, Mindszenty, Mother Teresa, Staines, C. S. Lewis, Harringay, Tutu (era 10), Mercier | Confirmed (11 checks) |
| Spartas line in IX.4 (Alexandria 1946); IX.72 has no Alexandria | Confirmed |
| Sundar Singh named in the Mar Thoma / Maramon story (Feb 1918) | Confirmed |
| Malines in era 10 only as Beauduin 1909 and Suenens; the Conversations not told | Confirmed |
| Opus Dei named only in the Pius X row | Confirmed |
| Nickel Mines, Galiwin'ku, Javorová gap stories exist | Confirmed |
| "Bryan on the Lawn" in Fundamentalism | Confirmed |
| COGIC in Black Church and Azusa; AG in Oneness and Azusa | Confirmed |
| Panama Congress "10 to 20 February 1916" (D1) | Confirmed |
| Azariah only in era 9 Edinburgh row | Confirmed |
| Church of South India named in two rows | Confirmed |
| Romero in the base communities row; Wojtyła in IX.70 | Confirmed |
| Era 10 rows have empty people and timeline fields; IX.48 countries empty; IX.52 countries UK only | Confirmed |
| Doukhobors to Canada, Eastern Christians in North America before 1906, Kateri Tekakwitha in `named-no-source.json` | Confirmed |
| None of the record's proposed era 10 search names already in `search-names.json` | Confirmed |
| VIII.33 Old Catholic row has nothing after 1906 (Q11) | Not so: the 1931 Bonn Agreement is in its longDescription (note 1) |

## Plain language

Mostly clear and readable for Mark. The exceptions are the placeholder fields (note 3), the non-questions (finding 9) and the two-kind labels (finding 6).

## What I did not check

- No online source was re-fetched: archive.org was refused by the session's network settings, and I tried no other host. Online V states were checked against the follow-up files only.
- I did not read every one of the 156 entries line by line; the group F briefs were skimmed, not checked item by item.
- `CiC_L3D` and other Word files were not opened; the Step 0 checks used the Markdown V2.0 file.
- I did not check the Who re-scores' scoring itself, only that the people are new to the scan.
