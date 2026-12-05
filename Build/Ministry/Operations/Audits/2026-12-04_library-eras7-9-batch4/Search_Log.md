# Eras 7 to 9 sweep, Library batch 4: search log (2026-12-04)

Western, Southern and Northern Europe in era 7: candidates S-03, S-06, S-07, S-14 (era 7), S-27, S-31, S-32, S-44, S-48, S-50, S-52, S-59, S-66, S-67, S-68, S-76, S-90, S-91 and S-92 of the merged record. The record of the batch is its section in `Build/Ministry/Features/Source-Library/CFT-Wants.md`. This file holds how the search ran and what the checks found.

## How it ran

- The want list came from the merged record's "Library lacks", "[S]" marks and "source wanted" for each era 7 Europe candidate, checked first against `cic/texts/` and `REGISTRY.yaml` by title words and spelling variants. The Library already held the Annales Minorum tome XVIII (1540-1553), Luther's reply to Erasmus, the Capuchin constitutions of 1638, the Four Masters vol. III, Hubmaier, Las Casas and Bacci vol. 1; these were not searched again.
- Five Opus search helpers, one per group (the German lands; Erasmus, Italy, Galileo and Neri; Iberia and the friars; the British Isles; the French school), searched archive.org by metadata (`advancedsearch.php`) and by full text (`services/search/beta/page_production/?service_backend=fts`), read each item's `/metadata/<id>`, fetched its text, read the title page in the OCR, and read the first and last page images of every Early English Books scan for a microfilm notice. They tried the national hosts for each original language. The batch lead made every rights, dating and shelf call from their reports.
- Sonnet readers wrote one fact sheet per file (title page with line numbers, the year as printed, preambles, stamps, every printed year from 1925 on, the wanted sections, OCR quality, the end). The headers were written from those sheets. Where a sheet showed a doubt, the file was looked at directly: the 1613 Introduction's title-page image (read: "1613"); the Annecy vol. IV scan first chosen ends with a printer's leaf dated 1942, so another scan of the same volume, whose leaf reads 1894, was taken; the Biblia del Oso scan is of a 1970 facsimile, whose colophon is stripped.
- A script wrote each file (header, a blank line, 70 underscores, a blank line, the host text unaltered but for the named strips), the registry entry, the queue row and the staging file from one specification per file. Every body was then compared byte for byte with a second fresh download, after the same strips: all 158 match.
- Overlap with other batches: five items came in with batch 3 while this batch ran (see CFT-Wants); this batch's copies were withdrawn before the push. Schaff's Creeds vol. III was held only as an extract, so the whole volume was kept.

## Hosts reached

| host | result |
|---|---|
| archive.org | searched and read in full; metadata and full-text search |
| e-rara.ch | reached and searched; the 1516 Novum Instrumentum, Erasmus's 1524 Diatribe and 1517 Querela, and Bucer's De regno Christi (1557) and Scripta Anglicana (1577) are there as page images or PDFs with no text layer this client can take: for a person or a later OCR pass |
| Munich Digitization Center (MDZ) | API reached (metadata, OCR); web search scripted; its scans taken through their archive.org mirrors, with MDZ's catalogue blocks stripped |
| Biblioteca Nacional de Portugal | catalogue and purl.pt reached (the 1565 Lisbon compromisso, a manuscript); bndigital no answer; porbase 403 |
| Gallica, Biblioteca Digital Hispánica, Biblioteca Virtual Miguel de Cervantes, National Library of Wales, PRDL | refuse this client (403 or a browser check) |
| HathiTrust | the Bib API answers (`catalog.hathitrust.org/api/volumes/brief/...`); the catalogue and full-text search sit behind a browser check (corrected after the independent review) |
| Wikisource (de, la, it, fr, cy, nl) | rate-limited (429) during the batch; it answered every query of the review and the follow-up |
| ULB Halle, Deutsche Digitale Bibliothek, e-rara.ch (at the follow-up), Mainz Gutenberg Capture, Google Books downloads | refuse automated clients with a browser check; Halle's OAI-PMH interface and the Google Books catalogue feed answer |
| Staatsbibliothek zu Berlin, SUB Göttingen, SLUB Dresden, K10plus SRU | answer through METS, OAI or SRU (follow-up) |
| Project Gutenberg | down for maintenance; its copies read through archive.org mirrors |
| CELT (celt.ucc.ie) | reached; the Four Masters and Foras Feasa are restricted to academic use with consent; two Keating texts are CC BY-NC-SA; printed scans taken instead |
| Internet Culturale | search page scripted, no results to this client |

## Not found, with where it was looked

The queries are the helpers', repeated here so they can be run again.

- Chemnitz, Loci theologici: archive.org `title:(loci theologici) AND (chemnitii OR chemnitz OR chemnicii OR chemnitius)`; `Chemnitz AND title:(loci) AND date:[1500 TO 1930]`. Located after the review, not taken: see the follow-up below.
- Heberle's Zeytregister: `heberle OR zeytregister OR zeitregister`; full text "Zeytregister" (prints after 1931 only).
- The Swedish manifesto of 1630 in Latin: `title:(caussae OR causae) AND title:(germaniam) AND date:[1628 TO 1640]`; `title:(ursachen) AND title:(gustav*)`. Bogislav Chemnitz part I (1648): `creator:(chemnitz, bogislaus*)` returns parts II-IV only.
- Westphalia: a Latin print of 1648 (`title:(caesareo suecicum)`, `pacis osnabrugensis`, `pax westphalica`, `instrumentum pacis`; found after the review under the title "Pax Germano-Svecica" and vendored); Adami (`creator:(adami, adam)`, `title:(pacificatione osnaburgo)`, full text "pacificatione Osnaburgo"; located after the review at SLUB Dresden, page images only); Chigi (`creator:(chigi, fabio)`); an English Osnabrück treaty before 1931.
- Müntzer's Fürstenpredigt before 1931: full text "unterschyds Danielis" (prints after 1931 only). The 1524 print is at ULB Halle (urn:nbn:de:gbv:3:1-111055), for a person (review).
- Olevian, Vester Grund and De substantia foederis: `title:(vester grund*) OR title:(fester grund)`; full text "substantia foederis gratuiti" (studies only).
- Bucer, Von der waren Seelsorge: `title:(waren seelsorge) OR title:(wahren seelsorge)`; e-rara "Bucer Seelsorge".
- The 1516 Novum Instrumentum as text: archive.org `title:(novum instrumentum) AND creator:(erasmus)` (none); e-rara has the images.
- An English De libero arbitrio before 1931: `title:(freewill OR "free will" ...) AND creator:(erasmus) AND date:[1500 TO 1930]` (none).
- Bacci, Life of St Philip Neri vol. 2 (Faber, 1847): `title:(philip neri) AND date:[1840 TO 1930]`; full text "Saints and Servants of God" "Philip Neri". The held vol. 1 is the only Faber volume found; the Antrobus edition of 1902 was taken.
- Valdés, Diálogo de doctrina cristiana before 1931: `title:(dialogo de doctrina)`; full text "dialogo de doctrina christiana" valdes. Bataillon's facsimile (Coimbra, 1925) is at HathiTrust, for a person (review).
- A scan of the Beneficio's Venice print of 1543: `(beneficio) AND (giesu OR christo) AND date:[1540 TO 1560]`; e-rara.
- The Capuchin chronicles (Colpetrazzo, Mattia da Salò) and a life of Matteo da Bascio: `colpetrazzo OR "mattia da salò" OR "monumenta historica ordinis minorum capuccinorum"`; full text "matteo da bascio".
- Ochino's Dialogi sette (1540) and Prediche nove (1541): `creator:(ochino OR ochinus)`, `title:("dialogi sette") OR title:("prediche nove")`; MDZ "Ochino" (91 hits, all after 1542; the 1884 Benrath edition of the Dialoghi is MDZ-only with NoC-NC).
- Carranza, Comentarios sobre el catechismo (1558): `creator:(carranza) AND (title:(catechismo) OR title:(comentarios))`; full text "comentarios sobre el catechismo".
- Alberto da Castello's Rosario of 1521: title rosario, dates 1480-1600 (a Venice print of 1556 or 1566 was found; its colophon year is unclear in the OCR, not taken).
- A printed rule of the black brotherhoods of Lisbon or Seville: archive.org full text "irmandade de nossa senhora do rosario dos pretos", "rosario dos homens pretos", "cofradia de los negritos", "hermandad de los negritos", "regla de la cofradia de nuestra señora de los angeles"; the Portuguese National Library catalogue, "homens pretos" (the one compromisso is the manuscript IL. 151).
- O'Sullivan Beare's Lisbon print of 1621: `title:(historiae catholicae iberniae)`; the Portuguese National Library (no answer) and the Biblioteca Digital Hispánica (403).
- The Welsh Bible Act in original spelling: the Statutes of the Realm vol. IV part 1 scans (`statutes-of-the-realm-volume-4-part-1-…`, `statutesrealm00etcgoog`) stop in Mary's reign; full text "translated into the Brytishe or Welshe" (none). The sessional print of 1563 is on archive.org (`bim_early-english-books-1475-1640_anno-quinto-regin-_england-statutes-3-chro_1563`, `..._anno-quinto-reginae-eliz_1562`); its black-letter body needs a person to read the page images (review).
- Winstanley's Declaration and True Levellers Standard (1649) in their own prints: `title:(declaration from the poor oppressed)`, `title:(true levellers)`, the Early English Books collection with those titles. Coppe's first Fiery Flying Roll: `title:(fiery flying)`, full text "fiery flying roll" Coppe; found after the review in the Rota facsimile (`fieryflyingroll00coppuoft`) and vendored.
- Pastoralis Romani Pontificis (1631) in a bullarium: full text "Pastoralis Romani Pontificis cui cura vineae" (none); the Turin tome XIV lacks it. Leitner prints it.
- Abelly 1664: `creator:(Abelly)`, `title:(vincent paul) AND date:[1600 TO 1699]`. Bérulle 1623 and 1644: `title:(berulle) AND date:[1600 TO 1700]`, full text "estat et des grandeurs de Iesus". Abelly 1664 and Bérulle 1623 are in full view at Google Books, for a person (follow-up). Olier's Catéchisme of 1656 and an English Olier. English conferences of Vincent de Paul before 1931 (the archive.org copies are 1952).

## Rights calls

- Every file is dated before 1931 on its title page, its colophon, a dated preface or approbation, or (where the scan shows none) the host record; each header names which.
- Uploads carrying a licence: the Public Domain Mark on several Google and Sainte-Geneviève scans (recorded in the Rights line); none restricts the text. The Munich Digitization Center's NoC-NC statement on its own record for Unterberg (1735) was set aside on the date after no other scan was found, as Mark's rule allows as a last resort; Louise de Marillac's privately printed letters (1890) are held for Mark (see CFT-Wants).
- Publishers' reservations printed in the books ("Droits de traduction et de reproduction réservés", "Alle Rechte vorbehalten", "All rights reserved 1918") are the printed works' own and have lapsed by date; each header says so.

## Follow-up after the independent review (2026-12-04)

The review is condensed in the batch's section of CFT-Wants, with each finding's outcome. What the follow-up ran, so it can be run again:

- Pax Germano-Svecica: archive.org `/metadata/jbc.bj.uj.edu.pl.NDIGSTDR043721`; djvu.txt fetched twice (the first second fetch returned HTTP 500, the retry matched byte for byte); page images `page/n2` (the contents slips) and `page/n8` (the title page) read.
- Coppe: `/metadata/fieryflyingroll00coppuoft`; djvu.txt fetched twice, identical; hOCR page index and page images `n7` and `n8` read (the Rota verso and the Bibliographical note).
- Gobillon 1769 (`wotb_6743943`) and the Histoire of 1883 (`histoiredemademo00pari`): metadata, djvu.txt twice each, identical; Gobillon's title page read on `page/n12`. The 1883 book names no author; Open Library's search API returned the comtesse de Richemont for the 1894 printing.
- Chemnitz, Loci theologici: archive.org `creator:(chemnitz OR chemnitius OR chemnitii OR kemnitz) AND date:[1550 TO 1700]`, `title:(locorum theologicorum) AND date:[1585 TO 1700]`, `(chemnicius OR chemnicii OR chemnicio OR chemnicium) AND date:[1585 TO 1930]`, `title:(loci) AND (leyser OR leiser OR lyser)`: no Loci. Google Books catalogue feed (`google.com/books/feeds/volumes`), "chemnitii loci theologici", "intitle:\"loci theologici\" chemnitz", "locorum theologicorum chemnitii": full view of 1604 part 1, 1615 and 1653; downloads return a CAPTCHA (HTTP 429). K10plus SRU (`sru.k10plus.de/opac-de-627`), `pica.per=chemnitz and pica.tit=loci and pica.tit=theologici` and the same with `locorum theologicorum`: the Halle, Berlin, Göttingen and Mainz copies named in CFT-Wants. Berlin's METS (`content.staatsbibliothek-berlin.de/dc/PPN669038709.mets.xml`) and Göttingen's (`gdz.sub.uni-goettingen.de/mets/PPN779274210.mets.xml`): Public Domain Mark, no full-text group. Halle's OAI-PMH answers, but its METS and files return a browser check. MDZ IIIF manifests of `bsb11205184` and `bsb10351349`: license NoC-NC.
- Unterberg: archive.org `unterberg AND date:[1700 TO 1800]` and `title:(maria von ward) AND date:[1600 TO 1930]` (only the MDZ mirror and Fridl's book); K10plus `pica.tit=kurtzer and pica.tit=begriff and pica.tit=ward` (none); Google Books feed "Unterberg Maria von Ward" and "Kurtzer Begriff wunderbarlichen Lebens Ward" (none); the BVB union catalogue's SRU did not connect.
- Adami: SLUB OAI `GetRecord` for `oai:de:slub-dresden:db:id-323477208` (METS: Public Domain Mark 1.0, open access, no full-text group).
- The Beneficio on Italian Wikisource: the raw pages of "Trattato utilissimo del beneficio di Giesú Cristo crocifisso verso i cristiani" and its subpages (main page 25%; preface and chapters I-III 75%; chapters IV-VI and Tavola absent).
- Bérulle and Abelly: Google Books catalogue feed; full-view ids in CFT-Wants; none mirrored on archive.org (`bub_gb_<id>` metadata empty).
- The Welsh Bible Act: archive.org metadata of the two sessional-print items confirmed (1563, 191 images; 1562, 187 images).
