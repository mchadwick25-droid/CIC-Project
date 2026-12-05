# Eras 7 to 9 sweep, Library batch 7: search log (2026-12-04)

Group F of the merged record: the items named with no source held. The record of the batch is its section in `Build/Ministry/Features/Source-Library/CFT-Wants.md` ("Eras 7 to 9 sweep, batch 7").

## Which group F items this batch took

Group F has 48 items (S-16, S-27, S-78 to S-123). Before any search the batch checked what batches 1 to 4 had brought in (the registry and their sections of `CFT-Wants.md`) and what batches 5 and 6, still running, were claiming on their branches (`claude/library-eras7-9-batch5` and `-batch6`, read only).

- Already served by batches 1 to 4: S-16 and S-99 (batch 3), S-27, S-90, S-91, S-92 (batch 4), S-83 and S-87 (batch 1), S-103 (batch 3, with S-14). Batch 3 had also brought in four Danish files for S-122 and S-123 (Samlede Værker vol. XIV, Kjerlighedens Gjerninger, Synspunktet, and Grundtvig's Sang-Værk vol. I); this batch adds to them.
- Claimed by batch 5: S-78, S-79, S-80, S-81, S-115, S-116.
- Claimed by batch 6: S-82, S-84, S-85, S-86, S-88, S-89, S-117, S-121.
- Taken by this batch (25 items): S-93, S-94, S-95, S-96, S-97, S-98, S-100, S-101, S-102, S-104, S-105, S-106, S-107, S-108, S-109, S-110, S-111, S-112, S-113, S-114, S-118, S-119, S-120, S-122, S-123. S-94 and S-119 were already partly served by the held Thwaites (vols. 1-71) and the 1767 Code noir; S-120 by Akins (1869) and Casgrain's Pèlerinage (1887); S-98 by Bonch-Bruevich's Zhivotnaia kniga (1909); S-95 by Boudinot's Address (1826) and the Cherokee Constitution (1828), brought in by the batch 2 follow-up while this batch searched (this batch's pick of the Address was the same scan and was not vendored again); S-97 by Rippon's Baptist Annual Register (David George's account).

## How it ran

- Six Opus search helpers, one per ground (North America; England and Scotland; the Low Countries, Switzerland and Germany; Italy and Spain; Denmark; Siberia), each with its own scratch folder and a common brief: check the Library first by title words and spelling variants; search archive.org by metadata (`advancedsearch.php`) and full text (`services/search/beta/page_production/?service_backend=fts`); search Wikisource in the language, Gutenberg, Google Books full view, Runeberg and the national hosts; read the title page in the OCR, and the page image where the OCR year is doubtful; reject any scan with a notice against reproduction; only text published before 1932.
- The lead (Opus) chose the picks, the rights and dating calls and the shelf of each file, and kept the not-found list below.
- Sonnet helpers drafted one specification per file (header, registry entry, queue row, staging row) with every cited host line re-read. The lead then printed every cited line beside the header claim and checked it, and read the title-page image for every year the OCR did not carry cleanly. Five years were settled this way that the drafts had from the record or the preface only (Dodds vols. I and II, 1915; Roper, 1822; Waite's Paracelsus, 1894; Malan, 1869; Schwarze, 1923), and two drafted years were corrected from the image (Ypeij and Dermout vol. III is 1824 and vol. IV 1827, not 1834 and 1837).
- A script wrote each file (header, a blank line, 70 underscores, a blank line, the host text unaltered but for the named strips at head and tail), the registry entry, the queue row and the staging file from the one specification. A second script then downloaded every host text afresh and compared each body byte for byte, and checked the header offset, the one registry entry, the one queue row and the staging file.

## Hosts reached

| host | result |
|---|---|
| archive.org | searched and read in full; metadata, full-text search, page images |
| Project Runeberg | reached; the Kierkegaard Samlede Værker (2nd ed.) and Begtrup's Grundtvig taken from its OCR text |
| Project Gutenberg | reached; Hollander's Kierkegaard (1923) and Walworth's Kateri Tekakwitha (1891) taken |
| Delpher | reached through its API and resolver.kb.nl; the Algemeen Reglement of 1816 taken as its page OCR, assembled twice |
| Canadiana.ca, DBNL, e-rara.ch, prlib.ru, Western Carolina University (Cherokee Phoenix transcriptions) | reached; e-rara and prlib not trawled |
| Wikisource (en, fr, ru, it, es) | reached intermittently; rate-limited |
| Google Books API | refused (429, daily quota) on every helper |
| Gallica, Biblioteca Digital Hispánica | refuse this client (403) |
| BVPB | 429 |
| Evans TCP (quod.lib.umich.edu) | 403 behind a browser check |
| Georgia Historic Newspapers | behind a Turnstile check (the Cherokee Phoenix page scans) |
| Library of Congress (loc.gov, tile.loc.gov) | not tried by the batch; the follow-up took the Cherokee Phoenix OCR from it (slow, with intermittent 503s) |
| adl.dk (Arkiv for Dansk Litteratur) | TLS failure; tekster.kb.dk: the proxy tunnel closed during the batch, reached by the follow-up (the Kierkegaard and Grundtvig first printings taken from it) |
| da.wikisource | rate-limited, not searched |
| dlib.rsl.ru, rusneb.ru | timeout |
| HathiTrust | not tried by the batch; the follow-up found the catalogue API answers (volumes/brief by record number), while the search page, page viewer and text download refuse this client (browser check, 403) |

## Not found, with where it was looked

- S-93: an English life of Alexis Toth before 1932; Toth's own tract in Russian or Rusyn; anything by Raphael Hawaweeny (Arabic and English); Greek parish records. archive.org (title and creator), en and ru Wikisource. The only Toth translation found (`seekthetruth`) is Soldatow's of 1994, "All rights reserved", though the upload carries a Public Domain Mark: rejected.
- S-95: the Springplace mission records as a printed text; the Moravian Periodical Accounts of 1800-1840; the Cherokee Phoenix as text was found by the review and taken by the follow-up from the Library of Congress OCR (see "Follow-up" below); the Western Carolina University transcriptions are a second witness, their terms not stated.
- S-96: Gilbert Tennent, The Danger of an Unconverted Ministry (1740): archive.org title and full text, en.wikisource, not in the 1856 Sermons and Essays by the Tennents; Evans TCP refused.
- S-97: John Marrant's Journal (1790): a text. archive.org item 00000037 holds page images only (130 TIFF files with JPEG copies, no OCR), under the Public Domain Mark 1.0 (State Library of Pennsylvania); the batch logged it as metadata only, which was wrong. Evans TCP refused. Logged as page images only, for our own OCR run or a person.
- S-100: a Voetian or Cocceian treatise after 1650 in usable OCR, beyond the Voetius already held (Brakel's Redelijke Godsdienst exists only in blackletter OCR that is garbled).
- S-101: Labadie's own French works (La Réformation de l'Église par le pastorat, Le Héraut du grand Roi Jésus, the Déclaration); Dittelbach's Verval en val der Labadisten (1692); the Dutch Eukleria of 1684. archive.org and Delpher; Gallica, where Labadie's prints most likely sit, refused.
- S-102: Hundeshagen and Hagenbach on the Swiss churches after 1650; records of the Compagnie des pasteurs of Geneva; the Free Church of Vaud's own documents beyond Vinet.
- S-104: Bosco's Il giovane provveduto, the Regole of 1874-75, Lemoyne's Memorie biografiche, the Bollettino Salesiano, the English Villefranche of 1890. archive.org, it.wikisource.
- S-105: an English account of the Union or the Old Lutherans before 1932 (archive.org: "old lutherans", "church in Prussia", "Prussian union"); the first Agende of 1822.
- S-106: a separate printing of More's trial record of 1535 (the indictment is quoted in Bridgett); an edition of More's Latin letters before 1932.
- S-107: the Pontefract articles printed on their own (they are inside Dodds); Letters and Papers vol. XI.
- S-108: Donne's LXXX Sermons (1640) in usable OCR (Early English Books microfilm only).
- S-109: where the name first appears. Corrected by the follow-up: Baker's Chronicle in the edition of 1670 (archive.org `chronicleofkings00bake`, title page 1670, djvu line 86426) names "Jane or Janot Guddis, (yet living at the writing of this relation)". The DNB (vol. 21, 1890) dates the naming to the continuation of 1660; in the 1660 third edition (EEBO `..._baker-sir-richard_1660`, title page "THIRD EDITION ... To the End of the Year M.DC.LVIII", passage at djvu line 56277) and in both 1665 scans the riot is told without a name. That is read in the OCR only; 1660 against 1670 stays unresolved until the page images are read. Baillie, Gordon, Row, Guthry 1702 and the Rothes relation do not name her; Kirkton (1817 edition) has "ane unknown obscure woman", and the name there is the 1817 editor's footnote; Skinner (1788) has "a Janet Geddes".
- S-110: the Trattato dell'interdetto on its own (it is in the Raccolta taken).
- S-111: Berti, Documenti intorno a Giordano Bruno (1880).
- S-112: Ubaldini's own Italian narrative. Ryther's Discourse (1590) was found by the review and taken by the follow-up: its title page says it was "Written in Italian by Petruccio Vbaldino ... and translated for A. Ryther".
- S-113: Bleda's Defensio fidei. His Corónica de los moros (1618) is open only as a scan whose OCR came out as Greek-script garbage, and as an upload under CC BY-NC-ND 4.0: located, not taken.
- S-114: the Kassel first printing of the Fama (1614); the Latin Confessio (1615); Huser's Basel quarto (1589-91). Paracelsus's theological writings were found by the review (Matthießen's vol. 1, 1923) and taken by the follow-up.
- S-118: Novitskii's Kratkoe opisanie o narode ostiatskom is located, not taken: HathiTrust record 008972639, two copies in full view (coo.31924028469462, njp.32101068578978), for a person with a browser. Not found: Abramov's or Sulotskii's lives of Filofei; the Pravoslavnyi blagovestnik; Butsinskii's Zaselenie Sibiri; Barsukov's books 1 and 3 of Innocent's letters and the Tvoreniia; the Tobolsk diocesan documents as a collection.
- S-120: Le Loutre's autobiography is located, not taken: first printed in Nova Francia VI no. 1 (Paris, Jan.-Feb. 1931), pp. 1-34, ed. Albert David; a 1931 imprint, it waits for 1 January 2027.
- S-122: none. The first printings of Indøvelse i Christendom (1850), Sygdommen til Døden (1849) and the Efterskrift (1846) were found by the review on tekster.kb.dk and taken by the follow-up.
- S-123: the Søndags-Bog (1827-31) and Mands Minde (1877) as their own items; a German translation of N. F. S. Grundtvig before 1932; an English one beyond the 1927 hymnal. The first printing of Kirkens Gienmæle (1825) was found by the review on tekster.kb.dk and taken by the follow-up, with Om Religions-Forfølgelse (1842) from Begtrup's vol. VIII.

## Follow-up (2026-12-04): the independent review's findings

The record is in `CFT-Wants.md`, batch 7, "Follow-up" and "Independent review". Searched and read by the follow-up:

- tekster.kb.dk: the text pages of Søren Kierkegaards Skrifter for Sygdommen til Døden (`sks-sd-txt-root`), Indøvelse i Christendom (`sks-ic-txt-root`) and the Efterskrift (`sks-ae-txt-root`), and of Grundtvigs Værker for Kirkens Gienmæle (`gv-1825_413A-txt-root`), each with the portal's CC0 statement. The portal's search found no Grundtvigs Værker text of Om Religions-Forfølgelse. The `-txr-root` pages are the edition's textual account, not the text.
- archive.org: `dietheologischen0000para` (1923, taken); `dietheologischen0000para_d4r0` is Goldammer's Register of 1995 (Franz Steiner), not a second scan of 1923; the 1901-06 Samlede Værker volumes (`srenkierkegaard06kiergoog`, `srenkierkegaard09kiergoog`, `srenkierkegaard13kiergoog`, `srenkierkegaard00dracgoog`), located, not taken (the clean first printings serve); `omreligionsforf00grungoog` (1842, Google scan, Fraktur OCR unusable), not taken; Baker's Chronicle 1660, 1665 (two scans) and 1670; `b31365152_0013` (Sudhoff Abt. 1 Bd. 13, title page 1931); `englishworksofsi0000unse` (More vol. II, lending-only, dated 1931).
- Project Runeberg: Begtrup vol. VIII (`nfsgudv/8`), which prints Om Religions-Forfølgelse (taken as an extract).
- Library of Congress: the Cherokee Phoenix runs `sn83020866` (1828-29, 21 issues digitized) and `sn83020874` (1829-34, 61 issues digitized); the full-text search of loc.gov returned no hits for "Worcester" or "removal" in either run, so the issues were chosen by date, not by search.
- HathiTrust catalogue API: Novitskii (record 008972639), full view; More vol. II by OCLC 769165944 and 1153299042, no record.
- Web search: the Spectator reviews of 24 December 1927 and 16 May 1931 on More's English Works vol. II (the archive pages themselves did not load here); the Moncton bibliography of Nova Francia for Le Loutre (no scan found).
