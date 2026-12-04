# Names a general visitor would look for: era 7, Asia and the Pacific; Latin America and the Caribbean; North America to 1650

Method: each name was searched as text across all 628 entries of `cic-website/data/world-census.json` (name, descriptions, people, stories), and in `cic-website/data/search-names.json` (34 rows, none of these). "Told" means a row's own text tells it. "Named only" means a row mentions the word and does not tell it. Row ids are the census ids. Verified by text search of the census file in this pass.

| # | Name a visitor would look for | Row that tells it | Notes |
|---|---|---|---|
| 1 | Pilgrims | not told | "Pilgrim" appears in the census only for other pilgrims and Bunyan's *Pilgrim's Progress*. Candidate E7AA-2 |
| 2 | Mayflower, Mayflower Compact | not told | text search found no "Mayflower". Candidate E7AA-2 |
| 3 | Plymouth Colony, William Bradford, John Robinson | not told | "Plymouth" appears only for the Brethren and Boniface. E7AA-2 |
| 4 | Puritans in New England, Massachusetts Bay, John Winthrop | `puritanism` (named only) | tells the 1630 sailing and Harvard; no Winthrop, no Bay church |
| 5 | Anne Hutchinson, Antinomian controversy | not told | the Awakening row mentions "Hutchinson" case histories of Edwards, a different person. E7AA-10 |
| 6 | Roger Williams, Rhode Island | `the-baptists` (named only, one legacy line) | E7AA-11 |
| 7 | Harvard | `puritanism` (named, legacy line) | founded 1636 per the row |
| 8 | John Eliot, Praying Indians | not told | E7AA-18 |
| 9 | Jamestown, Virginia 1607, Pocahontas | not told | E7AA-17 |
| 10 | Maryland, Lord Baltimore | not told | hold H-2 |
| 11 | New Amsterdam, Dutch Reformed on Manhattan | not told | E7AA-13 |
| 12 | Isaac Jogues | not told | E7AA-8 |
| 13 | Jean de Brébeuf, the Huron martyrs | `the-society-of-jesus` (story "Brébeuf's Instructions, and What Happened to Him"); `new-france-mission-born-christianity` (Hurons) | told |
| 14 | Marie de l'Incarnation, Ursulines of Quebec | not told | E7AA-12 |
| 15 | Kateri Tekakwitha | not told | she lived 1656-80 [S], era 8; for the North America pass |
| 16 | Membertou, Sillery | `new-france-mission-born-christianity` | told |
| 17 | Our Lady of Guadalupe, Juan Diego | `colonial-latin-american-devotional-catholicism` | told (era 8); the 1576 Sahagún passage is E7AA-14 |
| 18 | Bartolomé de las Casas | not told | E7AA-4; Montesinos is a gap story (1511) |
| 19 | Valladolid debate | not told | named only in the Tridentine and Teresa rows for other matters |
| 20 | Motolinía, the Twelve Franciscans of 1524 | `new-spain-and-andes-mission-born-christianity` | told |
| 21 | José de Acosta | `new-spain-and-andes-mission-born-christianity` | told |
| 22 | Guaman Poma | `mission-born-christianities-kirishitan-japan-kon` (story "Guaman Poma Draws the Priests"); `new-spain-and-andes-mission-born-christianity` (named) | told |
| 23 | Inca Garcilaso de la Vega | not told | no census hit |
| 24 | Rose of Lima, Martín de Porres | `colonial-latin-american-devotional-catholicism` | told (era 8 row, saints of the 1600s) |
| 25 | Peter Claver, Cartagena | not told | hold H-3 |
| 26 | Palmares | not told | hold H-4 |
| 27 | Jesuit reductions of Paraguay, Guaraní | `society-of-jesus-1650-1814` | told for 1717 on; 1609-1650 not told. E7AA-3 |
| 28 | Iguazú | not told | no census hit; see E7AA-3 |
| 29 | Villegagnon, Guanabara, French Antarctic | not told | E7AA-6 |
| 30 | Francis Xavier | `the-society-of-jesus` (story "Xavier Writes from Kagoshima"); `kirishitan-japan` | told in Japan; not on the Paravar coast |
| 31 | Paravars, Fishery Coast, Tuticorin | not told | E7AA-1 |
| 32 | Goa, the Goa Inquisition | `st-thomas-christians-under-portuguese-pressure-d` and `catholics-of-dutch-ceylon` (Goa named only) | E7AA-1 |
| 33 | Roberto de Nobili, Madurai | `the-society-of-jesus` (people list line) | named only |
| 34 | Synod of Diamper | `st-thomas-christians-under-portuguese-pressure-d` | told (story "Diamper: The Synod That Burned the Books") |
| 35 | Coonan Cross Oath | `st-thomas-christians-under-portuguese-pressure-d`; `st-thomas-christians-two-obediences` | told |
| 36 | Mar Abraham | not told | E7AA-5 |
| 37 | Matteo Ricci, Michele Ruggieri | `china-mission-born-christianity`; `the-society-of-jesus` | told |
| 38 | Xu Guangqi (Paul Su) | `china-mission-born-christianity` | told |
| 39 | Nestorian Stele of Xi'an | `the-church-of-the-east-on-the-silk-road` (era 4) | the 1625 finding is not told. E7AA-7 |
| 40 | Chinese Rites controversy | `chinese-catholicism-1650-1906` | told (era 8) |
| 41 | Twenty-Six Martyrs of Nagasaki | `mission-born-christianities-kirishitan-japan-kon` (story "The Twenty-Six at Nagasaki") | told |
| 42 | Hidden Christians (Kakure Kirishitan) | `japans-hidden-christians` (1650-1865) | told |
| 43 | Shimabara rebellion | not told | E7AA-15 |
| 44 | Alexandre de Rhodes | `vietnamese-catholicism-to-1815` (era 8) | told; start date E7AA-16 |
| 45 | Doctrina Christiana of 1593 (Tagalog) | `philippine-catholicism` (story "The Governor's License and the Chinese Printer") | told |
| 46 | Joseph Vaz | `catholics-of-dutch-ceylon`; gap story "Joseph Vaz Slips into Ceylon" (1687) | told |
| 47 | The Great Awakening (first) | `the-evangelical-awakening-in-new-england` (shown as "New England") | told, but under a different name: see note on the lead in summary.md |
| 48 | The Second Great Awakening, camp meetings | `the-second-great-awakening-and-camp-meeting-worl` (era 9) | outside this pass |
| 49 | Jean de Léry | not told | E7AA-6 |
| 50 | Dutch Brazil | not told | hold H-1 |
