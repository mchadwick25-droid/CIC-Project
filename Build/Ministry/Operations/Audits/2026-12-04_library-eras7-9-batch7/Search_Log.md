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
| adl.dk (Arkiv for Dansk Litteratur) | TLS failure; tekster.kb.dk: the proxy tunnel closed |
| da.wikisource | rate-limited, not searched |
| dlib.rsl.ru, rusneb.ru | timeout |
| HathiTrust | not tried (browser check) |

## Not found, with where it was looked

- S-93: an English life of Alexis Toth before 1932; Toth's own tract in Russian or Rusyn; anything by Raphael Hawaweeny (Arabic and English); Greek parish records. archive.org (title and creator), en and ru Wikisource. The only Toth translation found (`seekthetruth`) is Soldatow's of 1994, "All rights reserved", though the upload carries a Public Domain Mark: rejected.
- S-95: the Springplace mission records as a printed text; the Moravian Periodical Accounts of 1800-1840; the Cherokee Phoenix as text (archive.org has none; Western Carolina University has English article transcriptions of vols. 1-5; the page scans are behind a browser check at Georgia Historic Newspapers).
- S-96: Gilbert Tennent, The Danger of an Unconverted Ministry (1740): archive.org title and full text, en.wikisource, not in the 1856 Sermons and Essays by the Tennents; Evans TCP refused.
- S-97: John Marrant's Journal (1790): archive.org item 00000037 has metadata only; Evans TCP refused.
- S-100: a Voetian or Cocceian treatise after 1650 in usable OCR, beyond the Voetius already held (Brakel's Redelijke Godsdienst exists only in blackletter OCR that is garbled).
- S-101: Labadie's own French works (La Réformation de l'Église par le pastorat, Le Héraut du grand Roi Jésus, the Déclaration); Dittelbach's Verval en val der Labadisten (1692); the Dutch Eukleria of 1684. archive.org and Delpher; Gallica, where Labadie's prints most likely sit, refused.
- S-102: Hundeshagen and Hagenbach on the Swiss churches after 1650; records of the Compagnie des pasteurs of Geneva; the Free Church of Vaud's own documents beyond Vinet.
- S-104: Bosco's Il giovane provveduto, the Regole of 1874-75, Lemoyne's Memorie biografiche, the Bollettino Salesiano, the English Villefranche of 1890. archive.org, it.wikisource.
- S-105: an English account of the Union or the Old Lutherans before 1932 (archive.org: "old lutherans", "church in Prussia", "Prussian union"); the first Agende of 1822.
- S-106: a separate printing of More's trial record of 1535 (the indictment is quoted in Bridgett); an edition of More's Latin letters before 1932.
- S-107: the Pontefract articles printed on their own (they are inside Dodds); Letters and Papers vol. XI.
- S-108: Donne's LXXX Sermons (1640) in usable OCR (Early English Books microfilm only).
- S-109: where the name "Jenny Geddes" first appears. None of the seventeenth-century texts read (Baillie, Gordon, Row, Guthry 1702, the Rothes relation) names her; the earliest naming seen is Skinner's history of 1788 ("a Janet Geddes"), already held; later editors (1830, 1866, 1904) use the name.
- S-110: the Trattato dell'interdetto on its own (it is in the Raccolta taken).
- S-111: Berti, Documenti intorno a Giordano Bruno (1880).
- S-112: Ubaldini's own Italian narrative; Ryther's Discourse concerning the Spanish Fleet (1590).
- S-113: Bleda's Defensio fidei. His Corónica de los moros (1618) is open only as a scan whose OCR came out as Greek-script garbage, and as an upload under CC BY-NC-ND 4.0: located, not taken.
- S-114: the Kassel first printing of the Fama (1614); the Latin Confessio (1615); Huser's Basel quarto (1589-91); Paracelsus's theological writings in any edition before 1932.
- S-118: Novitskii's Kratkoe opisanie o narode ostiatskom; Abramov's or Sulotskii's lives of Filofei; the Pravoslavnyi blagovestnik; Butsinskii's Zaselenie Sibiri; Barsukov's books 1 and 3 of Innocent's letters and the Tvoreniia; the Tobolsk diocesan documents as a collection.
- S-120: Le Loutre's autobiography.
- S-122: the first printings of Indøvelse i Christendom (1850), Sygdommen til Døden (1849) and the Efterskrift (1846) as their own items.
- S-123: the first printing of Kirkens Gienmæle (1825), the Søndags-Bog (1827-31) and Mands Minde (1877) as their own items; a German translation of N. F. S. Grundtvig before 1932; an English one beyond the 1927 hymnal.
