# Review, round 1 (full read): eras 7 to 9 merged record

Reviewer: independent, round 1 of at most 3. Under review: `Merged_Record.md` and `Merged_Record.json` (the JSON mirrors the Markdown, so every fix below applies to both). Inputs read: `Sweep_Brief.md`, the five pass folders, `cic-website/data/world-census.json`, `cft-website/index.html`, the Decision-Log entries named in the brief and those of 2026-12-04, the G89 record, the 2026-11-12 Who scan folders, and the Library files cited. No metered model call. Nothing else was edited.

## Verdict

**Revise.** The record is careful and mostly faithful to the passes. Its quotes hold up well against the Library. Nine findings are blocking: each is wrong, unsupported or misleading as it stands, and each has a direct fix.

## Blocking findings

1. **S-36 (Briggs) is already a story on the tree.** The era 10 row `the-mainline-century-liberal-and-neo-orthodox` carries the documented story "The Inaugural That Went to Trial" (when: "20 January 1891 – June 1893"; verification: "from reference summaries; primary text not yet read"). It tells the 1891 address, the Presbytery's acquittal in 1892 and the 1893 suspension. Evidence: census, that row's `documentedStories`; also `cft-website/index.html` near character 6257314. S-36 says the trial is not told, and the names table says "Charles Briggs heresy trial | not told (S-36)". NA's pass made the same miss (NA candidates.md line 212: "Overlap: none now"). **Fix:** re-sort S-36. Name the existing story and its row. Turn the question into: should the story stay in the era 10 row or move to S-10 if S-10 enters, and should the held `briggs_defence-before-the-presbytery-of-new-york_1893.txt` replace its "reference summaries" basis? Correct the names-table row. Remove S-36 from the gap-story count in Q1.

2. **S-30, §4 and D5: the 1784 or 1785 disagreement does not exist.** NA did not date the consecration to 1785. It dated Seabury's return: "he came back to Connecticut ... a few months before the Philadelphia convention (White's pages place it in 1785 [S on the year])" (NA candidates.md line 104). White says the same (archive.org `memoirsofprotest01whit`, opened raw by me): "A few months before the present period, bishop Seabury had arrived in Connecticut, with consecration from the non-juring bishops of Scotland" (lines 4061-4063); "Bishop Seabury had returned to America ... in the beginning of the preceding summer" (lines 896-898). Dowden (`annotatedscottis00dowd`, opened raw by me, lines 4156-4159) reads, word for word as WN quotes it, "consecrated at Aberdeen on 14th November 1784". **Fix:** S-30 span to "14 November 1784, Aberdeen (Dowden, V); back in Connecticut in 1785 (White, V)". Delete D5. Delete "the year is not settled here" from §4. Take Seabury off the unreconciled list. Mend the same text in the JSON `span` field.

3. **S-13, Q3 and D10: the Library does hold Laval's own letters.** `cic/texts/quebec-bishops_mandements-lettres-pastorales-et-circulaires-v1-fra_tetu-gagnon1887.txt` holds the Quebec bishops' mandements from Laval on. Its life sketch dates his entry at lines 224-227 ("le 16 juin, il faisait son entrée dans la ville de Québec"). The era 8 Who scan cites it as "LAV" and scores Laval WHO on "Own work (pastoral letters)" (`Who_Scan_Era8.md` line 319; the key is at line 1419). Even so, S-13 says the Library "lacks ... Laval's papers", and Q3 says it "holds nothing for ... the Canadian church after 1653". The error is NA's, carried over (NA candidates.md lines 121 and 234). **Fix:** add the file to S-13's holdings. Correct Q3: S-13 has a held own-voice source, so its "source pass first" premise applies only to S-11 and S-12. Mark NA's "Laval is not a Who on held evidence" as superseded by the scan. In D10, say that both dates come from held books: the 1876 editor of Marie's letters (t2 line 8772, "12 juin") and Têtu-Gagnon 1887 (lines 226-227, "16 juin").

4. **S-01, §4 and Q8 go against Mark's direction on the Pilgrims.** Q8 lists "Pilgrims, Mayflower and Plymouth (S-01)" among the names that are "told already" and should point "to the row that tells it". No row tells them. The record's own names table says "Nowhere true to land yet" (§7, first row). The Decision-Log entry "The Pilgrims: more than Plymouth Rock" (2026-12-04) says they "do not come as a search name pointing at the Puritanism entry". The entry "The sweep follows the sources" says that where nothing tells the thing yet, "the name waits on Mark's ruling on the candidate that would tell it". S-01 never cites either entry. It still offers option (d), a search name pointing to `puritanism`, and §4 says the name "is carried under every option". **Fix:** remove the Pilgrims from Q8's list. In S-01, cite both entries. Either drop (d) or mark it as already set aside by Mark. Say the search names land only once S-01, or a story, exists. Both readings stay in the record as the passes' readings. Only the options change.

5. **S-01 mis-states AA's scope.** AA E7AA-2 is "The New England Way and the Pilgrims". It proposes one row, "English Separatists and the New England Way", running 1581-1691. That row would take in the Massachusetts Bay churches too, with a change order to `puritanism` (AA candidates.md lines 83, 104-106). EU EU7-03 proposes the Separatist line from Browne to Plymouth only. S-01 treats the two as one: "(a) One row for the whole Separatist line, Browne to Plymouth (EU a; AA a)". Yet the record's own S-34 option (b) and S-61 rely on AA's wider row ("the Separatist and New England Way row"). **Fix:** add the scope split (Separatists only, or Separatists plus the Bay) to S-01's "not agreed" line and to §4. Split option (a) into its EU and AA forms, or name which one the lean takes.

6. **The Library lines are misleading in 64 entries.** (a) In 39 entries, the "Library holds" line already carries a "lacks:" clause, and the next line still says "Library lacks: not stated by the pass": S-08, S-10 to S-17, S-21 to S-25, S-27 to S-29, S-31, S-33, S-35, S-38, S-41, S-45, S-47 to S-49, S-51 to S-56, S-58 to S-62, S-67, S-78. (b) In 25 entries, "Library holds: nothing named by the pass" sits under evidence that cites a held `cic/texts/` file: S-18, S-19, S-20, S-26, S-32, S-34, S-36, S-37, S-39, S-40, S-42, S-43, S-44, S-46, S-50, S-57, S-63, S-65, S-66, S-72, S-75, S-80, S-81, S-92, S-99. Examples: S-46 cites Cavazzi, S-65 cites five Hubmaier files, S-40 cites Sahagun. The brief requires each candidate to say what the Library holds. **Fix:** move each "lacks:" clause to the lacks line. List the held files the evidence names under "holds". Keep "not stated by the pass" only where it is true.

7. **S-98 and S-88 re-raise earlier rulings without saying so.** S-98 (the Doukhobors to Canada, 1899) asks "Hold, or hand on". G89-46 (ME-6, ruled 2026-11-10, "all recommended") already ruled on this: (a), assess the Dukhobors and the Molokans under Section A body by body, then an era 9 row for what clears. The 1899 Canadian move is in ME-6's dates (G89 record lines 2108-2133, 2972). S-88 (the Caribbean before 1815) says "Existing row: none". But `the-moravian-church-at-herrnhut` and `the-baptists` carry the Caribbean missions of 1650-1815, and the G89 record ties "the Caribbean missions before 1815 (VII.4, VII.16)" to those rows (G89 record line 275, ruled). **Fix:** fold S-98 into the G89-46 ruling and say so. Cut S-88 to the years 1492-1650, which no earlier ruling covers, or cite the ruling and the two rows.

8. **Two Who entries mis-read the roster.** S-65 says VI.3 "does not name" Hubmaier, and the names table says "not told by name". But the `huldrych-zwingli` row names him as a leader of the radical party at the Second Debate. S-67 says Bucer is "named in no row". But the `thomas-cranmer` row names him twice (the 1552 revision "adopting some suggestions of Peter Martyr, Martin Bucer and others"). Both errors come from EU (EU candidates.md lines 263, 303). **Fix:** correct both "Existing row" lines and the names-table rows. The recommendations do not change.

9. **S-16 and S-27 fail the brief's tradition test, so their kind is wrong.** The brief says a movement outside church bodies needs all four marks to be a tradition. S-27's four marks are all [S]: the pass and the record say so, and the only V is that one edition exists. S-27 is a Hold (kind 6) under the brief's order of tests, whatever its recommendation says. S-16 has one mark at V (the 1799 date) and three at [S], with Section A "not yet assessable". Yet it carries recommendation (a), its own era 9 row. **Fix:** move S-27 to the Holds. For S-16, either move it to the Holds or say plainly in its entry and its question that the tradition test is not yet met, so (a) admits a row ahead of its own test. Update the counts in §3 and in `counts_by_kind`.

## Non-blocking notes

1. The record has D1 to D10, not D1 to D11. The Love 1899 rating (V for AA, V-s for NA) appears only in §4. If eleven were meant, enter it as D11.
2. D8 can be settled from an opened source. I opened Bradford 1912 raw (`historyofplymout01brad`). The 1618 Leyden articles stand at lines 5968-5975, in the editor's footnote transcription ("Seven Artikles which the Church of Leyden sent to the Counsell of England ... Anno 1618"). Article 1 reads word for word as EU quotes it. AA's "not yet assessable" came from not reading this passage. Section A can rest on it after the page-image check the record already asks for. Say that it is the editor's transcription.
3. D2 stays open. No held text dates the treaty. I searched Dobrizhoffer v1 to v3 and the Latin pars 1: they speak of the treaty and the exchange but give no year. Muratori 1759 reads "Summer of th" and then "1752" (lines 1152-1153). The "the" in AA's quote is a reconstruction. What would settle it: a printed text of the 1750 Treaty of Madrid, or a second witness such as Cunninghame Graham (NA opened him online).
4. D10 stays open between two held editors. The Journal des Jésuites for June 1659 (Thwaites vol. 45, not held) would settle it.
5. Ireland's cut is a design ruling. No source settles it. S-14 option (b) puts two different cuts in one option: the other churches "logged" (WN a) or a separate Church of Ireland row (EU b). Split them.
6. S-28's recommendation, "(c) for the Franciscan half and (a) for the rest", answers with two options at once. Make it one question with one choice.
7. Several translations sit in quote marks as if they were the source's words: S-17 ("shed his blood in Ethiopia" renders Naironus line 6415-6416, "fuso etiam sanguine in Aethiopia defendit"), S-74 (renders Akty t4 lines 53956-53957). S-40 and S-41 label Spanish and French source words as "AA's rendering". Mark renderings as renderings.
8. S-29 should cite G89-1 and LA8-2 (2026-11-10): the reductions and the Guaraní War were ruled a line in the Jesuit row. The story follows that ruling. It is not a new home question.
9. S-30 option (c) should cite gap-sweep ruling 7 of 2026-11-09 ("The Nonjurors (B). Stay inside the Restoration and Georgian Church of England entry") as the nearest precedent.
10. S-51: the era 4 story "What the Stone Says About Alopen" names the 1625 finding in its teaser. The overlap line should say so.
11. S-60 and D9: the era 7 scan's own table still lists Las Casas as WANTED (`Who_Scan_Era7.md` lines 49, 243). Only `Opus_Recheck_Notes.md` line 86 records "CORRECTED, becomes WHO (flag: witness-only, later)". Say both.
12. S-68 drops EU's "[old style, i.e. 1631]" from the bull's date.
13. The names-table row for "The Mission" gives its passes as "NA, AA". No pass file names the film. The row comes from Mark's direction of 2026-12-04. Say so. Where it lands (`society-of-jesus-1650-1814`, which tells the reductions) is supported by the roster.
14. In Q1, the census has no top-level stories, but its movements carry `documentedStories`. Finding 1 slipped through for this reason. Every duplicate check should read those too.
15. S-01's Bradford quote "falling into some errours in the Low Countries" restores an OCR gap: the scan reads "Low atid ther" (line 2765). That is acceptable, but note it.

## Quote table

SAME means word for word. MINOR means spelling, OCR or a footnote mark. MEANING means the sense changed. "Online" means I fetched the raw archive.org text myself.

| S-id | Quote (short) | Source, lines | Result |
|---|---|---|---|
| S-01 | "by a covenant of the Lord"; "a church estate, in the felowship of the Gospell" | Bradford 1912, online, 2753 | SAME |
| S-01, S-09 | "they knew they were pilgrimes" | Bradford, online, 8562 | SAME |
| S-01 | "covenant and combine our selves togeather into a civill body politick" | Bradford, online, 12396 | SAME |
| S-01 | 1618 article 1, "To the confession of fayth ... assent wholy" | Bradford, online, 5974-5975 (editor's footnote) | SAME |
| S-01 | "we are ready to subscribe to all and every article of faith" | Bradford, online, 4021 | SAME |
| S-01 | "afterwards falling into some errours in the Low Countries... buried themselves, and their names" | Bradford, online, 2765-2767 | MINOR (OCR gap restored) |
| S-01 | "account vs Brownists, Schismaticks, Heretiques, Traytors" | `smyth_works-v2_whitley1915.txt` | SAME |
| S-01 | "Pilgrims and Puritans alike" | `walker-george-leon_...1897.txt` 243 | SAME |
| S-28 | "Not a few of the Guaranies were enlightened by the torch of the Gospel, chiefly by the Franciscan Fathers" | `dobrizhoffer_account-of-the-abipones-v1_1822.txt` 5809-5813 (page head between) | SAME. WN summary's version without "Not": MEANING (confirmed; Latin pars 1, 8420, "non pauci") |
| S-28 | "flowing from Brazil, by which the Mamalukes formerly came to plunder the Guaranies" | Dobrizhoffer v1, 6384 | SAME |
| S-28 | "led away to Brazil, chained and corded" | Dobrizhoffer v1, 5880 | SAME |
| S-29 | "repelled force by force"; "are proclaimed rebels" | Dobrizhoffer v1, 1280-1281 | SAME |
| S-29 | "Surely our people at Madrid are out of their senses, to deliver up to Portugal this town" | Dobrizhoffer v1, 1316 | SAME |
| S-29 | "thirty thousand" | Dobrizhoffer v1, 1093 | SAME |
| S-29 | "by a treaty made in the Summer of the 1752, but which has not yet taken place" | `muratori_relation-of-the-missions-of-paraguay_1759.txt` 1152-1153 | MINOR (file reads "of th"; "the" reconstructed) |
| S-30 | "Samuel Seabury, who had in 1783 been elected ... consecrated at Aberdeen on 14th November 1784" | Dowden 1884, online, 4156-4159 | SAME |
| S-12 | "from the non-juring bishops of Scotland" | White 1820, online, 4066 | SAME |
| S-32 | "What is thy only comfort in life and death? ... belong unto my faithful Saviour Jesus Christ" | `schaff_second-helvetic-confession-heidelberg-catechism_1919.txt` 2223-2229 | MINOR (OCR "Ufe ... death t") |
| S-34 | "One Mrs. Hutchinson... brought over with her two dangerous errors" | `winthrop_journal-v1_hosmer1908.txt` | SAME |
| S-36 | "miracles" | `briggs_defence-...1893.txt` | SAME |
| S-37 | "the Crimes and Errors of Mar Abraham" | `geddes_...1694.txt` | SAME |
| S-39 | "organized a church in 1628"; "full fifty communicants... Walloons and Dutch" | `corwin-dubbs-hamilton_...v8...1895.txt` 1932 ff. | SAME |
| S-39 | "New Amsterdam, August 11, 1628" | Corwin, 1948 | MINOR (OCR "ii") |
| S-40 | "ahora se llama Ntra. Sra. de Guadalupe"; "la madre de los dioses que llamaban Tonantzin"; "no se sabe de cierto"; "se debia remediar" | `sahagun_...t3-spa_bustamante1830.txt` 14816-14835 | SAME (accents dropped; mislabelled as a rendering) |
| S-41 | "37.000"; "jusqu'au dernier" | `marnas_...t1-fra_1897.txt` 2724-2735 | SAME |
| S-42 | "the new diocese of Kazan was publicly established"; "the conversion of many thousands of heathens and Mahometans" | `mouravieff_...1842.txt` | SAME |
| S-17 | "shed his blood in Ethiopia" | `naironus_...lat_1679.txt` 6414-6416 | MINOR (an English rendering of the Latin, unmarked) |
| S-25 | "Vivimus inter gladios Turcarum..." | `fermendzin_...1892.txt` 22531 | MINOR (OCR "Tarcoram") |
| S-51 | "our knowledge of it... dates only from 1625"; "recovered in 1625" | `legge_...1888.txt` 3662-3663, 4385 | SAME |
| S-53 | "knowing that it was Friday"; "Jehan Brentford" | `jesuit-relations_thwaites-v36...` 3930, 3970-3971 | SAME |
| S-53, S-64 | "Master Heliot, who was teaching some savages" | JR v36, 3981-3982 | MINOR (footnote mark "heliot,15"; line 3981, not 3970) |
| S-64 | "began about 1643, it is supposed, to study" | `love-william-deloss_...1899.txt` 760 | SAME |
| S-74 | "restored the Orthodox hierarchy in Western Rus" | `akty-zapadnoi-rossii_t4...1851.txt` 53956-53957 | MINOR (a fair rendering of the Russian, unmarked) |
| S-19 | "det s. k. konventikelplakatet af den 12:te Januari 1726" | `cornelius_...1886.txt` | SAME |
| S-62 | "De Quebec, le 1er septembre 1639" | `marie-...-t1-fra_richaudeau1876.txt` 5768 | MINOR (OCR "1'") |
| S-13, S-62 | "le 12 juin" | `marie-...-t2-fra_richaudeau1876.txt` 8772 | SAME |
| S-65, S-66, S-75 | Library header phrases ("second witness"; "a close hagiographic witness, not Philip's own voice"; "from 1627 to 1646") | the files named | SAME |
| S-48, S-49 | "No religion is publicly exercised but the Calvinist"; "There is no exercise of Religion except the Calvinist" | Corwin v8; JR v28 | SAME |

Result: 38 rows checked. All quotes in the top 30 candidates that cite a held file were checked. None is MEANING in the merged record. The one MEANING error is WN's dropped "Not", which the record already corrects in D3.

## What I did not check

- Online quotes I did not fetch: Vitoria (S-07), the Avalon Westphalia text (S-03, S-48), Fahie (S-31), Theal (S-33), Calef (S-35), Whitaker (S-47), Hening (S-54), Bolton (S-55), Alline (S-56), Gookin (S-64), Overton (S-30), Montgeron (S-45), Brown's Annals and the 1900 union proceedings (S-02), Krasinski (S-05), Bauhofer (S-04), Oman's Schleiermacher (S-16), Four Masters v5 and Schaff's Creeds III (S-14; not held, and not marked "online" by EU), Browne's Treatise (S-01), the 1828 New Church liturgy and the 1910-11 Convention journal (S-21), Chambers (S-68), McCrie (S-90), the Benefit of Christ (S-52), Erasmus (S-59), Williams (S-61). Each is marked "not checked" here.
- I did not read all five candidates.md files line by line against every merged entry. I read in full the entries for S-01, S-09, S-13, S-14, S-28 to S-47, S-59 to S-68, S-75, S-88, S-93 and S-98, against their passes. For the rest, I checked by script every number and proper name in the record against the pass files. No added date or name turned up beyond the merge's marked "my check" items. I also checked every V line's source against the state the pass gives it. No upgrade turned up.
- The roster checks were text searches of the census and the map file for the names involved. I did not read every row's long description in full.
- I did not open the Step 0 methodology .docx. The tradition test is applied as the brief states it.
- I did not check the JSON field by field beyond the kinds, the counts and S-30. It mirrors the Markdown.
