# Eras 7 to 9 sweep, Library batch 1: search log (2026-12-04)

The Separatists and early New England: candidates S-01 and S-09, and the era 7 North America stories and people of the merged record (S-34, S-39, S-47, S-49, S-53, S-61, S-62, S-64, S-83, S-87, with New France). The record of the batch is its section in `Build/Ministry/Features/Source-Library/CFT-Wants.md`. This file holds how the search ran and what the checks found.

## How it ran

- Searches: the archive.org advancedsearch and `/metadata/<id>` endpoints; texts from `/download/<id>/<id>_djvu.txt`. Every byte count equals the size the host lists.
- Five Sonnet readers wrote one fact sheet per file (title page with line numbers, imprint year, OCR quality, end of file, preamble, rights-word search, the wanted passages). I wrote the headers from those sheets and from page images read where a year was doubtful (Magnalia vol. I, Whitaker, Hoornbeeck).
- Two Opus reviewers split the 48 files then vendored (Champlain came in after) and checked each header against its own file. Every body matched a fresh download of the host text. The reviews found header defects, mostly unsupported wording: a reprint title leaf the Sagard scan does not hold, an Ainsworth phrase, a stamp, Dexter's name read wrongly, line numbers, copyright lines described as "no notice". The files were regenerated from corrected specifications, not patched.

## Hosts reached

| host | result |
|---|---|
| archive.org | searched and read in full |
| Delpher (KB), Leiden University Digital Collections, Munich Digitization Centre (MDZ), e-rara | home pages load; their search pages are scripted and returned no result list to this client; not searched through. Logged for a person with a browser |
| Gallica (BnF), Europeana, HathiTrust, DBNL | refuse this client (HTTP 403) |
| KB Delpher SRU (`jsru.kb.nl`) | answers, but the book collection name is not public here ("Collection Boeken does not exist") |
| nl.wikisource.org | rate-limited (HTTP 429) |

## Not found, with where it was looked

- Kist's article on John Robinson (Nederlandsch Archief voor Kerkelijke Geschiedenis, 1848): archive.org lists three volumes of the Archief, all dated 1841 in the record (`nederlandscharc00unkngoog`, `01`, `02`); their text holds no "Robinson". The 1848 volume was not found. Delpher and the Leiden host are the places to try.
- Dutch consistory, classis or church-council records on the English church at Leyden or Amsterdam: none found on archive.org; the Dutch-side records the Library now holds sit inside Eekhof 1920, Hoop Scheffer 1881 and Harris and Jones 1922.
- Michaelius's letter of 1628 in full Dutch: Eekhof 1913 (held) prints excerpts and refers the whole letter to its appendices, which are not in this scan (the scan is part I only). Megapolensis's "Kort ontwerp van de Mahakvase Indiaenen" in Dutch: not found.
- Strachey, Lawes Divine, Morall and Martiall (1612): not found separately; Strachey's Historie of Travaile (Hakluyt Society, 1849; `historietravail00majogoog`) was seen and is a different work.
- Barrow, Greenwood: the Library now holds Barrow's Briet discoverie (1590) and Burrage's documents; Greenwood's "An answer to George Giffords" (1590, `bim_early-english-books-1475-1640_an-answers-to-george-gif_greenwood-john_1590`) was located and not taken.
- Plymouth side of the December 1650 visit of the Jesuit (S-53): the Plymouth Colony Records vols. 1-2 (`recordsofcolonyo0102newp`, 1855-61) hold no Druillettes passage (searched Druillet, Dreuillet, Dreulet). Records vol. 3 (1651-61) was not read.
- Marie de l'Incarnation in the Jamet edition (1929 onward): not found on archive.org.
- Champlain in a clean scan: the held copy is a microfilm with a poor OCR; Laverdière's edition of 1870 was not searched.

## Located and not taken

- Orlers 1614, second printing of 1641 (`gri_33125008259653`); Broes, De Engelsche Hervormde Kerk (1825, `deengelscheherv00broegoog`); Kingsbury, Records of the Virginia Company (1906, `recordsofvirgini01virg` and following); Gookin, Historical Collections of the Indians in New England (`bim_eighteenth-century_historical-collections-o_gookin-daniel_1792`, OCR poor) and Gookin's Doings and Sufferings in Archaeologia Americana; Bayly's Practice of Piety in Massachusett (`manitowompaepoma00bayl`, 1665) and Shepard's Sincere Convert in Massachusett (`sampwutteahaequi00shep`, 1689): the Native-language texts and the praying towns belong to S-23, batch 2; Benavides' Relatio in Latin (`relatioquamphili00bena`, 1634) and in German (`relatiowelchephi00bena`, 1634): open translations beside the Spanish original and Ayer's English, not needed for a gap; Winthrop's Short Story of 1692 (`shortstoryofrise00wint`), which Adams (held) prints; the Sabin reprint of the Day-Breaking (`daybreakingifnot00wils`, 1865).
- Held for Mark: nothing in this batch. No upload carries a licence.

## The Mamusse Bible

The scan holds the Old Testament, Psalms and a catechism, not the New Testament its title names. Its OCR of the Massachusett is too noisy to quote or render. The language code is `wam` (ISO 639-3 Wampanoag, under which the Massachusett language is listed); the host record says `alg`.
