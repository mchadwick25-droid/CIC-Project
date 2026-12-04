# Eras 7 to 9 sweep, Library batch 6: search log (2026-12-04)

Asia and Latin America, era 7, and the Paraguay missions: candidates S-08, S-28, S-29, S-37, S-38, S-40, S-41, S-51, S-60 and S-63 of the sweep's merged record, with the Asia and Latin America names of group F (S-82, S-84, S-85, S-86, S-88, S-89, S-117, S-121). The record of the batch is its section in `Build/Ministry/Features/Source-Library/CFT-Wants.md`. This file says how the search ran, which hosts answered, and where each "not found" was looked for.

## How it ran

- The holdings check came first: file names grepped by author and title words for each candidate. It found Palóu in Spanish and English (S-63), Seth's Armenians in India (S-117, which the pass had marked "no source"), Sahagún tome III (S-40), Rhodes (Vietnam), Muratori in Italian and English, Dobrizhoffer, Vieira, Xavier, Gouvea, Geddes, Raulin, Legge and Trigault already held.
- The lead (Opus) searched archive.org itself (advancedsearch by title, creator and subject words; item metadata; the beta full-text search), Chinese and Japanese Wikisource, and the national-library hosts below, and made each rights, dating and shelf call.
- Seven Sonnet writers each turned a list of the lead's picks into one specification per file (header, registry entry, queue row, staging rows, line ranges to strip), reading the title page, the tail and the loci in the host text. The lead ruled on what they raised (below). A script then wrote each file: it downloads the host text twice, requires the two copies to be identical and equal to the host's listed size, strips only the stated host-line ranges, writes the header and the body, and checks the body byte for byte against the second download. One host file (the Gutenberg Henis) is ISO-8859-1 and was transcoded to UTF-8 before the check.
- Two Opus reviewers that took no part in the writing split the 50 files and checked each header against its file. Their findings and what was done with them are in the batch's section in `CFT-Wants.md`.
- archive.org was unsteady through the afternoon (HTTP 500 and connection resets on download and on the full-text search); every failed download was retried until it came through, and every file in the batch passed the double-download check.

## The lead's rulings on the writers' specifications

- **Montoya, Conquista espiritual, 1639.** The Larramendi upload carries CC BY-NC-ND 4.0; the Seville University scan of the same edition (`A1100623`) carries the Public Domain Mark and was taken.
- **Thevet, 1558.** The Sainte-Geneviève scan (Public Domain Mark) was taken; the Padua scan is CC BY-NC-SA; `lessingularitez00thevgoog`, recorded as 1558, is Gaffarel's edition of 1878 and was not taken.
- **Léry.** Gaffarel's two tomes (1880) reprint the second edition (1580), so the first edition (1578) was taken as well, from the more readable of the two JCB scans (`histoiredunvoyag06lryj`).
- **Techo tomes III and IV.** The only complete scans are Princeton replacement volumes whose last lines read "In compliance with current copyright law, the Library Bindery Co. of PA produced this replacement volume ... 2004". This is a library's statement of preservation copying, not a notice against reproduction: the lines were stripped and quoted in the headers. The Princeton date stamps and labels stay, named, as library stamps did in batch 1.
- **Henis.** Gutenberg #13216 is taken from its archive.org mirror (gutenberg.org was down for maintenance); the ASCII sibling file has its accents stripped and was not used.
- **The Colección general, tome IV.** Its title page reads "tocantes a la tercera epoca ... Año de M.DCC.LXX" (1770), not the record's 1768; the file name follows the title page.
- **Azara.** Tome I holds the chapter on the Jesuit reductions; tome II is thin for S-29 and was not taken.
- **Oré.** The Rituale holds Guaraní texts (and Quechua, Aymara, Puquina and Mochica); the file name carries every language present.
- **Cárdenas.** No year is printed; the record's 1640 is impossible (the text cites documents of 1649 and February 1652), and the 1768 reprint says the memorial was presented on 26 November 1652. The file is named 1652 and the header says the year is inferred.
- **Garcilaso.** The two uploads labelled 1609 are a modernized transcription of 2009, not the princeps; the 1918 Lima edition, tome I, was taken.
- **Las Casas, Apologética historia.** The Russian-library scan of NBAE 13 has unreadable OCR; the Toronto scan of the same book (`historiadoresdei01serr`) was taken.
- **Molina, 1916.** The Larramendi upload carries CC BY-NC-ND 4.0; no other scan of the Lima edition was found, so the text came in on its date with nothing of the uploader's kept. The English of 1873 came in from a Burt Franklin photo-reprint, its lines stripped.
- **Frei Vicente do Salvador, 1918.** The Brasiliana USP notice at the end (non-commercial use only; asks not to republish online) is stripped and quoted; no other scan of the 1918 edition or of the 1889 first printing was found, so the text came in on its date as a last resort.
- **Sandoval.** The upload's own BNE record names the Bogotá edition of 1941; held for Mark (see `CFT-Wants.md`).
- **Archivo Portuguez-Oriental, fascicle 6.** The scan is the Asian Educational Services photo-reprint of 1992; its title, imprint and ISBN lines (host lines 1-121) are stripped; the original title leaf reads Nova Goa, 1876.
- **Fernández's life of Claver (1666)** was found by the lead's second search after the writers had finished, and was written up and vendored by the lead.
- **Author slugs.** Staging author slugs follow the file prefixes (`lery-jean-de`, `thevet-andre`, `gaffarel-paul`), so the corpus map validates clean.

## Hosts reached

| host | result |
|---|---|
| archive.org | searched and read in full; HTTP 500 and resets for part of the afternoon; the beta full-text search answered with `page_type=collection_details&page_target=texts` and failed intermittently |
| zh.wikisource.org, ja.wikisource.org | page fetches and `action=raw` worked; the search API returned non-JSON for several queries |
| bndigital.bnportugal.gov.pt (Biblioteca Nacional de Portugal), www.cervantesvirtual.com, memoria.bn.gov.br, dl.ndl.go.jp and ndlsearch.ndl.go.jp (National Diet Library), digitale-sammlungen.de | answered; only the NDL OpenSearch was queried (Shimabara titles; the hits are prints of 1704 and editions of 1980 and later, or Edo prints with no open text) |
| bdh.bne.es (Biblioteca Digital Hispánica), bndigital.bn.gov.br (Biblioteca Nacional do Brasil), gallica.bnf.fr, babel.hathitrust.org | HTTP 403: for a person with a browser |
| bvpb.mcu.es, brasiliana.usp.br | no answer |
| gutenberg.org | HTTP 503 (maintenance); the archive.org mirror of #13216 was used |
| books.googleapis.com | refused (quota) |

## Not found, with where it was looked

- **The Goa provincial councils** (Archivo Portuguez-Oriental fascicle 4, Nova Goa 1862): `title:(archivo portuguez)`; `title:(portuguez oriental)`; `creator:(rivara) OR creator:(cunha rivara)` (finds O Chronista de Tissuary and the AES reprint of fascicle 6 only); `title:(concilios provinciaes) OR (title:(concilio) AND title:(goa))`; full text `"primeiro concilio provincial" goa` (bibliographies and catalogues only) and `"archivo portuguez-oriental"` (citations only); Google Books refused.
- **Tamil sources** (Henriques, Nobili): `nobili AND (tamil OR tamoul) AND date:[1600 TO 1931]`; `title:(doctrina christam) OR title:(flos sanctorum) AND tamil`; full text "doctrina christam" tamul, "thambiran vanakkam". A **Paravar-written source**: none named by any host.
- **Giamil, Genuinae relationes (1902)**: `giamil OR title:(genuinae relationes)`; `creator:(giamil) OR title:(relationes inter sedem apostolicam)`.
- **Sandoval's prints of 1627 and 1647**: `creator:(sandoval, alonso) OR title:(instauranda aethiopum)`; `title:(naturaleza policia sagrada)`; full text "instauranda aethiopum" (catalogues and the 1956 Bogotá edition cited).
- **Albornoz on Taki Onqoy**: `creator:(albornoz) AND date:[1550 TO 1931]`; full text "taqui ongo" (failed on the host twice). His papers were first printed after 1931.
- **Sahagún in Nahuatl** (Seler, Einige Kapitel aus dem Geschichtswerk, 1927): `title:(einige kapitel aus dem geschichtswerk)`; `creator:(seler) AND sahagun` (finds the Altmexikanische Studien of 1890 only); `sahagun AND (nahuatl OR aztekischen OR mexicain) AND date:[1840 TO 1931]`.
- **Shimabara in Japanese on archive.org**: `title:(shimabara) AND date:[1600 TO 1931]`; NDL OpenSearch `title=島原記`; the Wikisource holdings are the ones named in `CFT-Wants.md`. **Duarte Correa's Relaçam** (1643?): full text "Ximabara" correa (bibliographies only).
- **Vincent Soler's letters and the classis of Brazil**: `creator:(soler) AND (brasil OR bresil OR brazil)`; `creator:(soler) AND date:[1630 TO 1660]`; full text "vincent soler" bresil, "seventeen letters" soler, "classis van brasil".
- **A Guaraní-written letter of the 1750s**: `title:(guaranitica)`; the treaty-war searches above; none.
- **Techo's Latin of 1673**: `creator:(techo) OR title:(historia provinciae paraquariae)`; `title:(history of the provinces of paraguay)` (the English in Churchill's Collection was not found as a separate item).
- **Cardim's Tratados (1925) and Do principio e origem dos indios (1881)**: `title:(tratados da terra e gente do brasil)`; `cardim AND title:(principio e origem dos indios)`; `creator:(cardim) AND date:[1600 TO 1931]`.
- **A second scan of Frei Vicente**: `title:(historia do brasil) AND (vicente OR salvador) AND date:[1880 TO 1931]`; `title:(annaes da bibliotheca nacional)`; full text "frei vicente do salvador" "historia do brasil" 1889.
- **Other scans of Sandoval and of Molina 1916**: full text "instauranda aethiopum", "fabulas y ritos de los incas" (no other scan of either edition).

## Located, not taken

As listed in `CFT-Wants.md`, batch 6, with these archive.org ids: `arteybocobulario00ruiz`, `bub_gb_JuQSMd57XS8C` (Montoya's Arte, 1640), `artebocabulario00platgoog` to `04montgoog` (Platzmann 1876); `conquista-espiritual-hecha-por-los-religiosos-de-la-compania-de-iesus` (Larramendi); `memorialydefenso01unkn`, `apendicedemonume02unkn` (the 1768 Cárdenas collection); `histoireduparagu00char` and the 1757 tomes, `bim_eighteenth-century_the-history-of-paraguay_charlevoix-pierre-fran_1769_1`; `historiadelacon05lozagoog` and siblings; `coleccindeobra01ange` to `06ange`; `descripcionehist02azar`; `relaoabbreviadad00pomb`; `tratadodelimites00port_0` (a manuscript copy); `histoiredunvoyag00lryj`, `01lryj`, `03lryj`, `04lryj`, `05lryj`, `reizedoordebinne03carv`, `historianauigati00lryj`; `lessingularitez00thevgoog`, `lessingularitezd00thev_0`, `Les-singularitez-de-la-France-antarctique-autrement-nommee-Amerique-de-plusieur-PHAIDRA_o_400921`; `histoiredesmarty02cres_0`; `pli.kerala.rare.12070`, `lamissiondumadu01jesugoog`, `lamissiondumadur0000unse_o9q8` (Bertrand I, III, IV); `daasiadejoodeb71barr` and the Barros and Couto set; `in.gov.ignca.14103` (Correia's Lendas); `voyageoffrancois01pyra`, `03pyra`, `voyagedefranoisp00pyra`; `histoirevniverse00seme`; `gri_33125008463396`, `BIUSante_00988`, `b33551364`, `McGillLibrary-126082-3028` (Kircher); `lastlechrtienne00havrgoog` (Havret part III alone); `histoiregenerale00dute_1` to `_5`; `nouveauvoyageaux04laba_1` (Labat); `dictionairefranc01bret` (Breton); `loscomentariosre02vega` to `06vega`; `chronicadacompan00vasc`, `01vasc` (1865); `novoorbeserafico01jaborich`, `orbe-serafico-1`, `-2`; `historiadaameric01roch`, `historiadaameri01pittgoog` (1880); `casparisbarlirer00baer`, `casparisbarlaeir00baer` (1660); `apostolicaypenit00fern` (Toronto); `bub_gb_uUf3G0iaWfQC`, `vidadesanpedroc00briogoog` (Claver, 1850 and 1889); `histoiredelarel01paggoog` (Pagès, for the follow-up).
