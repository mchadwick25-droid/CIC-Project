# E79-4: items named with no source held yet (2026-12-05)

Ruling: the eras 7 to 9 sweep, Q9 (b), Mark "all recommended" (Decision-Log, "The eras 7 to 9 sweep ruled (Mark)", 2026-12-04): the 48 Group F items as data, and a list per era on the method or data page. Mark's direction of the same date: "even if something doesnt have an opens source we need to name it and let people know we dont have sources".

## What was built

- `cic-website/data/named-no-source.json`: the 48 items, each with an id, the name, `loggedIn` (the sweep pass that logged it: "era 7" or "eras 8 and 9", not a date), `sourceHeld`, and either `heldFiles` (Library files under `cic/texts/`) or a `wanted` line. No date, place, kind or story is carried: a named item says its name and whether the Library holds a source.
- `tools/validate-census.mjs` checks the file (allowed fields only, a held item names files that exist, an open item says what is wanted); `tools/tests/validate_census_named_no_source.test.mjs` tests it; the file is served beside the census (`tools/build_tree_site.mjs`).
- The method page has a new section, "Named, with no source held yet", generated from the file; the data page names the file. Data release 60. Mark approved the page's wording as written on 2026-12-05 (Decision-Log, same date).

## How "source held" was set

For each of the 48, the Library's own records were read: `Build/Ministry/Features/Source-Library/CFT-Wants.md`, the batch 7 section (which says which items batches 1 to 6 served), the batch 5 and 6 tables and the batch 1 to 4 sections. An item is marked held when a Library file is recorded against it by that item's S-id or name. `heldFiles` lists one to six of those files, checked to exist. It is not the full shelf for the item.

Result: **47 of the 48 now have a source held. One has none: S-89**, the Japanese lay confraternities (the konfuraria) and the catechists. Batch 6 searched for a confraternity rule and a Jesuit or Japanese source and did not find one ("a confraternity rule", CFT-Wants, batch 6, "Searched and not found").

## Points for Mark

- **S-89 and Pagès.** The batch 6 follow-up table labels Pagès's Histoire de la religion chrétienne au Japon (1869) "S-89, Shimabara", but Shimabara is S-41 and the note speaks only of the 1638-1639 rising. It is read here as the S-41 text, so S-89 stays without a source. If Pagès does carry the confraternities, S-89 moves to held and the page's list is empty.
- **Held does not mean told.** A held item still has no entry. Some are held on one text only (S-83, S-85, S-116, S-117). S-116 is held on Roe's letters about the Codex Alexandrinus as a gift, not on the codex itself.
- **Era is the sweep window.** For the 47 held items the file says only which pass logged them. Their real era is decided when each is written up (E79-5, E79-6).
- **Public page.** It names only S-89. The 47 are said by count. Whether to name them too, or keep the list to the unsourced, is the wording Mark is asked to approve.

## The 48

| Sweep id | Name | Source held | Where recorded | Files listed |
|---|---|---|---|---|
| S-16 | German liberal Protestant theology, Schleiermacher to Harnack | yes | batches 1 to 4 | 4 |
| S-27 | The French school of spirituality | yes | batches 1 to 4 | 4 |
| S-78 | The Georgian Church, 1517-1650 | yes | batch 5 | 2 |
| S-79 | Orthodox Slavs and Romanians under Ottoman and Habsburg rule, 1517-1650 | yes | batch 5 | 3 |
| S-80 | Ruthenian Orthodoxy before 1596: the brotherhoods and the Ostroh Bible | yes | batch 5 | 2 |
| S-81 | Portuguese and friar missions of the Swahili coast, Guinea coast, Sao Tome and Cape Verde, 1517-1650 | yes | batch 5 | 3 |
| S-82 | Brazil and Dutch Brazil | yes | batch 6 | 4 |
| S-83 | Maryland, the Catholic colony and the Act | yes | batches 1 to 4 | 1 |
| S-84 | Black Catholics of Cartagena (Sandoval and Claver) | yes | batch 6 | 2 |
| S-85 | Palmares and the quilombos | yes | batch 6 | 1 |
| S-86 | Taki Onqoy and the Andean revival | yes | batch 6 | 2 |
| S-87 | The Franciscan missions of Spanish Florida and New Mexico | yes | batches 1 to 4 | 3 |
| S-88 | The Caribbean before 1815 | yes | batch 6 | 2 |
| S-89 | Japanese lay confraternities (the konfuraria) and the catechists | **no** | batch 6 | 0 |
| S-90 | The Spanish Protestants and the Bible of the Bear | yes | batches 1 to 4 | 4 |
| S-91 | The Black confraternities of Lisbon and Seville | yes | batches 1 to 4 | 2 |
| S-92 | The radical sects of the English Revolution | yes | batches 1 to 4 | 3 |
| S-93 | Eastern Christians in North America before 1906 | yes | batch 7 | 1 |
| S-94 | French Louisiana and the Illinois country, 1699-1803 | yes | batch 7 | 4 |
| S-95 | The Cherokee: Moravian and Presbyterian missions, Worcester, the Removal | yes | batch 7 | 6 |
| S-96 | The Middle and Southern colonies' awakening (Log College, Davies, the Separate Baptists at Sandy Creek) | yes | batch 7 | 4 |
| S-97 | A regional row of British North America after 1763 (Loyalists, Black Loyalists, Methodists of Upper Canada, the Kirk) | yes | batch 7 | 3 |
| S-98 | The Doukhobors' move to Canada | yes | batch 7 | 6 |
| S-99 | Catholic Spain and Portugal at home, 1650-1906 | yes | batches 1 to 4 | 3 |
| S-100 | The Dutch Reformed Church after 1650 | yes | batch 7 | 5 |
| S-101 | The Labadists and Jean de Labadie | yes | batch 7 | 5 |
| S-102 | The Swiss Reformed churches | yes | batch 7 | 5 |
| S-103 | The Church of Ireland and the Ulster Presbyterians (with the Orange Order) | yes | batches 1 to 4 | 2 |
| S-104 | The nineteenth-century Catholic congregations (Salesians and others) | yes | batch 7 | 5 |
| S-105 | The Prussian Union | yes | batch 7 | 4 |
| S-106 | Sir Thomas More and John Fisher | yes | batch 7 | 5 |
| S-107 | The Dissolution of the monasteries and the Pilgrimage of Grace | yes | batch 7 | 4 |
| S-108 | William Laud, the Caroline divines, Lancelot Andrewes and John Donne | yes | batch 7 | 6 |
| S-109 | Jenny Geddes and the Prayer Book riot | yes | batch 7 | 4 |
| S-110 | The Venetian Interdict (with Paolo Sarpi) | yes | batch 7 | 5 |
| S-111 | Giordano Bruno | yes | batch 7 | 4 |
| S-112 | The Spanish Armada | yes | batch 7 | 6 |
| S-113 | Moriscos and conversos in Spain | yes | batch 7 | 4 |
| S-114 | Rosicrucians and Paracelsus | yes | batch 7 | 6 |
| S-115 | Primoz Trubar, Slovene and Croatian Protestant books | yes | batch 5 | 3 |
| S-116 | The Codex Alexandrinus | yes | batch 5 | 1 |
| S-117 | The Armenians of India | yes | batch 6 | 1 |
| S-118 | Orthodoxy in Siberia | yes | batch 7 | 6 |
| S-119 | Kateri Tekakwitha | yes | batch 7 | 4 |
| S-120 | The Acadians | yes | batch 7 | 2 |
| S-121 | Inca Garcilaso de la Vega | yes | batch 6 | 2 |
| S-122 | Soren Kierkegaard | yes | batch 7 | 3 |
| S-123 | N. F. S. Grundtvig | yes | batch 7 | 4 |
