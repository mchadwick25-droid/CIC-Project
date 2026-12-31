# E10S-3 era 10 search names: review, round 1 (Opus, 2026-12-16)

Scope: the 98 rows in `E10S-3_rows.json`, the one offered row in `E10S-3_rows_offered.json`, and the held list in `E10S-3_Draft_Table.md`. Ruling checked against: Q9 (a), E-100 (a), E-101 and E-42 in `2026-12-10_era10-sweep/Merged_Record.md`, and the bar set in `2026-11-23_search-names-1/` and `2026-12-05_e79-1-search-names/Record.md`.

Method: a script read every row against `cic-website/data/world-census.json` → `movements[id = entry]` → the dotted field. Every entry exists, every field resolves, and all 99 basis texts appear word for word. No row repeats a name and target in the draft or in the 40 rows already in `search-names.json`. For each row the script then printed every place the name occurs in the target, and every other entry outside source credits that uses the name. Each row was judged by reading those lines. I also read how search shows a row to a visitor (`cft-website/search-core.js` `NAME_NOTE`, `cft-website/search-ui.js` line 112).

## Findings

1. **BLOCKING (misleading kind), about 80 rows.** Search prints a kind "other name" row as `“<name>”, another name` under the entry's title. For most of this batch that statement is false. The name is a person, an event, a place, a document or one member body that the entry tells. It is not another name for the entry. Examples as a visitor would see them:
   - Disciples of Christ: "Peoples Temple", another name (row 2).
   - African-Initiated: "Greek Orthodox Patriarchate Of Alexandria And All Africa", another name (row 98).
   - Fundamentalism: "Scopes Trial", another name (row 1).
   - Catholic Lay Renewal: "Dorothy Day", another name (row 13). The same applies to every person row (10, 13, 17, 29, 37, 41, 43, 45, 47, 48, 49, 56, 88).
   - Russian Orthodoxy: "Russian Church Abroad", another name (row 97). That is the body the entry tells being reunited with it.
   - The Armenian Church after the Genocide: "Catholicosate Of Cilicia", another name (row 96). That is one of the church's two sees.

   The label is true for about ten rows: Religious Right, Jesus People, World Council of Churches, WCC, Neo-orthodoxy, Kyodan, United Church of Christ in Japan, Catacomb Church, Underground church (Ukraine) and Patriarchate of Constantinople. It is arguable for six more, member bodies named in a combined row's own name: Catholic Worker, L'Arche, Focolare, La Luz del Mundo, Unification Church and Lord's Army. The draft itself says "none of the four kinds fits". Mark's ruling of 2026-11-23 covers a living heir's name. The one Cane Ridge row extended it without a ruling. Q9 ruled which names go in, not how they are labelled. Round 1 of 2026-11-23 (finding B, Asia Minor) held a row whose kind did not fit until Mark ruled a kind. The same applies here. Fix: put one question to Mark before the rows go in. Either (a) a fifth kind for "a name the entry tells", with its own visitor wording (the kinds list in `tools/validate-census.mjs`, `SOURCED_KIND` in `tools/build_search_index.mjs` and `NAME_NOTE` would each change), or (b) a change to how "other name" is worded on screen. Then re-kind the rows. Do not stack a new label on top of the old one.

2. **BLOCKING (against the ruling), row 17, Billy Graham → IX.24.** NA's own `names.md` and the merged section 7 both say "Lines only". The Lausanne row tells a congress "called by Billy Graham's organization" and names Stanley's book title. It does not tell Graham. His item is E-07, the new evangelicals, which is not yet told. E-101 says names that point to an item not yet told stay out until it is told. The draft holds E-62's Montgomery names on exactly that ground. Fix: hold with E-07.

3. **BLOCKING (ambiguous), row 22, Modernism → IX.47.** The name also fits the Protestant side. IX.33 and IX.35 tell the "fundamentalist–modernist" controversy (Fosdick, Machen, the Auburn Affirmation). As drafted, the Catholic row would come first as "another name" for "modernism". WE-35 proposed "Modernist crisis". That phrase is in IX.47's own `relationsSummary` ("The modernist crisis — condemned in the 1907 decree Lamentabili…") and fits only this row. Fix: use "Modernist crisis" on that basis.

4. **BLOCKING (ambiguous), row 40, Welsh Revival → IX.2.** The era 8 row is named "The Welsh Revival Tradition", short name "Welsh Revivals". Its `longDescription` opens "The Welsh revival began … in 1735". The name fits that row too, and the new row would rank above it as "another name". Fix: "Welsh revival of 1904–05", word for word from IX.2 `voices.0`, or hold.

5. **BLOCKING (ambiguous; not the rows' words), rows 84 and 85, Greek Catholics → IX.21 and IX.73.** Neither row uses "Greek Catholics". Both say "Greek Catholic Church", which search already reaches through the rows' own names. The plural is a category covering several churches the tree tells elsewhere. The era 9 Ruthenian row uses "Greek Catholics" in its own text (Pratulin), and the Union of Brest row and others tell the same family. Pointing the category at two era 10 rows, labelled as their other name, misdirects. Fix: hold.

6. **BLOCKING (ambiguous), row 74, House churches → IX.5.** The era 1 row's own name is "Post-Apostolic House Church". IX.5's own `relationsSummary` uses "the house churches of Christianity's first two centuries" for the early ones, and IX.12 and IX.48 also use the phrase. Fix: a qualified form in the way of row 87, for example "House churches (China)", or hold.

7. **MINOR, row 16, Rapture.** The basis puts the word inside a booklet title (the round 1 finding C kind of basis). IX.29's `longDescription` says "a reading of scripture divided into dispensations with a rapture ahead". That line shows the row tells the doctrine. Use it.

8. **MINOR, row 59, Cristiada.** The row uses the word only as the title of Meyer's book. A visitor typing it lands rightly, but the basis does not show the war is called that. The draft holds "Scopes Monkey Trial" on a stricter version of the same ground. Either hold it, or say in the record why a book title suffices here.

9. **MINOR, row 27, German Church Struggle.** "German" is not in the basis sentence. The row's own words are "the church struggle". The name is not wrong. "Church struggle" would rest fully on the row's words.

10. **MINOR, row 78, United Church of Christ in Japan.** The basis is a source credit, the ground on which the draft holds Jonestown. It does show the name is the Kyodan's own, which round 2 of 2026-11-23 accepted for the Latter-day Saints. The entry also has a sentence that says it, in `livingEvidence.basis`: "The mark rests on dated records of the United Church of Christ in Japan." That sentence is the stronger basis.

11. **MINOR, row 98, Greek Orthodox Patriarchate of Alexandria and All Africa.** IX.4 supports "of Alexandria" (`longDescription`; `voices.7`, "the Greek Orthodox patriarch of Alexandria"). "And All Africa" comes from The Christian East (1926), not the row. Mark's E-100 ruling uses this full name, so the row stands. The record should say where the last words come from.

12. **MINOR, rows 92, 96, 51.** Patriarchate of Constantinople, Catholicosate of Cilicia and the Redeemed Christian Church of God are each also told as the same body in other rows: the era 5 Byzantine row's `legacy`, the era 5 and 6 Cilicia rows' `legacy` ("goes on as the Catholicosate of Cilicia"), and IX.11. Batch-1 precedent (Coptic Orthodox Church, Roman Catholic Church) accepts a same-body name on some of its rows, so this is not wrong. A later batch could add those targets.

13. **MINOR, held list reasons.** Four reasons say a word is "in no field" when it is in one. "SSPX" is in an IX.23 `sources` line. "CEB" is in an IX.8 `sources` line. "local-churches teaching" is in IX.5's `floorNote`. "The Making of a Moonie" is in IX.16's `sources`. Each hold still stands, because a source credit is not a basis and "local church" is a generic phrase. The reasons should be corrected, since the table is a lasting record.

Other checks, no finding:
- The held list holds nothing that plainly passes. Jonestown is held rightly: the word is only in two source titles, and the story says "Guyana". It needs a ruling or a line, as the draft says.
- Nothing in the batch points to an untold item except row 17.
- The offered Coptic row is outside the ruled batch. AF `names.md` item 17 has no merged id ("-" in section 7). E-101 covers NA-17, WE-35, LA-19, LA-20, AP-30 and EM-19 only, and E-100 covers only the Alexandria name. The draft is right to keep it out of `E10S-3_rows.json`. Its basis is word for word and would pass if ruled.
- The flagged rows not named above pass. WCC rests on an evidence line that uses the abbreviation for the council. Mother Maria Skobtsova uses the row's own form. Martin Luther King is told in voices and a story. "Martin Luther" still finds Luther's own entry first. Integral mission to IX.24 is the row that tells it. Kyodan rests on `why`.

## Tally

Rows checked: 98, plus 1 offered and the 34-line held list.
Passed on basis, telling and ambiguity (checks 1, 2, 3 and 5): 92. Failed: rows 17, 22, 40, 74, 84 and 85.
Passed on kind (check 4): about 10 clearly and 6 arguably. The rest wait on finding 1.

## Verdict

Revise. Findings 2 to 6 are local fixes. Finding 1 needs one ruling from Mark on the kind, or on its wording on screen, before any row of the batch goes into `search-names.json`.
