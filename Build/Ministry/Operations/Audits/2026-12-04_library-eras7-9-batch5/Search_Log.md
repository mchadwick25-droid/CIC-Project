# Eras 7 to 9 sweep, Library batch 5: search log (2026-12-04)

Africa, the Middle East, the Caucasus, Russia and Eastern Europe in era 7 (1517-1650): candidates S-04, S-05, S-17, S-24, S-25, S-33, S-42, S-43, S-46, S-71, S-72, S-73, S-74, S-77, S-78, S-79, S-80 and S-81 of the sweep's merged record, with the brief items S-115 (Trubar) and S-116 (the Codex Alexandrinus) that the era 7 pass for this region named. The record of the batch is its section in `Build/Ministry/Features/Source-Library/CFT-Wants.md`. This file holds how the search ran, the hosts, the queries behind each "not found", and what the checks found.

## How it ran

- The holdings check came first: file names and `cic/texts/README.md` grepped by title words and spelling variants for each candidate. It found the Library already held, under other names, the Consensus of Sendomir and the Confessio Czengerina inside Niemeyer's Collectio confessionum (1840, poor OCR); Slavata's Paměti díl 1 and Skála's Historie česká díl III for the Prague window of 1618; the Akty Zapadnoi Rossii t. 4 and Akty istoricheskie t. 1 (a document to Archbishop Gurii of Kazan at file line 37085); and, found by the Middle East searcher, the acts of the Maronite provincial synod of 1596 inside Mansi t. 35 (`mansi_sacrorum-conciliorum-collectio-tomus-35-1414-1724-lat_welter-facsimile1902.txt`, contents at file line 862, text from 97099, an "Additio" under Patriarch Joseph at 97557), and Sulaqa's matter in Assemani's Bibliotheca Orientalis t. 1 (about file lines 107558-108130).
- Five Opus searchers, one per ground (Hungary and Uzhhorod; Poland-Lithuania, Ruthenia and Kazan; the Middle East and the Caucasus; Africa; the Balkans, Bohemia and the Slovene lands), searched archive.org (advanced search, item metadata, the full-text search through `services/search/beta/page_production` with `service_backend=fts`) and the regional hosts below, read title pages, checked sizes and the last page of each scan for a notice against reproduction, and listed each query behind a "not found". The batch lead (Opus) made every take, rights, dating and shelf call.
- Nine Sonnet writers turned the lead's picks into one specification per file (header, registry entry, queue row, staging rows, line ranges to strip), reading the title page and the loci in the host text, and the page image wherever the OCR year was doubtful. A script then wrote each file: it downloads the host text twice (for a PDF host, the PDF twice and two pdftotext extractions), requires the two copies to be identical and, for archive.org, equal to the size the item lists, strips only the stated ranges, writes the header and the body, and checks the body byte for byte against the host text less the stripped lines.
- Four Opus reviewers that took no part in the writing checked every header against its own file: two split the first 54 files, a third took the 17 Middle East and Caucasus files, a fourth the 16 files (Theal, Kilger and the Transylvanian diet volumes) whose specifications were lost from the scratch folder after they were written, regenerated from the writers' own scripts and vendored last. Their findings are below.

## The lead's rulings on the writers' specifications

- **Volumina legum (St Petersburg 1859).** The archive.org item holds all nine volumes in one text (27 MB). Volume 2 (1550-1609, with the Warsaw Confederation of 1573) is taken as an extract; the other eight volumes of the same edition are stripped and named in the header. Volume 2 begins at its own title leaf, host line 46789, not at the inner leaf the searcher gave.
- **Fischer, Versuch einer Geschichte der Reformation in Polen.** The scan of Erster Theil binds in Zweiter Theil Hefte 1-2; that part is stripped, because Zweiter Theil is taken from its own scan (`10449029bsb`).
- **Batinić, Djelovanje franjevaca.** The item's first text file holds all three volumes; volume I is cut from it, volumes II and III are taken from the item's own separate files.
- **The Life of Walatta Petros.** The editor's preface dates its writing to 1673 (A. D. 1673, the fifth year of King Yohannes I), so by the shelf rule it is shelved on the Gondar entry (`ethiopian-christianity-gondar-to-the-zemene-mesafint`) with a `context` row on the entry of her lifetime.
- **Licences and site notices.** dLib's footer ("Vse pravice pridržane © 2026 NUK") is the site's own notice, not a statement about the 1555 and 1575 prints; a search of archive.org found no other open scan of either print, so both come in on their date with dLib named as source. MDZ marks Lampe (1728) and Ribini (1787) NoC-NC/1.0: Lampe has another scan on HathiTrust (`mdp.39015030739422`), so the MDZ scan is not taken and the HathiTrust scan is logged for a person; Ribini T. 1 has no other scan found, but MDZ gives its text only page by page, so it is logged, not taken.
- **Slugs.** An anonymous Leipzig history of 1828 files as `anonymous-hungary`; the Corpus Juris Hungarici volume of 1900 as `hungarian-diet`, beside `transylvanian-diet`.
- **A YAML escape in an earlier row.** A batch 3 row of `download-queue-seed.yaml` (the Magazin für die Neue Kirche, its `year:` field) carried an unescaped apostrophe that stopped the whole file from parsing as YAML; the apostrophe is doubled, the wording unchanged.

## Hosts reached

| host | result |
|---|---|
| archive.org | searched and read in full; the full-text search answers with `service_backend=fts` (`sin=TXT` and `hit_type` are refused); downloads were reset by the host for about an hour on 2026-12-04 and retried |
| REAL-EOD (real-eod.mtak.hu) | item pages and PDFs reached; its search sits behind a bot check; the Transylvanian diet volumes taken from it |
| Biblioteca Nacional de Portugal (purl.pt) | reached; Guerreiro's Relação anual t. I (1930) taken as a PDF with a text layer |
| Debrecen University repository (dea.lib.unideb.hu) | reached through its API; the `/server/api/core/bitstreams/<id>/content` address serves the PDF |
| dLib.si | reached; the TXT stream needs the record page opened first in the same cookie session |
| Polona | reached through its search API; its viewer download was not tested, so its items are logged for a person |
| MDZ | IIIF manifests and the per-page OCR API reached; the site search needs JavaScript; no whole-volume text |
| Wikimedia Commons | the file API reached; `upload.wikimedia.org` answered HTTP 429 to every download for half an hour, so the two Georgian PDFs were not fetched |
| ka.wikisource | reached, with intermittent 429 |
| arar.sci.am | reached and searched; PDF downloads returned 503 |
| HathiTrust | catalogue API answers; full text and search 403 (a person with a browser) |
| MEK (mek.oszk.hu) | reached, but its catalogue form returned nothing to scripted queries: not effectively searched (the follow-up took Bod vol. 2 from it, MEK-12582) |
| Hungaricana, Arcanum | 403 |
| Gallica | 403 |
| Biblioteca Digital Hispánica | 403 |
| Memoria de África | 503 |
| elib.shpl.ru | 503, then 429 |
| RusNEB, the Vernadsky library | 403 |
| prlib.ru | no answer |
| haygirk.nla.am, tert.nla.am | 403 (Cloudflare); www.nla.am no connection |
| dspace.nplg.gov.ge, iverieli.nplg.gov.ge | 410 Gone |
| dspace.gela.org.ge | TLS certificate failure; verification was not disabled |
| Google Books API | 429, daily quota spent |
| Reached, not searched | FBC (JavaScript search), Wielkopolska Biblioteka Cyfrowa (302), Runivers (301), dizbi.hazu.hr, digitalna.nb.rs, Kramerius and ndk.cz, dspace.bcucluj.ro, dacoromanica.ro, Deutsche Digitale Bibliothek (JavaScript search) |
| Not tried | BCU Iași, vHMML; digitalna.nsk.hr (302) and digibuc.ro (301) not followed |

## Not found, with where it was looked

- **S-04.** The Debrecen confession of 1562 and the Pentapolitana and Heptapolitana as separate texts: full text and the Debrecen repository (Bod t. 1 and Niemeyer carry them). Szilády's Régi magyar költők tára: metadata, full text, creator "szilady". Payr; the Magyar protestáns egyháztörténeti adattár; the 1526-1608 Corpus Juris volume: not on archive.org. Zoványi: only Puritánus mozgalmak (1911), on HathiTrust. An original 1590 Vizsoly Bible: only `karoli-biblia-digitalizalt-szkennelt`, page images taken from the CD of a 2006 facsimile, not taken; the Károli editions of 1840-1921 on archive.org are revised texts.
- **S-72.** Hodinka's Okmánytár (Ungvár 1911): HathiTrust only (`hvd.hnvyl8`). A Ruthenian print of the union documents before 1931: not found.
- **S-05.** Jabłoński's Historia Consensus Sendomiriensis (1731), Strimesius (1704), Węgierski's Systema (1652), Łukaszewicz's Litwa (1842-43) and the Baranów Confessia (1632): Polona only, not fetched. Clean texts of the Brest (1563) and Gdańsk (1632) Bibles: scans with garbled OCR only.
- **S-80 and S-74.** Arkhiv Iugo-Zapadnoi Rossii ch. 1 t. 1 (1859): `"архив юго-западной россии"` with date 1859; identifier `arkhiviugozapad*`; the item `arhivjugozapadnojrossiiizdavaemyjvreme4` is catalogued as t. 1 but holds t. 12. Milkowicz's Monumenta Confraternitatis Stauropigianae (1895): `title:(stauropig*)`; Polona. The Ostroh Bible (1581): scans of the print with garbled OCR only (`ostrozhskajabiblija38`, `OstrogBiblija1581`, `ob-final-optimal-13`). A separate edition of the Protestatsiia of 1621: not found.
- **S-42.** Germogen's Life of Gurii and Varsonofii: titles "варсонофия", "гурия"; full text "Житие святых Гурия и Варсонофия". Mozharovskii's Izlozhenie (1880): full text found only later works citing it. Makarii's Istoriia vols. 6 and 9: only vols. 2, 4, 5 and 10 on archive.org. Znamenskii; Il'minskii; Tobolsk 1620: nothing relevant.
- **S-17.** Anaissi's Bullarium Maronitarum (1911) and Collectio documentorum Maronitarum (1921): title and creator searches; full text finds only later citations. A Tarikh al-azmina printed before 1931; Eliano's own reports; Dib's book (archive.org has only the English edition of 1962). Ghaziri, Rome et l'église syrienne-maronite (1906): a scan exists, its OCR unusable.
- **S-24.** Leonard Abel's relation as a separate edition; a Syriac Orthodox chronicle after 1369 in an edition before 1931.
- **S-71.** Giamil's Genuinae relationes (1902); Lamy.
- **S-43.** Abgar's colophon; the 1565 Psalter and Calendar; a Latin or Italian text on Abgar's embassy; Teodik's Tip u tar (1912; arar holds only a review). Zarbhanalian's history of Armenian printing (`PatmutiwnHaykakanTpagruteanSkzbnaworutenenMinchArMezhistoryOf`) exists, but its OCR has no Armenian characters; the serial printing in Bazmavep 1895 is on arar.sci.am (publications 148928, 148946, 149238), whose PDFs returned 503.
- **S-78.** Brosset, Histoire de la Géorgie, IIe partie, Ire livraison (1856): six archive.org Brosset items rechecked (four are the Introduction volume: `histoiredelagor00fgoog`, `bub_gb_HfB0iPdpelgC`, `bub_gb_QgFDAAAAcAAJ`, `bub_gb_TmtpAAAAMAAJ`; `BrossetHistGeo2` is livraison 2, held; `histoiredelagor01fgoog` is part 1, held); full text "Ire livraison" found only booksellers' catalogues. Tamarati (1910): only a 17-page offprint. Tsagareli's catalogues; the Portuguese Augustinian accounts of Ketevan; Castelli's relation. Brosset's Mémoires inédits (1833): the item `mmoiresinditsre00mgoog` is a manuscript copy.
- **S-25.** Maravić's visitation of 1650, Benić's chronicle and Divković's Besjede (1616) in a print before 1931: `creator:batinić`, `title:(nauk krstjanski)`, `creator:lašvanin`, `title:(ljetopis) AND title:(bosn*)`, `title:(starine)` 1869-1930; full text "Masarechi", "Maravić" "1650", "visitatio" "Bosna Argentina", "Ibrišimović", "Divković" "Besjede". Lašvanin's chronicle exists only in a 2003 edition; Masarechi's visitation only in a post-1930 edition. Starine vols. 15-18, flagged by the full text for "Bosna Argentina", were not opened.
- **S-79.** Varlaam's Cazania (1643), Coresi's Cazania (1564) and Psaltirea (1570); the Life of Makarije Sokolović; Pajsije; Grujić; Dučić; Ruvarac's essay on the Peć patriarchs: `creator:coresi`, `title:(cazania)`, `title:(palia)`, `creator:varlaam`, `title:(tetraevanghel*)`, `title:(pećk* patrijar*)`, `title:(istorija srpske crkve)`, `creator:dučić`. Stojanović knj. V-VI (1925, 1926): not found.
- **S-33 and S-81.** The Mombasa martyrs of 1631: full text "Chingulia", "martyres de Mombaça", "martyrios de Mombaça", "Relação de Mombaça"; BNP "Mombaça" (only an unpublished manuscript, purl.pt/14749). Manuel Álvares's Etiópia Menor: titles and full text "Ethiopia/Etiopia menor" (modern works only), BNP. Barreira: no separate edition; his letters are in Guerreiro. A dedicated documents edition for São Tomé and Cape Verde before 1650. Brásio's Monumenta Missionaria Africana: 1952 and later, not open. Cadornega: the manuscript only (purl.pt/35826).
- **S-46.** A print of Njinga's own letters before 1931 other than the letter in Gioia (1669): not found. The held Paiva Manso (1877) prints the peace articles of 1649 naming "a Rayna Singa" (file line 9350 by the searcher's grep), Alexander VII's brief of 1665 to "Annae, reginae Singae" (11387), and an extract of Cadornega (13056).
- **S-73.** The Latin version (versio) of the Walatta Petros Life (1912): titles, creator Conti Rossini, full text ("Walatta Petros", "Zara-Buruk"), the CSCO upload; only the 1962 Louvain reprint and a 1970 edition exist, both lending-only.
- **S-115.** Trubar's Catechismus of 1550 as a separate scan; the Abecedarium of 1550 exists on dLib (URN:NBN:SI:DOC-ZE4UEJL0) as a photograph of the Vienna copy, with no text file.

## The header review: findings and outcomes

Every finding was applied to the header (lines 1-9 only, so no file's line count changed) and to the same wording in the registry notes, the queue row and the staging file.

| file | finding | kind | outcome |
|---|---|---|---|
| Akty Zapadnoi Rossii t. 2, t. 3 | "Imperial Archaeographic Commission": the title pages read only "Археографическою Коммиссіею" | blocking | corrected |
| Labat, Relation historique t. IV | Cavazzi called a Capuchin; the file never says so | blocking | "Labat's French retelling of P. Cavazzi's Italian history" |
| Erdős 1913 | Fejértóy called a preacher; the file makes him secretary to Oláh Miklós at the Vienna court | blocking | corrected |
| Fischer t. 2 | "of the province of Posen": the title page gives only pastor and school inspector | blocking | corrected |
| Mokos 1901 | Baranya "then under Ottoman rule": not in the file | blocking | removed |
| Strozza 1617 | Adam's creed called Elias's profession; the Chaldaean voices in the volume not named; composed by September 1616 | blocking | corrected; staging locus moved to Elias's profession |
| Rabbath t. 2 | the Chaldean section and its introduction credited to the 1910 tome; they are in Tournebize's third fascicule (notice 1914, printed Beirut 1921) | blocking | corrected, with both staging rows |
| Lamberti 1654 | "written after 1650": the file gives no date of writing | blocking | corrected; the shelf row withdrawn |
| Raynaldus t. 33 | a hand-written "1864" the page images do not show | blocking | removed; the name Theiner credited to the host record and tomus 28 |
| Ioselian, tr. Malan 1866 | the notes called the editor's; only those marked "Transl." are Malan's | blocking | corrected |
| Theal vols. II, III, IV, VI, VII | the preface signature of vol. I cited as if in each volume | blocking | each volume's own title page cited |
| Theal vol. II | an anonymous piece called a Dominican letter; the letters said to be copied by the order | blocking | corrected to Theal's own words on their provenance (formerly in the College at Évora, printed in 1892) |
| Arkhiv ch. 1 t. 6, t. 10, t. 11, t. 12 | the introductions called unsigned; they are signed (Orest Levitsky; A. Krylovsky) | non-blocking | corrected |
| Consensus Sendomiriensis 1628 | the Latin inner title's year not read | non-blocking | read in the page image as 1628 |
| Diet vols. 1, 5, 6, 8 | religion passages placed under the wrong diet or document | non-blocking | moved under the right diet |
| Krasinski vols. I, II | word counts of "Arian" that counted "Trinitarian" | non-blocking | counts dropped, the loci cited |
| Trubar 1555, 1575 | "Lutheran" and "first book" not in the file; the 1575 expositions are Brenz's and Vischer's, put into Slovene by Trubar | non-blocking | corrected |
| about thirty other files | line numbers, quotations given in corrected form, dates of the editor's matter | non-blocking | corrected |

## The follow-up after the independent review (2026-12-04)

The review's findings and their outcomes are in the batch's section of `CFT-Wants.md`. What the follow-up searched and reached:

- **Moved out of "Not found".** The first Apology of the Bohemian estates (May 1618; the batch searched `title:(apologie)` 1618-1930 in Czech and German): printed whole in the batch's own Skála díl II, the smaller apology at file lines 8089-8624. Kiss Áron, A XVI. században tartott magyar református zsinatok végzései (1881; the batch searched archive.org creator and title with and without accents, the full text, the Debrecen repository and the web): located on OSZK-DK, https://oszkdk.oszk.hu/DRJ/725, which answers 403 to a script, so it is for a person.

- **Theal.** archive.org `title:(records of south-eastern africa)`: vols. 2 and 5-9 of the UC Libraries set (`recordsofsouthea0Ntheaiala`) and the 1964 Struik reprint (`recordssoutheas00theagoog`, `recordssoutheas01theagoog`). Vol. 5's contents read (1700-1764 first, then 1548-1608 from host line 11738, the treaty of 1629 at host line 13933); vol. 8's contents read (the wrecks of 1622, 1635 and 1647 and Theal's abstract for 1569-1700); a word count of church terms in vol. 8 put them in Theal's abstract.
- **Bod vol. 2.** MEK record 12582: the record page, the catalogue card ("Jogi közlemény: Nem jogvédett.") and the general copyright page read; the PDF's Content-Length matched; the title leaves read in the page images.
- **Golubinskii.** `istoriiarusskoit03golu`: the title page read in the image (n6, 1900); the last pages read for a notice (the PIMS stamp only). The catalogue description "Reprint of original, n.p., n.d" is the same on the held second half's record.
- **Georgian.** `chroniquegorgie00unkngoog`: title pages of the French (1831) and the Georgian text (1829) read in the images (n12, n242). `ita-bnc-mag-00002919-001` (Paolini, 1629): metadata read; logged.
- **Armenian.** `india.history.resource.117162` (Arakel, 1669): the title page read in the image (n4); the label, barcode, digitisation and handwritten pages matched to lines through the djvu.xml. Brosset's Collection d'historiens arméniens t. I: archive.org title "historiens arméniens" and "historiens armeniens", "arakel", "tauriz": only t. II (1876, `collection-d-historiens-armeniens-1886-2-717`, held under another item) found.
- **Trubar.** Europeana API (queries "Truber", "Trubar", "Primus Truber", "catehismus", "Catechismus slovenischen", "sdveima islagama"): the NUK record of the 1555 Catechismus carries Public Domain Mark 1.0; the ÖNB copies of 1555 and 1575 are NoC-NC; no NUK record of 1575; the BSB's Trubar prints listed are other works (CC BY-NC-SA or NoC-NC). MDZ: its search page returns no results without JavaScript. Tübingen OpenDigi: no connection (the tunnel closed; `idb.ub.uni-tuebingen.de` 503). Google Books API: 429, daily quota spent.
- **For a person.** OSZK-DK (`oszkdk.oszk.hu/DRJ/725`): 403. Marsh's Library (`web.marshlibrary.ie/catalogue/Record/17774/Digitised`): a bot-check page.
- **João dos Santos, 1609.** `ethiopiaoriental00sant`: metadata and djvu text read; the OCR runs the two columns together, so it is not vendored.
- **al-Mashriq.** Logged as a lead; not searched.
