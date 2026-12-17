# Church Family Tree wants — the Library's list

**Charter (Mark, 2026-11-10):** "launch a library thread that is patterned after previous threads with
full research, organization and render abilities to find the sources you need, public domain in any
language we can find it."

One list of texts the tree's workers need, each tied to the entry or gap it serves. A want is filled
only when the text is vendored in `cic/texts/` with rights read from the host and the title page, and
shelved in `cic/corpus-map/`. Rights rows live in `Build/worlds/_cross-world/download-queue-seed.yaml`.
The page for Mark renders this list (https://claude.ai/artifact/RTJ2uXC4rjqKEguvt4UiDP); this file is the record.

States: **filled** (vendored and shelved) · **held already** (in the Library unused; now shelved) ·
**located** (found and rights clear, not vendored) · **none survives** (no own text exists, so no
search can fill it) · **not found** (searched; where is said) · **queued** (a later batch).

## Tally of vendoring batches, from 2026-11-15

One line per batch that vendored texts. Each batch's own section below holds its rows and cautions; its Open-Gaps entry holds what it left owed.

| date | batch | texts | pull request | Open-Gaps |
|---|---|---|---|---|
| 2026-11-15 | Eras 4-5, third fill | 7 | #1686 | 286 |
| 2026-11-15 | Era 9, batch 1 (the major person rows) | 99 | #1687 | 287 |
| 2026-11-15 | Era 10, batch 1 | 94 | #1689 | 290 |
| 2026-11-15 | Era 8, batch 1 (the global files) | 30 | #1690 | 291 |
| 2026-11-15 | Era 9, batch 2b (Britain, Europe, North America) | 61 | #1693 | 293 |
| 2026-11-15 | Era 10, batch 2 (Africa, Oceania, the Orthodox and Oriental churches) | 71 | #1695 | 295 |
| 2026-11-15 | Era 9, batch 2a (Africa, Asia, Oceania, Latin America, the Caribbean, the Eastern churches) | 71 | #1697 | 294 |
| 2026-11-15 | Era 8, batch 2 (British Isles and Methodists, North America, Catholic Europe) | 37 | #1698 | 298 |
| 2026-11-16 | Era 9, the located volumes | 27 | #1699 | 299 |
| 2026-11-16 | Era 10, batch 2b, the periodicals | 45 | #1704 | 300 |
| 2026-12-04 | Eras 7 to 9 sweep, batch 1 (the Separatists and early New England) | 49 | #1907 | 497 |
| 2026-12-04 | Eras 7 to 9 sweep, batch 1 follow-up (the independent review's finds) | 5 | batch 1 follow-up pull request | 498 |
| 2026-12-04 | Eras 7 to 9 sweep, batch 3 (Western and Northern Europe, eras 8 and 9) | 188 | batch 3 pull request | 499 |
| 2026-12-04 | Eras 7 to 9 sweep, batch 3 follow-up (the independent review's finds; one batch 3 file retired) | 11 | batch 3 follow-up pull request | 502 |
| | **Total** | **746** | | |

## Batch 1 — the later-worlds people gate (Open-Gaps 164, 2026-11-10)

Source: `Build/Ministry/Operations/Audits/2026-11-10_later-worlds-people/final_rows.json`. Each held
person failed "own words held" (answer C). The want is a text written by them or issued in their name.

| person | want | state | file(s) | unblocks |
|---|---|---|---|---|
| Pamphilus of Caesarea | Apology for Origen, Book I (Rufinus's Latin) | filled | `pamphilus_apologia-pro-origene-rufinus-lat_lommatzsch1846.txt`; second witness `origen_opera-omnia-t7-pamphilus-apologia-pg17-grc-lat_migne1857.txt` | The Apology itself is now held. Mark's question B (a book written jointly with Eusebius) still decides whether it counts. |
| Heraclius | The Ecthesis (638) | held already | `mansi_sacrorum-conciliorum-collectio-tomus-10-lat_welter-facsimile1901.txt`, lines about 100110-100680 (Lateran 649, Secretarius III) | A document issued in his name is now on his home shelf, so the own-words test is met. The count passed already. He can be built. |
| Francis of Assisi | Rule, Testament, letters, Canticle | filled | `francis-assisi_writings-of-saint-francis_robinson1906.txt`; `francis-assisi_opuscula-lat_quaracchi1904.txt` | Own words are held. He is still a founder, so Mark's question A decides. |
| Bonaventure | writings of his own | filled | `bonaventure_life-of-saint-francis-legenda-maior_salter1904.txt`; `bonaventure_tria-opuscula-breviloquium-itinerarium-de-reductione-lat_quaracchi1911.txt` | Own words are held, he founded nothing, and the count passed. He can be built. |
| Priscillian | the Wurzburg tractates | filled | `priscillian_quae-supersunt-lat_schepss1889-csel18.txt` | Own words are held. He is still a founder, so question A decides. |
| Mani | text of his own in Manichaean transmission | not found | Searched archive.org for Müller 1904, the Turfan Estrangelo fragments: not there (HathiTrust is behind a browser check). The Kephalaia (1935-1940) and the Psalm-book (1938) are too late. Augustine's quotations of the Fundamental Epistle (CSEL 25, 1891) are an opponent's quotations. | Nothing. He is a founder anyway. |
| Kaleb | an inscription in his name | not found | Littmann, Deutsche Aksum-Expedition IV (1913), read: it has no Kaleb inscription. Nothing else before 1931 was found. | Nothing. |
| Valdes of Lyon | his profession of faith (c. 1180) | not found | No printing before Dondaine (1946, not public domain) was found on archive.org; Müller 1886 read. | Nothing. |
| Mesrop Mashtots | a work of his own | none survives | No extant work of his own is known; Koriun's Life is about him. | Nothing. |
| Paul of Samosata, Basilides, Valentinus, Maximilla | words of their own | none survives in their own transmission | Only opponents' quotations survive. Valentinus's Gospel of Truth is a 1950s find of disputed authorship. | Nothing. |
| Hilarion of Gaza | words of his own | none survives | Jerome's Life is about him. | Nothing. |
| Johannes Tauler | writing of his own | none survives | His sermons survive as his hearers' notes. Vetter (1910) prints the same notes. | Nothing. |

Located, not vendored: Bonaventure, Opera omnia VIII (Quaracchi 1898), the Latin Legenda maior
(seed row, `not-yet-downloaded`).

## Batch 1 — Library defects (Open-Gaps 165 and 152)

| defect | fix |
|---|---|
| Hippolytus's Refutation shelved as Montanism's own voice | Role set to `context` on `montanism-the-new-prophecy` and on `ebionite-nazoraean-current`, which had the same fault. It stays `tradition` on `roman-church-third-century`, Hippolytus's own church. |
| Nikodemos's Synaxaristes on the 1453-1650 shelf | Removed from `orthodoxy-under-the-ottomans-parish-millet-and-n`; it stays on the 1650-1821 and Kollyvades shelves. The Pedalion (1800) had the same fault; it was moved in batch 2. |
| PO17 described as Petit's Florence documents | The row was right but named the whole volume. Loci now give line ranges: the Lives at 156-17448, Petit's Mark of Ephesus at 17449-49934, the Arabic Synaxary from 49935. |
| The Brosset file is the Introduction volume | The file header now says so. The two chronicle-voice rows are replaced by one `context` row for Brosset's study. The chronicle text itself is a new want (batch 2). |
| "Whole file" loci on multi-work volumes | Fixed for PO17. The general pass (707 staging files say "whole") is batch 2: Langlois's sections, the anf volumes, the PO fascicules. |
| People rows' `year`; the Ephrem alias | The census owner's, not the Library's. Passed on. |
| Busch's Chronicon Windeshemense (ruling 6) | `tradition` on the Devotio Moderna shelf. |
| Love's Mirror | Added as `tradition` on `carthusians-later-middle-ages` (a new shelf). The earlier rows stay as they were. |
| Bell, Part II (the Melitian papyri) | Added as `tradition` on `melitian-schism` (a new shelf). The `desert` row stays: see the open questions. |
| Simeon of Beth Arsham (ruling 5) | Already on the Syriac Orthodox shelf, inside the John of Ephesus and Zachariah rows. No move was needed. |
| Theophilus row to II.1 | Not done: "may move" is a census question, not a Library one. |

### The two cross-world moves (Mark, 2026-11-10: "take both recommendations")

1. Bell 1924, Part II: the row stays on the `desert` shelf, now as `context`. The `melitian-schism`
   row stays `tradition` (batch 2). The M9 gate keeps every desert source record on desert's own
   shelf, and Mark's rule allows it: "if the source is consurant of past and they could likcly know it
   they can point to it".
2. The Pedalion (1800): off the 1453-1650 shelf (batch 2), once data release 32 (#1578) had moved
   the census person row for Nikodemos onto the Philokalia rows. It stays on the 1650-1821 and
   Kollyvades shelves.

## Batch 2 — the eras 8-9 holds (`CiC_Step0_Eras8-9_GlobalSweep_V1_0.md`)

Each row was held "for sources", that is, for a dated primary text. Where the tree entry a text
serves does not exist yet, its shelf row is `needs-ruling` on the nearest existing entry, as the
intake rule says.

| hold | want | state | file(s) | unblocks |
|---|---|---|---|---|
| ME-20, the Tolstoyans | Tolstoy's own writings before 1906 | filled | `tolstoy_what-i-believe_popoff1885.txt`; `tolstoy_kingdom-of-god-is-within-you-v1_garnett1894.txt` (vol. I of II) | The Section A ruling now has its dated text. |
| ME-6, the spiritual Christians | the Dukhobors' and Molokans' own texts | filled for the Dukhobors | `dukhobors_zhivotnaia-kniga-dukhobortsev-rus_bonch-bruevich1909.txt` | The Section A ruling for the Dukhobors. The Molokans were not found. |
| RV-7, the Transylvanian Unitarians | a dated own-voice text of the church | filled (no shelf yet, see batch 3) | `ferencz_short-account-of-the-unitarian-church-of-hungary_1907.txt`; `ferencz_unitarius-kis-tukor-hun_1875.txt` | RV-7, and the living mark graded none (Open-Gaps 162). |
| AP7, Thrissur | the 1861 and 1874 Chaldean bishops | filled, plus one held already | `mackenzie_christianity-in-travancore_1901.txt`; Whitehouse 1873, held already, now shelved | AP7's line, with the link to the Chaldean entry. |
| AP15, Korea | Catholic and Protestant own-voice texts | filled | `dallet_histoire-de-l-eglise-de-coree-t1-fra_1874.txt`, `-t2-`; `korean-repository_v3-1896_seoul1896.txt`; `underwood_call-of-korea_1908.txt` | The Korean Catholic entry gets its history, and AP15 gets dated Protestant sources. Underwood is shelved on korean-protestantism-twentieth-century, tradition. |
| AP12, Australia and New Zealand | a chaplain's or bishop's own words | filled in part | `marsden_life-and-work-of-samuel-marsden_jb-marsden1913.txt` | AP12 has Marsden's own letters. Ullathorne (1837) exists only as a 1963 facsimile, so its rights are unclear. Lang (1834) is located, not vendored. |
| AP11, the Peking mission | the mission's own history | filled to 1808 | `adoratskii_pravoslavnaia-missiia-v-kitae-vyp1-1685-1745-rus_1887.txt`, `-vyp2-1745-1808-` | AP11 to 1808. No issue covering 1808-1906 was found. |
| LA8-6, Haiti | before 1804; Holly after 1860 | filled | `moreau-de-saint-mery_description-partie-francaise-saint-domingue-t1-fra_1797.txt`, `-t2-`; `spirit-of-missions_v39-1874-12-haiti-triennial-report_1874.txt` | Both of LA8-6's lines. A period printing of the 1860 Concordat was not found. |
| LA8-8, Cuba and Puerto Rico | a dated church document | filled | `claret_apuntes-regimen-de-la-diocesis-santiago-de-cuba-spa_1863.txt` | LA8-8. |
| LA8-9, the Bethlemites | the founder's Life, the order's constitutions | filled | `montalvo_vida-admirable-pedro-de-san-jose-betancur-spa_1683.txt`; `garcia-de-la-concepcion_historia-bethlehemitica-spa_1723.txt` | LA8-9. |
| LA8-10, Cancuc and the Talking Cross | the movements' own documents | not found; the church's side found | `juarros_compendio-historia-ciudad-de-guatemala-t2-spa_1809.txt`; `garcia-pelaez_memorias-historia-reyno-de-guatemala-t2-spa_1852.txt` | Not unblocked: both are the Spanish side. No Cruzob or Cancuc text was found before 1931. |
| AF-8, West Africa 1650-1793 | Capitein, Quaque, Thompson | not found | Thompson 1758 is an image-only scan, with nothing readable. No printing of Capitein or Quaque before 1931 was found. | Nothing. |
| ME-4, Antioch after 1815 | a dated Orthodox statement | not found | The 1848 Encyclical was found only in a modern translation (CC BY-NC-ND), and Palmer 1853 does not hold it. Kimmel 1850 could not be downloaded. | Nothing yet. |
| ME-7, the Syriac Orthodox and Catholics | a source from inside the region | not found | Rabbath 1910 (Jesuit and consular papers) and Southgate 1856 (a visitor) are outsiders. Peter III's 1876-77 circulars are for Malabar. | Nothing yet. |
| ME-21, Rabinowitz | his own documents | located, not fetched | Delitzsch's Documente (1884-87) and Rabinowitz's sermons (1885) are full view on Google Books, but downloads were refused (HTTP 429). | Nothing yet. A retry by another route is queued. |
| RV-9, Kosmas the Aitolian | his Teachings before 1931 | not found | All printings found date from 1966 or later. | Nothing. |
| AP10, Hermano Pule | any dated primary | not found | archive.org only. A Spanish-language pass is queued. | Nothing. |
| AP13, Pai Mārire and Ringatū | a Māori source | not found | Only colonial and missionary accounts (Gudgeon 1879, Taylor 1868) were found, and they are hostile. nzetc.victoria.ac.nz blocked the search. | Nothing. |

## Batch 3 — the earliest named gaps (Open-Gaps 158), with two retries

The rule for gap texts: a text gets a shelf row only where an entry already covers its date. A text
for a stretch the tree has no entry for is vendored and listed here, and its shelf waits for the new
entry. A row placed on an entry that ends before the text was written is out of window, the fault
Nikodemos showed.

| gap or hold | state | file(s) | shelf | unblocks |
|---|---|---|---|---|
| The Roman Church, 604 to about 1049 | filled to about 891, with catalogues to about 1003 | `liber-pontificalis_texte-introduction-commentaire-t1-lat-fra_duchesne1886.txt`, `-t2-..._duchesne1892.txt` | none yet | Lives written in Rome inside the gap. Mirbt's Quellen (held) carries papal acts of the tenth and eleventh centuries. |
| The Latin church in the Frankish lands, 888 to about 1049 | filled | `regino-pruem_libri-duo-de-synodalibus-causis-lat_wasserschleben1840.txt` (about 906); `flodoard_annales-lat_lauer1905.txt` (919-966) | none yet | A visitation rule and a canon's annals from inside the gap. |
| Benedictine monasticism after 604 | filled | `cluny_recueil-des-chartes-t1-802-954-lat-fra_bernard-bruel1876.txt` | `cluniac-reform-monasticism`, tradition | Cluny's own charters from 910. |
| The Irish church, 1169 to today | filled | `four-masters_annals-of-the-kingdom-of-ireland-v3-1172-1378-gle-eng_odonovan1856.txt`; `synod-of-thurles_decreta-synodi-plenariae-hiberniae-lat_1851.txt` | none yet | Church annals 1172-1378, and the bishops' own decrees of 1850. |
| The Welsh church, 1282 to today | filled | `welsh-bible_y-beibl-cyssegr-lan-cym_morgan1588.txt`; `welsh-prayer-book_llyfr-gweddi-gyffredin-cym_1664.txt` | the English Reformation entry and the Restoration Church of England entry, tradition | The Welsh church's own Bible (1588) and Prayer Book (1664). The OCR is poor. |
| The Mozarabic community, 1031 to today | filled | `mozarabic-liturgy_missale-mixtum-pl85-lat_migne1862.txt`, `mozarabic-liturgy_breviarium-gothicum-pl86-lat_migne1862.txt`; `mozarabes-de-toledo_documentos-siglos-xii-xiii-v1-spa_gonzalez-palencia1926.txt` | the liturgy on `mozarabic-christianity`; the deeds have none yet | The rite's own texts, and the Toledo community's dated deeds of the twelfth and thirteenth centuries. Held already: Ferotin's Liber Mozarabicus Sacramentorum (1912). |
| Lerins, about 450 to today | filled | `lerins_cartulaire-de-l-abbaye-de-lerins-pt1-lat-fra_moris-blanc1883.txt`; `barralis_chronologia-sanctorum-insulae-lerinensis-lat_1613.txt` | none yet | The abbey's own charters from the eleventh century, and a monk's history of 1613. This bears on "The Lerins entry says the abbey has stood since about 410" (Open-Gaps, 2026-11-10). |
| The Church of Antioch after 312 | held already | Paul of Aleppo, Travels of Macarius (Belfour 1836), two volumes | on the Ottoman 1650-1821 shelf already | Antioch's own patriarch's journey, 1652-1660. |
| The Church of Jerusalem after 450 | filled | `mansi_sacrorum-conciliorum-collectio-tomus-11-lat_welter-facsimile1901.txt` (Sophronius, 634); `papadopoulos-kerameus_analekta-hierosolymitikes-stachyologias-t4-grc_1897.txt` (acts from 1670) | the Heraclian entry and the Ottoman 1650-1821 entry, tradition | Jerusalem's patriarchs in their own words. Held already: Dositheus's synod of 1672. |
| The Georgian church, 1245 to 1917 | filled in part | `brosset_histoire-de-la-georgie-pt2-histoire-moderne-livr2-fra_1857.txt` | none yet | Catholicoi's letters, charters and the exarchate to the nineteenth century. The 1856 first livraison was not found. |
| Judean desert and Sinai monasticism, 614 to today | filled | `antiochus-strategos_sack-of-jerusalem-614_conybeare1910.txt` | none yet | A Mar Saba monk's account from just after 614. Held already: the Life of George of Choziba. No Sinai document was found. |
| The Syriac Orthodox Church, 1300 to 1915 | not found | Only a list of later maphrians, in Lamy's Bar Hebraeus (held). The 1789 Bruns-Kirsch scan is unreadable. | none | Nothing yet. Wright's catalogue of Syriac manuscripts (dated colophons) is the next lead. |
| Arabic-speaking Chalcedonians, 1009 to 1724 | held already, plus one in part | Paul of Aleppo (held); `po18_patrologia-orientalis-t18-yahya-ibn-said-histoire-ara-fra_kratchkovsky-vasiliev1924.txt` | none yet | Paul of Aleppo answers the gap. Yahya's part after 1009 appeared in 1932, which is not public domain. |
| AP10, Hermano Pule | an account found | `montero-y-vidal_historia-general-de-filipinas-t3-spa_1895.txt` | Philippine Catholicism 1815-1906, context | A summary of Apolinario's own sworn declaration, inside a hostile history. |
| ME-21, Rabinowitz | still not fetched | Six full-view Google Books items (ids in the Decision-Log). Google refuses this host's downloads (HTTP 429 and its "sorry" page). No copy was found elsewhere. | | Mark or a browser session could fetch them. |

**Corrected from batch 2.** Ferencz (1875, 1907) had been shelved on the anti-Trinitarian entry
(1517-1650). That is out of window, so both rows are removed. The files stay listed under RV-7
until the entry for the church after 1660 exists.

## Batch 4 — the religious orders (Open-Gaps 158)

Eleven named gaps: the orders, and the Maronites. The Latin church has an entry for every stretch
after 1049: the Gregorian church (1049-1300), Avignon to Lateran V (1300-1517), the Tridentine church
(1517-1650), the ancien-regime church (1650-1815) and the long nineteenth century (1815-1906). An
order's own text is shelved as `tradition` on whichever of these covers its date of writing, as the
Compiegne Carmelites already were. The Orthodox Ottoman entries do the same for Athos. The Maronites
have no entry after 1517, so their text has no shelf yet.

| gap | state | file(s) | shelf | unblocks |
|---|---|---|---|---|
| Athonite monasticism after 1300 | filled | `athos-monasteries_haupturkunden-fur-die-geschichte-der-athoskloster-ger-grc_meyer1894.txt`; `dapontes_kepos-chariton-grc_sophocleous1880.txt`. Held already: Georgirenes (1678) | Meyer: the 1394 typikon on the hesychast entry, context, the documents of 1498-1574 on Ottoman 1453-1650, those of the 17th-18th centuries on Ottoman 1650-1821; Dapontes on Ottoman 1650-1821 | The Holy Mountain's own typika, patriarchal decrees and letters from 1394 to the Kollyva circulars, and a Xeropotamou monk's own book. Meyer's Greek OCR is garbled: second witness for the Greek. |
| The Carthusians after 1534 | filled | `chauncy-maurice_historia-aliquot-martyrum-anglorum-lat_1888.txt`; `chauncy-maurice_history-of-the-sufferings-of-eighteen-carthusians-in-england_1890.txt`; `carthusian-statutes_nova-collectio-statutorum-ordinis-cartusiensis-lat_1681.txt` | Chauncy on the Tridentine church; the statutes on the ancien-regime church | A London Carthusian's own account of 1535 (printed 1550), in Latin and a clean English; the order's statutes as gathered in 1681. Le Couteulx's Annales stop at 1420. |
| The Cistercians after 1300 | filled | `rance_de-la-saintete-et-des-devoirs-de-la-vie-monastique-t1-fra_1683.txt`, `-t2-`; `trappists_constitutions-and-usages-of-the-reformed-cistercians-of-la-trappe-eng-lat_1894.txt`. Held already: the Port-Royal acts (1724) | Rance on the ancien-regime church; the constitutions on the long nineteenth century | La Trappe's abbot in 1683, and the Trappists' own law of 1894. Not found: the 1718 Reglements. Located, not vendored: the Nomasticon Cisterciense (1664; garbled OCR). |
| The Maronites after 1517 | held already; a second scan added, no shelf (corrected in batch 5) | `duwayhi_tarikh-al-taifa-al-maruniyya-ara_shartuni189x.txt` | none yet | Patriarch al-Duwayhi's own history of his church (Beirut, 1890s). The OCR is garbled: second witness. Not found: the 1736 Synod of Mount Lebanon in a readable printing (the Zainati 1926 scan is unreadable), Anaissi's Bullarium. |
| The canons regular after 1246 | filled | `barnwell-priory_observances-in-use-at-barnwell-lat-eng_clark1897.txt`; `premonstratensian-statutes_statuta-renovata-ordinis-praemonstratensis-lat_1626.txt`. Held already: Thomas a Kempis's Chronicle of Mount St Agnes, Busch's Chronicon Windeshemense | Barnwell on the Gregorian church (written 1295-96); the statutes on the Tridentine church | An Augustinian priory's own customary, and the Premonstratensians' renewed statutes of 1626. Not found: Le Paige (1633). |
| The Order of Malta after 1291 | filled | `hospitallers_statuti-della-sacra-religione-di-s-giovanni-gierosolimitano-ita_bosio1589.txt` | the Tridentine church | The Order's own statutes after its chapter of 1584. Located, not vendored: Bosio's Istoria (1594-1602; 5-6.5 MB each), Vertot (1726), the Cartulaire general III-IV. |
| The Carmelites after 1300 | filled | `carmelite-general-chapters_acta-capitulorum-generalium-v1-1318-1593-lat_wessels1912.txt` | the chapters to 1513 on Avignon to Lateran V; those of 1524-1593 on the Tridentine church | The order's general chapters, 1318-1593. Located: Zimmerman's Monumenta (1907); the Speculum Carmelitanum (1680; garbled OCR). |
| The Franciscans after 1517 | filled | `de-luca-giovanni_annales-minorum-t18-1540-1553-lat_1740.txt`; `capuchin-constitutions_constitutiones-fratrum-minorum-capuccinorum-lat_1638.txt` | De Luca on the ancien-regime church (written 1740); the constitutions on the Tridentine church | The order's own annals for 1540-1553, and the Capuchins' own law. Located: Annales tomes XIX (1745) and XX (1794). Not found: Wadding's tome XVI, Boverius. |
| The Dominicans after 1300 | filled | `dominican-general-chapters_acta-capitulorum-generalium-v2-1304-1378-lat_reichert1899.txt`; `...-v6-1601-1628-lat_reichert1902.txt` | Avignon to Lateran V; the Tridentine church | The general chapters' acts, 1304-1378 and 1601-1628. Located: vols. V and VII. Vols. VIII-XII (after 1656) are not on archive.org. |
| The Jesuits after 1650 | filled | `jesuit-relations_thwaites-v36-fra-eng_1896-1901.txt` to `-v40-` (1650-1653); `lettres-edifiantes_memoires-de-la-chine-t19-fra_1781.txt`, `-t20-`, `-t22-` | the Society of Jesus 1650-1814 entry (new in data release 33); the China letters also on Chinese Catholicism 1650-1906 | The Jesuits' own reports from New France after 1650 and from Peking, 1717-1731. These also serve the church in New France after 1650. The two new entries came with data release 33, which landed while this batch was open; the rows went first to the ancien-regime church and were moved before merge. Located: Thwaites 41-46 (1654-1660). |
| The Discalced Carmelites after 1622 | filled | `brother-lawrence_practice-of-the-presence-of-god_allenson1906.txt`; `francisco-de-santa-maria_reforma-de-los-descalzos-t2-spa_1655.txt`. Held already: the Compiegne Carmelites (1836) | the ancien-regime church; Compiegne now also on the long nineteenth century | A Paris lay brother's own letters (1666-1691) and the order's own history (1655). The Reforma's OCR is fair to garbled: second witness. |

**Flagged, not changed.** One row already on main sits on an entry that ends before the text was
written: the Compiegne history (posthumous, 1836) on the ancien-regime church (to 1815). The row carries
a census story, so it stays, and this batch adds the long-nineteenth-century shelf beside it. Moving it
is the census owner's call. The Port-Royal acts, printed in 1724, were written in the 1660s, inside
their entry's window.

## Batch 5 — Rabinowitz, and the early modern mission and Eastern gaps

Data release 33 (eras 8-9) gave four of these gaps entries of their own: the St Thomas Christians
1665-1815, Kongo 1650-1881, Japan's hidden Christians 1650-1865 and Chinese Catholicism 1650-1906.
Their census entries cite texts the Library held but had not shelved there, so this batch shelves those
too. New France after 1650 and Ukrainian Orthodoxy after 1700 still have no entry of their own.

| gap or hold | state | file(s) | shelf | unblocks |
|---|---|---|---|---|
| ME-21, Rabinowitz | filled | `rabinowitz_documente-der-national-judischen-christglaubigen-bewegung-deu-heb_delitzsch1884-bodleian.txt` and `-harvard.txt` (two copies); `rabinowitz_fortgesetzte-documente-...-deu_delitzsch1885.txt`; `rabinowitz_neue-documente-selbstbiographie-und-predigten-deu_delitzsch1887.txt`; `rabinowitz_zwei-predigten-in-dem-gotteshause-bethlehem-in-kischinew-deu_delitzsch1885.txt` | none yet: ME-21 waits for its own row | The hold's "pre-1930 source opened raw": the congregation's Thirteen Theses, articles of faith and March 1884 declaration with their Hebrew originals; Rabinowitz's letters of 1884 (in German); his autobiography and sermons. Mark downloaded the five Google Books PDFs; they are cleared from `_intake/`. |
| ME-21, the Hebrew letters (Bikure ta'anah) | not found | — | — | Google's title is wrong for its item: it is the Fortgesetzte Documente, which prints Rabinowitz's letters only in German (one in his own German, the rest translated from his Hebrew). It has no Hebrew text. The Hebrew letters stay wanted. |
| The St Thomas Christians, 1665-1836 | filled, outsiders only | `paulinus-a-s-bartholomaeo_india-orientalis-christiana-lat_1794.txt`; `buchanan_christian-researches-in-asia_1811.txt`. Held already, now also shelved: Geddes (1694), Raulin (1745), Whitehouse (1873), Philipos (1869) | `st-thomas-christians-two-obediences`, context | A Carmelite's history (1794), which cites a Syriac letter of Mar Thoma VI and his own meeting with him in 1785, and Buchanan's visit of about 1806. No Puthenkoor text of its own was found. |
| The Kongo church after 1650 | filled from held texts, plus an outsider | `bentley_pioneering-on-the-congo-v1_1900.txt`, `-v2-`. Held already, now also shelved: Paiva Manso's documents after 1651, including letters of the Count of Soyo; Carli, Cavazzi, Merolla, Zucchelli | `kongo-christianity-after-1650`: Paiva Manso's later documents as tradition, the rest context | The Kongo court's own letters after 1650 were already held, on the earlier Kongo entry's shelf. No other Kongolese text was found. |
| Japan's hidden Christians, 1650-1865 | filled, mediated | `marnas_religion-de-jesus-ressuscitee-au-japon-t1-fra_1897.txt`, `-t2-` | `japans-hidden-christians` and `japanese-christianity-hidden-emergence-meiji`, context | The Urakami Christians' words to Petitjean in 1865, as he reported them. No orasho or Tenchi hajimari no koto printed before 1931 was found. |
| Chinese Catholics, 1650-1906 | outsider only | `launay_histoire-des-missions-de-chine-kouy-tcheou-t1-fra_1907.txt`. Held already, now also shelved: the Propaganda Collectanea (1907) | `chinese-catholicism-1650-1906`, context | A mission history that names its Chinese priests. Not found: a Chinese Catholic's own text (Andreas Ly's Journal, the 1803 Sichuan synod, Huang Bolu). |
| The church in New France after 1650 | filled | `quebec-bishops_mandements-lettres-pastorales-et-circulaires-v1-fra_tetu-gagnon1887.txt`; `marie-de-l-incarnation-quebec_lettres-t1-fra_richaudeau1876.txt`, `-t2-` | the mandements and tome II on the ancien-regime church; tome I on the New France mission entry (1610-1650); all tradition | The Quebec bishops' own pastoral letters from Laval (1659), and the Ursuline founder's own letters from 1639 to 1672. |
| Ukrainian Orthodoxy, 1700 to today | filled to the 1770s | `arkhiv-iugo-zapadnoi-rossii_ch1-t2-pravoslavie-v-zapadnoi-ukraine-xviii-rus_1864.txt`; `kiev-academy_akty-i-dokumenty-t1-ch2-1721-1750-rus_petrov.txt` | `russian-church-nikon-to-holy-synod` (1652-1815), tradition | The Orthodox clergy's letters of the 1760s and the Kyiv Academy's documents of 1721-1750. The Kyiv metropolis then lay inside the Russian Synodal church; no census entry is Ukrainian Orthodoxy after 1700 (logged as a census gap). Nothing after 1918 was found in print before 1931. |

**Corrected from batch 4.** Al-Duwayhi's history was already held: `duwayhi_tarikh-al-ta-ifa-al-maruniyya-ara_shartuni1890.txt`
(the Bibliotheca Alexandrina scan, October 2026), on the Maronite 1300-1517 shelf. Batch 4's holdings check
looked for "douaih" and "maron" and missed both spellings. Batch 4's file is a second scan of the same
edition. It is kept, and its header and registry entry now name the first scan, whose OCR reads the
preface date as June 1890. Neither scan is clean, and a clean witness is still wanted (Open-Gaps 179,
"a clean Duwayhi"). A re-check of the other twenty-six batch 4 files, by archive id and by title,
found no other duplicate.

## Batch 6 — Europe, 1650-1815 and after

Twenty-five files for ten named gaps of Open-Gaps 158. The batch 5 searchers found the candidates;
this batch re-read every host record and title page, matched every byte count, and compared each body
with the host text. Most of these traditions still have no entry after their first window, so many
files are vendored with no shelf until the entry exists.

| gap | state | file(s) | shelf | unblocks |
|---|---|---|---|---|
| The Transylvanian Unitarians after 1650 | filled | `kereszteny-magveto_kotet-1-hun_kriza-nagy1861.txt`; `unitarian-church-hungary_egyhazi-torveny-a-hazassagi-jogrol-hun_1889.txt`; `unitarian-church-hungary_fotanacs-jegyzokonyvei-1909-1913-hun_boros-csifo.txt` | the 1861 periodical and the 1889 marriage law on `transylvanian-unitarian-church-1660-1906`, tradition; the minutes of 1909-1913 no shelf (after 1906) | The church's own periodical, edited by two Kolozsvár Unitarian ministers, and its own marriage law. The minutes volume binds five sets (1909, 1910 twice, 1912, 1913); the host record names only the 1912 one. |
| The Hutterites after 1785 | outsider only | `wolkan_die-hutterer-deu_1918.txt` | `hutterite-brethren`, context | Wolkan's history to the American colonies, with Hutterite hymns of 1800 and 1849 from Russia in its appendix. The Fraktur OCR is poor. No insider print before 1931 was found. |
| The Waldensians after 1655 | filled | `arnaud_histoire-de-la-glorieuse-rentree-des-vaudois-fra_1880.txt`; `arnaud_glorious-recovery-by-the-vaudois_acland1827.txt`; `muston_israel-of-the-alps-v1_montgomery1866.txt` | Arnaud (both) no shelf; Muston on `the-waldensian-reformed-union` and `waldensians-in-the-alps`, context | The pastor and colonel's own history of the Return of 1689, in French and in Acland's English. The held Perrin volume's 1689 journal is garbled; Arnaud's 1880 text is clean. |
| The Schwenkfelders after 1650 | filled, two of three | `kriebel_genealogical-record-of-the-schwenkfelders_1879.txt`; `seipt_schwenkfelder-hymnology_1909.txt` | no shelf | The Society's family register built on its minister Heebner's record, and Christopher Schultz's chronicle on the 1762 hymn-book. Held back: `lehre-und-ordnungs-regeln` (the sacrament rules, drafted 1838, approved 1858): the upload carries a CC BY-NC-ND licence that does not say what it covers. A call for Mark. The 1762 hymnal itself was not found. |
| The Remonstrants after 1650 | filled | `limborch_compleat-system-of-divinity-v1_1702.txt`; `tideman_remonstrantsche-broederschap-biographische-naamlijst-nld_rogge1905.txt`; `heering_de-remonstranten-gedenkboek-nld_1919.txt` | Limborch no shelf; Tideman and the gedenkboek on `the-remonstrants-and-dort`, context | Limborch's system in English (the title page is missing from the scan, so its date and London imprint are the host's); the Brotherhood's own register of its ministers; its tercentenary essays. |
| The Nordic state churches after 1650 | outsider-leaning histories | `cornelius_svenska-kyrkans-historia-efter-reformationen-swe_1886.txt`; `helweg_den-danske-kirkes-historie-efter-reformationen-v1-dan_1851.txt`, `-v2-dan_1855.txt` | Cornelius and Helweg I on `scandinavian-reformation-kingdoms`, context; Helweg II no shelf | Church histories of Sweden to 1886 and Denmark to 1836. Helweg I's title page reads 1851 on the page image; the OCR says 1831 and the host 1854. Not found: the Church Law of 1686, Pontoppidan's Sandhed, Kingo, Brorson. |
| The Church of Scotland after 1650 | filled | `church-of-scotland_acts-of-the-general-assembly-1638-1842_church-law-society1843.txt`; `wodrow_history-of-the-sufferings-of-the-church-of-scotland-v3_burns1829.txt`; `boston_memoirs-of-the-life-time-and-writings_morrison1899.txt` | the Acts of 1638-1650 on `the-scottish-reformation-and-kirk`, tradition; the rest no shelf | The Assembly's own acts to 1842, with the 1842 Claim of Right; Wodrow's documents of 1679-1683; Boston's own memoir of 1730-1731, which its editor abridged and modernised. |
| English and Welsh Catholics after 1650 | filled in part | `milner_end-of-religious-controversy-part2_1818.txt`; `dodd_church-history-of-england-v4_tierney1841.txt`, `-v5_tierney1843.txt` | Milner on `catholic-church-long-nineteenth-century`, tradition; Dodd-Tierney on `recusant-english-catholicism`, the appendix documents as tradition and the history as context | Milner's own defence of the Catholic Church (1818; the title page reads 1818 on the page image, the OCR 1S16). Dodd-Tierney IV and V reach only 1631 and 1626, so they serve the recusant entry, not the gap after 1650. Kirk's Biographies was not found. |
| The French Reformed after 1787 | filled | `bersier_histoire-du-synode-general-de-l-eglise-reformee-t1-fra_1872.txt`; `vincent_du-protestantisme-en-france-fra_prevost-paradol1860.txt` | no shelf | The general synod of 1872, sitting by sitting; Samuel Vincent's book of 1829. Bersier attended as a Free Church delegate, not a member. |
| The Delaware Swedes after 1786 | filled to 1810 | `clay_annals-of-the-swedes-on-the-delaware_1835.txt`; `holy-trinity-wilmington_records-1697-1773_burr1890.txt` | `swedish-lutherans-of-new-sweden`: the congregations' documents and records to 1786 as tradition, Clay's history as context | The Wilmington congregation's own records from 1697, with vestry minutes to 1810, and the Wicaco wardens' notice of 1684 and the 1765 charter. The records after 1786 wait for an entry. |

**Marsden, the ruling asked for.** P2-G89c read the shelf rule rightly, by the date the letters were
written, not the date the book was printed. But the book's letters begin before 1815 (Parramatta,
26 October 1810; 7 October 1814; Christmas Day 1814), so the book now has two rows: the letters from
1815 on the Victorian Church of England, and those before 1815 on the Restoration and Georgian Church
of England. For the census owner: the Victorian entry's text quotes the two 1814 letters, which fall
before its window.

## Eras 1-3 (70-622): the Who scan's wanted sources and the council records

Twenty-five files for the eras 1-3 rows of `Build/Ministry/Operations/Audits/2026-11-12_wanted-sources-combined/Wanted_Sources.md`:
person rows 1-13, council rows 1-8, and Library-label correction 19. The search record is
`Build/Ministry/Operations/Audits/2026-11-15_library-eras1-3/Search_Log.md`. Every file has a printed imprint of 1930
or earlier, read on its title page. Every modern edition the audits named (Koenen and Römer, Perler, Thomson, Lang,
Dowsett, Schwartz) is in copyright or after 1930, and was replaced by an older public-domain edition or witness, or
reported not found. An Opus reviewer checked every rights row and twelve of the files in depth; its corrections
are in `R1_changes.md` beside the search log.

| want (Wanted Sources row) | state | file(s) | shelf |
|---|---|---|---|
| era 1 row 1 (Mani) | filled with later own texts and two outside witnesses | `manichaean-texts_tuerkische-manichaica-aus-chotscho-1-in-abhandlungen-preuss-akademie-1911-deu-oui_le-coq1911.txt`; `manichaean-texts_traite-manicheen-retrouve-en-chine-pt1-in-journal-asiatique-10-18-fra_chavannes-pelliot1911.txt`; `manichaean-texts_traite-manicheen-retrouve-en-chine-pt2-in-journal-asiatique-11-1-fra_chavannes-pelliot1913.txt`; `manichaean-texts_dr-steins-turkish-khuastuanift-in-jras-1911_le-coq1911.txt`; `mani_mani-seine-lehre-und-seine-schriften-fihrist-deu-ara_fluegel1862.txt`; `biruni_chronology-of-ancient-nations_sachau1879.txt` | manichaeism: the Manichaean texts tradition (the manuscripts are of the 8th-10th centuries); the Fihrist and al-Biruni context. The Cologne Codex, the Kephalaia and the Psalm-Book are in copyright. Müller's Turfan fragments (1904) were not found. |
| era 1 row 2 (Melito of Sardis) | not found | — | The Peri Pascha was first printed in 1940, so no public-domain edition exists. The old fragments are held (Otto 1872, Routh 1846). |
| era 1 row 3 (Ptolemy the Valentinian) | filled | `epiphanius_ancoratus-panarion-haer-1-33-gcs-bd1-grc_holl1915.txt` | valentinian-and-other-gnostic-christianities, tradition (the Letter to Flora) |
| era 1 row 4 (Paul of Samosata) | filled | `paul-samosata_paulus-von-samosata-fragmente-tu44-5-deu-grc_loofs1924.txt`; `paul-samosata_paul-de-samosate-etude-historique-fra-grc_bardy1923.txt` | antiochene-church-third-century, tradition (which fragments are his is disputed) |
| era 2 row 5 (Maron) | filled | `theodoret_opera-omnia-t3-historia-religiosa-pg82-grc-lat_migne1864.txt`; `nau_opuscules-maronites-pt1-syr-fra_1899.txt`; `nau_opuscules-maronites-pt2-syr-fra_1900.txt`; `naironus_dissertatio-de-origine-nomine-ac-religione-maronitarum-lat_1679.txt` | Theodoret's Historia religiosa on the Antiochene entry, tradition; its chapter on Maron on maronite-christianity, antecedent; Nau antecedent on maronite-christianity (date and John Maron's authorship disputed); Naironus none (no Maronite entry covers 1679). Held already: Duwayhi's history in Arabic. |
| era 2 row 6 (Gregory the Illuminator) | filled | `langlois_collection-historiens-armenie-tomes1-2-fra_1867-1869.txt`; `agathangelos_agathangelus-und-die-akten-gregors-von-armenien-grc-deu_lagarde1887.txt` | armenian-christianity-conversion-era, tradition (Agathangelos is usually dated after 451, its date not settled) |
| era 2 row 7 (Ezana of Aksum) | filled | `ezana_deutsche-aksum-expedition-bd4-inschriften-deu-gez-grc_littmann1913.txt`; `budge_history-of-ethiopia-nubia-and-abyssinia-v1_1928.txt` | aksumite-christianity, antecedent (the inscriptions are of the fourth century) |
| era 3 row 8 (Iakob Tsurtaveli) | not found | — | No text of the Martyrdom of Shushanik before 1931 was found in a usable scan. The Armenian version (Venice 1853) is on archive.org with unreadable OCR; not taken. |
| era 3 rows 9, 10 (Vachagan III; Movses Daskhurantsi); council 4 (Aghuen) | filled in part | `movses-daskhurantsi_beitraege-zur-albanischen-geschichte-deu_manandian1897.txt` | church-of-caucasian-albania, tradition (the canons of Aghuen in German). The whole History was not found before 1931. |
| era 3 row 11 (Sabas) | filled in Latin, possibly a paraphrase | `cyril-scythopolis_vita-sabae-in-surius-vitae-sanctorum-v12-december-lat_1880.txt` | chalcedonian-monasticism-judean-desert-and-gaza, context: the volume's heading says the Life may be Metaphrastes's reworking of Cyril. No readable Greek was found. |
| era 3 row 12 (John Malalas) | held already, and filled | `theodore-abu-qurrah_opuscula-with-andrew-crete-malalas-pg97-grc-lat_migne1860.txt` (held; now shelved); `john-malalas_chronographia-grc-lat_dindorf1831.txt` | byzantine-imperial-church-justinianic, context |
| era 3 row 13 (Theophylact Simocatta) | filled | `theophylact-simocatta_historiae-with-genesius-grc-lat_bekker1834.txt` | byzantine-imperial-church-justinianic, context (he writes about 630) |
| council 1 (Rome against Apollinaris, 377) | held already | `mansi_sacrorum-conciliorum-collectio-tomus-3-347-409-lat_welter-facsimile1901.txt` | The notice of the synod, at about file line 47669. No acts survive. |
| council 2 (the Donatist council against Tyconius) | held already, one witness | `augustine_scripta-contra-donatistas-opera-omnia-t9-lat_migne-pl43.txt` | Augustine, Contra epistolam Parmeniani I.1, from about file line 1340. No acts survive. |
| council 3 (Beth Lapat, 484) | none survives | — | The acts were annulled and are lost. |
| councils 5, 7 (Dvin 506 and 554) | filled in German | `ter-minassiantz_armenische-kirche-in-ihren-beziehungen-zu-den-syrischen-kirchen-tu26-deu_1904.txt` | the two Armenian entries of 451-884, tradition (the bishops' letters). The Armenian Book of Letters (1901) has unreadable OCR; not taken. |
| council 6 (Constantinople 536) | filled | `mansi_sacrorum-conciliorum-collectio-tomus-8-492-536-lat_welter-facsimile1901.txt` | byzantine-imperial-church-justinianic, tradition |
| council 8 (Dvin 607-609) | filled, later witness | `brosset_deux-historiens-armeniens-kiracos-oukhtanes-fra_1870.txt` | armenian-christianity-before-the-bagratids and georgian-christianity, context (Ukhtanes writes in the tenth century) |
| correction 19 (Lactantius, CSEL 19, page 411) | filled | `lactantius_divinae-institutiones-epitome-csel19-second-scan-lat_brandt1890.txt` | latin-apologists, tradition |

**Not taken.** Harnack's Brief an die Flora (1904) and de Boor's Simocatta (1887): the OCR of each title page is
unreadable, and the same texts are filled from Holl and Bekker. Every other duplicate, garbled or secondary scan is
listed in the search log. Nothing in this batch is held for Mark.

## Era 4 (622-1054): the Who scan's wanted sources and the council records

Fifty-one files for the era 4 rows of `Build/Ministry/Operations/Audits/2026-11-12_wanted-sources-combined/Wanted_Sources.md`:
41 person sources (5 major) and 7 council records. The search record is
`Build/Ministry/Operations/Audits/2026-11-13_library-era4/Search_Log.md`. Every edition the audits named in
copyright (Kantor, Heppell, Hollingsworth, Franklin, Hamilton, Mango, Lamoreaux, Greenwood and the rest) was
replaced by an older public-domain edition of the same text, or reported not found. Two Opus reviewers checked
every file, and a third rechecked their corrections.

| want (Wanted Sources row) | state | file(s) | shelf |
|---|---|---|---|
| 14 John of Damascus, the Life by John of Jerusalem | filled | `john-damascus_opera-omnia-t1-with-vita-pg94-grc-lat_migne1860.txt` | his works on the Heraclian-iconoclast, iconophile and Melkite entries, tradition; the Life on the Melkite entry, tradition (its date of writing is not given) |
| 15, 21 Anskar; Rimbert | filled | `rimbert_anskar-the-apostle-of-the-north_robinson1921.txt`; `rimbert_vita-anskarii-accedit-vita-rimberti-lat_waitz1884.txt` (the scan stops in ch. 23 of the Life of Rimbert) | `scandinavian-conversion-christianity`, tradition |
| 16 Theodore the Studite | filled | `theodore-studite_opera-omnia-pg99-grc-lat_migne1860.txt` | his works, tradition; Michael's Life, tradition (no date of writing in the volume) |
| 17 Cyril and Methodius | filled in Latin | `ginzel_geschichte-der-slawenapostel-cyrill-und-method-deu-lat_1861.txt`: the Life of Methodius in Latin and John VIII's letters | `cyrillo-methodian-slavic-christianity`: the appendix as tradition, Ginzel's history as context. No Slavonic text with usable OCR was found. |
| 18 Antony and Theodosius of the Caves | filled, later redaction | `kievan-caves-paterik_paterik-kievskago-pecherskago-monastyria-chu_abramovich1911.txt`; the Primary Chronicle (below) | `kievan-rus-christianity`, context (the Cassian redaction of 1462) |
| 19 al-Tabari | filled | `tabari_annales-prima-series-iv-ara-lat_de-goeje1890.txt`; `tabari_annales-prima-series-v-ara-lat_de-goeje1893.txt` | the Heraclian-iconoclast and Silk Road entries, context (outside witness) |
| 20 Ibn Ishaq | filled | `ibn-ishaq_leben-mohammeds-nach-ibn-hischam-deu_weil1864.txt`; `ibn-ishaq_sirat-rasul-allah-ibn-hisham-text-pt1-ara_wuestenfeld1858.txt` | the two Aksumite entries, context (outside witness) |
| 22 Alfred the Great | filled | `alfred-the-great_west-saxon-version-of-gregorys-pastoral-care-ang-eng_sweet1871.txt`; `asser_life-of-king-alfred-lat_stevenson1904.txt`; `asser_life-of-king-alfred_cook1906.txt` | `late-anglo-saxon-christianity`, tradition |
| 23 Dunstan | filled | `dunstan_memorials-of-saint-dunstan-rolls-series-63-lat_stubbs1874.txt` | the same, tradition |
| 24 Æthelwold; the Regularis Concordia | filled | `aelfric_vita-s-aethelwoldi-in-chronicon-monasterii-de-abingdon-v2-lat_stevenson1858.txt`; `wulfstan-winchester_vita-s-ethelwoldi-pl137-lat_migne1853.txt`; `regularis-concordia_de-consuetudine-monachorum-in-anglia-13-lat-ang_logeman1891.txt` | the same, tradition |
| 25 Oswald | filled | `byrhtferth_vita-s-oswaldi-in-historians-of-the-church-of-york-v1-lat_raine1879.txt` | the same, tradition |
| 26 Benedict Biscop and Ceolfrid | filled | `bede_opera-historica-v1-historia-abbatum-lat_plummer1896.txt`; `bede_lives-of-the-first-five-abbots-of-wearmouth-and-jarrow_wilcock1910.txt` | `anglo-saxon-christianity` and `bede-of-jarrow`, tradition |
| 27 Þorgeir; council 15, the Althing | filled, later witness | `ari-thorgilsson_islendingabok-and-kristni-saga-in-origines-islandicae-v1-non-eng_vigfusson-powell1905.txt` | `scandinavian-conversion-christianity`, context (Ari writes 1122-1133) |
| 28 Benedict of Aniane | filled | `benedict-aniane_concordia-regularum-with-ardo-vita-pl103-lat_migne1851.txt` | `carolingian-reform-christianity`, tradition |
| 29-31 Eulogius; Paulus Alvarus; Flora and Maria | filled | `eulogius-cordoba_opera-with-alvarus-vita-eulogii-pl115-lat_migne1852.txt`; `paulus-alvarus_confessio-epistolae-indiculus-luminosus-pl121-lat_migne1852.txt` | `mozarabic-christianity`, tradition |
| 32 Berno | not found | — | The Bibliotheca Cluniacensis (1614) is not on archive.org. PL 133 does not print the testament; the held Cluny Recueil gives its incipit only. |
| 33, 35 Odo of Cluny; Gerald of Aurillac | filled | `odo-cluny_opera-with-john-of-salerno-vita-odonis-pl133-lat_migne1853.txt`; `odo-cluny_occupatio-lat_swoboda1900.txt` | `cluniac-reform-monasticism`, tradition (Nalgod's twelfth-century Life excluded) |
| 34 Odilo of Cluny | filled | `odilo-cluny_opera-with-jotsald-vita-odilonis-pl142-lat_migne1853.txt` | the same, tradition |
| 36 Ibn Hayyan | not found | — | No edition of al-Muqtabis before 1937. |
| 37, 38 Stephen the Younger; Nikephoros I | filled | `nikephoros-cp_opera-with-vita-stephani-iunioris-pg100-grc-lat_migne1860.txt` | Nikephoros's works, tradition; the Life of Stephen, tradition (no date of writing in the volume) |
| 39 Clement of Ohrid | filled | `theophylact-ohrid_opera-t4-with-vita-clementis-pg126-grc-lat_migne1864.txt`; the Latin Life in Ginzel | `cyrillo-methodian-slavic-christianity`, `needs-ruling`: the volume's Monitum disputes the Life's author and date |
| 40 Boris and Gleb | filled, chronicle only | `russian-primary-chronicle_cross1930.txt`; `russian-primary-chronicle_psrl-t1-lavrentevskaia-letopis-orv_1926.txt` | `kievan-rus-christianity`, context. The separate Tale (Abramovich 1916) was not found. |
| 41 Ilarion | filled | `ilarion-kiev_slovo-o-zakone-i-blagodati-chu-rus_gorskii1844.txt` | `kievan-rus-christianity`, tradition |
| 42-45 the Paulicians; Peter of Sicily | filled, hostile witnesses | `peter-of-sicily_historia-manichaeorum-seu-paulicianorum-grc-lat_gieseler1846.txt`; `theophanes-continuatus_historiae-byzantinae-scriptores-post-theophanem-pg109-grc-lat_migne1863.txt` | `paulicians`, context; Peter also on the Macedonian entry as tradition. Peter the Higumen was not found. |
| 46 Michael Keroularios | filled | `will_acta-et-scripta-de-controversiis-ecclesiae-graecae-et-latinae-saec-xi-grc-lat_1861.txt`; `psellos_chronographia-and-orations-in-mesaionike-bibliotheke-v4-grc_sathas1874.txt` | Will on the Macedonian and Gregorian entries, tradition; Psellos context |
| 47 Nicholas I Mystikos | filled | `nicholas-mystikos_epistolae-with-eutychius-alexandrinus-pg111-grc-lat_migne1863.txt`; `vita-euthymii-patriarchae_anecdoton-zur-geschichte-leos-des-weisen-grc-deu_de-boor1888.txt` | the Macedonian entry: the letters as tradition, the Vita Euthymii tradition (no date of writing in the volume) |
| 48 Theophanes the Confessor | filled | `theophanes-confessor_chronographia-pg108-grc-lat_migne1863.txt` | the Heraclian-iconoclast entry, tradition |
| 49 Stepanos of Taron | filled | `stepanos-taron_armenische-geschichte-deu_gelzer-burckhardt1907.txt`; `stepanos-taron_histoire-universelle-deuxieme-partie-fra_macler1917.txt` (book III) | `bagratid-armenian-christianity`, tradition |
| 50 Theodore Abu Qurrah | filled | `theodore-abu-qurrah_opuscula-with-andrew-crete-malalas-pg97-grc-lat_migne1860.txt`; `theodore-abu-qurrah_arabischen-schriften-deu_graf1910.txt` | `melkite-arabic-christianity`, tradition |
| 51 Stephen Mansur | filled in Latin | `acta-sanctorum_martii-tomus-3-lat-grc_palme1865.txt` | the same, tradition. The Greek (Papadopoulos-Kerameus 1907) was not found. |
| 52 Grigol Khandzteli; Giorgi Merchule | filled in Latin | `peeters_histoires-monastiques-georgiennes-in-analecta-bollandiana-36-37-lat-fra_1917-1919.txt` | `georgian-revival-tao-klarjeti`, tradition |
| 53 John the Iberian and John Tornike; Euthymius | filled in Latin | the same | Tao-Klarjeti and the Georgian golden age, tradition on both (their dates against the two windows are not settled) |
| 54 Ishoyahb III | filled | `ishoyahb-iii_liber-epistularum-versio-lat_duval-csco1905.txt` (the Syriac textus is bound in, garbled) | both Church of the East entries, tradition |
| Council 9, Dvin 719 | filled | `john-odzun_opera-arm-lat_aucher1834.txt` | `armenian-christianity-before-the-bagratids`, tradition |
| Councils 10-12, Constantinople 861-880 | filled | `mansi_sacrorum-conciliorum-collectio-tomus-15-lat_welter-facsimile1902.txt`; `-tomus-16-`; `-tomus-17-18-` | the Macedonian entry (and the Carolingian for XV), tradition |
| Council 13, the synod of 843 | not confirmed | `mansi_...-tomus-14-...` held | Not located in Mansi XIV, which covers 814-856. |
| Council 14, Cordoba 852 | filled | `mansi_sacrorum-conciliorum-collectio-tomus-14-lat_welter-facsimile1902.txt` | `mozarabic-christianity` and the Carolingian entry, tradition |

**Not taken.** The 1930 Kyiv Paterik, which prints both 1930 and 1931. The 1930 Loeb Bede, whose record reads
"Permission Granted to Digitize". A CC BY 3.0 upload that may be Graf's Abu Qurrah. All other duplicate
and garbled scans are listed in the search log.

## Era 5 (1054-1300): the Who scan's wanted sources and the council records

Seventy-one files for the era 5 rows of `Build/Ministry/Operations/Audits/2026-11-12_wanted-sources-combined/Wanted_Sources.md`:
person rows 55-98, the four outside-witness rows, and the council rows 16-19. The search record is
`Build/Ministry/Operations/Audits/2026-11-13_library-era5/Search_Log.md`. Every modern edition the audits named
(Powell, Matarasso, Waddell, Tugwell, Armstrong, Upton-Ward, Duggan, Sewter, Tschan, Babcock and Krey, Brooke and the
rest) is in copyright and was replaced by an older public-domain edition of the same text, or reported not found.
Two Opus reviewers checked every file and a third rechecked their corrections.

| want (Wanted Sources row) | state | file(s) | shelf |
|---|---|---|---|
| era 5 row 55 (Innocent III) | filled | `innocent-iii_opera-with-gesta-innocentii-pl214-lat_migne1853.txt` | innocent-iii, latin-papal-church-gregorian, tradition |
| era 5 row 85 (Anselm of Canterbury) | filled | `anselm-canterbury_opera-with-eadmer-vita-anselmi-pl158-lat_migne1864.txt`; `anselm-canterbury_opera-with-eadmer-historia-novorum-pl159-lat_migne1903.txt` | latin-papal-church-gregorian, tradition |
| era 5 row 86 (Thomas Becket) | filled | `thomas-becket_epistolae-with-vitae-pl190-lat_migne1893.txt` | latin-papal-church-gregorian, tradition |
| era 5 row 98 (Peter Abelard) | filled | `abelard_opera-pl178-lat_migne1885.txt` | latin-papal-church-gregorian, tradition |
| era 5 row 67 (Adam of Bremen) | filled | `adam-bremen_gesta-hammaburgensis-ecclesiae-pontificum-lat_schmeidler1917.txt`; `adam-bremen_hamburgische-kirchengeschichte-deu_steinberg1926.txt` | scandinavian-conversion-christianity, tradition |
| era 5 row 84 (William of Tyre); era 5 council row 17 (Council of Jerusalem c.1141) | filled | `william-tyre_historia-rerum-in-partibus-transmarinis-gestarum-v1-lat-fra_rhc1844.txt` | latin-church-of-outremer, tradition |
| era 5 row 84 (William of Tyre) | filled | `william-tyre_historia-rerum-in-partibus-transmarinis-gestarum-v2-lat-fra_rhc1844.txt` | latin-church-of-outremer, tradition; maronite-christianity, context |
| era 5 row 87 (Jacques de Vitry) | filled | `jacques-de-vitry_historia-orientalis-et-occidentalis-lat_1597.txt`; `jacques-de-vitry_briefe-in-zeitschrift-fuer-kirchengeschichte-14-lat-deu_rohricht1894.txt` | latin-church-of-outremer, tradition |
| era 5 council row 16 (Council of Troyes, 1129) | filled | `mansi_sacrorum-conciliorum-collectio-tomus-21-lat_welter-facsimile1903.txt` | military-religious-orders-templars-hospitallers, latin-papal-church-gregorian, tradition |
| era 5 council row 19 (First Council of Lyon, 1245) | filled | `matthew-paris_chronica-majora-v4-rolls-series-57-lat_luard1877.txt` | latin-papal-church-gregorian, context |
| era 5 row 57 (Bernard of Clairvaux); row 66 (Hugh de Payens, the Templars: De laude novae militiae) | filled | `bernard-clairvaux_opera-t1-pl182-lat_migne1879.txt` | cistercian-monasticism, tradition; military-religious-orders-templars-hospitallers, context |
| era 5 row 57 (Bernard of Clairvaux) | filled | `bernard-clairvaux_opera-t2-sermones-pl183-lat_migne1854.txt`; `bernard-clairvaux_life-and-works-v1_eales1889.txt`; `bernard-clairvaux_life-and-works-v2_eales1889.txt`; `bernard-clairvaux_life-and-works-v3_eales1896.txt`; `bernard-clairvaux_life-and-works-v4_eales1896.txt` | cistercian-monasticism, tradition |
| era 5 rows 57 (Bernard of Clairvaux) and 95 (William of St Thierry) | filled | `bernard-clairvaux_opera-t5-with-vita-prima-pl185-lat_migne1855.txt` | cistercian-monasticism, tradition |
| era 5 rows 58 (Robert of Molesme) and 96 (Stephen Harding) | filled | `stephen-harding_charta-caritatis-and-exordium-in-pl166-lat_migne1894.txt` | cistercian-monasticism, tradition |
| era 5 row 59 (Bruno of Cologne) | filled | `le-couteulx_annales-ordinis-cartusiensis-v1-lat_1887.txt`; `bruno-cologne_opera-omnia-with-acta-pl152-lat_migne1879.txt` | carthusian-life, tradition; carthusian-life, context; carthusian-life, tradition (the Commentarium); carthusian-life, context (the Acta) |
| era 5 row 69 (Aelred of Rievaulx) | filled | `aelred-rievaulx_opera-pl195-lat_migne1855.txt` | cistercian-monasticism, tradition |
| era 5 rows 71 (Hugh of Lincoln) and 72 (Adam of Eynsham) | filled | `adam-eynsham_magna-vita-sancti-hugonis-lat_dimock1864.txt` | carthusian-life, tradition |
| era 5 row 60 (Norbert of Xanten) | filled | `norbert-xanten_vita-b-and-sermons-in-pl170-lat_migne1894.txt` | canons-regular-victorine-school, tradition |
| era 5 row 66 (Hugh de Payens) | filled | `templars_la-regle-du-temple-fra-lat_curzon1886.txt`; `templars_die-urspruengliche-templerregel-lat-deu_schnuerer1903.txt` | military-religious-orders-templars-hospitallers, tradition |
| era 5 row 77 (Thomas of Celano) | filled | `thomas-celano_vita-et-miracula-sancti-francisci-lat_d-alencon1906.txt`; `thomas-celano_lives-of-st-francis_howell1908.txt` | the-franciscan-movement, tradition |
| era 5 row 61 (Clare of Assisi) | filled | `clare-assisi_life-of-saint-clare-ascribed-to-thomas-of-celano_robinson1910.txt` | the-franciscan-movement, tradition |
| era 5 row 76 (Brother Leo) | filled | `leo-assisi_scripta-fratris-leonis-lat_lemmens1901.txt`; `speculum-perfectionis_speculum-perfectionis-lat_sabatier1898.txt` | the-franciscan-movement, tradition; the-franciscan-movement, fraticelli-spiritual-franciscan-rigorists, franciscan-order-era-6, tradition |
| era 5 row 78 (Agnes of Prague) | filled | `agnes-prague_some-new-sources-for-the-life-of-blessed-agnes-of-bohemia_seton1915.txt` | the-franciscan-movement, context |
| era 5 row 81 (Gerard de Frachet) | filled | `gerard-de-frachet_vitae-fratrum-lat_reichert1896.txt`; `gerard-de-frachet_lives-of-the-brethren_conway1924.txt` | the-dominican-order, tradition |
| era 5 rows 79 (Jordan of Saxony) and 80 (Diana d'Andalo) | filled | `jordan-saxony_die-briefe-lat-deu_altaner1925.txt` | the-dominican-order, tradition |
| era 5 row 62 (Dominic de Guzman) | filled | `acta-sanctorum_augusti-tomus-1-lat_1750.txt` | the-dominican-order, tradition |
| era 5 row 97 (Humbert of Romans) | filled | `humbert-romans_opera-de-vita-regulari-v1-lat_berthier1888.txt`; `humbert-romans_opera-de-vita-regulari-v2-lat_berthier1889.txt` | the-dominican-order, tradition |
| era 5 row 63 (Thomas Aquinas) | filled | `thomas-aquinas_opera-omnia-t4-summa-theologiae-lat_leonine1888.txt`; `thomas-aquinas_opera-omnia-t5-summa-theologiae-lat_leonine1889.txt`; `thomas-aquinas_opera-omnia-t6-summa-theologiae-lat_leonine1891.txt`; `thomas-aquinas_opera-omnia-t7-summa-theologiae-lat_leonine1892.txt`; `thomas-aquinas_opera-omnia-t8-summa-theologiae-lat_leonine1895.txt`; `thomas-aquinas_opera-omnia-t9-summa-theologiae-lat_leonine1897.txt`; `thomas-aquinas_opera-omnia-t10-summa-theologiae-lat_leonine1899.txt`; `thomas-aquinas_opera-omnia-t11-summa-theologiae-lat_leonine1903.txt`; `thomas-aquinas_opera-omnia-t12-summa-theologiae-lat_leonine1906.txt`; `acta-sanctorum_martii-tomus-1-lat_1735.txt` | the-dominican-order, tradition; the-dominican-order, context |
| era 5 row 64 (Joachim of Fiore) | filled | `joachim-fiore_tractatus-super-quatuor-evangelia-lat_buonaiuti1930.txt`; `acta-sanctorum_maii-tomus-6-lat_1739.txt` | joachimite-current, antecedent (the Tractatus); joachimite-current, context (the Life) |
| era 5 row 65 (Valdes of Lyon) | filled | `stephen-bourbon_anecdotes-historiques-lat_lecoy-de-la-marche1877.txt` | the-waldensians, context |
| era 5 rows 65 (Valdes of Lyon) and 83 (Rainerius Sacconi) | filled | `doellinger_beitraege-zur-sektengeschichte-des-mittelalters-v2-lat-deu_1890.txt` | the-waldensians, cathars-albigensians, context |
| era 5 row 83 (Rainerius Sacconi) | filled | `martene-durand_thesaurus-novus-anecdotorum-v5-lat_1717.txt` | cathars-albigensians, the-waldensians, context |
| era 5 row 82 (Salimbene de Adam) | filled | `salimbene_from-st-francis-to-dante_coulton1907.txt` | joachimite-current, the-franciscan-movement, tradition |
| era 5 row 74 (Marie d'Oignies) | filled | `acta-sanctorum_junii-tomus-5-lat_palme1867.txt` | the-beguines, context |
| era 5 row 75 (Marguerite Porete) | filled | `porete_marguerite-in-revue-historique-54-fra_langlois1894.txt`; `mirror-of-simple-souls_english-version-kirchberger1927.txt` | free-spirit-heresy, the-beguines, context; free-spirit-heresy, the-beguines, tradition |
| era 5 rows 56 (Sava of Serbia) and 92 (Domentijan and Teodosije) | filled | `domentijan_zivot-svetoga-simeuna-i-svetoga-save-chu_danicic1865.txt` | serbian-and-bulgarian-medieval-monasticism, tradition |
| era 5 rows 88 (Anna Komnene) and 89 (Basil the Physician) | filled | `anna-komnene_alexias-grc_reifferscheid1884.txt` | balkan-bogomil-continuation, context |
| era 5 row 89 (Basil the Physician) | filled | `euthymios-zigabenos_narratio-de-bogomilis-grc-lat_gieseler1842.txt` | balkan-bogomil-continuation, context |
| era 5 row 91 (Gregory Pakourianos) | filled | `pakourianos_typikon-in-commentationes-philologae-ienenses-4-grc-lat_mousaios1890.txt` | the-georgian-golden-age, tradition |
| era 5 row 94 (Marco Polo) | filled | `marco-polo_book-of-ser-marco-polo-v1_yule-cordier1903.txt`; `marco-polo_book-of-ser-marco-polo-v2_yule-cordier1903.txt` | church-of-the-east-under-the-mongols, context |
| era 5 row 93 (Cyril III ibn Laqlaq) | filled | `renaudot_historia-patriarcharum-alexandrinorum-jacobitarum-lat_1713.txt` | coptic-christianity-fatimid-to-mamluk, context |
| era 5 outside-witness row 1 (Ibn al-Athir) | filled | `rhc-historiens-orientaux_t1-fra_academie1872.txt`; `rhc-historiens-orientaux_t2-pt1-fra_academie1887.txt` | latin-church-of-outremer, context |
| era 5 outside-witness row 2 (Usama ibn Munqidh) | filled | `usama-ibn-munqidh_arab-syrian-gentleman-and-warrior_hitti1929.txt` | latin-church-of-outremer, context |
| era 5 outside-witness row 3 (Ibn Jubayr) | filled | `ibn-jubayr_rihla-ara_wright1852.txt` | latin-church-of-outremer, context |
| era 5 outside-witness row 4 (Benjamin of Tudela) | filled | `benjamin-tudela_itinerary-heb-eng_adler1907.txt` | latin-church-of-outremer, byzantine-church-after-1054, context |

**Already held, checked this batch (no new file).** Row 68, Nestor: his Life of Theodosius is in the held Abramovich
Paterik, and the chronicle is held; both now also shelved on `kievan-rus-christianity-1054-1240` (the chronicle as
tradition, the Paterik as context). Row 90, George the Hagiorite: his Life is in the held Peeters volume, which was
already on the Georgian golden age entry.

**Not found or not obtainable.** Teodosije's Life of Sava (row 92); Walter Daniel's Life of Ailred (row 70); a Life of
Robert of Molesme (row 58); Clare's Letters, Testament and Process (row 61); Dominic's canonization process (row 62);
Humbert's Legenda (row 97); Waldo's Profession of 1180 as a separate text (row 65); the Old French and Latin Mirror
of Simple Souls (row 75); Cyril III's own record (row 93); Nerses of Lambron's speech at Hromkla (council 18); the
decree text of Lyon I (council 19; Matthew Paris's narrative is held).

**Held for Mark, not vendored.** Hadewijch's Dutch editions (row 73) are on dbnl.org, whose terms give no per-item
licence. Dawes's English Alexiad (row 88) is a transcription whose notice limits it to non-commercial use. The Greek of
Anna Komnene is held.

**Not taken.** Every duplicate, garbled or secondary scan is listed in the search log.

## Eras 4-5, second fill (2026-11-15): the rows left open, and the wants the Who and council batches added

Forty-six files. The wants are the rows the first era 4 and era 5 passes left not found or held, and the Library
wants of Open-Gaps 263, 265, 266, 268 and 272 (one item from 267). The search record is
`Build/Ministry/Operations/Audits/2026-11-15_library-eras4-5/Search_Log.md`. Every file has a printed imprint of 1930
or earlier, read on its title page or, for two volumes, on the scan's page image. Rows in the era 4 and era 5
tables above are not rewritten; where this section changes one, it says so.

| want | state | file(s), with the imprint year | shelf |
|---|---|---|---|
| Open-Gaps 265, Library wanted: Willibald's Life of Boniface (chapter 6, the oak at Geismar) | filled | `willibald_vitae-sancti-bonifatii-mgh-srg-57-lat_levison1905.txt` (1905) | anglo-saxon-christianity, tradition |
| Open-Gaps 265, Library wanted: Willibald's Life of Boniface (chapter 6, the oak at Geismar) | filled | `willibald_life-of-saint-boniface_robinson1916.txt` (1916) | anglo-saxon-christianity, tradition |
| Open-Gaps 266 (major councils, era 4), not held: the Caroline Books, the Frankish answer to Nicaea II | filled | `libri-carolini_caroli-magni-capitulare-de-imaginibus-mgh-concilia-2-suppl-lat_bastgen1924.txt` (1924) | carolingian-reform-christianity, tradition; byzantine-imperial-church-heraclian-iconoclast, context |
| Open-Gaps 266 (major councils, era 4), not held: Hadrian I's reply to Charlemagne on the images | filled | `hadrian-i_epistolae-karolini-aevi-3-mgh-epistolae-5-lat_1899.txt` (1899) | carolingian-reform-christianity, byzantine-imperial-church-heraclian-iconoclast, context |
| Open-Gaps 266 (major councils, era 4), not held: the Anglo-Saxon Chronicle | filled | `anglo-saxon-chronicle_two-of-the-saxon-chronicles-parallel-v1-ang_plummer1892.txt` (1892) | anglo-saxon-christianity, late-anglo-saxon-christianity, tradition |
| Open-Gaps 266 (major councils, era 4), not held: the Anglo-Saxon Chronicle (an English version) | filled | `anglo-saxon-chronicle_newly-translated_gomme1909.txt` (1909) | anglo-saxon-christianity, late-anglo-saxon-christianity, tradition |
| Open-Gaps 266 (major councils, era 4), not held: the Annals of Ulster | filled | `annals-of-ulster_annala-uladh-v1-431-1056-gle-lat-eng_hennessy1887.txt` (1887) | insular-irish-monastic-christianity, medieval-irish-christianity, tradition |
| Open-Gaps 266 (major councils, era 4), not held: Bede's chronicle | filled | `bede_chronica-maiora-in-chronica-minora-3-mgh-aa-13-lat_mommsen1898.txt` (1898) | bede-of-jarrow, anglo-saxon-christianity, tradition |
| Open-Gaps 266 (major councils, era 4), not held: the Latin abridgment of the council of 861 in Deusdedit's collection | filled | `deusdedit_die-kanonessammlung-des-kardinals-deusdedit-bd1-lat-deu_wolf-von-glanvell1905.txt` (1905) | byzantine-imperial-church-macedonian, context; latin-papal-church-gregorian, tradition |
| Open-Gaps 263 and 272: Photius, Contra Manichaeos, a second witness on the Paulicians; Open-Gaps 266: Photius's letters and Mystagogy | filled | `photius_opera-t2-contra-manichaeos-mystagogia-epistolae-pg102-grc-lat_migne1860.txt` (1860) | byzantine-imperial-church-macedonian, tradition; paulicians, context |
| Open-Gaps 266 and 272: the full acts of Nicaea II (Mansi 12-13) | filled | `mansi_sacrorum-conciliorum-collectio-tomus-12-lat_welter-facsimile1901.txt` (1901) | byzantine-imperial-church-heraclian-iconoclast, iconophile-byzantine-monasticism, tradition |
| Open-Gaps 266 and 272: the full acts of Nicaea II (Mansi 12-13) | filled | `mansi_sacrorum-conciliorum-collectio-tomus-13-lat_welter-facsimile1902.txt` (1902) | byzantine-imperial-church-heraclian-iconoclast, iconophile-byzantine-monasticism, tradition |
| Open-Gaps 272: the text of Theodore the Studite's letters to Theophanes the Confessor | filled | `theodore-studite_epistolae-et-fragmenta-in-nova-patrum-bibliotheca-t8-lat_cozza1871.txt` (1871) | iconophile-byzantine-monasticism, byzantine-imperial-church-heraclian-iconoclast, tradition |
| Open-Gaps 266: Ignatius the Deacon's Life of Tarasius, who presided at Nicaea II | filled | `ignatius-deacon_vita-tarasii-in-germanus-tarasius-pg98-grc-lat_migne1860.txt` (1860) | byzantine-imperial-church-heraclian-iconoclast, tradition |
| Open-Gaps 272: Skylitzes and Kedrenos, for the Macedonian-era profiles | filled | `kedrenos-skylitzes_compendium-historiarum-t2-grc-lat_bekker1839.txt` (1839) | byzantine-imperial-church-macedonian, context |
| Open-Gaps 272: Attaleiates, for the Keroularios profile | filled | `attaleiates_historia-grc-lat_bekker1853.txt` (1853) | byzantine-imperial-church-macedonian, byzantine-church-after-1054, context |
| Open-Gaps 272: Zonaras, for the Macedonian-era profiles | filled | `zonaras_epitomae-historiarum-libri-xiii-xviii-t3-grc_buettner-wobst1897.txt` (1897) | byzantine-imperial-church-macedonian, byzantine-imperial-church-heraclian-iconoclast, context |
| Open-Gaps 272: Psellos's accusation of Keroularios before the synod | filled | `psellos_accusation-de-michel-cerulaire-pt1-in-revue-des-etudes-grecques-16-grc-fra_brehier1903.txt` (1903) | byzantine-imperial-church-macedonian, context |
| Open-Gaps 272: Psellos's accusation of Keroularios before the synod | filled | `psellos_accusation-de-michel-cerulaire-pt2-in-revue-des-etudes-grecques-17-grc-fra_brehier1904.txt` (1904) | byzantine-imperial-church-macedonian, context |
| Wanted Sources era 4 row 17 and Open-Gaps 263: the Slavonic Life of Constantine (Cyril) in a readable form | filled | `vita-constantini_die-legende-vom-heiligen-cyrillus-in-denkschriften-wien-19-chu-lat-deu_duemmler-miklosich1870.txt` (1870) | cyrillo-methodian-slavic-christianity, tradition |
| Wanted Sources era 4 row 17 (Cyril and Methodius): the Italian Legend, the Roman account of Cyril | filled | `acta-sanctorum_martii-tomus-2-lat_palme1865.txt` (1865) | cyrillo-methodian-slavic-christianity, context |
| Wanted Sources era 4 row 36 and Open-Gaps 263 (Ibn Hayyan): a later writer who quotes him, since no edition of al-Muqtabis before 1937 exists | filled | `al-maqqari_history-of-the-mohammedan-dynasties-in-spain-v1_gayangos1840.txt` (1840) | mozarabic-christianity, context |
| Wanted Sources era 4 row 36 and Open-Gaps 263 (Ibn Hayyan): a later writer who quotes him, since no edition of al-Muqtabis before 1937 exists | filled | `al-maqqari_history-of-the-mohammedan-dynasties-in-spain-v2_gayangos1843.txt` (1843) | mozarabic-christianity, context |
| Open-Gaps 268: Mansi 22, the acts and constitutions of the Fourth Lateran Council (1215) | filled | `mansi_sacrorum-conciliorum-collectio-tomus-22-lat_welter-facsimile1903.txt` (1903) | latin-papal-church-gregorian, innocent-iii, tradition |
| Open-Gaps 268: Mansi 24, the acts and constitutions of the Second Council of Lyon (1274) | filled | `mansi_sacrorum-conciliorum-collectio-tomus-24-lat_welter-facsimile1903.txt` (1903) | latin-papal-church-gregorian, tradition; byzantine-church-after-1054, context |
| Wanted Sources era 5 council row 19 (Lyon I, 1245): the sentence against Frederick II and a report of the council | filled | `innocent-iv_bulla-depositionis-in-mgh-constitutiones-2-lat_weiland1896.txt` (1896) | latin-papal-church-gregorian, tradition |
| Open-Gaps 268: Pachymeres, the Byzantine account of the union of Lyon and of Michael VIII | filled | `pachymeres_de-michaele-et-andronico-palaeologis-v1-grc-lat_bekker1835.txt` (1835) | byzantine-church-after-1054, tradition |
| Open-Gaps 268: Gregoras, volume 1 (the second volume is held) | filled | `gregoras_byzantina-historia-v1-grc-lat_schopen1829.txt` (1829) | byzantine-church-after-1054, context |
| Open-Gaps 268: John Bekkos's works (PG 141), the unionist patriarch after Lyon II | filled | `bekkos_opera-with-meliteniotes-metochites-pg141-grc-lat_migne1882.txt` (1882) | byzantine-church-after-1054, tradition |
| Open-Gaps 268: George Metochites's Historia dogmatica (the Mai volume) | held already | `theodore-studite_epistolae-et-fragmenta-in-nova-patrum-bibliotheca-t8-lat_cozza1871.txt` (1871) | byzantine-church-after-1054, tradition |
| Open-Gaps 266: Hefele's History of the Councils past 451 (volumes 1-3 are held) | filled | `hefele_history-of-the-councils-v4-451-680_clark1895.txt` (1895) | byzantine-imperial-church-justinianic, byzantine-imperial-church-heraclian-iconoclast, context |
| Open-Gaps 266: Hefele's History of the Councils past 451 (volumes 1-3 are held) | filled | `hefele_history-of-the-councils-v5-626-787_clark1896.txt` (1896) | byzantine-imperial-church-heraclian-iconoclast, context |
| Open-Gaps 268: Fulcher of Chartres, Robert the Monk and the Gesta Francorum, witnesses of the Council of Clermont (1095) | filled | `rhc-historiens-occidentaux_t3-fulcher-robert-raymond-gesta-francorum-lat_academie1866.txt` (1866) | latin-church-of-outremer, latin-papal-church-gregorian, tradition; latin-church-of-outremer, latin-papal-church-gregorian, tradition |
| Open-Gaps 268: Guibert of Nogent, a witness of the Council of Clermont (1095) | filled | `rhc-historiens-occidentaux_t4-baldric-guibert-albert-lat_academie1879.txt` (1879) | latin-church-of-outremer, latin-papal-church-gregorian, tradition |
| Open-Gaps 268: an English of the eyewitness accounts of Clermont and the First Crusade | filled | `krey_first-crusade-accounts-of-eye-witnesses-and-participants_1921.txt` (1921) | latin-church-of-outremer, latin-papal-church-gregorian, tradition |
| Open-Gaps 268: Urban II's letters (PL 151), with the versions of his Clermont speech | filled | `urban-ii_epistolae-et-privilegia-with-orationes-claromontanae-pl151-lat_migne1853.txt` (1853) | latin-papal-church-gregorian, tradition |
| Open-Gaps 268: Roger of Wendover, an English monk's account of the Fourth Lateran Council | filled | `roger-wendover_flores-historiarum-v2-rolls-series-84-lat_hewlett1887.txt` (1887) | latin-papal-church-gregorian, context |
| Open-Gaps 268: Richard of San Germano, a notary's account of the Fourth Lateran Council | filled | `richard-san-germano_chronica-in-usum-scholarum-lat_pertz1864.txt` (1864) | latin-papal-church-gregorian, context |
| Open-Gaps 268: the Lyon II decree Religionum diversitatem and the other Lyon constitutions taken into the Liber Sextus | filled | `corpus-iuris-canonici_pars-2-decretalium-collectiones-lat_friedberg1881.txt` (1881) | latin-papal-church-gregorian, tradition |
| Open-Gaps 268: Innocent III's summons to the Fourth Lateran Council, Vineam Domini (1213) | filled | `innocent-iii_opera-t3-regesta-xiii-xvi-pl216-lat_migne1891.txt` (1891) | innocent-iii, latin-papal-church-gregorian, tradition |
| Open-Gaps 263: Innocent III's own works (De miseria, PL 217); Open-Gaps 268: his sermons at the Fourth Lateran Council | filled | `innocent-iii_opera-t4-sermones-de-contemptu-mundi-pl217-lat_migne1890.txt` (1890) | innocent-iii, latin-papal-church-gregorian, tradition |
| Wanted Sources era 5 row 58 (Robert of Molesme): his Life and letters | filled | `robert-molesme_vita-et-epistolae-in-pl157-lat_migne1899.txt` (1899) | cistercian-monasticism, tradition |
| Wanted Sources era 5 row 58 (Robert of Molesme); Open-Gaps 267: Raymond of Capua's full Legenda of Catherine of Siena | filled | `acta-sanctorum_aprilis-tomus-3-lat_palme1866.txt` (1866) | cistercian-monasticism, tradition; latin-papal-church-avignon-to-lateran-v, tradition |
| Wanted Sources era 5 row 61 (Clare of Assisi): the four letters to Agnes of Prague in a readable print | filled | `acta-sanctorum_martii-tomus-1-lat_palme1865.txt` (1865) | the-franciscan-movement, tradition |
| Wanted Sources era 5 row 61 (Clare of Assisi): the process of canonization | filled | `clare-assisi_processo-di-canonizzazione-in-archivum-franciscanum-historicum-13-ita-lat_lazzeri1920.txt` (1920) | the-franciscan-movement, tradition |
| Wanted Sources era 5 row 70 and Open-Gaps 263 (Walter Daniel): his Letter to Maurice and extracts from his Life of Ailred | filled | `walter-daniel_ailred-of-rievaulx-and-his-biographer-walter-daniel-lat-eng_powicke1922.txt` (1922) | cistercian-monasticism, tradition |
| Wanted Sources era 5 row 73 and Open-Gaps 263 (Hadewijch): the 1875 edition on dbnl, the only one Mark allows | filled | `hadewijch_werken-1-gedichten-dum_heremans-ledeganck1875.txt` (1875) | the-beguines, tradition |
| Wanted Sources era 4 row 32 (Berno's testament) | held already | `odo-cluny_opera-with-john-of-salerno-vita-odonis-pl133-lat_migne1853.txt` | The testament is printed whole at about file line 67228. The first era 4 pass missed it. |
| Wanted Sources era 5 council row 19 (Lyon I): the sentence against Frederick II | held already, and filled | `matthew-paris_chronica-majora-v4-rolls-series-57-lat_luard1877.txt` | Matthew Paris copies the bull at about file line 29303; the MGH text is above. The council's other constitutions (Mansi XXIII) were not found. |
| Open-Gaps 268: Mansi tomus 20 (Clermont) | held for Mark | — | One scan on archive.org; it has no imprint leaf, so the printing's year cannot be read (the host says 1902). |
| Open-Gaps 268: Bernold of Constance | not taken | — | PL 148 holds his chronicle, but no year can be read on its OCR title page. |
| Open-Gaps 268: Akropolites; Peter of Vaux-de-Cernay; Salimbene's Latin; "Zelus fidei"; Hefele-Leclercq V-VI | not found or not taken | — | Akropolites: both scans unusable. Peter: volume I (1926) stops at 1212. Salimbene: no Latin before 1931 on archive.org. Zelus fidei: not in the Liber Sextus. Hefele-Leclercq: found, not taken (a modern historian). |
| Open-Gaps 263 and 272: Peter the Higumen | not found | — | Gieseler's Appendix (1849) is not on archive.org; PG 104 does not print him. |
| Wanted Sources era 4 row 51 (Stephen Mansur): the Greek Passion | not found | — | Papadopoulos-Kerameus (1907) is not on archive.org. The Latin is held. |
| Wanted Sources era 4 row 40 (Boris and Gleb): the Tale | not found | — | The 1899 printing found has unreadable Slavonic; Abramovich, Sreznevskii and Bodianskii are not on archive.org. |
| Wanted Sources era 4 row 17: a Life of Methodius in Slavonic; any readable Slavonic | not found | — | The Latin Life of Methodius (Ginzel) is held. |
| Wanted Sources era 4 council row 13 (the synod of 843) | not found | — | Uspenskii (1893) is not on archive.org. |
| Open-Gaps 272: a readable Greek Life of Euthymius; the Kyiv archive volume on Ilarion; Cummian's Easter letter (266) | not taken | — | Every scan found garbles the wanted text. |
| Open-Gaps 272: an English of Theophanes, Stephen the Younger, Nikephoros, Nicholas Mystikos, Peter of Sicily, Ilarion; Open-Gaps 265: an English of Maximus's trial | none before 1931 | — | No English of these was printed by 1930, so none can be taken under the date rule. |
| Wanted Sources era 5 row 92 (Teodosije); row 89 (Basil the Physician: Cosmas the Priest, as context); council row 18 (Nerses of Lambron's speech) | not found | — | Daničić (1860), Popruzhenko (1907), Aucher (1812) and Neumann (1834) are not on archive.org. |
| Wanted Sources era 5 rows 62 and 97 (Dominic's process; Humbert's Legenda) | not found | — | Quétif and Échard I (1719) describes the inquiries and does not print them in the scan read. |
| Wanted Sources era 5 row 61 (Clare): the Testament; the letters in her own Latin | not found | — | Seraphicae legislationis textus originales (1897) is not on archive.org. |
| Wanted Sources era 5 rows 65 (Valdes's profession), 75 (the French and Latin Mirror), 93 (Cyril III's own record) | none before 1931 | — | Not searched again: each was first printed after 1930. |

**Changes to the rows above.** Era 4 row 32 (Berno): held, not "not found". Era 4 row 36 (Ibn Hayyan): a later
witness is now held; his own book stays not found. Era 4 row 17: the Life of Constantine is now held in Latin. Era 5
rows 58, 61, 70 and 73 (Robert of Molesme, Clare, Walter Daniel, Hadewijch) and council row 19 are filled in part,
as the table says. Hadewijch is no longer held for Mark: the 1875 edition is vendored, with dbnl's own
public-domain notice for that title recorded in the search log.

**Not taken.** Every duplicate, garbled or secondary scan is listed in the search log.

## Eras 4-5, third fill (2026-11-15): the wants of the era 4 Who batches 9 and 11

Seven files. The wants are the Library items of Open-Gaps 269 and 279, which the second fill did not take up. The
search record is `Build/Ministry/Operations/Audits/2026-11-15_library-eras4-5-b/Search_Log.md`. Every file has a
printed imprint of 1930 or earlier, read on its title page or, for Matthew of Edessa, on the scan's page image.
Rows in the tables above are not rewritten.

| want | state | file(s), with the imprint year | words | shelf |
|---|---|---|---:|---|
| Open-Gaps 269: an English of John of Damascus's speeches on the images | filled | `john-damascus_on-holy-images-with-three-sermons-on-the-assumption_allies1898.txt` (1898) | 44,731 | byzantine-imperial-church-heraclian-iconoclast, iconophile-byzantine-monasticism, melkite-arabic-christianity, tradition; the three sermons on melkite-arabic-christianity, tradition |
| Open-Gaps 269: the acts of Nicaea II | filled in English (Mansi XII-XIII held already) | `mendham_seventh-general-council-second-of-nicaea_1850.txt` (1850) | 307,103 | byzantine-imperial-church-heraclian-iconoclast, iconophile-byzantine-monasticism, tradition |
| Open-Gaps 269: a complete Life of Rimbert | filled | `mgh-ss-2_scriptores-tomus-2-with-vita-rimberti-vita-anskarii-lat_pertz1829.txt` (1829) | 544,945 | scandinavian-conversion-christianity, tradition |
| Open-Gaps 269: the Life of Constantine (Cyril) in any language | held already | the Latin of Dümmler and Miklosich (1870), second fill | | |
| Open-Gaps 269: the Slavonic Life of Methodius | not found | Miklosich (1870) and Dümmler in the Archiv 13 (1854) are not on archive.org | | |
| Open-Gaps 269: any work of Clement of Ohrid, and the short Life | not found | Tunitskii (1918) found and not taken: it prints the long Life, held already, and its OCR is garbled | | |
| Open-Gaps 279: an Armenian text or English of Stepanos of Taron | not found | the one Armenian upload has no readable imprint or text; the German and the French part 2 are held | | |
| Open-Gaps 279: Matthew of Edessa | filled in French | `matthew-of-edessa_chronique-with-gregory-the-priest-fra_dulaurier1858.txt` (1858) | 171,092 | armenian-cilicia, tradition; bagratid-armenian-christianity, context |
| Open-Gaps 279: an English of Eulogius and Alvarus | none printed by 1930 | the Latin is held (PL 115, PL 121) | | |
| Open-Gaps 279: the Arabic sources for Cordoba, Ibn Hayyan among them | held as a later witness | al-Maqqari in Gayangos (1840-43), second fill | | |
| Open-Gaps 279: Abu Qurrah (no English printed by 1930) | filled, his own Arabic with a Latin translation | `theodore-abu-qurrah_de-cultu-imaginum-ara-lat_arendzen1897.txt` (1897) | 31,104 | melkite-arabic-christianity, tradition |
| Open-Gaps 279: Abu Qurrah, Bacha's French of a second treatise | held for Mark | the title page names Tripoli and Rome and no year; 1905 is the preface date | | |
| Open-Gaps 279: Michael the Syrian's Book XII | filled | `michael-the-syrian_chronique-tome3-livres-xii-xxi-fra_chabot1905.txt` (1905) | 271,262 | syriac-orthodox-west-syriac-christianity, tradition |
| Open-Gaps 279: the Greek Passion of the Mar Saba martyrs (Papadopoulos-Kerameus 1907) | not found | not searched again; the second fill records the search | | |
| Open-Gaps 279: the Life of Stephen the Wonderworker | filled in Latin | `acta-sanctorum_julii-tomus-3-lat-grc_palme1868.txt` (1867 on the title page, 1868 on the engraved title) | 865,324 | melkite-arabic-christianity, tradition |

**Cautions for profile writers.**
- John of Damascus (Allies 1898): a translation. The Greek is in PG 94, which the OCR cannot give for quotation.
- Nicaea II (Mendham 1850): the translator wrote against the council. His introduction and his notes, with
  extracts from the Caroline Books, share the pages of the acts; a quotation must be the council's text, not a
  note. Sessions V to VIII were not mapped.
- The Life of Rimbert (Pertz 1829): its author is not named; Pertz's preface says it was written in the time of Rimbert's successor Adalgar, by a cleric of Bremen or a monk of Corvey. The chapter count is 25. The footnote
  apparatus is garbled; the text reads cleanly with small OCR errors.
- Matthew of Edessa (Dulaurier 1858): a French translation, with the continuation of Gregory the Priest from
  about file line 14011 and Dulaurier's notes after the text. The chronicle was written after the Bagratid years
  it begins with.
- Abu Qurrah (Arendzen 1897): only Arendzen's Latin can be read; no phrase of the Arabic can be quoted from this
  file. The first 24 lines of the host text are the uploader's cover sheet.
- Michael the Syrian (Chabot 1905): a French translation; the Syriac is not held. Footnotes run in with the text.
- Stephen the Sabaite (Acta Sanctorum 1867-68): Boschius's Latin translation of a Greek Life headed as lacking its
  beginning; the Greek column cannot be read. The Bollandists' notes stand between the chapters.

## Era 6 (1300-1517), filled (2026-11-15): the Who scan's wanted sources and the wants the Who and council batches added

Twenty-seven files. The wants are the era 6 rows of
`Build/Ministry/Operations/Audits/2026-11-12_wanted-sources-combined/Wanted_Sources.md` (person rows 99-112 and
outside-witness rows 5-9) and the Library wants of Open-Gaps 264, 267 and 271. The search record is
`Build/Ministry/Operations/Audits/2026-11-15_library-era6/Search_Log.md`. Every file has a printed imprint of 1930
or earlier, read on its title page or, for ten volumes, on the scan's page image. Three wants were held already.

| want | state | file(s), with the imprint year | shelf |
|---|---|---|---|
| era 6 row 99, Joseph of Volotsk (major): his monastic rule and an early Life | filled | `macarius-metropolitan_velikie-minei-chetii-september-1-13-chu_arkheograficheskaia-kommissiia1868.txt` (1868) | muscovite-monastic-christianity, tradition |
| era 6 row 99, Joseph of Volotsk: the Prosvetitel; Nevostruev's Life | not found | — | Not on archive.org under eight title and author queries. |
| era 6 row 100, Jakoubek of Stříbro (major): a tract of his own on the chalice | filled | `hardt_magnum-oecumenicum-constantiense-concilium-t3-lat_1698.txt` (1698) | the-hussite-and-bohemian-brethren-movement, tradition; latin-papal-church-avignon-to-lateran-v, context |
| era 6 row 101, Zara Yaqob (major): the chronicle of his reign in a usable translation | held already | `zara-yaqob_chroniques-zara-yaeqob-baeda-maryam-gez-fra_perruchon1893.txt` | A running French translation stands beneath the Ge'ez, from about file line 2922. The file's header said there was none; corrected. |
| era 6 row 101, Zara Yaqob: the Mashafa Berhan and Mashafa Milad | not found | — | Dillmann (1884) is not on archive.org; the editions are of the 1960s. |
| era 6 row 102, Ewostatewos (major): the Gadla Ewostatewos | not found | — | Turaev (1905, 1906) is not on archive.org; the Latin of 1955 is out by date. |
| era 6 row 103, Margery Kempe: the short treatise printed about 1501 | held already | `cell-of-self-knowledge_seven-early-english-mystical-treatises_gardner1910.txt` | The only part of her Book printed by 1930. |
| era 6 row 103, Margery Kempe: the Book itself | none before 1931 | — | First printed 1936 and 1940. |
| era 6 row 104, Henry Pomerius: De origine monasterii Viridisvallis, with the Life of Ruusbroec | filled | `pomerius_de-origine-monasterii-viridisvallis-in-analecta-bollandiana-4-lat_1885.txt` (1885) | devotio-moderna-brethren-of-the-common-life, rhineland-mysticism-and-the-friends-of-god, tradition |
| era 6 row 105, Raymond of Capua: his Life of Catherine of Siena | filled (eras 4-5 batch) | `acta-sanctorum_aprilis-tomus-3-lat_palme1866.txt` (1866) | latin-papal-church-avignon-to-lateran-v, tradition |
| era 6 row 106, John of Capistrano: the Life by Nicholas of Fara | filled | `acta-sanctorum_octobris-tomus-10-lat_bruxelles1861.txt` (1861) | observant-reform-and-popular-preaching, tradition |
| era 6 row 107, Euthymius of Tarnovo: his own Life of Hilarion of Moglena | filled | `euthymius-tarnovo_werke-des-patriarchen-von-bulgarien-chu-deu_kaluzniacki1901.txt` (1901) | serbian-and-bulgarian-medieval-monasticism, tradition |
| era 6 row 107, Euthymius of Tarnovo: Gregory Tsamblak's Praise | held for Mark | — | The only scan is the Variorum reprint of 1971 of Kałużniacki's 1901 edition. |
| era 6 row 108, Teodosij of Trnovo: the Life by Kallistos | not found | — | Zlatarski (1904) and Bodianskii (1860) are not on archive.org. |
| era 6 row 109, Stephen of Perm: the Life by Epiphanius the Wise | not found | — | Druzhinin (1897) and Kushelev-Bezborodko (1862) are not on archive.org; two retellings of 1896 not taken. |
| era 6 row 110, Kirill of Beloozero: his own letters and testament | filled | `akty-istoricheskie_t1-1334-1598-rus_arkheograficheskaia-kommissiia1841.txt` (1841) | muscovite-monastic-christianity, tradition |
| era 6 row 110, Kirill of Beloozero: the Life by Pachomius | not found | — | Yablonskii (1908) and Nikolskii are not on archive.org. |
| era 6 row 111, Zosima and Savvatii of Solovki: their Lives | not found | — | Only a retelling of 1897 and descriptions of the monastery; not taken. |
| era 6 row 112, Estifanos of Gwendagwende: his Acts | none found before 1931 | — | The court's account of the revolt is in the held Perruchon volume, at about file line 6720. |
| outside-witness row 5, Rashid al-Din | not found | — | Quatremère (1836) is not on archive.org; the Persian scans cannot be read. |
| outside-witness row 6, Ibn Battuta: the Travels in Arabic with French | filled | `ibn-battuta_voyages-v1-ara-fra_defremery-sanguinetti1853.txt` (1853) | byzantine-church-palaiologan, st-thomas-christians-1300-1517, context |
| outside-witness row 6, Ibn Battuta: the Travels in Arabic with French | filled | `ibn-battuta_voyages-v2-ara-fra_defremery-sanguinetti1854.txt` (1854) | byzantine-church-palaiologan, st-thomas-christians-1300-1517, context |
| outside-witness row 6, Ibn Battuta: the Travels in Arabic with French | filled | `ibn-battuta_voyages-v3-ara-fra_defremery-sanguinetti1855.txt` (1855) | byzantine-church-palaiologan, st-thomas-christians-1300-1517, context |
| outside-witness row 6, Ibn Battuta: the Travels in Arabic with French | filled | `ibn-battuta_voyages-v4-ara-fra_defremery-sanguinetti1858.txt` (1858) | byzantine-church-palaiologan, st-thomas-christians-1300-1517, context |
| outside-witness row 7, Ibn Khaldun: the Prolegomena in French | filled | `ibn-khaldun_prolegomenes-pt1-fra_de-slane1863.txt` (1863) | coptic-christianity-fatimid-to-mamluk, context |
| outside-witness row 7, Ibn Khaldun: the Prolegomena in French | filled | `ibn-khaldun_prolegomenes-pt2-fra_de-slane1865.txt` (1865) | coptic-christianity-fatimid-to-mamluk, context |
| outside-witness row 7, Ibn Khaldun: the Prolegomena in French | filled | `ibn-khaldun_prolegomenes-pt3-fra_de-slane1868.txt` (1868) | coptic-christianity-fatimid-to-mamluk, context |
| outside-witness row 7, Ibn Khaldun: the history of the Berbers in French | filled | `ibn-khaldun_histoire-des-berberes-v1-fra_de-slane1852.txt` (1852) | coptic-christianity-fatimid-to-mamluk, context |
| outside-witness row 7, Ibn Khaldun: the history of the Berbers in French | filled | `ibn-khaldun_histoire-des-berberes-v2-fra_de-slane1854.txt` (1854) | coptic-christianity-fatimid-to-mamluk, context |
| outside-witness row 7, Ibn Khaldun: the history of the Berbers in French | filled | `ibn-khaldun_histoire-des-berberes-v3-fra_de-slane1856.txt` (1856) | coptic-christianity-fatimid-to-mamluk, context |
| outside-witness row 7, Ibn Khaldun: the history of the Berbers in French | filled | `ibn-khaldun_histoire-des-berberes-v4-fra_de-slane1856.txt` (1856) | coptic-christianity-fatimid-to-mamluk, context |
| outside-witness row 8, Abu'l-Fida | held already | `rhc-historiens-orientaux_t1-fra_academie1872.txt` | A French summary from his Annals, about file lines 6059-23098, and his autobiography, about 23101-24592. Reiske's five Latin volumes (1789-94) are located, not taken. |
| outside-witness row 9, al-Qalqashandi: on Egypt | filled | `qalqashandi_geographie-und-verwaltung-von-aegypten-deu_wuestenfeld1879.txt` (1879) | coptic-christianity-fatimid-to-mamluk, context |
| outside-witness row 9, al-Qalqashandi: on Syria | filled | `qalqashandi_la-syrie-a-l-epoque-des-mamelouks-fra_gaudefroy-demombynes1923.txt` (1923) | coptic-christianity-fatimid-to-mamluk, context |
| Open-Gaps 264, Library wanted: Rolle's English Psalter commentary | filled | `rolle_psalter-or-psalms-of-david-and-certain-canticles-enm-lat_bramley1884.txt` (1884) | the-english-mystics-and-devout, tradition |
| Open-Gaps 264, Library wanted: Tauler's Middle High German sermons | filled in part | `tauler_ausgewaehlte-predigten-gmh_naumann1914.txt` (1914) | rhineland-mysticism-and-the-friends-of-god, tradition. A selection after Vetter; Vetter (1910) is not on archive.org. |
| Open-Gaps 264, Library wanted: Kempis's Latin Life of Gerard (Pohl's volume 7) | not found | — | Pohl 7 is not on archive.org; the printings of 1615 and 1728 cannot be read at that place. |
| Open-Gaps 267, Library wanted: Books VI to VIII of Bridget's Revelations | filled | `birgitta_revelationes-libri-vi-viii-tomus-2-lat_duranti1628.txt` (1628) | latin-papal-church-avignon-to-lateran-v, tradition |
| Open-Gaps 267, Library wanted: Bridget's Life by her confessors | filled | `birgitta_vita-auctoribus-petro-et-petro-in-scriptores-rerum-suecicarum-3-lat_annerstedt1876.txt` (1876) | latin-papal-church-avignon-to-lateran-v, tradition |
| Open-Gaps 267, Library wanted: Maffeo Vegio's Life of Bernardino | filled | `acta-sanctorum_maii-tomus-5-lat_palme1866.txt` (1866) | observant-reform-and-popular-preaching, tradition |
| Open-Gaps 267, Library wanted: Ockham's philosophical works | filled in part | `ockham_de-sacramento-altaris-lat-eng_birch1930.txt` (1930) | franciscan-order-era-6, tradition. One treatise. |
| Open-Gaps 267, Library wanted: Ockham's Latin letter to the chapter at Assisi | held for Mark | — | Müller's text (1884) is on archive.org only in a Johnson Reprint. |
| Open-Gaps 267, Library wanted: Kallistos's Life of Gregory of Sinai; Palamas's letter from captivity; Petit's article on the Synodikon of Thessalonica | not found | — | Pomialovskii (1894), Neos Hellenomnemon and Échos d'Orient 18 are not on archive.org. |
| Open-Gaps 267, Library wanted: the full Triads of Palamas | none before 1931 | — | First printed 1959. |
| Open-Gaps 271, not held: Basel's session acts (Mansi 29) | filled | `mansi_sacrorum-conciliorum-collectio-tomus-29-1431-1434-lat_welter-facsimile1904.txt` (1904) | latin-papal-church-avignon-to-lateran-v, tradition; the-hussite-and-bohemian-brethren-movement, context |
| Open-Gaps 271, not held: Basel's documents (Mansi 30) | filled | `mansi_sacrorum-conciliorum-collectio-tomus-30-1431-1439-lat_welter-facsimile1904.txt` (1904) | latin-papal-church-avignon-to-lateran-v, tradition; the-hussite-and-bohemian-brethren-movement, context |
| Open-Gaps 271, not held: a Russian text of the time on the rejection of Florence | filled | `akty-istoricheskie_t1-1334-1598-rus_arkheograficheskaia-kommissiia1841.txt` (1841) | muscovite-monastic-christianity, tradition; byzantine-church-palaiologan, context. Simeon of Suzdal's account was not found. |
| Open-Gaps 271, not held: a witness of the time to the burning of Wyclif's bones | not found | — | Not in the Fasciculi zizaniorum (1858). |
| Open-Gaps 271, not held: a roll of Basel's members; a signed list for Haec sancta; Luther at Leipzig; Coptic, Ethiopian and Armenian texts on Florence | not searched | — | Left for a later batch. |

**Cautions the filled texts carry.** Joseph of Volotsk's Life and rule, Kirill's letters and Euthymius's Life of
Hilarion are in Church Slavonic or old Russian with no translation held, and the OCR has steady letter errors. The
Life of Joseph names no author in the OCR. Ibn Battuta, Ibn Khaldun and al-Qalqashandi are held in their
translators' French and German, not their own words; none was read in depth for its passages on Christians.
Jakoubek's tract is kept inside his opponent's reply. Tauler is a selection. Vegio's Life has approximate bounds.

**Not taken.** Every duplicate, reprint, retelling and unreadable scan is listed in the search log.

## Era 7 (1517-1650), filled (2026-11-15): the Who scan's wanted sources, the outside witnesses and the council records

Fifty-seven files. The wants are the era 7 rows of
`Build/Ministry/Operations/Audits/2026-11-12_wanted-sources-combined/Wanted_Sources.md` (person rows 113-120,
outside-witness rows 10-27 and council row 22), the two council rows the era 7 council batch queued here (the
Marburg Colloquy and the Diet of Worms), and the Library items of Open-Gaps 273 and 278. The search record is
`Build/Ministry/Operations/Audits/2026-11-15_library-era7/Search_Log.md`. Every file has a printed imprint of 1930
or earlier, read on its title page or, for sixteen volumes, on the scan's page image. One want was held already.

| want | state | file(s), with the imprint year | shelf |
|---|---|---|---|
| era 7 row 113, Katharina Schütz Zell: her letter to the citizens of Strasbourg and her answer to Rabus (1557) | filled | `fuesslin_beytraege-kirchen-reformations-geschichten-schweitzerland-theil-5-deu_1753.txt` (1753) | lutheran-wittenberg-and-its-congregations, tradition |
| era 7 row 113, Katharina Schütz Zell: a Life with extracts from her letters and her hymn-book preface | filled | `roehrich_mittheilungen-geschichte-evangelischen-kirche-des-elsasses-bd-3-deu_1855.txt` (1855) | lutheran-wittenberg-and-its-congregations, context |
| era 7 row 113, Katharina Schütz Zell: the Entschuldigung of 1524; the hymn-book preface in full; the Miserere exposition of 1558 | not found | — | No scan under four title and author queries. Wackernagel's Bibliographie (1855) prints the hymn book's title only. |
| era 7 row 114, Marie Dentière: the Epistre tres utile (1539) | filled in part | `herminjard_correspondance-des-reformateurs-t5-1538-1539-fra-lat_1878.txt` (1878) | the-reformed-cities-zurich-and-geneva, tradition The editor left passages out. |
| era 7 row 114, Marie Dentière: an opponent's account of her | filled | `jussie_le-levain-du-calvinisme-fra_revilliod-fick1853.txt` (1853) | the-tridentine-church, tradition; the-reformed-cities-zurich-and-geneva, context |
| era 7 row 114, Marie Dentière: the whole Epistre; La guerre et deslivrance (Rilliet 1881) | not found | — | Tome 20 of the Geneva society's Mémoires et documents is not on archive.org. |
| era 7 row 115, Jerónimo Gracián: a work of his own | filled in part | `gracian_tratado-de-la-redempcion-de-captivos-spa_momarte1609.txt` (1609) | carmelite-reform-and-spanish-mystics, tradition A treatise that speaks of his captivity; not the Peregrinación. |
| era 7 row 115, Jerónimo Gracián: the Peregrinación de Anastasio | not found | — | No scan of the Burgos printing of 1905; the edition of 1932-33 is out by date. Mármol's Life (1619) is on archive.org with OCR that cannot be read; not taken. |
| era 7 row 116, Fabian Fucan: Myotei mondo and Ha Daiusu | none found before 1931 | — | Nothing in a Western language; two Japanese-only volumes of 1923 and 1925 were seen and not taken. |
| era 7 row 117, Xu Guangqi: a writing of his own in translation | filled | `chinese-repository_v19-no3-march-1850-paul-su-apology.txt` (1850) | china-mission-born-christianity, tradition One memorial, in English. |
| era 7 row 118, Guaman Poma de Ayala: the Nueva corónica | none before 1931 | — | First reproduced in 1936. Pietschmann's paper of 1908 is not on archive.org. |
| era 7 row 119, Bartolomé de las Casas: the Historia de las Indias | filled | `las-casas_historia-de-las-indias-t1-spa_fuensanta-sancho-rayon1875.txt` (1875) | new-spain-and-andes-mission-born-christianity, tradition |
| era 7 row 119, Bartolomé de las Casas: the Historia de las Indias | filled | `las-casas_historia-de-las-indias-t2-spa_fuensanta-sancho-rayon1875.txt` (1875) | new-spain-and-andes-mission-born-christianity, tradition |
| era 7 row 119, Bartolomé de las Casas: the Historia de las Indias | filled | `las-casas_historia-de-las-indias-t3-spa_fuensanta-sancho-rayon1875.txt` (1875) | new-spain-and-andes-mission-born-christianity, tradition |
| era 7 row 119, Bartolomé de las Casas: the Historia de las Indias | filled | `las-casas_historia-de-las-indias-t4-spa_fuensanta-sancho-rayon1876.txt` (1876) | new-spain-and-andes-mission-born-christianity, tradition |
| era 7 row 119, Bartolomé de las Casas: the Historia de las Indias | filled | `las-casas_historia-de-las-indias-t5-spa_fuensanta-sancho-rayon1876.txt` (1876) | new-spain-and-andes-mission-born-christianity, tradition |
| era 7 row 119, Bartolomé de las Casas: the Brevísima relación in Spanish | filled | `las-casas_brevissima-relacion-de-la-destruycion-de-las-indias-spa_cadiz1821.txt` (1821) | new-spain-and-andes-mission-born-christianity, tradition |
| era 7 row 119, Bartolomé de las Casas: the Brevísima relación in English, with a Life | filled | `macnutt_bartholomew-de-las-casas-his-life-apostolate-and-writings_1909.txt` (1909) | new-spain-and-andes-mission-born-christianity, tradition; new-spain-and-andes-mission-born-christianity, context |
| era 7 row 120, Bernardino de Sahagún: the Historia general, Books I-XI | filled | `sahagun_historia-general-de-las-cosas-de-nueva-espana-t1-spa_bustamante1829.txt` (1829) | new-spain-and-andes-mission-born-christianity, tradition |
| era 7 row 120, Bernardino de Sahagún: the Historia general, Books I-XI | filled | `sahagun_historia-general-de-las-cosas-de-nueva-espana-t2-spa_bustamante1829.txt` (1829) | new-spain-and-andes-mission-born-christianity, tradition |
| era 7 row 120, Bernardino de Sahagún: the Historia general, Books I-XI | filled | `sahagun_historia-general-de-las-cosas-de-nueva-espana-t3-spa_bustamante1830.txt` (1830) | new-spain-and-andes-mission-born-christianity, tradition |
| era 7 row 120, Bernardino de Sahagún: the Historia general, Book XII | filled | `sahagun_historia-de-la-conquista-de-mexico-libro-12-spa_bustamante1829.txt` (1829) | new-spain-and-andes-mission-born-christianity, tradition |
| era 7 row 120, Bernardino de Sahagún: the Nahuatl of his informants (Seler 1927); the Colloquios | not found; held for Mark | — | Seler (1927) is not on archive.org. The Colloquios (Pou y Martí, 1924) is probably in a volume of the Miscellanea Ehrle that archive.org marks access-restricted; not taken. |
| outside-witness row 10, Kâtib Çelebi | filled in part | `katib-celebi_history-of-the-maritime-wars-of-the-turks-chapters-1-4_mitchell1831.txt` (1831) | orthodoxy-under-the-ottomans-parish-millet-and-n, context Chapters I-IV; no more was translated. |
| outside-witness row 11, Evliya Çelebi: the Travels in English | filled | `evliya-celebi_narrative-of-travels-v1-pt1_hammer1834.txt` (1834) | orthodoxy-under-the-ottomans-parish-millet-and-n, context |
| outside-witness row 11, Evliya Çelebi: the Travels in English | filled | `evliya-celebi_narrative-of-travels-v1-pt2_hammer1846.txt` (1846) | orthodoxy-under-the-ottomans-parish-millet-and-n, context |
| outside-witness row 11, Evliya Çelebi: the Travels in English | filled | `evliya-celebi_narrative-of-travels-v2_hammer1850.txt` (1850) | orthodoxy-under-the-ottomans-parish-millet-and-n, context |
| outside-witness rows 12-14, Peçevi, Mustafa Ali, Selaniki | not found | — | No translation printed by 1930 was found; the Ottoman-script printing of Peçevi (1866) cannot be read in the OCR and was not taken. |
| outside-witness row 15, Joseph ha-Kohen: Divrei ha-Yamim in English | filled | `joseph-ha-kohen_chronicles-of-rabbi-joseph-ben-joshua-ben-meir-v1_bialloblotzky1835.txt` (1835) | the-tridentine-church, context |
| outside-witness row 15, Joseph ha-Kohen: Divrei ha-Yamim in English | filled | `joseph-ha-kohen_chronicles-of-rabbi-joseph-ben-joshua-ben-meir-v2_bialloblotzky1836.txt` (1836) | the-tridentine-church, context |
| outside-witness row 15, Joseph ha-Kohen: Emek ha-Bakha in French | filled | `joseph-ha-kohen_la-vallee-des-pleurs-emek-ha-bakha-fra_see1881.txt` (1881) | the-tridentine-church, context |
| outside-witness row 16, Samuel Usque: the Consolaçam | filled | `usque_consolacam-as-tribulacoens-de-israel-por_mendes-dos-remedios1906.txt` (1906) | the-tridentine-church, context |
| outside-witness rows 17-18, Gedaliah ibn Yahya; David Gans | not found | — | No scan under any spelling tried. |
| outside-witness row 19, Solomon ibn Verga: Shevet Yehudah in Latin | filled | `ibn-verga_historia-judaica-shevet-yehudah-lat_gentius1651.txt` (1651) | the-tridentine-church, context |
| outside-witness row 20, Jacques-Auguste de Thou | located | — | The Latin of 1733 (seven volumes) and the French of 1734 (sixteen) are on archive.org in part; not taken for their length. His De vita sua (1621) has poor OCR and no title page in the scan; not taken. |
| outside-witness row 21, Guicciardini: the Storia d'Italia | filled | `guicciardini_la-storia-d-italia-v1-ita_gherardi1919.txt` (1919) | the-tridentine-church, latin-papal-church-avignon-to-lateran-v, context |
| outside-witness row 21, Guicciardini: the Storia d'Italia | filled | `guicciardini_la-storia-d-italia-v2-ita_gherardi1919.txt` (1919) | the-tridentine-church, latin-papal-church-avignon-to-lateran-v, context |
| outside-witness row 21, Guicciardini: the Storia d'Italia | filled | `guicciardini_la-storia-d-italia-v3-ita_gherardi1919.txt` (1919) | the-tridentine-church, latin-papal-church-avignon-to-lateran-v, context |
| outside-witness row 21, Guicciardini: the Storia d'Italia | filled | `guicciardini_la-storia-d-italia-v4-ita_gherardi1919.txt` (1919) | the-tridentine-church, latin-papal-church-avignon-to-lateran-v, context |
| outside-witness row 22, Machiavelli: his writings in English | filled | `machiavelli_historical-political-and-diplomatic-writings-v1_detmold1882.txt` (1882) | latin-papal-church-avignon-to-lateran-v, the-tridentine-church, context |
| outside-witness row 22, Machiavelli: his writings in English | filled | `machiavelli_historical-political-and-diplomatic-writings-v2_detmold1882.txt` (1882) | latin-papal-church-avignon-to-lateran-v, the-tridentine-church, context |
| outside-witness row 22, Machiavelli: his writings in English | filled | `machiavelli_historical-political-and-diplomatic-writings-v3_detmold1882.txt` (1882) | latin-papal-church-avignon-to-lateran-v, the-tridentine-church, context |
| outside-witness row 22, Machiavelli: his writings in English | filled | `machiavelli_historical-political-and-diplomatic-writings-v4_detmold1882.txt` (1882) | latin-papal-church-avignon-to-lateran-v, the-tridentine-church, context |
| outside-witness row 23, Jean Bodin: the Six Books in English | filled | `bodin_six-bookes-of-a-commonweale_knolles1606.txt` (1606) | the-huguenots, context |
| outside-witness row 23, Jean Bodin: the Colloquium heptaplomeres | filled | `bodin_colloquium-heptaplomeres-lat_noack1857.txt` (1857) | the-huguenots, context |
| outside-witness row 24, Montaigne: the Essays in Florio's English | filled | `montaigne_essays-v1_florio-saintsbury1892.txt` (1892) | the-huguenots, context |
| outside-witness row 24, Montaigne: the Essays in Florio's English | filled | `montaigne_essays-v2_florio-saintsbury1893.txt` (1893) | the-huguenots, context |
| outside-witness row 24, Montaigne: the Essays in Florio's English | filled | `montaigne_essays-v3_florio-saintsbury1893.txt` (1893) | the-huguenots, context |
| outside-witness row 25, Vasari | located | — | Foster's English (1850-52, five volumes) and de Vere's (1912-15, ten) are on archive.org in part; not taken for their length. |
| outside-witness row 26, Leo Africanus | filled | `leo-africanus_history-and-description-of-africa-v1_pory-brown1896.txt` (1896) | the-coptic-church-under-the-ottomans, context |
| outside-witness row 26, Leo Africanus | filled | `leo-africanus_history-and-description-of-africa-v2_pory-brown1896.txt` (1896) | the-coptic-church-under-the-ottomans, context |
| outside-witness row 26, Leo Africanus | filled | `leo-africanus_history-and-description-of-africa-v3_pory-brown1896.txt` (1896) | the-coptic-church-under-the-ottomans, context |
| outside-witness row 27, Busbecq: the Turkish Letters and the letters from France | filled | `busbecq_life-and-letters-v1_forster-daniell1881.txt` (1881) | orthodoxy-under-the-ottomans-parish-millet-and-n, context |
| outside-witness row 27, Busbecq: the Turkish Letters and the letters from France | filled | `busbecq_life-and-letters-v2_forster-daniell1881.txt` (1881) | the-huguenots, context |
| council row, Marburg Colloquy (1529): the colloquy's record, first choice (Schirrmacher) | filled | `schirrmacher_briefe-und-acten-marburg-1529-augsburg-1530-lat-deu_1876.txt` (1876) | lutheran-wittenberg-and-its-congregations, tradition; the-reformed-cities-zurich-and-geneva, context A Latin report of the sessions (OCR lines 1210-1836); the articles are not printed in it. The host calls the item a reprint of 1968, which the scan is not. |
| council row, Marburg Colloquy (1529): the participants' reports and the signed articles (Weimar edition 30/3) | filled | `luther_werke-kritische-gesamtausgabe-bd-30-abt-3-deu-lat_weimar1910.txt` (1910) | lutheran-wittenberg-and-its-congregations, the-reformed-cities-zurich-and-geneva, tradition; lutheran-wittenberg-and-its-congregations, tradition |
| council row, Marburg Colloquy (1529): Jacobs's Book of Concord, vol. II | not taken | — | The only scan is an undated upload whose title-page year was not read. Erichson (1880) is a narrative with poor OCR; not taken. |
| council row, Diet of Worms (1521): the Diet's acts (Reichstagsakten II) | filled | `deutsche-reichstagsakten_juengere-reihe-bd-2-reichstag-zu-worms-1521-deu-lat-fra_wrede1896.txt` (1896) | lutheran-wittenberg-and-its-congregations, tradition; the-tridentine-church, context |
| council row, Diet of Worms (1521): Kidd's Documents (also Marburg and Augsburg) | filled | `kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt` (1911) | lutheran-wittenberg-and-its-congregations, tradition; the-reformed-cities-zurich-and-geneva, tradition; the-tridentine-church, context |
| Wanted Sources council row 22, Colloquy of Poissy (1561) | held already | — | `beza_histoire-ecclesiastique-t1-fra_baum-cunitz1883.txt`, the chapter 'Le Colloque de Poissy' from about file line 26871, with Beza's speech; the councils scan already says so. |
| Open-Gaps 273, not held: Aleander's dispatches | filled | `balan_monumenta-reformationis-lutheranae-1521-1525-lat-ita_1884.txt` (1884) | the-tridentine-church, tradition; lutheran-wittenberg-and-its-congregations, context |
| Open-Gaps 273, not held: Luther's Worms speech in its own language; Charles V's French declaration; the Edict | filled | — | The Reichstagsakten volume has the hearing, the declaration in French (no. 82) and the Edict in full in German (no. 92). Kidd has the speech in Latin, the declaration in English and the Edict in Latin extracts. |
| Open-Gaps 273, not held: the Confutatio pontificia, Latin | filled | `corpus-reformatorum_v27-confutatio-et-apologia-confessionis-augustanae-lat-deu_bindseil1859.txt` (1859) | the-tridentine-church, tradition; lutheran-wittenberg-and-its-congregations, tradition |
| Open-Gaps 273, not held: the Confutatio pontificia, English | filled | `reu_augsburg-confession-collection-of-sources_1930.txt` (1930) | lutheran-wittenberg-and-its-congregations, tradition; the-tridentine-church, context Imprint 1930. |
| Open-Gaps 273, not held: the full recess of 19 November 1530 | filled in part | `foerstemann_urkundenbuch-reichstag-zu-augsburg-1530-bd-2-deu-lat_1835.txt` (1835) | lutheran-wittenberg-and-its-congregations, tradition The recesses of 22 September and 13 October are printed; the editor leaves out the text of 19 November as well enough known. Kidd and Reu also print the recess of 22 September. |
| Open-Gaps 273, not held: a Campeggio document of 1530 | filled | `laemmer_monumenta-vaticana-historiam-ecclesiasticam-saeculi-xvi-lat-ita_1861.txt` (1861) | the-tridentine-church, tradition; lutheran-wittenberg-and-its-congregations, context |
| Open-Gaps 273, not held: Luther's Coburg letters, in the original | filled | `luther_briefe-sendschreiben-und-bedenken-theil-4-lat-deu_de-wette1827.txt` (1827) | lutheran-wittenberg-and-its-congregations, tradition |
| Open-Gaps 273, not held: Luther's Coburg letters, in English | filled | `luther_letters-of-martin-luther_currie1908.txt` (1908) | lutheran-wittenberg-and-its-congregations, tradition |
| Open-Gaps 273, not held: Herminjard (for Chanforan) | filled | `herminjard_correspondance-des-reformateurs-t2-1527-1532-fra-lat_1868.txt` (1868) | the-waldensian-reformed-union, context (needs-ruling); the-reformed-cities-zurich-and-geneva, tradition A letter from the valleys and the editor's notes; no account of the assembly by one who was there. |
| Open-Gaps 273, not held: Scultetus's Annales | located | — | The scan of 1618 holds the first decade only (1516-1525); von der Hardt's reprint (1717) runs to 1535 but its OCR is poor and the 1532 passage was not found. Neither taken. |
| Open-Gaps 273, not held: the Olivetan Bible with its Apologie du translateur | held for Mark | — | The scan of the 1535 Bible carries the French national library's notice on commercial reuse, and its black letter cannot be read in the OCR. Reuss (1866) describes the preface and does not print it. |
| Open-Gaps 273, not held: the Chanforan manuscript at Dublin | not searched | — | A manuscript; no printing was looked for beyond Herminjard. |
| Open-Gaps 278, Library items: a clean copy of Pallavicino, book 13 | filled | `pallavicino_istoria-del-concilio-di-trento-tomo7-libri13-14-ita_classici-sacri1846.txt` (1846) | the-tridentine-church, context Books XIII and XIV. The lost word is 'nota': 'lungi da ogni nota' (about OCR line 5333). |
| Open-Gaps 278, not held: the colloquy book and agreed articles of Regensburg (1541) | held in part | — | `kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt`, nos. 136-140 (from about file line 19426): a history of the meeting, the agreement on justification in Latin, and letters. The whole book was not searched. |
| Open-Gaps 278, not held: Calvin's Latin letters of 1541 | not found | — | Volumes X, XII and XIII of the Opera are on archive.org in the series already used; volume XI was not found under four queries. |
| Open-Gaps 278, not held: Massarelli's diaries | held for Mark | — | Every scan of the Concilium Tridentinum volumes on archive.org is dated 1964 by the host; none was opened. |

**Cautions the filled texts carry.**
- Katharina Zell: her own words are in Füsslin's reprint of 1753, in black letter the OCR reads only fairly;
  Rabus's letters stand in the same section. Röhrich is a Life of 1855 that quotes her.
- Marie Dentière: Herminjard prints the Epistre with passages left out. Jeanne de Jussie is an opponent.
- Gracián: the treatise speaks of his captivity; it is not his own account of his life.
- Xu Guangqi: one memorial, in an unnamed translator's English of 1850. The heading dates the charge against the
  Jesuits 1617.
- Las Casas: he speaks as an eyewitness in the first person in every volume; from volume IV he tells his own
  actions in the third person, as "el clérigo Casas". The Historia and the Cádiz Brevísima are in Spanish;
  MacNutt's English of the Brevísima is of 1909.
- Sahagún: Bustamante's Spanish only. The Nahuatl of his informants is not held, and the notes and supplements
  are the editor's.
- Marburg: Schirrmacher's Latin report comes from Aurifaber's collection, the Wittenberg side; it does not print
  the articles, and his German parts are poorly read. The Weimar volume holds the reports of Hedio, the
  Anonymous, Collin, Osiander and Brenz and the articles with their signatures. Kidd prints the fifteenth
  article only, in a Latin version, with nine signatures.
- Worms: the Edict is in full, in German, in the Reichstagsakten (no. 92); Kidd has Latin extracts, and the
  emperor's declaration in English only. Balan's index dates Aleander's letters nos. 61, 64, 67 and 70 to 5, 16,
  18 and 19 April 1521; no. 68 is the "Acta comparitionis Lutheri".
- Trent: the clean Pallavicino volume holds Books XIII and XIV only.
- Augsburg: the recess of 19 November is not held as a text; Förstemann leaves it out as well enough known and
  prints those of 22 September and 13 October. Corpus Reformatorum 27 has the Confutatio in Latin and in German.
  Reu's English uses Jacobs's translations, by his preface; his imprint is 1930 and the preface is dated 15
  December 1930.
- The outside witnesses are held in their translators' English, French and Latin, except Usque (Portuguese),
  Guicciardini (Italian) and Bodin's Colloquium (Latin). None was read in depth. The Latin Shevet Yehudah names
  its author in the translator's preface, not on the title page. Sée's Vallée des pleurs carries the notes and
  appendix of a later "Correcteur" in the text. The first volume of the Chronicles does not name its translator.
  Kâtib Çelebi is four chapters. The title page of Evliya's second part says "Part I".

**Not taken.** Every duplicate, reprint, long set and unreadable scan is listed in the search log.

## Era 9 (1815-1906), batch 1 (2026-11-15): the major figures of the Who scan's wanted sources

Ninety-nine files for the 63 person rows marked major in
`Build/Ministry/Operations/Audits/2026-11-12_wanted-sources-combined/Wanted_Sources.md` (rows 163-225). The search
record is `Build/Ministry/Operations/Audits/2026-11-15_library-era9/Search_Log.md`. Every file has a printed
imprint year of 1930 or earlier, read on its title page or, for eighteen volumes, on the scan's page image. The
rows not marked major (226-330), the era 9 outside witnesses, the council records and the held eras 8-9 items
are left for the next batches. One want was held already.

| want | state | file(s), with the imprint year | shelf |
|---|---|---|---|
| era 9 row 163, Barton W. Stone: his own Biography | filled | `stone_biography-of-elder-barton-warren-stone_rogers1847.txt` (1847); 146,459 words; eng | the-stone-campbell-restoration-movement, tradition |
| era 9 row 164, Alexander Campbell: a Life (Richardson, vol. 1) | filled | `richardson_memoirs-of-alexander-campbell-v1_1868.txt` (1868); 188,994 words; eng | the-stone-campbell-restoration-movement, context |
| era 9 row 164, Alexander Campbell: a Life (Richardson, vol. 2) | filled | `richardson_memoirs-of-alexander-campbell-v2_1870.txt` (1870); 221,572 words; eng | the-stone-campbell-restoration-movement, context |
| era 9 row 164, Alexander Campbell: one volume of the Christian Baptist | filled | `campbell_christian-baptist-v5_bethany1828.txt` (1828); 155,862 words; eng | the-stone-campbell-restoration-movement, tradition |
| era 9 row 165, Charles G. Finney: Lectures on Revivals of Religion | filled | `finney_lectures-on-revivals-of-religion_6th-ed1835.txt` (1835); 207,129 words; eng | the-second-great-awakening-and-camp-meeting-worl, tradition |
| era 9 row 165, Charles G. Finney: his Memoirs | filled | `finney_memoirs-of-rev-charles-g-finney_1876.txt` (1876); 176,972 words; eng | the-second-great-awakening-and-camp-meeting-worl, tradition (decided 15 November, batch 2a) |
| era 9 row 166, Phoebe Palmer: The Way of Holiness | filled | `palmer_way-of-holiness_1843.txt` (1843); 50,843 words; eng | the-holiness-movement, tradition |
| era 9 row 166, Phoebe Palmer: a Life with her letters | filled | `wheatley_life-and-letters-of-mrs-phoebe-palmer_1876.txt` (1876); 235,522 words; eng | the-holiness-movement, context |
| era 9 row 167, Dwight L. Moody: the Life by his son | filled | `moody-w-r_life-of-dwight-l-moody_1900.txt` (1900); 180,120 words; eng | the-sunday-school-and-bible-institute-movement, context |
| era 9 row 172, William Miller: his own Views of the Prophecies | filled | `miller_views-of-the-prophecies-and-prophetic-chronology_himes1842.txt` (1842); 90,391 words; eng | restorationist-apocalyptic-ferment-and-adventism, tradition |
| era 9 row 172, William Miller: a Life told by a disciple | filled | `bliss_memoirs-of-william-miller_1853.txt` (1853); 178,678 words; eng | restorationist-apocalyptic-ferment-and-adventism, context |
| era 9 row 173, Ellen G. White: Life Sketches | filled | `white_life-sketches-of-ellen-g-white_1915.txt` (1915); 140,745 words; eng | restorationist-apocalyptic-ferment-and-adventism, seventh-day-adventist-church-twentieth-century, tradition |
| era 9 row 215, Washington Gladden: Applied Christianity | filled | `gladden_applied-christianity_9th-ed1897.txt` (1897); 76,263 words; eng | the-social-gospel, tradition |
| era 9 row 216, Charles A. Briggs: his own defence at the trial | filled | `briggs_defence-before-the-presbytery-of-new-york_1893.txt` (1893); 87,020 words; eng | the-mainline-century-liberal-and-neo-orthodox, antecedent (decided 15 November, batch 2a) |
| era 9 row 216, Charles A. Briggs: the trial record, part I | filled | `briggs-trial_case-against-professor-briggs-pt1_1892.txt` (1892); 56,636 words; eng | the-mainline-century-liberal-and-neo-orthodox, context (decided 15 November, batch 2a) |
| era 9 row 216, Charles A. Briggs: the trial record, part III | filled | `briggs-trial_case-against-professor-briggs-pt3_1893.txt` (1893); 107,259 words; eng | the-mainline-century-liberal-and-neo-orthodox, context (decided 15 November, batch 2a) |
| era 9 row 217, A. A. Hodge and B. B. Warfield: Inspiration, Presbyterian Review, April 1881 | filled | `presbyterian-review_v2-no6-april-1881-inspiration.txt` (1881); 108,871 words; eng | fundamentalism-1910-1970s, antecedent (decided 15 November, batch 2a) |
| era 9 row 218, David Lipscomb: his own writing (the 1906 census letters were not found) | filled | `lipscomb_queries-and-answers_shepherd1910.txt` (1910); 211,569 words; eng | churches-of-christ-twentieth-century, tradition |
| era 9 row 174, Joseph Smith: his own History | filled | `smith-joseph_history-of-the-church-v1_roberts1902.txt` (1902); 266,920 words; eng | latter-day-saints-lds, tradition |
| era 9 row 174, Joseph Smith: the Doctrine and Covenants | filled | `latter-day-saints_doctrine-and-covenants_kirtland1835.txt` (1835); 117,424 words; eng | latter-day-saints-lds, tradition |
| era 9 row 174, Joseph Smith: a life told by another (his mother) | filled | `smith-lucy_biographical-sketches-of-joseph-smith_1853.txt` (1853); 104,546 words; eng | latter-day-saints-lds, tradition |
| era 9 row 175, Brigham Young: the Journal of Discourses, vol. 1 | filled | `journal-of-discourses_v1_watt1854.txt` (1854); 256,045 words; eng | latter-day-saints-lds, tradition |
| era 9 row 175, Brigham Young: a life told by another | filled | `tullidge_life-of-brigham-young_1876.txt` (1876); 150,550 words; eng | latter-day-saints-lds, context |
| era 9 row 176, Charles Taze Russell: Millennial Dawn, vol. 1 | filled | `russell_millennial-dawn-v1-plan-of-the-ages_1886.txt` (1886); 104,879 words; eng | jehovah-s-witnesses-bible-students, tradition |
| era 9 row 177, Mary Baker Eddy: Science and Health | filled | `eddy_science-and-health-with-key-to-the-scriptures_161st-ed1899.txt` (1899); 215,874 words; eng | christian-science, tradition |
| era 9 row 177, Mary Baker Eddy: Retrospection and Introspection | filled | `eddy_retrospection-and-introspection_1892.txt` (1892); 19,189 words; eng | christian-science, tradition |
| era 9 row 178, John Thomas: Elpis Israel | filled | `thomas_elpis-israel_1849.txt` (1849); 250,733 words; eng | christadelphians, tradition |
| era 9 row 180, John Humphrey Noyes: his own writing | filled | `noyes_history-of-american-socialisms_1870.txt` (1870); 192,303 words; eng | oneida-community, tradition |
| era 9 row 180, John Humphrey Noyes: his talks to the community | filled | `noyes_home-talks-v1_barron-miller1875.txt` (1875); 81,372 words; eng | oneida-community, tradition |
| era 9 row 180, John Humphrey Noyes: his religious experience, compiled from his writings | filled | `noyes_religious-experience-of-john-humphrey-noyes_gw-noyes1923.txt` (1923); 114,933 words; eng | oneida-community, context (decided 15 November, batch 2a) |
| era 9 row 184, Theodore Parker: his own writing | filled | `parker_discourse-of-matters-pertaining-to-religion_3rd-ed1847.txt` (1847); 142,908 words; eng | american-unitarianism-universalism-consolidations, tradition |
| era 9 row 184, Theodore Parker: his sermons | filled | `parker_ten-sermons-of-religion_2nd-ed1861.txt` (1861); 99,459 words; eng | american-unitarianism-universalism-consolidations, tradition |
| era 9 row 184, Theodore Parker: a Life with his letters (vol. 1) | filled | `weiss_life-and-correspondence-of-theodore-parker-v1_1864.txt` (1864); 255,131 words; eng | american-unitarianism-universalism-consolidations, context |
| era 9 row 184, Theodore Parker: a Life with his letters (vol. 2) | filled | `weiss_life-and-correspondence-of-theodore-parker-v2_1864.txt` (1864); 281,575 words; eng | american-unitarianism-universalism-consolidations, context |
| era 9 row 168, Charles Haddon Spurgeon: the Autobiography, vol. 1 | filled | `spurgeon_autobiography-v1-1834-1854_1897.txt` (1897); 175,855 words; eng | nineteenth-century-baptists, tradition |
| era 9 row 168, Charles Haddon Spurgeon: one volume of the Metropolitan Tabernacle Pulpit | filled | `spurgeon_metropolitan-tabernacle-pulpit-v16-1870_1871.txt` (1871); 445,705 words; eng | nineteenth-century-baptists, tradition |
| era 9 row 169, Elias Hicks: his Journal | filled | `hicks_journal-of-the-life-and-religious-labours_1832.txt` (1832); 173,374 words; eng | nineteenth-century-quakerism-separations, tradition |
| era 9 row 169, Elias Hicks: the Orthodox side's account | filled | `philadelphia-yearly-meeting_declaration-respecting-those-who-have-separated_1828.txt` (1828); 68,865 words; eng | nineteenth-century-quakerism-separations, tradition |
| era 9 row 170, Joseph John Gurney: his Observations | filled | `gurney_observations-on-the-religious-peculiarities-of-the-society-of-friends_1824.txt` (1824); 113,272 words; eng | nineteenth-century-quakerism-separations, tradition |
| era 9 row 170, Joseph John Gurney: the Memoirs, vol. 1 | filled | `braithwaite_memoirs-of-joseph-john-gurney-v1_1854.txt` (1854); 189,224 words; eng | nineteenth-century-quakerism-separations, context |
| era 9 row 170, Joseph John Gurney: the Memoirs, vol. 2 | filled | `braithwaite_memoirs-of-joseph-john-gurney-v2_1854.txt` (1854); 199,909 words; eng | nineteenth-century-quakerism-separations, context |
| era 9 row 171, William Knibb: a Life | filled | `hinton_memoir-of-william-knibb_2nd-ed1849.txt` (1849); 217,878 words; eng | caribbean-churches-of-slavery-and-emancipation, context |
| era 9 row 171, William Knibb: a fellow missionary's account of Jamaica | filled | `phillippo_jamaica-its-past-and-present-state_1843.txt` (1843); 137,560 words; eng | caribbean-churches-of-slavery-and-emancipation, tradition |
| era 9 row 179, Edward Irving: his collected writings, vol. 5 | filled | `irving_collected-writings-v5_carlyle1866.txt` (1866); 240,993 words; eng | catholic-apostolic-church-irvingites, tradition (decided 15 November, batch 2a) |
| era 9 row 179, Edward Irving: a Life (vol. 1) | filled | `oliphant_life-of-edward-irving-v1_1862.txt` (1862); 136,028 words; eng | catholic-apostolic-church-irvingites, context |
| era 9 row 179, Edward Irving: a Life (vol. 2) | filled | `oliphant_life-of-edward-irving-v2_1862.txt` (1862); 197,494 words; eng | catholic-apostolic-church-irvingites, context |
| era 9 row 182, Anthony Norris Groves: the memoir by his widow, from his journals and letters | filled | `groves_memoir-of-anthony-norris-groves_3rd-ed1859.txt` (1859); 266,660 words; eng | plymouth-brethren-and-dispensational-formation, tradition |
| era 9 row 182, Anthony Norris Groves: his journal | filled | `groves_journal-of-a-residence-at-bagdad-1830-1831_1832.txt` (1832); 88,199 words; eng | plymouth-brethren-and-dispensational-formation, tradition |
| era 9 row 183, George Muller: his Narrative, fourth part | filled | `muller_narrative-of-the-lords-dealings-pt4_1856.txt` (1856); 171,456 words; eng | plymouth-brethren-and-dispensational-formation, tradition |
| era 9 row 188, John Henry Newman: the Apologia | filled | `newman_apologia-pro-vita-sua_1864.txt` (1864); 169,395 words; eng | the-oxford-movement-and-anglo-catholic-revival, catholic-church-long-nineteenth-century, tradition |
| era 9 row 188, John Henry Newman: Tract 90 | filled | `newman_tract-90-remarks-on-certain-passages-in-the-thirty-nine-articles_2nd-ed1841.txt` (1841); 35,662 words; eng | the-oxford-movement-and-anglo-catholic-revival, tradition |
| era 9 row 189, John Keble: the Assize sermon of 1833 | filled | `keble_national-apostasy-assize-sermon_1833.txt` (1833); 5,642 words; eng | the-oxford-movement-and-anglo-catholic-revival, tradition |
| era 9 row 189, John Keble: a Life (vol. 1) | filled | `coleridge_memoir-of-the-rev-john-keble-v1_2nd-ed1869.txt` (1869); 81,238 words; eng | the-oxford-movement-and-anglo-catholic-revival, context |
| era 9 row 190, Edward Bouverie Pusey: Liddon's Life, vol. 1 | filled | `liddon_life-of-edward-bouverie-pusey-v1_1893.txt` (1893); 209,678 words; eng | the-oxford-movement-and-anglo-catholic-revival, context |
| era 9 row 190, Edward Bouverie Pusey: a sermon of his own | filled | `pusey_do-all-to-the-lord-jesus-sermon_boston1864.txt` (1864); 5,850 words; eng | the-oxford-movement-and-anglo-catholic-revival, tradition |
| era 9 row 190, Edward Bouverie Pusey: his letters | filled | `pusey_spiritual-letters_johnston-newbolt1898.txt` (1898); 97,696 words; eng | the-oxford-movement-and-anglo-catholic-revival, tradition |
| era 9 row 191, William Booth: In Darkest England and the Way Out | filled | `booth_in-darkest-england-and-the-way-out_1890.txt` (1890); 129,128 words; eng | the-salvation-army, tradition |
| era 9 row 214, Evan Roberts: a Life, in Welsh | filled | `phillips_evan-roberts-ai-waith-cym_1912.txt` (1912); 129,838 words; cym | the-1904-07-revival-family-wales-mukti-india-pyo, context (decided 15 November, batch 2a) |
| era 9 row 222, William Clowes: his Journals | filled | `clowes_journals-of-william-clowes_1844.txt` (1844); 115,023 words; eng | nineteenth-century-methodism, tradition |
| era 9 row 222, Hugh Bourne: a Life | filled | `antliff_life-of-the-venerable-hugh-bourne_1872.txt` (1872); 167,409 words; eng | nineteenth-century-methodism, context |
| era 9 row 193, Abraham Kuyper: a Dutch work of his own | filled | `kuyper_tractaat-van-de-reformatie-der-kerken-nld_1883.txt` (1883); 90,480 words; nld | dutch-neo-calvinism-secession-churches, tradition |
| era 9 row 194, Herman Bavinck: an English print of his own lectures | filled | `bavinck_philosophy-of-revelation_1909.txt` (1909); 110,728 words; eng | dutch-neo-calvinism-secession-churches, tradition (decided 15 November, batch 2a) |
| era 9 row 194, Herman Bavinck: his own summary of doctrine, in Dutch (not the Dogmatiek) | filled | `bavinck_magnalia-dei-nld_1909.txt` (1909); 276,477 words; nld | dutch-neo-calvinism-secession-churches, tradition (decided 15 November, batch 2a) |
| era 9 row 196, C. F. W. Walther: Der Lutheraner, the first year | filled | `walther_der-lutheraner-jg1-1844-1845-deu_st-louis1844.txt` (1844); 148,394 words; deu | confessional-lutheran-revival-emigrations, tradition |
| era 9 row 221, Adolf von Harnack: What Is Christianity?, in English | filled | `harnack_what-is-christianity_saunders1901.txt` (1901); 87,707 words; eng | the-mainline-century-liberal-and-neo-orthodox, tradition |
| era 9 row 221, Adolf von Harnack: Das Wesen des Christentums | filled | `harnack_das-wesen-des-christentums-deu_1900.txt` (1900); 66,516 words; deu | the-mainline-century-liberal-and-neo-orthodox, tradition |
| era 9 row 223, Theodor Fliedner: a Life, in English | filled | `fliedner-life_life-of-pastor-fliedner-of-kaiserswerth_winkworth1867.txt` (1867); 54,506 words; eng | the-reveil-and-inner-mission-awakening, context |
| era 9 row 223, the Fliedners: an English account of Kaiserswerth | filled | `kaiserswerth_institution-of-kaiserswerth-on-the-rhine_1851.txt` (1851); 8,938 words; eng | the-reveil-and-inner-mission-awakening, context |
| era 9 row 223, the Fliedners: Kaiserswerth's own jubilee memoir, in German | filled | `disselhoff_jubilate-denkschrift-kaiserswerth-deu_1886.txt` (1886); 188,677 words; deu | the-reveil-and-inner-mission-awakening, tradition (decided 15 November, batch 2a) |
| era 9 row 224, Hendrik de Cock: two of his first writings | filled | `cock_twee-der-eerste-geschriften-nld_1882.txt` (1882); 29,001 words; nld | dutch-neo-calvinism-secession-churches, tradition |
| era 9 row 225, Paul Petter Waldenstrom: a book of his in English | filled | `waldenstrom_blood-of-jesus_princell1888.txt` (1888); 17,269 words; eng | laestadianism-and-the-nordic-revivals, tradition |
| era 9 row 195, Ignaz von Dollinger: his declarations and letters on the Vatican decrees, in English | filled | `dollinger_declarations-and-letters-on-the-vatican-decrees-1869-1887_1891.txt` (1891); 42,789 words; eng | old-catholic-churches-union-of-utrecht, tradition |
| era 9 row 201, Cyril IV: a church history of Egypt before 1931 | filled | `butcher_story-of-the-church-of-egypt-v2_1897.txt` (1897); 144,216 words; eng | coptic-revival-under-cyril-iv, context |
| era 9 row 200, Joseph Audo: the acts of the Vatican council | filled | `collectio-lacensis_t7-acta-et-decreta-concilii-vaticani-lat_1892.txt` (1892); 1,181,347 words; lat | catholic-church-long-nineteenth-century, tradition |
| era 9 row 202, Ioann Veniaminov: his Notes on the Unalaska islands, part 1 | filled | `veniaminov_zapiski-ob-ostrovakh-unalashkinskago-otdela-ch1-rus_1840.txt` (1840); 66,278 words; rus | alaskan-mission-herman-veniaminov, tradition |
| era 9 row 202, Ioann Veniaminov: his Notes on the Unalaska islands, part 2 | filled | `veniaminov_zapiski-ob-ostrovakh-unalashkinskago-otdela-ch2-rus_1840.txt` (1840); 78,182 words; rus | alaskan-mission-herman-veniaminov, tradition |
| era 9 row 202, Ioann Veniaminov: an English account before 1931 | filled | `hale_innocent-of-moscow-apostle-of-kamchatka-and-alaska_1888.txt` (1888); 8,743 words; eng | alaskan-mission-herman-veniaminov, context |
| era 9 row 198, Nikolai of Japan: a Russian account of the Japan mission | filled | `pravoslavie-v-iaponii_pravoslavie-v-iaponii-rus_1889.txt` (1889); 3,933 words; rus | russian-church-synodal-century, japanese-christianity-hidden-emergence-meiji, context |
| era 9 row 185, Hong Xiuquan: the kingdom's own printed books, in translation | filled | `medhurst_pamphlets-issued-by-the-chinese-insurgents-at-nan-king_1853.txt` (1853); 106,466 words; eng | taiping-heavenly-kingdom, tradition |
| era 9 row 185, Hong Xiuquan: an outside account | filled | `callery-yvan_history-of-the-insurrection-in-china_oxenford1854.txt` (1854); 88,299 words; eng | taiping-heavenly-kingdom, context |
| era 9 row 185, Hong Xiuquan: an account that quotes the record of his visions | filled | `lindley_ti-ping-tien-kwoh-v1_1866.txt` (1866); 156,700 words; eng | taiping-heavenly-kingdom, context (decided 15 November, batch 2a) |
| era 9 row 203, Samuel Ajayi Crowther: his journal of 1854 | filled | `crowther_journal-of-an-expedition-up-the-niger-and-tshadda_1855.txt` (1855); 68,238 words; eng | the-missionary-movement-s-native-churches-seramp, tradition |
| era 9 row 203, Samuel Ajayi Crowther: his journal of 1841 | filled | `schon-crowther_journals-of-the-niger-expedition-of-1841_1842.txt` (1842); 98,364 words; eng | the-missionary-movement-s-native-churches-seramp, tradition |
| era 9 row 203, Samuel Ajayi Crowther: a Life | filled | `page_black-bishop-samuel-adjai-crowther_1908.txt` (1908); 146,120 words; eng | the-missionary-movement-s-native-churches-seramp, context (decided 15 November, batch 2a) |
| era 9 row 204, J. Hudson Taylor: a Life (the early years) | filled | `taylor-howard_hudson-taylor-in-early-years_1912.txt` (1912); 206,805 words; eng | the-missionary-movement-s-native-churches-seramp, context (decided 15 November, batch 2a) |
| era 9 row 205, Xi Shengmo (Pastor Hsi): a Life (the early life) | filled | `taylor-howard_one-of-chinas-scholars-pastor-hsi_1909.txt` (1909); 169,725 words; eng | the-missionary-movement-s-native-churches-seramp, context (decided 15 November, batch 2a) |
| era 9 row 206, Ludwig Ingwer Nommensen: the obituary by J. Warneck | filled | `allgemeine-missions-zeitschrift_jg45-46-deu_berlin1918-1919.txt` (1918); 281,883 words; deu | indonesian-christianity-the-independent-century, context |
| era 9 row 209, Johann Ludwig Krapf: his Travels | filled | `krapf_travels-researches-and-missionary-labours-in-eastern-africa_1860.txt` (1860); 169,566 words; eng | east-african-christianity-uganda-martyrs, tradition |
| era 9 row 210, Charles Lwanga: a missionary's account of Uganda (it does not name him) | filled | `ashe_chronicles-of-uganda_1895.txt` (1895); 116,463 words; eng | east-african-christianity-uganda-martyrs, tradition |
| era 9 row 211, Tiyo Soga: a Life | filled | `chalmers_tiyo-soga-a-page-of-south-african-mission-work_1877.txt` (1877); 155,925 words; eng | southern-african-mission-churches, context |
| era 9 row 220, James Thomson: his Letters | filled | `thomson_letters-on-the-moral-and-religious-state-of-south-america_1827.txt` (1827); 76,816 words; eng | nineteenth-century-latin-american-catholicism, context |
| era 9 row 186, Antonio Conselheiro: a second witness in English | filled | `cunninghame-graham_brazilian-mystic-antonio-conselheiro_1920.txt` (1920); 68,385 words; eng | canudos-belo-monte, context (decided 15 November, batch 2a) |
| era 9 row 219, Jerry McAuley: his life and his own account | filled | `offord_jerry-mcauley-his-life-and-work_2nd-ed1885.txt` (1885); 72,189 words; eng | the-rescue-mission-movement, context (decided 15 November, batch 2a) |
| era 9 row 219, Jerry McAuley: his own account | filled | `mcauley_transformed-or-the-history-of-a-river-thief_1876.txt` (1876); 12,743 words; eng | the-rescue-mission-movement, antecedent (decided 15 November, batch 2a) |
| era 9 row 183, George Muller: his Narrative, condensed for American readers | filled | `muller_life-of-trust_wayland1868.txt` (1868); 175,445 words; eng | plymouth-brethren-and-dispensational-formation, tradition |
| era 9 row 191, Catherine Booth: a Life (vol. 1), which tells of her Female Ministry of 1859 | filled | `booth-tucker_life-of-catherine-booth-v1_1893.txt` (1893); 225,473 words; eng | the-salvation-army, context |
| era 9 row 214, Evan Roberts: accounts of the revival printed in 1905 | filled | `story-of-the-welsh-revival_told-by-eyewitnesses_3rd-ed1905.txt` (1905); 30,623 words; eng | the-1904-07-revival-family-wales-mukti-india-pyo, context |
| era 9 row 208, David Jones and David Griffiths: Ellis, History of Madagascar, vol. 1 | filled | `ellis_history-of-madagascar-v1_1838.txt` (1838); 173,516 words; eng | malagasy-christianity, context |
| era 9 row 208, David Jones and David Griffiths: Ellis, History of Madagascar, vol. 2 | filled | `ellis_history-of-madagascar-v2_1838.txt` (1838); 176,610 words; eng | malagasy-christianity, context |
| era 9 row 200, Joseph Audo: an English witness | held already | `badger_nestorians-and-their-rituals-v1_1852.txt`, `-v2_1852.txt` | — |
| era 9 row 181, John Nelson Darby: the Letters and the Collected Writings | not found | — | Only reprints of 1964 and 1974. Four smaller books of his own are located (1863-1900). |
| era 9 row 197, Ambrose of Optina: his letters and an early Life | not found | — | About twelve queries, in Cyrillic and in transliteration. |
| era 9 row 199, Mkrtich Khrimian: his writings | located, not vendored | — | Six Armenian printings (1877-1929); the OCR of the four sampled cannot be read. No English account before 1931. |
| era 9 row 207, Kiai Sadrach: Dutch mission reports | not found | — | archive.org only; dbnl.org not yet searched. |
| era 9 rows 212 and 213, Nehemiah Tile and Mangena Mokone | not found | — | Neither is named in the Native Affairs Commission report of 1903-05 or in five 1896 numbers of the Voice of Missions. Sundkler (1948) is out by date. |
| era 9 rows 186 and 187, Os Sertoes (3rd ed., 1905) | held for Mark | — | `004518-completo` on archive.org: clean OCR and a Public Domain Mark, but the Brasiliana USP notice in the file asks for non-commercial use and no republication without leave. |
| era 9 row 192, Johann Hinrich Wichern: the Denkschrift | located, not vendored | — | Third edition, Hamburg 1889; the black-letter OCR cannot be read. The editions of 1849 were not found. |
| era 9 row 193, Abraham Kuyper: Calvinism, the Stone Lectures | not taken yet | — | Three scans; none prints a year, and the same check is owed. A Life before 1931 was not found. |
| era 9 row 194, Herman Bavinck: the Gereformeerde Dogmatiek | not found | — | The one item has no text on the host. |
| era 9 row 195, Ignaz von Dollinger: Friedrich's Life; the Briefe und Erklarungen in German | located, not vendored | — | Both are black letter with OCR that cannot be read. |
| era 9 row 196, C. F. W. Walther: the constitution of 1847 | located, not vendored | — | Printed in Der Lutheraner, the fourth year (`DerLutheraner04`); no separate print found. |
| era 9 row 173, Ellen G. White: Spiritual Gifts | not found before 1931 | — | A facsimile of 1945 and typed transcriptions only. |
| era 9 row 178, John Thomas: Eureka; a Life | not found | — | About eight queries. |
| era 9 row 183, George Muller: the Narrative, parts 1 to 3 | not found | — | Wayland's Life of Trust (1868), which condenses the four parts, was taken in their place. |
| era 9 row 185, Hong Xiuquan: Hamberg, The Visions of Hung-Siu-tshuen (1854) | not found | — | Lindley (1866) quotes Hamberg's narrative at length. |
| era 9 row 191, Catherine Booth: Female Ministry (1859) | not found before 1931 | — | A reprint of 1975 only. Booth-Tucker's Life, vol. 1, tells of it. |
| era 9 row 204, Hudson Taylor: A Retrospect | not taken yet | — | No scan prints a year on its title page; a dated preface or copyright notice has still to be checked against the catalogue. |
| era 9 row 210, Charles Lwanga: a martyr account that names him | not taken yet | — | Walsh's book has a chapter on him but prints no year; the same check is owed. |
| era 9 row 214, Evan Roberts: his own words; War on the Saints | not found before 1931 | — | Reprints of 1964 to 1994 only. |
| era 9 row 218, David Lipscomb: the 1906 census letters | not found | — | Religious Bodies 1906, vol. 2, does not name him. |
| era 9 row 222, Hugh Bourne: History of the Primitive Methodists (1823) | not found | — | Five queries. |
| era 9 row 224, Hendrik de Cock: the Act of Secession of 1834; a Life | not found | — | Rullmann (1930) is located. |
| era 9 row 225, Paul Petter Waldenstrom: a book in Swedish | located, not vendored | — | One printing of 1875 has OCR that cannot be read; two others carry NC licenses and are held for Mark. |

**Cautions for profile writers (era 9, batch 1)**

- **Translation only.** Harnack (1901), Waldenstrom (1888), Dollinger's Declarations (1891), the Life of
  Fliedner (1867), Callery and Yvan (1854) and the Taiping pamphlets (Medhurst 1853) are English translations.
  Harnack's German is also held. The German of Dollinger and the Swedish of Waldenstrom are not.
- **Not the person's own words.** Row 167 (Moody) is the Life by his son; no volume of his sermons was taken.
  Row 198 (Nikolai of Japan) is a short Russian account by another hand. Row 201 (Cyril IV) is an English
  history that calls him "Cyril the Reformer". Row 206 (Nommensen) is a three-page obituary inside two bound years of a periodical. Row 210 (Lwanga): Ashe's Chronicles of Uganda does not name him. Row 222 (Bourne) is a Life of 1872.
  Row 223 (the Fliedners): none of the three files is in their own words.
- **Author not named on the title page.** Millennial Dawn, vol. 1 (the host names Russell); the Institution of
  Kaiserswerth, 1851 (the host names Florence Nightingale); the Life of Pastor Fliedner; the Russian pamphlet on
  Japan (the host names Makarov); Spurgeon's Autobiography (compiled by his wife and secretary, unnamed); the
  Memoir of Groves ("by his widow"); the two "Case against Professor Briggs" parts.
- **Later editions.** Finney's Lectures (sixth edition, 1835); Parker's Discourse (third, 1847) and Ten Sermons
  (second, 1861); Gladden (ninth, 1897); Hinton's Knibb (second, 1849); Groves's Memoir (third, 1859); Science
  and Health (161st, 1899, not the text of 1875); Tract 90 (second, 1841); Millennial Dawn (the title page reads
  1886; a library stamp reads 1906); One of China's Scholars (the printing of 1909; the same scan holds Pastor Hsi: One of China's Christians, twelfth edition, from OCR line 7854).
- **Part of a larger work.** Vol. 1 only: Spurgeon's Autobiography, Liddon's Pusey, Coleridge's Keble, the
  Journal of Discourses, Home-Talks, the History of the Church, Lindley. Muller's Narrative is the
  fourth part only. Irving's Collected Writings is vol. 5 only. Butcher is vol. 2 only.
- **Mixed voices.** Stone's Biography: his own narrative is chapters I to X; chapters XI and XII and the
  additions are Rogers's. The Philadelphia Declaration of 1828 is bound with four later Friends' pamphlets
  (1838-1852). De Cock's volume: he issued the two pieces; the letters of the second are by others. The Apologia is bound with the Kingsley correspondence. The Journal of Discourses has many
  speakers. The Niger journals of 1842 give Schon first, then Crowther. The Presbyterian Review number holds
  other articles after "Inspiration". The Vatican council volume is about 1.17 million words; Audo is spelled
  "Audu" in it.
- **OCR.** Der Lutheraner (black letter) is fair at best. Veniaminov's Russian is fair, in the old spelling.
  Phillips's Welsh Life has a publisher's list before its title page.
- **No year on the title page.** Offord's McAuley, McAuley's Transformed, Booth-Tucker's Life of Catherine
  Booth, The Story of the Welsh Revival and Ellis's Madagascar are dated from a copyright notice or a preface,
  as their headers say. Ellis, vol. 2, prints no date of its own.
- **Bavinck:** Magnalia Dei is not the Dogmatiek. **Lipscomb:** Queries and Answers (1910) is his own writing,
  not the census letters. **Gurney:** the 1824 title reads "Religious Peculiarities".
## Era 10 (1906 to about 2010), batch 1, filled (2026-11-15): the major people, the conferences, and the Vatican's Acts to 1930

Source: `Build/Ministry/Operations/Audits/2026-11-12_wanted-sources-combined/Wanted_Sources.md`, era 10 rows 331-459 and
council rows 31-46, and the council leads on the era 10 scoping page. Rights: Mark's rulings of 2026-11-15 (R1 to R11 in
`Decision-Log.md`, "Era 10 rights rulings"; R12 in the entry for this batch). The search record, the hosts refused and the
cautions for writers are in `Build/Ministry/Operations/Audits/2026-11-15_library-era10/Search_Log.md`.

94 files, 10,208,969 words. Languages held beside English: Latin (the Acts of the Holy See, 1907, 1910, 1926, 1928), French
(Loisy, Beauduin), German (Barth, Tillich, Bultmann), Russian (Bulgakov), Romanian (the church law of 1925), Spanish (Aglipay,
Braga, the Padilla pamphlet) and Portuguese (Braga).

| want | state | file | imprint or rights basis | words | language | license |
|---|---|---|---|---:|---|---|
| era 10 row 331: Walter Rauschenbusch, Christianity and the Social Crisis. | filled | `rauschenbusch_christianity-and-the-social-crisis_1911.txt` | pd-us-by-date: printed 1911; the title-page year | 136,828 | eng | Public Domain |
| era 10 row 331: Walter Rauschenbusch, Christianizing the Social Order. | filled | `rauschenbusch_christianizing-the-social-order_1919.txt` | pd-us-by-date: printed 1919; the title-page year | 168,872 | eng | Public Domain |
| era 10 row 331: Walter Rauschenbusch, A Theology for the Social Gospel. | filled | `rauschenbusch_theology-for-the-social-gospel_1917.txt` | pd-us-by-date: printed 1917; the title-page year | 80,181 | eng | Public Domain |
| era 10 row 332: J. Gresham Machen, Christianity and Liberalism. | filled | `machen_christianity-and-liberalism_1923.txt` | pd-us-by-date: printed 1923; the title-page year | 62,704 | eng | Public Domain |
| era 10 row 335: Harry Emerson Fosdick, "Shall the Fundamentalists Win?" (1922). | filled | `fosdick_shall-the-fundamentalists-win-in-christian-century-v39-no23_1922.txt` | pd-us-by-date: printed 1922; the masthead date of the issue | 31,387 | eng | Public Domain |
| era 10 row 336: Cyrus Ingerson Scofield, The Scofield Reference Bible (1909; 1917). | filled | `scofield_scofield-reference-bible-new-and-improved-edition_1917.txt` | pd-us-by-date: printed 1917; the title page prints no year, so the date used is the copyright notice of 1917 on its verso | 1,095,114 | eng | Public Domain |
| era 10 row 336: a life of Scofield. | filled | `trumbull_life-story-of-c-i-scofield_1920.txt` | pd-us-by-date: printed 1920; the title page prints no year, so the date used is the copyright notice of 1920 | 30,043 | eng | Public Domain |
| council row 38: World's Christian Fundamentals Conference, Philadelphia 1919; and era 10 row 338: W. B. Riley. | filled | `world-conference-christian-fundamentals_god-hath-spoken-philadelphia_1919.txt` | pd-us-by-date: printed 1919; the title page prints no year, so the date used is the copyright notice of 1919 | 133,800 | eng | Public Domain |
| era 10 row 338: W. B. Riley, his sermons. | filled | `riley_christ-the-incomparable_1924.txt` | pd-us-by-date: printed 1924; the title page prints no year, so the date used is the copyright notice of 1924 | 54,513 | eng | Public Domain |
| era 10 row 406: William Jennings Bryan, the 1925 stenographic transcript. | filled | `scopes-trial_worlds-most-famous-court-trial-tennessee-evolution-case-3e_1925.txt` | pd-us-by-date: printed 1925; the title page prints no year, so the date used is the copyright notice of 1925 | 217,645 | eng | Public Domain |
| era 10 row 334: Reinhold Niebuhr (an early witness). | filled | `niebuhr_does-civilization-need-religion_1927.txt` | pd-us-by-date: printed 1927; the title-page year, read on the page image | 44,921 | eng | Public Domain |
| era 10 row 334: Reinhold Niebuhr, Moral Man and Immoral Society (1932). | filled | `niebuhr_moral-man-and-immoral-society_1936.txt` | US copyright not renewed: an American book copyrighted 1932, in a 1936 printing | 86,550 | eng | Public Domain (not renewed) |
| era 10: Fundamentalism (the census sources); serves rows 332, 336 and 338. | filled | `fundamentals_testimony-to-the-truth-v1_biola1917.txt` | pd-us-by-date: printed 1917; the title page prints no year, so the date used is the copyright notice "Copyrighted by Bible Institute of Los Angeles 1917", in the OCR | 124,021 | eng | Public Domain |
| era 10: Fundamentalism (the census sources); serves rows 332, 336 and 338. | filled | `fundamentals_testimony-to-the-truth-v2_biola1917.txt` | pd-us-by-date: printed 1917; the title page prints no year, so the date used is the copyright notice "Copyrighted by Bible Institute of Los Angeles 1917", in the OCR | 133,501 | eng | Public Domain |
| era 10: Fundamentalism (the census sources); serves rows 332, 336 and 338. | filled | `fundamentals_testimony-to-the-truth-v3_biola1917.txt` | pd-us-by-date: printed 1917; the title page prints no year, so the date used is the copyright notice "Copyrighted by Bible Institute of Los Angeles 1917", read on the page image, leaf 5; the OCR does not carry it | 125,656 | eng | Public Domain |
| era 10: Fundamentalism (the census sources); serves rows 332, 336 and 338. | filled | `fundamentals_testimony-to-the-truth-v4_biola1917.txt` | pd-us-by-date: printed 1917; the title page prints no year, so the date used is the copyright notice "Copyrighted by Bible Institute of Los Angeles 1917", read on the page image, leaf 5; the OCR does not carry it | 120,157 | eng | Public Domain |
| era 10 row 352: Pandita Ramabai, her own books. | filled | `ramabai_high-caste-hindu-woman_1888.txt` | pd-us-by-date: printed 1888; the title-page year | 29,988 | eng | Public Domain |
| era 10 row 352: Pandita Ramabai and the Mukti revival. | filled | `dyer_revival-in-india_1907.txt` | pd-us-by-date: printed 1907; the title-page year | 44,687 | eng | Public Domain |
| era 10 row 352: Pandita Ramabai, a life. | filled | `macnicol_pandita-ramabai-builders-of-modern-india_1926.txt` | pd-us-by-date: printed 1926; the title-page year | 47,853 | eng | Public Domain |
| Era 10, Azusa Street & Early Pentecostalism: an early Pentecostal's own book from outside North America (Mark, for the Library threads: global and any-language pieces). | filled | `barratt_in-the-days-of-the-latter-rain_1909.txt` | pd-us-by-date: printed 1909; the title-page year | 61,776 | eng | Public Domain |
| era 10 row 353: Kil Sŏn-ju, his own words. | filled | `korea-mission-field_v6-no4-april-1910.txt` | pd-us-by-date: printed 1910; the masthead date, read on the page image | 12,335 | eng | Public Domain |
| era 10 row 371: Sergei Bulgakov, his corpus (an early witness). | filled | `bulgakov_dva-grada-tom-2-rus_1911.txt` | pd-us-by-date: printed 1911; the title-page year, read on the page image | 86,006 | rus | Public Domain |
| era 10 row 371: Sergei Bulgakov, his corpus (an early witness). | filled | `bulgakov_tikhie-dumy-rus_1918.txt` | pd-us-by-date: printed 1918; the title-page year | 51,386 | rus | Public Domain |
| era 10 rows 376 and 377: Patriarch Tikhon; Metropolitan Sergius. | filled | `fedotoff_russian-church-since-the-revolution_1928.txt` | pd-us-by-date: printed 1928; "First published 1928", read on the page image | 24,347 | eng | Public Domain |
| era 10 row 376: Patriarch Tikhon, the 1918 anathema. | filled | `spinka_church-and-the-russian-revolution_1927.txt` | pd-us-by-date: printed 1927; the title-page year | 95,285 | eng | Public Domain |
| era 10 rows 376, 377 and 442: Patriarch Tikhon; Metropolitan Sergius, the Declaration of 1927 and the answers to it; Joseph of Petrograd. | filled | `emhardt_religion-in-soviet-russia-anarchy_1929.txt` | pd-us-by-date: printed 1929; the title page prints no year, so the date used is the copyright notice of 1929 | 141,541 | eng | Public Domain |
| era 10 row 443: Miron Cristea and the Romanian patriarchate (1925). | filled | `romanian-orthodox-church_legea-si-statutul-pentru-organizarea-ron_1925.txt` | pd-us-by-date: printed 1925; the title-page year | 20,839 | ron | Public Domain |
| era 10 row 414: George Tyrrell, his published works that drew the 1907 condemnations. | filled | `tyrrell_through-scylla-and-charybdis_1907.txt` | pd-us-by-date: printed 1907; the title-page year | 112,255 | eng | Public Domain |
| era 10 row 414: George Tyrrell, his published works that drew the 1907 condemnations. | filled | `tyrrell_much-abused-letter_1907.txt` | pd-us-by-date: printed 1907; the title-page year | 28,312 | eng | Public Domain |
| era 10 row 414: George Tyrrell, his published works that drew the 1907 condemnations. | filled | `tyrrell_medievalism-reply-to-cardinal-mercier_1908.txt` | pd-us-by-date: printed 1908; the title-page year | 53,784 | eng | Public Domain |
| era 10 row 414: George Tyrrell, his published works that drew the 1907 condemnations. | filled | `tyrrell_christianity-at-the-cross-roads_1909.txt` | pd-us-by-date: printed 1909; the title-page year | 67,156 | eng | Public Domain |
| era 10 row 416: Alfred Loisy, his published work condemned in 1907. | filled | `loisy_autour-d-un-petit-livre-2e-ed-fra_1903.txt` | pd-us-by-date: printed 1903; the title-page year | 61,566 | fra | Public Domain |
| era 10 row 416: Alfred Loisy, his published work condemned in 1907. | filled | `loisy_simples-reflexions-fra_1908.txt` | pd-us-by-date: printed 1908; the title-page year | 53,000 | fra | Public Domain |
| era 10 row 416: Alfred Loisy, his published work condemned in 1907. | filled | `loisy_gospel-and-the-church_home1903.txt` | pd-us-by-date: printed 1903; the title-page year | 58,979 | eng | Public Domain |
| era 10 rows 414 and 416: Lamentabili and Pascendi (1907) as the Roman side. | filled | `acta-sanctae-sedis_v40-lat_1907.txt` | pd-us-by-date: printed 1907; the title-page year | 180,580 | lat | Public Domain |
| era 10: The Catholic Church, Pius X to the Eve of the Council (the Roman side of the modernist crisis). | filled | `acta-apostolicae-sedis_v2-lat_1910.txt` | pd-us-by-date: printed 1910; the title-page year | 344,867 | lat | Public Domain |
| era 10 row 426: Pius XI, his address to the newly consecrated Chinese bishops (28 October 1926). | filled | `acta-apostolicae-sedis_v18-lat_1926.txt` | pd-us-by-date: printed 1926; the title-page year | 180,878 | lat | Public Domain |
| era 10 row 426: Pius XI, the encyclical Mortalium animos (1928). | filled | `acta-apostolicae-sedis_v20-lat_1928.txt` | pd-us-by-date: printed 1928; the title-page year | 140,985 | lat | Public Domain |
| era 10 rows 414 and 416: the modernist side, and Pascendi in an English of the time. | filled | `modernists_programme-of-modernism-with-pascendi_tyrrell1908.txt` | pd-us-by-date: printed 1908; the title-page year | 65,362 | eng | Public Domain |
| era 10 row 333: Karl Barth (Der Römerbrief was not found; this is his own book of addresses). | filled | `barth_wort-gottes-und-die-theologie-deu_1924.txt` | pd-us-by-date: printed 1924; the title-page year | 81,129 | deu | Public Domain |
| era 10 row 333: Karl Barth, in an English of the time. | filled | `barth_word-of-god-and-the-word-of-man_horton1928.txt` | pd-us-by-date: printed 1928; the title page prints no year, so the date used is the copyright notice of 1928 | 92,516 | eng | Public Domain |
| era 10 rows 366 and 342: Dom Lambert Beauduin; Virgil Michel. | filled | `beauduin_liturgy-the-life-of-the-church_michel1926.txt` | pd-us-by-date: printed 1926; the title-page year, confirmed on the page image | 31,045 | eng | Public Domain |
| era 10 row 366: Dom Lambert Beauduin, his own words in French. | filled | `beauduin_notre-piete-pendant-l-avent-fra_1919.txt` | pd-us-by-date: printed 1919; the title-page date | 32,274 | fra | Public Domain |
| era 10 row 399: Paul Tillich (an early witness; his Systematic Theology is in copyright). | filled | `tillich_religioese-lage-der-gegenwart-deu_1926.txt` | pd-us-by-date: printed 1926; the title page prints no year, so the date used is the copyright notice of 1926 | 35,934 | deu | Public Domain |
| era 10 row 400: Rudolf Bultmann (an early witness; his essay of 1941 is in copyright). | filled | `bultmann_jesus-deu_1926.txt` | pd-us-by-date: printed 1926; the title page prints no year; the date used is the dated afterword, "Marburg, März 1926", with which the library catalog date agrees | 54,133 | deu | Public Domain |
| era 10 row 424: the martyrs of the Cristero years (a print of the time, in Spanish). | filled | `padilla_esbozo-de-una-biografia-del-martir-luis-padilla-spa_1929.txt` | pd-us-by-date: printed 1929; the title-page year, read on the page image | 20,620 | spa | Public Domain |
| era 10 row 342: Virgil Michel, Orate Fratres from November 1926. | filled | `orate-fratres_v1-1926-1927.txt` | pd-us-by-date: printed 1926-1927; the dates on the volume title page and on the issues | 167,374 | eng | Public Domain |
| era 10 row 342: Virgil Michel, Orate Fratres from November 1926. | filled | `orate-fratres_v2-1927-1928.txt` | pd-us-by-date: printed 1927-1928; the dates on the volume title page and on the issues | 156,939 | eng | Public Domain |
| era 10 row 342: Virgil Michel, Orate Fratres from November 1926. | filled | `orate-fratres_v3-1928-1929.txt` | pd-us-by-date: printed 1928-1929; the dates on the volume title page and on the issues | 166,233 | eng | Public Domain |
| era 10 row 342: Virgil Michel, Orate Fratres from November 1926. | filled | `orate-fratres_v4-1929-1930.txt` | pd-us-by-date: printed 1929-1930; the dates on the volume title page and on the issues | 225,835 | eng | Public Domain |
| era 10 row 340: Peter Maurin, Easy Essays; and row 364: Dorothy Day. | filled | `maurin_catholic-radicalism-phrased-essays_1949.txt` | the book's own notice, on the verso of the title page: "The contents of this book are not copyrighted. The text may be reproduced by anyone in any desired form. May it be done for the greater honor and glory of God and the... | 60,456 | eng | Owner-declared free |
| era 10 row 364: Dorothy Day, The Catholic Worker paper. | filled | `catholic-worker_v37-no2-june-1969.txt` | the owner's statement, read 2026-11-15 at https://catholicworker.org/about/terms-of-use-and-privacy-policy/: "Content from The Catholic Worker paper is not copyrighted." The issue itself prints no copyright notice. Mark's... | 19,930 | eng | Owner-declared free |
| council row 46: the Third Lausanne Congress (Cape Town Commitment), 2010. | filled | `lausanne-movement_cape-town-commitment_2011.txt` | the document's own notice: "© 2011 The Lausanne Movement. This document may be reproduced in whole or in part without permission. The text should remain unchanged and an acknowledgement to The Lausanne Movement should be... | 22,544 | eng | Owner-declared free |
| council row 31: World Missionary Conference, Edinburgh 1910, the conference reports. | filled | `world-missionary-conference_edinburgh-1910-v1-report-of-commission-1_1910.txt` | pd-us-by-date: printed 1910; the title page prints the year only in the work's own title ("World Missionary Conference, 1910") and carries no separate imprint year, copyright notice or dated preface; the publishers on the... | 153,968 | eng | Public Domain |
| council row 31: World Missionary Conference, Edinburgh 1910, the conference reports. | filled | `world-missionary-conference_edinburgh-1910-v2-report-of-commission-2_1910.txt` | pd-us-by-date: printed 1910; the title page prints the year only in the work's own title ("World Missionary Conference, 1910") and carries no separate imprint year, copyright notice or dated preface; the publishers on the... | 142,690 | eng | Public Domain |
| council row 31: World Missionary Conference, Edinburgh 1910, the conference reports. | filled | `world-missionary-conference_edinburgh-1910-v3-report-of-commission-3_1910.txt` | pd-us-by-date: printed 1910; the title page prints the year only in the work's own title ("World Missionary Conference, 1910") and carries no separate imprint year, copyright notice or dated preface; the publishers on the... | 170,240 | eng | Public Domain |
| council row 31: World Missionary Conference, Edinburgh 1910, the conference reports. | filled | `world-missionary-conference_edinburgh-1910-v4-report-of-commission-4_1910.txt` | pd-us-by-date: printed 1910; the title page prints the year only in the work's own title ("World Missionary Conference, 1910") and carries no separate imprint year, copyright notice or dated preface; the publishers on the... | 128,765 | eng | Public Domain |
| council row 31: World Missionary Conference, Edinburgh 1910, the conference reports. | filled | `world-missionary-conference_edinburgh-1910-v5-report-of-commission-5_1910.txt` | pd-us-by-date: printed 1910; the title page prints the year only in the work's own title ("World Missionary Conference, 1910") and carries no separate imprint year, copyright notice or dated preface; the publishers on the... | 119,993 | eng | Public Domain |
| council row 31: World Missionary Conference, Edinburgh 1910, the conference reports. | filled | `world-missionary-conference_edinburgh-1910-v6-report-of-commission-6_1910.txt` | pd-us-by-date: printed 1910; the title page prints the year only in the work's own title ("World Missionary Conference, 1910") and carries no separate imprint year, copyright notice or dated preface; the publishers on the... | 189,948 | eng | Public Domain |
| council row 31: World Missionary Conference, Edinburgh 1910, the conference reports. | filled | `world-missionary-conference_edinburgh-1910-v7-report-of-commission-7_1910.txt` | pd-us-by-date: printed 1910; the title page prints the year only in the work's own title ("World Missionary Conference, 1910") and carries no separate imprint year, copyright notice or dated preface; the publishers on the... | 71,285 | eng | Public Domain |
| council row 31: World Missionary Conference, Edinburgh 1910, the conference reports. Also row 451: Cheng Jingyi. | filled | `world-missionary-conference_edinburgh-1910-v8-report-of-commission-8_1910.txt` | pd-us-by-date: printed 1910; the title page prints the year only in the work's own title ("World Missionary Conference, 1910") and carries no separate imprint year, copyright notice or dated preface; the publishers on the... | 87,513 | eng | Public Domain |
| council row 31: World Missionary Conference, Edinburgh 1910, the conference reports. Also row 450: V. S. Azariah. | filled | `world-missionary-conference_edinburgh-1910-v9-history-and-records_1910.txt` | pd-us-by-date: printed 1910; the title page prints the year only in the work's own title ("World Missionary Conference, 1910") and carries no separate imprint year, copyright notice or dated preface; the publishers on the... | 121,360 | eng | Public Domain |
| era 10 row 347: John R. Mott, his writings. | filled | `mott_evangelization-of-the-world-in-this-generation_1900.txt` | pd-us-by-date: printed 1900; the title-page year | 54,009 | eng | Public Domain |
| era 10 row 347: John R. Mott, his writings. | filled | `mott_decisive-hour-of-christian-missions_1910.txt` | pd-us-by-date: printed 1910; the title-page year | 62,157 | eng | Public Domain |
| era 10 row 347: John R. Mott, his writings. | filled | `mott_present-world-situation_1915.txt` | pd-us-by-date: printed 1915; the title-page year | 44,375 | eng | Public Domain |
| era 10 row 346: J. H. Oldham, his writings. | filled | `oldham_world-and-the-gospel_1916.txt` | pd-us-by-date: printed 1916; the title-page year | 62,810 | eng | Public Domain |
| era 10 row 346: J. H. Oldham, his writings. | filled | `oldham_christianity-and-the-race-problem_1924.txt` | pd-us-by-date: printed 1924; the title-page year | 103,539 | eng | Public Domain |
| Council leads (Wanted Sources and the era 10 scoping page): the Lambeth Conference of 1908. | filled | `lambeth-conference_1908-encyclical-letter-resolutions-and-reports_spck1908.txt` | pd-us-by-date: printed 1908; the title-page year | 66,812 | eng | Public Domain |
| Council leads (Wanted Sources and the era 10 scoping page): the Lambeth Conference of 1920. | filled | `lambeth-conference_1920-encyclical-letter-resolutions-and-reports_spck1920.txt` | pd-us-by-date: printed 1920; the title-page year | 73,817 | eng | Public Domain |
| Council leads (Wanted Sources and the era 10 scoping page): the Lambeth Conference of 1930. | filled | `lambeth-conference_1930-encyclical-letter-resolutions-and-reports_spck1930.txt` | pd-us-by-date: printed 1930; the title page prints the year only in the work's own title and carries no separate imprint year or copyright notice; the publishers on the title page are the Society for Promoting Christian... | 83,316 | eng | Public Domain |
| Council leads (the era 10 scoping page): Faith and Order, Lausanne 1927. | filled | `faith-and-order_lausanne-1927-proceedings_bate1927.txt` | pd-us-by-date: printed 1927; the title-page year | 203,883 | eng | Public Domain |
| Council leads (the era 10 scoping page): Life and Work, Stockholm 1925. | filled | `life-and-work_stockholm-conference-1925-official-report_bell1926.txt` | pd-us-by-date: printed 1926; the title-page year | 246,905 | eng | Public Domain |
| Council leads (the era 10 scoping page): the Jerusalem meeting of the International Missionary Council, 1928. | filled | `international-missionary-council_jerusalem-meeting-1928-v1_1928.txt` | pd-us-by-date: printed 1928; the title-page year | 152,992 | eng | Public Domain |
| Council leads (the era 10 scoping page): the Jerusalem meeting of the International Missionary Council, 1928. | filled | `international-missionary-council_jerusalem-meeting-1928-v2_1928.txt` | pd-us-by-date: printed 1928; the title-page year | 71,546 | eng | Public Domain |
| Council leads (the era 10 scoping page): the Jerusalem meeting of the International Missionary Council, 1928. | filled | `international-missionary-council_jerusalem-meeting-1928-v3_1928.txt` | pd-us-by-date: printed 1928; the title-page year | 115,375 | eng | Public Domain |
| Council leads (the era 10 scoping page): the Jerusalem meeting of the International Missionary Council, 1928. | filled | `international-missionary-council_jerusalem-meeting-1928-v4_1928.txt` | pd-us-by-date: printed 1928; the title-page year | 68,142 | eng | Public Domain |
| Council leads (the era 10 scoping page): the Jerusalem meeting of the International Missionary Council, 1928. | filled | `international-missionary-council_jerusalem-meeting-1928-v5_1928.txt` | pd-us-by-date: printed 1928; the title-page year | 55,783 | eng | Public Domain |
| Council leads (the era 10 scoping page): the Jerusalem meeting of the International Missionary Council, 1928. | filled | `international-missionary-council_jerusalem-meeting-1928-v6_1928.txt` | pd-us-by-date: printed 1928; the title-page year | 89,482 | eng | Public Domain |
| Council leads (the era 10 scoping page): the Jerusalem meeting of the International Missionary Council, 1928. | filled | `international-missionary-council_jerusalem-meeting-1928-v7_1928.txt` | pd-us-by-date: printed 1928; the title-page year | 40,725 | eng | Public Domain |
| Council leads (the era 10 scoping page): the Jerusalem meeting of the International Missionary Council, 1928. Also row 451: Cheng Jingyi. | filled | `international-missionary-council_jerusalem-meeting-1928-v8_1928.txt` | pd-us-by-date: printed 1928; the title-page year | 63,051 | eng | Public Domain |
| Council leads (the era 10 scoping page): the Panama Congress of 1916. | filled | `congress-christian-work-latin-america_panama-1916-v1_1917.txt` | pd-us-by-date: printed 1917; the title page prints no imprint year, so the date used is the copyright notice of 1917 | 200,575 | eng | Public Domain |
| Council leads (the era 10 scoping page): the Panama Congress of 1916. | filled | `congress-christian-work-latin-america_panama-1916-v2_1917.txt` | pd-us-by-date: printed 1917; the title page prints no imprint year, so the date used is the copyright notice of 1917 | 148,294 | eng | Public Domain |
| Council leads (the era 10 scoping page): the Panama Congress of 1916. | filled | `congress-christian-work-latin-america_panama-1916-v3_1917.txt` | pd-us-by-date: printed 1917; the title page prints no imprint year, so the date used is the copyright notice of 1917 | 199,060 | eng | Public Domain |
| Council leads (the era 10 scoping page): Protestantism in Latin America, the Montevideo Congress of 1925. | filled | `congress-christian-work-south-america_montevideo-1925-v1_1925.txt` | pd-us-by-date: printed 1925; the date used is the copyright notice of 1925 | 169,500 | eng | Public Domain |
| Council leads (the era 10 scoping page): Protestantism in Latin America, the Montevideo Congress of 1925. | filled | `congress-christian-work-south-america_montevideo-1925-v2_1925.txt` | pd-us-by-date: printed 1925; the date used is the copyright notice of 1925 | 159,300 | eng | Public Domain |
| era 10 row 451: Cheng Jingyi, his writings; and the Chinese Church entry. | filled | `national-christian-conference_chinese-church-as-revealed-shanghai-1922_1922.txt` | pd-us-by-date: printed 1922; the title page prints the year only in the work's own title and carries no separate imprint year, copyright notice or dated preface; the publisher on the title page is The Oriental Press, Shanghai,... | 312,338 | eng | Public Domain |
| era 10 row 450: V. S. Azariah, his own writing. | filled | `azariah_christ-in-the-indian-villages_1930.txt` | pd-us-by-date: printed 1930; "First published 3 June 1930" on the verso of the title page | 27,987 | eng | Public Domain |
| Era 10, Japanese Christianity after 1906 (the census names Uchimura): a Japanese Christian's own book in his own English. | filled | `uchimura_how-i-became-a-christian_1922.txt` | pd-us-by-date: printed 1922; the title-page year | 58,849 | eng | Public Domain |
| Era 10, Japanese Christianity after 1906: a Japanese Christian's own book. | filled | `kagawa_before-the-dawn_fukumoto-satchell1925.txt` | pd-us-by-date: printed 1925; the title-page year | 142,780 | eng | Public Domain |
| Era 10, Northeast India & the Mar Thoma Church (the census names Sundar Singh): an Indian Christian's own book. | filled | `sundar-singh_reality-and-religion_1924.txt` | pd-us-by-date: printed 1924; the title-page year | 13,563 | eng | Public Domain |
| Era 10, Northeast India & the Mar Thoma Church (the census names Sundar Singh): an Indian Christian's own book. | filled | `sundar-singh_search-after-reality_1925.txt` | pd-us-by-date: printed 1925; the title-page year | 19,743 | eng | Public Domain |
| Era 10, Protestantism in Latin America: Erasmo Braga's own account of the Panama Congress, in Portuguese. | filled | `braga_pan-americanismo-aspecto-religioso-por_1916.txt` | pd-us-by-date: printed 1916-1917; the title-page year of 1916 and the copyright notice of 1917 | 45,157 | por | Public Domain |
| Era 10, Protestantism in Latin America: Braga's account of the Panama Congress, in Spanish. | filled | `braga_pan-americanismo-aspecto-religioso-spa_monteverde1917.txt` | pd-us-by-date: printed 1917; the title-page year | 48,114 | spa | Public Domain |
| Era 10, The Philippine Independent Church in the Twentieth Century: the church's own catechism, in Spanish. | filled | `aglipay_catequesis-de-la-iglesia-filipina-independiente-spa_1912.txt` | pd-us-by-date: printed 1912; no year is legible on the title page; the date used is the dated prologue, "Madrid, á 25 de Mayo de 1912", with which the library catalog date agrees | 42,606 | spa | Public Domain |

### Era 10, batch 1: wanted rows not filled

| want (row) | result | where it stands |
|---|---|---|
| Alfred Loisy, L'Évangile et l'Église in French, 1902 (416) | held for Mark | The only scan (`lvangileetlglise00lois`) is of a Columbia University preservation film whose target reads "Reproductions may not be made without permission from Columbia University Library". The title page prints 1902. Not taken. The English of 1903 and two later French books are held. |
| Karl Barth, Der Römerbrief (333) | not found | archive.org has only printings after 1930. His addresses are held instead (German 1924, English 1928). The Barmen Declaration is cite and link (R4). |
| Fosdick's autobiography (335) | not searched | Printed after 1930. The sermon is held in its printing of June 8, 1922. |
| A life of Scofield that sets out the dispute (336) | not found | Trumbull's life of 1920 is held; it was printed in Scofield's lifetime. |
| Martin Luther King Jr. (337); the four girls of Sixteenth Street (407) | cite and link | Mark's ruling R10. Nothing searched. |
| W. B. Riley, The Menace of Modernism, 1917 (338) | not found | Two searches. His sermons of 1924 and the 1919 conference report are held. |
| Óscar Romero (339); Rutilio Grande (423) | not held | In copyright; by the era 10 scoping page, Romero's diary is online on a non-commercial permission (R3). Cite and link. |
| Stefan Wyszyński (341); Kominek (421); Klepacz (430); Blachnicki (422) | not searched | Church statements of 1956 and 1965 with no stated terms (R4): cite and link. |
| Virgil Michel, his own books to 1930 (342) | located | Only his 1918 thesis (`criticalprincipl0000unse`) is listed; not taken. Orate Fratres volumes 1 to 4 are held. |
| Watchman Nee, The Spiritual Man, 1928 (343) | not found | Searched in Chinese (屬靈人, 倪柝聲) and in English: only printings after 1960. |
| Dietrich Bonhoeffer (344) | not found | Sanctorum Communio (1930): only reprints of 1954 and later. His other books are in copyright. |
| Martin Niemöller (345) | not searched | The named sermons were printed after 1930. |
| Wei Enbo, the True Jesus Church (348) | not found | Searched in Chinese (真耶穌教會, 魏恩波) and English: nothing printed by 1930. |
| William J. Seymour: The Apostolic Faith, 1906-1908; Doctrines and Discipline, 1915 (349) | not found; located, not obtainable here | archive.org has no scan of the paper. The 1915 book exists only in a reissue of 2000, lending-only. The Flower Pentecostal Heritage Center's scans are on pentecostalarchives.org and its terms say "Photocopied materials and PDF files are for personal research only": held for Mark. |
| T. W. Rātana, Te Whetu Marama (350); M. J. Savage (396) | refused host | Papers Past answers with a bot check. Nothing on archive.org to 1930. |
| Janani Luwum (351); Festo Kivengere (355); William Nagenda (354); Joe Church (387) | not held | The Dictionary of African Christian Biography is CC BY-NC (R3): cite and link. Their own books are in copyright. |
| Pandita Ramabai, A Testimony; the Mukti Prayer-Bell (352) | not found | Her 1888 book, Dyer's Revival in India (1907) and Macnicol's life (1926, quoting A Testimony) are held. Dyer's life of 1900 was found, but the scan is cut off in chapter XII and was not taken. |
| William N. Blair, The Korea Pentecost (390, 353) | no date | The only scan (`koreapentecost00blai`) prints no year, no copyright notice and no dated preface. Not taken. |
| William Wadé Harris (356); Orimolade (357); Kimbangu (358); Babalola (380); Lekganyane (381); Lenshina (388); Spartas (392); Masowe (393); Matswa (394); Kivebulaya (398); Kiwanuka (417); Malula (418); Kagame (427); Abiodun (458); Ositelu (459) | not held | Casely Hayford's William Waddy Harris (1915), Lloyd's Apolo of the Pygmy Forest (1923) and any print of 1921-1930 on Kimbangu were not found on archive.org. The Dictionary of African Christian Biography has entries for most of them, but its licence is CC BY-NC 4.0 (R3) and many entries are reprinted with permission: cite and link. The searcher found no entry there for Lekganyane or Matswa. |
| R. E. McAlister (359); Frank Ewart and Glenn Cook (360) | not found; located, not obtainable here | Nothing printed by 1930. Ewart's Phenomenon of Pentecost exists only in a 1979 printing, lending-only. |
| G. T. Haywood (361) | no date | Three scans of his booklets print no year (`g.t._haywood_-_victim_of_the_flaming_sword`, `apostolicbiblere00hayw`, `teachingsofapost00hayw`). Not taken. |
| Victor Houteff, The Shepherd's Rod (362) | renewal found; wrong edition | Volume 2 (1932) was renewed in 1959 (R244963), so it is not held under R7. The scan offered as volume 1 (1930) is a revision of 1945 or later. |
| Felix Manalo, Pasugo (363) | not searched | The wanted list dates the paper from February 1939. |
| Dorothy Day, her books (364) | not held | In copyright. The paper is held in one scanned issue (June 1969); more original scans of the paper are wanted. |
| Josyf Slipyj (365); Havryil Kostelnyk (415) | not found | Nothing of theirs printed by 1930 was found. |
| Dom Lambert Beauduin, the Malines address of 1909 (366) | not found | The congress report and La piété de l'Église (1914) are not on archive.org. Michel's English of the book (1926) and a French work of 1919 are held. |
| Gabriel Hebert (367); Mother Maria Skobtsova (368); Florovsky (372); Lossky (373); Schmemann (436) | not held | Their named works were printed after 1930; no print of theirs to 1930 was found (Florovsky, Lossky) or searched (Hebert, Skobtsova, Schmemann). |
| Habib Girgis (369); Kyrillos VI (437) | no date | One Arabic book of Girgis (`AAlexandrina-102649`) prints no year. The journal al-Karma was not found. |
| Kyrion II (370); Ambrosi Khelaia (441); Ilia II (457) | not found | Searched in Russian, Georgian and English. |
| Sergei Bulgakov, Svet nevechernii; the Sophia controversy file (371) | not found | Two early books are held in Russian (1911, 1918), with poor OCR. |
| Iosif Trifa (374); Traian Dorz (438); Sandu Tudor (446) | not found | Only modern re-typeset files of Trifa were found. |
| Grigoris Balakian, Armenian Golgotha, 1922 (375); Khoren I (447) | not found | Only the 2009 English translation. The journal Etchmiadzin for 1918-1919 was located (`1918-12`), unchecked. |
| Patriarch Tikhon, a life; the council's acts (376); council row 37 | part filled; located | The anathema of 1918 is held in English (Spinka 1927). The council's Acts are on archive.org only inside a 1994 reprint (a reprint counts by its own date). The 1918 Definitions were not found; the Russian state libraries refuse the connection. |
| Metropolitan Sergius, both sides (377); Joseph of Petrograd (442) | part filled | The declaration is held in English (Emhardt 1929). The Solovki bishops' answer is quoted there in parts only; no full text of a rejection was found. |
| Brother Roger (378); Wierwille (379); Sun Myung Moon (385); Eusebio Joaquín (389); the Rodens (395); Tillich's and Bultmann's later works (399, 400); Keeble (403); Andreasen (404); Dodd (405); Jim Jones (408); Barnhouse (409); Froom (410); Martin (411); Goodpasture (412); Cogdill (413); Tempels (419); Tian (420); Proaño (429); Bugnini (431); Tewophilos (433); Mar Shimun XXIII (434); Basilios (439); Antonios (455); John Sung (449); Peters (452); Ju Gi-cheol (453); Desmond Ford (454); Gatu (456) | not held | In copyright, unprinted, or with no stated terms. Keeble's Biography and Sermons (1931), the Cogdill-Woods Debate (1958) and Andreasen's Letters (1959) were searched as non-renewal candidates: no scan of the first two; the only Andreasen scan is a 1981 reprint. |
| Paul VI (382); Athenagoras I (383); Lefebvre (384); Pius XII (425); John XXIII (432); the Cristero canonization homily (424); Alexy I (435) | cite and link | Vatican texts after 1930 (R1) and church statements with no stated terms (R4). |
| Frank Bartleman, How Pentecost Came to Los Angeles, 1925 (386) | not found; no date | Not on archive.org. His Two Years Mission Work in Europe (`twoyearsmissionw0000fran`) prints no year. |
| Jessie Penn-Lewis (391) | no date; not found | The only scan of War on the Saints (`dli.ernet.238131`, fourth edition) prints no year. The Awakening in Wales was not found in an early printing. |
| Clarence Larkin, Dispensational Truth (401) | located, later printings only | Four scans, all later printings: one "Twenty-eighth printing", three with a ZIP code in the publisher's address. Their only dates are the copyright lines of 1918 and 1920. Not taken. |
| Curtis Lee Laws, the Watchman-Examiner, 1 July 1920 (402) | not found | The only scans of the paper are a 1913 volume and lending-only volumes of 1966-67. The Annual of the Northern Baptist Convention 1920 (`annualofnorthern0000amer_t8j4`) was located; it has the resolutions of the Fundamentals conference and not the word "fundamentalists". Not taken. |
| Surma Khanim, Assyrian Church Customs, 1920 (448) | not found | Three searches. |
| Abdul Masih II and Baselios Paulose I, 1912 (440) | located | Malayalam church monthlies of 1900-1911 (`1911_Malankara_Edavaka_Pathrika_Volume_20_Issue_01-03` and others) and Panjikaran's Syrian Church in Malabar (1912, `cu31924029361338`) were located and not checked. No issue of 1912 was found. |
| Miron Cristea, his own works (443); Dimitrije (444); Kiril (445) | part filled | The Romanian law and statute of 1925 are held. Serbian and Bulgarian prints were not found. |
| Cheng Jingyi, in Chinese (451) | not found | His speeches of 1910, 1922 and 1928 are held in English. |
| Council rows 32 Barmen; 33 Amsterdam 1948; 34 Vatican II; 35 Lausanne 1974; 36 Chicago 1978; 39 Rio 1955; 40 New Delhi 1961; 41 Medellín 1968; 42 Chicago 1973; 43 Taizé 1974; 44 Manila 1989; 45 Moscow 2000 | cite and link | R1, R3 and R4. Nothing held. |

**Held already, found by this batch.** Mirbt's Quellen (1911) and Denzinger (1911) both carry the decree Lamentabili and
the encyclical Pascendi of 1907 in Latin: `mirbt_quellen-zur-geschichte-des-papsttums-3e-aufl-deu-lat_1911.txt` from about
line 29196, and `denzinger_enchiridion-symbolorum-lat_bannwart1911.txt` from about line 32457 (extracts).
## Era 8 (1650-1815), batch 1 (2026-11-15): the global files (Africa, Egypt, Ethiopia, the Syriac churches, Latin America, Asia)

Thirty files. The wants are the era 8 rows of the Who scan's wanted list (`Wanted_Sources.md`, rows 121-162),
the era 8 Open-Gaps items (175-182, 225) and the earlier batches' open rows, for the regions outside Europe and
North America; the rest of era 8 follows in later batches. The master list and the search record are in
`Build/Ministry/Operations/Audits/2026-11-15_library-era8/` (`ERA8_WANTS_MASTER.md`, `Search_Log.md`). Every file
has a printed imprint of 1930 or earlier, read on its title page or the scan's page image; Rhodes's Cathechismus
prints no year on its title page and is dated by the printed licence on the next leaf. Rows in the tables above
are not rewritten.

| want | state | file(s), with the imprint year | words | language | shelf |
|---|---|---|---:|---|---|
| Wanted row 122, 153, 154 (major): Kimpa Vita, Bernardo da Gallo, Pedro IV: the Capuchin relations of da Gallo and da Lucca | not found | no print by 1930 on archive.org; Zucchelli's Italian not found (the German of 1715 is held) | | | |
| Open-Gaps 175 (AF-3): Kongo after 1650, Proyart | filled in French (the English is held in Pinkerton XVI) | `proyart_histoire-de-loango-kakongo-et-autres-royaumes-d-afrique-fra_1776.txt` (1776) | 74,936 | fra | kongo-christianity-after-1650, context (part 1 needs-ruling) |
| Batch 2 (AF-8), Open-Gaps 175: Philip Quaque and the S.P.G. in West Africa | filled, a digest of the Society's records | `pascoe_two-hundred-years-of-the-spg-v1_1901.txt` (1901) | 424,914 | eng | restoration-georgian-church-of-england, context |
| Batch 2 (AF-8): Capitein; Thompson's own account | not found | Capitein only in a modern translation; Thompson (1758) is an image-only scan | | | |
| Open-Gaps 175 (AF-4): the Dutch Reformed Church at the Cape, McCarter | filled | `mccarter_dutch-reformed-church-in-south-africa_1869.txt` (1869) | 29,343 | eng | the-dutch-reformed-church-at-the-cape, tradition |
| Open-Gaps 175 (AF-4): the Acta Synodi of 1857 in Dutch | not searched | era 9 | | | |
| Open-Gaps 175 (AF-5): Ntsikana's hymn in Xhosa | not found | no print by 1930 found | | | |
| Wanted row 152: Ibrahim al-Jawhari: al-Jabarti's obituary | filled in French | `jabarti_merveilles-biographiques-et-historiques-t5-fra_1890.txt` (1890) | 74,540 | fra | the-coptic-church-under-the-ottomans, context |
| Wanted row 152: Butcher, vol. 2 | held already (the era 9 batch vendored it); an era 8 shelf row added | `butcher_story-of-the-church-of-egypt-v2_1897.txt` (1897) | 144,216 | eng | the-coptic-church-under-the-ottomans, context |
| Open-Gaps 175: Vansleb, Histoire de l'Église d'Alexandrie | filled | `vansleb_histoire-de-l-eglise-d-alexandrie-fra_1677.txt` (1677) | 75,236 | fra | the-coptic-church-under-the-ottomans, context |
| Open-Gaps 175: Vansleb on the Copts, his journal | filled in French and in English | `vansleb_nouvelle-relation-d-un-voyage-fait-en-egypte-fra_1677.txt` (1677); `vansleb_present-state-of-egypt_1678.txt` (1678) | 92,156; 74,629 | fra; eng | the-coptic-church-under-the-ottomans, context |
| Open-Gaps 175: the Arabic History of the Patriarchs for the Ottoman patriarchs; the archons' letters and waqf deeds | not found | not on archive.org in a print by 1930 | | | |
| Wanted row 151: Bruce, Travels, vols 2 and 3 | filled | `bruce_travels-to-discover-the-source-of-the-nile-v2_1790.txt`; `bruce_travels-to-discover-the-source-of-the-nile-v3_1790.txt` (1790) | 212,558; 229,966 | eng | ethiopian-christianity-gondar-to-the-zemene-mesafint, context |
| Open-Gaps 175 (AF-1): Guidi, Annales | filled: the Ge'ez text and a French translation | `annales-regum-iyasu-ii-et-iyoas_textus-gez_guidi1910.txt` (1910); `annales-regum-iyasu-ii-et-iyoas_versio-fra_guidi1912.txt` (1912) | 129,417; 113,770 | gez; fra | ethiopian-christianity-gondar-to-the-zemene-mesafint, tradition |
| Open-Gaps 175 (AF-1): Weld Blundell, The Royal Chronicle of Abyssinia (1922) | located, not taken | the one scan has no dated title page, preface or copyright notice | | | |
| Census VII.38, VII.34: Gobat, Journal (London, 1834) | filled | `gobat_journal-of-a-three-years-residence-in-abyssinia_1834.txt` (1834) | 112,098 | eng | ethiopian-christianity-gondar-to-the-zemene-mesafint, context |
| Batch 2 (ME-7), Open-Gaps 179: the Syriac Orthodox patriarchate, Parry (1895) | located, not taken in this batch | the Columbia microfilm scan (sixmonthsinsyria00parr) carries the library's line 'Reproductions may not be made without permission from Columbia University Library'; a Google scan of the same edition (sixmonthsinasyr00parrgoog) is left for the next batch | | | |
| Open-Gaps 179 (ME-2): the Synod of Mount Lebanon, 1736 | not found | Collectio Lacensis, vol. 2, and Mansi 38 are not on archive.org | | | |
| Melkite split of 1724: Charon, tome I | not found | tome I was never printed | | | |
| Open-Gaps 177: the Varthamanappusthakam; Malayalam originals; Ittoop; E. M. Philip | not found | no print by 1930 found | | | |
| Wanted row 123 (major): Vieira, Maria Rosa Mystica | filled | `vieira_maria-rosa-mystica-parte1-por_1686.txt` (1686); `vieira_maria-rosa-mystica-parte2-por_1688.txt` (1688) | 216,909; 192,435 | por | colonial-latin-american-devotional-catholicism, society-of-jesus-1650-1814, tradition |
| Wanted row 123 (major): a Life of Vieira, Barros | filled | `barros_vida-do-apostolico-padre-antonio-vieyra-por_1746.txt` (1746) | 190,875 | por | the same two, tradition |
| Wanted row 123 (major): Vieira's Cartas | filled, tomos 1 and 2 | `vieira_cartas-tomo1-por_1735.txt`; `vieira_cartas-tomo2-por_1735.txt` (1735) | 88,664; 89,293 | por | the same two, tradition |
| Open-Gaps 176 (LA8-4): Antonil | filled | `antonil_cultura-e-opulencia-do-brasil-por_1711.txt` (1711) | 62,040 | por | colonial-latin-american-devotional-catholicism, tradition |
| Open-Gaps 176 (LA8-6): the Code noir (1685) | filled, in a collection of 1767 | `code-noir_recueil-des-reglemens-colonies-francoises-fra_prault1767.txt` (1767) | 68,904 | fra | colonial-latin-american-devotional-catholicism, context (needs-ruling) |
| Wanted row 155: Úrsula de Jesús | not found | no print by 1930; the 2004 edition is in copyright | | | |
| Open-Gaps 176 (LA8-10): Ximénez for Cancuc | held for Mark | vols 1 (1929) and 2 are CC BY-NC-ND 3.0 uploads; vol. 3, with Cancuc, is dated 1931 | | | |
| Open-Gaps 176 (LA8-5): Hernández y Dávalos; Morelos | not found | not on archive.org | | | |
| Wanted row 124 (major): Maigrot's Mandate of 1693 in a printing of the time | filled in Latin | `historia-cultus-sinensium_varia-scripta-de-cultibus-sinarum-lat_1700.txt` (1700) | 155,815 | lat | chinese-catholicism-1650-1906, tradition; Charmot's notes in the same volume, tradition (needs-ruling) |
| Wanted rows 124, 125 (major): Launay, Histoire générale, vol. 1 | filled, tomes 1 and 2 (to 1836) | `launay_histoire-generale-de-la-societe-des-missions-etrangeres-t1-fra_1894.txt`; `launay_histoire-generale-de-la-societe-des-missions-etrangeres-t2-fra_1894.txt` (1894) | 212,971; 208,847 | fra | vietnamese-catholicism-to-1815, chinese-catholicism-1650-1906, context |
| Wanted row 125 (major): Pallu's own Relation | filled | `pallu_relation-abregee-des-missions-et-des-voyages-des-evesques-francois-fra_1682.txt` (1682) | 18,786 | fra | vietnamese-catholicism-to-1815, chinese-catholicism-1650-1906, tradition |
| Wanted row 125 (major): Lambert de la Motte's own writings; the Monita; Launay's Lettres de Mgr Pallu | not found | Launay tome 1 summarizes the Monita | | | |
| Wanted row 126 (major): Rhodes, Divers voyages | filled, the printing of 1682 | `rhodes_divers-voyages-de-la-chine-et-autres-royaumes-de-l-orient-fra_1682.txt` (1682) | 87,428 | fra | vietnamese-catholicism-to-1815, tradition (needs-ruling: the missions it tells come before the window) |
| Wanted row 126 (major), Open-Gaps 178: Rhodes, the Cathechismus | filled; only the Latin can be read | `rhodes_cathechismus-in-octo-dies-divisus-lat-vie_1651.txt` (1651, by the printed licence) | 117,211 | lat, vie | vietnamese-catholicism-to-1815, tradition (needs-ruling) |
| Wanted row 126 (major): Rhodes's history of Tonkin | filled in Latin | `rhodes_tunchinensis-historiae-libri-duo-lat_1652.txt` (1652) | 61,508 | lat | vietnamese-catholicism-to-1815, tradition (needs-ruling) |
| Wanted row 126: Rhodes's catechism in modern Vietnamese | held for Mark | the one upload is CC BY-NC-ND 4.0 | | | |
| Wanted row 127 (major), Open-Gaps 178: the Sketch of the Catholic Church in Ceylon | filled | `ceylon-catholic-church_sketch-of-the-rise-and-progress_1848.txt` (1848) | 8,154 | eng | catholics-of-dutch-ceylon, context (needs-ruling) |
| Wanted row 127 (major): Rego's Life of Joseph Vaz; any English Life | not found | no print by 1930 on archive.org | | | |
| Wanted row 156, Open-Gaps 178: Baldaeus | filled in Dutch and in English | `baldaeus_naauwkeurige-beschryvinge-van-malabar-en-choromandel-en-ceylon-nld_1672.txt` (1672); `baldaeus_true-and-exact-description-of-malabar-and-coromandel-and-ceylon_churchill1703.txt` (1703) | 431,810; 265,623 | nld; eng | protestant-churches-of-the-voc-world, tradition; catholics-of-dutch-ceylon, context |
| Open-Gaps 178: Valentijn, the church of Amboina | filled, the third deel | `valentijn_oud-en-nieuw-oost-indien-deel3-nld_1726.txt` (1726) | 820,153 | nld | protestant-churches-of-the-voc-world, tradition |
| Open-Gaps 178: the Leijdecker Bible of 1733; Ambon church records | not searched | Valentijn's third deel tells the Bible dispute | | | |
| Batch 5, Open-Gaps 177: a Chinese Catholic's own text (Huang Bolu; André Ly; the Sichuan synod) | not found | no scan found | | | |
| Batch 5, Open-Gaps 177: Japan's hidden Christians (Tenchi hajimari no koto; Urakawa) | not found | no print by 1930 found | | | |
| Open-Gaps 279 (era 4), looked at again: Abu Qurrah, Bacha's French of a second treatise | rights now clear, not taken for its OCR | the preface is dated 'Paris, 20 septembre 1905' and the archive.org record's date is 1905; in the one scan (untraitdesesuvr00kurrgoog) about half the pages have the ends of their lines cut off, and the Arabic is not in the OCR | | | |
| Open-Gaps 225: an outside witness of 1650-1815 from the Muslim majority | filled in part | al-Jabarti, tome V, above | | | |

**Cautions for profile writers.**
- Line numbers in every header and row are lines of the host OCR; add 12 for the file's own lines.
- Proyart (1776): the French mission to Loango and Kakongo, not the kingdom of Kongo and not the Antonian
  movement. Letters of the prefects are quoted inside part 2.
- Pascoe (1901): a digest written by the Society's assistant secretary. Philip Quaque's words appear only where the digest
  quotes his letters; quote them as Pascoe prints them. The file is the first bound volume and stops inside the
  chapters on India.
- McCarter (1869): the appendix prints the Church Ordinance, which is not his voice. His preface speaks of
  "several years' pastoral labour among the South African Dutch colonists".
- Bruce (1790): the long s is read as f throughout and vol. 2's OCR is noisy, so check every quotation against
  the page image. The stoning of the missionaries is under King David's reign in vol. 2 (file lines about
  25638-25965); the chapter on religion is in vol. 3.
- Butcher (1897): a secondary account. Ibrahim al-Jawhari is in one footnote, spelled "Ibrahim-el Johari"; the
  name "Johar" elsewhere in the volume is the Fatimid general.
- Al-Jabarti (1890): a French translation by four named translators. The Coptic official is "Moallem Ibrahim el
  Djohari" under the year 1209; the other "El Djohari" passages are other men and a book title.
- Vansleb (1677, 1678): a Dominican's account. His catalog of the patriarchs is drawn from Arabic authors he
  names. The English is signed only "M. D., B. D."; the host's name for the translator is not in the print.
- Gobat (1834): three voices in one volume (the Society's preface, Professor Lee's history, Gobat's journal).
  The OCR is poor; check quotations against the page image.
- Guidi's Annales: the translation is French, not Latin. The Ge'ez text came through in Ethiopic letters but has
  not been checked against the print; treat it as a second witness. The title pages name no author.
- Vieira, Maria Rosa Mystica: sermon XIV (part 1) is headed as preached to the brotherhood of the Blacks of a
  sugar mill in Bahia in 1633; sermons XX and XXVII (part 2) speak of the Blacks and the enslaved in the body of
  the text, not in their headings. Sermon XV's heading was not found. Two columns are run together in places.
- Vieira, Cartas (1735): tomo 2 starts its numbering again at I, so cite the tomo with the letter number.
- Barros (1746): a Life; its subject is Vieira and its voice is Barros.
- The Code noir (1767): a collection of royal acts from 1675 to 1762. The Edict of March 1685 is file lines
  1284-2405; the Louisiana edict of 1724 is a different text.
- Launay (1894): written two centuries after the founders. The first synod of Tonkin (14 February 1670) is told
  in a few lines, not printed; the page appears twice, and the first copy's OCR reads the year as 1679. Maigrot's
  Mandate is quoted in French; the OCR reads its date as "26 mars 1698" where the Latin print has 26 March.
- Historia cultus Sinensium (1700): several authors in one volume. Maigrot's Mandate is file lines 15635-15933;
  the OCR garbles the year in its date line. A second title page follows it. The long first piece is Nicolas
  Charmot's notes, not a narrative history. The Jesuit pieces are in the appendix; cite each piece by its own
  author.
- Pallu (1682): the privileges and approbations at the head name Bourges's Relation and are dated 1665-1666;
  the dedication is dated April 1668; the title page is 1682.
- Rhodes: the Divers voyages is the printing of 1682. In the Cathechismus only the Latin can be quoted; the
  Vietnamese column is garbled and its headings for days 2 to 7 were not found. The title page of the Divers
  voyages names no author; the attribution is the host's. The missions all three describe come before the
  entry's window, which opens in 1650; the prints are of 1651, 1652 and 1682.
- The Sketch of Ceylon (1848): written after the entry's window; no author is named in the print. A regulation of 1806 and a minute of 1819 are
  printed inside the text.
- Baldaeus (1672, 1703): the English is a translation with no translator named; the OCR of its letterpress title
  reads the Dutch year as 1572. Use the Dutch for wording.
- Valentijn (1726): the church of Amboina is the first three books of the first stuk; the fourth and fifth are
  natural history. The second stuk covers other lands, and church matters there were not mapped.

## Era 9 (1815-1906), batch 2b (2026-11-15): rows 227-245, 249-262, 267-278, 323 and 327-330

Sixty-one files for 49 person rows of
`Build/Ministry/Operations/Audits/2026-11-12_wanted-sources-combined/Wanted_Sources.md`, and the date check
batch 1 left on row 223. The search record is
`Build/Ministry/Operations/Audits/2026-11-15_library-era9-b2b/Search_Log.md`. Every file has a printed year of
1930 or earlier: on its title page (six read on the scan's page image), or, for twelve whose title page
prints none, in a copyright notice, a dated preface the catalogue agrees with, or the title itself; each header
says which. Google's own preamble was stripped from twelve files at intake, and each header says what went.
Line numbers in these headers are the file's own lines.

| want | state | file(s), with the year | shelf |
|---|---|---|---|
| era 9 row 227, Walter Scott: a Life told by another | filled | `baxter-w_life-of-elder-walter-scott_1874.txt` (1874); 139,679 words; eng | the-stone-campbell-restoration-movement, context |
| era 9 row 228, 'Raccoon' John Smith: a Life told by another | filled | `williams-j-a_life-of-elder-john-smith_1870.txt` (1870); 184,885 words; eng | the-stone-campbell-restoration-movement, context |
| era 9 row 229, Peter Cartwright: his Autobiography | filled | `cartwright_autobiography-of-peter-cartwright_strickland1857.txt` (1857); 162,070 words; eng | the-second-great-awakening-and-camp-meeting-worl, nineteenth-century-methodism, tradition |
| era 9 row 233, Amanda Berry Smith: her Autobiography | filled | `smith-amanda_autobiography-story-of-the-lords-dealings_1893.txt` (1893); 214,885 words; eng | the-holiness-movement, the-black-church-in-america, tradition |
| era 9 row 234, Hannah Whitall Smith: The Christian's Secret of a Happy Life | filled | `smith-hannah-whitall_christians-secret-of-a-happy-life_rev-ed1888.txt` (1888); 65,664 words; eng | the-holiness-movement, tradition |
| era 9 row 234, Hannah Whitall Smith: her spiritual autobiography | filled | `smith-hannah-whitall_unselfishness-of-god_1903.txt` (1903); 81,241 words; eng | the-holiness-movement, tradition |
| era 9 row 235, John S. Inskip: a Life told by others | filled | `mcdonald-searles_life-of-rev-john-s-inskip_1885.txt` (1885); 123,420 words; eng | the-holiness-movement, context |
| era 9 row 236, Robert P. Wilder: the report of the movement's first convention, with his addresses | filled | `student-volunteer-movement_report-first-international-convention-cleveland_1891.txt` (1891); 99,836 words; eng | the-student-volunteer-movement-and-edinburgh-191, tradition |
| era 9 row 239, William Taylor: Story of My Life | filled | `taylor-william_story-of-my-life_ridpath1895.txt` (1895); 406,560 words; eng | nineteenth-century-methodism, tradition |
| era 9 row 329, Charles M. Sheldon: In His Steps | filled | `sheldon_in-his-steps_1897.txt` (1897); 84,862 words; eng | the-social-gospel, tradition |
| era 9 row 330, George and Sarah Clarke: Sarah Clarke's own account of the mission | filled | `clarke_founding-of-pacific-garden-mission_1914.txt` (1914); 7,438 words; eng | the-rescue-mission-movement, tradition |
| era 9 row 231, Zilpha Elaw: her Memoirs | filled | `elaw_memoirs-of-mrs-zilpha-elaw_1846.txt` (1846); 46,894 words; eng | the-black-church-in-america, tradition |
| era 9 row 232, Julia Foote: A Brand Plucked from the Fire | filled | `foote_brand-plucked-from-the-fire_1879.txt` (1879); 25,037 words; eng | the-black-church-in-america, tradition |
| era 9 row 238, James Varick: Rush's Short Account of the African Methodist Episcopal Church | filled | `rush_short-account-rise-and-progress-african-me-church_1843.txt` (1843); 24,644 words; eng | nineteenth-century-methodism, the-black-church-in-america, tradition |
| era 9 row 240, James Robinson Graves: Old Landmarkism | filled | `graves_old-landmarkism-what-is-it_1880.txt` (1880); 63,892 words; eng | nineteenth-century-baptists, tradition |
| era 9 row 241, William Bullein Johnson: The Gospel Developed | filled | `johnson-w-b_gospel-developed_1846.txt` (1846); 45,426 words; eng | nineteenth-century-baptists, tradition |
| era 9 row 243, John Wilbur: his Journal | filled | `wilbur_journal-of-the-life-of-john-wilbur_1859.txt` (1859); 274,150 words; eng | nineteenth-century-quakerism-separations, tradition |
| era 9 row 244, Lucretia Mott: a Life with her letters | filled | `hallowell_james-and-lucretia-mott-life-and-letters_1884.txt` (1884); 190,741 words; eng | nineteenth-century-quakerism-separations, context |
| era 9 row 245, Levi Coffin: his Reminiscences | filled | `coffin_reminiscences-of-levi-coffin_1876.txt` (1876); 205,688 words; eng | nineteenth-century-quakerism-separations, tradition |
| era 9 row 261, Ralph Waldo Emerson: the Address of 1838 | filled | `emerson_address-before-the-senior-class-in-divinity-college_1838.txt` (1838); 7,788 words; eng | american-unitarianism-universalism-consolidations, tradition |
| era 9 row 261, Ralph Waldo Emerson: a Life told by another (vol. 1) | filled | `cabot_memoir-of-ralph-waldo-emerson-v1_1887.txt` (1887); 96,694 words; eng | american-unitarianism-universalism-consolidations, context |
| era 9 row 262, Dorothea Dix: a Life told by another | filled | `tiffany_life-of-dorothea-lynde-dix_1890.txt` (1890); 125,351 words; eng | american-unitarianism-universalism-consolidations, context |
| era 9 row 249, Hiram Edson: his own discourse of 1849 (his account of the morning after was not found in print) | filled | `edson_time-of-the-end_1849.txt` (1849); 16,050 words; eng | restorationist-apocalyptic-ferment-and-adventism, tradition |
| era 9 row 250, Joseph Bates: his Autobiography | filled | `bates_autobiography-of-elder-joseph-bates_1868.txt` (1868); 97,858 words; eng | restorationist-apocalyptic-ferment-and-adventism, tradition |
| era 9 row 251, Emma Hale Smith: the hymnbook of 1835 | filled | `smith-emma_collection-of-sacred-hymns_kirtland1835.txt` (1835); 20,721 words; eng | latter-day-saints-lds, tradition |
| era 9 row 252, Eliza R. Snow: her poems (vol. 1) | filled | `snow_poems-religious-historical-and-political-v1_1856.txt` (1856); 42,399 words; eng | latter-day-saints-lds, tradition |
| era 9 row 256, John Bate Cardale: Readings upon the Liturgy | filled | `cardale_readings-upon-the-liturgy_1851.txt` (1851); 235,023 words; eng | catholic-apostolic-church-irvingites, tradition |
| era 9 row 257, Henry Drummond: Dialogues on Prophecy, vol. 1 (the volume names no author and no place of meeting) | filled | `dialogues-on-prophecy_v1_1828.txt` (1828); 114,815 words; eng | catholic-apostolic-church-irvingites, antecedent |
| era 9 row 257, Henry Drummond: his speeches in Parliament, with a sketch of his political career (vol. 1) | filled | `drummond-henry_speeches-in-parliament-v1_lovaine1860.txt` (1860); 180,112 words; eng | catholic-apostolic-church-irvingites, tradition |
| era 9 row 259, Benjamin Wills Newton: his own writing | filled | `newton-b-w_thoughts-on-the-apocalypse_2nd-ed1853.txt` (1853); 136,040 words; eng | plymouth-brethren-and-dispensational-formation, tradition |
| era 9 row 259, Benjamin Wills Newton: an account of the division by another | filled | `neatby_history-of-the-plymouth-brethren_1901.txt` (1901); 113,539 words; eng | plymouth-brethren-and-dispensational-formation, context |
| era 9 row 237, Jabez Bunting: a Life told by his son (vol. 1) | filled | `bunting-t-p_life-of-jabez-bunting-v1_1859.txt` (1859); 167,782 words; eng | nineteenth-century-methodism, context |
| era 9 row 242, John Clifford: a Life told by another | filled | `marchant_dr-john-clifford_1924.txt` (1924); 149,558 words; eng | nineteenth-century-baptists, context |
| era 9 row 267, Richard Hurrell Froude: his Remains (part 1, vol. 1) | filled | `froude_remains-pt1-v1_1838.txt` (1838); 130,881 words; eng | the-oxford-movement-and-anglo-catholic-revival, tradition |
| era 9 row 268, Priscilla Lydia Sellon: her bishop's letter to her | filled | `phillpotts_letter-to-miss-sellon_1852.txt` (1852); 6,670 words; eng | the-oxford-movement-and-anglo-catholic-revival, context |
| era 9 row 268, Priscilla Lydia Sellon: a critic's pamphlet of 1852 | filled | `colles_sisters-of-mercy-sisters-of-misery_1852.txt` (1852); 9,194 words; eng | the-oxford-movement-and-anglo-catholic-revival, context |
| era 9 row 271, Lord Shaftesbury: a Life told by another (vol. 1) | filled | `hodder_life-and-work-of-seventh-earl-of-shaftesbury-v1_1887.txt` (1887); 196,699 words; eng | victorian-church-of-england, context |
| era 9 row 272, Samuel Wilberforce: a Life with his diaries and letters (vol. 1) | filled | `ashwell_life-of-samuel-wilberforce-v1_1880.txt` (1880); 201,928 words; eng | victorian-church-of-england, context |
| era 9 row 273, Frederick Denison Maurice: Theological Essays | filled | `maurice_theological-essays_2nd-ed1853.txt` (1853); 141,158 words; eng | victorian-church-of-england, tradition |
| era 9 row 273, Frederick Denison Maurice: a Life told in his letters (vol. 1) | filled | `maurice-f_life-of-frederick-denison-maurice-v1_1884.txt` (1884); 210,263 words; eng | victorian-church-of-england, context |
| era 9 row 274, John William Colenso: The Pentateuch and Book of Joshua, part I | filled | `colenso_pentateuch-and-book-of-joshua-pt1_1862.txt` (1862); 74,466 words; eng | victorian-church-of-england, tradition |
| era 9 row 274, John William Colenso: Ten Weeks in Natal | filled | `colenso_ten-weeks-in-natal_1855.txt` (1855); 101,641 words; eng | victorian-church-of-england, southern-african-mission-churches, tradition |
| era 9 row 275, Charles Longley: the documents of the Lambeth Conference of 1867 | filled | `lambeth-conferences_1867-1878-1888_davidson1889.txt` (1889); 118,657 words; eng | victorian-church-of-england, tradition |
| era 9 row 278, Nicholas Wiseman: Recollections of the Last Four Popes | filled | `wiseman_recollections-of-the-last-four-popes_1858.txt` (1858); 119,694 words; eng | catholic-church-long-nineteenth-century, tradition |
| era 9 row 278, Nicholas Wiseman: his Appeal of 1850 on the hierarchy | filled | `wiseman_appeal-to-the-english-people-catholic-hierarchy_1850.txt` (1850); 14,721 words; eng | catholic-church-long-nineteenth-century, tradition |
| era 9 row 278, Nicholas Wiseman: a Life told by another (vol. 1) | filled | `ward-wilfrid_life-and-times-of-cardinal-wiseman-v1_1897.txt` (1897); 193,407 words; eng | catholic-church-long-nineteenth-century, context |
| era 9 row 328, W. T. Stead: his narrative of the Welsh revival | filled | `stead_welsh-revival-narrative-of-facts_boston1905.txt` (1905); 27,087 words; eng | the-1904-07-revival-family-wales-mukti-india-pyo, context |
| era 9 row 269, Adolphe Monod: the deathbed addresses, in French | filled | `monod_adieux-a-ses-amis-et-a-l-eglise-fra_1857.txt` (1857); 46,097 words; fra | the-reveil-and-inner-mission-awakening, tradition |
| era 9 row 269, Adolphe Monod: the deathbed addresses, in English | filled | `monod_parting-words-to-his-friends-and-the-church_1873.txt` (1873); 51,965 words; eng | the-reveil-and-inner-mission-awakening, tradition |
| era 9 row 270, Guillaume Groen van Prinsterer: Ongeloof en Revolutie, in Dutch | filled | `groen-van-prinsterer_ongeloof-en-revolutie-nld_2e-uitg1868.txt` (1868); 148,185 words; nld | dutch-neo-calvinism-secession-churches, the-reveil-and-inner-mission-awakening, tradition |
| era 9 row 276, Wilhelm Loehe: Three Books concerning the Church, in English | filled | `loehe_three-books-concerning-the-church_horn1908.txt` (1908); 47,484 words; eng | confessional-lutheran-revival-emigrations, tradition |
| era 9 row 277, Bernadette Soubirous: Lasserre, Notre-Dame de Lourdes, in French | filled | `lasserre_notre-dame-de-lourdes-fra_28e-ed1870.txt` (1870); 127,531 words; fra | catholic-church-long-nineteenth-century, context |
| era 9 row 277, Bernadette Soubirous: Lasserre, Our Lady of Lourdes, in English | filled | `lasserre_our-lady-of-lourdes_1870.txt` (1870); 136,577 words; eng | catholic-church-long-nineteenth-century, context |
| era 9 row 323, J. Taylor Hamilton: his history of the Moravian Church | filled | `hamilton-j-taylor_history-of-the-moravian-church_1900.txt` (1900); 245,775 words; eng | moravian-church-after-1815, tradition |
| era 9 row 223, Theodor Fliedner: an English account of Kaiserswerth by a lady | filled | `kaiserswerth_kaiserswerth-deaconesses-by-a-lady_1857.txt` (1857); 15,148 words; eng | the-reveil-and-inner-mission-awakening, context |
| era 9 row 230, Daniel Coker: Payne's history of his church, which tells of Coker (Coker's own Dialogue and Journal were not found in print) | filled | `payne_history-of-the-african-methodist-episcopal-church-v1_1891.txt` (1891); 226,084 words; eng | the-black-church-in-america, nineteenth-century-methodism, tradition |
| era 9 row 254, Robert Roberts: Christendom Astray | filled | `roberts-robert_christendom-astray_1883.txt` (1883); 214,643 words; eng | christadelphians, tradition |
| era 9 row 254, Robert Roberts: The Ways of Providence | filled | `roberts-robert_ways-of-providence_1881.txt` (1881); 102,609 words; eng | christadelphians, tradition |
| era 9 row 255, Mary Campbell and Margaret Macdonald: an outside history that tells of 1830 (vol. 1) | filled | `miller-edward_history-and-doctrines-of-irvingism-v1_1878.txt` (1878); 131,733 words; eng | catholic-apostolic-church-irvingites, context |
| era 9 row 255, Mary Campbell and Margaret Macdonald: the Life of Mary Campbell's minister | filled | `story_memoir-of-the-life-of-the-rev-robert-story_1862.txt` (1862); 136,333 words; eng | catholic-apostolic-church-irvingites, context |
| era 9 row 260, J. G. Bellett: one of his own books (his memoir of the early circle was not found) | filled | `bellett_short-meditation-on-the-moral-glory-of-the-lord-jesus-christ_1865.txt` (1865); 24,349 words; eng | plymouth-brethren-and-dispensational-formation, tradition |

### Rows left unfilled or part-filled

| want | state | what was looked for |
|---|---|---|
| era 9 row 230, Daniel Coker: his Dialogue (1810) and Journal (1820) | part-filled | No original printing found. Payne's History (above) tells of him. Two typescripts of 1900 are on archive.org (`msam.-282-11`, `msam.-282-12`): cite only. |
| era 9 row 249, Hiram Edson: his account of the morning after | part-filled | Not found in print before 1931. His discourse of 1849 is held (above). |
| era 9 row 253, Emmeline B. Wells: the Woman's Exponent and a told life | not-found | No bound volume; partial sets of issues only. No Life found. |
| era 9 row 258, Tirzah Miller: her diaries | not-found | First printed in 2000. |
| era 9 row 327, "Awstin": the Western Mail revival pamphlets | not-found | Nineteen queries, nothing. |
| era 9 row 268, Priscilla Lydia Sellon: her own writing, a Life | part-filled | Nothing of her own found. Two pamphlets of 1852 by others are held (above). |
| era 9 row 260, J. G. Bellett: his memoir of the early circle | part-filled | Not found. One of his own books is held (above). |
| era 9 row 255, Mary Campbell and Margaret Macdonald: Norton's Memoirs (1840) | part-filled | Not found. Miller's history and Story's Memoir are held (above). |
| era 9 row 254, Robert Roberts: his magazine and a Life | part-filled | Not found. Two of his own books are held (above). |
| era 9 row 241, William Bullein Johnson: the Proceedings of 1845 | part-filled | Not found. His own book of 1846 is held (above). |
| era 9 row 242, John Clifford: the Baptist Union's record of 1887-88 | part-filled | Not found. Marchant's Life is held (above). |
| era 9 row 240, J. R. Graves: a Life | part-filled | Hailey (1929) not found. Old Landmarkism is held (above). |
| era 9 row 236, Robert P. Wilder: his own account | part-filled | His history of 1935 not found. The convention report of 1891, with his addresses, is held (above). |
| era 9 row 276, Wilhelm Lohe: his writings in German | part-filled | Drei Bucher von der Kirche not found in German; the Neuendettelsau history of 1907 has OCR that cannot be read. The English Three Books is held (above). |
| era 9 row 277, Bernadette Soubirous: her own depositions | part-filled | Not found. Lasserre in French and English is held (above). |
| era 9 row 270, Groen van Prinsterer: an English print | not-found | None before 1931. The Dutch is held (above). |

### Shelf notes

- Lives and histories written by others are `context`; a person's or a church's own text is `tradition`, with
  any doubt in the row's note. Nothing in this batch is left at `needs-ruling`.
- Dialogues on Prophecy (1828) is `antecedent` on the Catholic Apostolic Church, whose entry opens in 1832. The
  volume names no author, no speaker and no place.
- Payne's History (1891), Rush's Short Account (1843) and Hamilton's History (1900) are each a church's history
  written by one of its own bishops or superintendents inside the entry's window: `tradition`.
- Cartwright's Autobiography (1856) is `tradition` on the Second Great Awakening, whose window closes in 1840,
  and on Nineteenth-Century Methodism. Sarah Clarke's account (1914) is `tradition` on the Rescue Mission
  Movement. Marchant's Life of Clifford (1924) is `context`.
- Hamilton's History opens the shelf `moravian-church-after-1815`, and the convention report opens
  `the-student-volunteer-movement-and-edinburgh-191`.
- No census gap was met: every row has an entry.

### Cautions for profile writers (batch 2b)

- **No year on the title page.** Both books of Hannah Whitall Smith, the Life of Inskip, Coffin,
  Sarah Clarke and Stead are dated from a copyright notice. Tiffany's Dix (the scan has no title page at all),
  Bates, Christendom Astray, Miller's Irvingism and Marchant's Clifford are dated from a preface or a
  'First published' line, with the catalogue. The Student
  Volunteer report is dated from the year in its title. Each header says so.
- **Author not named, or named by initials.** Readings upon the Liturgy names no author (the host names
  Cardale). Dialogues on Prophecy names none. Bellett's book is by "J. G. B." The Unselfishness of God is by
  "H. W. S. (Mrs. Pearsall Smith)". The Kaiserswerth account is "by a Lady". The author's name on Story's Memoir
  cannot be read in the OCR. Both translations (Monod, Lasserre) name no translator.
- **Not the person's own words.** Row 230: Payne tells of Coker; nothing of Coker's is held. Row 238: Rush's
  account is the source for Varick. Row 255: Miller is a hostile outside history, and Story's Memoir does not
  name Margaret Macdonald (it tells of the M'Donald family and leaves the sister's name blank). Row 268: both
  pamphlets are by Sellon's critics; the bishop's letter quotes her in part. Row 277: Lasserre, not Bernadette.
  Row 236: a convention report with many speakers; Wilder's addresses are located in the shelf row.
- **Later editions.** The Christian's Secret (revised and enlarged, copyright 1888, not the text of 1875);
  Newton's Thoughts on the Apocalypse (second, 1853); Maurice's Theological Essays (second, 1853); Ongeloof en
  Revolutie (second, 1868); Lasserre in French (twenty-eighth, 1870); Monod in French (1857; the English of 1873
  says it follows the fifth Paris edition); Taylor's Story of My Life (title page 1895, with matter of June
  1896); In His Steps (1897); Cartwright (1857, 'eleventh thousand', copyright 1856); Wiseman's Appeal (a
  later impression under the 1850 title page).
- **Part of a larger work.** Vol. 1 only: Bunting, Hodder's Shaftesbury, Ashwell's Wilberforce, the Life of
  Maurice, Ward's Wiseman, Cabot's Emerson, Drummond's Speeches, Dialogues on Prophecy, Snow's Poems, Payne,
  Miller. Froude's Remains is part 1, vol. 1. Colenso's Pentateuch is part I.
- **Mixed voices.** Hallowell prints the Motts' letters inside her own narrative. The Life of Maurice is told
  in his letters, edited by his son. Sarah Clarke's book prints converts' own accounts after hers. Colenso's
  Ten Weeks prints others' letters and subscription lists at the end. The bishop's Letter to Miss Sellon has an
  appendix of two other clergymen's letters. Stead's pamphlet holds a second piece by G. Campbell Morgan. The
  Lambeth volume holds three conferences; the 1867 documents are located in the shelf row. Drummond's Speeches
  open with a sketch of his political career by the editor.
- **Text faults.** Elaw's Memoirs: rough OCR, and the file breaks off in mid-sentence at its end. Rush: the
  contents list a sketch of the author's life that the scan does not hold. Coffin: the first contents page is
  absent. Lasserre in French: the first page of the papal brief is missing from the OCR. Stead: a note and a
  page are printed twice. Tiffany: no title page. Emma Smith's hymnbook is a microfilm copy with fair OCR.
- **Dialogues on Prophecy:** its own preface says the printed dialogues use made-up names and differ from the
  real conversations. It does not name Albury or Drummond.
## Era 10 (1906 to about 2010), batch 2, filled (2026-11-15): Africa, Oceania, the Orthodox and Oriental churches in their own languages

Source: the rows batch 1 left open in `Build/Ministry/Operations/Audits/2026-11-12_wanted-sources-combined/Wanted_Sources.md` (era 10
rows 331-459 and council row 37), worked by region as batch 1's handover proposed. Rights: as batch 1 (R1 to R12). The search
record, the calls, the shelf rows settled and the cautions for writers are in
`Build/Ministry/Operations/Audits/2026-11-15_library-era10-b2/Search_Log.md`; the list of items for Mark to fetch by hand is
`Hand_Fetch_List.md` beside it.

71 files, 4,273,101 words: 32 in English and 39 in other languages. Russian (28: the Paris journal Путь, numbers 1 to 25, and
three books), French (2), Zulu (2), Malayalam (2), Māori (1), Arabic (1), Armenian (1), German (1) and Greek (1).

Most of what was found for the African and Assyrian rows is an outside witness, and the table says so row by row. No first-hand
print of William Wadé Harris, Kimbangu, Kivebulaya, Rātana or Surma was found.

| want | state | file | imprint or rights basis | words | language | license |
|---|---|---|---|---:|---|---|
| Wanted Sources (2026-11-12), era 10 rows 356 (William Wadé Harris), 358 (Simon Kimbangu) and 398 (Apolo Kivebulaya): an outside account printed in their lifetimes. | filled | `gollock_sons-of-africa_1928.txt` | pd-us-by-date: printed 1928; the title page prints no year; the date used is the copyright notice, "Copyright, 1928" | 50,959 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 358 (Simon Kimbangu): an outside witness printed by 1930. | filled | `international-review-of-missions_v11_1922.txt` | pd-us-by-date: printed 1922; the year on the volume title leaf | 252,403 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 356 (William Wadé Harris): an outside witness printed by 1930. | filled | `international-review-of-missions_v12_1923.txt` | pd-us-by-date: printed 1923; the year on the volume title leaf | 240,925 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 356 (William Wadé Harris): an outside witness printed by 1930. | filled | `international-review-of-missions_v17_1928.txt` | pd-us-by-date: printed 1928; the year on the volume title leaf | 282,488 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 356: William Wadé Harris, an outside witness printed by 1930. | filled | `marty_etudes-sur-l-islam-en-cote-d-ivoire-fra_1922.txt` | pd-us-by-date: printed 1922; the title-page year | 143,380 | fra | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 356 (a passing notice of William Wadé Harris); the conference's own resolutions on Africa. | filled | `smith_christian-mission-in-africa-le-zoute-1926_1926.txt` | pd-us-by-date: printed 1926; the title-page year | 82,173 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 398: Apolo Kivebulaya, an outside witness printed in his lifetime. | filled | `tucker_eighteen-years-in-uganda-and-east-africa-v2_1908.txt` | pd-us-by-date: printed 1908; the title-page year | 125,327 | eng | Public Domain |
| Era 10, Africa: a church's own hymnal in an African language, printed by 1930. | filled | `american-zulu-mission_amagama-okuhlabelela-zul_1911.txt` | pd-us-by-date: printed 1911; the title page prints no year; the date used is the copyright notice, "Copyright 1911", with "Published March 10, 1911" beside it | 117,605 | zul | Public Domain |
| Era 10, Africa: an African writer's own book from the Lovedale mission press, printed by 1930. | filled | `jabavu_black-problem-2e_1921.txt` | pd-us-by-date: printed 1921; the title page prints no year; the date used is the dated foreword, "12th December 1920", with which the library catalog date (1920) agrees; the author's preface to this second edition is dated January 1921 | 54,706 | eng | Public Domain |
| Era 10, Africa: a church's own print in an African language, by 1930. | filled | `wanger_imfundiso-yebandhla-elikatolike-zul_1912.txt` | pd-us-by-date: printed 1912; the title-page year; a bishop's leaf dated 29 April 1915 is bound with it | 146,134 | zul | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 350: T. W. Rātana, an outside witness printed by 1930. | filled | `te-karere_v24-mri_1930.txt` | pd-us-by-date: printed 1930; the masthead dates of the numbers in the file, all of 1930 ("21 o Mei 1930" read on the page image); the host record gives the series date 1907 | 56,695 | mri | Public Domain |
| Wanted Sources (2026-11-12), era 10, the Sayfo entry: a churchman's own account printed by 1930 (it does not serve row 448: Surma is not named). | filled | `naayem_shall-this-nation-die_1921.txt` | pd-us-by-date: printed 1921; the title page prints no year; the date used is the copyright notice, "Copyright, 1921" | 65,893 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 448: Surma Khanim, an outside witness printed in 1920. | filled | `austin_baqubah-refugee-camp_1920.txt` | pd-us-by-date: printed 1920; the title-page year | 28,911 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 448 and the Sayfo entry: an outside witness printed in 1920. | filled | `wigram_our-smallest-ally_1920.txt` | pd-us-by-date: printed 1920; the title-page year, read on the page image | 16,060 | eng | Public Domain |
| Era 10, Egypt: a Coptic press writer's own book printed by 1930, with the Patriarch's encyclical of 1911 in English (the rows for Habib Girgis, 369, stay unfilled). | filled | `mikhail_copts-and-moslems-under-british-control_1911.txt` | pd-us-by-date: printed 1911; the title-page year | 38,028 | eng | Public Domain |
| Era 10, Egypt: a history of the Coptic Church in Arabic by a writer the host record styles القمص, printed by 1930. | filled | `manassa-yuhanna_tarikh-al-kanisa-al-qibtiyya-ara_1924.txt` | pd-us-by-date: printed 1924; the title-page year, read on the page image ("الطبعة الأولى سنة ١٩٢٤ م"); the OCR misreads the last digit | 214,010 | ara | Public Domain |
| Era 10, the Armenian church: a catholicos's own works in Armenian, printed by 1930; the rows for Balakian (375) and Khoren I (447) stay unfilled. | filled | `khrimian_amboghjakan-yerker-hye_1929.txt` | pd-us-by-date: printed 1929; the title-page year | 268,990 | hye | Public Domain |
| Era 10, the Armenian church: the church's own liturgy in an English made by its priests, printed by 1930. | filled | `armenian-church_divine-liturgy_1908.txt` | pd-us-by-date: printed 1908; the title-page year, read on the page image ("MCMVIII"; the verso reads "First Published in 1908") | 19,858 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 440 (located by batch 1, now checked): it does not carry the events of 1912. | filled | `panjikaran_syrian-church-in-malabar_1912.txt` | pd-us-by-date: printed 1912; the title-page year | 21,642 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 440 and the Mar Thoma entry: a Malayalam church monthly from before the division of 1912. | filled | `malankara-sabha-tharaka_v6-no12-mal_1910.txt` | pd-us-by-date: printed 1910; the year in the imprint on the cover, read on the page image | 10,675 | mal | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 440 and the Malankara entry: a Malayalam church monthly of the 1920s. | filled | `catholic-sabha_v2-nos5-6-mal_1922.txt` | pd-us-by-date: printed 1922; the year printed on the calendar leaf after the cover, read on the page image ("1922" and the Malayalam-era year "1098") | 14,239 | mal | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n01-rus_1925.txt` | pd-us-by-date: printed 1925; the masthead date | 79,630 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n02-rus_1926.txt` | pd-us-by-date: printed 1926; the masthead date ("№ 2. Январь 192[6]": the OCR garbles the last digit; number 1 is dated September 1925 and number 3 is dated 1926) | 64,394 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n03-rus_1926.txt` | pd-us-by-date: printed 1926; the masthead date | 62,694 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n04-rus_1926.txt` | pd-us-by-date: printed 1926; the masthead date | 87,349 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n05-rus_1926.txt` | pd-us-by-date: printed 1926; the masthead date | 49,136 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n06-rus_1927.txt` | pd-us-by-date: printed 1927; the masthead date | 58,452 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n07-rus_1927.txt` | pd-us-by-date: printed 1927; the masthead date | 58,544 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n08-rus_1927.txt` | pd-us-by-date: printed 1927; the masthead date | 75,488 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n09-rus_1928.txt` | pd-us-by-date: printed 1928; the masthead date | 43,565 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n10-rus_1928.txt` | pd-us-by-date: printed 1928; the masthead date | 34,672 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n11-rus_1928.txt` | pd-us-by-date: printed 1928; the masthead date | 37,011 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n12-rus_1928.txt` | pd-us-by-date: printed 1928; the masthead date | 34,731 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n13-rus_1928.txt` | pd-us-by-date: printed 1928; the masthead date | 30,408 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n14-rus_1928.txt` | pd-us-by-date: printed 1928; the masthead date ("№ 14. Декабрь 1928") | 32,732 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n15-rus_1929.txt` | pd-us-by-date: printed 1929; the masthead date | 37,120 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n16-rus_1929.txt` | pd-us-by-date: printed 1929; the masthead date | 28,295 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n17-rus_1929.txt` | pd-us-by-date: printed 1929; the OCR misreads the masthead year as "1939"; numbers 16 and 18 are both dated 1929, and a piece in this number is dated "23. III. 1929" | 30,931 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n18-rus_1929.txt` | pd-us-by-date: printed 1929; the masthead date | 34,339 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n19-rus_1929.txt` | pd-us-by-date: printed 1929; the masthead date | 34,490 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n20-rus_1930.txt` | pd-us-by-date: printed 1930; the masthead date | 34,023 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n21-rus_1930.txt` | pd-us-by-date: printed 1930; the masthead date | 40,253 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n22-rus_1930.txt` | pd-us-by-date: printed 1930; the masthead date | 40,498 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n23-rus_1930.txt` | pd-us-by-date: printed 1930; the masthead date | 36,224 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n24-rus_1930.txt` | pd-us-by-date: printed 1930; the masthead date | 34,112 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 rows 371 (Sergei Bulgakov) and 372 (Georges Florovsky): their own articles in the Paris school's journal; the debate on Metropolitan Sergius (row 377). | filled | `put_n25-rus_1930.txt` | pd-us-by-date: printed 1930; the masthead date | 36,029 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v1-no3-september-1920.txt` | pd-us-by-date: printed 1920; the cover date | 28,462 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v2-no2-july-1921.txt` | pd-us-by-date: printed 1921; the cover date | 23,829 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v3-no2-july-1922.txt` | pd-us-by-date: printed 1922; the cover date | 23,709 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v3-no3-october-1922.txt` | pd-us-by-date: printed 1922; the cover date | 25,508 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v4-no1-march-1923.txt` | pd-us-by-date: printed 1923; the cover date | 27,274 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v4-no2-may-1923.txt` | pd-us-by-date: printed 1923; the cover date | 36,142 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v4-no3-august-1923.txt` | pd-us-by-date: printed 1923; the cover date | 28,975 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v4-no4-november-1923.txt` | pd-us-by-date: printed 1923; the cover date | 18,970 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v8-no4-winter-1927.txt` | pd-us-by-date: printed 1927; the cover date | 22,873 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v10-no1-spring-1929.txt` | pd-us-by-date: printed 1929; the cover date | 24,626 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v11-no1-spring-1930.txt` | pd-us-by-date: printed 1930; the cover date | 23,275 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10: Orthodox documents of 1920-1930 in a contemporary English print (rows 370, 376, 377, 441 and the Greek Church entry). | filled | `christian-east_v11-no2-summer-1930.txt` | pd-us-by-date: printed 1930; the cover date | 22,199 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 376: Patriarch Tikhon, his own words in Russian in a print of his lifetime. | filled | `nikolaevskii-sobor_ko-dniu-dvadtsatipiatiletiia-patriarkha-tikhona-rus_1922.txt` | pd-us-by-date: printed 1922; the title-page year | 12,952 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 376 and council row 37: Patriarch Tikhon's epistle of January 1918 in Russian, in a print of 1923; the renovationist side. | filled | `vvedensky_tserkov-i-gosudarstvo-rus_1923.txt` | pd-us-by-date: printed 1923; the title-page year, read on the page image | 75,691 | rus | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 376: Patriarch Tikhon, his epistle of February 1922 in Russian; the New Martyrs entry. | filled | `valentinov_chernaia-kniga-rus_1925.txt` | pd-us-by-date: printed 1925; the title-page year | 94,550 | rus | Public Domain |
| Era 10, the Balkan Orthodox entry: an Orthodox theologian's own account of his church, printed by 1930 (the rows for Kiril, 445, stay unfilled). | filled | `zankov_eastern-orthodox-church_lowrie1929.txt` | pd-us-by-date: printed 1929; the title-page year, read on the page image; the OCR misreads it as 1939 | 38,678 | eng | Public Domain |
| Era 10, the Balkan Orthodox entry: an Orthodox theologian's own account of his church in the language he gave it in, printed by 1930. | filled | `zankov_orthodoxe-christentum-des-ostens-deu_1928.txt` | pd-us-by-date: printed 1928; the title-page year | 55,349 | deu | Public Domain |
| Wanted Sources (2026-11-12), era 10, the Balkan Orthodox entry (row 444, Dimitrije, stays unfilled): a Serbian churchman's own words printed by 1930. | filled | `velimirovic_soul-of-serbia_1916.txt` | pd-us-by-date: printed 1916; the title-page year | 22,969 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10, the Balkan Orthodox entry (row 444, Dimitrije, stays unfilled): a Serbian churchman's own words printed by 1930. | filled | `velimirovic_agony-of-the-church_1917.txt` | pd-us-by-date: printed 1917; the title-page year | 19,756 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10, the Balkan Orthodox entry (row 444, Dimitrije, stays unfilled): a Serbian churchman's own words printed by 1930. | filled | `velimirovic_religion-and-nationality-in-serbia_1915.txt` | pd-us-by-date: printed 1915; no year is legible on the title page in the OCR; the date used is the dated prefatory note, "June 15, 1915", with which the library catalog date agrees | 5,415 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10, the Balkan Orthodox entry (row 444, Dimitrije, stays unfilled): a Serbian churchman's own words printed by 1930. | filled | `velimirovic_serbia-in-light-and-darkness_1916.txt` | pd-us-by-date: printed 1916; the title-page year, read on the page image | 30,156 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10, the Balkan Orthodox entry (row 444, Dimitrije, stays unfilled): a Serbian churchman's own words printed by 1930. | filled | `velimirovic_christianity-and-war_1915.txt` | pd-us-by-date: printed 1915; the year on the printed cover, read on the page image; the pamphlet has no separate title page | 9,208 | eng | Public Domain |
| Era 10, the Greek Church and the Ecumenical Patriarchate entry: the Patriarchate's own print in Greek, 1920 (the encyclical of 1920 in Greek was not found). | filled | `ecumenical-patriarchate_mavri-vivlos-ell_1920.txt` | pd-us-by-date: printed 1920; the title-page year, read on the page image | 37,978 | ell | Public Domain |
| Wanted Sources (2026-11-12), era 10: the encyclical of the Ecumenical Patriarchate of January 1920 (not found by batch 1), in the English of 1924. | filled | `bell_documents-on-christian-unity-1920-24_1924.txt` | pd-us-by-date: printed 1924; the title-page year | 119,836 | eng | Public Domain |
| Wanted Sources (2026-11-12), era 10 row 416: Alfred Loisy, L'Évangile et l'Église in French (the first edition of 1902 is still wanted). | filled | `loisy_evangile-et-l-eglise-3e-ed-fra_1904.txt` | pd-us-by-date: printed 1904; the title-page year, read on the page image | 58,500 | fra | Public Domain |

### Era 10, batch 2: wanted rows not filled

| want (row) | result | where it stands |
|---|---|---|
| William Wadé Harris, his own teaching (356); Kimbangu, the trial record and his church's prints (358); Kivebulaya's diary (398) | outside witnesses only | Held now: missionary and colonial accounts of 1908-1928 (see the table). Not found: Casely Hayford's William Waddy Harris (1915), Lloyd's Apolo of the Pygmy Forest (1923), Walker's Story of the Ivory Coast (1926), any Belgian print on the trial of 1921. On the hand-fetch list. |
| Orimolade (357); Babalola (380); Lekganyane (381); Spartas (392); the other African-Initiated Churches and Revival people | not found | Nothing printed by 1930 on archive.org. The hymn book of the National Church of Nigeria and the Cameroons (`hymnsprayersforu00abaniala`) prints no year and was not taken. The Dictionary of African Christian Biography stays cite and link (R3). |
| T. W. Rātana, Te Whetu Marama (350) | an outside witness only; refused host | Te Karere for 1930 is held (another church's paper). Te Whetu Marama is reported to be on Papers Past, which was not opened: on the hand-fetch list. Two Māori tracts by Wiremu Takana (`hekupuwhakamaram00gard`, `hekupuwhaiwhakaa00kara`) print no year and were not taken. |
| Māori and Pacific church prints of 1896-1918 (batch 1: located, unchecked) | held for Mark | The Auckland Sunday School Union's Māori hymnal of 1916 (`hehimenemotekara00unse`), a Māori tract of 1897 and a Tongan hymnal of 1912 carry a host field claiming copyright for Intellectual Reserve, Inc. Not taken. Latter-day Saint hymnals in Tahitian (1921) and Hawaiian (1907) are free of that field but serve no wanted row. |
| The Catholic Worker, more scans of the printed paper (364) | not found | No other issue of the New York paper is on archive.org; the three "Catholic Worker" pamphlets there (two of them of 1947) are the Melbourne paper's. |
| The Moscow council of 1917-18, its Acts and Definitions (council row 37; 376) | located, reprints only | Every scan on archive.org is a reprint of 1994 or later. The print of 1918 is on the hand-fetch list (rusneb.ru, the Russian State Library). Tikhon's epistle of January 1918 is now held in Russian inside Vvedensky (1923). |
| Metropolitan Sergius, the declaration of 1927 in Russian (377); Joseph of Petrograd (442) | part filled | The letter of 16/29 July 1927 is now held in the English of The Christian East (winter 1927), printed "in full"; Путь numbers 9, 10 and 11 argue about it from both sides. No Russian print of the text and no full rejection of it was found. |
| Sergei Bulgakov, Svet nevechernii; the Sophia file (371) | part filled | His articles in Путь to 1930 are held. Свет невечерний and the books of 1927-1929 were not found; the controversy of 1935-37 is after 1930. |
| Vladimir Lossky (373) | not found | No piece of his is in Путь to 1930; every "Лосскій" there is N. O. Lossky. |
| Kyrion II (370); Ambrosi Khelaia (441) | part filled | The Christian East prints Ambrose's Genoa memorandum in English (May 1923; the scan lacks its last page) and outside articles on Kyrion II. Nothing of Kyrion's own was found. |
| The encyclical of January 1920 in Greek; the Pan-Orthodox acts of 1923 in Greek | not found | Both are held in English (Bell 1924; The Christian East, November 1923). Ἐκκλησιαστικὴ Ἀλήθεια was not found. |
| Cristea (443); Dimitrije (444); Kiril (445); Trifa (374) | not found | Serbian, Bulgarian and Romanian church journals are not on archive.org. Velimirović's English books of 1915-1917 and Zankov's book are held. |
| Grigoris Balakian, Armenian Golgotha, 1922 (375); Khoren I (447) | not found; located | Not on archive.org. A record at the Deutsche Digitale Bibliothek (a Bavarian State Library copy) is on the hand-fetch list. The journal Էջմիածին for 1918-19 (`1918-12`) prints no Gregorian date and has unusable OCR. |
| Habib Girgis (369); Kyrillos VI (437) | not found | `AAlexandrina-102649` is a printing of 1970 (its preface is dated April 1970). No other dated book of his and no issue of al-Karma was found. |
| Surma Khanim, Assyrian Church Customs, 1920 (448) | outside witnesses only | Austin (1920) and Wigram (1920) are held. Her own book was not found; Naayem's book does not name her. Yohannan's Death of a Nation (1917) is on archive.org with a third of its text missing and was not taken. |
| Abdul Masih II and Baselios Paulose I, 1912 (440) | part filled | Two Malayalam monthlies (1910, 1922) and Panjikaran (1912) are held; none carries the consecration of 1912. Three issues of the Malankara Edavaka Pathrika (volume 20) and one of the Suriyani Sabha print only Malayalam-era numerals and were not taken. Mizo and Khasi church prints of 1912-1930 were located and not opened. |
| Alfred Loisy, L'Évangile et l'Église, the first edition of 1902 (416) | held for Mark | The third edition (1904) is now held. A search result reports the first on Gallica, which refused a plain fetch: on the hand-fetch list, to be confirmed. |
| The Apostolic Faith; Fosdick in The Christian Work; Larkin; Bartleman; Penn-Lewis; Blair; Riley; Laws; Bonhoeffer; Barth's Römerbrief; Haywood, Ewart, McAlister; Seymour 1915 | hand-fetch list | `Hand_Fetch_List.md` gives the record and edition for each, or says that none was found. |
## Era 9 (1815-1906), batch 2a (2026-11-15): Africa, Asia, Oceania, Latin America, the Caribbean and the Eastern churches

Seventy-one files for the era 9 person rows of
`Build/Ministry/Operations/Audits/2026-11-12_wanted-sources-combined/Wanted_Sources.md` that lie outside
Britain, Europe and North America (rows 226, 246-248, 263-266, 279-322 and 324-326), with batch 1's not-found
rows tried by new routes and the date checks batch 1 left owing. The search record is
`Build/Ministry/Operations/Audits/2026-11-15_library-era9-b2a/Search_Log.md`. Twenty-six files are in the
tradition's own language: Russian (7), Spanish (5), French (4), Portuguese (3), Ukrainian (2), Dutch (2),
Greek, German and Italian (1 each). Every file rests on a printed year of 1930 or earlier; the header of each
names where the year stands. At intake Google's preamble and the lines that hold only the scanner's page mark
were removed, and each header says what was removed. In three Google scans (Jessup vol. 1, My Life in Christ,
Reyes) the OCR broke the page mark over two lines or misread it; those lines remain, and the headers say so. Rows 227-245, 249-262, 267-278, 323 and 327-330 are left for batch 2b.

Batch 1's eighteen `needs-ruling` shelf rows were decided in this batch by the shelf principle Mark ruled on 15
November; the table of batch 1 above shows the roles as they now stand. No row of this batch is left at
`needs-ruling`.

| want | state | file(s), with the imprint year | shelf |
|---|---|---|---|
| era 9 row 181, John Nelson Darby: lectures of his own | filled | `darby_seven-lectures-on-the-second-coming-of-the-lord_toronto1863.txt` (1863); 61,086 words; eng | plymouth-brethren-and-dispensational-formation, tradition |
| era 9 row 181, John Nelson Darby: lectures of his own, translated from the French | filled | `darby_studies-on-the-book-of-daniel_3rd-ed1864.txt` (1864); 40,206 words; eng | plymouth-brethren-and-dispensational-formation, tradition |
| era 9 row 181, John Nelson Darby: a book of his own, printed without his name | filled | `darby_dialogues-on-the-essays-and-reviews_2nd-ed1863.txt` (1863); 187,982 words; eng | plymouth-brethren-and-dispensational-formation, tradition |
| era 9 row 181, John Nelson Darby: a history of the Brethren by another hand | held already | `neatby_history-of-the-plymouth-brethren_1901.txt` (vendored by era 9 batch 2b); chapter IX, on Darby's supremacy, is at lines 7779-8463 | plymouth-brethren-and-dispensational-formation, context (added to that file's map row) |
| era 9 row 186, Antonio Conselheiro: an army officer's account of the war, in Portuguese | filled | `macedo-soares_a-guerra-de-canudos-por_1902.txt` (1902); 75,880 words; por | canudos-belo-monte, context |
| era 9 row 191, Catherine Booth: Aggressive Christianity | filled | `booth-catherine_aggressive-christianity_boston1883.txt` (1883); 56,711 words; eng | the-salvation-army, tradition |
| era 9 row 191, Catherine Booth: Godliness, her addresses of 1881 | filled | `booth-catherine_godliness_1883.txt` (1883); 50,227 words; eng | the-salvation-army, tradition |
| era 9 row 207, Kiai Sadrach: a Dutch missionary's account | filled | `adriaanse_sadrachs-kring-nld_1899.txt` (1899); 171,390 words; nld | indonesian-christianity, context |
| era 9 row 207, Kiai Sadrach: a Dutch mission history | filled | `coolsma_de-zendingseeuw-voor-nederlandsch-oost-indie-nld_1901.txt` (1901); 621,962 words; nld | indonesian-christianity, context |
| era 9 rows 210 and 318, Charles Lwanga and Joseph Mukasa Balikuddembe: a French account that names both | filled | `klein_le-cardinal-lavigerie-et-ses-oeuvres-d-afrique-fra_1897.txt` (1897); 105,124 words; fra | east-african-christianity-uganda-martyrs, context |
| era 9 row 213, Mangena Mokone: an entry in the African Methodist Episcopal Church's encyclopaedia | filled | `wright_centennial-encyclopaedia-of-the-african-methodist-episcopal-church_1916.txt` (1916); 300,374 words; eng | african-initiated-churches-harrist-aladura-zioni, the-black-church-in-the-twentieth-century, context |
| era 9 row 226, Herman of Alaska: the Valaam monastery's account of the Kodiak mission, with his letters | filled | `valaam_ocherk-iz-istorii-amerikanskoi-pravoslavnoi-missii-rus_1894.txt` (1894); 66,319 words; rus | alaskan-mission-herman-veniaminov, context |
| era 9 rows 246 and 248, Samuel Sharpe and Henry Bleby: Bleby's narrative | filled | `bleby_death-struggles-of-slavery_3rd-ed1868.txt` (1868); 119,414 words; eng | caribbean-churches-of-slavery-and-emancipation, tradition |
| era 9 row 247, John Smith of Demerara: a Life | filled | `wallbridge_demerara-martyr-memoirs-of-the-rev-john-smith_1848.txt` (1848); 119,293 words; eng | caribbean-churches-of-slavery-and-emancipation, context |
| era 9 row 247, John Smith of Demerara: the trial record | filled | `london-missionary-society_report-of-the-proceedings-against-the-late-rev-j-smith-of-demerara_1824.txt` (1824); 120,575 words; eng | caribbean-churches-of-slavery-and-emancipation, context |
| era 9 rows 263 to 266, the Taiping leaders and Issachar Roberts: an outside account | filled | `meadows_chinese-and-their-rebellions_1856.txt` (1856); 263,387 words; eng | taiping-heavenly-kingdom, context |
| era 9 rows 263 to 266, the Taiping leaders and Issachar Roberts: an outside account | filled | `brine_taeping-rebellion-in-china_1862.txt` (1862); 135,441 words; eng | taiping-heavenly-kingdom, context |
| era 9 rows 263 to 266, the Taiping leaders: Lindley, vol. 2 | filled | `lindley_ti-ping-tien-kwoh-v2_1866.txt` (1866); 151,958 words; eng | taiping-heavenly-kingdom, context |
| era 9 row 279, Andrey Sheptytsky: a pastoral letter on repentance | filled | `sheptytsky_o-pokaianiiu-lyst-pastyrskii-ukr_1901.txt` (1901); 11,631 words; ukr | ruthenian-greek-catholic-polotsk-to-galicia, tradition |
| era 9 row 279, Andrey Sheptytsky: his book for the Ruthenians of Canada | filled | `sheptytsky_kanadiiskym-rusynam-ukr_1911.txt` (1911); 20,317 words; ukr | ruthenian-greek-catholic-polotsk-to-galicia, tradition |
| era 9 row 280, Isabelo de los Reyes: his memorial on the revolution of 1896-97 | filled | `reyes_la-sensacional-memoria-spa_1899.txt` (1899); 45,366 words; spa | philippine-catholicism-gomburza-to-aglipay, tradition |
| era 9 row 280, Gregorio Aglipay: documents of the Iglesia Filipina Independiente | filled | `iglesia-filipina-independiente_documentos-interesantes-spa_1906.txt` (1906); 10,653 words; spa | philippine-catholicism-gomburza-to-aglipay, tradition |
| era 9 row 280, Gregorio Aglipay: the church's catechism | held already | `aglipay_catequesis-de-la-iglesia-filipina-independiente-spa_1912.txt` (vendored by the era 10 batch) | — |
| era 9 row 281, Apolinario de la Cruz: a note on the Cofradia de San Jose | filled | `blair-robertson_philippine-islands-v52_1907.txt` (1907); 109,796 words; eng | philippine-catholicism-gomburza-to-aglipay, context |
| era 9 row 282, Niijima Jo: a Life with his letters | filled | `hardy_life-and-letters-of-joseph-hardy-neesima_1891.txt` (1891); 109,790 words; eng | japanese-christianity-hidden-emergence-meiji, context |
| era 9 row 282, Niijima Jo: a sketch of his life by a colleague | filled | `davis_sketch-of-the-life-of-rev-joseph-hardy-neesima_1890.txt` (1890); 37,841 words; eng | japanese-christianity-hidden-emergence-meiji, context |
| era 9 row 283, Uchimura Kanzo: his own account | filled | `uchimura_diary-of-a-japanese-convert_1895.txt` (1895); 61,745 words; eng | japanese-christianity-hidden-emergence-meiji, tradition |
| era 9 row 284, Fabre Geffrard: a later account of the Concordat of 1860 | filled | `leger_haiti-her-history-and-her-detractors_1907.txt` (1907); 124,684 words; eng | haitian-church-rupture-to-concordat, context |
| era 9 row 284, Fabre Geffrard: the text of the Concordat of 1860, in a Vatican collection | filled | `mercati_raccolta-di-concordati-ita-fra-lat_1919.txt` (1919); 529,974 words; ita | haitian-church-rupture-to-concordat, catholic-church-long-nineteenth-century, tradition |
| era 9 row 285, Benito Juarez: the Reform laws, 1856 to 1861 | filled | `mexico_codigo-de-la-reforma-spa_1861.txt` (1861); 133,919 words; spa | nineteenth-century-latin-american-catholicism, context |
| era 9 row 286, Gabriel Garcia Moreno: his writings and speeches, vol. 1 | filled | `garcia-moreno_escritos-y-discursos-t1-spa_1887.txt` (1887); 116,857 words; spa | nineteenth-century-latin-american-catholicism, tradition |
| era 9 row 286, Gabriel Garcia Moreno: his official writings, vol. 2 | filled | `garcia-moreno_escritos-y-discursos-t2-spa_1888.txt` (1888); 110,819 words; spa | nineteenth-century-latin-american-catholicism, tradition |
| era 9 row 286, Gabriel Garcia Moreno: a Life, in English | filled | `berthe_garcia-moreno-president-of-ecuador_herbert1889.txt` (1889); 88,155 words; eng | nineteenth-century-latin-american-catholicism, context |
| era 9 row 287, Vital Maria Goncalves de Oliveira: his own defence | filled | `vital_o-bispo-de-olinda-e-os-seus-accusadores-por_1873.txt` (1873); 40,202 words; por | nineteenth-century-latin-american-catholicism, tradition |
| era 9 row 287, Antonio de Macedo Costa: his own account of the religious question | filled | `macedo-costa_a-questao-religiosa-do-brazil-perante-a-santa-se-por_1886.txt` (1886); 123,834 words; por | nineteenth-century-latin-american-catholicism, tradition |
| era 9 row 289, Minh Mang: the edict of 1833 in a mission history, in French | filled | `louvet_la-cochinchine-religieuse-v2-fra_1885.txt` (1885); 166,328 words; fra | vietnamese-catholicism-1815-1906, context |
| era 9 row 289, Minh Mang: the edict of 1833 in the Paris Mission's history, in French | held already | `launay_histoire-generale-de-la-societe-des-missions-etrangeres-t2-fra_1894.txt` (vendored by the era 8 batch); the edict of 6 January 1833 is at lines 47316-47419 | vietnamese-catholicism-1815-1906, context (a second map row on that file) |
| era 9 row 289, Minh Mang: an English history of the persecutions | filled | `shortland_persecutions-of-annam_1875.txt` (1875); 125,161 words; eng | vietnamese-catholicism-1815-1906, context |
| era 9 row 290, Peter Paul Massaad: an outside account of the Maronites, 1840 to 1860 | filled | `churchill_druzes-and-the-maronites-under-the-turkish-rule_1862.txt` (1862); 55,762 words; eng | maronite-church-1815-1906, context |
| era 9 rows 293 and 197, Macarius and Ambrose of Optina: the monastery's own history | filled | `optina_istoricheskoe-opisanie-kozelskoi-optinoi-pustyni-rus_1902.txt` (1902); 62,887 words; rus | the-optina-elders-and-russian-ascetic-renewal, tradition |
| era 9 row 294, Ivan Kireevsky: his collected works, vol. 1 | filled | `kireevsky_polnoe-sobranie-sochinenii-t1-rus_gershenzon1911.txt` (1911); 94,973 words; rus | the-optina-elders-and-russian-ascetic-renewal, tradition |
| era 9 row 295, Theophan the Recluse: his sermons to the Tambov flock | filled | `feofan_slova-k-tambovskoi-pastve-rus_1861.txt` (1861); 80,406 words; rus | the-optina-elders-and-russian-ascetic-renewal, russian-church-synodal-century, tradition |
| era 9 row 295, Theophan the Recluse: sermons on the godly life | filled | `feofan_bogougodnaia-zhizn-voobshche-rus_2nd-ed1899.txt` (1899); 26,781 words; rus | the-optina-elders-and-russian-ascetic-renewal, russian-church-synodal-century, tradition |
| era 9 row 296, Makary (Glukharev): materials for his biography | filled | `filimonov_materialy-dlia-biografii-arkhimandrita-makariia-rus_1888.txt` (1888); 73,160 words; rus | russian-church-synodal-century, context |
| era 9 row 297, John of Kronstadt: extracts from his diary, in Russian, vol. 1 | filled | `ioann-kronshtadtskii_moia-zhizn-vo-khriste-t1-rus_1891.txt` (1891); 57,652 words; rus | russian-church-synodal-century, tradition |
| era 9 row 297, John of Kronstadt: extracts from his diary, in English | filled | `ioann-kronshtadtskii_my-life-in-christ_goulaeff1897.txt` (1897); 272,797 words; eng | russian-church-synodal-century, tradition |
| era 9 row 299, Grigor Odian: the Armenian National Constitution in English, in an appendix | filled | `lynch_armenia-travels-and-studies-v2_1901.txt` (1901); 247,209 words; eng | armenian-christianity-zartonk, context |
| era 9 rows 300 and 301, Theoklitos Pharmakidis: a pamphlet against Konstantinos Oikonomos | filled | `pharmakidis_oikonomos-ho-ex-oikonomon-ell_1849.txt` (1849); 63,973 words; ell | orthodoxy-after-1821-balkan-autocephalies, tradition |
| era 9 row 302, Antim I: the firman of 1870 in German, in a dissertation | filled | `scheffler_das-bulgarische-exarchat-und-der-mazedonische-kirchenstreit-deu_1909.txt` (1909); 13,792 words; deu | orthodoxy-after-1821-balkan-autocephalies, context |
| era 9 row 303, Thomas Jones: an entry in a Welsh biographical dictionary | filled | `evans_biographical-dictionary-of-ministers-and-preachers-of-the-welsh-calvinistic-methodist-body_1907.txt` (1907); 154,508 words; eng | northeast-india-revivals-and-the-mar-thoma-refor, context |
| era 9 row 304, Edwin W. Clark: his wife's account of the Naga mission | filled | `clark_corner-in-india_1907.txt` (1907); 40,734 words; eng | northeast-india-revivals-and-the-mar-thoma-refor, tradition |
| era 9 row 304, Edwin W. Clark: the Assam Mission's jubilee papers | filled | `assam-mission_papers-and-discussions-of-the-jubilee-conference-1886_1887.txt` (1887); 103,908 words; eng | northeast-india-revivals-and-the-mar-thoma-refor, tradition |
| era 9 rows 306 and 307, Tewodros II and Abuna Salama III: a captive missionary's account | filled | `stern_captive-missionary_1868.txt` (1868); 97,522 words; eng | ethiopian-christianity-tewodros-to-menelik, context |
| era 9 rows 306 and 307, Tewodros II and Abuna Salama III: a captive's account | filled | `blanc_narrative-of-captivity-in-abyssinia_1868.txt` (1868); 107,104 words; eng | ethiopian-christianity-tewodros-to-menelik, context |
| era 9 rows 308, 309 and 310, Yohannes IV, Menelik II and Taytu: the royal chronicle, in French, tome I | filled | `guebre-sellassie_chronique-du-regne-de-menelik-ii-t1-fra_coppet1930.txt` (1930); 220,265 words; fra | ethiopian-christianity-tewodros-to-menelik, tradition |
| era 9 row 308, Yohannes IV: an outside account | filled | `wylde_modern-abyssinia_1901.txt` (1901); 252,750 words; eng | ethiopian-christianity-tewodros-to-menelik, context |
| era 9 row 311, Liang Fa: Morrison's Memoirs, vol. 2 | filled | `morrison_memoirs-of-the-life-and-labours-of-robert-morrison-v2_1839.txt` (1839); 234,648 words; eng | the-missionary-movement-s-native-churches-seramp, context |
| era 9 row 311, Liang Fa: a list of his works | filled | `wylie_memorials-of-protestant-missionaries-to-the-chinese_1867.txt` (1867); 139,374 words; eng | the-missionary-movement-s-native-churches-seramp, context |
| era 9 row 311, Liang Fa: the missionary's account of a baptism in 1816 | filled | `milne_retrospect-of-the-first-ten-years-of-the-protestant-mission-to-china_1820.txt` (1820); 112,281 words; eng | the-missionary-movement-s-native-churches-seramp, context |
| era 9 row 312, Ta'unga: a missionary's account that quotes his reports | filled | `gill_gems-from-the-coral-islands-western-polynesia_1855.txt` (1855); 69,182 words; eng | the-missionary-movement-s-native-churches-seramp, context |
| era 9 row 313, Joeli Bulu: his autobiography, in translation | filled | `bulu_joel-bulu-the-autobiography-of-a-native-minister-in-the-south-seas_2nd-ed1884.txt` (1884); 31,438 words; eng | the-missionary-movement-s-native-churches-seramp, tradition |
| era 9 rows 314, 315 and 316, Rasalama, Rafaravavy and Ranavalona I: the missionaries' narrative of the persecution | filled | `freeman-johns_narrative-of-the-persecution-of-the-christians-in-madagascar_1840.txt` (1840); 98,021 words; eng | malagasy-christianity, context |
| era 9 rows 316 and 317, Ranavalona I and Ranavalona II: Ellis's later narrative | filled | `ellis_martyr-church-christianity-in-madagascar_1870.txt` (1870); 115,449 words; eng | malagasy-christianity, context |
| era 9 row 318, Joseph Mukasa Balikuddembe: a mission history that names him | filled | `stock_story-of-uganda-and-the-victoria-nyanza-mission_1892.txt` (1892); 63,830 words; eng | east-african-christianity-uganda-martyrs, context |
| era 9 row 319, James Hannington: a Life | filled | `dawson_james-hannington-a-history-of-his-life-and-work_1887.txt` (1887); 148,671 words; eng | east-african-christianity-uganda-martyrs, context |
| era 9 row 319, James Hannington: his last journals | filled | `hannington_last-journals-of-bishop-hannington_dawson1888.txt` (1888); 49,043 words; eng | east-african-christianity-uganda-martyrs, tradition |
| era 9 row 320, Mwanga II: a missionary's Life, with his letters | filled | `mackay_a-m-mackay-pioneer-missionary-to-uganda_by-his-sister1891.txt` (1891); 126,026 words; eng | east-african-christianity-uganda-martyrs, context |
| era 9 row 321, Ntsikana: his hymn in English, in a later history | filled | `molema_bantu-past-and-present_1920.txt` (1920); 158,701 words; eng | southern-african-mission-churches, context |
| era 9 row 322, Moshoeshoe: Casalis, The Basutos | filled | `casalis_basutos_1861.txt` (1861); 102,140 words; eng | southern-african-mission-churches, tradition |
| era 9 row 322, Moshoeshoe: Casalis, Les Bassoutos, in French | filled | `casalis_les-bassoutos-fra_1859.txt` (1859); 95,204 words; fra | southern-african-mission-churches, tradition |
| era 9 row 324, Pliny Fisk: a Memoir | filled | `bond_memoir-of-the-rev-pliny-fisk_1828.txt` (1828); 151,100 words; eng | arab-evangelical-churches, context |
| era 9 rows 324, 325 and 326, Pliny Fisk, the Arabic Bible translators and Asaad es Shidiak: Jessup's memoir, vol. 1 | filled | `jessup_fifty-three-years-in-syria-v1_1910.txt` (1910); 152,788 words; eng | arab-evangelical-churches, tradition |
| era 9 row 325, Butrus el Bistany and Nasif el Yazigy: Jessup's memoir, vol. 2 | filled | `jessup_fifty-three-years-in-syria-v2_1910.txt` (1910); 159,805 words; eng | arab-evangelical-churches, tradition |
| era 9 row 326, Asaad es Shidiak: a Memoir | filled | `shidiak-memoir_memoir-of-asaad-esh-shidiak_1834.txt` (1834); 22,343 words; eng | arab-evangelical-churches, context |
| era 9 rows 298 and 299, Nerses Varzhapetian and Grigor Odian: an Armenian patriarch's account of his church | held already | `ormanian_church-of-armenia_gregory1912.txt` | — |
| era 9 row 193, Abraham Kuyper: Calvinism, the Stone Lectures | not taken | — | Date check done: three English scans and two Dutch ones print no year and have no copyright notice or dated preface. On the hand-fetch list. |
| era 9 row 204, Hudson Taylor: A Retrospect | not taken | — | Date check done: no scan has a dated title page, copyright notice or dated preface. On the hand-fetch list. |
| era 9 row 210, Charles Lwanga: Walsh on the Uganda martyrs | not taken | — | Date check done: no year, notice or dated preface; the catalogue says "[between 1920 and 1929?]". Klein (1897) was taken in its place. |
| era 9 row 191, Catherine Booth: Female Ministry (1859) | not found before 1931 | — | A reprint of 1975 only. |
| era 9 row 181, John Nelson Darby: the Letters, the Collected Writings, a Life | not found | — | Reprints of 1964 and 1974 only. Three books of his own and Neatby's history were taken. |
| era 9 row 197, Ambrose of Optina: his letters and an early Life | not found | — | About thirty queries over two batches. The Optina history of 1902 tells of him. On the hand-fetch list. |
| era 9 row 207, Kiai Sadrach: Dutch mission reports beyond Adriaanse and Coolsma | not fetched | — | dbnl.org disallows automated clients. On the hand-fetch list. |
| era 9 row 212, Nehemiah Tile | not found | — | Not named in ten printed works searched. Du Plessis (1911) has one sentence on an ex-Wesleyan "Nehemiah" in Tembuland. On the hand-fetch list. |
| era 9 row 185, Hong Xiuquan: Hamberg, The Visions of Hung-Siu-tshuen (1854) | not found | — | Meadows (1856) and Brine (1862) discuss and extract it. |
| era 9 rows 186 and 187, Os Sertoes: a printing of 1902 to 1911 other than the 1905 one | not found | — | The other items on the host are modern editions or the same Brasiliana file. |
| era 9 row 186, Antonio Conselheiro: his own words | not found | — | — |
| era 9 row 281, Apolinario de la Cruz: Mas, Informe (1843) | located, not vendored | — | It tells of him, but the title page is wanting, the page images cannot be read and the OCR is badly garbled. Another scan is CC BY-NC-ND. |
| era 9 row 288, Philiphe Binh: his own book | not found before 1931 | — | A modern printing only. Louvet, Launay and Shortland do not tell of him. |
| era 9 row 291, Joseph Dolci: the acts of the Maronite synod of 1818 | not found | — | — |
| era 9 row 292, Elias Hoyek | not found | — | An Arabic history of the Maronites (al-Dibs, 1905) has OCR that cannot be read. |
| era 9 row 298, Nerses Varzhapetian: the National Assembly's records and his reports | not found | — | — |
| era 9 row 301, Konstantinos Oikonomos: his own writing | located, not vendored | — | Peri ton O' hermeneuton, vol. 1: the title-page year cannot be read. Pharmakidis's pamphlet against him was taken. |
| era 9 row 302, Antim I: the acts of the council of 1872 | not found | — | The firman of 1870 is held in German (Scheffler, 1909). |
| era 9 row 305, Iakov Netsvetov | not found before 1931 | — | His journals are in modern editions only. |
| era 9 row 311, Liang Fa: his tract | not found | — | — |
| era 9 row 312, Ta'unga: his own narrative | not found before 1931 | — | Gill (1855) quotes short reports of his. |
| era 9 row 321, Ntsikana: Bokwe's Ntsikana | not found | — | — |
| era 9 rows 293 and 295, Macarius of Optina and Theophan the Recluse: their letters | not found | — | On the hand-fetch list. |
| era 9 row 280, the Iglesia Filipina Independiente: Doctrina y Reglas Constitucionales (1904), Oficio Divino (1906) | not found | — | — |

**Cautions for profile writers (era 9, batch 2a)**

- **Not the person's own words.** Row 226 (Herman): a Valaam monastery compilation of 1894; his own letters
  are in its Appendix I. Rows 293 and 197 (Macarius and Ambrose of Optina): the monastery's history of 1902
  tells of them; their letters are not held. Row 296 (Makary Glukharev): materials for a biography, by another.
  Row 290 (Massaad): Churchill does not name him. Row 299 (Odian): Lynch prints the National Constitution in
  English in an appendix and does not name him. Row 303 (Thomas Jones): one entry in a dictionary of Welsh
  ministers. Row 304 (Clark): his wife's book, and one paper of his own in the Assam jubilee volume. Rows
  306-310 (the Ethiopian rulers and Salama III): two captives' accounts, a consul's book and the royal
  chronicle in French. Rows 263-266 (the Taiping leaders and Roberts): three outside accounts. Row 282
  (Niijima): two Lives. Row 320 (Mwanga): told inside a missionary's Life. Row 322 (Moshoeshoe): told by
  Casalis. Rows 246 and 247 (Sharpe; Smith of Demerara): Bleby reports Sharpe's words to him; the Demerara
  volume is the court martial record, with the prisoner's defence and his letters in the appendix.
- **Names as the files spell them.** Row 311: Milne (1820) tells of the baptism of 'Leang-kung-fah' in 1816 and
  does not say he is Liang Fa; Morrison's Memoirs print 'Leang-Afa'. Row 318: Stock prints 'Balikudembe
  Mukasa'. Rows 210 and 318: Klein prints 'Charles Louanga' and 'Joseph Mkasa'. Row 312: Gill prints
  'Taunga', in two short quoted reports only. Row 213: the African Methodist Episcopal encyclopaedia has no
  entry headed Mokone; he is told of in its entry 'Africa, South'. Row 302: Scheffler prints 'Anthimos'. Ellis's
  Martyr Church often reads a capital R as E ('Eanavalona').
- **Translation only.** The Chronicle of Menelik II is a French translation from Amharic. Joel Bulu's
  autobiography was 'translated by a missionary', who is not named. The firman of 1870 is in Scheffler's German.
  Berthe's Garcia Moreno is from the French. Darby's Studies on Daniel is from the French, revised by him. My
  Life in Christ is from the Russian, of which vol. 1 is also held. Casalis is held in French and in English.
- **Author not named on the title page.** The Pharmakidis pamphlet and Darby's Dialogues (the host record
  names each); Wylie's Memorials; the Memoir of Asaad Esh Shidiak (the host names Isaac Bird); Mackay ('by his
  sister'); the Valaam book; the Optina history ('E. V.'); the materials on Makary ('D. D. Fil-nova'); Lindley
  ('Lin-Le'); Dom Vital ('pelo mesmo Bispo'); the collection of concordats (its foreword is signed Angelo
  Mercati). The title pages of the Documentos interesantes and of Macedo Costa cannot be read
  in the OCR; their titles are from the catalogue record.
- **Later editions and printings.** Bleby (third edition, 1868); Joel Bulu (second, 1884); Darby's Studies
  (third, 1864) and Dialogues (second, 1863); Theophan's Bogougodnaia zhizn (second, 1899); Mackay (tenth
  thousand, 1891); Ellis's Martyr Church (third thousand, 1870); Aggressive Christianity (the American printing of 1883); Klein (a 'nouvelle edition', 1897).
- **Part of a larger work.** Vol. 1 only: Kireevsky; John of Kronstadt in Russian. Vol. 2 only: Lynch, Louvet,
  Launay, Morrison's Memoirs. Lindley's vol. 2 joins vol. 1 from batch 1. Blair and Robertson is vol. 52. The
  Chronicle of Menelik II is tome I only: the host file also holds tome II (1932), which was cut away. Jessup
  and Garcia Moreno are complete in two volumes each.
- **Mixed voices.** Darby's Dialogues is bound with 'Dr. Colenso and the Pentateuch'. The Assam jubilee volume
  and the African Methodist Episcopal encyclopaedia are by many hands. The Codigo de la Reforma is the state's
  laws. In the collection of concordats the Haitian concordat of 1860 is no. CVIII, in Italian and French
  columns that the OCR interleaves; it names Fabre Geffrard.
- **Dates.** No year on the title page: Hardy, Uchimura, Jessup (both volumes), both Catherine Booth books,
  Stern, the Documentos interesantes and Macedo Costa; each header names the copyright notice
  or the dated preface used. Macedo Costa's book carries two prefixed letters of January 1887 against the
  catalogue's 1886. A Guerra de Canudos prints 1902 on its title page; the OCR misreads it as 1903.
- **Row 308, Boru Meda.** The Chronicle of Menelik II has a chapter on the assembly at 'Borou-Mieda'; its
  locus is in the shelf row. **Row 285:** the Codigo begins with 1856, so the Ley Juarez of 1855 is not in it.
  **Row 286:** the consecration decree was not found in Garcia Moreno's two volumes; Berthe tells of it.
- **OCR.** The Russian and Ukrainian files are fair, in the old spelling. The Greek of Pharmakidis is noisy.
  Launay is a microfiche scan with page fragments inside the edict passage. Milne reads the long s as f.

## Era 8 (1650-1815), batch 2 (2026-11-15): the British Isles and the Methodists, North America, Catholic Europe and the Jesuits

Thirty-seven files, 5,346,333 words. The wants are the era 8 rows of the Who scan's wanted list for Britain,
North America and Catholic Europe, Open-Gaps items 181 and 225, and the volumes batch 1 found and left. No new
search was run: the candidates are the era 8 handover's two unspent tables and its list of volumes found and not
vendored. The record is in `Build/Ministry/Operations/Audits/2026-11-15_library-era8-b2/` (`Search_Log.md`, with
the page-image reads, three judgement calls and the cautions for writers). Every file has a printed imprint of
1930 or earlier, read on its title page or on the scan's page image; Love's Samson Occom prints no year on its
title page and is dated by the copyright notice of 1899 on the verso. Rows in the tables above are not rewritten.

| want | state | file(s), with the imprint year | words | language | shelf |
|---|---|---|---:|---|---|
| Wanted row A135: Anne Dutton, her own account | filled, the printing of 1750 in three parts, with her letter on printing by a woman | `dutton-anne_brief-account-of-the-gracious-dealings-of-god_1750.txt` (1750) | 139,335 | eng | the-baptists, tradition |
| Wanted row A136: Gibbons, Memoirs of Isaac Watts | filled | `gibbons-thomas_memoirs-of-isaac-watts_1780.txt` (1780) | 126,632 | eng | english-old-dissent, tradition (the letters to Watts: context) |
| Wanted row A137: Orton, Memoirs of Doddridge | filled, in the Edinburgh reprint of 1825 with Russell's essay | `orton_memoirs-of-philip-doddridge_russell1825.txt` (1825) | 99,840 | eng | english-old-dissent, tradition (Russell's essay: context) |
| Wanted row A139: Roberts, Memoirs of Hannah More | filled in part, vol. 1 (to 1785), third edition; vols. 2-4 not taken | `roberts-william_memoirs-of-hannah-more-v1_3rd-ed1835.txt` (1835) | 137,635 | eng | restoration-georgian-church-of-england, context |
| Wanted row A140: the Life of Thomas Bray (1746) | filled, in Todd's second edition with the Associates' proceedings for 1807 | `todd-henry-john_publick-spirit-life-and-designs-of-thomas-bray_2nd-ed1808.txt` (1808) | 30,773 | eng | restoration-georgian-church-of-england, tradition |
| Wanted row A141: the Life of William Wilberforce by his sons | filled in part, vol. 1 (to 1792); the scan stops inside the appendix; vols. 2-5 not taken | `wilberforce-robert-and-samuel_life-of-william-wilberforce-v1_1838.txt` (1838) | 109,172 | eng | restoration-georgian-church-of-england, context |
| Wanted row A159: Robert Raikes | filled, a Life of 1877 that prints his letters of 1783 and 1785 as extracts | `gregory-alfred_robert-raikes-journalist-and-philanthropist_1877.txt` (1877) | 42,296 | eng | the-sunday-school-and-bible-institute-movement and restoration-georgian-church-of-england, context |
| Wanted row A133: Sarah Crosby and the Methodist women preachers | filled, Taft's two volumes in one file | `taft_biographical-sketches-of-holy-women-v1-v2_1825-1828.txt` (1825, 1828) | 228,227 | eng | the-methodist-revival, context |
| Wanted row A128: Samson Occom | filled in part: Love's history, with the opening of Occom's narrative of 1768 only | `love-william-deloss_samson-occom-and-the-christian-indians-of-new-england_1899.txt` (1899, by its copyright notice) | 147,651 | eng | the-evangelical-awakening-in-new-england, context (Occom's extract: tradition) |
| Wanted row A131: Nathan Cole | filled in part: the extract Walker printed | `walker-george-leon_some-aspects-of-the-religious-life-of-new-england_1897.txt` (1897) | 52,955 | eng | the-evangelical-awakening-in-new-england, context (Cole's extract: tradition) |
| Wanted row A132: Lemuel Haynes | filled, Cooley's Life with Haynes's sermons and letters | `cooley_sketches-of-the-life-and-character-of-lemuel-haynes_1837.txt` (1837) | 111,138 | eng | the-evangelical-awakening-in-new-england and the-black-church-in-america, context (Haynes's own pieces: tradition) |
| Wanted row A134: Samuel Davies, with the memoirs of him | filled, vol. 1 of the Philadelphia edition (vol. 3 of another edition is held) | `davies_sermons-on-important-subjects-v1_campbell1794.txt` (1794) | 224,732 | eng | the-evangelical-awakening-in-new-england, tradition (the memoirs: context) |
| Wanted row A138: Judith Sargent Murray | filled, The Gleaner in three volumes | `murray-judith-sargent_the-gleaner-v1_1798.txt`, `-v2_1798.txt`, `-v3_1798.txt` (1798) | 124,740; 117,586; 112,173 | eng | early-american-unitarians-universalists, tradition |
| Wanted row A157: James McGready | filled, with his narrative of the revival (1801) | `mcgready_posthumous-works_smith1837.txt` (1837) | 245,663 | eng | the-second-great-awakening-and-camp-meeting-worl, tradition |
| Wanted row A158: Thomas Campbell, Declaration and Address | filled, in the line-for-line reprint of 1908 | `campbell-thomas_declaration-and-address-centennial-edition_1908.txt` (1908) | 31,251 | eng | the-stone-campbell-restoration-movement, tradition |
| Wanted row A158: Richardson, Memoirs of Alexander Campbell, vol. 1 | held already | `richardson_memoirs-of-alexander-campbell-v1_1868.txt` | | | |
| Wanted row A146: Muratori, the Life by his nephew | filled | `soli-muratori_vita-del-proposto-lodovico-antonio-muratori-ita_napoli1758.txt` (1758) | 170,531 | ita | catholic-church-ancien-regime, tradition (the appendices: context) |
| Wanted row A146: Muratori on the Paraguay missions | filled in Italian (part 1) and in the English of 1759 | `muratori_il-cristianesimo-felice-nelle-missioni-del-paraguai-ita_1743.txt` (1743); `muratori_relation-of-the-missions-of-paraguay_1759.txt` (1759) | 104,940; 80,663 | ita; eng | society-of-jesus-1650-1814, context (Cattaneo's letters in the Italian: tradition) |
| Wanted row A147: Rancé, Marsollier's Life | filled, two volumes, with Rancé's Pensées in tome 2 | `marsollier_vie-de-dom-armand-jean-le-bouthillier-de-rance-t1-fra_1758.txt`, `-t2-fra_1758.txt` (1758) | 105,028; 126,574 | fra | catholic-church-ancien-regime, tradition |
| Wanted row A148: Fontaine, Mémoires | filled, two volumes | `fontaine-nicolas_memoires-pour-servir-a-l-histoire-de-port-royal-t1-fra_1738.txt`, `-t2-fra_1738.txt` (1738) | 174,150; 194,316 | fra | port-royal-jansenism, tradition (the editors' pieces in tome 1: context) |
| Wanted row A148: du Fossé, Mémoires | filled | `du-fosse_memoires-pour-servir-a-l-histoire-de-port-royal-fra_1739.txt` (1739) | 140,822 | fra | port-royal-jansenism, tradition (the editors' Life: context) |
| Open-Gaps 225: Quesnel, Réflexions morales | filled in part, tome 1 (Matthew and Mark); the later tomes not located | `quesnel_nouveau-testament-avec-des-reflexions-morales-t1-fra_1693.txt` (1693) | 267,423 | fra | port-royal-jansenism, tradition; catholic-church-ancien-regime, context, needs-ruling |
| Open-Gaps 181: Dobrizhoffer, in English | filled, three volumes | `dobrizhoffer_account-of-the-abipones-v1_1822.txt`, `-v2_1822.txt`, `-v3_1822.txt` (1822) | 102,833; 100,086; 91,380 | eng | society-of-jesus-1650-1814, tradition |
| Open-Gaps 181: Dobrizhoffer, in Latin | filled in part, pars I; parts 2 and 3 not located | `dobrizhoffer_historia-de-abiponibus-pars1-lat_1784.txt` (1784) | 125,048 | lat | society-of-jesus-1650-1814, tradition |
| Wanted row A123: Vieira's Sermões | filled in part, three of the parts | `vieira_sermoens-parte3-por_1683.txt` (1683); `vieira_sermoens-parte5-por_1689.txt` (1689); `vieira_sermoens-parte12-por_1699.txt` (1699) | 194,892; 200,485; 153,744 | por | colonial-latin-american-devotional-catholicism and society-of-jesus-1650-1814, tradition |
| Batch 1's list: Pascoe, vol. 2 | filled | `pascoe_two-hundred-years-of-the-spg-v2_1901.txt` (1901) | 522,673 | eng | victorian-church-of-england and restoration-georgian-church-of-england, context |
| Batch 1's list: Launay, tome 3 | filled | `launay_histoire-generale-de-la-societe-des-missions-etrangeres-t3-fra_1894.txt` (1894) | 224,891 | fra | chinese-catholicism-1650-1906, context |
| Batch 1's list: the Continuatio of the Historia cultus Sinensium | filled | `historia-cultus-sinensium_continuatio-lat_1700.txt` (1700) | 34,768 | lat | chinese-catholicism-1650-1906, tradition, needs-ruling |
| Batch 2 (ME-7): Parry, Six Months in a Syrian Monastery | filled, the Google scan | `parry_six-months-in-a-syrian-monastery_1895.txt` (1895) | 149,287 | eng | the-sayfo-and-the-syriac-diaspora, context, needs-ruling |
| Batch 1's list: Valentijn, deel 2 | not taken | no church section was found in it; deel 3, held, has Amboina's church | | | |
| Batch 1's list: Code noir, the collection of 1743 | not taken | the acts that touch the church are in the held collection of 1767 | | | |
| Batch 1's list: Gobat, New York 1850 | not taken | a later printing of the held London print of 1834 | | | |
| Not found by the first era 8 search | not found | Hindmarsh (1861); Ann Griffiths in Welsh; Kirk's Biographies (1909); Davenport's Confession; Herman of Alaska; the Methodist gaps (Wesley's Letters and later Sermons, Charles Wesley's Journal vol. 2, Whitefield's later Journals, Fletcher's Checks, the Arminian Magazine) | | | |

## Era 9 (1815-1906), the located volumes (2026-11-16): the follow-on to batch 2b

Twenty-seven files, 4,092,114 words: the volumes batch 2b located and did not take, with the items it named
without an identifier. The record is in `Build/Ministry/Operations/Audits/2026-11-16_library-era9-located/`
(`Search_Log.md`, with the page-image reads, the corrections to the list, four calls and the cautions for
writers). Every file has a printed imprint of 1930 or earlier, read on its title page or on the scan's page
image. Rows in the tables above are not rewritten.

| want | state | file(s), with the imprint year | words | language | shelf |
|---|---|---|---:|---|---|
| era 9 row 257, Henry Drummond: Dialogues on Prophecy, vols. 2 and 3 | filled; the work is now held whole | `dialogues-on-prophecy_v2_1828.txt` (1828); `dialogues-on-prophecy_v3_1829.txt` (1829) | 98,344; 139,301 | eng | catholic-apostolic-church-irvingites, antecedent |
| era 9 row 257: the Morning Watch | filled in part, vols. I (1829) and III (1831) | `morning-watch_v1-1829_1830.txt` (1830); `morning-watch_v3_1831.txt` (1831) | 389,469; 268,314 | eng | catholic-apostolic-church-irvingites, antecedent |
| era 9 row 257, Henry Drummond: his speeches and pamphlets, vol. 2 | filled; the work is now held whole | `drummond-henry_speeches-in-parliament-v2_lovaine1860.txt` (1860) | 159,032 | eng | catholic-apostolic-church-irvingites, tradition |
| era 9 row 272, Samuel Wilberforce: the Life, vols. 2 and 3 | filled; the work is now held whole | `wilberforce-reginald_life-of-samuel-wilberforce-v2_1881.txt` (1881); `-v3_1882.txt` (1882) | 165,419; 178,217 | eng | victorian-church-of-england, context |
| era 9 row 271, Lord Shaftesbury: the Life, vols. 2 and 3 | filled; the work is now held whole | `hodder_life-and-work-of-seventh-earl-of-shaftesbury-v2_1887.txt` (1887); `-v3_1886.txt` (1886) | 191,569; 182,948 | eng | victorian-church-of-england, context |
| era 9 row 273, Frederick Denison Maurice: the Life, vol. 2 | filled; the work is now held whole | `maurice-f_life-of-frederick-denison-maurice-v2_1884.txt` (1884) | 293,220 | eng | victorian-church-of-england, context |
| era 9 row 278, Nicholas Wiseman: the Life, vol. 2 | filled; the work is now held whole | `ward-wilfrid_life-and-times-of-cardinal-wiseman-v2_1897.txt` (1897) | 232,475 | eng | catholic-church-long-nineteenth-century, context |
| era 9 row 261, Ralph Waldo Emerson: the Memoir, vol. 2 | filled, in the eighth edition (vol. 1 is the printing of 1887) | `cabot_memoir-of-ralph-waldo-emerson-v2_8th-ed1895.txt` (1895) | 114,536 | eng | american-unitarianism-universalism-consolidations, context |
| era 9 row 267, Richard Hurrell Froude: his Remains, the other three volumes | filled; the work is now held whole | `froude_remains-pt1-v2_1838.txt` (1838); `froude_remains-pt2-v1_1839.txt` (1839); `froude_remains-pt2-v2_1839.txt` (1839) | 108,907; 129,136; 198,507 | eng | the-oxford-movement-and-anglo-catholic-revival, tradition |
| era 9 row 274, John William Colenso: The Pentateuch, a further part | filled, part III (the list said part 2; part II was not found) | `colenso_pentateuch-and-book-of-joshua-pt3_1863.txt` (1863) | 129,798 | eng | victorian-church-of-england, tradition |
| era 9 row 274, John William Colenso: a Life | filled in part, vol. 1 of 2 | `cox-george-w_life-of-john-william-colenso-v1_1888.txt` (1888) | 257,341 | eng | victorian-church-of-england and southern-african-mission-churches, context |
| The Student Volunteer Movement: Mott's history and Wilder's pledge pamphlet | filled | `mott_history-of-the-student-volunteer-movement_1892.txt` (1892); `wilder_pledge-of-the-student-volunteer-movement_1890.txt` (1890) | 7,371; 3,866 | eng | the-student-volunteer-movement-and-edinburgh-191, tradition |
| era 9 row 323, J. Taylor Hamilton: his history of the Moravians in the United States | filled, in the American Church History volume with two Reformed histories | `corwin-dubbs-hamilton_american-church-history-v8-reformed-and-moravian_1895.txt` (1895) | 160,235 | eng | moravian-church-after-1815, tradition (Hamilton's part only) |
| era 9 row 277, Bernadette Soubirous: Lasserre in Sisk's English | filled, a second English version | `lasserre_our-lady-of-lourdes_sisk1872.txt` (1872) | 117,513 | eng | catholic-church-long-nineteenth-century, context |
| era 9 row 254, Robert Roberts: The Trial, and his debate with Bradlaugh | filled | `roberts-robert_the-trial_1908.txt` (1908); `roberts-bradlaugh_is-the-bible-divine-six-nights-discussion_1876.txt` (1876) | 134,261; 138,725 | eng | christadelphians, tradition |
| era 9 row 260, J. G. Bellett: two more of his books | filled; the Evangelists scan holds John only | `bellett_minor-prophets_1870.txt` (1870); `bellett_evangelists-gospel-by-st-john_7th-ed1886.txt` (1886) | 25,691; 57,272 | eng | plymouth-brethren-and-dispensational-formation, tradition |
| era 9 row 252, Eliza R. Snow: her Life of Lorenzo Snow | filled | `snow_biography-and-family-record-of-lorenzo-snow_1884.txt` (1884) | 206,667 | eng | latter-day-saints-lds, tradition |
| The Pacific Garden Mission's annual reports | filled in part: the report for the year ended September 1908; the statement of 1916 prints no year and is held for Mark; the report of 1895 not found | `pacific-garden-mission_thirty-first-annual-report_1908.txt` (1908) | 3,980 | eng | the-rescue-mission-movement, tradition |
| In His Steps in printings of 1899; Newton's Thoughts on the Apocalypse in the printing of 1904 | not taken | later printings of texts already held | | | |

## Era 10, batch 2b, the periodicals (2026-11-16): the follow-on to batch 2

Forty-five files, 4,325,430 words: the numbers of The Christian East and the volumes of The International
Review of Missions that batch 2 found and did not take. The record is in
`Build/Ministry/Operations/Audits/2026-11-16_library-era10-b2b-periodicals/` (`Search_Log.md`, with the
page-image reads, seven calls and the cautions for writers). Every file has a printed date of 1930 or earlier,
on its masthead, cover or title leaf. Rows in the tables above are not rewritten.

| want | state | file(s) | words | language | shelf |
|---|---|---|---:|---|---|
| The Christian East, the numbers to 1930 not yet held | filled but for one: 31 numbers. With the twelve held, every number of vols. I-X is held and vol. XI lacks no. 4 | `christian-east_v<vol>-no<no>-<month or season>-<year>.txt`: I.1, I.2, I.4 (1920); II.1, II.3, II.4 (1921); III.1, III.4 (1922); V.1-4 (1924); VI.1-3 (1925), VI.4 (January 1926); VII.1-4 (1926); VIII.1-3 (1927); IX.1-4 (1928); X.2-4 (1929); XI.3 (1930) | 761,254 in all | eng; some French, Latin and Greek | the-anglican-communion-twentieth-century, tradition (each number whole); 39 rows for single documents on the Greek, Russian, émigré, Balkan and Syriac entries, and one on the ecumenical movement |
| The Christian East, vol. XI, no. 4 | not taken, held for Mark: it prints "Winter, 1930-31" and cites a letter of March 1931 | | | | |
| The International Review of Missions, 1914-1920 | filled: seven volumes | `international-review-of-missions_v3_1914.txt` to `_v9_1920.txt` | 1,757,789 | eng | the-student-volunteer-movement-and-edinburgh-191, tradition; rows for the survey's note on Garrick Braid (1917), Willis on the Uganda church (1918), the Mar Thoma statement and the China plan of union (1920) |
| The International Review of Missions, 1921, 1924-1927, 1929, 1930 | filled: seven volumes. With the three held, every volume from 1914 to 1930 is held | `international-review-of-missions_v10_1921.txt`, `_v13_1924.txt` to `_v16_1927.txt`, `_v18_1929.txt`, `_v19_1930.txt` | 1,806,387 | eng | the-ecumenical-movement-and-the-wcc, tradition; rows for the National Christian Council of China (1924), Speer on Montevideo (1925), Loram on the separatist churches (1926), Kriele on Nias (1927), Braga, the Bishop of Dornakal and Kozaki (1929) |
| Proceedings of the Church Missionary Society, 1910-1921 | not taken, and ruled out by Mark on 2026-11-16: the microfilm they were scanned from carries "© MM 1967, reproduction of this film prohibited" | twelve items located, `per_proceedings-church-missionary-soc-for-africa-a_<year>` | | | |

## Batch 3 fill (2026-11-17): the Pachomius gaps and the Xi'an stele

Five files, from Mark's ruling "fill the Pachomius gaps, keep him in the batch". The record is in
`Build/Ministry/Operations/Audits/2026-11-17_batch-3/Library_Fill.md` (hosts, title pages read, rights, OCR state,
line locations, commands). Every file has a printed imprint of 1930 or earlier, read on its title page or on the
scan's page image. Rows in the tables above are not rewritten.

| want | state | file(s), with the imprint year | words | language | shelf |
|---|---|---|---:|---|---|
| Amélineau, Histoire de saint Pakhôme (Annales du Musée Guimet 17) | filled; the French is readable, the Coptic and Arabic OCR is garbage | `amelineau_histoire-de-saint-pakhome-annales-guimet-17_leroux1889.txt` (1889) | 334,539 | fra (Coptic and Arabic unreadable) | desert-monasticism, tradition (the three Lives in French) and context (his introduction) |
| The Latin Life of Pachomius, Acta Sanctorum May III | filled, but it is Daniel Cardon's Latin of the Greek Life, not Dionysius Exiguus's | `acta-sanctorum_maii-tomus-3-lat-grc_palme1866.txt` (1866) | 909,102 | lat-grc | desert-monasticism, tradition (Life, Paralipomena) and context (the Bollandists' commentary) |
| Dionysius Exiguus's Latin Life of Pachomius | located, not taken: Rosweyde's Vitae Patrum 1628 (`VitaePatrumRosweyde1628`, OCR line 19999) prints it, with the long s read as f; Migne PL 73 not found. Held for Mark | | | | |
| Jerome's Latin Rule of Pachomius, Migne PL 23 | filled in part: part I only (the Rule and Jerome's preface); part II of the same scan prints no year and is cut off | `jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt` (1883) | 356,867 | lat | desert-monasticism, tradition (the Rule) and context (Jerome's preface) |
| Legge, The Nestorian Monument of Hsî-an Fû (Alopen) | filled; the English is good, the Chinese characters are not in the OCR | `legge_nestorian-monument-of-hsi-an-fu_trubner1888.txt` (1888) | 21,946 | eng | the-church-of-the-east-on-the-silk-road, tradition (the stele in Legge's English) and context (his lecture) |
| Ladeuze, Étude sur le cénobitisme pakhomien (optional) | filled; a Google scan, the Google notice removed at intake | `ladeuze_etude-sur-le-cenobitisme-pakhomien-fra_1898.txt` (1898) | 167,199 | fra | desert-monasticism, context |

## Eras 7 to 9 sweep, batch 1 (2026-12-04): the Separatists and early New England

Forty-nine files, 7,213,951 words, for candidates S-01 (the English Separatists and the Pilgrims) and S-09 (the Congregational churches of New England after 1650) and the era 7 North America stories and people of the sweep's merged record. Mark's charter: "load sorces into the library, we are completing for both church in conversation and church family tree build the library entries like the current library is populated." The record of the search, the hosts reached and what the two Opus reviews found is in `Build/Ministry/Operations/Audits/2026-12-04_library-eras7-9-batch1/Search_Log.md`. Every file has a printed or recorded date of 1922 or earlier, and no file carries later printed material. The Google preambles named below were stripped; host banners and stamps were left in place, as each header says: the archive.org banners dated 2007 to 2025 in Burrage, Cheever, Dexter, Eekhof 1920, Marie 1681, Sewall, Walker and Young, and a library stamp "JAN 1 1979" in White (INTAKE.md allows either). The follow-up below added five files. None of these candidates is on the tree yet: where an entry covers the date of writing the staging row is `needs-ruling`; where none does, the text is held with no shelf.

**Mark's rules for this batch, as carried out.** An open source in any language is a primary source: the Dutch, Latin, French, Spanish, Timucua, Huron and Massachusett texts below are held beside any English. A work dated before 1930 comes in on its date; the date is read from the title page or, where the scan has no legible title leaf, taken from the host record and said so in the header.

### S-01: the Separatist line (shelf: `puritanism` for the English writings, `dutch-further-reformation-and-refuge-culture` for the Dutch side; all `needs-ruling`)

| want | state | file(s) | language | note |
|---|---|---|---|---|
| Bradford, History of Plymouth Plantation, vols. 1 and 2 | filled (Ford's edition, 1912) | `bradford-william_history-of-plymouth-plantation-v1_ford1912.txt`; `-v2_ford1912.txt` | eng | Vol. 1 to 1626 with the Mayflower Compact; vol. 2 1627-1646 with the passenger list. Primary |
| Robinson, Works, vols. 1-3 | filled (Ashton, 1851) | `robinson-john_works-v1_ashton1851.txt` to `-v3` | eng | Vol. 1 holds the Defence of the Synod of Dort, vol. 2 the Justification of Separation, vol. 3 the Apology. Primary |
| Winslow, Hypocrisie Unmasked | filled (reprint of 1646, 1916) | `winslow-edward_hypocrisie-unmasked_chapin1916.txt` | eng | Long-s OCR, second witness |
| Browne, Treatise of Reformation without Tarying for Anie | filled (Crippen's edition, 1903; Google preamble removed, 55 lines) | `browne-robert_treatise-of-reformation-without-tarying-for-anie_crippen1903.txt` | eng | Not a facsimile of the 1582 print |
| Barrow, Ainsworth, Johnson in the original prints | filled | `barrow-henry_discoverie-of-the-false-church_1590.txt`; `ainsworth-henry_true-confession-of-the-faith-1596_with-broughton-epistle.txt`; `johnson-francis_christian-plea-three-treatises_1617.txt` | eng | Early English Books scans. Barrow's and Johnson's title pages are unreadable (year from the host record); Ainsworth's confession has Broughton's Epistle bound in. Second witnesses |
| Burrage, The Early English Dissenters, vols. 1-2 | filled (1912) | `burrage_early-english-dissenters-v1_1912.txt`; `-v2_1912.txt` | eng | Vol. 2 prints Barrowist, Jacob, Smyth and Helwys documents, some Latin and Dutch |
| Dexter, The England and Holland of the Pilgrims | filled (1905) | `dexter_england-and-holland-of-the-pilgrims_1905.txt` | eng | Prints the Leyden request and reply of 1609, the Walaeus certificate, the Kist footnote |
| Sumner, Young, Cheever (Mourt's Relation), Morton | filled | `sumner_memoirs-of-the-pilgrims-at-leyden_1845.txt` (Google preamble removed, 47 lines); `young-alexander_chronicles-of-the-pilgrim-fathers-1602-1625_1841.txt`; `cheever_journal-of-the-pilgrims-at-plymouth-mourts-relation_2nd-ed1849.txt`; `morton_new-englands-memoriall_club-of-odd-volumes1903.txt` | eng | Morton is a facsimile of 1669 in poor OCR |
| **Dutch: Orlers, Beschrijvinge der stad Leyden (1614)** | filled | `orlers_beschrijvinge-der-stad-leyden-nld_1614.txt` | nld | The Gothic body is unreadable in the OCR; no passage on an English congregation is found in the roman passages. Second witness; the page image or a clean scan is needed |
| **Dutch: Hoop Scheffer, De Brownisten te Amsterdam (1881)** | filled | `hoop-scheffer_de-brownisten-te-amsterdam-nld_1881.txt` | nld | Dutch article with Amsterdam documents (marriages of English people 1567-1617, Smyth's and Helwys's confessions in Latin). OCR good |
| Hoop Scheffer, History of the Free Churchmen (English, 1922) | filled | `hoop-scheffer_history-of-the-free-churchmen-brownists-pilgrim-fathers-and-baptists_griffis1922.txt` | eng | The English cross-check beside the Dutch |
| **Dutch and English: Eekhof, Three Unknown Documents (1920)** | filled | `eekhof_three-unknown-documents-concerning-the-pilgrim-fathers-in-holland_1920.txt` | eng-nld | Dutch notarial acts naming Robinson (1621), Robinson's widow (1643) and Bradford (1620), with English |
| **Dutch and English: Harris and Jones, The Pilgrim Press (1922)** | filled | `harris-jones_pilgrim-press-bibliographical-and-historical-memorial_1922.txt` | eng | Leyden record entries, most in Dutch with English |
| Leiden exhibition catalogue (1888) | filled, in the scan that holds it: the Year Book of the Holland Society of New-York, whole | `holland-society-of-new-york_year-book-1888-1889-with-leiden-exhibition-catalogue_1888-1889.txt` | eng-nld | Catalogue at host lines 6202-7433, Dutch with English, descriptions only |
| **Latin: Hoornbeeck, Summa controversiarum religionis** | filled (no title leaf in the scan; Google preamble removed, 46 lines) | `hoornbeeck_summa-controversiarum-religionis-lat_1658.txt` | lat | Book X on the Brownists, with the Robinson sentences; the year 1658 is the host record's. OCR poor, second witness |

### S-09: New England after 1650

| want | state | file(s) | note |
|---|---|---|---|
| Mather, Magnalia Christi Americana | filled, vols. 1 (Books I-III) and 2 (Books IV-VII, with the Cambridge Platform) | `mather-cotton_magnalia-christi-americana-v1_1855.txt`; `-v2_1853.txt` | Year of vol. 1 differs inside the scan (1855 on the title leaf, 1853 on the Book II and III leaves). Shelved `puritanism`, context |
| Sewall's Diary | filled, vol. 1 only (1673-1699) | `sewall-samuel_diary-v1-1674-1700_mhs1878.txt` | No entry covers New England 1673-1699: no shelf |
| The 1662 Propositions, the Boston Confession, the Saybrook Platform | filled, in Walker's compilation | `walker-williston_creeds-and-platforms-of-congregationalism_1893.txt` | The later chapters wait for S-09 |
| Deferred to batch 2 | Increase Mather, Stiles, Dwight, the disestablishment acts: not searched in this batch, so not "not found". Batch 2 (North America, eras 8 and 9) takes them; its row in `HANDOVER-eras7-9-sweep.md` names them | | |

### The era 7 North America stories and people

| want | state | file(s) | language | shelf |
|---|---|---|---|---|
| S-34, Anne Hutchinson | filled | `adams-charles-francis_antinomianism-in-the-colony-of-massachusetts-bay-1636-1638_prince-society1894.txt` | eng | `puritanism`, needs-ruling. Examination and trial; the Short Story of 1644 |
| S-39 and S-49, Michaelius, Megapolensis, Jogues | filled | `jameson_narratives-of-new-netherland-1609-1664_1909.txt`; Dutch beside it: `eekhof_hervormde-kerk-in-noord-amerika-1624-1664-v1-nld_1913.txt` | eng; nld | Dutch Reformed entry and the Jesuits, needs-ruling. Eekhof quotes Michaelius in Dutch excerpt; the whole letter is in his appendices, not in this scan. Megapolensis in Dutch came in by the follow-up |
| S-47, Virginia | filled | `whitaker-alexander_good-newes-from-virginia_1613.txt` (OCR poor); `hamor-ralph_true-discourse-of-the-present-estate-of-virginia_1615.txt`; `hening_statutes-at-large-of-virginia-v1_1809.txt` | eng | `the-english-reformation-and-elizabethan-settleme`, needs-ruling (added by the follow-up). Hening's volume 1 prints the acts from 1623-24; the act of 1619 is only described. The act of 1667 (S-54) is volume 2, deferred to batch 2. Strachey's Lawes came in by the follow-up |
| S-61, Roger Williams | filled | `williams-roger_bloudy-tenent-of-persecution_underhill1848.txt` | eng | `puritanism`, needs-ruling |
| S-64, John Eliot | filled | `day-breaking-of-the-gospel-with-the-indians-in-new-england_1647.txt`; `eliot-mayhew_tears-of-repentance_1653.txt`; **Massachusett:** `eliot-john_mamusse-wunneetupanatamwe-up-biblum-god-wam_1663.txt`; `eliot-john_indian-grammar-begun_1666.txt` | eng; wam; eng-wam | `puritanism`, needs-ruling. The Bible holds the Old Testament, Psalms and a catechism, no New Testament; its OCR is too noisy to quote |
| S-62, Marie de l'Incarnation | filled, a second witness | `marie-de-l-incarnation-quebec_lettres-fra_billaine1681.txt` | fra | `new-france-mission-born-christianity`. The first printing, beside the damaged Richaudeau volumes. Jamet's edition, vols. I-II, came in by the follow-up |
| S-83, Maryland | filled | `white-andrew_relatio-itineris-in-marylandiam-lat_dalrymple1874.txt` | lat (English beside) | `the-society-of-jesus`, needs-ruling |
| S-87, Florida and New Mexico | filled | `benavides_memorial-que-fray-juan-de-santander-spa_1630.txt` (Spanish original); `benavides_memorial-of-fray-alonso-de-benavides-1630_ayer1916.txt` (English); `pareja_confessionario-en-lengua-castellana-y-timuquana-spa-tjm_1613.txt` (Spanish and Timucua) | spa; eng; spa-tjm | `new-spain-and-andes-mission-born-christianity`, needs-ruling. The Timucua is unreadable in the OCR |
| New France, French and Huron originals | filled | `sagard-theodat_grand-voyage-du-pays-des-hurons-fra-wdt_tross1865.txt`; `sagard-theodat_grand-voyage-et-dictionaire-de-la-langue-huronne-fra-wdt_moreau1632.txt`; `sagard-theodat_histoire-du-canada-fra_sonnius1636.txt`; `lescarbot_histoire-de-la-nouvelle-france-fra_millot1611.txt`; `champlain_voyages-de-la-nouvelle-france-occidentale-fra_le-mur1632.txt` | fra; fra-wdt | `new-france-mission-born-christianity`. The 1865 reprint scan has no reprint title leaf (date from the host record); the 1632 Huron wordlists are poor OCR |

### Searched and not found, located and not taken

- **Not found:** Kist's article of 1848; Dutch consistory or classis records of the English church; the whole of Michaelius's letter in Dutch; any Wampanoag-side voice beyond Eliot's mission texts. The independent review's second search agreed on the first three. Both Michaelius letters were found later in Dutch: to Foreest (8 August 1628) in Versteeg 1904, by batch 2, and to Smoutius (11 August 1628) in the Kerkhistorisch Archief I of 1857, by the batch 2 follow-up (see batch 2, "Follow-up").
- **Logged "not found" by the batch, found by the independent review and vendored by the follow-up:** Megapolensis's Dutch tract (in Hartgers 1651); Strachey's Lawes Divine, Morall and Martiall (in Force's Tracts vol. III, 1844); Marie de l'Incarnation in the Jamet edition (vols. I-II, 1929-1930); a New England record of the Jesuit's visit of 1650, in the Acts of the Commissioners of the United Colonies (Plymouth Colony Records vols. IX-X, 1859), where the agent is "Gabriell Derwellets". The batch had searched Plymouth Colony Records vols. 1-2 under Druillet, Dreuillet and Dreulet. See "Follow-up" below.
- **Located, not taken:** the 1641 Orlers; Broes (1825); Kingsbury's Records of the Virginia Company; Greenwood's Answer (1590); Gookin; the Latin and German Benavides; Bayly and Shepard in Massachusett (for batch 2's Native communities). Added by the follow-up: George Johnson, A Discourse of some troubles in the banished English church at Amsterdam (1603, `bim_early-english-books-1475-1640_a-discourse-of-some-trou_johnson-george_1603`), for S-01; neither its OCR nor its last page image shows a microfilm notice, and it waits for a batch to read its title page and take it; the Ecclesiastical Records of the State of New York (Albany, 1901-16, `ecclesiasticalres01newy` and following volumes), which print the Amsterdam classis correspondence for S-39, left to batch 2's Dutch churches. Where each was looked for is in the search log.
- **Hosts for a person with a browser:** Delpher, Leiden University Digital Collections, MDZ and e-rara load but their searches are scripted; Gallica, Europeana, HathiTrust and DBNL refuse this client.
- **Held for Mark:** nothing; no upload carries a licence.

### What will need our own English

Every text above in Dutch (Orlers, Hoop Scheffer 1881, Eekhof 1913 and the Dutch of Eekhof 1920 and Harris), Latin (Hoornbeeck; White's Relatio, with an English beside it), French (Sagard x3, Lescarbot, Champlain, Marie 1681), Spanish (Benavides 1630, Pareja) and Massachusett and Timucua. Each of the poor-OCR files needs the page image or a clean scan before a quote is taken. An English text printed before 1931 is also given in modern English when quoted (INTAKE.md).

### Does batch 1 need a second session?

The core is done. A short follow-up fits one of the later batches: the Dutch regional hosts through a browser; Kist's volume; a clean Champlain. Deferred to batch 2 and named in its handover row: S-09's Increase Mather, Stiles, Dwight and the disestablishment acts, volume 2 of Hening (S-54), and the Native-community texts.

### Follow-up (2026-12-04): what the independent review found, brought in

Five files, 940,095 words (counted on the host text kept), brought in the way the batch's 49 were: header, registry entry, queue row and staging file. Each body was checked byte for byte against a second fresh download from the host.

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| S-62, Marie de l'Incarnation, Jamet's edition | `marie-de-l-incarnation-quebec_ecrits-spirituels-et-historiques-t1-fra_jamet1929.txt` | 1929 (title page MCMXXIX) | fra | `new-france-mission-born-christianity`, needs-ruling | The writings of Tours, with the Relation of 1633. OCR good |
| | `marie-de-l-incarnation-quebec_ecrits-spirituels-et-historiques-t2-fra_jamet1930.txt` | 1930 (title page MCMXXX; copyright December 1929; the host record says 1929) | fra | the same, provisional, as the 1681 Lettres | The retreats of 1634 and 1636 and the Relation of 1654, written at Quebec. Vols. III (1935) and IV (1939) are not open under the 1932 line and are not taken, though the host record dates them 1929 |
| S-39 and S-49, Megapolensis in Dutch | `hartgers_beschrijvinghe-van-virginia-nieuw-nederlandt-with-megapolensis-nld_1651.txt` | 1651 ("Anno 1651", read on the title-page image; the OCR loses the year) | nld | `dutch-further-reformation-and-refuge-culture`, needs-ruling | The whole volume, not the tract: the tract has no separate scan. The tract runs from host line 2457 to Megapolensis's signature at 2872 (the review's 2460-2622 is its first part). Black-letter OCR, poor: second witness |
| S-47, Strachey's Lawes | `force_tracts-and-other-papers-v3-with-strachey-lawes-divine-morall-and-martiall_1844.txt` | 1844 (title page; the host record says 1836) | eng | `the-english-reformation-and-elizabethan-settleme`, needs-ruling | The Early English Books scan the review named reads "Printed at London for Walter Burre. 1612." on its title-page image (the host record says 1611), but its last page is the microfilm maker's notice "Reproduced from the copy in the Henry E. Huntington Library. For reference only. Not for reproduction", so under INTAKE.md it is not taken. The 1612 text is taken from Force's reprint of 1844 instead (a Google scan, preamble of 41 lines stripped), not from `tractsotherpaper1844forc`, which is the photo-reprint of 1947. Lawes at host lines 1673-5132. OCR good |
| S-53, the Jesuit's embassy | `plymouth-colony_records-v9-v10-acts-of-the-commissioners-of-the-united-colonies_pulsifer1859.txt` | 1859 (both title pages) | eng | `new-france-mission-born-christianity` and `puritanism`, needs-ruling, context | The record of the Commissioners of the United Colonies, printed in the Plymouth series; it is not Plymouth's own court record. From p. 199 (host line 10712): d'Ailleboust "sent M' Gabriell Derwellets as his agent about October i650 to treat with the Massa- chusetts and Plym: Collonies", then the French agents' commissions at New Haven in September 1651 and the Commissioners' answer. The scan is the AMS Press photo-reprint of 1968: its added lines (31 lines in two places, with a library stamp) are stripped and named in the header |

**S-53, the Jesuit's own side.** The Library already holds Druillettes's own account of the embassy in `jesuit-relations_thwaites-v36-fra-eng_1896-1901.txt` (vol. 36, 1899): his Latin letter to John Winthrop (Doc. LXXVI, file lines 2947-3265), and the "Narré du Voyage faict pour la Miffion des Abnaquiois" (Doc. LXXVII, as the OCR reads it), the French from file line 3266 and Thwaites's English from 3650, with his going to Plymouth in December (French at 3925-3927, English at 3962-3964). The Commissioners' record above is the New England side of the same embassy.

**Shelf rows added (finding 7).** Whitaker 1613, Hamor 1615 and Hening vol. I now have `needs-ruling` rows on `the-english-reformation-and-elizabethan-settleme` (1530-1650), which covers the Church of England at their dates of writing (Hening's acts to 1650). The Smyth and Helwys documents have rows on `the-baptists` (1609-1815): Burrage vol. 2 and the Bijlagen of Hoop Scheffer 1881 as `tradition` (documents written within the window), Hoop Scheffer's History of 1922 as `context`. No row was added for Robinson vol. 1 on `the-remonstrants-and-dort`: under the batch 6 shelf rule a text goes on its own tradition's entry, and `context` is for a book written after an entry's window; Robinson's Defence (1624) is a Separatist's book within that window, already on `puritanism`. Whether a contemporary outside voice on Dort takes a row there is the tree's question, left open.

**Passed over (finding 6), with the reason.** The 1622 Mourt's Relation (`relationoriourna00daws`), Robinson's own early prints on the Early English Books host (1610, 1614, 1618, 1625), Laverdière's Champlain (1870, `uvresdechamplai00lavegoog`, `cihm_26833` to `26838`), the Gutenberg Champlain (`oeuvresdechampla17258gut`), Biggar's Works vols. 1-3 (1922-29) and Smyth's Works vol. 1 (1915, `worksofjohnsmyth0001smyt`) are logged as located, not taken. Each is a second or cleaner witness of a work the Library holds, not a gap; the follow-up kept to the four blocking items and the record. An Early English Books scan needs its last page image read for a microfilm notice before it is taken, as Strachey's showed; the follow-up read the last page images of batch 1's three (Barrow, Ainsworth, Johnson 1617) and found no notice. Biggar's vols. 4-6 (1932-36) are not open, whatever some host records say.

### Independent review (Opus, 2026-12-04)

A fresh Opus reviewer that took no part in the batch read all 49 headers, read the title page or imprint in 22 files, checked four bodies byte for byte against the host, grepped every body for years 1931-2029, checked the shelf rows against the census, and searched again on archive.org and the web. Its verdict: **pass with follow-ups.** The rights calls hold; every file is dated before 1931; the headers are careful and honest. The weak part was the "searched and not found" list: four of its eight items were open on archive.org.

| # | finding | kind | outcome |
|---|---|---|---|
| 1 | Jamet vols. 1 (1929) and 2 (1930) open, logged not found; vols. 3 (1935) and 4 (1939) not open, though the host record dates all four 1929 | blocking | Done: vols. I and II vendored; III and IV not taken |
| 2 | Megapolensis's tract in Hartgers 1651 open, logged not found | blocking | Done: whole volume vendored, poor OCR, second witness |
| 3 | Strachey's Lawes open as an Early English Books scan (host 1611, catalogues 1612); Force vol. 3 scan is a 1947 photo-reprint | blocking | Done another way: the title-page image reads 1612, but that scan carries a "Not for reproduction" microfilm notice, so the text came in from Force's 1844 print in a Google scan |
| 4 | The Acts of the Commissioners (Plymouth Colony Records vols. 9-10) record "Gabriell Derwellets", October 1650; JR 36 not cited for S-53 | blocking | Done: vendored with the AMS 1968 lines stripped; the record is named as the Commissioners', not Plymouth's court; JR 36 cited above with its file lines |
| 5 | Kist, Michaelius in Dutch and the consistory records agreed not found; Johnson's Discourse (1603) and the Ecclesiastical Records of New York worth adding | non-blocking | Done: recorded; the two leads logged as located, not taken |
| 6 | Original prints and cleaner witnesses passed over (Mourt 1622, Robinson's prints, Laverdière and Biggar's Champlain, Smyth vol. 1) | non-blocking | Logged as located, not taken, with the reason |
| 7 | Shelf: Whitaker, Hamor, Hening v1 on the English Reformation entry; the Smyth and Helwys documents on the Baptists; Robinson v1 on Dort | non-blocking | Done for the first two; the Dort row held, as the shelf rule does not support it |
| 8 | S-09's deferrals filed as "not found"; batch 2's row does not name them | non-blocking | Done: moved to a deferral to batch 2, with Hening vol. 2 (S-54), and named in the handover's batch 2 row |
| 9 | "No file carries later material" not exact: host banners and a library stamp remain | non-blocking | Done: the sentence reworded; the banners are left in place |
| 10 | Sagard 1865 printer line is host line 20629, not 20640; "Robinson (1621, 1643)" should say his widow for 1643 | non-blocking | Done: the Sagard header corrected (with its two other references to the table, also off by eleven); the summary row reworded |
| 11 | No invented claims found | — | None needed |

Rights sample (reviewer's table, condensed): Hening v1 1809, Hamor 1615 (host says 1860 reprint, flagged), Eekhof 1913 and 1920, Mather 1855/1853, Winslow 1916, Griffis 1922, Sumner 1845 and Browne 1903 (preambles stripped, Sumner byte-checked), Sagard 1865 (host record): all ok; the seventeenth-century prints are host-dated, as their headers say; White, Pareja and Winslow identical to the host. No file is dated 1931 or later, and no 1931 text is staged early.

## Eras 7 to 9 sweep, batch 2 (2026-12-04): North America, eras 8 and 9

120 files, 19,174,558 words (counted on the host text kept), for the North American candidates of the sweep's merged record: S-10 (the Presbyterians), S-11 (the Catholic Church in the United States), S-12 and S-30 (the Episcopal Church and Seabury), S-13 (the Catholic Church in Canada after 1650), S-22 (the German and Dutch churches), S-23 (the Native Christian communities), the stories S-35 (Salem), S-54 (Virginia, 1667), S-55 (the Pueblo Revolt) and S-56 (Alline), and what batch 1 left to it: S-09's Increase Mather, Stiles, Dwight and the disestablishment acts, Hening vol. II, and Bayly and Shepard in Massachusett. Each file came in the way the Library is populated: header, registry entry, queue row and, where an entry covers the date of writing, a staging row. Each body was checked byte for byte against a second fresh download from the host. The search, the hosts and the word count of every file are in `Build/Ministry/Operations/Audits/2026-12-04_library-eras7-9-batch2/Search_Log.md`. Every file has a printed or recorded date of 1930 or earlier; nothing dated 1931 is staged. None of these candidates is on the tree yet: where an entry covers the date of writing the staging row is `needs-ruling` (or `provisional` where an earlier volume of the same series already sits on that entry); where none does, the text is held with no shelf.

**Mark's rules, as carried out.** An open source in any language is a primary source: the French, Latin, Spanish, German, Dutch, Massachusett and Mohawk texts below are held beside any English. The date is read from the title page, or the page image where the OCR loses it; where neither shows it, the header says the host record gave it. Later matter was stripped and named in each header: Google preambles (Akins, Archaeologia Americana vol. 2, Documentos, Schlatter, Concilia Baltimori, Baltimore III's front notice, Force vol. IV, Woodward vol. II), bound-in later matter in Beardsley (214 lines before the half-title, 53 lines of loan slips after the end), a pasted newspaper clipping in La Tour, a binder's card in the Alline sermon. Host banners and library stamps were left in place, as each header says.

### S-09, S-35, S-54: New England after 1650, Salem, Virginia 1667

| want | file | date read | note |
|---|---|---|---|
| S-54, the act of 1667 | `hening_statutes-at-large-of-virginia-v2_1823.txt` | 1823 (title page: the New-York printing; the host record says 1809) | The act "declaring that baptisme of slaves doth not exempt them from bondage", September 1667, host lines 18190-18213. Shelf: the Church of England entry (`tradition`) and `the-black-church-in-america` (`antecedent`), both `needs-ruling`. The source is the owners' law; the enslaved appear only as its subject |
| S-35, S-09: Cotton Mather, Wonders of the Invisible World, with Increase Mather's Further Account and Cases of Conscience | `mather-cotton_wonders-of-the-invisible-world-with-increase-mather-further-account_smith1862.txt` | 1862 (title-page image) | Further Account from host line 7497, Cases of Conscience from 7520. No shelf |
| S-35: Increase Mather, Cases of Conscience (Boston 1693) | `mather-increase_cases-of-conscience-concerning-evil-spirits_1693.txt` | 1693 (title-page image, last digit clipped; host record 1693) | Early English Books scan; last page image and OCR show no notice. OCR poor: the 1862 text above is the reading copy |
| S-09: Increase Mather, Illustrious Providences (1684) | `mather-increase_remarkable-providences-essay-for-the-recording-of-illustrious-providences_offor1856.txt` | 1856 (title page) | Offor's introduction of 1855 kept (before the line). No shelf |
| S-09: Increase Mather, The Order of the Gospel (Boston 1700) | `mather-increase_order-of-the-gospel_1700.txt` | 1700 (title-page image) | No notice; OCR poor. No shelf |
| S-35: Burr, Narratives of the Witchcraft Cases | `burr_narratives-of-the-witchcraft-cases-1648-1706_1914.txt` | 1914 | Lawson (7578), Brattle (8464), Calef (14149), Hale (19823) and others, host lines in the header. No shelf |
| S-35: Woodward, Records of Salem Witchcraft, vols. I-II | `woodward_records-of-salem-witchcraft-v1_1864.txt`; `-v2_1864.txt` | 1864 | Vol. I is cut from a scan that binds both volumes; vol. II is from another scan. The court papers. No shelf |
| S-09: Stiles, Literary Diary, vols. 1-3 | `stiles-ezra_literary-diary-v1_dexter1901.txt` to `-v3` | 1901 | 1769 to 1795. No shelf |
| S-09: Dwight, Travels in New-England and New-York, vols. 1-4 | `dwight-timothy_travels-in-new-england-and-new-york-v1_1821.txt`, `-v2_1821`, `-v3_1822`, `-v4_1822` | 1821-1822 (title pages; vol. 4's year is faint in the image) | Vol. 4 holds the letters on the religion of New England (host line 16625 on). No shelf |
| S-09: the disestablishment acts | `thorpe_federal-and-state-constitutions-v1_1909.txt`; `-v3_1909.txt` | 1909 | Connecticut 1818, Art. VII "Of Religion" (vol. 1, host 36665-36700); Massachusetts 1780 Art. III and Amendment Art. XI of 1833 (vol. 3, host 40027-40050, 41645). No shelf |
| S-09: Meyer, Church and State in Massachusetts 1740-1833 | `meyer-jacob_church-and-state-in-massachusetts-1740-1833_1930.txt` | 1930 (title page, copyright line, preface 20 May 1930) | First printing. No shelf |

### S-10: the Presbyterian churches

| want | file | date read | note |
|---|---|---|---|
| Synod minutes, the Adopting Act, the schism of 1741 | `presbyterian-church-usa_records-1706-1788_1841.txt` | 1841 (the dated Advertisement; the title page shows no year) | Adopting Act 1729 at host 6469-6620; the Protestation of 1741 at 11139. No shelf |
| Hodge, Constitutional History, Parts I-II | `hodge_constitutional-history-of-the-presbyterian-church-pt1_1839.txt`; `-pt2_1840.txt` | 1839, 1840 | A partisan study. Two other scans were passed over for a library handling stamp against photocopying, a care label on brittle copies and not a rights notice, so no reason to pass them over; both parts are held from other scans all the same. No shelf |
| The Old and New School division, 1837 | `baird-samuel_collection-of-the-acts-deliverances-and-testimonies-presbyterian_1856.txt` | 1856 (first edition; the 1858 second was passed over) | The acts of 1837 at host 52204-53781. No shelf |
| Cumberland Presbyterians | `mcdonnold_history-of-the-cumberland-presbyterian-church_1888.txt` | 1888 | `the-second-great-awakening-and-camp-meeting-worl`, context, needs-ruling |
| Makemie's Narrative (1707) | `force_tracts-and-other-papers-v4-with-makemie-narrative-of-a-new-and-unusual-american-imprisonment_1846.txt` | 1846 (title page; copyright entry 1847) | Force's reprint with the 1707 title page, host 9290-12199. The scan the host dates 1707 is an incomplete later reprint, and `tractsotherpaper04forc` is a photo-reprint: neither taken. No shelf |

### S-11: the Catholic Church in the United States

| want | file | date read | shelf |
|---|---|---|---|
| Shea, History, vols. 1-4 | `shea_history-of-the-catholic-church-in-the-united-states-v1_1886.txt`, `-v2_1888`, `-v3_1890`, `-v4_1892` | copyright 1886 (vol. 1, a printing not before July 1892: it carries Corrigan's introduction of 14 July 1892, kept, before the line); 1888, 1890, 1892 | vol. 1 (to 1763) `catholic-church-ancien-regime`, context (its part from 1650 falls in the window; row added by the follow-up); vol. 2 (1763-1815) `catholic-church-ancien-regime`, context; vols. 3-4 `catholic-church-long-nineteenth-century`, context; all needs-ruling. Vol. 2 has no volume number on its title page |
| Guilday, Life and Times of John Carroll, vols. 1-2 | `guilday_life-and-times-of-john-carroll-v1_1922.txt`; `-v2_1922.txt` | 1922 | `catholic-church-ancien-regime`, context, needs-ruling. Prints Carroll's letters |
| The Baltimore councils (Latin) | `baltimore-provincial-councils_concilia-provincialia-1829-1849-lat_murphy1851.txt`; `baltimore-plenary-council-ii_acta-et-decreta-lat_murphy1868.txt`; `baltimore-plenary-council-iii_acta-et-decreta-lat_1886.txt` | 1851, 1868, 1886 | `catholic-church-long-nineteenth-century`, tradition, needs-ruling. The plenary councils carry their English pastoral letters |
| The letter on "Americanism", 1899 | `leo-xiii_great-encyclical-letters_benziger1903.txt` | 1903 | Testem benevolentiae in English at host 19428; Longinqua oceani (1895) at 13999. `catholic-church-long-nineteenth-century`, tradition, provisional |

### S-12 and S-30: the Episcopal Church

| want | file | date read | shelf |
|---|---|---|---|
| White, Memoirs (1820) | `white-william_memoirs-of-the-protestant-episcopal-church_1820.txt` | 1820 (copyright page; the title page's year is garbled) | `restoration-georgian-church-of-england`, context (published after the window), needs-ruling. Seabury at host 3015-3030, 4060-4110 |
| Beardsley, Seabury (1881) | `beardsley_life-and-correspondence-of-samuel-seabury_1881.txt` | 1881 | the same, context. The consecration at Aberdeen, 14 November 1784, host 6590-6600, 6748-6760; the Concordat 6808-6845. Batch 3, which merged first, holds the second edition of the same year (`beardsley_life-and-correspondence-of-samuel-seabury_2nd-ed1881.txt`); both are kept |
| Convention journals 1784-1814 | `episcopal-church-usa_journals-of-the-general-conventions-1784-1814_bioren1817.txt` | 1817 | the same, tradition, needs-ruling |
| SPG and colonial church papers | `perry_historical-collections-american-colonial-church-v1-virginia_1870.txt`, `-v2-pennsylvania_1871`, `-v3-massachusetts_1873`, `-v4-maryland_1878`, `-v5-delaware_1878` | 1870-1878 | the same, tradition, provisional (Humphreys's SPG history sits there). Vol. 1 has papers on the baptism of slaves at host 13070-13078, 15637-15640, 16905-16925 (for S-54). Vol. 2's number is taken from a sibling scan |

### S-13: the Catholic Church in Canada after 1650

| want | file | date read | shelf |
|---|---|---|---|
| Relations vols. 41-71 | `jesuit-relations_thwaites-v41-fra-eng_1896-1901.txt` to `-v71-` (31 files) | 1899 (vols. 41-58), 1900 (59-70), 1901 (71), from the copyright line or the imprint | `society-of-jesus-1650-1814`, tradition, provisional, as vols. 36-40. 1654 to 1791: Lower Canada, the Iroquois and Ottawa missions, the Illinois country and Louisiana. Vols. 72-73 (index) not taken |
| Saint-Vallier, Estat présent (1688), with the 1856 Quebec reprint | `saint-vallier_estat-present-de-l-eglise-et-de-la-colonie-francoise-fra_1688.txt`; `-fra_1856.txt` | 1688 (title page and privilege); 1856 | `catholic-church-ancien-regime`, tradition, provisional (beside the mandements vol. 1). The 1688 OCR reads the long s as f; the 1856 reprint is the clean witness |
| La Tour, Mémoires sur la vie de M. de Laval | `la-tour-bertrand_memoires-sur-la-vie-de-m-de-laval-fra_1761.txt` | 1761 | the same |
| Histoire de l'Hôtel-Dieu de Québec | `juchereau_histoire-de-l-hotel-dieu-de-quebec-fra_1751.txt` | 1751 (host record; the privilege registered 24 December 1751) | the same. The title page names no author; the dedication is signed by the nuns of the Hôtel-Dieu; the attribution is the host record's |
| Mandements of the bishops of Quebec, vols. 2-4 | `quebec-bishops_mandements-lettres-pastorales-et-circulaires-v2-fra_tetu-gagnon1888.txt`, `-v3-`, `-v4-` | 1888 | vol. 2 (1741-1804) ancien régime, provisional; vol. 3 (1806-1850) on both the ancien-régime entry (provisional) and the nineteenth-century entry (needs-ruling); vol. 4 (1850-1870) nineteenth century, needs-ruling |
| The Conquest and the Quebec Act | `shortt-doughty_documents-relating-to-the-constitutional-history-of-canada-1759-1791_1907.txt` | 1907 | `catholic-church-ancien-regime`, context, needs-ruling. The capitulations' articles on religion (host 1068, 1992), the Treaty of Paris (8608), the Quebec Act (33120-33145), French and English |
| The Acadians | `casgrain_un-pelerinage-au-pays-d-evangeline-fra_1887.txt`; `akins_selections-from-the-public-documents-of-nova-scotia_1869.txt` | 1887; 1869 | No shelf. The Toronto scan of Akins opens with a microfilm form of 1977 and was passed over for the Google scan |

### S-22: the German and Dutch churches

| want | file | date read | language | shelf |
|---|---|---|---|---|
| Hallesche Nachrichten, vols. 1-2 | `hallesche-nachrichten_nachrichten-von-den-vereinigten-deutschen-evangelisch-lutherischen-gemeinen-v1-deu_mann-schmucker1886.txt`; `-v2-deu_mann-schmucker1895.txt` | 1886; 1895 | deu | `german-pietism-spener-francke-halle`, tradition, needs-ruling (most reports fall after 1750) |
| The same in English | `hallesche-nachrichten_reports-of-the-united-german-evangelical-lutheran-congregations-v1_schaeffer1882.txt` | 1882 | eng (Schaeffer's translation) | the same |
| Pennsylvania Ministerium | `lutheran-ministerium-of-pennsylvania_documentary-history-1748-1821_1898.txt` | 1898 | eng (translated from the German protocols) | none |
| Coetus minutes | `german-reformed-coetus-of-pennsylvania_minutes-and-letters-1747-1792_1903.txt` | 1903 | eng | none |
| Schlatter | `schlatter-michael_getrouw-verhaal-van-den-waren-toestant-nld_1751.txt`; `harbaugh_life-of-rev-michael-schlatter_1857.txt` | 1751 (Amsterdam, title-page image); 1857 | nld; eng | none |
| Ecclesiastical Records of New York, vols. 1-6 | `new-york-state-historian_ecclesiastical-records-state-of-new-york-v1_1901.txt` to `-v6_1905.txt` | 1901-1905 | eng | vol. 1 `dutch-further-reformation-and-refuge-culture`, tradition, needs-ruling; vols. 2-6 none. Vol. 1 prints Michaelius's letter to Smoutius (11 August 1628) at host 4921 and Megapolensis's letters from 15760 |
| **S-39, Michaelius in Dutch** (batch 1's "not found") | `versteeg_manhattan-in-1628-michaelius-letter-nld-eng_1904.txt` | 1904 | nld, eng | `dutch-further-reformation-and-refuge-culture`, tradition, needs-ruling. The whole of Michaelius's letter of 8 August 1628 to Joannes Foreest in Dutch (host 1672-2268) and English (2280-2864). This is the Foreest letter, not the Smoutius letter of 11 August |

### S-23: the Native Christian communities

| want | file | date read | language | shelf |
|---|---|---|---|---|
| Bayly in Massachusett | `bayly-lewis_practice-of-piety-manitowompae-pomantamoonk-wam_eliot1685.txt` | 1685 (title-page image; the host record says 1665) | wam | none. OCR poor: a pointer to the page images |
| Shepard in Massachusett | `shepard-thomas_sincere-convert-sampwutteahae-quinnuppekompauaenin-wam_1689.txt` | 1689 (title-page image) | wam | none. OCR poor |
| Gookin, Doings and Sufferings of the Christian Indians (1677) | `american-antiquarian-society_archaeologia-americana-v2-with-gookin-doings-and-sufferings-of-the-christian-indians_1836.txt` | 1836 | eng | none. Gookin at host 60895-65738 |
| Gookin, Historical Collections (1674) | `massachusetts-historical-society_collections-ser1-v1-v2-with-gookin-historical-collections-of-the-indians_1806.txt` | 1806 (vol. I); 1810 (vol. II, bound with it) | eng | none. The praying towns at host 13076 |
| Mayhew, Indian Converts | `mayhew-experience_indian-converts_1727.txt` | 1727 | eng | none. The John Carter Brown copy; the other scan is a 1976 facsimile |
| William Apess (Pequot), own voice | `apess-william_son-of-the-forest_1829.txt`; `apess-william_experiences-of-five-christian-indians-of-the-pequod-tribe_1833.txt`; `apess-william_indian-nullification-marshpee_1835.txt`; `apess-william_eulogy-on-king-philip_1836.txt` | 1829, 1833, 1835, 1836 | eng | `nineteenth-century-methodism`, tradition, needs-ruling |
| Peter Jones (Kahkewaquonaby), own voice | `jones-peter_life-and-journals-of-kahkewaquonaby_1860.txt` | 1860 | eng | the same |
| Zeisberger's Diary, vols. 1-2 | `zeisberger_diary-v1_bliss1885.txt`; `-v2_bliss1885.txt` | 1885 | eng | `the-moravian-church-at-herrnhut`, tradition, provisional (as Loskiel) |
| Mohawk: St John's Gospel | `norton-john_gospel-according-to-saint-john-mohawk-moh_1818.txt` | 1818 (title pages; the host record says 1812) | moh | none. The American Bible Society printing; no translator printed |
| Mohawk: the Book of Common Prayer with Brant's Mark | `church-of-england_book-of-common-prayer-in-mohawk-and-english-moh-eng_brant1787.txt` | 1787 | moh, eng | none |
| Wheelock, Plain and Faithful Narrative | `wheelock-eleazar_plain-and-faithful-narrative-of-the-indian-charity-school_1763.txt` | 1763 | eng | `the-evangelical-awakening-in-new-england`, context, needs-ruling (the second review's note: S-23 is the more natural home) |

### S-55 and S-56: the Pueblo Revolt and Henry Alline

| want | file | date read | language | shelf |
|---|---|---|---|---|
| S-55, Vetancurt, Teatro Mexicano: the Chronica | `vetancurt_teatro-mexicano-chronica-de-la-provincia-del-santo-evangelio-spa_1697.txt` | 1697 (title-page image) | spa | `colonial-latin-american-devotional-catholicism`, tradition, needs-ruling. New Mexico at host 11780-12660, the rising of 1680 at 12109-12585. OCR poor. The Menologio is not in this volume; the 1870 reprint holds no New Mexico text |
| S-55, Documentos para la historia de México, 3a serie, t. 1 | `documentos-para-la-historia-de-mexico_serie3-t1-spa_1856.txt` | 1856 | spa | the same, tradition, needs-ruling. Zárate Salmerón's Relaciones (6376), Escalante's letter (12940) with the account of 1680 (13051) and Vargas's restoration (13470-14400) |
| S-55, Hackett, "The Revolt of the Pueblo Indians of New Mexico in 1680" | `hackett_revolt-of-the-pueblo-indians-of-new-mexico-in-1680_texas-quarterly1911.txt` | October 1911 | eng | the same, context, needs-ruling |
| S-56, Alline's own words | `alline-henry_life-and-journal_1806.txt`; `alline-henry_hymns-and-spiritual-songs_1797.txt`; `alline-henry_sermon-preached-at-port-midway_1783.txt` | 1806; 1797 (third edition, Dover); 1783 (host record; the year's last digit is smudged in the image) | eng | `the-baptists`, tradition, needs-ruling (Alline was a New Light preacher; many of his followers became Baptists). The journal's "13th or 14th day of April, 1776" at host 3007 and "whole boat-loads" at 3133. The sermon's title page reads "Port-Midway" |
| S-56, the answer to Two Mites | `scott-jonathan_brief-view-of-the-religious-tenets-two-mites_1784.txt` | 1784 (title-page image) | eng | none. A Congregational minister's answer, quoting Two Mites at length |
| S-56, Saunders | `saunders_history-of-the-baptists-of-the-maritime-provinces_1902.txt` | 1902 | eng | `the-baptists`, context, needs-ruling |

### Original-language sources: found, and searched and not found

- **Found and vendored:** French (Saint-Vallier 1688, La Tour 1761, the Hôtel-Dieu 1751, the mandements, Casgrain 1887, the Relations' originals, the French of Shortt and Doughty); Latin (the Baltimore councils, the Relations' Latin letters); Spanish (Vetancurt 1697, the Documentos of 1856); German (the Hallesche Nachrichten); Dutch (Schlatter 1751, Michaelius 1628 in Versteeg); Massachusett (Bayly 1685, Shepard 1689); Mohawk (St John 1818, the prayer book 1787). Added by the follow-up: Dutch (Michaelius to Smoutius 1628 in the Kerkhistorisch Archief 1857, Eekhof's Krol 1910); French (the Annales de la Propagation de la Foi, tomes I, IV and VII; Le Clercq 1691, both works; Dollier de Casson; the Ursulines de Québec); German (Muhlenberg's Selbstbiographie); Mohawk (St John 1804, the prayer book 1715, Claus's primer 1781, the hymns of 1829); Delaware (Zeisberger 1776); Cherokee (the constitution of 1828, syllabary OCR unusable).
- **Searched, not found open:** Sigüenza y Góngora's Mercurio volante (1693) in Spanish (only Leonard's edition of 1932, not open under the line); the Otermín autos in Spanish or English before the line in full (Hackett and Shelby, 1942, is not open; Hackett's articles of 1911-1917 report them, see the follow-up); Eekhof's De Hervormde Kerk in Noord-Amerika vol. 2; Alline's Two Mites (1781) on archive.org; Occom's Choice Collection of Hymns (1774). The Berichte der Leopoldinen-Stiftung, logged here at first, are located in Google Books full view and held for a browser (see the follow-up); Michaelius's letter to Smoutius in Dutch, logged here at first, was found by the follow-up.

### Searched and not found, located and not taken

- **Not found** (where looked is in the search log): Two Mites on archive.org (a full-view scan is on HathiTrust, record 100313019, which refuses this client: for a person with a browser); Eekhof vol. 2; Occom's hymns of 1774; the Mercurio volante of 1693; the full text of the Pueblo declarations of 1680-1681 before the line: they are printed in full, in Spanish and English, only in Hackett and Shelby (1942), but Hackett reports them in English paraphrase and short quotation in his articles of 1911 to 1917, which the follow-up vendored; a Wampanoag or Massachusett voice beyond the mission texts, apart from Apess (Pequot) and the Mashpee petitions inside Indian Nullification.
- **Logged "not found" by the batch, found by the independent review and vendored by the follow-up:** Michaelius's letter to Smoutius in Dutch; Alline's two Liverpool sermons of November 1782 (on Canadiana, which answers this client; the archive.org copies exist under mislabelled records, cihm_90803 and cihm_90802). The Leopoldinen Berichte were located in Google Books full view and are held for a browser. See "Follow-up" below.
- **Located, not taken:** the Mohawk prayer book of 1715 (`ayer_421_m815_c54_1715`), a readable earlier edition beside the 1787 (vendored by the follow-up); Aupaumut's Narrative of an Embassy in the Memoirs of the Historical Society of Pennsylvania vol. II (1827, `memoirshistoric06penngoog`); the 1859 reprint of the Massachusetts Historical Society's Collections vol. I (`collectionsv1mass`, better OCR); Alline's Hymns of 1802; Gosselin, Vie de Mgr de Laval (1890, 2 vols.); Twitchell, Spanish Archives of New Mexico (1914, a calendar); Dowden (1884) and Overton (1902), left for batch 3's Scotland, which has since brought both in; the Relations' index, vols. 72-73.
- **Hosts for a person with a browser:** HathiTrust (Two Mites), the John Carter Brown Library (the Mercurio volante), Google Books (the Leopoldinen Berichte, ids in the follow-up; books.google.com and its API refuse this client). Canadiana, first logged here, answers this client.
- **Held for Mark:** nothing; no upload carries a licence that restricts a text open by date.

### What will need our own English

Every text above in French, Latin, Spanish, German and Dutch, and the Massachusett and Mohawk texts (the poor-OCR ones from the page images). English texts printed before 1931 are also given in modern English when quoted (INTAKE.md).

### File checks (two Opus reviewers, 2026-12-04)

Two Opus reviewers split the 89 files the helpers vendored; every body they downloaded (all 47 in the second half, 7 in the first) matched the host once the stated stripping was allowed for, and every located line they tried landed where claimed. They found three blocking points, all fixed: the Woodward vol. I header wrongly said vol. II came from the same scan; Shea vol. 1 was dated 1886 though it carries an introduction of 1892 (now "copyright 1886; this printing not before July 1892", the introduction kept, both before the line); the Massachusetts Historical Society file's vol. II is the reprint of 1810, not of 1806 (header, registry and queue row corrected). Shelf notes acted on: White's Memoirs moved to `context`; the Ecclesiastical Records vol. 1 and the Documentos moved to `tradition`; the Hallesche vol. 2 rights line reworded. Left for the tree's ruling: the Hening act and the Convention journals on the Church of England entry, the Hallesche reports after 1750 on the Halle entry, and Wheelock. The 31 Relations volumes were vendored by the batch thread from the same scan series as vols. 1-40: byte counts equal to the host's, two downloads identical, title pages read for subtitle and year.
### Follow-up (2026-12-04): what the independent review found, brought in

Thirty files, 2,574,271 words (counted on the host text kept), 16.7 MB, brought in the way the batch's 120 were: header, registry entry, queue row and, where an entry covers the date of writing, a staging row. Each body was checked byte for byte against a second fresh download from the host, and its byte count against the size the host lists. Title pages were read, in the page image wherever the OCR loses the year; the last page images of every microfilm and microfiche scan were read, and none carries a notice against reproduction. Nothing is dated 1931 or later.

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| S-39, Michaelius to Smoutius in Dutch (finding 1) | `kist-moll_kerkhistorisch-archief-v1-with-michaelius-letter-to-smoutius-nld_1857.txt` | 1857 (title page) | nld | `dutch-further-reformation-and-refuge-culture`, tradition, needs-ruling | The whole volume, a Google scan with no preamble. Bodel Nijenhuis's article from host line 17776; the letter from 17975 to its close, "Wt het Eyland van Manhatas desen 11 Augusti A. 1628", at 18603, and the address to Smoutius at 18611. OCR poor in this section: second witness beside the English in the Ecclesiastical Records vol. 1 |
| S-56, Alline at Liverpool (finding 2) | `alline-henry_sermon-on-a-day-of-thanksgiving-preached-at-liverpool_1782.txt` | [1782?] (Canadiana's record; the title page gives 21 November 1782 and no year of printing) | eng | `the-baptists`, tradition, needs-ruling | Canadiana oocihm.90803. The same scan is on archive.org as `cihm_90803` under a mislabelled record (an address of 1919); the djvu.txt was taken from there. OCR fair to poor |
| | `alline-henry_sermon-preached-to-a-religious-society-of-young-men-in-liverpool_1782.txt` | [1782?] (Canadiana's record; the title page, damaged, gives 19 November 1782) | eng | the same | Canadiana oocihm.90802, archive.org `cihm_90802` (mislabelled, a pamphlet of 1916). OCR poor: second witness |
| S-11, the Annales de la Propagation de la Foi (finding 3) | `propagation-de-la-foi_annales-de-l-association-t1-fra_1827.txt`, `-t4-fra_1830.txt`, `-t7-fra_1834.txt` | 1827, 1830, 1834 (title pages; the host records say 1823 for all three) | fra | `catholic-church-long-nineteenth-century`, tradition, needs-ruling | Google scans; the preambles stripped (41 lines in tome I; 96 in tomes IV and VII, English and French). Tome I: letters of 1822-1826 from Louisiana (Dubourg), Kentucky (Flaget) and Baltimore; tome IV: Baltimore, Cincinnati (Fenwick), Bardstown, New Orleans, Boston, Hudson Bay (Provencher); tome VII: Flaget's letters from Bardstown. OCR fair |
| S-55, Hackett on the autos (finding 4) | `old-santa-fe_magazine-v3-with-hackett-otermin-attempt-to-reconquer-new-mexico_1916.txt` | 1916 (the numbers' dates; ownership statement sworn 7 October 1916) | eng | `colonial-latin-american-devotional-catholicism`, context, needs-ruling | Hackett, "Otermín's Attempt to Reconquer New Mexico, 1681-1682", host 2440-4831 and 5553 on, with the Pueblo prisoners' declarations reported from the autos (Pedro Naranjo, "a Queres Indian of San Felipe", 3231). Twitchell's extracts from Vargas's journal of 1696 at 18063 |
| | `hackett_causes-for-the-failure-of-otermins-attempt-to-reconquer-new-mexico_1917.txt` | 1917 (copyright line, Macmillan) | eng | the same | An offprint. OCR good |
| | `southwestern-historical-quarterly_v16-no2-with-hackett-retreat-of-the-spaniards-from-new-mexico-pt1_1912.txt`; `-v16-no3-...-pt2_1913.txt` | October 1912; January 1913 (covers) | eng | the same | The whole issues, from the Internet Archive's periodical scans, which carry no host terms; taken in place of the JSTOR items `jstor-30234547` and `jstor-30234558`, which carry JSTOR's non-commercial notice. Part I at host 1705-3800, part II at 2277-3405 |
| S-55, Hackett 1911 without host terms (finding 7) | `texas-state-historical-association_quarterly-v15-no2-with-hackett-revolt-of-the-pueblo-indians_1911.txt` | October 1911 (cover) | eng | the same | The whole issue (`sim_southwestern-historical-quarterly_1911-10_15_2`); first and last pages are the issue's own cover and advertisements, with no notice. Article at host 305-3864 |
| S-23 and S-95, the Cherokee (finding 5) | `boudinot-elias_address-to-the-whites_1826.txt` | 1826 (title page) | eng | none | Boudinot's own address. OCR good |
| | `cherokee-nation_constitution-of-the-cherokee-nation-chr-eng_1828.txt` | 1828 (host record; the title page names the convention of July 1827 and prints no year) | chr, eng | none | English and Cherokee in parallel columns; the syllabary OCR is unusable, a pointer to the page images |
| S-23, the Six Nations and the Delaware | `cusick-david_sketches-of-ancient-history-of-the-six-nations_1827.txt` | 1827 (title page, page image; copyright entry January 1826) | eng | none | A Tuscarora's own history. OCR fair |
| | `zeisberger_essay-of-a-delaware-indian-and-english-spelling-book-del-eng_1776.txt` | 1776 (title page) | del, eng | `the-moravian-church-at-herrnhut`, tradition, provisional (as the Diary) | OCR poor in the Delaware |
| S-23, Mohawk | `norton-john_gospel-according-to-saint-john-mohawk-moh-eng_1804.txt` | 1804 (host record; no year on the title page, a later pencil "(1804)") | moh, eng | none | The first London printing (British and Foreign Bible Society); no translator on the title page |
| | `church-of-england_morning-and-evening-prayer-litany-catechism-in-mohawk-moh-eng_bradford1715.txt` | 1715 (title page, "Printed by William Bradford in New-York, 1715") | moh, eng | none | OCR poor |
| | `claus-daniel_primer-for-the-use-of-the-mohawk-children-moh-eng_1781.txt` | 1781 (title page, page image: "Montreal, Printed at Fleury Mesplets, 1781") | moh, eng | none | Microfilm scan, last page read. The 1786 printing (`primerforuseofmo00clau`) is located, not taken |
| | `mohawk-hymns_collection-of-hymns-for-native-christians-of-the-mohawk-language-moh-eng_collord1829.txt` | 1829 (title page) | moh, eng | `nineteenth-century-methodism`, tradition, needs-ruling | Printed at the Conference Office, New York; no translator named |
| S-11, Carroll's own words (finding 6) | `carroll-john_address-to-the-roman-catholics-of-the-united-states_worcester1785.txt` | 1785 (title page, page image) | eng | `catholic-church-ancien-regime`, tradition, needs-ruling | The Worcester reprint of the Annapolis edition, "By a Catholic Clergyman" (`..._1785_0`); last pages read, no notice. The London "second edition" of 1785 with Wharton's letter (`..._1785`) is located, not taken |
| S-13, the Récollets | `le-clercq-chrestien_premier-etablissement-de-la-foy-dans-la-nouvelle-france-t1-fra_1691.txt`; `-t2-fra_1691.txt` | 1691 (tome I title page, page image, "M. DC. XCI."; tome II host record) | fra | `catholic-church-ancien-regime`, tradition (tome II provisional); tome I also `new-france-mission-born-christianity`, context; needs-ruling | CIHM microfiche (`cihm_37255`, `cihm_37256`), last pages read. OCR poor (I), fair (II) |
| | `le-clercq-chrestien_nouvelle-relation-de-la-gaspesie-fra_1691.txt` | 1691 (title page) | fra | `catholic-church-ancien-regime`, tradition, needs-ruling | The mission among the Mi'kmaq. OCR fair |
| S-13, Montreal | `dollier-de-casson_histoire-du-montreal-1640-1672-fra_1871.txt` | 1871 (host record; caption title, no title page) | fra | `catholic-church-ancien-regime`, tradition; `new-france-mission-born-christianity`, context; needs-ruling | CIHM microfiche (`cihm_27036`) of the Quebec society's printing, OCR good. The scan the review named, `histoiredumontr31doll`, is a reprint of 1927 (its title page reads "Reprinted 1927"); open by date as well, but the earlier print with better OCR was taken |
| S-13, the Ursulines | `ursulines-de-quebec_les-ursulines-de-quebec-depuis-leur-etablissement-t1-fra_1863.txt` to `-t4-fra_1866.txt` | 1863, 1864, 1866, 1866 (title pages; the host records say 1863 for all) | fra | tomes I-III `catholic-church-ancien-regime`, context; tome IV `catholic-church-long-nineteenth-century`, tradition; needs-ruling | The convent's history from its annals: 1639-1700, 1700-1759, 1759-1800, from 1800. OCR good |
| S-22, Muhlenberg's own words | `muhlenberg-henry-melchior_selbstbiographie-1711-1743-deu_germann1881.txt` | 1881 (title page and copyright line) | deu | `german-pietism-spener-francke-halle`, tradition, needs-ruling | From the Halle mission archive, ed. W. Germann. Fraktur OCR poor: second witness |
| S-22, New Netherland's lay reader | `eekhof_bastiaen-jansz-krol-krankenbezoeker-kommies-en-kommandeur-van-nieuw-nederland-nld_1910.txt` | 1910 (title page) | nld | `dutch-further-reformation-and-refuge-culture`, context, needs-ruling | With 37 printed documents. OCR good |

**The Leopoldinen Berichte (finding 3): held for a browser.** books.google.com answered 429 to this client and the Google Books API refused it for quota; archive.org has no copy of any of the five volumes (`bub_gb_` ids tried) and no other Bericht; the Deutsche Digitale Bibliothek and the Munich digital collections did not return a usable search to this client, and ANNO broke the connection. The Google Books full-view ids are logged for a person with a browser: `1BlSAAAAcAAJ`, `qe0BAAAAcAAJ`, `EQ6sFiDIe8oC` (1831), `N-4BAAAAcAAJ` (1833), `dJv01N-woGsC` (1841).

**The Annales: why three tomes.** The French Annales print the American bishops' letters, the counterpart of the Berichte. Fourteen archive.org items were tried (two did not download); their host dates are unreliable (tome XXXVI of 1864 is dated 1822, tome VII of 1834 is dated 1823). Tomes I, IV and VII hold the most letters from the United States and Canada of those found before 1850 (counted by the names Louisiane, Kentucky, Baltimore, Dubourg, Flaget and Fenwick), and were taken; tomes IX (1836-1837), X (1837), XIV (1842) and XV (1843-1844) are located, not taken. Tomes II, III, V and VI were not found among the scans opened. A longer run waits for a ruling on disk.

**Located, not taken, with the reason.** The Cherokee Phoenix: the archive.org collection `pub_cherokee-phoenix-indians-advocate` returns no items to this client; the paper is for a person with a browser. The Missionary Herald (Cherokee mission reports), the Records of the American Catholic Historical Society (vols. 1-28 located) and the United States Catholic Historical Magazine: serial runs, to be scoped by volume against S-11 and S-23 before any is taken, under the disk trigger. Zeisberger's Delaware hymns: only the 1847 edition (`collectionofhymn00zeis`) was located; the 1803 printing was not searched. Hackett and Bandelier's Historical Documents (1923, 1926): mostly Nueva Vizcaya. Pilling's Iroquoian and Muskhogean bibliographies were used as title lists and not vendored.

**Non-blocking findings.** The Hackett 1911 header now records the JSTOR notice as a restriction stated by the host, names the issue scan with no host terms as the copy to use, and drops "host banner". The Guilday headers (both volumes) and the Coetus header now describe the Columbia stamp as it is: a red handling stamp, "BRITTLE DO NOT PHOTOCOPY", on the rear endpaper (Guilday n450 and n488, Coetus n496), a care label and not a rights notice; the Hodge row above and the search log say the same. The Stiles file name is corrected above. Shea vol. 1 has a `context` row on `catholic-church-ancien-regime` under the batch 6 shelf rule (a book written after an entry's window but about it goes on as `context`), as vol. 2 has.

**Disk, and what is redundant (for Mark).** `cic/texts/` stands at 3,706 MB by the registry's count after this follow-up (16.7 MB added), 90% of the 4 GB planning trigger. Redundant now, and not deleted: the Beardsley pair (batch 2's first printing and batch 3's second edition of 1881, about 1.07 MB together); the JSTOR copy of Hackett 1911 (`hackett_revolt-of-the-pueblo-indians-of-new-mexico-in-1680_texas-quarterly1911.txt`, 0.14 MB), which the issue scan without host terms replaces. Which to keep is Mark's call.

### Independent review (Opus, 2026-12-04)

A fresh Opus reviewer that took no part in the batch read the headers against the bodies in a sample of 27 files, read title pages and page images where marked, ran a year scan (1931-2029) and a notice scan over all 120 bodies, checked the shelf rows against the census, and searched again on archive.org, Google Books, Canadiana and HathiTrust. Its verdict: **pass with follow-ups.** The rights, dating and shelf work is sound: nothing published in 1931 or later was vendored, every stated strip matches the body, no scan carries a notice against reproduction, and every file has registry and queue rows. The breadth was not: two "not found" items were open, own-voice and native-language texts were not searched, Google Books was never searched, and Canadiana was logged as unreachable when it answers.

| # | finding | kind | outcome |
|---|---|---|---|
| 1 | Michaelius to Smoutius in Dutch is in the Kerkhistorisch Archief I (1857), `bub_gb_oLwnAAAAYAAJ` | blocking | Done: vendored, shelved as Versteeg; the batch 1 and batch 2 "not found" lines corrected |
| 2 | Alline's Liverpool sermons are on Canadiana (oocihm.90803, and a second, oocihm.90802), which answers this client | blocking | Done: both vendored; the archive.org copies sit under mislabelled records |
| 3 | The Leopoldinen Berichte are in Google Books full view; the French Annales were not considered | blocking | Berichte held for a browser (Google refused this client; no other copy found); Annales tomes I, IV and VII vendored |
| 4 | S-55: Hackett's pre-1932 articles report the Pueblo declarations; "nothing before 1942" too strong | blocking | Done: Old Santa Fe III (1916), the two Retreat articles (1912-1913, from issue scans without host terms) and Causes for the Failure (1917) vendored; the not-found line reworded |
| 5 | S-23 native-language and Native-voice texts not searched | blocking | Done: Boudinot, the Cherokee constitution, Cusick, Zeisberger 1776, Norton 1804, the 1715 prayer book, Claus 1781 and the Mohawk hymns of 1829 vendored; the Cherokee Phoenix not reachable; the Missionary Herald left to be scoped |
| 6 | S-11, S-13, S-22 own-voice and original-language primaries missed | blocking | Done: Carroll's Address, Le Clercq (both works), Dollier de Casson (the 1871 print), the Ursulines (4 vols.), Muhlenberg's Selbstbiographie and Eekhof's Krol vendored; the Catholic historical serials left to be scoped |
| 7 | Hackett 1911 keeps JSTOR's non-commercial notice, called a "host banner" | non-blocking | Done: the issue scan without host terms vendored; the JSTOR file's header records the restriction; the JSTOR file listed as redundant for Mark |
| 8 | Guilday headers misdescribe Columbia's "BRITTLE, DO NOT PHOTOCOPY" stamp; Coetus likely the same | non-blocking | Done: page images read (Guilday n450, n488; Coetus n496); three headers and the Hodge reason reworded |
| 9 | Stiles file name wrong in this file | non-blocking | Done |
| 10 | Shea vol. 1 has no shelf | non-blocking | Done: `context` row on `catholic-church-ancien-regime` |
| 11 | Disk: batch 2 added about 127 MB; only the Beardsley pair is truly redundant | non-blocking | Recorded above, with the Hackett 1911 JSTOR copy added; nothing deleted |

The review's second search agreed with the batch on the Mercurio volante (1693), the Otermín autos in Spanish before 1932, Eekhof vol. 2, Occom's hymns of 1774 and Two Mites (HathiTrust 100313019, for a person with a browser). It found no invented claims; the Seabury consecration, Testem benevolentiae, Longinqua oceani, the Foreest letter and the Hackett 1911 imprint check. On Norton, it asked that the 1804 first edition be read for its attribution: its title page names no translator either.

## Eras 7 to 9 sweep, batch 3 (2026-12-04): Western and Northern Europe, eras 8 and 9

188 files, 31,988,563 words (counted on the host text kept), for the sweep's candidates S-02 (Scotland after 1650, the Free Church inside the era 9 row), S-14 (Catholic Ireland 1650-1906) with S-103 (the Church of Ireland and the Ulster Presbyterians), S-15 (English and Welsh Catholics after 1650), S-16 (German liberal theology), S-18 (the Waldensians after 1655), S-19 (the Nordic state churches after 1650), S-20 (the Welsh chapels after 1815), S-21 (the New Church after 1815), and the stories S-30 (Seabury at Aberdeen), S-45 (Saint-Médard), S-57 (Egede), S-58 (Matamoros), S-70 ("Covenanters") and S-99 (Catholic Spain and Portugal at home). The record of the search, the hosts reached and the checks is in `Build/Ministry/Operations/Audits/2026-12-04_library-eras7-9-batch3/Search_Log.md`.

Every file was brought in the way the Library is populated: the header, the registry entry, the queue row and, where an entry covers the date of writing, a staging file. Each body was checked byte for byte against a second fresh download from the host, and every downloaded size equals the size the host lists. Every file has a printed, recorded or inferred date of 1930 or earlier; where the title page carries no year, the header says where the year comes from. None of these candidates is on the tree yet: rows on an existing entry are `needs-ruling` (or `provisional` where the entry plainly holds the text, as for the Waldensian histories, Montgeron and Cranz); where no entry covers the date, the text is held with no shelf, as batch 1 held Sewall.

**Mark's rules, as carried out.** An open source in any language is a primary source: by the Language line of each header, the batch holds 16 files in Scots Gaelic, 5 in Irish with English, 6 in Welsh, 10 in Danish (one with Greenlandic word lists), 2 in Swedish, 1 in Icelandic, 18 in German, 12 in French (2 of them with Italian), 4 in Italian (1 with French), 6 in Spanish (1 with Latin and Italian), 1 in Portuguese, and Latin, Italian and French documents in Moran's three volumes; the other 104 are in English (one with Greenlandic word lists). Later material was stripped and named in each header: Google preambles, the reprint leaves of the 1969 Strauss and the 1993 and 2000 replacement volumes of Story and Beardsley, the Gutenberg header and licence of Shields, and the undated newspaper clippings pasted into the Philadelphia liturgy. A website's own licence was set aside only after looking for another scan, as the "Rights" line of each file says: the National Library of Scotland's CC BY-NC-SA on its Gaelic uploads (no other scan found for fifteen of them; for the Marbhrainn of 1858 an unrestricted Harvard scan was found and taken instead, though its OCR is poorer), the uploader's CC BY 3.0 on Secher's Danske Lov and CC BY-NC-ND on the Swedish psalmbook of 1797 (that file was retired by the follow-up below, which found the unrestricted printing of 1796).

### S-02, S-30 and S-70: Scotland after 1650 (no shelf unless named)

| want | file(s) | date read | language | note |
|---|---|---|---|---|
| The Free Church's own record from 1843 | `free-church-of-scotland_proceedings-and-debates-of-the-general-assembly_1843.txt`; `..._1867.txt` | 1843 (head title and Baillie's note of 26 June 1843; no title leaf); 1867 | eng | The Protest of 18 May 1843 in full, the Act of Separation, Chalmers's address; a Free Church reporter's sketch of the Church of Scotland's own Assembly of 1843 |
| The Free Church's standards | `free-church-of-scotland_subordinate-standards-and-authoritative-documents_johnstone-hunter-c1867.txt` | c. 1867 (a Queen's Printer's licence of 7 November 1867 in the volume; the record's 1859 is contradicted by the title leaf) | eng | The Act and Declaration of 1851, the Claim of Right, the Protest |
| The union of 1900 | `united-free-church-of-scotland_proceedings-of-the-union-assemblies_crerar1900.txt` | 1900 | eng | With the minority's protest |
| Annals of the Disruption | `brown-thomas_annals-of-the-disruption_macniven-wallace1884.txt` | 1884 | eng | The one-volume edition |
| The Church of Scotland after 1843 in its own voice | `story-r-h_church-of-scotland-past-and-present-v3_1890.txt` | 1890 (host record; the title page has no year; the text cites the Assembly statistics of 1890) | eng | Niven's "No 'Disruption,' but lamentable secession". The 1993 replacement-volume notice is stripped |
| A scholar's study; Chalmers | `cunningham-john_church-history-of-scotland-v1_1859.txt`, `-v2_1859.txt`; `buchanan-robert_ten-years-conflict-v1_1849.txt`, `-v2_1849.txt`; `hanna_memoirs-of-thomas-chalmers-v4_1852.txt` | 1859; 1849; 1852 | eng | |
| The 1650 start of the era 8 row | `church-of-scotland_records-of-the-commissions-of-the-general-assemblies-1650-1652_shs1909.txt` | 1909 | eng | The register of 1650 on `the-scottish-reformation-and-kirk`, tradition, needs-ruling; the registers of 1651 and 1652 no shelf (follow-up, by the shelf rule) |
| A history to the eve of the Disruption | `hetherington_history-of-the-church-of-scotland_johnstone1842.txt` (follow-up) | 1842 (title-page image, MDCCCXLII) | eng | No shelf. The earliest Edinburgh print found, to August 1841 |
| Secession, Relief, United Presbyterian voices | `associate-presbytery_act-declaration-and-testimony_1751.txt`; `united-associate-synod_testimony_lothian1828.txt`; `mckerrow-john_history-of-the-secession-church-v1_oliphant1839.txt`, `-v2`; `struthers-gavin_history-of-the-relief-church_fullarton1843.txt`; `united-presbyterian-church_proceedings-of-the-synod-v4-1870-73_dunn-wright1874.txt` | 1751 (the page image; the OCR loses it); 1828; 1839; 1843; 1874 (page image) | eng | The Act of 1736 with Ralph Erskine's accession; the Synod's Testimony of 1828 |
| **Scots Gaelic voices** | `buchanan-dugald_beatha-agus-iompachadh-gla_edinburgh1844.txt`; `buchanan-dugald_laoidh-spioradail-gla_edinburgh1773.txt`; `grant-peter_dain-spioradail-gla_inverness1820.txt`; `macdonald-john_iomradh-air-obair-an-spioraid-gla_dingwall1845.txt`; `macdonald-john_marbhrainn-gla_edinburgh1858.txt`; `mackenzie-lachlan_an-t-uisge-beo-gla_edinburgh1831.txt`; `maclauchlan-thomas_criosd-an-t-eadarmheadhonair-gla_edinburgh1860.txt`; `jameson-andrew_aonadh-nan-eaglaisean-gla_dingwall1899.txt`; `clark-alexander_co-labhairtean-air-na-ceisdean-gla_inverness1843.txt`; `leabhar-cheist_air-uachdaranachd-gla_macvean1843.txt`; `macfarlane-donald_eachdraidh-aithghearr-mu-eaglais-na-h-alba-gla_glasgow1863.txt`; `kennedy-john_gluasad-air-son-an-eaglais-gla_edinburgh1882.txt`; `munro-alexander-wood-william_cunntas-athghearr-eaglais-an-t-secession-gla_inverness1834.txt`; `teachdaire-gaelach_an-teachdaire-gaelach-v1-gla_glasgow1830.txt`, `-v2-gla_glasgow1831.txt`; `cuairtear-nan-gleann_cuairtear-nan-gleann-v1-3-gla_glasgow1840-1843.txt` | 1773-1899 | gla | Buchanan's own life and hymns; Grant's hymns; Ferintosh's elegies and account of the revival; a sermon of 1788; a Free Church sermon of 1860; a Gaelic speech to the Free Church Assembly of 1899; the Establishment's case in Gaelic in March 1843; a catechism on the headship of Christ (1843); a Gaelic history of the Church to the Disruption (1863); Kennedy against disestablishment (1882); the Secession's rules in Gaelic (1834); the two Gaelic church monthlies of 1829-31 and 1840-43. Buchanan 1773 is poor OCR. Authors not on a title page are the host record's, as each header says |
| | `kennedy-john_days-of-the-fathers-in-ross-shire_2nd-ed1861.txt` | 1861 (second edition) | eng | |
| S-30, Seabury at Aberdeen | `beardsley_life-and-correspondence-of-samuel-seabury_2nd-ed1881.txt`; `dowden_annotated-scottish-communion-office_grant1884.txt`; `skinner_ecclesiastical-history-of-scotland-v2_evans1788.txt`; `overton_the-nonjurors_smith-elder1902.txt` | 1881; 1884; 1788; 1902 | eng | Beardsley prints the Concordat of 15 November 1784 with the signatures; Dowden the Office of 1764 and the consecration. All on `restoration-georgian-church-of-england`, context (Overton provisional, the rest needs-ruling), held for the Scottish rows Mark ruled (S-30, a). The 2000 replacement-volume statement in Beardsley is stripped. Skinner is poor OCR |
| S-70, the Covenanters after 1650 | `wodrow_history-of-the-sufferings-of-the-church-of-scotland-v1_burns1828.txt`, `-v2_burns1830.txt`, `-v4_burns1830.txt`; `cloud-of-witnesses_royal-prerogatives-of-jesus-christ_1714.txt`; `shields-alexander_hind-let-loose_glasgow1797-gutenberg.txt` | 1828-30; 1714 (record and title leaf); 1797 (the edition Gutenberg transcribed) | eng | With the held vol. 3, Wodrow is complete. The Cloud prints the Queensferry Paper; Shields the Sanquhar Declaration. Shields is a 2011 transcription with the long s normalised; its Gutenberg matter is stripped |

### S-14 and S-103: Ireland, 1650-1906

| want | file(s) | date read | language | shelf |
|---|---|---|---|---|
| **Irish-language Catholic voice** | `donlevy_catechism-or-christian-doctrine-gle-eng_paris1742.txt`; `donlevy_catechism-or-christian-doctrine-gle-eng_3rd-ed-duffy1848.txt`; `ogallagher-james_sermons-in-irish-gaelic-gle-eng_bourke1881.txt`; `o-suilleabhain-tadhg-gaelach_pious-miscellany-gle-eng_odaly1868.txt`; `irish-catechism_an-teagasg-criosdaidhe-gle_1748.txt` | 1742 (approbations and the host's footer; title-page year illegible); 1848; 1881; 1868; 1748 (record) | gle-eng | AR, tradition, needs-ruling. The Irish in Gaelic type is unusable in the 1742 and 1748 OCR; O'Gallagher's Irish is in roman type with English facing |
| English-language Catholic voice and documents | `moran_memoirs-of-oliver-plunket_duffy1861.txt`; `moran_spicilegium-ossoriense-v1_1874.txt`, `-v2_1878.txt`, `-v3_1884.txt`; `renehan_collections-on-irish-church-history-v1_mccarthy1861.txt`, `-v2_mccarthy1874.txt`; `burke-william-p_irish-priests-in-the-penal-times_1914.txt` | as named (Renehan vol. II 1874 on its title leaf, record 1861) | eng (with Latin, Italian, French documents) | Plunket's letters and the Spicilegium documents from 1650: AR, tradition; Renehan and Burke: AR, context; all needs-ruling |
| Maynooth, O'Connell, the Famine | `healy-john_maynooth-college-centenary-history_1899.txt`; `oconnell-daniel_correspondence-v1_fitzpatrick1888.txt`, `-v2`; `orourke-john_history-of-the-great-irish-famine-of-1847_3rd-ed1902.txt` | 1899 (title page; the preface says 1895); 1888; 1902 | eng | LN, tradition, needs-ruling |
| S-103, logged: the Church of Ireland and the Ulster Presbyterians | `mant_history-of-the-church-of-ireland-v1_1840.txt`, `-v2`; `reid_history-of-the-presbyterian-church-in-ireland-v1_killen1867.txt` to `-v3`; `irish-church-acts-1869-and-1872_1876.txt` | 1840; 1867; 1876 | eng | No shelf |

### S-15: English and Welsh Catholics after 1650

| want | file(s) | date read | language | shelf |
|---|---|---|---|---|
| Own voice, 1684-1818 | `berington_state-and-behaviour-of-english-catholics_1780.txt`; `challoner_grounds-of-the-catholick-doctrine_preston1775.txt`; `challoner_think-well-on-t_13th-ed1801.txt`; `butler-charles_historical-memoirs-of-the-english-irish-and-scottish-catholics-v1_2nd-ed1819.txt` to `-v4_1821.txt`; `milner_supplementary-memoirs-of-english-catholics_1820.txt` | 1780; 1775; 1801; 1819-21; 1820 | eng | Berington and Challoner AR, Butler and Milner LN; tradition, needs-ruling. Berington's and the Grounds' title pages name no author, and Milner's gives "J. M."; the attributions are the host record's |
| The Relief Acts, the Gordon riots, Emancipation | `ward-bernard_dawn-of-the-catholic-revival-in-england-v1_1909.txt`, `-v2`; `ward-bernard_eve-of-catholic-emancipation-v1_1911.txt` to `-v3_1912.txt`; `ward-bernard_sequel-to-catholic-emancipation-v1_1915.txt`, `-v2`; `amherst_history-of-catholic-emancipation-v1_1886.txt`, `-v2`; `burton_life-and-times-of-bishop-challoner-v1_1909.txt`, `-v2` | as named | eng | context, needs-ruling (AR for the Dawn, Amherst and Burton; LN for the Eve and the Sequel) |
| A reference work | `gillow_bibliographical-dictionary-of-the-english-catholics-v1_1885.txt` to `-v5_1902.txt` | prefaces of 1885, 1885, 1887; vol. IV "1894" from a damaged publishers' notice; vol. V undated, its latest matter of June 1902 and the record's range ending 1902 | eng | LN, context, needs-ruling |
| **Welsh Catholics, in Welsh** | `hughes-john-1615-1686_allwydd-neu-agoriad-paradwys-cym_1670.txt`; `allwydd-y-nef_welsh-catholic-prayer-book-cym_coghlan1776.txt` | 1670 (record; title page illegible); 1776 | cym | AR, tradition, needs-ruling. The 1670 scan is an Early English Books film whose last page carries no notice; poor OCR |

### S-18: the Waldensians after 1655

| want | file(s) | date read | language | shelf |
|---|---|---|---|---|
| Muston vol. II and the French original | `muston_israel-of-the-alps-v2_montgomery1866.txt`; `muston_israel-des-alpes-t1-fra_ducloux1851.txt` to `-t4` | 1866; 1851 | eng; fra | `the-waldensian-reformed-union`, context, provisional, beside vol. I |
| The Letters Patent of 17 February 1848 | in `societe-histoire-vaudoise_bulletin-no15-ita-fra_1898.txt` (the Italian and French originals), Muston vol. II (English) and tome 4 (French) | 1898 | ita-fra | No shelf |
| The church's own acts after 1689 | `societe-histoire-vaudoise_bulletin-no18-fra-ita_1900.txt` (the synod acts of the Württemberg colonies, 1701-1769); `chiesa-evangelica-valdese_liturgia-per-il-culto-pubblico-ita_claudiana1894.txt`; `muston-bonnet-meynier_riassunto-storico-evangelizzazione-valdese-ita_chiantore1899.txt`; `societe-histoire-vaudoise_bulletin-bicentenaire-glorieuse-rentree-fra_turin1889.txt` | 1900; 1894; 1899; 1889 | fra, ita | No shelf |
| Histories | `monastier_histoire-eglise-vaudoise-t1-fra_delay1847.txt`, `-t2`; `comba_storia-de-valdesi-ita_claudiana1893.txt`; `gilly_narrative-excursion-mountains-of-piemont_rivington1824.txt` | 1847; 1893; 1824 | fra; ita; eng | Monastier and Comba context, provisional; Gilly no shelf |

### S-19 and S-57: the Nordic churches after 1650, and Egede (no shelf unless named)

Mark ruled S-19 held until one Nordic own-voice text is vendored. The batch holds several, in the original languages:

| want | file(s) | date read | language | note |
|---|---|---|---|---|
| Hymns | `brorson_troens-rare-klenodie-med-svane-sang-dan_lynge1894.txt`; `grundtvig_sang-vaerk-til-den-danske-kirke-v1-dan_1873.txt`; `swedish-psalmbook_den-swenska-psalmboken-swe_stockholm1796.txt` (follow-up; it replaces the 1797 printing); `hallgrimur-petursson_fimmtiu-passiusalmar-28th-ed-isl_1855.txt` | 1894; 1873; 1796 (title-page image); 1855 (record; no year on the title page) | dan; swe; isl | Brorson's whole work, from Runeberg; the Swedish book of 1695 in a printing of 1796, the psalms and register only (fair OCR); the Passíusálmar in poor Fraktur OCR |
| Church law and confession | `christian-v_danske-lov-1683-dan_secher1891.txt`; `christian-v_norske-lov-1687-bk2-dan_mejlaender1883.txt` (follow-up); `norwegian-lutheran-church_bekjendelsesskrifter-nor_caspari-johnson1884.txt` | 1891; 1883; 1884 | dan | Book 2 of the Danske Lov and of the Norske Lov, "Om Religionen og Geistligheden" (the Norske Lov from Norwegian Wikisource, unproofread OCR); the Norwegian church's confessional books in Dano-Norwegian |
| Pontoppidan's catechism line | `sverdrup_explanation-of-luthers-small-catechism-based-on-pontoppidan_lund1900.txt`; `sverdrup_forklaring-over-luthers-lille-katekisme-efter-pontoppidan-dan_minneapolis1903.txt` (follow-up); `pontoppidan_sannleike-gudhraedslunnar-isl_kobenhavn1746.txt` (follow-up) | 1900; 1903 (title-page image); 1746 (title-page image) | eng; dan; isl | Sverdrup's adaptation, not Pontoppidan word for word, in English and in the Dano-Norwegian original (abridged edition); Pontoppidan's own explanation in Icelandic, very poor OCR, a second witness |
| Kierkegaard | `kierkegaard_kjerlighedens-gjerninger-pt1-dan_reitzel1847.txt`, `-pt2`; `kierkegaard_synspunktet-for-min-forfatter-virksomhed-dan_reitzel1859.txt`; `kierkegaard_samlede-vaerker-bd14-bladartikler-oieblikket-dan_gyldendal1906.txt` | 1847; 1859; 1906 | dan | Øieblikket and the newspaper articles of 1854-55 against the state church. Shelf: `laestadianism-and-the-nordic-revivals`, tradition, needs-ruling, under the Nordic shelf ruling of the batch 7 follow-up |
| Rosenius | `rosenius_pietisten-1847-swe_efs1877.txt`; `rosenius_believer-free-from-the-law_hult1923.txt` (follow-up) | 1877 reprint of the year 1847 (the sixth year of the paper); 1923 | swe; eng | `laestadianism-and-the-nordic-revivals`, tradition, needs-ruling (both) |
| S-57, Egede's own words | `egede-hans_det-gamle-gronlands-nye-perlustration-dan_groth1741.txt`; `egede-hans_description-of-greenland_1745.txt`; `egede-poul_efterretninger-om-gronland-dan_1788.txt` | 1741; 1745; 1788 (record) | dan-kal; eng-kal; dan | With Greenlandic word lists. Poor to fair OCR |
| | `cranz_history-of-greenland-v2_longman1820.txt` | 1820 | eng | `the-moravian-church-at-herrnhut`, tradition, provisional; the 1820 edition with an unattributed continuation to 1819 |

### S-20: the Welsh chapels after 1815

| file(s) | date read | language | shelf |
|---|---|---|---|
| `hughes-john_methodistiaeth-cymru-v2-cym_1854.txt`, `-v3-cym_1856.txt` | 1854; 1856 (the record says 1851 for both) | cym | `the-welsh-revival-tradition`, context, provisional, beside vol. I |
| `rees-thomas_hanes-eglwysi-annibynol-cymru-v4-cym_1875.txt` | 1875 | cym | the same, context, needs-ruling |
| `thomas-owen_cofiant-john-jones-talsarn-cym_1874.txt` | no year on the title page; preface 28 March 1874 | cym | the same, context, needs-ruling |
| `rees-thomas_history-of-protestant-nonconformity-in-wales_2nd-ed1883.txt` | 1883 | eng | the same, context, provisional |
| `evans-christmas_sermons_cross1849.txt` | 1849 | eng | the same, tradition, needs-ruling |
| `fowell-dibdin_welsh-disestablishment-bill_1912.txt` | 1912 | eng | No shelf; the Church-defence side only |
| `calvinistic-methodists-wales_history-constitution-rules-and-confession-of-faith_hughes1827.txt` (follow-up) | 1827 | eng | the same, context, needs-ruling. The Cyffes Ffydd of 1823 in the earliest English, "a free translation" |
| `parry-richard-gwalchmai_adgofion-am-john-elias-cym_gee1859.txt` (follow-up) | 1859 | cym | the same, context, needs-ruling. From Welsh Wikisource, validated |
| `francis-edward_hanes-methodistiaid-calfinaidd-yn-ngwrecsam-cym_1870.txt` (follow-up) | 1870 (Wikisource index; text dated 18 February 1870) | cym | the same, context, needs-ruling. A deacon's chapel history, Welsh Wikisource, validated |
| `williams-william-cromwell_crynodeb-hanes-eglwysi-annibynol-yn-mon-cym_bethesda1862.txt` (follow-up) | 1862 (Wikisource index; "eleni (1862)" in the text) | cym | the same, context, needs-ruling. The Anglesey Independents' own history, Welsh Wikisource, not validated |
| `evans-christmas_marwnad-samuel-breeze-cym_llanidloes1846.txt` (follow-up) | 1846 | cym | the same, tradition, needs-ruling. Christmas Evans's own Welsh elegy for a minister who died in 1812 |

The Library already held, unnoticed by the sweep's pass, `phillips_evan-roberts-ai-waith-cym_1912.txt` (Evan Roberts in Welsh), Stead's and the eyewitnesses' accounts of 1905 and Hughes vol. I.

### S-21: the New Church after 1815 (`swedenborgian-new-church`, tradition, needs-ruling, as Hargrove's sermon of 1816)

`new-jerusalem-church_repository-v1-eng_philadelphia1818.txt` (the Journal of the first General Convention, Philadelphia, 15-17 May 1817, and the second, Baltimore 1818); `new-jerusalem-church_liturgy-eng_philadelphia1822.txt` (the undated newspaper clippings pasted in at the back are stripped); `new-church-general-conference_liturgy-eng_london1828.txt`; `general-convention-new-jerusalem_new-jerusalem-magazine-v1-eng_boston1828.txt`; `noble_appeal-eng_boston1830.txt`; `general-convention-new-jerusalem_journal-69th-72nd-sessions-eng_boston1889-1892.txt`; and in German `tafel_magazin-fuer-die-neue-kirche-bd1-deu_tuebingen1824-1839.txt` (renamed by the follow-up): the first Heft is of 1824 and the bound-in Sammlung von Urkunden of 1839, both read on the title-page images.

### S-16: German theology from Schleiermacher (no shelf, except Schweitzer)

German first and English beside it: Schleiermacher's Reden (Berlin 1799) and Oman's On Religion (1893); Der christliche Glaube, first edition (1821-22), second edition vol. 1 (1830) and vol. 2 in the unchanged third (1836), and Mackintosh and Stewart's The Christian Faith (Edinburgh 1928, title page 1928, no later impression); the Kurze Darstellung (1811) and Farrer's Brief Outline (1850); the Weihnachtsfeier (1806) and Hastie's Christmas Eve (1890); Rowan's Life (1860, 2 vols). Strauss, Das Leben Jesu (1835 from the 1969 photo-reprint with its leaves stripped; 1836) and the English of 1846 (3 vols; the translator is not named on the title pages). Baur's Paulus (1845) and Das Christenthum (1853), Menzies's Church History (1878-79). Ritschl's Rechtfertigung und Versöhnung (vols I-II 1870-74 in one scan, vol. III in the second edition of 1883), Unterricht (1875), and the English of 1872 and 1900. Wellhausen's Prolegomena (1883) and the English (1885). Herrmann's Verkehr (third edition, 1896) and Communion (1895). Pfleiderer's Development of Theology (1890). Schweitzer's Von Reimarus zu Wrede (1906) and the Quest (second English edition, 1911) are on `the-mainline-century-liberal-and-neo-orthodox`, tradition, needs-ruling (the follow-up changed the role from context, by the shelf rule). The Fraktur files (the German Schleiermacher, Strauss 1836, Ritschl's Unterricht) are fair to poor OCR.

### S-45, S-58 and S-99: Saint-Médard, Matamoros, Catholic Spain and Portugal

| want | file(s) | date read | language | shelf |
|---|---|---|---|---|
| S-45, Montgeron | `montgeron_verite-des-miracles-t1-fra_utrecht1737.txt`; `-t2-fra_cologne1747.txt`; `-t3-fra_cologne1747.txt` | 1737 (first edition); 1747 (the record says 1739) | fra | AR, tradition, provisional (Mark ruled a line in VII.19) |
| S-45, the appellants' weekly | `nouvelles-ecclesiastiques_1731-1733-fra.txt` | 1731, 1732, 1733 | fra | the same. The closing of the cemetery in January 1732 |
| S-58, Matamoros | `greene_manuel-matamoros-and-his-fellow-prisoners_london1863.txt` (record 1863; no year on the title page; latest letter 5 October 1862); `greene_manuel-matamoros-his-life-and-death_london1866.txt`; `matamoros_light-in-the-dungeon_nisbet1870.txt` (his own words in translation); `borrow_the-bible-in-spain-v1_2nd-ed1843.txt` to `-v3` | as named | eng | No shelf. Held for a Spanish-language source (Mark's ruling, S-58, a) |
| S-99, a Spanish scholar's study | `menendez-pelayo_historia-de-los-heterodoxos-espanoles-t1-spa_1880.txt`, `-t2-spa_1880.txt` (record; no year on the title leaf), `-t3-spa_1881.txt` (colophon 26 June 1882) | 1880-82 | spa | LN, tradition, needs-ruling. Tome III's chapter on Matamoros is the hostile Spanish witness for S-58 |
| S-99, own voice | `balmes_el-protestantismo-comparado-con-el-catolicismo-t1-spa_barcelona1842.txt`, `-t3-spa_barcelona1843.txt` (years from the record; poor OCR); `balmes_protestantism-and-catholicity-compared_burns1849.txt`; `iglesia-catolica_concordato-con-espana-1851-spa-lat-ita_madrid1851.txt`; `cenaculo_instrucao-pastoral-ao-clero-de-beja-por_lisboa1784.txt` | as named | spa; eng; spa-lat-ita; por | LN tradition; Cenáculo AR tradition; all needs-ruling |

### Searched and not found, located and not taken

- **Not found** (where it was looked is in the search log): the Free Church's annual Acts on archive.org (full view on HathiTrust, which refuses this client: logged for a person); Buchanan's Laoidhean of 1767; the first edition of Kennedy (1861); the United Presbyterian basis of union of 1847; Cullen's pastoral letters (Moran 1882); Kirk's Biographies of English Catholics (1909); a nineteenth-century Welsh-language Catholic catechism, and a history of Catholicism in Wales after 1650 before 1931; Hindmarsh's Rise and Progress (1861; only a transcription on a host that refuses this client); separate early Convention Journals; the Swedish Church Law of 1686 in Swedish (a German translation of 1687 is on DIGAR: for a person), the Danish Church Ritual of 1685, Kingo in a readable text, Pontoppidan's Sandhed in Danish, Wallin's psalmbook of 1819, Greenlandic texts by Egede; Hanes Eglwysi Annibynol vols I-III and V; John Elias's Cofiant or Memoir (1844); the Cyffes Ffydd of 1823 in Welsh (the 1824 print is in the National Library of Wales catalogue: for a person); Evan Roberts in English in his own words, in a scan of the original; the Welsh Church Commission of 1910 and a nonconformist case for disestablishment; **a Spanish-language source for Matamoros** (Vida y muerte de D. Manuel Matamoros, Madrid 1871, cited by Menéndez Pelayo, is not found in any scan); Fortunato de Almeida's História da Igreja em Portugal on the hosts this client reaches (full view on HathiTrust: for a person); Otto's 1899 Reden, the 1831 Glaube vol. 2, an original 1835 Strauss vol. 1, Ritschl's 1874 vol. 3, Herrmann's editions of 1886 and 1892.
- **Located, not taken** (a second witness or cleaner copy of a work held, or a lower priority): the later Free Church Proceedings (1857, 1876, 1877, 1881), the parts of the Annals, Fear-Tathaich nam Beann (1848-50), Buchanan 1784, Maclean's Buchanan (1913), the other Teachdaire scans, Erskine's Works, the 1737 Act (Eighteenth Century Collections, unreadable OCR), the 1773 Act, McKerrow 1841, UP Proceedings vol. 5, Dowden 1922, Skinner's Annals (1818), the Thomson Cloud (1871), Howie's Scots Worthies (1827, 1870; the 1775 and 1781 prints only on film), Shields 1744; the NLS scan of the Marbhrainn (a cleaner OCR than the Harvard scan taken, but carrying the NLS licence while an unrestricted scan exists); Donlevy on film, O'Gallagher 1877 and 1736, Denn's Pious Miscellany, Brenan (1840, 1864), Reid 1853, Berington 1781; Kingo 1893 (garbled Fraktur) and kb.dk's Kingo of 1833 (Copenhagen, Ditlewsen, reprinted from 1778; the PDF says "Materialet er fri af ophavsret", but its text layer is garbled two-column Fraktur; follow-up), Vídalín (1724-1838, poor OCR), Grundtvig's Udvalgte Skrifter, Brorson 1865 and 1840, Rosenius's other years and his works in Norwegian (`detigudsbudandet00rose`, 1869; `passionsbetragtn00rose`, 1898) and the Swedish life of him (`teckningafcarlo00rosegoog`, 1874; follow-up), the Swedish psalmbook of 1757 (a manuscript), the other Icelandic printings of Pontoppidan's Sannleiki (1764, 1769, 1781; follow-up), Egede's Perlustration of 1729 and the Toronto copy of 1741, Rees 1861, Welsh periodicals (Y Drysorfa, Y Traethodydd, Y Dysgedydd, Seren Gomer) and hymnals; the Abergele chapel history of 1908 and the many cofiannau on Welsh Wikisource (follow-up); the Bulletin de la Société d'histoire vaudoise nos. 1-56 (1884-1930) beyond the three taken, the English Monastier (undated), Gilly 1831, Meille's Beckwith, the Uruguay and America colonies; the Convention Journal of 1910-12, later New Jerusalem Magazines, Bush's Repository; Montgeron's Wellcome and Ottawa copies; Greene's third edition (1889); the Reden in the BSB copy and Otto's 1906 edition, the later impressions of Mackintosh's Christian Faith, the Strauss of 1892, Baur's English Paul, Swing's Ritschl (1901), Wellhausen's Geschichte Israels (1878), Herrmann 1906, Pfleiderer in German, Troeltsch, Harnack's Dogmengeschichte and History of Dogma; the separate BSB scan of Ritschl vol. II (already in the scan of vols. I-II).
- **Not taken, with a reason:** D. M. Phillips's English Evan Roberts on archive.org is a retyped e-text whose notice limits it to private reading; the 1846 "Marbhrainn" scan is a twentieth-century reprint (a postal district in its imprint); the undated Reclam Weihnachtsfeier film carries a copyright notice.
- **Held for 1 January 2027:** Bulletin de la Société d'histoire vaudoise no. 57 (1931). Not open: nos. 58-60 (1932-33).
- **Hosts for a person with a browser:** HathiTrust (the Free Church Acts, record 100722797), digital.nls.uk, the Granada repository digibug.ugr.es (the archbishops' pastorals of 1856 and 1860 against Protestant leaflets), the Deutsches Textarchiv (possibly clean texts of the 1799 Reden and of Strauss), newchristianbiblestudy.org (Hindmarsh), doria.fi (the Finnish Church Law of 1686/87), DIGAR, the National Library of Estonia (the German Kirchen-Gesetz und Ordnung of 1687, https://www.digar.ee/arhiiv/en/raamatud/121708: the download sits behind a terms step and a reCAPTCHA), the National Library of Wales (the Welsh Cyffes Ffydd, Aberystwyth 1824), HathiTrust again (Almeida's História da Igreja em Portugal, Coimbra 1910-, full view per the Online Books Page), the Biblioteca Digital Hispánica (not reached).
- **The Scots Gaelic licence calls rest on archive.org alone.** For the fifteen National Library of Scotland uploads taken on their dates, the search for another scan covered archive.org only; Google Books (its API out of quota) and digital.nls.uk (a human check) were not reached. A person with a browser can check them there.
- **Held for Mark:** nothing. Each licence met was resolved under his rule of 2026-12-04, as above.

### What will need our own English

Every file above in Scots Gaelic, Irish, Welsh, Danish, Swedish, Icelandic, German, French, Italian, Spanish and Portuguese, and the Latin documents in Moran. The poor-OCR files (Buchanan 1773, Skinner, Hughes 1670, the 1742 and 1748 Irish, the Swedish psalmbook, the Passíusálmar, Egede 1741, Balmes 1842-43, Cenáculo, the German Fraktur files) need the page image or a clean scan before a quote is taken. An English text printed before 1931 is also given in modern English when quoted (INTAKE.md).

### The header review (two Opus reviewers, 2026-12-04)

Two Opus reviewers that took no part in the writing split the 188 files and checked every header against its own file: the title page and year at the cited lines, the rights date, two Content-note loci, the last 60 lines for a notice against reproduction, every year from 1931 to 2029 in the body, any Google preamble left in, and the staging loci. They found no false or unsupported title, name, place or date, no file whose kept words are later than 1930, no notice against reproduction and no preamble left in. One finding was blocking under Mark's rule: the 2011 transcriber's insertion "[year]" in Shields's Hind Let Loose was still in the body; it is removed and the header says so (that one line now differs from the host text). The non-blocking findings were corrected: line numbers in the Wodrow vol. IV, Oman and Strauss 1846 headers; the evidence for Gillow vol. IV's year; the description of a running-head "1936" in Cranz; the host record's dates for the author of Methodistiaeth Cymru, which do not fit the prefaces of 1854 and 1856; the lists of later-looking numerals in the Rees, Reid vol. III, Ritschl 1870-74, Strauss 1846 and Glaube 1821 headers; and the staging loci of Butler vol. IV, Schweitzer 1906 and Owen Thomas's Cofiant.

### Follow-up (2026-12-04): what the independent review found, brought in

Eleven files, 725,612 words (counted on the text kept), brought in the way the batch's 188 were: header, registry entry, queue row, and a staging file where an entry covers the date of writing. Each archive.org body was checked byte for byte against a second fresh download. The four Wikisource texts were fetched twice as rendered pages and turned into plain text by one fixed script; the two conversions were identical byte for byte. One file was retired and one renamed.

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| S-19, the Swedish psalmbook | `swedish-psalmbook_den-swenska-psalmboken-swe_stockholm1796.txt` | 1796 (title-page image; the OCR says 1790) | swe | none | The psalms and register of the 1695 book, Stockholm, Langeska Tryckeriet. No licence. OCR fair |
| S-19, the Norwegian Law of 1687 | `christian-v_norske-lov-1687-bk2-dan_mejlaender1883.txt` | 1883 (title page, proofread on Wikisource; image not reached) | dan | none | Title page, Forord, Fortale and Book 2, chapters 1-22, from Norwegian Wikisource. Every page but the title page is unproofread bot OCR (pagequality 1); read the scan before quoting |
| S-20, the Cyffes Ffydd | `calvinistic-methodists-wales_history-constitution-rules-and-confession-of-faith_hughes1827.txt` | 1827 (title page; Introduction January 1827) | eng | `the-welsh-revival-tradition`, context | The earliest English, "a free translation" of the Welsh book of 1823, with the history and rules. Google preamble stripped |
| S-19, Rosenius in English | `rosenius_believer-free-from-the-law_hult1923.txt` | 1923 (copyright line and introduction) | eng | `laestadianism-and-the-nordic-revivals`, tradition | Hult's translation, the first of Rosenius in English. The 2005 deacidification label stripped |
| S-19, Pontoppidan's line in the original | `sverdrup_forklaring-over-luthers-lille-katekisme-efter-pontoppidan-dan_minneapolis1903.txt` | 1903 (title-page image; the OCR loses it) | dan | none | Sverdrup's abridged edition in Dano-Norwegian (the host's "ger" is wrong). Fraktur OCR fair to poor |
| S-19, Pontoppidan in Icelandic | `pontoppidan_sannleike-gudhraedslunnar-isl_kobenhavn1746.txt` | 1746 (title-page image) | isl | none | Pontoppidan's own explanation in Icelandic, Copenhagen 1746. Very poor OCR: a second witness, quoted only from the page images |
| S-20, John Elias in Welsh | `parry-richard-gwalchmai_adgofion-am-john-elias-cym_gee1859.txt` | 1859 (title page as transcribed) | cym | `the-welsh-revival-tradition`, context | Gwalchmai's recollections, Welsh Wikisource, validated |
| S-20, a chapel's own history | `francis-edward_hanes-methodistiaid-calfinaidd-yn-ngwrecsam-cym_1870.txt` | 1870 (Wikisource index; the text ends 18 February 1870) | cym | the same, context | Wrexham's Calvinistic Methodists from about 1769, by a deacon. Validated. The Wikisource editors' seven errata notes removed; the book's own errata kept |
| S-20, the Independents' own history | `williams-william-cromwell_crynodeb-hanes-eglwysi-annibynol-yn-mon-cym_bethesda1862.txt` | 1862 (Wikisource index; "eleni (1862)" in the text) | cym | the same, context | The Anglesey Independents' churches. Not validated on the site. One editors' note removed |
| S-20, Christmas Evans in Welsh | `evans-christmas_marwnad-samuel-breeze-cym_llanidloes1846.txt` | 1846 (title page) | cym | the same, tradition | His elegy for Samuel Breeze (d. 1812). The host's CC BY-SA 4.0 set aside by date after looking for another scan (the other Breeze elegy, `wg35-5-2`, is David Saunders's); the attribution is kept |
| S-02, Hetherington | `hetherington_history-of-the-church-of-scotland_johnstone1842.txt` | 1842 (title-page image, MDCCCXLII) | eng | none | To August 1841. The batch's "first edition of 1843" was a wrong date: this 1842 print is the earliest found. Google preamble stripped |

**The Swedish psalmbook of 1797, retired (finding 1).** Mark's rule sets a site's licence aside only when no other scan or earlier printing is found. Once the unrestricted 1796 printing was in hand, the 1797 file no longer met that rule for the want (the psalm book). Rewriting its Rights line to say "both are held" would have been a fix on a fix: it would keep a licence set aside where the rule no longer allows it. So the 1797 file was moved to `Archive/Retired-Library-Texts/` with a note, its registry entry removed and its queue row marked superseded. What is lost: the gospels and epistles and the church-handbook pieces the 1797 volume also printed. No unrestricted scan of them was found (the archive.org searches are in the search log), and Runeberg's page images of 1797 carry no text.

**Welsh Wikisource pass for S-20 (finding 7).** Searched for Calvinistic Methodist histories, cofiannau, and Independent and Baptist histories. Taken: the Adgofion (the review's lead), one Calvinistic Methodist chapel history (Wrexham, 1870) and one Independent history (Anglesey, 1862), so that two denominations speak in their own Welsh. Located, not taken: the Abergele history of 1908 (another Calvinistic Methodist chapel, later), Joshua Thomas's works (Baptist, era 8), and the many cofiannau of single ministers (Dafydd Rolant, Cadwaladr Jones, Robert Everett, Richard Jones of Llwyngwril and others), which serve people rather than the chapel row. Scope was kept to the row, not to every Welsh text on the host.

**Not done, and why.** DIGAR's Kirchen-Gesetz und Ordnung (1687), the German translation of the Swedish Church Law of 1686: the record says "available in public network", but the download sits behind a terms step and a reCAPTCHA in the viewer, so it is logged for a person. The Welsh Cyffes Ffydd of 1824 is logged for a person at the National Library of Wales. Rosenius in Norwegian and the Swedish life of 1874, the other Icelandic Sannleiki printings and Kingo 1833 are logged as located, not taken.

**Tafel's year (finding 12).** The title page of the first Heft reads "Tübingen, 1824" on the page image (leaf n5), and the bound-in Sammlung von Urkunden reads "1839" on its own (leaf n93). The batch's header argued from the years 1832-38 in the OCR; those in the first Hefte (host lines 3766, 5687) sit in garbled footnotes and are not dates of the volume. The header was rewritten and the file renamed `..._tuebingen1824-1839.txt`, with its registry entry, queue row, staging file and shelf row.

**Danske Lov (finding 13).** Danish Wikisource holds a proofread transcription of Secher's edition of 1911 (Gad), a different edition from the 1891 scan held. The Rights line now names that search and why the 1891 scan is kept.

**Shelf rows (finding 15), by the shelf rule of batches 1 and 6** (the date of writing decides the row; a text goes on its own tradition's entry; `context` is for a book written after the window). The Commission records: only the register of 1650 stays on `the-scottish-reformation-and-kirk` (1560-1650); the registers of 1651 and 1652 and the 1909 introduction wait with no shelf for S-02's era 8 row, as Marsden's letters were split. Schweitzer's two books, written in 1906 within the window of `the-mainline-century-liberal-and-neo-orthodox` (c. 1900-1990), change from `context` to `tradition`, still `needs-ruling`; whether they belong there or on an era 9 row is still the tree's question.

### Independent review (Opus, 2026-12-04)

A fresh Opus reviewer that took no part in the batch searched archive.org, runeberg.org, Wikisource in five languages, kb.dk, DIGAR, Kalliope and the Danish Literature Archive; sampled 30 headers; grepped all 188 bodies for copyright and reproduction lines; read page images of Hughes 1670 and Tafel; and checked the shelf rows against the census windows. Its verdict: **pass with follow-ups.** The rights calls by date hold; no file is dated 1931 or later; later leaves are stripped and named; no invented title, date, office or quote was found. Two parts were weak, as in batch 1: the "not found" list (at least seven items were open), and one licence set aside too early. The follow-up checked each finding for itself before acting.

| # | finding | kind | outcome |
|---|---|---|---|
| 1 | The Swedish psalmbook's CC BY-NC-ND was set aside although the batch had located an unrestricted 1796 printing | blocking | Done: 1796 vendored (title page 1796 read on the image; the OCR says 1790; psalms and register only); the 1797 file retired, not patched, for the reason above |
| 2 | Norske Lov 1687 open on Norwegian Wikisource (Mejlænder 1883), Book 2 chapters 1-22, bot OCR | blocking | Done: title page, Forord, Fortale and Book 2 vendored; the OCR state named (pagequality 1 on every page but the title page). The page images were refused to this client, so the check is two identical fetches |
| 3 | The Swedish Church Law of 1686 open in German on DIGAR (1687) | blocking | Logged for a person: the download is behind a terms step and a reCAPTCHA |
| 4 | The Cyffes Ffydd open in English (London 1827); the Welsh 1824 at NLW | blocking | Done: 1827 vendored, Google preamble stripped; the Welsh print logged for a person |
| 5 | Rosenius in English (1923) open; Norwegian translations and the Swedish life also open | blocking | Done: 1923 vendored (the 2005 library label stripped); the others logged as located |
| 6 | Pontoppidan leads unchecked: (a) Sverdrup's Dano-Norwegian Forklaring 1903 (host says "ger"); (b) the Icelandic Sannleiki 1746 and later printings | blocking | Done: (a) vendored as dan, the year 1903 and "Forkortet udgave" read on the title-page image; (b) the 1746 vendored as a very-poor-OCR second witness (title page read on the image), the later printings logged |
| 7 | Welsh Wikisource not searched; it holds Adgofion am John Elias (1859) and chapel histories | blocking | Done: the Adgofion and two chapel histories vendored; the pass and its scope recorded above |
| 8 | Christmas Evans's Welsh elegy (Llanidloes 1846, Cardiff, CC BY-SA 4.0) | non-blocking | Done: vendored after looking for another scan; the "not found" line corrected |
| 9 | Kingo 1833 on kb.dk, free of copyright, garbled OCR | non-blocking | Confirmed (the PDF fetched and its text layer read) and logged as located, not taken |
| 10 | Hetherington's 1842 edition open | non-blocking | Done: vendored; the batch's "1843" corrected |
| 11 | Almeida on HathiTrust missing from the hosts for a person; the other not-found items confirmed | non-blocking | Done: added |
| 12 | Tafel's year readable: Heft 1 1824, the Urkunden about 1839 | non-blocking | Done: both read on the images (1824, and 1839 exactly); header rewritten, file renamed with its registry entry, queue row, staging file and shelf row |
| 13 | The Danske Lov "looked deeper" thin; da.wikisource holds Secher 1911 | non-blocking | Done: the Rights line names the search and why the 1891 scan is kept |
| 14 | The Scots Gaelic licence calls rest on archive.org alone | non-blocking | Done: said under the hosts for a person |
| 15 | Shelf: the Commission records of 1650-52 past the Kirk window; Schweitzer as `context` within his window | non-blocking | Done: only the 1650 register stays on the Kirk entry; Schweitzer's rows changed to `tradition`, both still needs-ruling |
| 16-18 | Reproduction notices, dates and stripping, and invented claims: pass | — | None needed |

## Eras 7 to 9 sweep, batch 4 (2026-12-04): Western, Southern and Northern Europe, era 7

158 files, 34,747,656 words (counted on the host text kept), for the era 7 Europe candidates of the sweep's merged record: S-03, S-06, S-07, S-14 (its era 7 part), S-27, S-31, S-32, S-44, S-48, S-50, S-52, S-59, S-66, S-67, S-68, S-76, S-90, S-91 and S-92. S-60 and S-65 already had their sources; S-70 asks for none. Mark's charter: "load sorces into the library, we are completing for both church in conversation and church family tree build the library entries like the current library is populated." The search record, the hosts reached and the checks are in `Build/Ministry/Operations/Audits/2026-12-04_library-eras7-9-batch4/Search_Log.md`.

**Mark's rules, as carried out.** An open source in any language is a primary source: 100 of the 158 files are in a language other than English or carry one beside it (Latin 24 alone and more with German, Greek, Italian or English; German 17; French 14; Italian 11; Spanish 9; Irish 10, six of them with English; Welsh 3; Low German 2). The date is read from the title page; where the scan has no legible title leaf or year, the header says so and gives the host record's year. Every file was published before 1931; the latest is Cuthbert's Capuchins (December 1928) and Bremond's English vol. I (1928). Later matter is stripped and named in each header: Google preambles, the Munich Digitization Center's catalogue blocks, a pasted newspaper review in Nichols vol. 3, and the printer's colophon of the 1970 Madrid facsimile from which the Biblia del Oso scan was made. Host banners and library stamps are left in place, as INTAKE.md allows. Each body was checked byte for byte against a second fresh download from the host.

**Already held, so not taken again.** Five of the items the search found came into the Library with batch 3 while this batch ran: Spicilegium Ossoriense series 1-3 (`moran_spicilegium-ossoriense-v1_1874.txt`, `-v2_1878.txt`, `-v3_1884.txt`), Reid's History vol. 1 (`reid_history-of-the-presbyterian-church-in-ireland-v1_killen1867.txt`) and Menéndez Pelayo's Heterodoxos vol. II (`menendez-pelayo_historia-de-los-heterodoxos-espanoles-t2-spa_1880.txt`). This batch's copies were withdrawn before the push, and its era 7 shelf rows were added to those files' staging: the Spicilegium documents before 1650 on `the-tridentine-church`, Reid on the Scottish Kirk (context), Menéndez Pelayo on the Tridentine Church (context). Schaff's Creeds vol. III was held only as an extract of the Gallican Confession (`schaff_gallican-confession-fra-eng_1877.txt`), so the whole volume, with the Irish Articles of 1615, is vendored here and the extract left as it is. Cornelius's Berichte der Augenzeugen (1853) had a queue row marked "not-yet-downloaded" from October; it is vendored now and that row moved to "downloaded".

**Shelves.** None of these candidates is on the tree, so every staging row is `needs-ruling` on the nearest entry that covers the date of writing: the Tridentine Church for the Catholic texts (the friars, Salamanca, Galileo, Neri, Erasmus, the French school, Catholic Ireland, the Seville confraternity), the Reformed cities for Heidelberg, Bucer and the Spanish exiles, the English Reformation for the Church of Ireland, Wales and the English Paraphrases, the Scottish Kirk for the Ulster Presbyterians, recusant English Catholicism for Mary Ward, Puritanism for the radicals of 1647-1649, the Anabaptists for Münster, the Wittenberg entry for Chemnitz, the Twelve Articles and Müntzer, the Scandinavian kingdoms for the Swedish side of the war, and Martin Luther's entry for Erasmus's Diatribe and the pamphlets that answered Luther. Books written after an entry's window are `context`. Lutheran texts written after 1580 (Gerhard, Paul Gerhardt, the war chronicles, Andreae) and Erasmus's writings before 1517 have no row, because no entry covers their date (S-03 is ruled a row to 1650 that does not exist yet).

### S-03: Lutheran Orthodoxy and the Thirty Years' War in the German lands (15 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `andreae-johann-valentin_vita-ab-ipso-conscripta-lat_rheinwald1849.txt` | 1849 | lat | 59,748 | no shelf |
| `cervinus-johannes_wetterfelder-chronik-1608-1654-deu_solms-laubach-matthaei1882.txt` | 1882 | deu | 155,460 | no shelf |
| `chemnitz-bogislav-philipp_koeniglich-schwedischen-in-teutschland-gefuehrten-kriegs-ander-theil-deu_1653.txt` | 1653 | deu | 578,917 | scandinavian-reformation-kingdoms |
| `chemnitz-martin_discoverie-and-batterie-of-the-great-fort-of-unwritten-traditions_purfoot1582.txt` | 1582 | eng | 47,092 | lutheran-wittenberg-and-its-congregations, the-english-reformation-and-elizabethan-settleme |
| `chemnitz-martin_examen-concilii-tridentini-deu_bendixen1884.txt` | 1884 | deu | 176,829 | lutheran-wittenberg-and-its-congregations |
| `chemnitz-martin_examen-concilii-tridentini-lat_preuss1861.txt` | 1861 | lat | 887,750 | lutheran-wittenberg-and-its-congregations |
| `friesenegger_tagebuch-von-erling-und-heiligenberg-1627-1648-deu_1833.txt` | 1833 | deu | 38,536 | the-tridentine-church |
| `gerhard-johann_loci-theologici-front-matter-and-vita-lat_preuss1863.txt` | 1863 | lat | 19,130 | no shelf |
| `gerhard-johann_loci-theologici-t1-lat_preuss1863.txt` | 1863 | lat | 566,839 | no shelf |
| `gerhard-johann_meditationes-sacrae-lat_1633.txt` | 1633 | lat | 35,136 | no shelf |
| `gerhard-johann_sacred-meditations_heisler1896.txt` | 1896 | eng | 70,638 | no shelf |
| `gerhardt-paul_gedichte-deu_goedeke1877.txt` | 1877 | deu | 83,831 | no shelf |
| `gerhardt-paul_spiritual-songs_kelly1867.txt` | 1867 | eng | 47,001 | no shelf |
| `gustavus-adolphus_causes-for-which-he-is-constrained-to-move-into-germany_butter-bourne1631.txt` | 1631 | eng | 3,620 | scandinavian-reformation-kingdoms |
| `walther-johann-jakob_strassburg-im-dreissigjaehrigen-kriege-chronik-deu_reuss1879.txt` | 1879 | deu | 23,995 | no shelf |

### S-48: the Peace of Westphalia, 1648 (5 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `bullarium-romanum_taurinensis-t15-urban-viii-innocent-x-with-zelo-domus-dei-lat_1868.txt` | 1868 | lat | 436,668 | the-tridentine-church |
| `general-collection-of-treatys-v1-with-treaty-of-munster-1648_knapton1732.txt` | 1732 | eng | 190,872 | the-tridentine-church |
| `westphalia_friedens-schluss-zu-muenster-deu_heyll-fischer1648.txt` | 1648 | deu | 18,459 | the-tridentine-church |
| `westphalia_friedens-schluss-zu-osnabrueck-deu_heyll-fischer1648.txt` | 1648 | deu | 25,750 | the-reformed-cities-zurich-and-geneva, the-tridentine-church |
| `zeumer_quellensammlung-zur-geschichte-der-deutschen-reichsverfassung-with-instrumentum-pacis-osnabrugensis-lat-deu_2nd-ed1913.txt` | 1913 | lat-deu | 361,361 | the-reformed-cities-zurich-and-geneva, the-tridentine-church |

### S-50: the Peasants' War of 1525 and the Twelve Articles (5 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `baumann-franz-ludwig_die-zwoelf-artikel-der-oberschwaebischen-bauern-1525-deu_koesel1896.txt` | 1896 | deu | 56,421 | lutheran-wittenberg-and-its-congregations, the-anabaptist-movements |
| `enders_aus-dem-kampf-der-schwaermer-gegen-luther-with-muentzer-schutzrede-deu_niemeyer1893.txt` | 1893 | deu | 25,662 | lutheran-wittenberg-and-its-congregations, martin-luther |
| `goetze_die-zwoelf-artikel-der-bauern-1525-in-historische-vierteljahrschrift-v5-deu_1902.txt` | 1902 | deu | 358,809 | lutheran-wittenberg-and-its-congregations, the-anabaptist-movements |
| `pennsylvania_translations-and-reprints-from-the-original-sources-v2-with-twelve-articles_robinson-whitcomb.txt` | 1908 | eng | 95,487 | lutheran-wittenberg-and-its-congregations, the-anabaptist-movements |
| `seidemann_thomas-muenzer-eine-biographie-with-urkunden-deu_arnold1842.txt` | 1842 | deu | 59,806 | lutheran-wittenberg-and-its-congregations |

### S-76: John of Leiden and the Kingdom of Münster (5 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `cornelius_berichte-der-augenzeugen-ueber-das-muensterische-wiedertaeuferreich-with-gresbeck-deu_1853.txt` | 1853 | deu | 195,072 | the-anabaptist-movements |
| `kerssenbroch_anabaptistici-furoris-historica-narratio-v1-lat_detmer1900.txt` | 1900 | lat-deu | 288,661 | the-anabaptist-movements |
| `kerssenbroch_anabaptistici-furoris-historica-narratio-v2-lat_detmer1899.txt` | 1899 | lat | 239,144 | the-anabaptist-movements |
| `rothmann_restitution-rechter-und-gesunder-christlicher-lehre-gml_niemeyer1888.txt` | 1888 | gml | 41,707 | the-anabaptist-movements |
| `rothmann_zwei-schriften-bekentnisse-van-beyden-sacramenten-gml_detmer-krumbholtz1904.txt` | 1904 | gml-deu | 68,507 | the-anabaptist-movements |

### S-32: the Heidelberg Catechism, 1563 (7 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `mueller-ef-karl_bekenntnisschriften-der-reformierten-kirche-with-heidelberger-katechismus-1563-deu-lat_deichert1903.txt` | 1903 | deu-lat | 488,988 | the-reformed-cities-zurich-and-geneva |
| `niemeyer_collectio-confessionum-in-ecclesiis-reformatis-with-catechesis-palatina-lat-deu_klinkhardt1840.txt` | 1840 | lat-deu | 420,896 | the-reformed-cities-zurich-and-geneva |
| `olevian_das-man-in-der-kirchen-zu-heidelberg-abendmahl-deu_1575.txt` | 1575 | deu | 11,440 | the-reformed-cities-zurich-and-geneva |
| `olevian_exposition-of-the-symbole-of-the-apostles_fielde1581.txt` | 1581 | eng | 69,859 | the-reformed-cities-zurich-and-geneva |
| `ursinus_commentary-on-the-heidelberg-catechism_williard1852.txt` | 1852 | eng | 430,738 | the-reformed-cities-zurich-and-geneva |
| `ursinus_doctrinae-christianae-compendium-lat_thomas1585.txt` | 1585 | lat | 206,751 | the-reformed-cities-zurich-and-geneva |
| `ursinus_summe-of-christian-religion_parry-barnes1591.txt` | 1591 | eng | 458,561 | the-english-reformation-and-elizabethan-settleme, the-reformed-cities-zurich-and-geneva |

### S-67: Martin Bucer (3 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `bucer_grund-und-ursach-der-neuerungen-zu-strassburg-deu_koepfel1524.txt` | 1524 | deu | 43,312 | the-reformed-cities-zurich-and-geneva |
| `bucer_judgement-of-martin-bucer-concerning-divorce-in-milton-doctrine-and-discipline-of-divorce_1820.txt` | 1820 | eng | 125,434 | the-english-reformation-and-elizabethan-settleme, the-reformed-cities-zurich-and-geneva |
| `bucer_treatise-how-christian-mens-almose-ought-to-be-distributed_1557.txt` | 1557 | eng | 6,420 | the-english-reformation-and-elizabethan-settleme |

### S-59: Erasmus of Rotterdam (20 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `erasmus_colloquia-familiaria-et-encomium-moriae-lat_holtze1888-1892.txt` | 1892 | lat | 225,965 | the-tridentine-church |
| `erasmus_colloquies-v1_bailey-johnson1878.txt` | 1878 | eng | 160,712 | the-tridentine-church |
| `erasmus_colloquies-v2_bailey-johnson1878.txt` | 1878 | eng | 158,759 | the-tridentine-church |
| `erasmus_complaint-of-peace-querela-pacis_open-court1917.txt` | 1917 | eng | 23,460 | the-tridentine-church |
| `erasmus_de-libero-arbitrio-diatribe-lat_von-walter1910.txt` | 1910 | lat | 42,412 | martin-luther, the-tridentine-church |
| `erasmus_enchiridion-militis-christiani-manual-of-the-christian-knight_methuen1905.txt` | 1905 | eng | 80,744 | no shelf |
| `erasmus_epistles-v1_nichols1901.txt` | 1901 | eng | 248,026 | no shelf |
| `erasmus_epistles-v2_nichols1904.txt` | 1904 | eng | 246,524 | no shelf |
| `erasmus_epistles-v3_nichols1917.txt` | 1917 | eng | 169,842 | the-tridentine-church |
| `erasmus_novum-testamentum-omne-grc-lat_froben1519.txt` | 1519 | grc-lat | 380,840 | the-tridentine-church |
| `erasmus_opus-epistolarum-t1-1484-1514-lat_allen1906.txt` | 1906 | lat | 297,599 | no shelf |
| `erasmus_opus-epistolarum-t2-1514-1517-lat_allen1910.txt` | 1910 | lat | 285,536 | no shelf |
| `erasmus_opus-epistolarum-t3-1517-1519-lat_allen1913.txt` | 1913 | lat | 311,547 | the-tridentine-church |
| `erasmus_opus-epistolarum-t4-1519-1521-lat_allen1922.txt` | 1922 | lat | 357,219 | the-tridentine-church |
| `erasmus_opus-epistolarum-t5-1522-1524-lat_allen1924.txt` | 1924 | lat | 355,193 | the-tridentine-church |
| `erasmus_opus-epistolarum-t6-1525-1527-lat_allen1926.txt` | 1926 | lat | 282,288 | the-tridentine-church |
| `erasmus_opus-epistolarum-t7-1527-1528-lat_allen1928.txt` | 1928 | lat | 297,890 | the-tridentine-church |
| `erasmus_paraphrase-upon-the-new-testament-first-tome_udall-whitchurch1548.txt` | 1548 | eng | 830,126 | the-english-reformation-and-elizabethan-settleme |
| `erasmus_paraphrase-upon-the-new-testament-second-tome_whitchurch1549.txt` | 1549 | eng | 433,046 | the-english-reformation-and-elizabethan-settleme |
| `erasmus_praise-of-folly_wilson-allen1913.txt` | 1913 | eng | 44,456 | no shelf |

### S-52: Italian evangelism and the Benefit of Christ, 1543 (12 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `benrath_bernardino-ochino-of-siena_zimmern1876.txt` | 1876 | eng | 122,581 | the-tridentine-church |
| `colonna-vittoria_carteggio-ita_ferrero-mueller-tordi1892.txt` | 1892 | ita | 155,740 | the-tridentine-church |
| `manzoni_estratto-del-processo-di-pietro-carnesecchi-in-miscellanea-di-storia-italiana-t10-ita_1870.txt` | 1870 | ita | 247,864 | the-tridentine-church |
| `ochino_sermons_argentyne-scoloker1548.txt` | 1548 | eng | 12,282 | the-english-reformation-and-elizabethan-settleme, the-tridentine-church |
| `paladino_opuscoli-e-lettere-di-riformatori-italiani-v1-beneficio-di-cristo-ita_laterza1913.txt` | 1913 | ita | 96,027 | the-tridentine-church |
| `paladino_opuscoli-e-lettere-di-riformatori-italiani-v2-ita_laterza1927.txt` | 1927 | ita | 84,230 | the-tridentine-church |
| `paleario_benefit-of-christs-death-ita-fra-eng_babington1855.txt` | 1855 | ita-fra-eng | 94,541 | the-tridentine-church |
| `valdes-juan_alfabeto-christiano-ita-eng_wiffen1861.txt` | 1861 | eng | 68,875 | the-tridentine-church |
| `valdes-juan_cento-e-dieci-divine-considerazioni-ita_boehmer1860.txt` | 1860 | ita | 157,476 | the-tridentine-church |
| `valdes-juan_ziento-i-diez-consideraziones-spa_usoz1862.txt` | 1862 | spa | 118,661 | the-tridentine-church |
| `vermigli_common-places_marten1583.txt` | 1583 | eng | 511,185 | the-english-reformation-and-elizabethan-settleme, the-reformed-cities-zurich-and-geneva |
| `wiffen_life-and-writings-of-juan-de-valdes-with-cx-considerations_betts1865.txt` | 1865 | eng | 222,800 | the-tridentine-church |

### S-31: Galileo and the Roman Inquisition, 1616-1633 (7 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `fahie_galileo-his-life-and-work_1903.txt` | 1903 | eng | 133,511 | the-tridentine-church |
| `galileo_dialogo-sopra-i-due-massimi-sistemi-ita_landini1632.txt` | 1632 | ita | 204,781 | the-tridentine-church |
| `galileo_opere-v19-documenti-processo-ita-lat_favaro1907.txt` | 1907 | ita-lat | 256,421 | the-tridentine-church |
| `galileo_opere-v5-lettera-a-madama-cristina-ita_favaro1895.txt` | 1895 | ita | 149,461 | the-tridentine-church |
| `galileo_opere-v7-dialogo-dei-massimi-sistemi-ita_favaro1897.txt` | 1897 | ita | 276,431 | the-tridentine-church |
| `galileo_systeme-of-the-world-and-letter-to-christina_salusbury1661.txt` | 1661 | eng | 341,877 | the-tridentine-church |
| `von-gebler_galileo-galilei-and-the-roman-curia_sturge1879.txt` | 1879 | eng | 149,524 | the-tridentine-church |

### S-66: Philip Neri and the Roman Oratory (4 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `bacci_life-of-st-philip-neri-v1_antrobus1902.txt` | 1902 | eng | 119,890 | the-tridentine-church |
| `bacci_life-of-st-philip-neri-v2-with-letters_antrobus1902.txt` | 1902 | eng | 131,737 | the-tridentine-church |
| `bacci_vita-del-b-filippo-neri-ita_brugiotti1622.txt` | 1622 | ita | 125,325 | the-tridentine-church |
| `capecelatro_vita-di-s-filippo-neri-v1-with-letters-ita_1889.txt` | 1889 | ita | 167,507 | the-tridentine-church |

### S-06: the Franciscans after 1517, with the Capuchin reform (6 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `boverius_annales-des-freres-mineurs-capucins-t1-fra_caluze1675.txt` | 1675 | fra | 678,956 | the-tridentine-church |
| `boverius_annales-minorum-capucinorum-t1-lat_landry1632.txt` | 1632 | lat | 667,572 | the-tridentine-church |
| `cuthbert_capuchins-contribution-to-the-history-of-the-counter-reformation-v1_1928.txt` | 1928 | eng | 95,279 | the-tridentine-church |
| `cuthbert_capuchins-contribution-to-the-history-of-the-counter-reformation-v2_1928.txt` | 1928 | eng | 91,193 | the-tridentine-church |
| `osuna_tercer-abecedario-espiritual-in-escritores-misticos-espanoles-t1-spa_mir1911.txt` | 1911 | spa | 552,827 | the-tridentine-church |
| `wadding_annales-minorum-t16-1517-1540-lat_fonseca1736.txt` | 1736 | lat | 406,621 | the-tridentine-church |

### S-07: the Dominicans after 1517 and the School of Salamanca (6 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `cano-melchor_de-locis-theologicis-lat_gastius1563.txt` | 1563 | lat | 225,855 | the-tridentine-church |
| `luis-de-granada_obras-t1-guia-de-pecadores-bae6-spa_rivadeneyra1848.txt` | 1848 | spa | 924,113 | the-tridentine-church |
| `soto-domingo_de-iustitia-et-iure-lat_portonariis1553.txt` | 1553 | lat | 513,628 | the-tridentine-church |
| `vitoria_de-indis-et-de-iure-belli-relectiones-lat-eng_nys-bate1917.txt` | 1917 | eng-lat | 190,409 | new-spain-and-andes-mission-born-christianity, the-tridentine-church |
| `vitoria_relecciones-teologicas-t1-spa_torrubiano1917.txt` | 1917 | spa | 113,673 | new-spain-and-andes-mission-born-christianity, the-tridentine-church |
| `vitoria_relectiones-theologicae-xii-lat_boyer1557.txt` | 1557 | lat | 180,521 | new-spain-and-andes-mission-born-christianity, the-tridentine-church |

### S-90: the Spanish Protestants and the Bible of the Bear (7 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `gonsalvius-montanus_discovery-and-playne-declaration-of-the-inquisition-of-spayne_day1568.txt` | 1568 | eng | 85,365 | the-reformed-cities-zurich-and-geneva |
| `gonsalvius-montanus_sanctae-inquisitionis-hispanicae-artes-lat_1567.txt` | 1567 | lat | 64,510 | the-reformed-cities-zurich-and-geneva, the-tridentine-church |
| `gonzalez-de-montes_artes-de-la-inquisicion-espanola-reformistas-antiguos-v5-spa_usoz1851.txt` | 1851 | spa | 116,507 | the-reformed-cities-zurich-and-geneva, the-tridentine-church |
| `reina_biblia-del-oso-with-amonestacion-spa_1569.txt` | 1569 | spa | 1,077,752 | the-reformed-cities-zurich-and-geneva |
| `schaefer-ernst_beitraege-zur-geschichte-des-spanischen-protestantismus-v2-sevilla-deu-spa_1902.txt` | 1902 | deu-spa | 147,913 | the-reformed-cities-zurich-and-geneva, the-tridentine-church |
| `schaefer-ernst_beitraege-zur-geschichte-des-spanischen-protestantismus-v3-valladolid-deu-spa_1902.txt` | 1902 | deu-spa | 377,737 | the-reformed-cities-zurich-and-geneva, the-tridentine-church |
| `valera-cipriano_dos-tratados-del-papa-i-de-la-misa-reformistas-antiguos-v6-spa_usoz1851.txt` | 1851 | spa | 216,770 | the-reformed-cities-zurich-and-geneva |

### S-91: the Black confraternities of Lisbon and Seville (2 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `bermejo-y-carballo_glorias-religiosas-de-sevilla-spa_1882.txt` | 1882 | spa | 185,743 | the-tridentine-church |
| `ortiz-de-zuniga_annales-eclesiasticos-y-seculares-de-sevilla-spa_1677.txt` | 1677 | spa | 637,555 | the-tridentine-church |

### S-14: Ireland's churches, 1517-1650 (23 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `adair-patrick_true-narrative-of-the-presbyterian-church-in-ireland-1623-1670_killen1866.txt` | 1866 | eng | 117,723 | the-scottish-reformation-and-kirk |
| `blair-robert_life-autobiography-1593-1636_mcrie1848.txt` | 1848 | eng | 271,580 | the-scottish-reformation-and-kirk |
| `church-of-ireland_articles-of-religion-1615_franckton1615.txt` | 1615 | eng | 8,942 | the-english-reformation-and-elizabethan-settleme |
| `four-masters_annals-of-the-kingdom-of-ireland-v5-1501-1588-gle-eng_odonovan1856.txt` | 1856 | gle-eng | 291,020 | the-tridentine-church |
| `four-masters_annals-of-the-kingdom-of-ireland-v6-1589-1616-gle-eng_odonovan1856.txt` | 1856 | gle-eng | 327,883 | the-tridentine-church |
| `hickson_ireland-in-the-seventeenth-century-irish-massacres-of-1641-2-v1_1884.txt` | 1884 | eng | 185,889 | the-english-reformation-and-elizabethan-settleme, the-tridentine-church |
| `hickson_ireland-in-the-seventeenth-century-irish-massacres-of-1641-2-v2_1884.txt` | 1884 | eng | 167,446 | the-english-reformation-and-elizabethan-settleme, the-tridentine-church |
| `irish-bible_tiomna-nuadh-new-testament-gle_o-domhnaill-franckton1602.txt` | 1602 | gle | 221,674 | the-english-reformation-and-elizabethan-settleme |
| `keating_eochair-sgiath-an-aifrinn-explanatory-defence-of-the-mass-gle_obrien1898.txt` | 1898 | gle | 63,856 | the-tridentine-church |
| `keating_foras-feasa-ar-eirinn-history-of-ireland-v1-gle-eng_comyn1902.txt` | 1902 | gle-eng | 101,352 | the-tridentine-church |
| `keating_foras-feasa-ar-eirinn-history-of-ireland-v2-gle-eng_dinneen1908.txt` | 1908 | gle-eng | 145,243 | the-tridentine-church |
| `keating_foras-feasa-ar-eirinn-history-of-ireland-v3-gle-eng_dinneen1908.txt` | 1908 | gle-eng | 131,911 | the-tridentine-church |
| `keating_foras-feasa-ar-eirinn-history-of-ireland-v4-gle-eng_dinneen1914.txt` | 1914 | gle-eng | 202,161 | the-tridentine-church |
| `keating_tri-bior-ghaoithe-an-bhais-gle_atkinson1890.txt` | 1890 | gle | 206,307 | the-tridentine-church |
| `o-kearney_aibidil-gaoidheilge-and-caiticiosma-gle_1571.txt` | 1571 | gle | 9,221 | the-english-reformation-and-elizabethan-settleme |
| `osullivan-beare_historiae-catholicae-iberniae-compendium-lat_kelly1850.txt` | 1850 | lat | 152,476 | the-tridentine-church |
| `osullivan-beare_ireland-under-elizabeth_byrne1903.txt` | 1903 | eng | 93,210 | the-tridentine-church |
| `rinuccini_embassy-in-ireland-1645-1649_hutton1873.txt` | 1873 | eng | 229,441 | the-tridentine-church |
| `rinuccini_nunziatura-in-irlanda-1645-1649-ita_aiazzi1844.txt` | 1844 | ita | 236,995 | the-tridentine-church |
| `tweedie_select-biographies-v1-with-life-of-john-livingstone_wodrow1845.txt` | 1845 | eng | 188,231 | the-scottish-reformation-and-kirk |
| `ussher_whole-works-v3-answer-to-a-challenge-made-by-a-jesuit_elrington1864.txt` | 1864 | eng | 242,737 | the-english-reformation-and-elizabethan-settleme |
| `ussher_whole-works-v4-discourse-of-the-religion-anciently-professed-by-the-irish_elrington1864.txt` | 1864 | eng | 183,774 | the-english-reformation-and-elizabethan-settleme |
| `schaff_creeds-of-christendom-v3-evangelical-protestant-creeds_1877.txt` | 1877 | eng | 347,754 | the-english-reformation-and-elizabethan-settleme |

### S-44: the Welsh Bible, 1588 (5 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `bowen_statutes-of-wales-with-act-for-the-welsh-bible-1563_1908.txt` | 1908 | eng | 167,025 | the-english-reformation-and-elizabethan-settleme |
| `llewelyn_historical-account-of-the-welsh-versions-of-the-bible-with-dedications_hett1768.txt` | 1768 | eng | 20,014 | the-english-reformation-and-elizabethan-settleme |
| `salesbury_kynniver-llith-a-ban-cym_crowley1551.txt` | 1551 | cym | 65,202 | the-english-reformation-and-elizabethan-settleme |
| `salesbury_testament-newydd-1567-cym_denham1567.txt` | 1567 | cym | 217,174 | the-english-reformation-and-elizabethan-settleme |
| `salesbury_testament-newydd-reprint-with-davies-epistol-cym_caernarfon1850.txt` | 1850 | cym | 236,754 | the-english-reformation-and-elizabethan-settleme |

### S-68: Mary Ward and the English Ladies (4 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `chambers-mary-catharine-elizabeth_life-of-mary-ward-v1_coleridge1882.txt` | 1882 | eng | 163,765 | recusant-english-catholicism |
| `chambers-mary-catharine-elizabeth_life-of-mary-ward-v2_coleridge1885.txt` | 1885 | eng | 180,657 | recusant-english-catholicism |
| `leitner_geschichte-der-englischen-fraeulein-deu_manz1869.txt` | 1869 | deu | 303,841 | recusant-english-catholicism |
| `unterberg_kurtzer-begriff-des-lebens-maria-von-ward-deu_klugheimer1735.txt` | 1735 | deu | 23,103 | recusant-english-catholicism |

### S-92: the radical sects of the English Revolution (5 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `berens_digger-movement-in-the-days-of-the-commonwealth_1906.txt` | 1906 | eng | 99,703 | puritanism |
| `coppe_second-fiery-flying-roule_1649.txt` | 1649 | eng | 8,749 | puritanism |
| `firth_clarke-papers-v1-putney-debates_camden1891.txt` | 1891 | eng | 188,594 | puritanism |
| `gardiner_constitutional-documents-of-the-puritan-revolution-1625-1660_3rd-ed1906.txt` | 1906 | eng | 206,482 | puritanism |
| `winstanley_new-law-of-righteousnes_calvert1649.txt` | 1649 | eng | 45,339 | puritanism |

### S-27: the French school of spirituality (17 files)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `abelly_vie-de-s-vincent-de-paul-t1-fra_gaume1891.txt` | 1891 | fra | 166,971 | the-tridentine-church |
| `abelly_vie-de-s-vincent-de-paul-t2-fra_gaume1891.txt` | 1891 | fra | 234,690 | the-tridentine-church |
| `abelly_vie-de-s-vincent-de-paul-t3-fra_gaume1891.txt` | 1891 | fra | 242,647 | the-tridentine-church |
| `berulle_oeuvres-completes-fra_migne1856.txt` | 1856 | fra | 998,066 | the-tridentine-church |
| `bremond_histoire-litteraire-du-sentiment-religieux-t3-ecole-francaise-fra_1923.txt` | 1923 | fra | 276,482 | the-tridentine-church |
| `bremond_literary-history-of-religious-thought-in-france-v1-devout-humanism_montgomery1928.txt` | 1928 | eng | 192,248 | the-tridentine-church |
| `chaugy_memoires-sur-la-vie-de-sainte-chantal-fra_plon1874.txt` | 1874 | fra | 193,464 | the-tridentine-church |
| `francis-de-sales_introduction-to-a-devoute-life_yakesley1613.txt` | 1613 | eng | 124,208 | the-tridentine-church |
| `francis-de-sales_oeuvres-t11-lettres-v1-1585-1598-fra_annecy1900.txt` | 1900 | fra | 174,073 | the-tridentine-church |
| `francis-de-sales_oeuvres-t3-introduction-a-la-vie-devote-fra_annecy1893.txt` | 1893 | fra | 218,844 | the-tridentine-church |
| `francis-de-sales_oeuvres-t4-traitte-de-l-amour-de-dieu-v1-fra_annecy1894.txt` | 1894 | fra | 155,128 | the-tridentine-church |
| `jane-de-chantal_lettres-t1-1606-1621-fra_plon1877.txt` | 1877 | fra | 206,643 | the-tridentine-church |
| `jane-de-chantal_selected-letters_visitation-harrow1918.txt` | 1918 | eng | 67,426 | the-tridentine-church |
| `olier_oeuvres-completes-fra_migne1856.txt` | 1856 | fra | 662,399 | the-tridentine-church |
| `vincent-de-paul_correspondance-entretiens-documents-t1-1607-1639-fra_coste1920.txt` | 1920 | fra | 210,458 | the-tridentine-church |
| `vincent-de-paul_correspondance-entretiens-documents-t9-entretiens-aux-filles-de-la-charite-fra_coste1923.txt` | 1923 | fra | 231,488 | the-tridentine-church |
| `wilson-r-f_life-of-s-vincent-de-paul-with-letters_1873.txt` | 1873 | eng | 88,476 | the-tridentine-church |

### Original-language sources: found, and searched for and not found

| candidate | found in the original language | searched for and not found |
|---|---|---|
| S-03 | Gerhard's Loci (Latin) and Meditationes (Latin); Chemnitz's Examen (Latin, and German); Paul Gerhardt (German); the Wetterfeld and Strasbourg chronicles and Friesenegger's diary (German); Andreae's Vita (Latin); Bogislav Chemnitz (German) | Chemnitz's Loci theologici, located but not taken (see the follow-up below); Heberle's Zeytregister in a print before 1931; a Latin print of the Swedish manifesto of 1630; Bogislav Chemnitz part I (1648); Andreae's German autobiography of 1799 |
| S-48 | the Osnabrück and Münster instruments in Latin (Zeumer) and in German prints of 1648; Zelo domus Dei (Latin); the Osnabrück instrument in a Latin print of 1648 (Vienna, Cosmerovius; vendored by the follow-up) | Adami's Relatio historica, located at SLUB Dresden as page images only (follow-up); Chigi; Zeumer's first edition (1904); an English Osnabrück treaty before 1931 |
| S-50 | the Twelve Articles in German (Götze, Baumann); Müntzer's Schutzrede and letters (German, Latin) | Müntzer's Fürstenpredigt: the Allstedt print of 1524 is at ULB Halle, for a person in a browser (follow-up); Böhmer and Kirn's Briefwechsel is 1931 and waits |
| S-76 | Kerssenbroch (Latin); Gresbeck and Rothmann (Low German) | none of the wants |
| S-32 | the Catechism in German and Latin of 1563; Ursinus (Latin); Olevian (German) | Olevian's Vester Grund and De substantia foederis; Parry's 1645 edition |
| S-67 | Grund und Ursach (German, 1524) | De regno Christi (Basel 1557) and Scripta Anglicana (1577) are open on e-rara.ch as page images only, with no text layer this client can take; Von der waren Seelsorge (1538) |
| S-59 | the Novum Testamentum of 1519 (Greek and Latin); De libero arbitrio, the Colloquia and the Moriae encomium (Latin); Allen's Latin letters vols. I-VII | the 1516 Novum Instrumentum (e-rara.ch, page images only); an English De libero arbitrio before 1931; the Dutch translations are ProQuest scans with a copyright line on every page |
| S-52 | the Beneficio (Italian, with the French of 1551); Valdés (Italian, Spanish); Colonna, Carnesecchi's trial, Ochino, Paleario, Morata (Italian, Latin) | a scan of the Venice print of 1543 (Babington's facsimile used); Valdés's Diálogo de doctrina cristiana, located in Bataillon's facsimile of 1925 at HathiTrust, for a person in a browser (follow-up); the first edition of Colonna's Carteggio (1889); Ochino's prints of 1540-1542 |
| S-31 | the Dialogo (1632 and Favaro), the trial record and the Letter to Christina (Italian, Latin) | none of the wants |
| S-66 | Bacci 1622 and Philip's letters (Italian) | Faber's 1847 vol. 2 of Bacci; a separate edition of Philip's letters; the canonization process in print |
| S-06 | Boverius (Latin, 1632; French, 1675); Wadding XVI (Latin); Osuna (Spanish) | the Capuchin chronicles of Bernardino da Colpetrazzo and Mattia da Salò; a life of Matteo da Bascio; Ochino's Dialogi of 1540; Wadding's Quaracchi volume XVI is 1933 and not open |
| S-07 | Vitoria (Latin 1557 and 1917, Spanish 1917); Soto, Cano (Latin); Luis de Granada (Spanish) | Carranza's Comentarios sobre el catechismo (1558); Alberto da Castello's Rosario of 1521 |
| S-90 | the Biblia del Oso with the Amonestación (Spanish); Montes (Latin, Spanish); Valera; the Inquisition's Seville and Valladolid records (Spanish, in Schäfer) | none of the wants; Usoz's other volumes and Valera's Bible of 1602 are located, not taken |
| S-91 | Bermejo (1882) and Ortiz de Zúñiga (1677), Spanish | a printed rule of the Lisbon brotherhood of the Rosary of the Black Men or of the Seville brotherhood; the Lisbon compromisso of 1565 survives as a manuscript at the Biblioteca Nacional de Portugal (purl.pt/24087), an unprinted archive record and so cite only under INTAKE.md |
| S-14 | the Four Masters (Irish), Keating's Foras Feasa and his two religious works (Irish), O'Sullivan Beare (Latin), Rinuccini (Italian), the Irish New Testament of 1602 and Ó Cearnaigh's Aibidil of 1571 (Irish) | O'Sullivan Beare's Lisbon print of 1621; Bergin's Trí Bior-ghaoithe (1931) waits for 1 January 2027 |
| S-44 | Salesbury's 1567 New Testament and Kynniver llith a ban (Welsh); Davies's Epistol (Welsh); Morgan's dedication (Latin) | the original-spelling text of the Act of 1563 (Statutes of the Realm vol. IV part 1 is incomplete on archive.org; the sessional print of 1563 is on archive.org in black-letter OCR, its page images for a person: follow-up); Ashton's life of Bishop Morgan |
| S-68 | Leitner and Unterberg (German), with the bull of 1631 (Latin) | the bull in a bullarium (the Turin tome XIV lacks it) |
| S-92 | none in another language is wanted | Winstanley's Declaration and True Levellers Standard in their 1649 prints (the Declaration is held in Berens); Coppe's first Fiery Flying Roll was found in a facsimile and vendored by the follow-up |
| S-27 | Francis de Sales, Abelly, Coste's Vincent de Paul, Bérulle, Olier, Chaugy, Jane de Chantal, Bremond (French) | Abelly's first edition of 1664 (the 1891 edition prints its text) and Bérulle's 1623 Discours, both in full view at Google Books, which refuses automated downloads: for a person (follow-up); Bérulle's 1644 Œuvres; Olier's 1656 Catéchisme; an English Olier; English conferences of Vincent before 1931 |

### Located, not taken (with the reason)

- Second or later volumes of sets taken in part: Gerhard's Loci tomes II-IX (1864-1876); Annecy vols. I-II and VI-X, and the Lettres vols. XII-XXI (1902-1923); Coste vols. 2-8 and 10-14 (1920-1925); Chantal's Plon vols. 2-3 and 5-8; Clarke Papers II-IV; Cuthbert's other scans; Bremond's other original volumes (vols. VIII-XI are 1932-1933 or later reprints and are not open). The batch took the volumes that answer the sweep's wants; the rest are the next pass's if a build asks.
- Cleaner or earlier witnesses passed over: Valera's Bible of 1602; Osuna's own prints (Seville 1528, 1539, 1554; the MDZ Burgos 1544 carries a NoC-NC statement); Vitoria's 1565 Salamanca and Soto's 1568-69 prints; Cano's Rome volumes (1890-1900); Granada's Cuervo edition and BAE vol. 11; Luis de Granada's 1566 and 1573 prints; Usoz's other volumes of Reformistas antiguos españoles; Schäfer vol. 1; Bibliotheca Wiffeniana; Boverius in Italian (1641) and Caluze's French tome 2; Ochino's other London sermons of 1548; Vermigli's Latin Loci (1583); Colonna's Rime e lettere (1860); Babington's 1860 Philadelphia reprint; Capecelatro's English (1894, poor OCR) and Italian vol. 2; Bacci's 1622 consistorial Relatio and the 1671 compendium; the Winstanley tracts of 1650-1652; the Agreement of 1649 in its print; Fridl's Englische Tugend-Schul (1732); the IPO second print `10893588bsb` and Meiern's Acta (1736); Seidemann's other scan; Sudhoff's Olevian and Ursinus (1857); Bucer's German prints of 1523-1540; the Swedish Intelligencer and Arma Suecica; Bogislav Chemnitz parts III-IV (1855-1858); Eudes's Œuvres (1905-1911); Condren's Lettres (1664); the Bedell Old Testament in Irish (printed 1685, outside the era); the NLS Trí Bior-ghaoithe (CC BY-NC-SA; the Toronto scan taken instead); Gerhard's German Meditations (1876) and Erklärung (1876); Chemnitz's earlier Latin prints; Abelly's abridged third edition (1684).
- Not taken because the scan carries a notice: the other 1613 Introduction to a Devout Life and the 1630 Treatise of the Love of God (Huntington "Not for reproduction" leaf); the Wetterfeld Chronicle's Columbia microfilm ("Reproductions may not be made without permission"); the Dutch Erasmus and Gerhard scans from ProQuest (copyright line on every page).
- Not taken because not open: Allen's Opus epistolarum vols. VIII-XII (1934-1958); the Quaracchi Wadding XVI (1933); Cuthbert's 1971 reprint (lending only); Getino's Vitoria (1933-35); the Favaro reprint of 1929-39 (the 1890-1909 volumes taken).

### Held for Mark

- **Louise de Marillac, Lettres (the cahiers, `lettresdelouised01loui` and `02loui`, University of Ottawa scan).** Held. Corrected 2026-12-05: the year is not printed in the book. The title page ("Lettres de Louise de Marillac, Vve de M. Legras, fondatrice des Filles de la Charité, servantes des pauvres malades. Cahier ...") has no place, printer or year; "1890" is the Ottawa library's catalogue date, and the archive.org record's publisher is in brackets, supplied by the cataloguer. The front leaf, a facsimile of a handwritten note signed by A. Fiat, Superior General, asks the persons to whom these letters are communicated not to put them in circulation, not to take any copy and not to publish any extract without the express leave of the Superior General. The OCR is unusable (the item's text file is noise from the first page on). On copyright, the independent review's point stands: Louise de Marillac's own letters are seventeenth-century and out of copyright whether or not the cahiers count as published (17 USC 302(c) and 303(a)); the request on the front leaf is the owner's wish, not a licence. **Mark's ruling (2026-12-05):** the cahiers stay held, because they print no year and their OCR cannot be used; instead the Library takes a dated, published, readable witness that quotes her letters. What came in: Alice Lady Lovat's Life of the Venerable Louise de Marillac (New York: Longmans, Green, 1917), `lovat_life-of-the-venerable-louise-de-marillac_longmans1917.txt`, which prints her letters in English at length (see "Louise de Marillac: the dated witness" below). Already held beside it: Gobillon's life as revised by Collet (1769), with her Pensées as first printed, and the anonymous Histoire of 1883, which quotes her letters. The printed edition of her letters, the Bruges volumes of 1886, is a lead for a person (`BROWSER-FETCH-LIST.md`).
- **Unterberg's life of Mary Ward (1735).** Taken on its date: the only scan is the Munich Digitization Center's, whose record says NoC-NC (non-commercial use only); no other scan was found on archive.org. Mark's rule was applied as a last resort and the header says so. Mark may reverse it. The follow-up looked further and found no other scan: archive.org again, the K10plus union catalogue (the digitized copies of the GBV and SWB libraries, Dresden, Halle, Göttingen, Wolfenbüttel and Berlin among them), Google Books (which carries the Austrian National Library's Austrian Books Online scans) and a web search, the review's included; the Deutsche Digitale Bibliothek refuses automated clients with a browser check. The header's rights note now names these hosts.

### Waits for 1 January 2027 (1931 imprints)

Bergin's edition of Keating's Trí Bior-ghaoithe an Bháis (Dublin, 1931); Böhmer and Kirn, Thomas Müntzers Briefwechsel (1931, also lending only); Fisher's edition of Kynniver llith a ban (1931, lending only); Mattia da Salò's Pratica dell'orazione mentale (1931).

### Hosts

archive.org was searched by metadata and full text (the search service's `fts` back end) for every want before anything was logged as not found. e-rara.ch was reached and searched; its Bucer and Erasmus prints are page images only. The Munich Digitization Center's API answered for metadata and OCR; its web search is scripted, and its scans were reached through their archive.org mirrors (`…bsb` items). The Portuguese National Library's catalogue and purl.pt answered; bndigital did not. Refused or blocked to this client: Gallica, the Biblioteca Digital Hispánica, the Biblioteca Virtual Miguel de Cervantes, porbase, the National Library of Wales, HathiTrust, PRDL; Wikisource answered with rate limits; Project Gutenberg was down for maintenance (its copies were read through archive.org mirrors). CELT (celt.ucc.ie) holds the Four Masters and Foras Feasa under "[RESTRICTED] Available with prior consent of the CELT programme for purposes of academic research and teaching only" and two Keating texts under CC BY-NC-SA; the batch took printed scans instead.

Corrected after the independent review: the HathiTrust Bib API answers (`catalog.hathitrust.org/api/volumes/brief/...`); only its catalogue and full-text search sit behind a browser check. Wikisource answered every query the review and the follow-up sent. Refusing automated clients with a browser check at the follow-up: ULB Halle (opendata2 and its resolver; its OAI-PMH interface answers, its files do not), the Deutsche Digitale Bibliothek, e-rara.ch, Mainz's Gutenberg Capture, and Google Books downloads (its catalogue feed answers). Answering through METS or OAI: the Staatsbibliothek zu Berlin, SUB Göttingen, SLUB Dresden, and the K10plus union catalogue's SRU interface.

### What will need our own English

Every file above in Latin, German, Low German, French, Italian, Spanish, Irish (the Irish halves of the bilingual volumes too) and Welsh, and the Greek of the 1519 New Testament. The poor-OCR files (the black-letter Early English Books scans, the Fraktur German files, the Irish-type files, Cano 1563, the 1613 Introduction) are second witnesses: a quote needs the page image or a clean scan. English printed before 1931 is also given in modern English when quoted (INTAKE.md).

### Follow-up (2026-12-04): what the independent review found, brought in

Four files, 242,471 words (counted on the text kept), 1.59 MB, brought in the way the batch's 158 were: header, registry entry, queue row and staging file. Each title page was read on the page image. Each body was checked byte for byte against a second fresh download from archive.org, after the same strips.

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| S-48, a Latin print of the Peace (finding 1) | `westphalia_pax-germano-svecica-instrumentum-pacis-osnabrugensis-lat_cosmerovius1648.txt` | 1648 (title-page image: "Viennae Austriae, Formis Matthaei Cosmerovij, 1648") | lat | `the-tridentine-church`, `the-reformed-cities-zurich-and-geneva`, tradition | The Instrument of Osnabrück, Jagiellonian Library copy, public domain on the host. 25,211 words. Host lines 1-420 stripped: the binding, endpapers and the library's pasted contents slips of the bound volume. The review called the slips handwritten; the page image shows printed slips with handwritten numbers and names in the margin, one of them listing a piece printed in 1853. OCR fair, long s |
| S-92, Coppe's first roll (finding 4) | `coppe_fiery-flying-roll-with-second-fiery-flying-roule_1649.txt` | 1649 (title page) | eng | `puritanism`, tradition | The Rota facsimile of 1973, treated like the Biblia del Oso: the cover, the Queen's University gift plate, the Rota title leaf and verso, and the Bibliographical note (host lines 1-140) stripped; the verso carries no copyright line (page image read). Both rolls, as printed together. 15,788 words. OCR fair to poor, a second witness |
| S-27, Louise de Marillac (finding 6) | `gobillon_vie-de-louise-de-marillac-with-her-pensees-fra_collet-de-hansy1769.txt` | 1769 (title-page image, "M. DCC. LXIX."; approbation 20 February 1769) | fra | `the-tridentine-church`: the life `context`; her Pensées `tradition`, needs-ruling | Gobillon's life (first printed 1676) as revised by Collet. It carries her Pensées "recueillies de ses méditations et de ses conférences", printed as in the first edition: her own words. 94,657 words. Nothing stripped. OCR fair |
| S-27, Louise de Marillac (finding 6) | `richemont_histoire-de-mademoiselle-le-gras-louise-de-marillac-fra_poussielgue1883.txt` | 1883 (title page; Mermillod's letter of 8 December 1882) | fra | `the-tridentine-church`, context | Published without an author's name; Open Library's record of the 1894 printing names the comtesse de Richemont, and the header says so. Quotes her letters. 106,815 words. Nothing stripped; the Ottawa labels left in place. OCR good |

**Chemnitz's Loci theologici (finding 2): located, not taken.** The restriction: MDZ `bsb11205184` (Wittenberg 1610, Leyser's edition, part 1, the Augsburg copy) and MDZ `bsb10351349` (Wittenberg 1615) state rightsstatements.org NoC-NC; the review found the DDB copies of Frankfurt 1591 parts 1-2 under the same statement. Where else the follow-up looked:
- archive.org, by creator and title (Chemnitz, Chemnicius, Chemnitii, Loci, Locorum, Leyser): no copy of the Loci.
- Google Books: the catalogue feed lists full-view copies of Frankfurt 1604 part 1 (`dNvQ9DIoNHoC`), Wittenberg 1615 (`9UxBAAAAcAAJ`) and the one-volume Frankfurt and Wittenberg 1653 (`meZBAQAAMAAJ`). Its downloads return a CAPTCHA to this client, and none is mirrored on archive.org.
- The K10plus union catalogue: ULB Halle holds the same two editions under the Public Domain Mark, with full text. These are Wittenberg 1610 (VD17 23:686563M, with its parts, DOIs 10.25673/opendata2-33874 to -33877) and Frankfurt 1591-92 (VD16 C 2197, DOI 10.25673/opendata2-8900). Halle also holds 1599, 1604-08 and 1615 the same way.
- The Staatsbibliothek zu Berlin (1623 and 1653, `PPN669038709` and others) and SUB Göttingen (1690) hold copies under the Public Domain Mark, but their METS carry page images and no full-text group. Mainz's 1653 copy (Public Domain Mark) refuses automated clients.

Why the date rule was not used: Mark's rule sets a site's restriction aside only when no other scan of the same edition without it is found. One is found: Halle's Public Domain Mark copies of the very editions MDZ holds, with full text. They sit behind a browser check, so they are for a person, and the NoC-NC copies are not taken. If the restricted MDZ copy had been vendored, it would have had to be retired as soon as a person fetched Halle's, the way batch 3's Swedish psalmbook was. For disk, when a person fetches it: take Halle's Wittenberg 1610 part 1 (the same edition and part as MDZ's) first, and the other parts only when a build asks.

**Louise de Marillac (finding 6).** The Lettres of 1890 stay held for Mark; the corrected analysis is under "Held for Mark" above. The two earlier published witnesses are vendored.

**Paladino vol. I on Italian Wikisource (finding 8): located, not taken.** The "Trattato utilissimo del beneficio di Giesú Cristo crocifisso" is transcribed from the BEIC scan of Paladino's vol. I (1913). The main page is marked 25%. The preface "Alli lettori cristiani" and chapters I-III are at 75% (proofread once, not validated), and chapters IV-VI and the Tavola are not transcribed (the pages do not exist). It does not validate, so the Beneficio stays held in OCR only (`paladino_opuscoli-e-lettere-di-riformatori-italiani-v1-beneficio-di-cristo-ita_laterza1913.txt`), with Babington's facsimile beside it.

**Adami (finding 3): located, page images only.** SLUB Dresden, https://digital.slub-dresden.de/id323477208: "Relatio historica de pacificatione Osnabrugo-Monasteriensi", Leipzig: Turpius, 1737. Its METS (read through SLUB's OAI) gives Public Domain Mark 1.0 and open access, with no full-text group: for a person or a later OCR pass, beside the e-rara items.

**Unterberg (finding 7).** The header's rights note now names the hosts tried: archive.org, K10plus, Google Books and a web search, and the DDB's refusal. No other scan was found, so the call stands for Mark to confirm or reverse.

**Shelf rows (finding 9), by the shelf rule** (the date of writing decides; `context` is for a book written after the window). The Bullarium tome XV whole-volume row and Müller's whole-book row change from `tradition` to `context`, because each runs past its entry's window: the bulls of 1650-1654, and the Helvetic Consensus Formula of 1675. Zelo domus Dei and the Heidelberg Catechism keep their own `tradition` rows. The Tridentine Church's window is 1517-1650 in the census. So two `tradition` rows are added there, needs-ruling: Allen II's letters 507-593 (January to about June 1517, file lines 35096-49284), and Nichols II's chapters XXXIV-XXXVIII (January to August 1517, file lines 19837-26634). The letters before 1517 in those volumes keep no row.

**Leads for a person in a browser (finding 5), logged, not checked here because each host refuses this client:**
- Müntzer's Fürstenpredigt, the Allstedt print of 1524, "Auszlegung des andern vnterschyds Danielis", at ULB Halle (urn:nbn:de:gbv:3:1-111055).
- Valdés's Diálogo de doctrina cristiana in Bataillon's facsimile of the Alcalá print of 1529 (Coimbra, 1925), page images at HathiTrust.
- Bérulle's Discours de l'estat et des grandeurs de Jésus (1623; full view at Google Books, `TyQXrN3xaIUC` and `yp8Q7-3RVWEC`, and 1629, `ub8Q9uCWVewC`). His 1644 Œuvres were not found.
- Abelly's Vie of 1664 (full view at Google Books, `ZogmJUka9MUC`).
- The Welsh Bible Act in the sessional print "Anno quinto Reginae Elizabethe" (1563): archive.org `bim_early-english-books-1475-1640_anno-quinto-regin-_england-statutes-3-chro_1563` (191 images) and `bim_early-english-books-1475-1640_anno-quinto-reginae-eliz_1562` (187 images), both confirmed on the host. The table lists the Act, but the black-letter body is not found in the OCR, so a person reads the page images. Pickering's Statutes at Large vol. 6 (1763) prints it in modernized spelling only.
- Chemnitz's Loci at ULB Halle, as above.

**Disk: candidates for Mark to trim (nothing deleted).** `cic/texts` stood at about 3.7 GB by `du -h` (3.88 billion bytes) before this follow-up, against the 4 GB planning trigger; the follow-up adds 1.59 MB. The sizes below are the files' own, in MB.

| group | file (size) | held beside it |
|---|---|---|
| Pure duplicates of a better witness, 10.5 MB together | Galileo's Dialogo 1632 (1.41) | Favaro vol. VII (1.89), same text, better OCR |
| | Parry's English Ursinus, 1591 (2.68) | Williard's English of 1852 (2.75) |
| | Salesbury's Testament 1567 (1.16), poor OCR | the 1850 reprint (1.50) |
| | Bendixen's abridged German Examen (1.23) | the full Latin, Preuss 1861 (6.27) |
| | Boverius in French, 1675 (4.00) | the Latin of 1632 (5.31) |
| Niemeyer's Collectio of 1840 held twice | batch 4's scan, `niemeyer_collectio-confessionum-in-ecclesiis-reformatis-with-catechesis-palatina-lat-deu_klinkhardt1840.txt` (2.79, 419,337 words) | the scan vendored in October, `niemeyer_collectio-confessionum-lat_niemeyer1840.txt` (2.59, 338,930 words). The same book from two scans; the batch's "already held" check missed it. The word counts differ, so check which is complete before trimming |
| One of two Heidelberg Catechism carriers | Müller 1903 (3.66) | Niemeyer 1840 (2.79) |
| Whole volumes held for one item | Bullarium XV for Zelo domus Dei (3.21); Ortiz de Zúñiga for a few pages (4.32); the Historische Vierteljahrschrift vol. 5 for Götze's article (2.45); the Miscellanea vol. 10 for Carnesecchi (1.52) | keep whole, or cut to the item in the loci pass |
| Letters before 1517 | Allen I (2.15) and Nichols I (1.64), no row; Allen II (1.87) and Nichols II (1.62), now shelved for 1517 only | — |
| Vast works taken whole | Bérulle in Migne (6.77); Olier in Migne (4.51); Granada, BAE 6 (5.26); Chemnitz's Examen in Latin (6.27); the Paraphrase of 1548 (4.90) and 1549 (2.53); Bogislav Chemnitz part II (3.59, context); Gerhard's Loci tome I (3.73, no row) | Mark's call |

Trimming the first two groups would save about 13 MB with no loss of content.

### Independent review (Opus, 2026-12-04)

A fresh Opus reviewer that took no part in the batch searched archive.org, the MDZ IIIF API, SLUB's OAI, the DDB, the HathiTrust Bib API and Wikisource in six languages, with projekt-gutenberg.org, zeno.org and a web search. ULB Halle and EEBO-TCP refused it with a browser check, and the Google Books API was out of quota. It read 34 headers in full, title pages in the body of Favaro V, VII and XIX and Paladino vol. 2, and the first and last page images of Ó Cearnaigh 1571. It compared the Biblia del Oso source tail with the file, grepped all 158 bodies for reproduction, copyright and reservation lines and for years from 1929 on, and checked all 155 staging rows against the census windows. Its verdict: **pass with follow-ups.** The rights calls by date hold on every file sampled; no file is dated 1931 or later, and no body carries a reproduction notice. The special items are confirmed (the 1519 colophon; Allen I-VII; Cuthbert's "First published: December 1928"; Bremond; Favaro's first printings; the Kynniver and Parry year corrections), and no invented quote, date, office or attribution was found. The weak part, as in batches 1 to 3, is the "searched and not found" list. The follow-up checked each finding for itself before acting.

| # | finding | kind | outcome |
|---|---|---|---|
| 1 | A Latin 1648 print of the Peace is open on archive.org (`jbc.bj.uj.edu.pl.NDIGSTDR043721`, Vienna, Cosmerovius); strip the handwritten contents list before it | blocking | Done: vendored; the title page and the strip read on the page images. The list is printed slips with handwritten margins, not handwriting, and the header says so |
| 2 | Chemnitz's Loci is at MDZ (1610) and the DDB (1591) under NoC-NC; look deeper before the date rule | blocking | Located, not taken: ULB Halle holds the same editions under the Public Domain Mark with full text, for a person; the restricted copies are not set aside (reasons above) |
| 3 | Adami's Relatio (1737) open at SLUB, page images only | non-blocking | Done: confirmed through SLUB's METS; recorded as located |
| 4 | Coppe's first Fiery Flying Roll in the Rota facsimile (1973) | non-blocking | Done: the text now downloads; vendored with the facsimile's leaves stripped |
| 5 | Leads for a person: Müntzer 1524 at Halle, Valdés (Bataillon 1925) at HathiTrust, Bérulle and Abelly, the Welsh Bible Act in the 1563 sessional print | non-blocking | Logged above. The follow-up added the Google Books full-view ids for Bérulle 1623 and 1629 and Abelly 1664, and confirmed the two archive.org sessional prints |
| 6 | Louise de Marillac: the record omits the unpublished-work term; the letters and the anonymous 1890 matter are out of copyright on any reading; two published witnesses missed | non-blocking | Done: the record corrected for Mark's ruling (the Lettres stay held); Gobillon 1769 and the Histoire of 1883 vendored |
| 7 | The Unterberg record names archive.org only as "where else" | non-blocking | Done: K10plus, Google Books and a web search tried, no other scan found; the header and the record name them |
| 8 | The hosts list is out of date (HathiTrust's Bib API and Wikisource answer); it.wikisource holds a Paladino vol. I transcription | non-blocking | Done: the hosts corrected. The Wikisource Beneficio is incomplete and not validated, so it is logged, not taken |
| 9 | Shelf: the Bullarium XV and Müller whole-volume rows should be `context`; Allen II and Nichols II hold 1517 letters with no row | non-blocking | Done: both rows `context`; two Tridentine rows added for the 1517 letters |
| 10-11 | Special items and invented claims: pass | — | None needed |
| disk | About 13 MB of pure duplicates and further trim candidates | — | Listed above for Mark, with sizes; nothing deleted. The follow-up found one more: Niemeyer 1840 held from two scans |

### Louise de Marillac: the dated witness (2026-12-05)

Mark's ruling of 2026-12-05 keeps the cahiers of her Lettres held (no printed year, unusable OCR; see "Held for Mark" above) and asks instead for a dated, published, readable witness that quotes her letters. He named two candidates. Both were read on the title-page image, their last pages were checked for a notice against reproduction, and the letters each prints were counted (introductions such as "she writes", "in a letter", "To Sister ... she writes", footnoted letter dates, and quoted paragraphs), with samples read.

| candidate | title-page year | notice | her letters | outcome |
|---|---|---|---|---|
| Alice Lady Lovat, Life of the Venerable Louise de Marillac (Mademoiselle Le Gras), New York: Longmans, Green, 1917; preface by Bernard Vaughan, S.J. Three scans: Princeton `lifeofvenerablel00lova_0`, Toronto `lifeofvenerablel00lova`, Chicago microfilm `MN42049ucmf_0` | 1917, printed on the title page (Princeton image; the seminary's accession stamp on the same page reads "FEB 28 1917") | None on the Princeton or Toronto copies (a date-due slip and a book-pocket label, no notice). The microfilm opens with the Preservation Resources leader; it was not taken, so its trailer frames were not read | In quantity. Well over a hundred places introduce her words (a phrase count gave about 170, with some letters to her among them), most of them letters: whole letters and long extracts to her Sisters at Angers, Nantes, Chantilly, Bernay and in Poland, and to M. Vincent, most with dates. Letters and conferences of St. Vincent de Paul are printed beside them. Her preface says the book draws on Gobillon, Richemont and above all Baunard's life of 1897, which used the 726 letters collected at the Mother-house; the English is her own, from the French | Vendored, from the Princeton scan (better OCR than Toronto's: accents kept, far fewer broken quotation marks) |
| Life of Mademoiselle Le Gras (Louise de Marillac), New York, Cincinnati and St. Louis: Benziger Brothers. Two scans: Toronto `lifeofmademoisel00richuoft`, NYPL through Google `lifemademoisell00unkngoog` | No year on the title page (Toronto image); "Copyright, 1884, by Benziger Brothers" on the verso | None in the Toronto copy. The Google copy carries Google's usage guidelines leaf, a host addition | A few dozen short quotations: about 45 of her letters are cited in dated footnotes, each quoted for a sentence or a short paragraph. Not her voice in quantity | Not vendored. It is a different work from Lovat's: the title page reads "Translated from the French by a Sister of Charity", and its prefatory letters of Mgr Mermillod and M. Fiat are those of the anonymous Histoire de Mademoiselle Le Gras (Paris: Poussielgue, 1883), which the Library already holds in French |

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| S-27, Louise de Marillac (Mark's ruling of 2026-12-05) | `lovat_life-of-the-venerable-louise-de-marillac_longmans1917.txt` | 1917 (title-page image) | eng | `the-tridentine-church`, context, needs-ruling (written long after the entry's window, by the shelf rule of batches 1 and 6) | 161,991 words, 0.93 MB. The host text reproduced unaltered after the header; nothing stripped; the cover OCR noise and the date-due slip left in place. Byte count equal to the size archive.org lists (923,488); the body identical byte for byte to a second fresh download. OCR good. Her letters here are in an English of 1917: a quotation used on a card or by a voice needs our own modern English, rendered by Opus with a second rendering, under `INTAKE.md` |

Searched and not found: the printed edition of her letters, Louise de Marillac, veuve de M. Le Gras: sa vie, ses vertus, son esprit (Bruges: Société Saint-Augustin, 1886; volumes III and IV are her letters), is not on archive.org (searched by title). It is logged for a person in `BROWSER-FETCH-LIST.md`.

## Eras 7 to 9 sweep, batch 5 (2026-12-04): Africa, the Middle East, the Caucasus, Russia and Eastern Europe, era 7

87 files, 15,372,103 words (counted on the host text kept), for the sweep's candidates S-04 (the Reformed and Lutheran churches of Hungary and Transylvania, 1526-1650), S-05 (the Protestant churches of Poland-Lithuania), S-17 (the Maronites, 1517-1650), S-24 (the Syriac Orthodox Church, 1517-1650), S-25 (the Catholics of Bosnia and the Ottoman Balkans), S-33 (Silveira and the Mutapa mission), S-42 (Kazan and the Volga mission), S-43 (Mikael of Sebaste and the first Armenian press), S-46 (Njinga and the Capuchin mission), S-71 ("Chaldean Catholic Church"), S-72 ("Union of Uzhhorod, 1646"), S-73 ("Walatta Petros"), S-74 (Theophanes of Jerusalem and the hierarchy of 1620), S-77 ("Defenestration of Prague, 1618"), S-78 (the Georgian Church, 1517-1650), S-79 (Orthodox Slavs and Romanians under Ottoman and Habsburg rule), S-80 (Ruthenian Orthodoxy before 1596) and S-81 (the Portuguese and friar missions of the Swahili coast, Guinea, São Tomé and Cape Verde), with the era 7 pass's brief items S-115 (Trubar) and S-116 (the Codex Alexandrinus). The record of the search, the hosts reached and the checks is in `Build/Ministry/Operations/Audits/2026-12-04_library-eras7-9-batch5/Search_Log.md`.

Every file was brought in the way the Library is populated: the header, the registry entry, the queue row and, where an entry covers the date of writing, a staging file. Each body was checked byte for byte against a second fresh download from the host; every archive.org download equals the size the host lists; for the PDF hosts (REAL-EOD, the Portuguese national library, the Debrecen repository) the PDF was fetched twice and extracted twice with pdftotext, and the two extractions agree. Every file has a printed or recorded date of 1930 or earlier; where the OCR loses the year, the header gives the page image it was read from, and where the year rests on the host record alone the header says so (Łukaszewicz 1835). None of these candidates is on the tree yet: rows on an existing entry are `needs-ruling` (or `provisional` where the entry plainly holds the text); where no entry covers the date of writing, the text is held with no shelf.

**Mark's rules, as carried out.** An open source in any language is a primary source: by the Language line of each header, the batch holds files in Hungarian with Latin (13), Latin (7), Russian (9, four with Polish and one with Greek), Serbian with Church Slavonic (5), German (8, five with Latin), Portuguese (9, six of them Theal's volumes with English), Polish (5, with Latin in two), Croatian (4), Italian (3), French (5), Czech (2), Arabic (2), Romanian (1), Slovene (2), Ge'ez with Latin (1), Latin with Dutch (2), and English (9: three of them Wright's catalogue with Syriac, and Roe with Latin and Italian). Later material was stripped and named in each header: Google preambles; the other eight volumes of the 1859 Volumina legum (volume 2 is taken as an extract); the bound-in second part of Fischer's Erster Theil (taken from its own scan); volumes II and III of Batinić from the scan of volume I (each taken from its own file). A website's own notice was set aside only after looking for another scan: dLib's footer "Vse pravice pridržane © 2026 NUK" on the two Trubar prints (the follow-up found that the library itself marks the 1555 record Public Domain Mark 1.0 on Europeana, and looked on Europeana, MDZ, Tübingen and Google Books for another scan of 1575; see the follow-up). MDZ's NoC-NC on Lampe (1728) was not set aside, because another scan exists on HathiTrust; it is logged for a person.

### S-04: Hungary and Transylvania, 1526-1650 (no era 7 entry; texts written after 1650 on `hungarian-and-transylvanian-protestantism-1650-1815`)

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| A Reformed insider's church history with the synods and confessions | `bod-peter_historia-hungarorum-ecclesiastica-t1-lib1-2-lat_rauwenhoff1888.txt` | 1888 (title page) | lat | era 8 entry, tradition, needs-ruling | Bod, Reformed minister and synod notary by the title page; the synods of Erdőd 1545 to Debrecen 1567, the confessions received in Hungary, the Confessio Helvetica. OCR fair |
| | `bod-peter_historia-hungarorum-ecclesiastica-t3-lib4-lat_rauwenhoff-prins1889.txt` | 1889 (title page; the host record says 1888) | lat | era 8 entry, tradition, provisional | Book IV, the eighteenth century. Vol. 2 (the seventeenth century), first logged as on HathiTrust only, is open on MEK and is brought in by the follow-up |
| The diets' acts on religion, 1540-1648 | `transylvanian-diet_erdelyi-orszaggyulesi-emlekek-1-1540-1556-hun-lat_szilagyi1875.txt` and vols. 3-10 (1877-1884) | each title page | hun, lat | `anti-trinitarian-currents-servetus-polish-brethr`, context, needs-ruling (as vol. 2, held) | Nine volumes from REAL-EOD; the four received religions (vol. 4, 1600), the Unitarian confession of 1638 (vol. 10). The state's law, not a church's voice. OCR good |
| A synod's own canons | `mokos_herczegszollosi-kanonok-hun-lat_budapest1901.txt` | 1901 | hun, lat | none | A facsimile of the 1577 Pápa print of the Herczegszőllős canons of 1576, Latin and Hungarian, with other Reformed canons |
| Bauhofer | `bauhofer_history-of-the-protestant-church-in-hungary_craig1854.txt` | 1854 | eng | era 8 entry, context, provisional | The cleanest of eight scans (Library of Congress); the author is named by the host record, not the title page |
| The Lutheran side, 1520-1608 | `anonymous-hungary_die-wichtigsten-schicksale-der-evangelischen-kirche-in-ungarn-1520-1608-deu_hartmann1828.txt` | 1828 | deu | none | No author on the title page or the host record |
| The peace of Vienna and Linz in the laws | `hungarian-diet_corpus-juris-hungarici-magyar-torvenytar-1608-1657-hun-lat_markus1900.txt` | 1900 | hun, lat | none | The 1608 decree's article on religion; the 1647 decree with the Linz diploma and the restored churches |
| A Hungarian reformer's letters | `erdos-karoly_bullinger-henrik-es-fejertoy-janos-levelezese-hun-lat_debreczen1913.txt` | 1913 | hun, lat | none | Four letters of Fejértóy János to Bullinger, 1551-1555, in a 28-page study (the Debrecen repository) |

### S-72: the Union of Uzhhorod

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| The date of the union in print | `hodinka_a-munkacsi-gorog-katholikus-puspokseg-tortenete-hun-lat_mta1909.txt` | 1909 (title page; the wrapper 1910) | hun, lat | `the-union-of-brest-and-ruthenian-greek-catholic-`, context, needs-ruling | Hodinka argues that the 1649 of the 1652 petition is a slip for 1646 (file lines from the header). The meeting of 63 priests at Ungvár in 1646 is the version of Eszterházy's report of 1767, which he cites; the common account he gives puts the 63 priests' profession in 1649. His Okmánytár (1911) is on HathiTrust only (`hvd.hnvyl8`): for a person |

### S-05: Poland-Lithuania (no entry for the Reformed and Lutheran churches; anti-Trinitarian matter on `anti-trinitarian-currents-servetus-polish-brethr`)

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| The churches' own Consensus | `consensus-sendomiriensis_consensus-in-fide-et-religione-lat-pol_baranow1628.txt` | 1628 (the page image; the OCR garbles the inner title's year) | lat, pol | none | The Consensus of Sendomir (1570), confirmed at Włodzisław 1583, in Latin and Polish in parallel |
| The Warsaw Confederation of 1573 | `volumina-legum_t2-pol-lat_1859.txt` | 1859 | pol, lat | anti-Trinitarian entry, context, needs-ruling | Volume 2 (1550-1609) only, as an extract |
| The Little Poland Reformed synods | `dalton_lasciana-synodalprotokolle-1555-61-deu-lat_berlin1898.txt` | 1898 | deu, lat | none | The oldest Protestant synod minutes of Poland, 1555-1561 |
| Łaski's works | `lasco_opera-t1-lat-nld_kuyper1866.txt`, `-t2-` | 1866 | lat, nld | none | Kuyper's edition |
| A Reformed history of the Slavonic churches | `wengerscius_slavonia-reformata-lat_amsterdam1679.txt` | 1679 (the page image) | lat | none | The title page gives "Andreae Wengerscii" |
| The Kraków congregation's chronicle | `wegierski-wojciech_kronika-zboru-krakowskiego-pol_1817.txt` | written 1651, printed 1817 (title leaf) | pol | none | |
| Polish histories of the Reformed and the Brethren | `lukaszewicz_dzieje-kosciolow-helweckich-mala-polska-pol_poznan1853.txt`; `lukaszewicz_o-koscielach-braci-czeskich-wielkopolska-pol_poznan1835.txt` | 1853; 1835 (host record) | pol | none; `czech-churches-last-century`, context, needs-ruling | |
| Krasinski | `krasinski_historical-sketch-reformation-poland-v1_london1838.txt`, `-v2_london1840.txt` | 1838; 1840 (title page; the host record says 1838) | eng | anti-Trinitarian entry, context, needs-ruling | |
| Fischer | `fischer_versuch-geschichte-reformation-polen-t1-deu_graetz1855.txt`, `-t2-deu_graetz1856.txt` | 1855; 1856 | deu, lat | anti-Trinitarian entry, context, needs-ruling | |

### S-80 and S-74: Ruthenian Orthodoxy before 1596, and the hierarchy of 1620

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| Akty Zapadnoi Rossii vol. 3, and vol. 2 | `akty-zapadnoi-rossii_t2-1506-1544-rus_1848.txt`; `akty-zapadnoi-rossii_t3-1544-1587-rus_1848.txt` | 1848 | rus | none (no entry covers Ruthenian Orthodoxy before 1596) | Vol. 3: the Orthodox merchants of Vilnius, the Mstislavl brotherhood, the patriarchs' letters on the Lviv school and brotherhood |
| The church acts, 1322-1648 | `arkhiv-iugo-zapadnoi-rossii_ch1-t6-akty-o-tserkovno-religioznykh-otnosheniiakh-rus_1883.txt` | 1883 | rus, pol | Brest and Kyiv-Mohyla entries, tradition, needs-ruling | The 1620-21 acts, the king's universal of 1621 against the "impostor" patriarch, the Kyiv brotherhood's letter of 1625 naming Theophanes |
| The Galician church and the Lviv brotherhood | `arkhiv-iugo-zapadnoi-rossii_ch1-t10-...-1423-1714-rus_1904.txt`; `ch1-t11-...protokoly-1599-1702-rus_1904.txt`; `ch1-t12-...prodolzhenie-1586-1881-rus_1904.txt` | 1904 | rus, pol (t10 with grc) | Brest (t10), Kyiv-Mohyla (t11, t12), tradition, needs-ruling | T10 holds the Brest council decrees of 1591 and 1594 |

### S-42: Kazan

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| A Russian source on Kazan | `polnoe-sobranie-russkikh-letopisei_t19-istoriia-o-kazanskom-tsarstve-rus_1903.txt` | 1903 (the page image; the OCR says 1908) | rus | `russian-church-stoglav-to-nikon`, context, needs-ruling | The Kazan chronicle; Gurii's appointment |
| | `mozharovskii_pokorenie-kazani-russkoi-derzhave-i-khristianstvu-rus_kazan1871.txt` | 1871 | rus | the same | A short Orthodox retelling |
| | `golubinskii_istoriia-russkoi-tserkvi-t2-vtoraia-polovina-rus_moskva1911.txt` | 1911 (title page; the host record says 1901) | rus | the same, provisional | Brief references only; the main account of 1555 is in the first half-volume, brought in by the follow-up |

### S-25 and S-79: the Balkans

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| A Franciscan record | `batinic_djelovanje-franjevaca-u-bosni-i-hercegovini-sv1-...-hrv_zagreb1881.txt`, `sv2-provincija-1517-1699-hrv_zagreb1883.txt`, `sv3-provincija-1700-1835-hrv_zagreb1887.txt` | 1881, 1883, 1887 | hrv | sv. I `franciscan-order-era-6`, sv. II `the-tridentine-church` (needs-ruling) and `catholics-of-the-ottoman-balkans`, sv. III the latter (context) | A Bosnian Franciscan's history by the title page |
| Propaganda acts on Bosnia, 1600-1626 | `starine-jazu_knjiga-36-hrv-lat-ita_sisic1918.txt` | 1918 | hrv, lat, ita | `the-tridentine-church`, tradition, needs-ruling | Jelenić's "Spomenici" (to be continued in vol. 37, 1934, not open) |
| A Romanian church history | `iorga_istoria-bisericii-romanesti-v1-v2-ron_valenii-de-munte1908-1909.txt` | 1908, 1909 (the page images) | ron | both Ottoman Orthodoxy entries, context, needs-ruling | Coresi's prints and the 1517-1650 chapters |
| Serbian colophons by date | `stojanovic_stari-srpski-zapisi-i-natpisi-knj1-srp-chu_beograd1902.txt` and knj. 2 (1903), 3 (1905), 4 (Sremski Karlovci 1923) | each title page | srp, chu | `orthodoxy-under-the-ottomans-parish-millet-and-n`, tradition, needs-ruling | Poor OCR: second witness until checked against the page image |
| | `novakovic_srpski-pomenici-xv-xviii-veka-srp-chu_beograd1875.txt` | 1875 (host record; no year on the title page) | srp, chu | the same | |

### S-77, S-115 and S-116: Prague, Trubar and the Codex Alexandrinus

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| The defenestration in a Protestant contemporary's history | `skala_historie-ceska-1617-1618-ces_tieftrunk1866.txt` | 1866 | ces | `czech-churches-last-century`, context, assigned (as the held díl III) | Díl II, 1617 and 1618 |
| The victim's own account | `slavata_pameti-1608-1619-dil2-ces_jirecek1868.txt` | 1868 | ces | the same (as díl 1) | Overlaps díl 1 in 1618-1619 |
| Trubar's own texts | `trubar_primus-trubers-briefe-deu_elze1897.txt`; `trubar_catechismus-slv_morhart1555.txt`; `trubar_catehismus-sdveima-islagama-slv-deu_gruppenbach1575.txt` | 1897; 1555; 1575 | deu, lat; slv; slv, deu | `lutheran-wittenberg-and-its-congregations`, tradition, needs-ruling | The two prints from dLib, poor OCR, second witness |
| | `kostrencic_urkundliche-beitraege-protestantische-literatur-suedslaven-1559-1565-deu_wien1874.txt` | 1874 | deu | the same, context | Documents I-CXLII, 1559-1564 |
| The gift of the Codex | `roe_negotiations-embassy-ottoman-porte-1621-1628-v1_richardson1740.txt` | 1740 (the page image) | eng, lat, ita | `orthodoxy-under-the-ottomans-parish-millet-and-n`, context, needs-ruling | Roe's letters of January 1624 and February 1626 on the patriarch's bible |

### S-17, S-24 and S-71: the Maronites, the Syriac Orthodox and the Chaldeans

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| The synod of 1596 | `dandini_missione-apostolica-al-patriarca-e-maroniti-del-monte-libano-ita_cesena1656.txt`; `dandini_voyage-du-mont-liban-fra_paris1685.txt` | 1656; 1685 (the page image) | ita; fra, lat | none (no Maronite entry for 1517-1815) | The nuncio's account, and the French translation with the two synods |
| The Maronite councils, 1557-1644 | `revue-des-sciences-religieuses_t4-1924-fra_strasbourg1924.txt` | 1924 | fra, lat | none | Pierre Dib's article, in two parts |
| Maronite synods in Arabic | `shartuni_al-majami-al-maruniyya-ara_beirut1904.txt`; `debs_al-jami-al-mufassal-fi-tarikh-al-mawarina-al-mu-assal-ara_beirut1905.txt` | 1904; 1905 (the page images) | ara | none | The synod of Day'at Musa (1598) and the note on Qannubin 1580; Debs's history |
| Dated Syriac colophons | `wright_catalogue-of-syriac-manuscripts-in-the-british-museum-pt1-eng-syr_london1870.txt`, `pt2-..._london1871.txt`, `pt3-..._london1872.txt` | 1870-72 | eng, syr | none (S-24 is held by standing ruling) | Part III's table of dated manuscripts lists dates of 1518-1609 |
| Leonard Abel's relation; Moses of Mardin | `assemani_bibliotheca-orientalis-tomus2-de-scriptoribus-syris-monophysitis-lat_1721.txt`; `masius_briefe-von-andreas-masius-und-seinen-freunden-1538-1573-deu-lat_lossen1886.txt` | 1721; 1886 | lat; deu, lat | none | |
| Sulaqa's union of 1553 | `raynaldus_annales-ecclesiastici-tomus33-1542-1557-lat_theiner1878.txt`; `strozza_de-dogmatibus-chaldaeorum-disputatio-lat_rome1617.txt` | 1878 (title page; the host record says 1864); 1617 (approbation 3 September 1616) | lat | `church-of-the-east-schism-of-1552`, context, needs-ruling | |
| The Chaldean mission of 1614-1617 | `rabbath_documents-inedits-histoire-du-christianisme-en-orient-t2-fra-ita-lat_picard1910.txt` | 1910 (the third fascicule, ed. Tournebize, preface 1914, printed Beirut 1921) | fra, ita, lat | the same, tradition; `church-of-the-east-three-patriarchates`, context; both needs-ruling | The section and its introduction are in Tournebize's fascicule. Also the Maronite patriarch's letter to Charles V, 1527 |

### S-78: Georgia

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| Dowling | `dowling_sketches-of-georgian-church-history_spck1912.txt` | 1912 | eng | `georgian-church-1650-1811`, context, needs-ruling | Ketevan |
| A Georgian history in English | `ioselian_short-history-of-the-georgian-church-eng_malan1866.txt` | 1866 | eng | the same | Translated from the Russian of Ioselian |
| Period witnesses | `gouvea_relation-des-grandes-guerres-et-victoires-du-roy-de-perse-cha-abbas-fra_rouen1646.txt`; `lamberti_relatione-della-colchide-ita_napoli1654.txt` | 1646 (Rouen, the page image); 1654 | fra; ita | none | Lamberti wrote after his return to Rome; the file gives no date of writing beyond the imprint, so it is held with no shelf |

### S-33, S-81, S-46 and S-73: Africa

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| Theal vols. 1-3, and more | `theal_records-of-south-eastern-africa-v1-por-eng-nld_1898.txt`, `v2-..._1898`, `v3-..._1899`, `v4-..._1899`, `v6-..._1900`, `v7-..._1901` | each title page (the host record gives no date) | por, eng (with spa, lat, ita, nld in some) | v2, v3 `the-society-of-jesus`, tradition; v1, v7 `the-tridentine-church`, tradition; v4, v6 the latter, context; all needs-ruling | Silveira's and Fernandes's letters and the account of his death (v2); Monclaro (v3); the Dominican matter (v1) and João dos Santos (v7, the Portuguese from the modernised 1891 text, as Theal says; a quote's Portuguese is checked against the Évora print of 1609). Vol. 5 opens with papers of 1700-1764 but also holds papers of 1548-1608 and the treaty of 1629 with the Monomotapa: it was skipped in error and is brought in by the follow-up |
| Silveira's life | `godinho_vita-patris-gonzali-sylveriae-lat_cologne1616.txt` | 1616 (the page image) | lat | `the-society-of-jesus`, tradition, needs-ruling | OCR fair to poor |
| | `kilger_die-erste-mission-unter-den-bantustaemmen-ostafrikas-deu_muenster1917.txt` | 1917 (the page image) | deu | the same, context | A study with its source list |
| The Guinea and Cape Verde missions | `guerreiro_relacao-anual-1600-1603-tomo1-por_viegas1930.txt` | 1930 | por | `the-society-of-jesus`, tradition; `kongo-christianity-afonso-to-1650`, context; needs-ruling | The Portuguese national library's PDF; Angola, Cabo Verde and Guiné, Serra Leoa, Barreira. Viegas modernised the spelling, so quotes are checked against the scan. Tomo II (1931) waits until 1 January 2027; Tomo III (1942) is not open |
| | `guerreiro_relacam-annal-1606-1607-por_lisboa1609.txt` | 1609 | por | the same | The only open witness for 1606-1607; OCR poor |
| | `almada_tratado-breve-dos-rios-de-guine-por_kopke1841.txt` | 1841 (text dated 1594) | por | none (no Guinea entry) | The title page calls Almada a native of Santiago, Cape Verde |
| Njinga | `gioia_maravigliosa-conversione-regina-singa-ita_napoli1669.txt` | 1669 | ita | `kongo-christianity-after-1650`, tradition, needs-ruling | From Antonio da Gaeta's report; her letter signed "La Regina Donn'Anna" |
| | `cavazzi_relation-historique-ethiopie-occidentale-t4-fra_labat1732.txt` | 1732 (the page image) | fra | both Kongo entries, context, needs-ruling | Labat's French retelling of P. Cavazzi's Italian history; the 1622 baptism |
| Walatta Petros | `gadla-walatta-petros_vitae-sanctorum-indigenarum-gez-lat_conti-rossini1912.txt` | 1912 (the title page; the host record says 1904) | gez, lat | `ethiopian-christianity-gondar-to-the-zemene-mesafint`, tradition; `ethiopian-christianity-gragn-to-fasilides`, context; needs-ruling | The editor dates the Life to 1673, by an unnamed disciple of her community. Ge'ez OCR garbled: second witness |

### Original-language sources: found and not found

Found and vendored: Hungarian and Latin (Bod, the diet records, Mokos, the Corpus Juris, Hodinka, Erdős); Polish and Latin (the Consensus, the Volumina legum, Łukaszewicz, Węgierski); Russian with Polish (the Akty and the Arkhiv, the Kazan chronicle); Croatian and Latin (Batinić, Starine); Romanian (Iorga); Serbian and Church Slavonic (Stojanović, Novaković); Czech (Skála, Slavata); Slovene (Trubar's catechisms of 1555 and 1575); Arabic (Shartuni, Debs); Ge'ez (Walatta Petros); Portuguese (Theal, Guerreiro, Almada); Italian (Dandini, Gioia, Lamberti). Not found as open text by the batch, and found by the review: Armenian (Zarbhanalian's history of printing has no Armenian in its OCR; arar.sci.am's PDFs failed; Arakel of Tabriz's Book of Histories, Amsterdam 1669, is on archive.org and is brought in by the follow-up as a second witness); Georgian (the Kartlis tskhovreba of 1854 and Vakhushti of 1913 are on Wikimedia Commons, marked public domain, but its file server refused every download: logged for a later fetch; Brosset's Chronique géorgienne of 1831 with the Georgian text of 1829 is on archive.org and is brought in by the follow-up); Syriac (no Syriac Orthodox chronicle after 1369 in an edition before 1931).

### Searched and not found, located and not taken

- **Not found:** the Debrecen confession of 1562 as a separate text; the Régi magyar költők tára; Milkowicz's Stauropegial documents (1895); Arkhiv Iugo-Zapadnoi Rossii ch. 1 t. 1 (1859); Germogen's Life of Gurii and Varsonofii; Anaissi's Bullarium Maronitarum (1911) and Collectio (1921); a Tarikh al-azmina before 1931; Giamil (1902); Abgar's colophon and the 1565 Psalter; Brosset's Histoire de la Géorgie, IIe partie, Ire livraison (1856); Tamarati (1910); Maravić's visitation (1650) and Divković's Besjede; Varlaam's Cazania (1643); the Mombasa martyrs of 1631; Manuel Álvares's Etiópia Menor; the Latin version of the Walatta Petros Life (1912). Where each was looked for is in the search log. Struck by the follow-up: the first Apology of May 1618 (printed in the batch's own Skála díl II) and Kiss Áron's synod acts (located on OSZK-DK, for a person).
- **Located, not taken:** the Vizsoly Bible as page images from a 2006 facsimile's CD; the Brest (1563), Gdańsk (1632) and Ostroh (1581) Bibles and Coresi's Tetraevanghel (1561) and the Palia (1582) as scans with garbled OCR; Divković's Nauk of 1682 (garbled, partial); the Croatian catechism of 1561 (garbled); Cavazzi's German (1694) and Milan (1690) editions; João dos Santos's Évora 1609 and Lisbon 1891 editions (the text is in Theal vol. 7); Guerreiro's print of 1605 (the years of Viegas's Tomo I); the Dictionnaire de théologie catholique articles "Maronite" and "Géorgie" (1928, 1914); della Valle's Viaggi; the English Dandini (1698, microfilm, garbled); the ProQuest-marked scan of the Voyage du Mont Liban; the 1964 Struik photo-reprint of Theal. (Theal vol. 5, first logged here as after 1700, is brought in by the follow-up.) Starine 37 (1934) and Guerreiro Tomo II (1931) are not open; Tomo II becomes open on 1 January 2027.
- **For a person with a browser:** Hodinka's Okmánytár (HathiTrust `hvd.hnvyl8`); Lampe's Historia ecclesiae reformatae in Hungaria (HathiTrust `mdp.39015030739422`, and a third digitised copy at Marsh's Library, Dublin, web.marshlibrary.ie/catalogue/Record/17774/Digitised, behind a bot check); Kiss Áron, A XVI. században tartott magyar református zsinatok végzései (1881), OSZK-DK https://oszkdk.oszk.hu/DRJ/725 (403 to a script); (Bod vol. 2, first logged here, is open on MEK and brought in by the follow-up); Ribini's Memorabilia T. 1 (MDZ `bsb10450521`, page by page only); Jabłoński's Historia Consensus Sendomiriensis (1731), Strimesius (1704), Węgierski's Systema (1652), Łukaszewicz's Litwa (1842-43) and the Baranów Confessia (1632) on Polona; the Georgian Kartlis tskhovreba (1854) and Vakhushti (1913) on Commons; Zarbhanalian in Bazmavep 1895 on arar.sci.am.
- **Held for Mark:** nothing.

### What will need our own English

Every text above that is not in English: the Hungarian, Latin, Polish, Russian, Croatian, Romanian, Serbian and Church Slavonic, Czech, Slovene, Arabic, Ge'ez, Portuguese, Italian, French and German files. Theal prints an English beside each Portuguese document; it is a cross-check, not a replacement (INTAKE.md). The Ge'ez Walatta Petros, the Serbian colophons, the Trubar prints, Godinho, Guerreiro 1609 and the Consensus have poor OCR and need the page image or a clean scan before a quote is taken.

### The header review (four Opus reviewers, 2026-12-04)

Four Opus reviewers that took no part in the writing checked every header against its own file: the title page and year at the cited lines (and the page images the headers rely on), the rights date, two Content-note loci, the last 60 lines for a notice against reproduction, every year from 1931 to 2029 in the body, any Google preamble left in, and the staging loci. They found no file whose kept words are later than 1930, no notice against reproduction and no preamble left in. They found sixteen blocking statements, each a claim the file does not support, and all are corrected: "Imperial" before the Archaeographic Commission (Akty t. 2 and t. 3); Cavazzi called a Capuchin (Labat t. IV); Fejértóy called a preacher (Erdős); Fischer placed in Posen (t. 2); Baranya called Ottoman (Mokos); in Strozza, Adam's creed taken for Elias's profession and the Chaldaean voices unnamed; in Rabbath, the Chaldean section credited to Rabbath's 1910 tome rather than Tournebize's fascicule (preface 1914, printed 1921); a date of writing after 1650 for Lamberti that the file does not give (his shelf row is withdrawn); a hand-written "1864" in Raynaldus t. 33 that the page images do not show; the voice of Ioselian's notes; in Theal vols. II-VII, the preface signature of vol. I cited as if in each volume; in Theal vol. II, an anonymous piece called a Dominican letter and the letters said to be copied by the order, where Theal says only that they were formerly at the College of Évora and printed in 1892. The non-blocking findings (line numbers, the signers of the Arkhiv introductions, A. Krylovsky and Orest Levitsky, the diets under which the religion articles fall, the Consensus's inner title year read in the page image as 1628, quotations given exactly as the OCR reads) were corrected too. Each header edit kept the file's line count. The findings, file by file, are listed in the search log.
### Follow-up (2026-12-04): what the independent review found, brought in

Five files, 1,010,416 words (counted on the text kept), 9.3 MB, brought in the way the batch's 87 were: header, registry entry, queue row and staging file. Each archive.org body equals the size the item lists and was checked byte for byte against a second fresh download. The MEK PDF was fetched twice and extracted twice with pdftotext; both pairs are identical. Two Trubar Rights lines and the Skála díl II header were corrected; one staging row was added and one staging note changed.

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| S-33 and S-81, the Mutapa treaty | `theal_records-of-south-eastern-africa-v5-por-eng_1901.txt` | 1901 (title page) | por, eng | `the-tridentine-church`, context, needs-ruling | Papers of 1548-1608 from the Archivo Portuguez Oriental, among them the ecclesiastical administrator of Mozambique of 1563, and the treaty of 1629 with the Monomotapa: "Que elle dito Rei deixara fazer igrejas a todos os Religiosos" (file line 13959), signed "MANUZA", certified at Tete on 28 June 1629. The volume opens with papers of 1700-1764. OCR fair |
| S-04, Bod's seventeenth century | `bod-peter_historia-hungarorum-ecclesiastica-t2-lib3-lat_prins1890.txt` | 1890 (wrapper and title leaves, read in the page images; Prins's preface 20 Sept. 1890) | lat | `hungarian-and-transylvanian-protestantism-1650-1815`, tradition, provisional (as t. 3) | Book III, 1606-1711. MEK's catalogue card says "Nem jogvédett" (not protected); its general copyright page is the site's notice. The label "KIKÖLCSÖNÖZNI NEM SZABAD" is the reading-room library's handling label ("not to be lent"), not a reproduction notice; the header says so |
| S-42, Kazan | `golubinskii_istoriia-russkoi-tserkvi-t2-pervaia-polovina-rus_moskva1900.txt` | 1900 (title page image; the host record says 1901) | rus | `russian-church-stoglav-to-nikon`, context, provisional | The founding of the see in 1555 and "Первымъ архіепископомъ казанскимъ поставленъ былъ 3-го Февраля 1555-го года Гурій" (host lines 38093-38095), with his instruction on converting the Tatars. Toronto scan, no microfilm or reprint notice; the 1965 University Microfilms reprint (`p1istoriiarussko02goluuoft`) was not used |
| S-78, a Georgian original | `anonymous-georgia_chronique-georgienne-fra-kat_brosset1831.txt` | 1831 (title page image, M. DCCC. XXXI; the host record says 1830); the Georgian text 1829 | fra, kat | `georgian-church-1650-1811`, context, needs-ruling | An anonymous chronicle of Karthli, 1373-1703, in Brosset's French, with Louarsab "martyr du Christ" and Kéthéwan; the lithographed Georgian text bound after it is garble in the OCR, so it is quoted only from the page images. Google preamble stripped |
| An Armenian original | `arakel-davrizhetsi_girk-patmuteants-xcl_amsterdam1669.txt` | 1669 (title page image; Armenian year 1118) | xcl | `armenian-apostolic-church-era-8`, tradition; `armenian-christianity-new-julfa`, context; both needs-ruling | The vardapet's Book of Histories from 1605. Very noisy OCR: a second witness only, no line cited. The library's label, barcode and digitisation pages and a handwritten English title leaf stripped |

**The first Apology of May 1618 (finding 1).** Skála díl II prints the smaller apology of the estates whole: the contents list "Menší apologie stavův 144—164" (file line 164); the directors have it read to the commons "slovo od slova, jakž potom i vůbec vytištěna jest" in the narrative of 25 May (file lines 8084-8087); the text runs from file line 8089 to 8624, and the twelve reasons on building churches follow from file line 8632. The header's Content note gives the locus, and a staging row shelves it on `czech-churches-last-century` as the estates' own voice (tradition, needs-ruling).

**Theal vols. 5 and 8 (finding 2).** The batch was right that vol. 5 opens in 1700 and wrong to skip it: from host line 11738 Theal prints papers of 1548-1608 and the treaty of 1629. Vol. 8 (`recordsofsouthea08theaiala`, 1902) holds three shipwreck narratives (1622, 1635, 1647) and Theal's own abstract of documents for 1569-1700. Its church matter is in Theal's abstract, a work of 1902, not in a period voice; the narratives are of wrecks and marches. So it is context only and is logged as located, not taken, to keep the disk small.

**Golubinskii (finding 4).** The second half (1911, 3.4 MB) is kept, as told; with the first half in hand it adds only brief references, so it is listed below as a trim candidate for Mark.

**Georgian and Armenian (findings 5 and 6).** The Chronique and Arakel are taken as above. Paolini and Irbachi's Dittionario giorgiano e italiano (Rome 1629, `ita-bnc-mag-00002919-001`) is logged as located, not taken: a word list, not a church text. Brosset's Collection d'historiens arméniens t. I (1874), which may hold his French Arakel, was not found on archive.org (title "historiens arméniens", "arakel", "tauriz"); the only volume there is t. II (1876), held as the Zakaria file.

**Trubar (finding 7).** Europeana shows that the holder, the National and University Library of Slovenia, publishes the very dLib record of the 1555 Catechismus (URN:NBN:SI:DOC-YWVRXRGL, COBISS 59004928) with the Public Domain Mark 1.0. The rights call for 1555 therefore no longer rests on the date rule alone; the Rights line says so. For 1575, Europeana lists only the Austrian National Library's copy, marked NoC-NC, and not the dLib record; MDZ's own search needs JavaScript and its Trubar prints listed on Europeana do not include either catechism; Tübingen OpenDigi gave no connection; the Google Books API quota was spent. No unrestricted scan of 1575 was found, so the 1575 file stays on its date, and its Rights line names these hosts. No file was replaced.

**Record precision (findings 8-10).** Kiss Áron (OSZK-DK, 403) and Lampe's third copy at Marsh's Library (bot check) are added to the list for a person. The Hodinka note is reworded. For João dos Santos, the Évora print of 1609 (`ethiopiaoriental00sant`, Toronto) is the witness for a quote's Portuguese; its OCR runs the two columns together, so it is not vendored, and the Theal vol. 7 staging note names it. The al-Mashriq lead (the Beirut review from 1898, volumes on archive.org such as `1-1924_202610`, for the synods of 1596, 1598 and 1644 and the Duwayhi annals) is logged, not searched: each volume is a long Arabic text, and a search wants a session of its own.

**Disk, for Mark (finding 11).** The follow-up adds 9.3 MB; nothing was deleted. The review's trim candidates, with their sizes in the tree: Golubinskii t. 2 second half, 3.4 MB (the first half now held); Revue des sciences religieuses 1924, 1.8 MB (a 47-page article); Raynaldus t. 33, 3.7 MB (context for Sulaqa); Roe vol. I, 4.7 MB (two letters on the Codex; valuable on other grounds); the nine Transylvanian diet volumes of batch 5, 12.7 MB (context); the Corpus Juris, 2.8 MB, and the Volumina legum extract, 2.8 MB; Wright's catalogue, three parts, 4.6 MB (a finding aid; the Syriac garbled); Krasinski v1-v2, Fischer t1-t2 and Bauhofer, 4.7 MB together; Theal vols. 4 and 6, 2.8 MB (context); one of the two Duwayhi scans of Shartuni's edition, 1.4 MB each (`duwayhi_tarikh-al-ta-ifa-al-maruniyya-ara_shartuni1890.txt`, `duwayhi_tarikh-al-taifa-al-maruniyya-ara_shartuni189x.txt`). Together about 46.9 MB counting one Duwayhi scan.

### Independent review (Opus, 2026-12-04)

A fresh Opus reviewer that took no part in the batch searched archive.org, Wikisource in six languages, the Commons API, MEK and the web; read 34 headers in full with title-page or body checks; read three title pages in the image; grepped all 87 bodies for reproduction notices and for years 1931-2029; and checked all 70 staging rows against the census windows. Its verdict: **pass with follow-ups.** The rights calls by date hold, no file is dated 1931 or later, Guerreiro Tomo II (1931) is not in the tree, no body carries a reproduction notice, the sixteen corrected claims hold, and no invented quote, office or attribution was found. As in batches 1 to 4, the weak part was the not-found list: four items logged as not found or not open were open, two of them in the batch's own hands. The follow-up checked each finding for itself before acting.

| # | finding | kind | outcome |
|---|---|---|---|
| 1 | The first Apology of May 1618, logged not found, is printed whole in the batch's own Skála díl II | blocking | Done: confirmed (text at file lines 8089-8624, printed pages 144-154); locus in the header, a staging row added, struck from the not-found list here and in the search log |
| 2 | Theal vol. 5 does not begin in 1700 and was wrongly skipped; it holds 1548-1608 papers and the 1629 Mutapa treaty; vol. 8 not mentioned | blocking | Done: the volume does open in 1700, but holds the papers and the treaty (church article at host line 13947); vendored. Vol. 8 judged context only (its church matter is Theal's 1902 abstract) and logged as located, not taken |
| 3 | Bod vol. 2, logged for a person, is open on MEK | blocking | Done: vendored (1890, read in the page images); MEK's card "Nem jogvédett" and the handling label named in the header |
| 4 | Golubinskii t. 2 first half (1900) is open; avoid the 1965 microfilm reprint | blocking | Done: vendored from `istoriiarusskoit03golu` (title page 1900 read in the image; no notice); the second half kept and listed as a trim candidate |
| 5 | Georgian originals open: Brosset's Chronique géorgienne; Paolini's Dittionario (1629) | non-blocking | Done: the Chronique vendored (French of 1831 with the Georgian of 1829, the year read in the image; the host says 1830); the Dittionario logged as located, not taken |
| 6 | An Armenian original exists: Arakel 1669; look for Brosset's Collection t. I | non-blocking | Done: Arakel vendored as a second witness (title page read in the image); t. I not found on archive.org |
| 7 | The Trubar last-resort call looked only on archive.org | non-blocking | Done: Europeana, MDZ, Tübingen and Google Books tried; the 1555 record is marked Public Domain Mark 1.0 by its holder; no other unrestricted 1575 scan; both Rights lines name the hosts; no file replaced |
| 8 | Kiss Áron (1881) is on OSZK-DK, not absent | non-blocking | Done: 403 to a script as well; moved to the list for a person |
| 9 | Lampe has a third copy at Marsh's Library | non-blocking | Done: bot check confirmed; added to the list for a person |
| 10 | (a) Hodinka's 1646 figure is the 1767 report he cites; (b) the 1609 João dos Santos is the better quote witness; (c) the al-Mashriq lead | non-blocking | Done: (a) reworded; (b) confirmed open, OCR garbled (two columns run together), named as the check witness, not vendored; (c) logged |
| 11 | Disk: low-value files to put to Mark | non-blocking (Mark's call) | Listed above with sizes; nothing deleted |
| — | Dates, reproduction notices, stripping, shelves and invented claims | — | Pass; none needed |

## Eras 7 to 9 sweep, batch 6 (2026-12-04): Asia and Latin America, era 7, and the Paraguay missions

Fifty files, 7,632,121 words (counted on the host text kept), about 48 MB, for S-08, S-28, S-29, S-37, S-38, S-40, S-41, S-51, S-60, S-63 and the Asia and Latin America names of group F that batch 7 would otherwise take (S-82, S-84, S-85, S-86, S-88, S-89, S-117, S-121). The record of the search, the hosts reached and the second search is in `Build/Ministry/Operations/Audits/2026-12-04_library-eras7-9-batch6/Search_Log.md`. Every kept word was printed before 1931; where an imprint year is not legible in the OCR the table says whose year it is. Mark's charter: "load sorces into the library, we are completing for both church in conversation and church family tree build the library entries like the current library is populated."

**Mark's rules, as carried out.** An open source in any language is a primary source: 44 of the 50 files are in a language other than English or carry one beside it (Spanish 21, Portuguese 10, French 11, Latin 3 alone and more beside Spanish or French, German 1, and the languages of the region itself: Guaraní in six files, among them the two books of the Guaraní author Nicolás Yapuguay; Tupi in Léry and Anchieta; Quechua, Aymara, Puquina and Mochica in Oré; Chinese and Syriac in Havret). Montoya came first, as Mark asked, in the first edition and a clean reprint, with his Guaraní catechism and vocabulary. The Franciscan voice is Oré, Córdova Salinas, Bishop Cárdenas, Frei Vicente do Salvador, Jaboatão and Thevet; the Guaraní voice is Yapuguay (and the Guaraní of Montoya, Oré and Bolaños's prayers); the crown side is the treaty of 1750, Pombal's Relação, the crown's collection of 1770 and Azara. Licences on uploads were set aside only after another scan had been looked for: Montoya 1639, Thevet and Las Casas came from unrestricted scans of the same edition; Molina's Spanish came in on its date, with the uploader's notice stripped, because no other scan was found on archive.org. Frei Vicente came in the same way in the edition of 1918, but two unrestricted scans of the first printing of 1889 were open; the follow-up brought that printing in and retired the 1918 file (below).

**Already held, so not taken again.** S-63, Junípero Serra: Palóu's Relación of 1787 in Spanish and Williams's English of 1913 are both held. S-117, the Armenians of India: Seth's History of the Armenians in India (1897) is held, though the pass named "no source". S-40, Sahagún: the Spanish of Bustamante's tome III (1830) is held; the Nahuatl of his informants came in with the follow-up (Seler 1890 and 1899, Brinton 1890), but not the Tepeyac passage (below). Vietnam (E7AA-16): Rhodes's catechism, histories and voyages are held.

**Shelves.** Where an entry covers the date of writing the staging row is `needs-ruling` on it: the Jesuits (1540-1650, and 1650-1814), New Spain and the Andes, the Reformed cities, Ming China, the Church of the East on the Silk Road, the Thomas Christians and the Schism of 1552. A contemporary opponent or a later historian is `context`. Portuguese India, Brazil, Palmares and the Caribbean before 1815 have no entry, so their texts are held with no shelf, and so are the Franciscan chronicles of Brazil (no Franciscan entry in eras 7 or 8 yet).

### S-28

| file | year (where read) | language | words | shelf (all `needs-ruling` unless said) | note |
|---|---|---|---:|---|---|
| `montoya-antonio-ruiz_conquista-espiritual-del-paraguay-spa_madrid1639.txt` | 1639 (privilege and tax) | spa | 78,433 | the-society-of-jesus, tradition | The first edition, Seville University scan (Public Domain Mark). The Larramendi upload of the same edition carries CC BY-NC-ND and was not used. OCR poor to fair |
| `montoya-antonio-ruiz_conquista-espiritual-del-paraguay-spa_bilbao1892.txt` | 1892 (record; Bilbao on the title page) | spa | 85,480 | the-society-of-jesus, tradition | The reprint in modern type, with an unsigned 1892 prologue and modernized spelling: the quoting witness. Google preamble stripped |
| `montoya-antonio-ruiz_tesoro-de-la-lengua-guarani-spa-grn_madrid1639.txt` | 1639 (privilege and tax) | spa, grn | 220,139 | the-society-of-jesus, tradition | Guaraní-Spanish vocabulary; the Guaraní needs the page image |
| `montoya-antonio-ruiz_catecismo-de-la-lengua-guarani-grn-spa_madrid1640.txt` | 1640 (record; tax of 1639) | grn, spa | 39,915 | the-society-of-jesus, tradition | Guaraní and Spanish in parallel |
| `ore-luis-jeronimo_rituale-seu-manuale-peruanum-lat-spa-que-aym-puq-omc-grn_naples1607.txt` | 1607 (licence) | lat, spa, que, aym, puq, omc, grn | 128,295 | new-spain-and-andes-mission-born-christianity, tradition | The Franciscan Oré's ritual, with Guaraní texts (the Creed "traduzido con autoridad del ... Obispo del Río de la Plata", the prayers and a catechism). Bolaños is not named in the OCR; Córdova Salinas (below) says Oré printed Bolaños's catechism translation. OCR poor |
| `cordova-salinas-diego-de_vida-virtudes-y-milagros-de-francisco-solano-spa_madrid1643.txt` | 1643 (record; the text dates its second printing 1642) | spa | 209,939 | new-spain-and-andes-mission-born-christianity, tradition | Franciscan life of Solano; the Bolaños passage, "el Apóstol de las Provincias del Río de la Plata" |
| `cardenas-bernardino-de_memorial-y-defensorio-al-rey-spa_1652.txt` | 1652 (inferred, not printed: latest dated document February 1652; the 1768 reprint says presented 26 November 1652) | spa | 91,953 | the-society-of-jesus, context | The Franciscan bishop of Paraguay against the Jesuits of the reductions, presented by Fray Juan de San Diego Villalón. The record's 1640 is wrong. The copy may stop short |
| `techo-nicolas-del_historia-de-la-provincia-del-paraguay-t1-spa_serrano1897.txt` | 1897 (record; read on tome II) | spa | 84,660 | the-society-of-jesus, context | Serrano y Sanz's Spanish of Techo (Latin 1673). Google preamble stripped |
| `techo-nicolas-del_historia-de-la-provincia-del-paraguay-t2-spa_serrano1897.txt` | 1897 (title page) | spa | 65,947 | the-society-of-jesus, context | 1607 to about 1617; the first reductions |
| `techo-nicolas-del_historia-de-la-provincia-del-paraguay-t3-spa_serrano1897.txt` | 1897 (record) | spa | 58,151 | the-society-of-jesus, context | Princeton replacement volume: the bindery's 2004 replacement notice stripped and quoted in the header |
| `techo-nicolas-del_historia-de-la-provincia-del-paraguay-t4-spa_serrano1897.txt` | 1897 (record) | spa | 60,678 | the-society-of-jesus, context | The Mamaluco raids on the Guairá; Princeton replacement volume, notice stripped |
| `techo-nicolas-del_historia-de-la-provincia-del-paraguay-t5-spa_serrano1897.txt` | 1897 (record) | spa | 16,354 | the-society-of-jesus, context | About 1637-1645 |

### S-28 and S-29, the Guaraní voice

| file | year (where read) | language | words | shelf (all `needs-ruling` unless said) | note |
|---|---|---|---:|---|---|
| `yapuguay-nicolas_explicacion-de-el-catechismo-en-lengua-guarani-grn-spa_santa-maria-la-mayor1724.txt` | 1724 (title page) | grn, spa | 116,669 | society-of-jesus-1650-1814, tradition | By Nicolás Yapuguay, "Cacique y Músico de S. María", printed at the reduction; opens with the prayers composed by the Franciscan Bolaños |
| `yapuguay-nicolas_sermones-y-exemplos-en-lengua-guarani-grn-spa-lat_san-francisco-xavier1727.txt` | 1727 (record; licences of 1722) | grn, spa, lat | 76,393 | society-of-jesus-1650-1814, tradition | Printed at San Francisco Xavier; the licence names Paolo Restivo |

### S-29: the Seven Towns, the crown side

| file | year (where read) | language | words | shelf (all `needs-ruling` unless said) | note |
|---|---|---|---:|---|---|
| `portugal-espana_tratado-de-limites-das-conquistas-1750-por-spa-lat_lisboa1750.txt` | 1750 (title page) | por, spa, lat | 46,196 | society-of-jesus-1650-1814, context | The Treaty of Madrid; Article XVI moves the missionaries and Indians from the towns on the east bank of the Uruguay (the seven are not named) |
| `pombal-marques-de_relacao-abbreviada-da-republica-dos-jesuitas-por_lisboa1757.txt` | 1757 (record; no imprint printed) | por, spa | 12,543 | society-of-jesus-1650-1814, context | The crown's account of the war, blaming the Jesuits; with the 1754 convention with the caciques naming "los siete Pueblos". Author by the record only |
| `coleccion-general-de-documentos-tocantes-a-la-tercera-epoca-t4-spa-lat_madrid1770.txt` | 1770 (title page; the record says 1768) | spa, lat | 168,469 | society-of-jesus-1650-1814, context | The crown's collection at the expulsion: Ibáñez's Reyno jesuitico and Henis's diary in its Latin original with Spanish |
| `henis-tadeo-xavier_diario-historico-de-la-rebelion-y-guerra-de-los-pueblos-guaranis-1754-spa-gutenberg.txt` | 1836 (title block) | spa | 29,149 | society-of-jesus-1650-1814, tradition | Gutenberg transcription (Latin-1, transcoded to UTF-8; PG lines stripped) of the Spanish of Henis's diary with Pedro de Angelis's crown-side discourse (signed 1837). The text does not name the printed edition |
| `azara-felix-de_descripcion-e-historia-del-paraguay-t1-spa_madrid1847.txt` | 1847 (record; OCR garbled) | spa | 82,920 | society-of-jesus-1650-1814, context | A crown boundary officer: chapter XIII on how the Jesuits reduced and governed the Indians |

### S-38: the Genevan mission to Guanabara

| file | year (where read) | language | words | shelf (all `needs-ruling` unless said) | note |
|---|---|---|---:|---|---|
| `lery-jean-de_histoire-d-un-voyage-fait-en-la-terre-du-bresil-fra-tup_la-rochelle1578.txt` | 1578 (title page) | fra, tup | 102,028 | the-reformed-cities-zurich-and-geneva, tradition | First edition, "Pour Antoine Chuppin"; the place is the record's (Alden) and Gaffarel's, not printed. Villegagnon's letter to Calvin, the Eucharist quarrel, the Tupi colloquy, the three drowned |
| `lery-jean-de_histoire-d-un-voyage-fait-en-la-terre-du-bresil-t1-fra_gaffarel1880.txt` | 1880 (title page) | fra | 68,247 | the-reformed-cities-zurich-and-geneva, tradition | Gaffarel reprints the second edition (1580), not the first |
| `lery-jean-de_histoire-d-un-voyage-fait-en-la-terre-du-bresil-t2-fra_gaffarel1880.txt` | 1880 (record; colophon 1879) | fra | 65,179 | the-reformed-cities-zurich-and-geneva, tradition | Chapters XII-XXII |
| `thevet-andre_singularitez-de-la-france-antarctique-fra_paris1558.txt` | 1558 (record; privilege year unreadable) | fra | 91,455 | the-reformed-cities-zurich-and-geneva, context | The Franciscan cosmographer at Guanabara, the Catholic counter-witness. Sainte-Geneviève scan (Public Domain Mark); the Padua scan is CC BY-NC-SA and was not used |
| `gaffarel-paul_histoire-du-bresil-francais-au-seizieme-siecle-fra_1878.txt` | 1878 (title page) | fra, lat | 164,460 | the-reformed-cities-zurich-and-geneva, context | Prints Villegagnon's correspondence (letter IV to Calvin) and Barré's letters |
| `crespin_histoire-des-martyrs-t2-fra_benoit-lelievre1887.txt` | 1887 (title page; the record says 1885) | fra | 646,787 | the-reformed-cities-zurich-and-geneva, tradition; the-waldensian-reformed-union and the-huguenots copied from tome I (provisional) | The church gathered "au pays du Brésil" and the three martyrs of 1558 |

### S-82 and S-85: Brazil and Palmares (no row on the tree)

| file | year (where read) | language | words | shelf (all `needs-ruling` unless said) | note |
|---|---|---|---:|---|---|
| `nobrega-manuel-da_cartas-do-brasil-1549-1560-por_valle-cabral1886.txt` | 1886 (title page) | por | 84,511 | the-society-of-jesus, tradition | Valle Cabral's edition (preface signed); with Franco's life of 1719 |
| `anchieta-jose-de_arte-de-grammatica-da-lingoa-mais-usada-na-costa-do-brasil-por-tup_platzmann1874.txt` | 1874 (title page) | por, tup | 26,281 | the-society-of-jesus, tradition | Platzmann's new setting of the Tupi grammar, with his Prolegomena. Neither Coimbra nor 1595 is printed in the OCR |
| `cardim-fernao_narrativa-epistolar-de-uma-viagem-e-missao-jesuitica-por_lisboa1847.txt` | 1847 (record) | por | 25,499 | the-society-of-jesus, tradition | The editor's prologue is unsigned; no editor is named in the header |
| `vasconcelos-simao-de_chronica-da-companhia-de-jesu-do-estado-do-brasil-por_lisboa1663.txt` | 1663 (title page) | por | 257,234 | the-society-of-jesus, context | Tome I |
| `vicente-do-salvador_historia-do-brazil-por_rio1889.txt` | 1889 (title page) | por | 145,166 | no shelf | The Bahian Franciscan's history of 1627 in its first printing, with Capistrano de Abreu's introduction of 1888; Public Domain Mark. It replaces the batch's file of the 1918 edition (180,901 words), which came from a scan with the Brasiliana USP usage notice and is retired to `Archive/Retired-Library-Texts/` (follow-up, below) |
| `jaboatao-antonio-de-santa-maria_novo-orbe-serafico-brasilico-por_lisboa1761.txt` | 1761 (title page) | por, lat | 327,081 | no shelf | The Franciscan chronicle of Brazil, part I |
| `barlaeus-caspar_rerum-per-octennium-in-brasilia-lat_amsterdam1647.txt` | 1647 (title page) | lat | 119,748 | no shelf | Dutch Brazil: the Reformed ministers, classes and synods, the schools for Indians, the Jews of Pernambuco |
| `rocha-pitta-sebastiao-da_historia-da-america-portugueza-por_lisboa1730.txt` | 1730 (title page) | por | 197,014 | no shelf | S-85: the Palmares narrative in Book VIII ("huma Republica", the elected Zombi). The scan the record calls 1730 (historiadaameric01roch) is the 1880 second edition and was not used |

### S-60, S-84, S-86, S-88, S-121: Las Casas, Cartagena, Taki Onqoy, the Caribbean, Garcilaso

| file | year (where read) | language | words | shelf (all `needs-ruling` unless said) | note |
|---|---|---|---:|---|---|
| `las-casas_apologetica-historia-de-las-indias-spa_serrano-y-sanz1909.txt` | 1909 (title page) | spa | 639,238 | new-spain-and-andes-mission-born-christianity, tradition, provisional (as the held Las Casas files) | NBAE 13. The Toronto scan; the Russian-library scan of the same book has unreadable OCR |
| `remesal-antonio-de_historia-de-la-provincia-de-san-vicente-de-chiapa-y-guatemala-spa_madrid1619.txt` | 1619 (record; licences of 1619) | spa | 666,718 | new-spain-and-andes-mission-born-christianity, tradition | The Dominican chronicle of Chiapa, with Las Casas as bishop |
| `fernandez-jose_apostolica-y-penitente-vida-de-pedro-claver-spa_zaragoza1666.txt` | 1666 (title page) | spa | 162,859 | the-society-of-jesus, context | S-84's named want, found by the second search |
| `fleuriau-bertrand-gabriel_vie-du-venerable-pere-pierre-claver-fra_paris1751.txt` | 1751 (title page) | fra, lat | 116,315 | the-society-of-jesus, context | The record's "lat" is wrong |
| `molina-cristobal-de_narratives-of-the-rites-and-laws-of-the-yncas_markham1873.txt` | 1873 (title page) | eng | 71,058 | new-spain-and-andes-mission-born-christianity, tradition | S-86: the "taqui uncu" passage. The scan is a Burt Franklin photo-reprint; its lines are stripped |
| `molina-cristobal-de_relacion-de-las-fabulas-y-ritos-de-los-incas-spa_urteaga1916.txt` | 1916 (dated preface) | spa | 81,172 | new-spain-and-andes-mission-born-christianity, tradition | The Spanish ("taqui ongoy"). The Larramendi upload carries CC BY-NC-ND; no other scan found on archive.org; brought in on its date as a last resort. Two leads for a person with a browser before the file is relied on: Thayer Ojeda's edition in the Revista chilena de historia y geografía, tomo V (Santiago, 1913), which the 1916 text itself cites, and HathiTrust |
| `du-tertre-jean-baptiste_histoire-generale-des-antilles-t1-fra_paris1667.txt` | 1667 (title page) | fra | 216,236 | no shelf | S-88: the Dominican mission, the Caribs of Dominica, the revolt of the enslaved. The Caribs' religion is in tome II, not taken |
| `pelleprat-pierre_relation-des-missions-dans-les-isles-et-la-terre-ferme-fra_paris1655.txt` | 1655 (title page) | fra, Galibi | 48,208 | society-of-jesus-1650-1814, tradition | Chapter VI on the instruction of the enslaved Africans |
| `garcilaso-de-la-vega_comentarios-reales-de-los-incas-t1-spa_lima1918.txt` | 1918 (title page) | spa | 112,082 | new-spain-and-andes-mission-born-christianity, tradition | S-121: Libros I-III (Inca religion in Libro II). The two "1609" uploads are a modernized 2009 transcription, not the princeps, and were not used; the princeps itself is open and came in with the follow-up |

### S-08, S-37, S-51: Portuguese India, the Thomas Christians, the Xi'an stele

| file | year (where read) | language | words | shelf (all `needs-ruling` unless said) | note |
|---|---|---|---:|---|---|
| `bertrand-joseph_la-mission-du-madure-t2-fra_paris1848.txt` | 1848 (title page) | fra, lat | 129,002 | no shelf | S-08: Nobili's letters and Mémoire, 1608-1651, in Bertrand's French (translated and abridged, said in the header), and the Latin Inquisition judgment |
| `archivo-portuguez-oriental_fasciculo-6-supplementos-por_cunha-rivara1876.txt` | 1876 (title leaf) | por | 285,496 | no shelf | S-08: sixteenth-century royal letters for Goa (orders on Hindus and temples) and eighteenth-century documents on conversion and the Goa councils. The scan is the AES photo-reprint of 1992; its lines are stripped |
| `pyrard-francois_voyage-to-the-east-indies-v2-pt1_gray-hakluyt1888.txt` | 1888 (title page) | eng | 124,427 | no shelf | S-08: Goa's churches, the archbishop, the Inquisition, the Christians, 1608-1610 |
| `germann-wilhelm_die-kirche-der-thomaschristen-deu_1877.txt` | 1877 (title page) | deu | 295,860 | st-thomas-christians-under-portuguese-pressure-d and church-of-the-east-schism-of-1552, context | S-37: Mar Joseph, Mar Abraham and the Chaldean bishops; Diamper. Fraktur OCR poor |
| `semedo-alvaro_imperio-de-la-china-y-cultura-evangelica-spa_madrid1642.txt` | 1642 (title page) | spa | 125,334 | china-mission-born-christianity, tradition; the-church-of-the-east-on-the-silk-road, context | S-51: the stone found (Part III, ch. I); the year of finding is unreadable in this OCR |
| `semedo-alvaro_history-of-the-great-and-renowned-monarchy-of-china_london1655.txt` | 1655 (record) | eng | 174,878 | as the Spanish | Part I, ch. 31 |
| `kircher-athanasius_china-monumentis-illustrata-lat_amsterdam1667.txt` | 1667 (title page) | lat | 131,303 | china-mission-born-christianity and the-church-of-the-east-on-the-silk-road, context | The monument with its Latin interpretation; "Anno 1625" |
| `havret-henri_la-stele-chretienne-de-si-ngan-fou-i-ii-iii-fra-zho_chang-hai1895-1902.txt` | 1895, 1897, 1902 (three title leaves) | fra, zho, syc | 223,227 | the-church-of-the-east-on-the-silk-road, context | Variétés sinologiques 7, 12, 20 bound together; part II, ch. I, "La découverte" |

### Held for Mark

- **Sandoval, De instauranda Aethiopum salute (S-84).** The only scan found (`de-instauranda-aethiopum-salute-el-mundo-de-la-esclavitud-negra-en-america`, uploaded by the Fundación Ignacio Larramendi under CC BY-NC-ND 4.0) is, by the Biblioteca Nacional de España's record the upload carries, the Bogotá edition of 1941 (Empresa Nacional de Publicaciones), which reproduces the seventeenth-century print. Its imprint is not legible in the OCR, it holds only the first part of tome I (Libros I-III, with approvals of Cartagena 1642), not the part on the baptism of the enslaved, and its index stops at T. A 1941 book under a restrictive upload, with no legible early imprint, is not brought in on the date of the words without a ruling. The 1627 Seville and 1647 Madrid prints were searched for and not found (below). The follow-up adds what the independent review found: the Larramendi upload is in effect a photographic facsimile of the 1647 Madrid tome I, not of the 1627 Seville print (its OCR opens "TOMO PRIMERO De Instauranda Aethiopum Salute" and the approvals are of Cartagena de las Indias, 16 August 1642), and its OCR shows no 1941 editorial matter (no imprint, preface or notes). Heidelberg University Library has the 1647 edition (https://digi.ub.uni-heidelberg.de/diglit/sandoval1647ga, "Band 1, Madrid, 1647"), behind a bot check, for a person with a browser; its license is still to be read. No scan of the 1627 print was found. So the hold stands, and nothing is vendored: Mark chooses between the Heidelberg scan, once its license is read, and the Larramendi facsimile under the last-resort rule.

### Held for 1 January 2027

- Cartas Avulsas 1550-1568 (Cartas Jesuíticas II, Academia Brasileira, Rio de Janeiro, 1931; `cartas-avulsas-cartas-jesuitas`, title leaf and series list read: 1931). S-82.

### Searched and not found, located and not taken

- **Not found** (queries in the search log; the follow-up's second search is in the same log): the acts of the Goa provincial councils themselves (Archivo Portuguez-Oriental fascicle 4, 1862) and fascicle 1; a Tamil text of Henriques or Nobili printed before 1931; a Paravar-written source; Giamil's Genuinae relationes (1902), with the Mar Abraham documents; Sandoval's print of 1627 (the 1647 edition is at Heidelberg, under "Held for Mark"); Albornoz's papers on Taki Onqoy (first printed after 1931); the Tepeyac passage of Sahagún in Nahuatl; a Japanese account of Shimabara with an unaltered open text, and a confraternity rule; Vincent Soler's letters (their edition is of 1999); a Guaraní-written letter of the 1750s.
- **Found by the follow-up, though the batch logged them "not found":** Techo's Latin of 1673; the acts of the classis of Brazil (Kroniek, Utrecht 1874); the Nahuatl of Sahagún's informants (Seler 1890 and 1899, Brinton 1890); Cardim's Do principio (1881) and Tratados (1925), and his treatise in English in Purchas XVI (1906); Archivo Portuguez-Oriental fascicles 2, 3 and 5; the Garcilaso princeps (Lisbon 1609); the Guaraní memorial of San Luis of 1768 (Parish 1839), with its Spanish (Hernández 1913); the 1889 first printing of Frei Vicente.
- **Found by the second search and taken:** Fernández's life of Claver (Zaragoza 1666), which the pass had listed as wanted.
- **Located, not taken** (a second witness, a later volume or a redundant reprint): Montoya's Arte y bocabulario (1640) and Platzmann's 1876 reprint; the Larramendi upload of Montoya 1639; the 1768 Madrid reprint of Cárdenas's Memorial (tome I of the Colección general); Charlevoix's Histoire du Paraguay (1756) and its English of 1769; Lozano's histories; de Angelis's Colección (1836); Azara tome II (1847, thin for S-29); the Paris 1758 Relação; the manuscript copy of the treaty; Léry's later editions (1580, 1585, 1594, 1600, 1611; Latin 1586); Thevet in Gaffarel's edition (1878) and the Antwerp printing of 1558; Crespin tome II in the Princeton scan; Bertrand tomes I, III and IV; Barros and Couto's Décadas (24 volumes, a secular chronicle); Correia's Lendas; Linschoten; Pyrard's other volumes and the French of 1619; Pagès's narrative volume (première partie, 1869, with Shimabara; the item the batch named for it, `histoiredelarel01paggoog`, is the annexes volume of 1870, which the Library already holds), vendored by the follow-up; Semedo's French of 1667; the other Kircher scans; du Tertre tomes II-IV; Labat (1722); Breton's Carib dictionary (1666); Garcilaso 1918 tomes II-VI; Vasconcelos 1865; the 1858 Jaboatão; Rocha Pitta 1880; Barlaeus 1660; the Toronto Fernández; Fleuriau's sources aside, the Italian and Spanish lives of Claver of 1850-1889.
- **Not taken, with a reason:** the Molina critical edition on archive.org (a modern edition); the Padua Thevet (CC BY-NC-SA, an unrestricted scan exists); the Russian-library Apologética (OCR unreadable; the Toronto scan taken).
- **Hosts for a person with a browser:** the Biblioteca Digital Hispánica (HTTP 403), the Biblioteca Nacional do Brasil's digital library (403), Gallica (403), HathiTrust (403), the Biblioteca Virtual del Patrimonio Bibliográfico (no answer); Google Books' API refused for quota; Gutenberg was down for maintenance (its archive.org mirror was used).

### The Chinese and Japanese Wikisource texts: left by the batch, done by the follow-up

The helper building them was stopped at a permission prompt, so the batch passed them to the follow-up, with Pagès's narrative volume for Shimabara. What was taken and what was not, with the reasons, is under "Follow-up" below.

### What will need our own English

Every text above in Spanish, Portuguese, French, Latin and German, and the Guaraní, Tupi, Quechua, Aymara, Puquina and Mochica. The poor-OCR files (Montoya 1639, Oré, Cordova Salinas, the two Guaraní dictionaries and catechisms, Yapuguay, Germann's Fraktur, Techo tome I) need the page image before a quote is taken. An English text printed before 1931 (Markham's Molina, Pyrard, the Semedo of 1655) is also given in modern English when quoted (INTAKE.md).

### The header review (two Opus reviewers, 2026-12-04)

Two Opus reviewers that took no part in the writing split the 50 files and checked every header against its own file: the title page and year at the cited lines, the rights date, two Content-note loci, the last 80 lines, every year from 1931 to 2029 in the body, any preamble left in, and one staging locus. They found no file with kept text printed after 1930, no notice against reproduction, no preamble or usage notice left in, and every offset correct. The reviewers marked thirteen findings blocking. One, the Princeton date stamps kept in Techo III and IV, was ruled not blocking (below); the other twelve, under the project's rule against unsupported facts, are corrected: an office misnamed in Oré (the licence is the Minister General's); Semedo's Spanish called a version of a Portuguese original and Faria e Sousa called its translator, and the English called a version of the "Relação" (its title page says "Lately written in Italian"), none of which the files say; Techo tomes I and V said to read 1897 on a title leaf that shows no year; a Techo tome III locus that was the Jesuits in Chiloé, not the Guairá (header and staging row); a Techo tome V gloss that misread a sentence about Montoya preaching at Rio de Janeiro; a Nobili letter dated 1658 where the OCR reads 1638; "two survivors" in Léry where the text says trustworthy persons left in Brazil; and four small biographical additions with no cited source: Ibáñez as "ex-Jesuit and crown informant" (dropped), Azara as an army officer (the title page reads "brigadier de la Real Armada"), and Crespin's death year and Gaffarel's dates (kept, now cited to the archive.org record, which gives them; dropped from the Léry tome I header, whose record does not). The non-blocking findings (line numbers, year-hit lists, OCR readings quoted as print, a decree's description) were corrected too. Princeton's 2004 date stamps in Techo III, IV and Garcilaso stay, named, as library stamps did in batch 1.
### Follow-up (2026-12-04): what the independent review found, brought in

Eighteen files, 19.34 MB, about 2.87 million words in the alphabetic files (counted on the text kept) and 36,491 Chinese and Japanese characters, brought in the way the batch's 50 were: header, registry entry, queue row, and a staging file where an entry covers the text. Each archive.org body was checked byte for byte against a second fresh download; the two Brasiliana PDFs were fetched twice and identical, and their pdftotext extractions identical. The Wikisource texts were fetched twice through the MediaWiki API and turned into plain text by one fixed script; the two conversions were identical byte for byte, and each page revision is recorded in its header. One file was retired. Net, `cic/texts` grows by 18.12 MB (19.34 added, 1.22 retired).

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| S-82, Frei Vicente | `vicente-do-salvador_historia-do-brazil-por_rio1889.txt` | 1889 (title page) | por | none | The first printing, Bibliotheca Nacional, with Capistrano's introduction of 1888; Public Domain Mark. Replaces the 1918 file (below) |
| S-28, Techo in Latin | `techo-nicolas-del_historia-provinciae-paraquariae-lat_liege1673.txt` | 1673 (title page and colophon) | lat | `the-society-of-jesus`, context | Liège, Hovius. The Naples copy (Google scan, Public Domain Mark; two Google stamps named in the header); the Seville scan `A1112153` has a noisier OCR and no title page |
| S-82, the classis of Brazil | `kroniek-historisch-genootschap_jaargang-29-1873-nld_utrecht1874.txt` | 1874 (title page) | nld | none | The Kroniek of Utrecht, with the "Classicale Acta van Brazilië" from the first classis at Recife, 1636; "D. Joachimus Solerus" in the acts. Google preamble stripped |
| S-40, Sahagún in Nahuatl | `seler-eduard_altmexikanische-studien-deu-nah_berlin1890.txt` | 1890 (title leaf) | deu, nah | `new-spain-and-andes-mission-born-christianity`, tradition | A Nahuatl chapter of the Madrid materials (the array of the gods) with German |
| S-40 | `seler-eduard_altmexikanische-studien-ii-deu-nah_berlin1899.txt` | 1899 (title leaf) | deu, nah | the same | The Sahagún chapters on the yearly feasts in Nahuatl with German. The Internet Archive's scanning lines stripped |
| S-40 | `brinton-daniel-g_rig-veda-americanus-nah-eng_philadelphia1890.txt` | 1890 (keyed title page) | nah, eng | the same | The twenty hymns with their Nahuatl gloss, from Gutenberg #14993 (its own lines stripped). None of the three prints the Tepeyac passage |
| S-82, Cardim in English | `purchas_hakluytus-posthumus-pilgrimes-v16_1906.txt` | 1906 (title leaf; the record says 1905) | eng | `the-society-of-jesus`, tradition | "A Treatise of Brasill, written by a Portugall", Purchas's English of 1625, with Knivet and Lery |
| S-82, Cardim | `cardim-fernao_do-principio-e-origem-dos-indios-do-brazil-por_rio1881.txt` | 1881 (title page) | por | the same | Brasiliana Digital PDF; its usage notice set aside as a last resort (below) |
| S-82, Cardim | `cardim-fernao_tratados-da-terra-e-gente-do-brasil-por_rio1925.txt` | 1925 (title page and colophon) | por | the same | The three treatises with the 1925 editors' notes; the same notice, the same rule |
| S-08, Goa | `archivo-portuguez-oriental_fasciculo-3-por_cunha-rivara1861.txt` | 1861 (the stripped reprint page; the original leaf's year is not legible) | por | none | The kings' letters and instructions to the viceroys in the sixteenth century, from the Livros das Monções. AES reprint lines stripped |
| S-08, Goa | `archivo-portuguez-oriental_fasciculo-5-parte-1-por_cunha-rivara1865.txt` | 1865 (title leaf) | por | none | Sixteenth-century documents from the Goa registers: the village charters, the pagodes pulled down, conversion |
| S-08, Goa | `archivo-portuguez-oriental_fasciculo-5-parte-2-por_cunha-rivara1865.txt` | 1865 (title leaf) | por | none | The royal provision confirming the chapters of the First Provincial Council of Goa (host lines 11605-11606), with the king's answers to the Council |
| S-121, Garcilaso | `garcilaso-de-la-vega_primera-parte-de-los-commentarios-reales-spa_lisboa1609.txt` | 1609 (title page; colophon 1608) | spa | `new-spain-and-andes-mission-born-christianity`, tradition | The princeps, John Carter Brown copy. The Seville scan lacks the title page and the end; the Rome scan carries Google stamps |
| S-29, a Guaraní-written letter | `parish-woodbine_buenos-ayres-and-the-provinces-of-the-rio-de-la-plata_london1839.txt` | 1839 (title page) | eng, grn | `society-of-jesus-1650-1814`, tradition (appendix no. 5 only) | The San Luis cabildo's memorial of 28 February 1768 in Guaraní, asking that the Jesuits stay. The whole book is 0.77 MB, so it is taken whole |
| S-29, its Spanish | `hernandez-pablo_organizacion-social-de-las-doctrinas-guaranies-t2-spa_barcelona1913.txt` | 1913 (title page) | spa | the same (doc. 64 only) | Doc. 64, the memorial in Spanish "del original Guaraní, publicado por sir Woodbine Parish", with the documents of the reductions. Taken whole (2.31 MB): it is the documents volume of the reductions |
| S-89, Shimabara | `pages_histoire-religion-chretienne-japon-fra_1869.txt` | 1869 (the record's; the beatification of 1867 on the title page) | fra | `kirishitan-japan`, context | Pagès's narrative volume; Chapter VII, 1638-1639, "Insurrection en Arima". The item the batch named for it holds the annexes of 1870, already held. Internet Archive lines stripped |
| S-51, the Chinese response to the stele | `dias-manuel_tang-jingjiao-beisong-zhengquan-lzh_shanghai1878.txt` | 1878 (the re-cut, as the Wikisource edition note gives it) | lzh | `china-mission-born-christianity`, tradition (Li Zhizao and Dias); `the-church-of-the-east-on-the-silk-road`, tradition (the stele text) | Dias's commentary of 1641 with Li Zhizao's 讀景教碑書後 of 1625 and the stele text, from the Waseda scan, every page proofread |
| S-41, a Japanese voice | `fabian-fucan_ha-daiusu-jpn_kiyu-dojin1869.txt` | 1869 (the Commons record of the print) | jpn | `kirishitan-japan`, context | Fabian's 破提宇子 (1620) from the print issued by 杞憂道人, NDL pid 899748. The site's other transcription, 破提宇子 (吉利支丹史料), is a printing of 1935 and was not taken |

**Frei Vicente: the 1918 file retired (finding 1).** Mark's rule sets a site's restriction aside only when no other scan or earlier printing is found. Once an unrestricted scan of the first printing of 1889 was in hand, the 1918 file no longer met that rule. Rewriting its Rights line to say both are held would have been a fix on a fix: it would keep a restriction set aside where the rule no longer allows it. So the 1918 file was moved to `Archive/Retired-Library-Texts/` with a note, its registry entry removed and its queue row marked superseded; no staging row or census source cited it. What is lost: Capistrano's revisions of 1918 and his preface of that year. The 1889 file was taken from `vicente-salvador`; the Annaes volume XIII (`per402630_1885_00013`) is the same text in the Bibliotheca Nacional's journal and was not taken, one scan per edition.

**Cardim: the Brasiliana notice set aside as a last resort (finding 2).** Both BBM-USP PDFs end with the same Brasiliana Digital notice (non-commercial use; asks that the content not be republished online without permission). Before setting it aside the follow-up looked for another scan: archive.org (title, creator and subject searches for Cardim, "principio e origem dos indios" and "tratados da terra e gente": no copy of either edition; Cardim's English is open in Purchas XVI and was taken too), Google Books (API refused for quota) and HathiTrust (HTTP 403). None was found, so both came in on their dates, the notice stripped and quoted in each Rights line.

**Archivo Portuguez-Oriental (finding 2): what the uploads really are.** Read on their own title leaves, the Digital Library of India uploads are: `.344151` and `.485028` fascicle 5 part 1 (1865), not fascicle 1 as the review took them; `.344149` fascicle 2 (a book of privileges kept by the city's chamber, the OCR's "LIVRO DOS PRIVILECI09", Nova Goa 1857); `.344150` and `.484988` fascicle 3; `.344152` and `.484999` fascicle 5 part 2 (1865). `.485028` and `.484988` open in the middle of the volume. Taken, one scan each: fascicle 3 and both parts of fascicle 5, the Goa sources for S-08. Fascicle 2 is located, not taken: it is the city's book of privileges, municipal, with almost no church matter (ten hits for church words in 15,384 lines). Fascicles 1 and 4 (the councils themselves) were not found.

**Sahagún in Nahuatl (finding 2).** All three prints came in: Seler 1890, Seler 1899 and Brinton 1890. None prints the Tepeyac passage in Nahuatl, so that part of S-40's want stays open. They give the Nahuatl voice of the Historia's materials generally.

**The San Luis memorial (finding 2): scope.** Parish's book (0.77 MB) and Hernández's tome II (2.31 MB) were each taken whole rather than as an excerpt: neither is large, and an excerpt would cut the appendix and the document from the volume that dates them. The memorial is of 1768, at the expulsion, not of the 1750s and the Seven Towns, but it answers "a Guaraní-written letter". The shelf rows cover only appendix no. 5 and doc. 64.

**The Chinese and Japanese Wikisource texts (finding 4).** Taken: Dias with Li Zhizao (all five sections, in the order of the scan) and Fabian's 破提宇子 (the 1869 print). Not done: Muraoka's 吉利支丹文学抄 (Kaizōsha, 1926), whose Japanese texts of the mission press (the Sanctos no gosagyō of 1591, the Contemptus mundi of 1610, the Guía do pecador of 1599, the Doctrina) stand on Japanese Wikisource as separate pages. Nine of its fourteen pages were fetched twice and converted; the API then refused the rest (HTTP 429) for over an hour, and one linked page is now a redirect to a title in new characters, whose text has still to be checked against the 1926 print. Each text page also ends with excerpts of Muraoka's appendices placed there by the site's editors, in new characters, which would be stripped. A partial file is not made: a follow-up fetches the five missing pages and builds the one file. Not taken: the two stand-alone stele pages on Chinese Wikisource, 大秦景教流行中國碑頌 (page 25, no base edition stated) and 景教流行中國碑 (page 133051, from the 全唐文): their base is not a stated print, and the stele text is held in Dias and, with the Syriac, in Havret. The 南蛮寺興廃記 (page 48101) was not taken: the page itself says its editors changed the old characters to the new ("「龍」を除く旧字を新字に変換"), so its words are not the print's; and its base is the 史籍集覧 volume 12 of 1906 (明治39, NDL pid 1920329), not 1902 as the page header and the review give. The NDL scan is the route, for a person. Pagès's narrative volume is the Shimabara text taken; no Japanese account of Shimabara with an unaltered open text was found.

**Sandoval (finding 5).** The hold note above now carries the 1647 identification and the Heidelberg lead. Nothing is vendored.

**Leads logged for later (findings 6 and 7).** Molina 1916: Thayer Ojeda's edition (Revista chilena de historia y geografía, tomo V, Santiago 1913) and HathiTrust, for a person with a browser. S-08: Thomas Stephens's Christian Puránna (Mangalore 1907, archive.org `christian-purana-of-fr-thomas-stephens-1907`: its OCR was run in Devanagari mode and is unusable, so it needs a new OCR before use); Giamil 1902 at thecmsindia.org (call no. RR-126/JT) and on HathiTrust; tamildigitallibrary.in and the British Library's Endangered Archives (EAP) were not searched by the batch or the follow-up. None closes S-08's "a Goa or Tamil primary read" alone; fascicles 3 and 5 do.

**Headers (findings 8 and 9).** Germann's header now names all eight "Digitized by Google" lines. The quotations in normalized spelling in the Córdova Salinas and Yapuguay 1724 headers are marked "(spelling normalized)" with the OCR's reading. The follow-up's own headers mark normalized quotations the same way. The Semedo staging note no longer calls Faria e Sousa the translator, which the batch's header review had already dropped from the header.

**Disk, and what is redundant (finding 10, for Mark; nothing deleted).** The review measured `cic/texts` at 4,068,673,658 bytes before this follow-up (3.79 GiB, which `du -sh` shows as 3.8G), of which the `.txt` files are 3,880,594,425 bytes (3.61 GiB) and the rest the XML Bibles and other non-text files. The batch's figure of "3.56 GB" matched none of these and is withdrawn. With this follow-up and batch 7 and the batch 5 follow-up merged, the files in `cic/texts` (leaving out the derived, gitignored `INDEX.sqlite`) come to 4,198,785,196 bytes (3.91 GiB), of which the `.txt` files are 4,010,376,587; the registry's count is 3,994 MB, 98% of the 4 GB planning trigger. This follow-up's own share is 18.12 MB net. Candidates for Mark to trim, with sizes: Crespin tome II, 4.32 MB for about 2,800 lines of Brazil matter; Remesal, 4.45 MB; Montoya's Conquista in the Bilbao reprint of 1892, 0.50 MB, a second witness beside the 1639 (0.49 MB); Gaffarel's Léry tomes I and II, 0.81 MB together, the 1580 text beside the 1578; Techo's Spanish tomes I-V, 1.93 MB together, now a translation beside the Latin of 1673 (the review advises keeping them for readability); and the retired 1918 Frei Vicente, 1.22 MB, now in `Archive/`, not in `cic/texts`.

### Independent review (Opus, 2026-12-04)

A fresh Opus reviewer that took no part in the batch ran a scripted pass over all 50 files (the date line, the title-page year, every year from 1931 to 2029, host words such as Google, Digitized, Brasiliana and Larramendi); read the full header of 14 files; checked 18 quoted loci against the bodies; and searched archive.org, Wikisource, BBM-USP and the web again for the "not found" list. Its verdict: **pass with follow-ups.** No vendored file is unsound; no kept text was printed in 1931 or later; no notice against reproduction is kept or misdescribed. Two findings were blocking, both about the record: several "not found" items were open, and the last-resort call on Frei Vicente rested on a "no other scan" claim that was false. The follow-up checked each finding for itself before acting.

| # | finding | kind | outcome |
|---|---|---|---|
| 1 | Frei Vicente: two unrestricted scans of the 1889 first printing exist, so the last-resort rule was not met | blocking | Done: the 1889 printing vendored from `vicente-salvador`; the 1918 file retired to Archive, not patched; Search_Log and this section corrected |
| 2 | Open items logged "not found": Techo's Latin; the classis acts of Brazil; Sahagún in Nahuatl (Seler 1890, 1899; Brinton); Cardim 1881, 1925 and Purchas XVI; Archivo fascicles 1, 2, 3, 5; the Garcilaso princeps; a Guaraní-written letter (Parish 1839, Hernández 1913) | blocking | Done, each checked: all vendored except fascicle 2 (located, municipal) and "fascicle 1" (the uploads are fascicle 5 part 1); Cardim under the last-resort rule after a search for another scan; the not-found list corrected |
| 3 | Ha Daiusu: one ja.wikisource text is a printing of 1935 | non-blocking | Done: the 1869 print taken, the 1935 printing not |
| 4 | The Chinese and Japanese Wikisource texts exist, with ids | non-blocking | Done in part: Dias with Li Zhizao and Ha Daiusu taken; the stand-alone stele pages and the 南蛮寺興廃記 not taken, with the reasons above; Muraoka's 吉利支丹文学抄 left for a follow-up (the API refused the last five pages) |
| 5 | Sandoval: the upload is a facsimile of the 1647 tome I; Heidelberg has the 1647 edition | non-blocking | Done: the hold note extended; still held for Mark |
| 6 | Molina 1916: Thayer Ojeda's 1913 edition and HathiTrust unsearched | non-blocking | Done: logged as browser leads in the table and above |
| 7 | More S-08 leads (Stephens 1907, Giamil 1902, Tamil hosts) | non-blocking | Done: logged |
| 8 | Germann names 3 of 8 Google stamps | non-blocking | Done: all eight named |
| 9 | Header quotations in normalized spelling (Córdova Salinas, Yapuguay 1724) | non-blocking | Done: marked "(spelling normalized)" with the OCR's reading |
| 10 | Disk figures and trim candidates | non-blocking | Done: the figure corrected and the candidates listed with sizes, for Mark |
| 11 | Confirmed: Cartas Avulsas held for 1931; Cárdenas, the treaty, Henis, Archivo fasc. 6, Montoya 1639, the Princeton stamps; 13 header corrections sampled; holdings; shelf rows | — | None needed |

Not verified by the review or the follow-up: Gallica, the Biblioteca Digital Hispánica, the BVPB, HathiTrust and Google Books full view, which refuse this client and need a person in a browser.

## Eras 7 to 9 sweep, batch 7 (2026-12-04): group F, the items named with no source held

110 files, 14,747,204 words (counted on the host text kept), 100.8 MB added to `cic/texts/` (3,968 MB once merged with batches 5 and 6 and the batch 4 follow-up, 97% of the 4 GB planning trigger). Search record: `Build/Ministry/Operations/Audits/2026-12-04_library-eras7-9-batch7/Search_Log.md`, with the queries and hosts for every item not found.

Group F has 48 items. Nine were already served by batches 1 to 4 (S-16, S-27, S-83, S-87, S-90, S-91, S-92, S-99, S-103); batch 5 claims S-78 to S-81, S-115 and S-116, and batch 6 claims S-82, S-84 to S-86, S-88, S-89, S-117 and S-121, so this batch did not search them. It took the other 25. Four were partly served by texts already held, and this batch adds to them: S-94 and S-119 (Thwaites vols. 1-71 and the Louisiana Code noir of 1724 inside the 1767 Code noir collection), S-120 (Akins 1869, Casgrain's Pèlerinage 1887), S-98 (Bonch-Bruevich's Zhivotnaia kniga 1909), S-97 (David George's account in Rippon's Baptist Annual Register), and S-122 and S-123 (four Danish files brought in by batch 3).

Every year below was read on the title page, in the OCR or on the page image, except where the file's header says otherwise (Villefranche, Spampanato vol. 2, Maury, Desmarets, Vaughan, Tranchepain's English, the Messenger, the Strannik article, Casgrain vol. 1: the header names the source of the year). Every body was compared byte for byte with a second fresh download. Shelf rows are `needs-ruling` on the nearest entry whose window covers the date the words were written, because none of these candidates is on the tree; where no entry covers it, the file has no shelf. The rows move when Mark's rulings place the candidates.

### S-93: Eastern Christians in North America before 1906

| file | year | language | words | shelf |
|---|---|---|---|---|
| `russian-orthodox-american-messenger_1899-1900-rus-eng.txt` | 1899-1900 | rus, eng | 687,183 | `alaskan-mission-herman-veniaminov`, context, needs-ruling |

### S-94: French Louisiana and the Illinois country, 1699-1803 [S]

| file | year | language | words | shelf |
|---|---|---|---|---|
| `hachard_relation-du-voyage-des-dames-religieuses-ursulines-fra_1872.txt` | 1872 | fra | 38,089 | `catholic-church-ancien-regime`, tradition, needs-ruling |
| `tranchepain_relation-du-voyage-des-premieres-ursulines-fra_shea1859.txt` | 1859 | fra | 10,507 | `catholic-church-ancien-regime`, tradition, needs-ruling |
| `tranchepain_account-of-the-voyage-of-the-first-ursulines_shea1887.txt` | 1887 | eng | 5,176 | `catholic-church-ancien-regime`, tradition, needs-ruling |
| `margry_decouvertes-et-etablissements-pt4-fra_1880.txt` | 1880 | fra | 194,189 | `catholic-church-ancien-regime`, context, needs-ruling |

### S-95: The Cherokee: Moravian and Presbyterian missions, Worcester, the Removal

| file | year | language | words | shelf |
|---|---|---|---|---|
| `boudinot-elias_address-to-the-whites_1826.txt` | 1826 | eng | 4,552 | brought in by the batch 2 follow-up for S-23 and S-95 (with the Cherokee Constitution of 1828); this batch's pick was the same scan and was not vendored again |
| `evarts-jeremiah_essays-on-the-present-crisis-william-penn_1829.txt` | 1829 | eng | 70,066 | no shelf |
| `us-supreme-court_worcester-v-georgia-opinion_1832.txt` | 1832 | eng | 27,058 | no shelf |
| `anderson-rufus_memoir-of-catharine-brown_1825.txt` | 1825 | eng | 34,699 | no shelf |
| `schwarze_history-of-the-moravian-missions-among-southern-indian-tribes_1923.txt` | 1923 | eng | 133,197 | no shelf |
| `worcester-boudinot_acts-of-the-apostles-chr_new-echota1833.txt` | 1833 | chr | 17,262 | no shelf |

### S-96: The Middle and Southern colonies' awakening (Log College, Davies, the Separate Baptists at Sandy Creek)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `alexander-archibald_biographical-sketches-of-the-log-college_1845.txt` | 1845 | eng | 100,487 | no shelf |
| `semple_history-of-the-rise-and-progress-of-the-baptists-in-virginia_1810.txt` | 1810 | eng | 140,350 | `the-baptists`, tradition, needs-ruling |
| `purefoy_history-of-the-sandy-creek-baptist-association_1859.txt` | 1859 | eng | 93,908 | `nineteenth-century-baptists`, context, needs-ruling |
| `north-carolina-historical-review_v7-no3-with-morgan-edwards-materials-baptists-north-carolina_paschal1930.txt` | 1930 | eng | 58,542 | `the-baptists`, tradition, needs-ruling |

### S-97: A regional row of British North America after 1763 (Loyalists, Black Loyalists, Methodists of Upper Canada, the Kirk)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `methodist-magazine_volume-for-1798-with-memoirs-of-boston-king_whitfield1798.txt` | 1798 | eng | 327,850 | `the-methodist-revival`, tradition, needs-ruling |
| `playter_history-of-methodism-in-canada_1862.txt` | 1862 | eng | 171,042 | `nineteenth-century-methodism`, context, needs-ruling |
| `gregg_history-of-the-presbyterian-church-in-the-dominion-of-canada_1885.txt` | 1885 | eng | 202,759 | no shelf |

### S-98: The Doukhobors' move to Canada

| file | year | language | words | shelf |
|---|---|---|---|---|
| `canada-parliament_papers-relating-to-the-holding-of-homestead-entries-by-doukhobors_1907.txt` | 1907 | eng | 19,505 | no shelf |
| `tchertkoff_christian-martyrdom-in-russia_1897.txt` | 1897 | eng | 30,842 | no shelf |
| `maude-aylmer_peculiar-people-the-doukhobors_1904.txt` | 1904 | eng | 104,986 | no shelf |
| `novitskii_o-dukhobortsakh-rus_kiev1832.txt` | 1832 | rus | 24,850 | no shelf |
| `bonch-bruevich_dukhobortsy-v-kanadskikh-preriiakh-rus_1918.txt` | 1918 | rus | 64,198 | no shelf |
| `biriukov_dukhobortsy-sbornik-statei-rus_moskva1908.txt` | 1908 | rus | 57,839 | no shelf |

### S-100: The Dutch Reformed Church after 1650

| file | year | language | words | shelf |
|---|---|---|---|---|
| `ypeij-dermout_geschiedenis-der-nederlandsche-hervormde-kerk-d3-nld_1824.txt` | 1824 | nld | 260,222 | no shelf |
| `ypeij-dermout_geschiedenis-der-nederlandsche-hervormde-kerk-d4-nld_1827.txt` | 1827 | nld | 214,441 | no shelf |
| `reitsma_geschiedenis-van-de-hervorming-en-de-hervormde-kerk-der-nederlanden-2e-druk-nld_1899.txt` | 1899 | nld | 185,891 | no shelf |
| `hansen-maurice_reformed-church-in-the-netherlands-1340-1840_1884.txt` | 1884 | eng | 88,174 | no shelf |
| `hervormde-kerk_algemeen-reglement-voor-het-bestuur-der-hervormde-kerk-nld_landsdrukkerij1816.txt` | 1816 | nld | 4,578 | no shelf |

### S-101: The Labadists and Jean de Labadie

| file | year | language | words | shelf |
|---|---|---|---|---|
| `schurman_eukleria-seu-melioris-partis-electio-lat_altona1673.txt` | 1673 | lat | 50,517 | no shelf |
| `james-bartlett_labadist-colony-in-maryland_jhu1899.txt` | 1899 | eng | 17,880 | no shelf |
| `danckaerts-sluyter_journal-of-a-voyage-to-new-york-1679-80_murphy1867.txt` | 1867 | eng | 175,352 | no shelf |
| `sambuc_jean-de-labadie-sa-vie-et-ses-ecrits-fra_strasbourg1869.txt` | 1869 | fra | 9,562 | no shelf |
| `desmarets_histoire-curieuse-de-la-vie-de-jean-de-labadie-fra_la-haye1670.txt` | 1670 | fra | 91,881 | no shelf |

### S-102: The Swiss Reformed churches

| file | year | language | words | shelf |
|---|---|---|---|---|
| `good-james-i_history-of-the-swiss-reformed-church-since-the-reformation_1913.txt` | 1913 | eng | 151,430 | no shelf |
| `vinet_essai-sur-la-manifestation-des-convictions-religieuses-fra_paris1842.txt` | 1842 | fra | 155,113 | no shelf |
| `vinet_essay-on-the-profession-of-personal-religious-conviction_1843.txt` | 1843 | eng | 168,505 | no shelf |
| `malan_life-labours-and-writings-of-caesar-malan_nisbet1869.txt` | 1869 | eng | 144,089 | no shelf |
| `maury-leon_le-reveil-religieux-dans-l-eglise-reformee-a-geneve-t2-fra_fischbacher1892.txt` | 1892 | fra | 109,460 | no shelf |

### S-104: The nineteenth-century Catholic congregations (Salesians and others)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `bosco_storia-sacra-ita_speirani1847.txt` | 1847 | ita | 57,748 | `catholic-church-long-nineteenth-century`, tradition, needs-ruling |
| `bosco_storia-ecclesiastica-ad-uso-della-gioventu-ita_oratorio1872.txt` | 1872 | ita | 135,803 | `catholic-church-long-nineteenth-century`, tradition, needs-ruling |
| `bosco_life-of-dominic-savio_salesian-press1915.txt` | 1915 | eng | 29,109 | `catholic-church-long-nineteenth-century`, tradition, needs-ruling |
| `villefranche_vie-de-dom-bosco-8e-ed-fra_bloud-barral1888.txt` | 1888 | fra | 114,478 | `catholic-church-long-nineteenth-century`, context, needs-ruling |
| `heimbucher_die-orden-und-kongregationen-der-katholischen-kirche-2-aufl-bd3-deu_schoeningh1908.txt` | 1908 | deu | 286,394 | `catholic-church-long-nineteenth-century`, context, needs-ruling |

### S-105: The Prussian Union

| file | year | language | words | shelf |
|---|---|---|---|---|
| `nitzsch_urkundenbuch-der-evangelischen-union-deu_bonn1853.txt` | 1853 | deu | 50,581 | `confessional-lutheran-revival-emigrations`, context, needs-ruling |
| `foerster-erich_die-entstehung-der-preussischen-landeskirche-bd1-2-deu_mohr1905-1907.txt` | 1905-1907 | deu | 325,649 | `confessional-lutheran-revival-emigrations`, context, needs-ruling |
| `wangemann_sieben-buecher-preussischer-kirchengeschichte-bd3-deu_berlin1860.txt` | 1860 | deu | 241,801 | `confessional-lutheran-revival-emigrations`, context, needs-ruling |
| `scheibel_nachrichten-vom-neuesten-zustande-der-lutherischen-kirche-in-schlesien-deu_nuernberg1833.txt` | 1833 | deu | 19,067 | `confessional-lutheran-revival-emigrations`, tradition, needs-ruling |

### S-106: Sir Thomas More and John Fisher

| file | year | language | words | shelf |
|---|---|---|---|---|
| `more-thomas_utopia-lat-eng_lupton1895.txt` | 1895 | lat, eng | 164,573 | no shelf |
| `more-thomas_dialogue-of-comfort-against-tribulation_dolman1847.txt` | 1847 | eng | 126,373 | `the-tridentine-church`, tradition, needs-ruling |
| `roper-william_life-of-sir-thomas-more_singer1822.txt` | 1822 | eng | 75,682 | `the-tridentine-church`, tradition, needs-ruling |
| `fisher-john_english-works-pt1_mayor-eets1876.txt` | 1876 | eng | 201,843 | `the-tridentine-church`, tradition, needs-ruling |
| `bridgett_life-and-writings-of-sir-thomas-more_1891.txt` | 1891 | eng | 177,390 | `the-tridentine-church`, context, needs-ruling |

### S-107: The Dissolution of the monasteries and the Pilgrimage of Grace

| file | year | language | words | shelf |
|---|---|---|---|---|
| `wright-thomas_three-chapters-of-letters-suppression-of-monasteries_camden1843.txt` | 1843 | eng | 109,804 | `the-english-reformation-and-elizabethan-settleme`, tradition, needs-ruling |
| `english-historical-review_v5-with-aske-narrative-and-examination_bateson1890.txt` | 1890 | eng | 454,335 | `the-english-reformation-and-elizabethan-settleme`, context, needs-ruling |
| `dodds_pilgrimage-of-grace-1536-1537-v1_1915.txt` | 1915 | eng | 182,979 | `the-english-reformation-and-elizabethan-settleme`, context, needs-ruling |
| `dodds_pilgrimage-of-grace-1536-1537-v2_1915.txt` | 1915 | eng | 186,319 | `the-english-reformation-and-elizabethan-settleme`, context, needs-ruling |

### S-108: William Laud, the Caroline divines, Lancelot Andrewes and John Donne

| file | year | language | words | shelf |
|---|---|---|---|---|
| `laud_works-v3-devotions-diary-history-of-troubles_lact1853.txt` | 1853 | eng | 178,806 | `the-english-reformation-and-elizabethan-settleme`, tradition, needs-ruling |
| `andrewes_ninety-six-sermons-v1_lact1841.txt` | 1841 | eng | 214,807 | `the-english-reformation-and-elizabethan-settleme`, tradition, needs-ruling |
| `andrewes_preces-privatae-grc-lat_pickering1848.txt` | 1848 | grc, lat | 61,450 | `the-english-reformation-and-elizabethan-settleme`, tradition, needs-ruling |
| `andrewes_preces-privatae_brightman1903.txt` | 1903 | eng | 145,823 | `the-english-reformation-and-elizabethan-settleme`, tradition, needs-ruling |
| `donne_devotions-upon-emergent-occasions_sparrow1923.txt` | 1923 | eng | 63,632 | `the-english-reformation-and-elizabethan-settleme`, tradition, needs-ruling |
| `taylor-jeremy_rule-and-exercises-of-holy-living_pickering1847.txt` | 1847 | eng | 133,168 | `the-english-reformation-and-elizabethan-settleme`, tradition, needs-ruling |

### S-109: Jenny Geddes and the Prayer Book riot

| file | year | language | words | shelf |
|---|---|---|---|---|
| `baillie_letters-and-journals-v1_bannatyne1841.txt` | 1841 | eng | 286,216 | `the-scottish-reformation-and-kirk`, tradition, needs-ruling |
| `gordon-james_history-of-scots-affairs-v1_spalding1841.txt` | 1841 | eng | 136,401 | `the-scottish-reformation-and-kirk`, context, needs-ruling |
| `rothes_relation-of-proceedings-concerning-the-affairs-of-the-kirk_bannatyne1830.txt` | 1830 | eng | 108,133 | `the-scottish-reformation-and-kirk`, tradition, needs-ruling |
| `church-of-scotland_scottish-liturgy-1637-book-of-common-prayer_cooper1904.txt` | 1904 | eng | 105,010 | `the-scottish-reformation-and-kirk`, tradition, needs-ruling |

### S-110: The Venetian Interdict (with Paolo Sarpi)

| file | year | language | words | shelf |
|---|---|---|---|---|
| `venetian-interdict_raccolta-degli-scritti-pt1-ita-lat_coira1607.txt` | 1607 | ita | 224,367 | `the-tridentine-church`, tradition, needs-ruling |
| `sarpi_historia-particolare-paolo-v-republica-di-venetia-ita_mirandola1624.txt` | 1624 | ita | 85,541 | `the-tridentine-church`, tradition, needs-ruling |
| `sarpi_history-of-the-quarrels-of-pope-paul-v-with-the-state-of-venice_bill1626.txt` | 1626 | eng | 123,964 | `the-tridentine-church`, tradition, needs-ruling |
| `micanzio_vita-del-padre-paolo-ita_leida1646.txt` | 1646 | ita | 62,657 | `the-tridentine-church`, tradition, needs-ruling |
| `micanzio_life-of-the-most-learned-father-paul_moseley1651.txt` | 1651 | eng | 77,260 | `the-tridentine-church`, tradition, needs-ruling |

### S-111: Giordano Bruno

| file | year | language | words | shelf |
|---|---|---|---|---|
| `bruno-giordano_opere-italiane-v1-dialoghi-metafisici-ita_gentile1907.txt` | 1907 | ita | 150,807 | no shelf |
| `bruno-giordano_opere-italiane-v2-dialoghi-morali-ita_gentile1908.txt` | 1908 | ita | 163,341 | no shelf |
| `spampanato_vita-di-giordano-bruno-con-documenti-v2-ita_principato1921.txt` | 1921 | ita | 148,844 | no shelf |
| `bruno-giordano_spaccio-della-bestia-trionfante-expulsion-of-the-triumphant-beast_1713.txt` | 1713 | eng | 79,552 | no shelf |

### S-112: The Spanish Armada

| file | year | language | words | shelf |
|---|---|---|---|---|
| `fernandez-duro_la-armada-invencible-t1-spa_rivadeneyra1884.txt` | 1884 | spa | 139,041 | no shelf |
| `fernandez-duro_la-armada-invencible-t2-spa_rivadeneyra1885.txt` | 1885 | spa | 148,492 | no shelf |
| `ribadeneira_confessiones-epistolae-aliaque-scripta-inedita-t2-spa-lat_mhsi1923.txt` | 1923 | lat, spa, ita | 193,174 | `the-society-of-jesus`, tradition, needs-ruling |
| `laughton_state-papers-relating-to-the-defeat-of-the-spanish-armada-v1_navy-records1894.txt` | 1894 | eng | 132,677 | no shelf |
| `laughton_state-papers-relating-to-the-defeat-of-the-spanish-armada-v2_navy-records1894.txt` | 1894 | eng | 136,338 | no shelf |
| `allen-william_admonition-to-the-nobility-and-people-of-england_1588.txt` | 1588 | eng | 20,360 | `recusant-english-catholicism`, tradition, needs-ruling |

### S-113: Moriscos and conversos in Spain

| file | year | language | words | shelf |
|---|---|---|---|---|
| `janer_condicion-social-de-los-moriscos-de-espana-spa_rah1857.txt` | 1857 | spa | 176,018 | `the-tridentine-church`, context, needs-ruling |
| `fonseca-damian_justa-expulsion-de-los-moriscos-spa_roma1612.txt` | 1612 | spa | 200,226 | `the-tridentine-church`, tradition, needs-ruling |
| `lea_moriscos-of-spain_1901.txt` | 1901 | eng | 148,927 | `the-tridentine-church`, context, needs-ruling |
| `amador-de-los-rios_historia-de-los-judios-de-espana-y-portugal-t3-spa_1876.txt` | 1876 | spa | 194,894 | no shelf |

### S-114: Rosicrucians and Paracelsus

| file | year | language | words | shelf |
|---|---|---|---|---|
| `rosicrucian-manifestos_fama-fraternitatis-und-confessio-deu_danzig1615.txt` | 1615 | deu | 20,332 | no shelf |
| `andreae-johann-valentin_chymische-hochzeit-christiani-rosencreutz-deu_zetzner1616.txt` | 1616 | deu | 38,302 | no shelf |
| `vaughan-thomas_fame-and-confession-of-the-fraternity-of-r-c_calvert1652.txt` | 1652 | eng | 23,825 | no shelf |
| `waite_real-history-of-the-rosicrucians_redway1887.txt` | 1887 | eng | 137,305 | no shelf |
| `paracelsus_hermetic-and-alchemical-writings-v2_waite1894.txt` | 1894 | eng | 201,012 | no shelf |
| `paracelsus_opera-buecher-und-schrifften-ander-theyl-deu_zetzner1616.txt` | 1616 | deu | 674,023 | no shelf |

### S-118: Orthodoxy in Siberia

| file | year | language | words | shelf |
|---|---|---|---|---|
| `imperial-archaeographic-commission_sibirskie-letopisi-rus_1907.txt` | 1907 | rus | 140,885 | no shelf |
| `butsinskii_kreshchenie-ostiakov-i-vogulov-pri-petre-velikom-rus_kharkov1893.txt` | 1893 | rus | 29,053 | no shelf |
| `makarii-hieromonk_zapiski-berezovskom-okruge-tobolskoi-eparkhii-1832-rus_strannik1866.txt` | 1866 | rus | 4,703 | `russian-church-synodal-century`, tradition, needs-ruling |
| `pravoslavnoe-missionerskoe-obshchestvo_sbornik-svedenii-o-pravoslavnykh-missiiakh-kn1-2-rus_moskva1872.txt` | 1872 | rus | 146,515 | `russian-church-synodal-century`, tradition, needs-ruling |
| `innokentii-veniaminov_pisma-kn2-1855-1865-rus_barsukov1898.txt` | 1898 | rus | 123,314 | `russian-church-synodal-century`, tradition, needs-ruling |
| `lansdell_through-siberia-5th-ed_sampson-low1883.txt` | 1883 | eng | 272,032 | `russian-church-synodal-century`, context, needs-ruling |

### S-119: Kateri Tekakwitha

| file | year | language | words | shelf |
|---|---|---|---|---|
| `walworth-ellen_life-and-times-of-kateri-tekakwitha_peter-paul1891.txt` | 1891 | eng | 90,802 | no shelf |
| `chauchetiere_vie-de-la-b-catherine-tegakouita-fra_shea1887.txt` | 1887 | fra | 31,747 | `society-of-jesus-1650-1814`, tradition, needs-ruling |
| `cholenec_catherine-tegahkouita-la-sainte-sauvagesse-fra_1914.txt` | 1914 | fra | 8,645 | `society-of-jesus-1650-1814`, tradition, needs-ruling |
| `burtin_vie-de-catherine-tekakouitha-fra_1894.txt` | 1894 | fra | 18,101 | no shelf |

### S-120: The Acadians

| file | year | language | words | shelf |
|---|---|---|---|---|
| `casgrain_collection-de-documents-inedits-sur-le-canada-t1-documents-sur-l-acadie-fra-eng_1888.txt` | 1888 | fra, eng | 79,633 | no shelf |
| `casgrain_collection-de-documents-inedits-sur-le-canada-t2-fra-eng_1889.txt` | 1889 | fra, eng | 80,768 | no shelf |

### S-122: Soren Kierkegaard

| file | year | language | words | shelf |
|---|---|---|---|---|
| `kierkegaard_samlede-vaerker-2nd-ed-bd12-indovelse-i-christendom-dan_gyldendal1929.txt` | 1929 | dan | 171,096 | `laestadianism-and-the-nordic-revivals`, tradition, needs-ruling (follow-up) |
| `kierkegaard_samlede-vaerker-2nd-ed-bd11-sygdommen-til-doden-dan_gyldendal1929.txt` | 1929 | dan | 93,146 | `laestadianism-and-the-nordic-revivals`, tradition, needs-ruling (follow-up) |
| `kierkegaard_selections-from-the-writings-of-kierkegaard_hollander1923.txt` | 1923 | eng | 84,937 | `laestadianism-and-the-nordic-revivals`, tradition, needs-ruling, two rows: In Vino Veritas (1845) and the selections of 1850 and 1855 (follow-up) |

### S-123: N. F. S. Grundtvig

| file | year | language | words | shelf |
|---|---|---|---|---|
| `grundtvig_udvalgte-skrifter-bd4-kirkens-gienmaele-dan_begtrup1906.txt` | 1906 | dan | 255,764 | no shelf |
| `grundtvig_udvalgte-skrifter-bd5-om-religions-frihed-dan_begtrup1907.txt` | 1907 | dan | 281,396 | no shelf |
| `grundtvig_udvalgte-skrifter-bd9-den-christelige-bornelaerdom-dan_begtrup1909.txt` | 1909 | dan | 206,246 | `laestadianism-and-the-nordic-revivals`, tradition, needs-ruling, the writings of 1844-61 (follow-up) |
| `danish-evangelical-lutheran-synods-in-america_hymnal-for-church-and-home_blair1927.txt` | 1927 | eng | 112,089 | no shelf |


### Original-language sources: found, and searched for and not found

- Found: Danish (Kierkegaard's Indøvelse and Sygdommen, Begtrup's Grundtvig); Italian (Bosco's own Storia sacra and Storia ecclesiastica; the Raccolta of the Interdict writings, Sarpi's Historia, Micanzio's Vita; Gentile's Bruno and Spampanato's documents); Spanish (Janer, Fonseca, Amador de los Ríos, Fernández Duro, Ribadeneira's Exortación in the MHSI volume); Latin (Utopia, Schurman's Eukleria, Andrewes's Preces with the Greek, the Latin pieces of the Raccolta and of Ribadeneira); Dutch (Ypeij and Dermout, Reitsma, the Algemeen Reglement of 1816); German (Nitzsch, Foerster, Wangemann, Scheibel, the Fama and Confessio, the Chymische Hochzeit, Huser's Paracelsus, Heimbucher); French (Hachard, Tranchepain, Margry, Chauchetière, Cholenec, Burtin, Casgrain, Villefranche, Sambuc, Desmarets, Vinet, Maury); Russian (the Russian Orthodox American Messenger, Novitskii, Biriukov, Bonch-Bruevich, the Siberian chronicles, Butsinskii, the Berezov mission journal of 1832, the Missionary Society's Sbornik, Innocent's letters); Cherokee (the Acts of 1833, OCR unusable); Scots (Baillie, Rothes, Gordon).
- Searched for and not found: Toth's own tract in Russian or Rusyn, and anything by Raphael Hawaweeny in Arabic; Labadie's own French works and Dittelbach's Dutch; the Dutch Eukleria of 1684; Bosco's Il giovane provveduto, the Regole and Lemoyne; the Italian Ubaldini on the Armada; Bleda's Defensio fidei, and his Corónica in usable OCR; the Kassel Fama of 1614 and the Latin Confessio; the Lives of Filofei, Barsukov's other books of letters; a German Grundtvig before 1932. Found later by the independent review and brought in by the follow-up: Paracelsus's theological writings (1923), the first printings of Kierkegaard's Sygdommen, Indøvelse and Efterskrift and of Grundtvig's Kirkens Gienmæle (CC0 transcriptions on tekster.kb.dk); Novitskii's Kratkoe opisanie is located on HathiTrust, for a person. Full list, with hosts and queries: the Search_Log.

### Searched and not found (English and other)

Tennent's Danger of an Unconverted Ministry (1740), only on Evans TCP, which refuses this client; Marrant's Journal (1790) as text (archive.org `00000037` holds page images only, under the Public Domain Mark: the batch wrongly logged it as metadata only); an English life of Toth before 1932; the Springplace records and the Moravian Periodical Accounts of 1800-1840 in print; a Voetian or Cocceian treatise after 1650 in usable OCR; Hundeshagen and Hagenbach on the Swiss churches; an English account of the Prussian Union before 1932; the 1822 Agende; More's trial record printed on its own; More's Latin letters before 1932; Letters and Papers vol. XI; Donne's LXXX Sermons in usable OCR; Berti's Documenti on Bruno (1880); Huser's Basel quarto. Found later by the review and brought in by the follow-up: the Cherokee Phoenix as text (Library of Congress OCR) and Ryther's Discourse (1590, Ubaldini's narrative in English); Le Loutre's autobiography is a 1931 imprint and waits (below). S-109, where the name first appears: see the follow-up below; Baker's Chronicle of 1670 names her, so the batch's "earliest naming seen is Skinner (1788)" no longer holds.

### Located, not taken (with the reason)

- Size against value, or a better witness taken: Rastell's 1557 Workes of More (7.2 MB, blackletter OCR poor to fair); Fisher's Latin Opera (Würzburg 1597, 6 MB); Bridgett's Life of Fisher (1888); Letters and Papers vol. XII pt 1 and Gasquet (Dodds taken); the Valor Ecclesiasticus; Laud's Works vol. IV; Alford's Donne vol. V; Cosin's Works; Row's Historie (1842), Guthry's Memoirs (1702) and Spalding's Memorialls; Ribadeneira's Obras escogidas (BAE, 1868); Hapgood's Service Book (1906, at the edge of the candidate's window); Le Page du Pratz; Margry part 5; Benedict vol. 2; Ryerson's Canadian Methodism and Loyalists; Rameau's Une colonie féodale and Richard's Acadia; Elkinton (1903); Ypeij and Dermout vols. 1-2 and the notes; Reitsma's first edition (1893); Goebel vol. 2 (1852, Fraktur OCR poor); Yvon's L'impiété convaincue; Hottinger (1729, OCR poor); Wangemann vols. 1-2 (OCR unusable); the Agende of 1829 (OCR poor); Waite's Paracelsus vol. I; the Lagarde Bruno and the Opera latine; Berti's Vita, Frith, McIntyre and Williams's Heroic Enthusiasts; Cornet's Paolo V e la Repubblica Veneta (1859); Robertson's Sarpi; the Raccolta part 2; Aznar Cardona's Expulsión justificada (1612; Fonseca taken, better OCR); Boronat, Danvila and Lea's Inquisition of Spain; the aljamiado texts of 1888 (printed in Arabic script, the OCR has the prologue only); Jeanne Jugan et les Petites Sœurs des Pauvres (2nd ed., the record's 1895); Kierkegaard's Samlede Værker vols. 3, 4 and 7 and the German Angriff auf die Christenheit (1896) and Einübung (1878); Begtrup vols. 1-3, 6-8 and 10; the Pamiatniki sibirskoi istorii, the Altai mission books of 1864-65, Butsinskii on the Siberian archbishops, Fischer's Sibirische Geschichte; the Cherokee Hymns (1841) and the Gospel of 1850 (syllabary OCR poor).
- Rejected for a notice or a licence: the Eukleria scan `ned-kbn-all-00002533-002`, every frame stamped "Early European Books, Copyright © 2011 ProQuest LLC" (the Columbia scan of the same 1673 edition taken); the National Library of Scotland scans of Gordon, Row and the Rothes relation under CC BY-NC-SA 2.5 Scotland (licence-free scans of the same editions taken); Bleda's Corónica upload under CC BY-NC-ND 4.0 (the open scan of it has unusable OCR); the "Toth, Where to Seek the Truth" upload, a translation of 1994.

### Held for Mark

None. No licence question needed his call: each restricted upload had an unrestricted scan of the same edition, or was not needed.

### Waits for 1 January 2027 (1931 imprints)

Sudhoff's Paracelsus, Sämtliche Werke, Abt. 1, Band 13 (title page 1931; archive.org `b31365152_0013`); Le Loutre's autobiography, ed. Albert David, Nova Francia VI no. 1 (Paris, Jan.-Feb. 1931), pp. 1-34 (no scan located). Each has a queue row, not yet downloaded. Band 14 (1933) is not taken. More's English Works vol. 2 is no longer counted here: see the follow-up below (it appears to have first appeared in 1927).

### Hosts

Google Books (quota), Gallica, the Biblioteca Digital Hispánica, BVPB, Evans TCP, Georgia Historic Newspapers, adl.dk, da.wikisource, dlib.rsl.ru and rusneb.ru were not reached; tekster.kb.dk was not reached by the batch and was by the follow-up; HathiTrust was not tried by the batch, and the follow-up found its catalogue API answers while its viewer refuses this client. For a person with a browser: Tennent 1740 and Marrant 1790 on Evans TCP; Labadie's own prints and Dittelbach on Gallica; Novitskii (1884) on HathiTrust (`coo.31924028469462`, `njp.32101068578978`, full view); a 1927 printing of More's English Works vol. 2 on HathiTrust; the 1863 Il giovane provveduto PDF reported at donboscosanto.eu (unverified).

### Trim candidates for Mark (nothing deleted)

The largest files this batch added, with the review's ranking (sizes in the tree, decimal MB): the English Historical Review vol. V, 3.11 MB (Aske's two documents are a few thousand of its 55,000 lines; first cut: extract the Aske pages); Huser's Paracelsus Ander Theyl, 3.96 MB (medical and philosophical, no theology; cut to the named treatises, or drop it now that the 1923 theology is in); the Methodist Magazine 1798, 1.82 MB (cut to Boston King's memoir); the Russian Orthodox American Messenger 1899-1900, 7.09 MB (the Toth and Hawaweeny issues are a small part; keep, or cut to them); Heimbucher bd3, 2.02 MB; Foerster, 2.33 MB; Lansdell, 1.82 MB; Gregg, 1.41 MB; Amador de los Ríos t3, 1.36 MB; Begtrup bd5, 1.66 MB, and bd9, 1.22 MB (optional once the CC0 Gienmæle of 1825 is in; bd9 now carries a shelf row); Ypeij and Dermout d3, 1.92 MB, and d4, 1.59 MB (keep one). Nothing is deleted without Mark's word.

### What will need our own English

Every non-English file above (Danish, Italian, Spanish, Latin, Greek, Dutch, German, French, Russian, Cherokee), and, under the intake rule for English printed before 1931, the quotations a Representative would speak from the sixteenth- and seventeenth-century English (More, Fisher, Roper, Andrewes, Donne, Laud, Allen, the 1626 and 1651 Sarpi and Micanzio, Baillie, Rothes, Gordon, the 1637 Liturgy). Hollander's Kierkegaard (1923), Brightman's Andrewes (1903) and Robynson's Utopia are cross-checks for their originals.

### Follow-up (2026-12-04): what the independent review found, brought in

Nine files, 660,460 words (counted on the text kept), 4.07 MB, brought in the way the batch's 110 were: header, registry entry, queue row, and a staging row where an entry covers the date of writing. Each archive.org body equals the size the item lists and was checked byte for byte against a second fresh download. The tekster.kb.dk pages, the Runeberg text and the Library of Congress page OCR were each fetched twice and assembled twice by one fixed script; each pair is identical. Queue rows were also added for the two 1931 waits, for More's English Works vol. 2, for Novitskii and for Marrant. The Spampanato vol. 2 header now cites the title page of vol. 1.

| want | file | date read | language | shelf | note |
|---|---|---|---|---|---|
| S-122 | `kierkegaard_sygdommen-til-doden-first-printing-dan_reitzel1849.txt` | 1849 (title page of the first printing) | dan | `laestadianism-and-the-nordic-revivals`, tradition, needs-ruling | The first printing, from Søren Kierkegaards Skrifter on tekster.kb.dk (CC0). Clean text |
| S-122 | `kierkegaard_indovelse-i-christendom-first-printing-dan_reitzel1850.txt` | 1850 (the same) | dan | the same | As above |
| S-122 | `kierkegaard_afsluttende-uvidenskabelig-efterskrift-first-printing-dan_reitzel1846.txt` | 1846 (the same) | dan | the same | The Efterskrift, which the batch did not take; 217,462 words |
| S-123 | `grundtvig_kirkens-gienmaele-first-printing-dan_wahl1825.txt` | 1825 (the same) | dan | no shelf (before 1844) | The first printing, from Grundtvigs Værker on tekster.kb.dk (CC0). Clean text |
| S-123 | `grundtvig_om-religions-forfolgelse-dan_begtrup1909.txt` | 1909 (Begtrup vol. VIII); the pamphlet 1842 | dan | no shelf (before 1844) | An extract of Begtrup's vol. VIII, pp. 460-473, OCR good. The 1842 first printing (`omreligionsforf00grungoog`, Google) has unusable Fraktur OCR and was not taken |
| S-114 | `paracelsus_theologische-und-religionsphilosophische-schriften-bd1-deu_matthiessen1923.txt` | 1923 (both title pages, in the OCR) | deu | no shelf | Matthießen's vol. 1 of Abt. II, the Philosophia magna, with his apparatus of 1923, which is kept (before the line). Fraktur OCR fair |
| S-112 | `ubaldini_discourse-concerning-the-spanish-fleet-tr-for-ryther_hatfield1590.txt` | 1590 (colophon in the frame image, last figure cut; the record 1590) | eng | no shelf | "Ryther's Discourse" is Ubaldini's narrative "translated for A. Ryther" (title page image); Ryther signs the dedication. First, second, title and last two frames read: no notice against reproduction |
| S-95 | `cherokee-phoenix_five-issues-1828-1829-eng-chr_new-echota1828.txt` | 1828-1829 (mastheads in the OCR; the Library's record where the OCR garbles the year) | eng, chr | no shelf | 6 March 1828 (the end of the Constitution), 24 April 1828 (the National Council's resolutions), 28 May and 3 December 1828 (Georgia and removal), 4 February 1829; with long syllabary columns |
| S-95 | `cherokee-phoenix-and-indians-advocate_seven-issues-1829-1832-eng-chr_new-echota1829.txt` | 1829-1832 (the same) | eng, chr | no shelf | 4 March 1829, 8 May 1830 (the removal bill in the Senate), 8 January and 9 April 1831 (Georgia's laws, the Supreme Court), 30 July 1831 (the missionaries' arrest, Worcester's own letters), 7 October 1831 (the verdict and sentence, Worcester's words in court), 29 September 1832 (Boudinot's resignation reported) |

**Kierkegaard and Grundtvig (finding 4).** One good text per work, chosen for quotation. For Sygdommen til Døden, Indøvelse i Christendom, the Efterskrift and Kirkens Gienmæle, the tekster.kb.dk transcriptions are the right edition: each transcribes the first printing, and the portal dedicates them to the public domain under CC0. Their editions are modern, though, so the CC0 does not change the rule that later additions are stripped. The commentary, the hidden apparatus, the register links, the other editions' page numbers and the portal's banner were stripped, and the first printing's page numbers kept. The editions also correct the first printing: the apparatus names 22 places in Sygdommen, 22 in Indøvelse, 137 in the Efterskrift and 15 in the Gienmæle, and Søren Kierkegaards Skrifter marks 63, 98 and 66 more silently ("oprindelig: ..."). Every one was put back to the first printing's own reading, so the words kept are those printed in 1846, 1849, 1850 and 1825, misprints included; the headers give the counts. The 1929 second edition of vols. XI and XII and Begtrup vol. IV stay as second witnesses. The first Samlede Værker of 1901-06 on archive.org (`srenkierkegaard06kiergoog`, `srenkierkegaard09kiergoog`, `srenkierkegaard13kiergoog`, `srenkierkegaard00dracgoog`) is located, not taken: the first printings serve. The `-txr-root` PDF the brief named for Grundtvig is the edition's textual account, not the text; the text is `gv-1825_413A-txt-root`. No Grundtvigs Værker text of Om Religions-Forfølgelse was found on the portal, so Begtrup's vol. VIII (1909) was taken for it, as an extract.

**The Nordic shelf ruling (finding 8).** The shelf rule of batches 1 and 6 puts a text on its own tradition's entry when one covers its date of writing, and otherwise on the nearest entry as `needs-ruling`. The only Nordic entry after 1650 whose window covers the 1840s and after is `laestadianism-and-the-nordic-revivals` (1844-1906), where Rosenius already sits, his English of 1923 included. One ruling covers this batch's and batch 3's Danish files: a Danish or other Nordic text whose words were written between 1844 and 1906 goes there as `tradition`, `needs-ruling`, a translation with its original; words written before 1844 or after 1906 keep no shelf. Whether Kierkegaard and Grundtvig belong on that entry or on one of their own is the tree's question. Rows added: the three new first printings; Samlede Værker 2nd ed. vols. XI and XII (1849-52); Hollander, two rows (In Vino Veritas from the Stadier, 1845; the selections from Indøvelse and Øieblikket); batch 3's Kjerlighedens Gjerninger parts 1 and 2 (1847), Synspunktet (written 1848), Samlede Værker vol. XIV (1854-55); Begtrup vol. IX from Albert Thorvaldsen (1844) to the end. No row: the Gienmæle (1825), Om Religions-Forfølgelse (1842), Begtrup vols. IV and V (1815-31), batch 3's Sang-Værk vol. I (most of it first printed in 1837; its hymns are not dated one by one), Brorson, the hymnal of 1927, and Helweg vol. II (a history of 1650-1836).

**Jenny Geddes (S-109, finding 6), rewritten.** Baker's Chronicle in the edition of 1670 (archive.org `chronicleofkings00bake`, title page "1670", djvu lines 86426-86429) reads, the OCR's long s and spacing normalised, "one of them, called Jane or Janot Guddis, (yet living at the writing of this relation) flung a little folding-stool, whereon she sate, at the Deanes head". The DNB (vol. 21, 1890) dates this passage to the continuation of 1660. The 1660 third edition ("WITH A CONTINUATION of the CHRONICLE To the End of the Year M.DC.LVIII", EEBO `bim_early-english-books-1641-1700_a-chronicle-of-the-kings_baker-sir-richard_1660`, djvu lines 56277-56284) tells the riot with no name: "the Women firſt and meaner men, with curſing and clapping their hands". So do both scans of 1665. This was read in the OCR, not in the page images. So whether she was first named in 1660 or in 1670 is unresolved: the DNB says 1660, and the 1660 text read here names no one. Kirkton (1817 edition, `secrettruehistor00kirk`, djvu line 2785) has only "ane unknown obscure woman"; the name there is the 1817 editor's footnote (djvu line 2816: "This pious woman's sirname was Geddes ; her christian name was either Margaret (the common appellation) or Janet"). Skinner (1788) has "a Janet Geddes". The DNB's "A New Litany" (c. 1640, "Gutter Jennie") and Edinburgh's Joy (1661; its OCR too thin to read) were not read. The 1670 Baker (6.1 MB) is located, not taken; the passage's place is recorded here.

**More's English Works vol. 2 (finding 7).** Web search results for The Spectator's archive give a review of 24 December 1927 (p. 22) of "The Dialogue Concerning Tyndale", ed. W. E. Campbell with an introduction by A. W. Reed (Eyre and Spottiswoode), and a review of vol. I of 16 May 1931 (p. 34) saying the second of the series appeared in 1927. The archive pages did not load here, and no title page of 1927 was seen. The only archive.org copy (`englishworksofsi0000unse`) is lending-only and dated 1931; the HathiTrust catalogue API has no record under its OCLC numbers, and HathiTrust's search is behind a browser check. So it is held: if a 1927 printing is confirmed, it is open now. The queue row says so, for a person with a browser.

**Record corrections (findings 1, 3, 6, 7, 9, 14, 16, 18).**
- Paracelsus: the review's second scan, `dietheologischen0000para_d4r0`, is not a scan of 1923. It is Kurt Goldammer's Register to vols. IV-VII of the same series (Stuttgart: Franz Steiner, 1995), with a copyright notice of 1995, and was not used.
- Marrant's Journal (1790): archive.org `00000037` holds page images only, 130 TIFF files with JPEG copies and no OCR, under the Public Domain Mark (State Library of Pennsylvania). It is logged as page images only, with a queue row, for our own OCR run (logged as our transcription) or a person.
- Le Loutre: a 1931 imprint (Nova Francia VI no. 1, Paris, Jan.-Feb. 1931, pp. 1-34, ed. Albert David; the citation from the Université de Moncton's Nova Francia bibliography), so it waits for 1 January 2027; no scan was located.
- Sudhoff Abt. 1 Bd. 13: title page "München und Berlin 1931", copyright 1931 by R. Oldenbourg (archive.org `b31365152_0013`); waits.
- Novitskii (1884): HathiTrust record 008972639, two copies in full view, rights code pd; the viewer and text download refuse this client (403). For a person.
- Spampanato vol. 2: the header now cites the title page of vol. 1 (`vitadigiordanobr01spam`, "MCMXXI").
- Disk, in one unit: `cic/texts` holds 4,202.9 MB of files in decimal units (3.91 GiB) with this follow-up and the batch 6 follow-up merged; this follow-up adds 4.07 MB.

**Lesser leads (finding 10), located, not taken.** Mr. De Labadie's Letter to his Daughter (1696, EEBO `bim_early-english-books-1641-1700_mr-de-labadies-letter-_labadie-de_1696`, microfilm, frames not read); Copie de deux lettres (1670, `bub_gb_oi1Kz9fcpnUC`, Public Domain Mark) and the German Abbildung und Beschreibung ... Jean de Labadie (1672, `bub_gb_G6g_AAAAcAAJ`, Public Domain Mark), contemporary pieces about Labadie rather than his own words; Bosco's Conversazioni tra un avvocato ed un curato di campagna (1860, `bub_gb_EZZBrSl2zYIC`, Public Domain Mark). Each needs a title-page and OCR check before it comes in; none was cheap enough to take here. The 1863 Il giovane provveduto PDF reported at donboscosanto.eu is unverified, for a person.

**For Mark, nothing deleted.** The trim candidates are listed above with their sizes.

### Independent review (Opus, 2026-12-04)

A fresh Opus reviewer that took no part in the batch searched archive.org (metadata and full text), loc.gov, tekster.kb.dk and kb.dk e-mat, the HathiTrust catalogue API and the web; it checked about 40 of the 110 headers against the host text or a second scan, grepped every body for years 1931 and later, checked every staging row against the census windows, and reconciled the file count and disk. Its verdict: **pass with follow-ups.** No rights, date or stripping error was found; nothing published in 1931 or later was vendored; no invented office, date or quote. As in earlier batches, the not-found list left out open texts, some on hosts the batch logged as unreachable. The follow-up checked each finding for itself before acting.

| # | finding | kind | outcome |
|---|---|---|---|
| 1 | Paracelsus's theological writings, logged not found, are open (Matthießen 1923, `dietheologischen0000para`, with a second scan `_d4r0`) | non-blocking | Done: vendored (1923 on both title pages). `_d4r0` is a 1995 register volume, not a second scan; not used |
| 2 | The Cherokee Phoenix exists as text at the Library of Congress (both runs) | non-blocking | Done: twelve chosen issues of 1828-32 vendored as two files from the Library's OCR |
| 3 | Ryther's Discourse (1590) is open on EEBO; read the first and last frames | non-blocking | Done: frames read, no notice; vendored. It is Ubaldini's narrative translated for Ryther (title page) |
| 4 | Kierkegaard and Grundtvig first printings: the SV1 volumes, the CC0 tekster.kb.dk texts, Om Religions-Forfølgelse 1842 | needs Opus | Done: the CC0 first printings of Sygdommen, Indøvelse, the Efterskrift and the Gienmæle vendored, modern apparatus stripped and the edition's corrections put back; Om Religions-Forfølgelse from Begtrup 1909; SV1 and the 1842 scan located, not taken |
| 5 | Jenny Geddes: Baker 1670 names her; the DNB says 1660, the 1660 OCR names no one | needs Opus | Done: note rewritten with the witnesses; 1660 against 1670 left unresolved; the 1670 Baker located, not taken |
| 6 | Marrant's item has 128 page images, not metadata only | non-blocking | Done: 130 TIFF files counted; logged as page images only, queue row added |
| 7 | Le Loutre's autobiography is a 1931 imprint | non-blocking | Done: moved to the 1 January 2027 waits, queue row added |
| 8 | More's English Works vol. 2 may be 1927 | needs Opus | Held: the 1927 evidence recorded; no open scan or 1927 title page found; queue row for a person |
| 9 | Novitskii is in full view on HathiTrust | non-blocking | Done: confirmed by the catalogue API; logged for a person, queue row added |
| 10 | Labadie and Bosco leads | Opus to weigh | Logged as located, not taken; the donboscosanto.eu PDF for a person |
| 11 | Second search confirmed the rest of the not-found list | — | Noted |
| 12 | The Messenger's later volumes (1901-15) are on the same item | non-blocking | Noted for later; past the candidate's window, not taken |
| 13 | About 40 files checked: no defect | — | Pass |
| 14 | Spampanato vol. 2's year rests on the host record | non-blocking | Done: the vol. 1 title page (MCMXXI) cited in the header |
| 15 | Shelf: the Kierkegaard files and batch 3's Danish files are unshelved though the Nordic revivals entry covers 1849-50 | needs Opus | Done: one Nordic shelf ruling, applied as `needs-ruling` rows (above) |
| 16 | The 1931 waits have no item ids | non-blocking | Done: queue rows for Sudhoff and Le Loutre; More vol. 2 recorded as a probable 1927 printing |
| 17 | The file count reconciles (110 files) | — | Pass |
| 18 | Disk: state one unit | non-blocking | Done: decimal MB, with GiB beside it |
| 19 | Trim ranking for Mark | Mark's call | Listed above with sizes; nothing deleted |

## Later — queued

- ME-21 by a browser; Lang 1834 and the Peking mission after 1808; the
  Brosset Additions (1851) and part II (1856-57); the 1860 Concordat in a period printing.
- **Living traditions with no entry after a date** (Open-Gaps 158): 79 gaps, worked by era. Batches 3 to 6
  took 40; next are the gaps after 1815 (batch 7), then those after 1906.
- **Families the tree doesn't reach** (Open-Gaps 159): the Patriarchate of Alexandria, Cyprus, the
  Polish, Czech-Slovak and Macedonian churches, and the Eastern Catholic churches never named.
- **Living marks graded none** (Open-Gaps 162): Kongo, Transylvania, the Schwenkfelders, New France.
  These want dated own-voice items after 2010. That is mostly the web, not public-domain print.
- **The loci pass** for multi-work volumes.
- **The Holiness churches after 1906** (Mark, 2026-12-17; CFT Open-Gaps 554 c): the successor row of VIII.4, the Holiness movement, with the Church of the Nazarene as one named member among several. Wants the churches' own texts of 1906 to 1930 (a manual of discipline, a general assembly's minutes, a church paper). No church but the Nazarene is named until a held source supports it.
- **The Bible institutes and the Sunday school association after 1900** (Mark, 2026-12-17; CFT Open-Gaps 554 c): VIII.24, the Sunday school and Bible institute movement, ends at c. 1900 with no successor for now. Wants their own texts after 1900 (an institute's catalogue or statement, a convention report of the Sunday school association).
