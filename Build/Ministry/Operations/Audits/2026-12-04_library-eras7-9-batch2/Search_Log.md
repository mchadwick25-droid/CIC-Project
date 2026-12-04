# Eras 7 to 9 sweep, Library batch 2: search log (2026-12-04)

The batch's record is in `Build/Ministry/Features/Source-Library/CFT-Wants.md`, section "Eras 7 to 9 sweep, batch 2". This log keeps where the batch looked, what each search found, and the word count of every file.

## How it ran

The batch session (Opus) listed the texts its candidates need from the sweep's merged record (`Build/Ministry/Operations/Audits/2026-12-04_eras7-9-sweep/Merged_Record.md`, S-09, S-10, S-11, S-12, S-13, S-22, S-23, S-30, S-35, S-54, S-55, S-56) and checked the registry for what the Library already held under any name: Humphreys's and Pascoe's SPG histories, Occom's sermon of 1788, Love's Occom, Loskiel, Heckewelder, Brainerd, Corwin vol. 8, Acrelius, Tennent, Davies, the Quebec mandements vol. 1 and the Relations vols. 1-40 were held and not fetched again. It then searched archive.org by title, creator and item id for each text, and the web for the original-language texts not on archive.org. It made every rights, date and shelf call. Four Sonnet helpers fetched, checked and wrote the files, headers, registry entries, queue rows and staging rows from one spec per group; the batch session vendored the 31 Relations volumes itself when the Haiku helper given them stalled before it fetched anything. Two Opus reviewers then checked the 89 helper files (see the CFT-Wants section, "File checks"). No metered model calls.

## Hosts reached

- archive.org: the advanced search, item metadata, djvu.txt and page images. Every file comes from here.
- The web search, for the Mercurio volante, Michaelius's letters and Alline's Two Mites.
- Not reached by this client, logged for a person with a browser: HathiTrust (Alline's Two Mites, full view, record 100313019); the John Carter Brown Library (the Mercurio volante of 1693); ANNO of the Austrian National Library (the Leopoldinen Berichte); Canadiana's own viewer (oocihm.90803, a Liverpool thanksgiving sermon, author not read). Correction (follow-up): Canadiana answers this client; oocihm.90803 is Alline's thanksgiving sermon, and oocihm.90802 a second Liverpool sermon, both vendored by the follow-up. ANNO broke the connection to this client again in the follow-up.

## Not found, with where it was looked

- **Sigüenza y Góngora, Mercurio volante (México, 1693):** archive.org creator and title searches (only the Quivira Society edition of 1932 and later reprints, not open under the line); the web (a facsimile exists in that 1932 edition; no free scan of the 1693 print found).
- **The Otermín autos (1680-1682):** only Hackett and Shelby, Revolt of the Pueblo Indians (1942, `revoltofpuebloin00hack`), not open. Hackett's article of 1911 and the Spanish of the Documentos (1856) were taken instead.
- **Berichte der Leopoldinen-Stiftung (Vienna, 1831 on):** about fifteen archive.org searches by title, subject and full text; only the Verein's Regeln (1829, `regelndeszurunte00wien`) and Pletz's tract (1829, `berdenpflichtm00plet`), neither a Bericht. Follow-up: located in Google Books full view (ids `1BlSAAAAcAAJ`, `qe0BAAAAcAAJ`, `EQ6sFiDIe8oC`, `N-4BAAAAcAAJ`, `dJv01N-woGsC`); books.google.com and its API refused this client, no `bub_gb_` copy exists on archive.org, and the Deutsche Digitale Bibliothek and the Munich digital collections gave no usable search here: held for a person with a browser.
- **Eekhof, De Hervormde Kerk in Noord-Amerika, vol. 2 (1913):** title, creator and subject searches and guessed ids (`dehervormdekerki0001dree`, `dehervormdekerki02eekh`); only vol. 1.
- **Michaelius's letter to Smoutius (11 August 1628) in Dutch:** not found; the English is in the Ecclesiastical Records vol. 1. Eekhof's Jonas Michaëlius (Leyden, 1926), which prints a Latin letter of 1630, was not found on archive.org. The Foreest letter of 8 August 1628 in Dutch was found and taken (Versteeg, 1904). `firstministerofd00mich` (1858) is English only. Correction (follow-up): found in Dutch in the Kerkhistorisch Archief I (Amsterdam, 1857), archive.org `bub_gb_oLwnAAAAYAAJ`, letter at host lines 17975-18619; vendored.
- **Alline, Two Mites (Halifax, 1781; Dover, 1804) and the Liverpool sermon (1782):** archive.org title, creator and subject searches and guessed ids; none. Scott's answer of 1784 (taken) quotes Two Mites at length. Correction (follow-up): both Liverpool sermons of 1782 are on archive.org as `cihm_90803` and `cihm_90802`, under mislabelled records (an address of 1919, a pamphlet of 1916), and on Canadiana with correct records; vendored. Two Mites stays not found here.
- **Occom, A Choice Collection of Hymns and Spiritual Songs (1774):** not found; `divinehymnsorsp00occogoog` and `divinehymnsorspi00smit` are Divine Hymns of 1803, a different book. Occom's own writings on archive.org are only the sermon of 1788, already held; `indianpreacherin00rich` is 1933.
- **A Mohawk prayer book of 1769:** not found (1715 and 1787 found).
- **Makemie's Narrative in the 1707 print:** `narrativeofnewun00make` is an incomplete later reprint (it starts at p. 9 with "Vol. IV.—No. 4"); Force's 1846 reprint was taken.

## Scans passed over, and why

- Photo-reprints and later facsimiles: `tractsotherpaper04forc` (Peter Smith), `historicalcollec0045perr` (1969), `recordsofsalemwi0000unse` and `00012unse` (1969, 1972), the 1954 Guilday, the 1976 Mayhew facsimile (`indianconvertsor00mayh`), the 1999 Ayer Gookin (`archaeologiaamer0000unse`), the 1890 Remarkable Providences.
- Scans with later matter at the head: `selectionsfrompu00nova` (a microfilm form of 1977), the umich Perry scans (Xerox front matter of 1967), the Smithsonian Wonders and Remarkable Providences (modern plates).
- Scans labelled against photocopying, or without a readable title page: Hodge `constitutionalhih00hodg`, `constitutionalh02hodg`, the Columbia Part I copy; Hodge `pt1constitutionalhhodguoft` is the 1851 reissue. Correction (follow-up): the label on the Columbia copies is a red handling stamp, "BRITTLE DO NOT PHOTOCOPY", a care label on fragile books, not a rights notice, and no reason to pass a scan over (the same stamp is on the Guilday and Coetus copies taken).
- Later editions where the first is open: Baird's second edition (`collectionofacts00bair`, 1858/59); Alline's Hymns of 1802.
- Every microfilm or microfiche scan taken (`bim_`, `cihm_`) had its last page image read: none carries a notice against reproduction.

## Located and not taken

The Mohawk prayer book of 1715 (`ayer_421_m815_c54_1715`); Aupaumut's Narrative of an Embassy (1827, `memoirshistoric06penngoog`, p. 61); `collectionsv1mass` (the 1859 reprint of the Massachusetts Historical Society's Collections vol. I); Gosselin, Vie de Mgr de Laval (1890, `viedemgrdelavalp01gossuoft`, `02gossuoft`); Twitchell, The Spanish Archives of New Mexico (1914, `spanisharchiveso01twituoft`, `02twituoft`); Twitchell, Leading Facts of New Mexican History (1911); Greene, The Development of Religious Liberty in Connecticut (1905, `developmentofre00gree`); the 1787 Hallesche Nachrichten (`nachrichtenvonde00schu`, `02schu`); Dowden (1884, `annotatedscottis00dowd`) and Overton (1902, `nonjurorstheirli00overrich`), left for batch 3, which has since brought both in; the Relations' index, vols. 72-73; the documentos-para-la-historia-de-mexico 4a serie volumes (`documentosparal03` to `06unkngoog`), which hold no New Mexico text. Follow-up: the 1715 prayer book is now vendored.

## Files and word counts

Words counted on the host text kept (below the header).

- `akins_selections-from-the-public-documents-of-nova-scotia_1869.txt`: 287197
- `alline-henry_hymns-and-spiritual-songs_1797.txt`: 80849
- `alline-henry_life-and-journal_1806.txt`: 87145
- `alline-henry_sermon-preached-at-port-midway_1783.txt`: 17850
- `american-antiquarian-society_archaeologia-americana-v2-with-gookin-doings-and-sufferings-of-the-christian-indians_1836.txt`: 215177
- `apess-william_eulogy-on-king-philip_1836.txt`: 16866
- `apess-william_experiences-of-five-christian-indians-of-the-pequod-tribe_1833.txt`: 22312
- `apess-william_indian-nullification-marshpee_1835.txt`: 54030
- `apess-william_son-of-the-forest_1829.txt`: 49541
- `baird-samuel_collection-of-the-acts-deliverances-and-testimonies-presbyterian_1856.txt`: 527827
- `baltimore-plenary-council-ii_acta-et-decreta-lat_murphy1868.txt`: 158350
- `baltimore-plenary-council-iii_acta-et-decreta-lat_1886.txt`: 124706
- `baltimore-provincial-councils_concilia-provincialia-1829-1849-lat_murphy1851.txt`: 68408
- `bayly-lewis_practice-of-piety-manitowompae-pomantamoonk-wam_eliot1685.txt`: 89078
- `beardsley_life-and-correspondence-of-samuel-seabury_1881.txt`: 160532
- `burr_narratives-of-the-witchcraft-cases-1648-1706_1914.txt`: 191017
- `casgrain_un-pelerinage-au-pays-d-evangeline-fra_1887.txt`: 99328
- `church-of-england_book-of-common-prayer-in-mohawk-and-english-moh-eng_brant1787.txt`: 104714
- `documentos-para-la-historia-de-mexico_serie3-t1-spa_1856.txt`: 402441
- `dwight-timothy_travels-in-new-england-and-new-york-v1_1821.txt`: 186246
- `dwight-timothy_travels-in-new-england-and-new-york-v2_1821.txt`: 187520
- `dwight-timothy_travels-in-new-england-and-new-york-v3_1822.txt`: 194761
- `dwight-timothy_travels-in-new-england-and-new-york-v4_1822.txt`: 188933
- `episcopal-church-usa_journals-of-the-general-conventions-1784-1814_bioren1817.txt`: 164844
- `force_tracts-and-other-papers-v4-with-makemie-narrative-of-a-new-and-unusual-american-imprisonment_1846.txt`: 232729
- `german-reformed-coetus-of-pennsylvania_minutes-and-letters-1747-1792_1903.txt`: 165874
- `guilday_life-and-times-of-john-carroll-v1_1922.txt`: 189255
- `guilday_life-and-times-of-john-carroll-v2_1922.txt`: 198275
- `hackett_revolt-of-the-pueblo-indians-of-new-mexico-in-1680_texas-quarterly1911.txt`: 24224
- `hallesche-nachrichten_nachrichten-von-den-vereinigten-deutschen-evangelisch-lutherischen-gemeinen-v1-deu_mann-schmucker1886.txt`: 528148
- `hallesche-nachrichten_nachrichten-von-den-vereinigten-deutschen-evangelisch-lutherischen-gemeinen-v2-deu_mann-schmucker1895.txt`: 513128
- `hallesche-nachrichten_reports-of-the-united-german-evangelical-lutheran-congregations-v1_schaeffer1882.txt`: 116140
- `harbaugh_life-of-rev-michael-schlatter_1857.txt`: 95710
- `hening_statutes-at-large-of-virginia-v2_1823.txt`: 237634
- `hodge_constitutional-history-of-the-presbyterian-church-pt1_1839.txt`: 86792
- `hodge_constitutional-history-of-the-presbyterian-church-pt2_1840.txt`: 166957
- `jesuit-relations_thwaites-v41-fra-eng_1896-1901.txt`: 63931
- `jesuit-relations_thwaites-v42-fra-eng_1896-1901.txt`: 76993
- `jesuit-relations_thwaites-v43-fra-eng_1896-1901.txt`: 85921
- `jesuit-relations_thwaites-v44-fra-eng_1896-1901.txt`: 82772
- `jesuit-relations_thwaites-v45-fra-eng_1896-1901.txt`: 68949
- `jesuit-relations_thwaites-v46-fra-eng_1896-1901.txt`: 82949
- `jesuit-relations_thwaites-v47-fra-eng_1896-1901.txt`: 83856
- `jesuit-relations_thwaites-v48-fra-eng_1896-1901.txt`: 74913
- `jesuit-relations_thwaites-v49-fra-eng_1896-1901.txt`: 70879
- `jesuit-relations_thwaites-v50-fra-eng_1896-1901.txt`: 79998
- `jesuit-relations_thwaites-v51-fra-eng_1896-1901.txt`: 74299
- `jesuit-relations_thwaites-v52-fra-eng_1896-1901.txt`: 70598
- `jesuit-relations_thwaites-v53-fra-eng_1896-1901.txt`: 84069
- `jesuit-relations_thwaites-v54-fra-eng_1896-1901.txt`: 82420
- `jesuit-relations_thwaites-v55-fra-eng_1896-1901.txt`: 85253
- `jesuit-relations_thwaites-v56-fra-eng_1896-1901.txt`: 83249
- `jesuit-relations_thwaites-v57-fra-eng_1896-1901.txt`: 93758
- `jesuit-relations_thwaites-v58-fra-eng_1896-1901.txt`: 79643
- `jesuit-relations_thwaites-v59-fra-eng_1896-1901.txt`: 91105
- `jesuit-relations_thwaites-v60-fra-eng_1896-1901.txt`: 91617
- `jesuit-relations_thwaites-v61-fra-eng_1896-1901.txt`: 75156
- `jesuit-relations_thwaites-v62-fra-eng_1896-1901.txt`: 78973
- `jesuit-relations_thwaites-v63-fra-eng_1896-1901.txt`: 87329
- `jesuit-relations_thwaites-v64-fra-eng_1896-1901.txt`: 78903
- `jesuit-relations_thwaites-v65-fra-eng_1896-1901.txt`: 77482
- `jesuit-relations_thwaites-v66-fra-eng_1896-1901.txt`: 103301
- `jesuit-relations_thwaites-v67-fra-eng_1896-1901.txt`: 99110
- `jesuit-relations_thwaites-v68-fra-eng_1896-1901.txt`: 95148
- `jesuit-relations_thwaites-v69-fra-eng_1896-1901.txt`: 90320
- `jesuit-relations_thwaites-v70-fra-eng_1896-1901.txt`: 91149
- `jesuit-relations_thwaites-v71-fra-eng_1896-1901.txt`: 97775
- `jones-peter_life-and-journals-of-kahkewaquonaby_1860.txt`: 148218
- `juchereau_histoire-de-l-hotel-dieu-de-quebec-fra_1751.txt`: 126837
- `la-tour-bertrand_memoires-sur-la-vie-de-m-de-laval-fra_1761.txt`: 69422
- `leo-xiii_great-encyclical-letters_benziger1903.txt`: 206090
- `lutheran-ministerium-of-pennsylvania_documentary-history-1748-1821_1898.txt`: 221213
- `massachusetts-historical-society_collections-ser1-v1-v2-with-gookin-historical-collections-of-the-indians_1806.txt`: 274371
- `mather-cotton_wonders-of-the-invisible-world-with-increase-mather-further-account_smith1862.txt`: 88061
- `mather-increase_cases-of-conscience-concerning-evil-spirits_1693.txt`: 23786
- `mather-increase_order-of-the-gospel_1700.txt`: 38310
- `mather-increase_remarkable-providences-essay-for-the-recording-of-illustrious-providences_offor1856.txt`: 101178
- `mayhew-experience_indian-converts_1727.txt`: 138589
- `mcdonnold_history-of-the-cumberland-presbyterian-church_1888.txt`: 267078
- `meyer-jacob_church-and-state-in-massachusetts-1740-1833_1930.txt`: 83262
- `new-york-state-historian_ecclesiastical-records-state-of-new-york-v1_1901.txt`: 306077
- `new-york-state-historian_ecclesiastical-records-state-of-new-york-v2_1901.txt`: 288479
- `new-york-state-historian_ecclesiastical-records-state-of-new-york-v3_1902.txt`: 432127
- `new-york-state-historian_ecclesiastical-records-state-of-new-york-v4_1902.txt`: 402154
- `new-york-state-historian_ecclesiastical-records-state-of-new-york-v5_1905.txt`: 384347
- `new-york-state-historian_ecclesiastical-records-state-of-new-york-v6_1905.txt`: 378716
- `norton-john_gospel-according-to-saint-john-mohawk-moh_1818.txt`: 40210
- `perry_historical-collections-american-colonial-church-v1-virginia_1870.txt`: 258813
- `perry_historical-collections-american-colonial-church-v2-pennsylvania_1871.txt`: 253759
- `perry_historical-collections-american-colonial-church-v3-massachusetts_1873.txt`: 294777
- `perry_historical-collections-american-colonial-church-v4-maryland_1878.txt`: 205461
- `perry_historical-collections-american-colonial-church-v5-delaware_1878.txt`: 59108
- `presbyterian-church-usa_records-1706-1788_1841.txt`: 314747
- `quebec-bishops_mandements-lettres-pastorales-et-circulaires-v2-fra_tetu-gagnon1888.txt`: 187430
- `quebec-bishops_mandements-lettres-pastorales-et-circulaires-v3-fra_tetu-gagnon1888.txt`: 194953
- `quebec-bishops_mandements-lettres-pastorales-et-circulaires-v4-fra_tetu-gagnon1888.txt`: 240074
- `saint-vallier_estat-present-de-l-eglise-et-de-la-colonie-francoise-fra_1688.txt`: 35439
- `saint-vallier_estat-present-de-l-eglise-et-de-la-colonie-francoise-fra_1856.txt`: 35148
- `saunders_history-of-the-baptists-of-the-maritime-provinces_1902.txt`: 230616
- `schlatter-michael_getrouw-verhaal-van-den-waren-toestant-nld_1751.txt`: 30001
- `scott-jonathan_brief-view-of-the-religious-tenets-two-mites_1784.txt`: 136907
- `shea_history-of-the-catholic-church-in-the-united-states-v1_1886.txt`: 209494
- `shea_history-of-the-catholic-church-in-the-united-states-v2_1888.txt`: 208803
- `shea_history-of-the-catholic-church-in-the-united-states-v3_1890.txt`: 202411
- `shea_history-of-the-catholic-church-in-the-united-states-v4_1892.txt`: 192208
- `shepard-thomas_sincere-convert-sampwutteahae-quinnuppekompauaenin-wam_1689.txt`: 35125
- `shortt-doughty_documents-relating-to-the-constitutional-history-of-canada-1759-1791_1907.txt`: 525020
- `stiles-ezra_literary-diary-v1_dexter1901.txt`: 289723
- `stiles-ezra_literary-diary-v2_dexter1901.txt`: 239582
- `stiles-ezra_literary-diary-v3_dexter1901.txt`: 273237
- `thorpe_federal-and-state-constitutions-v1_1909.txt`: 355635
- `thorpe_federal-and-state-constitutions-v3_1909.txt`: 371786
- `versteeg_manhattan-in-1628-michaelius-letter-nld-eng_1904.txt`: 44717
- `vetancurt_teatro-mexicano-chronica-de-la-provincia-del-santo-evangelio-spa_1697.txt`: 250885
- `wheelock-eleazar_plain-and-faithful-narrative-of-the-indian-charity-school_1763.txt`: 12509
- `white-william_memoirs-of-the-protestant-episcopal-church_1820.txt`: 128111
- `woodward_records-of-salem-witchcraft-v1_1864.txt`: 67094
- `woodward_records-of-salem-witchcraft-v2_1864.txt`: 70861
- `zeisberger_diary-v1_bliss1885.txt`: 185303
- `zeisberger_diary-v2_bliss1885.txt`: 199940

Total: 120 files, 19174558 words.

## Follow-up (2026-12-04)

The follow-up to the independent review searched archive.org (advanced search, item metadata, djvu.txt and page images), Canadiana (record pages and full-document PDFs), Google Books (refused: 429, and the API's quota at 0), the Deutsche Digitale Bibliothek and the Munich digital collections (no usable search to this client) and ANNO (connection broken). Each file below was fetched twice and the two downloads compared byte for byte; each byte count equals the size archive.org lists. The record is in `CFT-Wants.md`, batch 2, "Follow-up".

Words counted on the host text kept (below the header).

- `alline-henry_sermon-on-a-day-of-thanksgiving-preached-at-liverpool_1782.txt`: 13240
- `alline-henry_sermon-preached-to-a-religious-society-of-young-men-in-liverpool_1782.txt`: 8768
- `boudinot-elias_address-to-the-whites_1826.txt`: 4552
- `carroll-john_address-to-the-roman-catholics-of-the-united-states_worcester1785.txt`: 38767
- `cherokee-nation_constitution-of-the-cherokee-nation-chr-eng_1828.txt`: 8274
- `church-of-england_morning-and-evening-prayer-litany-catechism-in-mohawk-moh-eng_bradford1715.txt`: 25225
- `claus-daniel_primer-for-the-use-of-the-mohawk-children-moh-eng_1781.txt`: 10666
- `cusick-david_sketches-of-ancient-history-of-the-six-nations_1827.txt`: 13701
- `dollier-de-casson_histoire-du-montreal-1640-1672-fra_1871.txt`: 69276
- `eekhof_bastiaen-jansz-krol-krankenbezoeker-kommies-en-kommandeur-van-nieuw-nederland-nld_1910.txt`: 38194
- `hackett_causes-for-the-failure-of-otermins-attempt-to-reconquer-new-mexico_1917.txt`: 5205
- `kist-moll_kerkhistorisch-archief-v1-with-michaelius-letter-to-smoutius-nld_1857.txt`: 435423
- `le-clercq-chrestien_nouvelle-relation-de-la-gaspesie-fra_1691.txt`: 79252
- `le-clercq-chrestien_premier-etablissement-de-la-foy-dans-la-nouvelle-france-t1-fra_1691.txt`: 89005
- `le-clercq-chrestien_premier-etablissement-de-la-foy-dans-la-nouvelle-france-t2-fra_1691.txt`: 63226
- `mohawk-hymns_collection-of-hymns-for-native-christians-of-the-mohawk-language-moh-eng_collord1829.txt`: 34283
- `muhlenberg-henry-melchior_selbstbiographie-1711-1743-deu_germann1881.txt`: 84737
- `norton-john_gospel-according-to-saint-john-mohawk-moh-eng_1804.txt`: 40121
- `old-santa-fe_magazine-v3-with-hackett-otermin-attempt-to-reconquer-new-mexico_1916.txt`: 185641
- `propagation-de-la-foi_annales-de-l-association-t1-fra_1827.txt`: 149501
- `propagation-de-la-foi_annales-de-l-association-t4-fra_1830.txt`: 212502
- `propagation-de-la-foi_annales-de-l-association-t7-fra_1834.txt`: 195290
- `southwestern-historical-quarterly_v16-no2-with-hackett-retreat-of-the-spaniards-from-new-mexico-pt1_1912.txt`: 46454
- `southwestern-historical-quarterly_v16-no3-with-hackett-retreat-of-the-spaniards-from-new-mexico-pt2_1913.txt`: 44266
- `texas-state-historical-association_quarterly-v15-no2-with-hackett-revolt-of-the-pueblo-indians_1911.txt`: 34185
- `ursulines-de-quebec_les-ursulines-de-quebec-depuis-leur-etablissement-t1-fra_1863.txt`: 201575
- `ursulines-de-quebec_les-ursulines-de-quebec-depuis-leur-etablissement-t2-fra_1864.txt`: 132554
- `ursulines-de-quebec_les-ursulines-de-quebec-depuis-leur-etablissement-t3-fra_1866.txt`: 144938
- `ursulines-de-quebec_les-ursulines-de-quebec-depuis-leur-etablissement-t4-fra_1866.txt`: 136660
- `zeisberger_essay-of-a-delaware-indian-and-english-spelling-book-del-eng_1776.txt`: 28790

Total: 30 files, 2574271 words.
