# Quality check: era 10 completeness sweep, six regional passes

Date: 2026-12-10. Independent reviewer. Read only. No metered model calls. Nothing committed.

Checked against: `Sweep_Brief.md` in this folder; the eras 7 to 9 sweep (`2026-12-04_eras7-9-sweep/`, its brief, `Outcomes.json` and the passes `eras8-9-north-america` and `eras8-9-west-north-europe`); `cic-website/data/world-census.json`, `search-names.json` and `named-no-source.json`; the era 10 Who scan (`2026-11-12_who-scan-era10/Who_Scan_Era10.md`); the 2026-11-09 global sweep record and its gate ruling.

## Verdicts

| Pass | Verdict | Why, in one line |
|---|---|---|
| NA (full) | Merge with fixes | Every sampled V holds. One small "not in the roster" error. A few sections lack the holds/lacks lines. |
| WE (full) | Merge with fixes | Every sampled V holds. But ten candidates with no opened source are filed as stories, and four of them say "add". |
| AF (complementary) | Merge with fixes | Every sampled V holds. Some items marked "V" were not opened. They should be [S], or V for presence only. |
| LA (complementary) | Sound to merge | Every sampled V holds. Strongest evidence of the six. Two coordination items have no question. |
| AP (complementary) | Merge with fixes | Every sampled V holds. About 15 short sections lack holds, lacks, reach or earlier-ruling lines. |
| EM (complementary) | Merge with fixes | Every sampled V holds. About 13 short sections lack holds, lacks, reach or earlier-ruling lines. One item has no question. |

No pass needs a full re-run.

## Blocking findings

None. I checked 56 V claims. I found no invented source, date, name or quote. Every cited file exists. Every quote is in its file, at or within a few lines of the cited line.

## Fixes to make before merge (not blocking, but required)

1. **WE: ten candidates with no opened source are filed as stories.** WE-10, WE-11, WE-12, WE-16, WE-20, WE-22, WE-23, WE-24, WE-25 and WE-29 are filed as "story inside a tradition" or "gap story". Every evidence item in each is [S]. The brief calls a story "one documented episode", and kind 6 is for items that are "real, but no source is held or opened". So these are kind 6 until a source is opened. Four of them say "add" (WE-11 Lateran, WE-12 Mit brennender Sorge and Galen, WE-16 women priests, WE-24 Irish abuse reports). That would let [S] items carry a story. Fix: change them to kind 6, with "would be a story inside X". Change "add" to "add once opened".
2. **AF: some "V" labels mark items the pass did not open.** Examples: "V (held; not opened by this pass)" (Schweitzer's books), "V (held, by CFT-Wants; not opened)" (Manassa Yuhanna 1924), "V (header; those lines not opened by this pass)" (Mikhail's address and encyclical), "V (title and header read; the body lines were not opened)" (Le Zoute 1926). The detail they carry comes from the Library header, not the text. Fix: mark them "[S] for content; held (V by file)". AP has the same pattern on a smaller scale: "V as held, per the file's own content note" (Cheng Jingyi, Shanghai 1922), and "V as held" for Kil Sŏn-ju and Ramabai.
3. **AP, EM, and a few NA and LA sections lack required lines.** The brief asks every candidate for a "Library holds" line, a "Library lacks" line, a reach line and an earlier-ruling line. The JSON files carry all four fields for every candidate. The markdown does not, in about 15 AP sections (AP-04 to AP-08, AP-12, AP-14, AP-16, AP-19 to AP-31), about 13 EM sections (EM-10 to EM-14, EM-18 to EM-28), LA-14, LA-16, LA-18 to LA-21, and NA-07, NA-10, NA-15 to NA-17. Fix: copy the lines from the JSON. Where there was no earlier ruling, write "none".
4. **Questions missing.** LA-17 ("None new"), LA-18 ("a coordination note") and EM-23 ("None new") have no options and no recommendation. Either give each a question, or mark it as a note and take it out of the candidate list.
5. **NA, one wrong "not told" claim.** NA-01 says Thomas Merton is not in the roster by name, and `names.md` row 18 says "not told". The Base Communities row (`latin-american-base-communities`) names him once: Cardenal was "a poet and priest formed under Thomas Merton". Fix: "named once (Base Communities row); not told".
6. **Earlier-record states carried in different ways.** The 2026-11-09 record marked some studies "verified". AF lowers them to [S] ("this pass did not open it"). AP keeps them as "earlier-verified". LA keeps them as "earlier record". Lowering a state is not an upgrade, so neither is a breach. But the merged record needs one rule. I recommend AP's form: carry the earlier state, labeled as the earlier record's.

## Other findings (no fix needed to merge)

- **Small line offsets.** AP-04 cites Kagawa's preface at lines 492 to 510. The slum lines are at 515 to 520. NA-11 cites the Hutterite preface at 88 to 101. "Hausbuch" is at line 102. Both quotes are right.
- **AF-01 reading of C3.** The 2026-11-09 record's recommendation text says "enter Tier 2 now". Its class column says "enter once", and the gate log counts it among the 15 "enter once" candidates. AF follows the class. That is correct. The merged record should show the conflict so Mark sees it.
- **AF `progress.md`** says the outputs were built from `_build/` scripts. That folder is not in the pass. It does not affect the outputs.
- **Search-name counts differ.** NA and AP say 40. WE says 25. Both are right: 40 rows, 25 distinct names.
- **The rest of the brief was kept.** Every pass uses the six kinds, gives a ranked list, a river table and reach statements, and keeps [S] out of the sentences it drafts. I found no upgraded state. The complementary passes did not re-test any tradition the gate ruled in. Their tradition candidates are the "hold" and "enter once" re-tests, places listed as not swept, or new region-born bodies (EM-03 Czechoslovak Church, EM-04 Mariavites). Names tables meet the minimum: NA 52, WE 75, AF 44, LA 55, AP 44, EM 65.

## Accuracy against the tree (spot-checks, all confirmed unless noted)

- NA: no row names the United Church of Canada, Montgomery or Selma (the "montgomery" hit is Montgomeryshire, era 4). Billy Graham appears in the Lausanne and Fundamentalism rows; the Rescue Mission hit is only an archive's name. Merton: wrong (finding 5).
- WE: no row names Fátima, the Lateran Treaty, Mussolini outside the Ethiopian row, *Mit brennender Sorge*, Galen, the Sillon, the Fellowship of St Alban and St Sergius, or the Finnish Orthodox Church. Opus Dei appears in the Pius X row only.
- AF: the apartheid row's `people` list is empty. Namibia appears only in the WCC row. The words "Coptic Catholic" appear in no row. Shembe, Legio Maria, Chilembwe and Toko are not in the African-initiated churches row. "Apostolic Faith Mission" appears only in the Azusa row. Kikuyu, Braid, Foucauld and Schweitzer: not in any row.
- LA: no era 10 row names Montevideo, Braga or Puerto Rico. The Panama dates differ, as LA flags: the row says "10 to 20 February 1916"; Braga's title page says "10 a 19 de fevereiro".
- AP: every era 10 `people` list is empty. Sundar Singh is told in the Northeast India and Mar Thoma row's Maramon story, as AP says. The gap story "Ko Tha Byu, the Karen Apostle" is cited as overlap.
- EM: no era 10 row names Maronites, Melkites, Old Believers, Hungary, Croatia, the Gulf or Armenian Evangelicals. Cieplak and Benjamin of Petrograd are not in any era 10 row.

## Sample table (56 V claims)

C = confirmed; L = confirmed, line off by a few.

| # | Pass | Candidate | File (in `cic/texts/`) and lines | Claim | Result |
|---|---|---|---|---|---|
| 1 | NA | NA-01 | acta-apostolicae-sedis_v18-lat_1926, 15488-15605 | Bonzano legate to Chicago; "bis centies ... centena milia"; "Alaskae plaga" | C |
| 2 | NA | NA-01 | catholic-worker_v37-no2-june-1969, 41-49, 236-243 | Farm workers; Vietnam and the draft board raid | C |
| 3 | NA | NA-04 | bell_documents-on-christian-unity-1920-24_1924, 12000-12062 | Name of the church; "national"; votes 54-3 and 427-129; "over twenty years" | C |
| 4 | NA | NA-04 | faith-and-order_lausanne-1927-proceedings_bate1927, 25648-25665 | T. Albert Moore: committees 1902; unions of 1872 and 1884 | C |
| 5 | NA | NA-08 | orate-fratres_v4-1929-1930, 22696-22702 | Over half a million Ruthenians, two bishops, about 230 priests; 25,000 Melkites | C |
| 6 | NA | NA-08 | acta-sanctae-sedis_v40-lat_1907, 11971 | Ortynskyi named to Daulia | C |
| 7 | NA | NA-07 | international-missionary-council_jerusalem-meeting-1928-v4, 1856-1858 | "more potent than any other Negro institution"; 4,600,000 | C |
| 8 | NA | NA-11 | hutterite-brethren_geschicht-buch-deu_wolkan1923, 3, 88-102 | Standoff Colony; 1874 emigrants; "Hausbuch" | L (102) |
| 9 | NA | NA-11/13 | catholic-worker_v37-no2-june-1969, 165-186 | Day: Hutterite colonies; Forty Acres; strike "since 1965" | C |
| 10 | NA | NA-09 | emhardt_religion-in-soviet-russia-anarchy_1929, 338-348, 6244-6247 | Part VI "Interference in America"; Platon acknowledged | C |
| 11 | NA | NA-14 | jerusalem-meeting-1928-v4, 7010, 7067 | Japanese Union Church, Los Angeles; "deeply pained" | C |
| 12 | WE | WE-01 | barratt_in-the-days-of-the-latter-rain_1909, 5664-5740 | *Apostolic Faith* paper; 7 October; five weeks later tongues; *Byposten* | C |
| 13 | WE | WE-13 | acta-apostolicae-sedis_v2-lat_1910, 32368-32441 | "hesite longtemps"; "vaillante jeunesse"; "tendances inquietantes" | C |
| 14 | WE | WE-13 | acta-apostolicae-sedis_v18-lat_1926, 21388-21420 | Andrieu of Bordeaux; Action française | C |
| 15 | WE | WE-17 | bell_documents-on-christian-unity-1920-24_1924, 17531-17545 | Mercier, Malines, 18 January 1924; opening words | C |
| 16 | WE | WE-08/15 | the same, contents 615, 621, 635 | Church of Scotland Act 1921; UF resolution; Swedish bishops' reply | C |
| 17 | WE | WE-28 | lambeth-conference_1930, 3331-3350 | Resolution 35: Utrecht; Doctrinal Commission | C |
| 18 | WE | WE-14 | lambeth-conference_1930, 3010-3016 | "clearly felt moral obligation to limit or avoid parenthood" | C |
| 19 | WE | WE-21 | acta-apostolicae-sedis_v20-lat_1928, 5906-5945 | Amici Israel abolished; "antisemitismi" condemned | C |
| 20 | WE | WE-19 | christian-east_v9-no2-summer-1928, 3503-3519 | Fellowship of St Alban and St Sergius formed | C |
| 21 | WE | WE-34 | christian-east_v4-no4-november-1923, 2380-2390 | Meletios IV consecrates a Finn against Seraphim's protest | C |
| 22 | WE | WE-07 | christian-east_v9-no4-winter-1928, 560-561 | Prayer Book Measure rejected by the Commons | C |
| 23 | AF | AF-03 | international-review-of-missions_v18_1929, 2128-2147 | 1927 visitation; ten per cent; Ravelonjanahary; two delegates | C |
| 24 | AF | AF-04 | international-review-of-missions_v13_1924, 7689-7781 | Foucauld: Chasseurs d'Afrique; killed by Tuaregs 1916; "reverenced by Moslems" | C |
| 25 | AF | AF-06 | gollock_sons-of-africa_1928, 6616-6769 | Harris: Kruman of the Grebo; risings 1893, 1896, 1910; "about 1913"; over 100,000 | C |
| 26 | AF | AF-06 | international-review-of-missions_v11_1922, 24093-24098 | Court-martial of Kibangu; death sentence | C |
| 27 | AF | AF-05 | international-review-of-missions_v6_1917, 2876-2887 | Garrick Sokari Braid of Bakana; "white man's power was ended"; gin | C |
| 28 | AF | AF-10 | international-review-of-missions_v6_1917, 3106-3120 | Nyasaland rising, January 1915; Berlin Treaty of 1885 | C |
| 29 | AF | AF-11 | international-review-of-missions_v15_1926, 32872-32900 | Israelites near Queenstown, 1921; Commission; 120 to 140 churches | C |
| 30 | AF | AF-07 | mikhail_copts-and-moslems-under-british-control_1911, 1156-1186 | Assiout Congress, March 1911; government opposition; "pacific" | C |
| 31 | AF | AF-15 | christian-east_v7-no3-september-1926, 408-416 | Meletios II of Alexandria; no precedent; "of all Africa" | C |
| 32 | AF | AF-20 | international-review-of-missions_v11_1922, 28831-28841 | Schweitzer, Strassburg professor; Lambarene | C |
| 33 | AF | AF-06 | Who_Scan_Era10.md, 119, 121, 142 | Harris, Kimbangu, Kivebulaya WANTED, "Not held" | C |
| 34 | LA | LA-02 | acta-apostolicae-sedis_v18-lat_1926, 26807 | *Iniquis afflictisque* dated 18 November 1926 | C |
| 35 | LA | LA-02 | the same, about 26606, 26680, 26705 | "Foedere libertati religiosae vindicandae"; Knights of Columbus | C |
| 36 | LA | LA-02/09 | padilla_esbozo-...-spa_1929, 2419-2420, 3397-3398 | Padilla a founder and president of the ACJM; "¡Viva Cristo Rey!" | C |
| 37 | LA | LA-02 | orate-fratres_v2-1927-1928, 23430 | "Mexican children who died singing 'Viva Cristo Rey!'" | C |
| 38 | LA | LA-06 | congress-christian-work-south-america_montevideo-1925-v1, 1634-1642, 1922-1926 | Braga president; Spanish the official language; Brazil "twice over" | C |
| 39 | LA | LA-14 | the same, 9352-9370 | Puno: 75 schools; about 3,000 members; Stahl | C |
| 40 | LA | LA-07 | congress-...-panama-1916-v3, 6653-6695, 6724-6752 | Federation 1908, nine of ten; 4,300 copies; common name; twenty replies | C |
| 41 | LA | LA-06 | braga_pan-americanismo-aspecto-religioso-por_1916, title | "de 10 a 19 de fevereiro de 1916" | C |
| 42 | AP | AP-01 | international-review-of-missions_v12_1923, 16103-16110 | Three Alliance stations; Cambodians and Annamese | C |
| 43 | AP | AP-02 | panjikaran_syrian-church-in-malabar_1912, 2333, 2339 | "Syro-Malabar Rite"; "present Syro-Malabar" | C |
| 44 | AP | AP-04 | kagawa_before-the-dawn_fukumoto-satchell1925, 492-510 | Born Kobe 1888; Meiji Gakuin; Princeton; Shinkawa 1910; "till he dies" | L (515-520) |
| 45 | AP | AP-05 | sundar-singh_reality-and-religion_1924, 137-160 | "neither a philosopher nor a theologian" (hyphenated in the OCR) | C |
| 46 | AP | AP-07 | international-review-of-missions_v11_1922, about 29770-29790 | 1919: "unarmed demonstration"; "needless bloodshed" | C |
| 47 | AP | AP-08 | international-review-of-missions_v9_1920, 2020-2039, 8295 | Tranquebar under Azariah; "May 1 and 2, 1919" | C |
| 48 | AP | AP-03 | international-review-of-missions_v11_1922, 40594-40612 | "Tonga and Samoa are financially independent" | C |
| 49 | AP | AP-09 | the same, 46386-46398; v12 14515-14516 | 15,000 Burmese, 178,000 Karen; Karen presiding officer | C |
| 50 | AP | AP-12/20/24 | v11 30612-30618; v19 1588-1592; v12 13553 | Koreans in Manchuria and Siberia; "edge of Nepal"; Swedish Mission in Mongolia | C |
| 51 | EM | EM-02 | emhardt_..._1929, 13340-13347 | October 1925: 34,597 congregations; 1,647 Old Ritualist, 4.8 per cent | C |
| 52 | EM | EM-09 | the same, 9204-9210 | Petrograd trial: eleven to death, 22 acquitted, 59 imprisoned | C |
| 53 | EM | EM-12 | the same, 3312-3326 | Cieplak and Budkiewicz to be shot; Cieplak's sentence cut to ten years | C |
| 54 | EM | EM-03 | christian-east_v4-no2-may-1923, 4358-4372; stockholm-1925 report, 26317-26337 | Gorazd memorandum: 1920; Prague meeting "8th of January, 1921"; Farský "eight hundred thousand" | C |
| 55 | EM | EM-05 | jerusalem-meeting-1928-v8, 4697-4737 | Linton: Hamadan; Isfahan; "United Church of Persia to be Episcopal"; "dominance" | C |
| 56 | EM | EM-04/13/02 | acta-sanctae-sedis_v40 3193-3226; spinka_1927 13755-13781; conybeare_1921 10641 | Mariavite excommunication (Kowalski, Kozłowska); Ukrainian autocephaly May 8/21, 1925; ukase of 17 April 1905 | C |

Also checked and confirmed: the emhardt line 752 ("First Number of Journal Living Church"), the Brousa trial (IRM 18, 1279-1284), the Maronite line (Christian East 10/1, 2615), and the BGEA dates NA-02 carries from the Movements V1.0 record (item E1, "verified").

## Depth compared with eras 7 to 9

- **The work is honest and on the record.** Each pass states its network limit at the top and keeps every online item at [S]. The Library work is real and often deep. The *International Review of Missions*, *The Christian East*, the Acta, Bell, and the Panama and Montevideo reports are mined line by line.
- **The full passes are thinner where the region's era 10 sources fall after 1930.** The eras 7 to 9 North America pass had about 48 V, 17 V-s and 50 [S], with 17 items opened on archive.org. Era 10 NA has about 33 V, 1 V-s and 119 [S]. WE has about 40 V, 2 V-s and 113 [S]. The benchmark's West and North Europe pass had about 49 V and 20 [S]. So the full passes found the right gaps, but most top-ranked candidates stand on [S] for their own founding texts and studies.
- **The complementary passes come close to the benchmark.** Their regions' 1906 to 1930 holdings are rich (IRM, Christian East, Jerusalem 1928, Panama, Montevideo). AF has about 63 V, LA about 40 with 6 V-s, and AP about 45.
- **Where the missing network cost most.** Under the brief, studies may be cited at V-s and open texts read raw. The passes could do neither. So no candidate reached V-s, and every "enter once" condition stayed unmet by default.

## Cross-pass issues

- **Schweitzer.** AF-20 hands the Who proposal to WE. WE-30 lists him "after a line check". This is consistent, but it must become one record. The Lambaréné name goes with it.
- **Finland.** WE-34 proposes a Finnish Orthodox line in the Russian row or the Ecumenical Patriarchate row. EM-11 proposes Poland, Estonia and Finland as lines in IX.72. Both rest on *The Christian East*. They name different rows. Merge them into one line in IX.72, as EM proposes. One question to Mark, not two.
- **Meletios Metaxakis** appears in three passes: AF-15 (Alexandria, 1926), EM-02 and EM-18 (the Phanar, and a Who proposal), and WE-34 (the Finnish consecration). He needs one Who record.
- **The Who re-score.** Four passes ask Mark to re-score people scored WANTED whose files are now held: NA-15 (10 people), WE-30 (10), AF-06 (3), AP-06 (4). That is 27 people, with no duplicates, and all 27 are WANTED in the scan. No era 10 re-score exists in the audits folder, so the claim is true. Better as one question: "run one era 10 Who re-score on the files now held". Then add the new Who proposals with held own words: Barratt, Mercier, Kagawa, Sundar Singh, Braga, Aggrey, Velimirović, Gorazd, Farský and others. None of them is in any Who scan; I checked.
- **Mennonite colonies.** LA-18 hands Paraguay and Mexico to NA. NA's note 10 attaches them to NA-11. This is consistent.
- **Smaller overlaps.** Women's ordination (NA-16, WE-16, AP on 1944). Humanae vitae (WE-14, NA-01). Sant'Egidio in Mozambique (AF-14, WE). The Swedish Pentecostals (WE-01 Pethrus; LA's Pará story in IX.11). The Panama Congress (LA and NA). Each needs one owner in the merged record.
- **No contradictions on fact** between passes were found.

## Bottom line

The passes are sound in fidelity. Of 56 V claims checked, none is invented or wrong; two are a few lines off. The passes can be merged after the fixes above. The most important fix is WE's ten unsourced "stories". A full re-run with open internet is not warranted: the regional mapping, the kinds and the Library work would not change.

An online follow-up is warranted. It should be targeted, not a re-run: one batch per region, opening raw texts and studies on archive.org, vatican.va, api.parliament.uk and similar hosts. It should go to the candidates whose kind or "enter once" condition turns on an unopened item:

- **NA:** NA-02 (the NAE statement of 1943; Marsden, Carpenter), NA-03 (an Assemblies of God *Statement of Fundamental Truths*, 1916, in reach), NA-06 (Bryce 1922; the Meriam Report 1928, both in reach), NA-11 (Hartzler 1921), NA-01 (Guilday's *National Pastorals*, 1923; the 1919 Program), NA-07 (one Montgomery source).
- **WE:** WE-01 (*Confidence*; a Pethrus or German own text), WE-11 (AAS 21, 1929), WE-12 (*Mit brennender Sorge*; Galen's sermons), WE-14 (*Humanae vitae*), WE-10 (a Portuguese text of 1917 to 1930), WE-20 (the Norwegian *Kirkens Grunn*, 1942), WE-27 (Hansard, 9 February 1944), WE-03 and WE-04 (one own text and one study each).
- **AF:** AF-01 (two dated charismatic founding texts; the four studies to V-s), AF-12 (Apostolic Faith Mission; Anderson 2000; Burger), AF-03 (a Malagasy own-voice text).
- **LA:** LA-01 (an Assembleias de Deus statement of faith), LA-05 (the ENEC document, Cuba), LA-04 (a Maya-language own text).
- **AP:** AP-10 (the Basis of Union, Pakistan), AP-02 (one study), AP-03 (member churches' dated statements), AP-09 (one Karen study and statement).
- **EM:** EM-05 (a Persian-language statement), EM-14 (the 1985 confession), EM-16 and EM-17 (Arabic synod and founding texts), EM-01 (sources for the Hungarian, Czechoslovak and Yugoslav legs).
