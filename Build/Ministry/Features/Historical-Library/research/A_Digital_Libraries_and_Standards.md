# Workstream A: digital libraries, scholarly platforms and standards

## Summary in plain words

1. No library surveyed here was found to solve the central problem: finding the passage that answers a question it does not share words with. They give us addressing, licences, provenance, links and a few good search habits. **Inferred.**
2. The closest analogue is Sefaria (a free library of Jewish texts). It offers meaning-based search, and can also return the texts that the top results commonly link to, because the most authoritative source is often worded unlike the question. **Documented.**
3. We already hold free relevance data nobody has used: 87,262 machine-readable Bible-reference tags in 36 of our 38 CCEL XML files, 71,405 of them inside footnotes. **Demonstrated.**
4. For preservation and portability, plain folders plus checksums (the BagIt convention) and one catalog file are enough. The heavier standards are worth knowing and not worth running.
5. Most of the metadata we need is already typed into our file headers. It needs collecting into one table and gap-filling, not a new cataloguing project.

**Labels.** *Demonstrated*: run or inspected by this workstream. *Documented*: reliable outside evidence; "(snippet)" means only a search-engine extract was seen, otherwise the page or the relevant part of it was opened. *Inferred*, *Proposed*, *Unresolved* as usual. All URLs were accessed 2027-01-01. Effort figures are estimates of AI working sessions plus review, not measurements.

## 0. What the earlier research now gets wrong or leaves out

`Source-Library/Research.md` and `Design.md` (14 October 2026) hold up on the main point: name the work apart from the edition, address a passage by the edition's own divisions, anchor the exact quoted words. Changes since, or limits of that pass:

| Earlier position | Now | Label |
|---|---|---|
| 479 vendored files, 674 MB | 3,338 `.txt` and 38 `.xml` files, 4.0 GB. The anchor coverage figures there describe the old, smaller set. | Demonstrated |
| DTS 1.0 released 13 February 2026 | Confirmed on the standard's own page. | Documented: https://dtsapi.org/specifications/ |
| CCEL copyright wording from search extracts | Read live: books "may be used for personal, educational, or non-profit purposes. Contact us for permission to republish CCEL works or to use them commercially." The permission letter is still needed. | Documented: https://www.ccel.org/about/copyright.html |
| HathiTrust Research Center funding ends after 2026 | Still so (snippet). Separately, HathiTrust announced a US$5 million Mellon award in August 2026 for AI discovery services over its 19 million volumes. | Documented: https://www.niso.org/niso-io/2026/08/hathitrust-awarded-5-million-grant-develop-ai-infrastructure |
| Coptic Scriptorium v6.2.0 | v6.3.0 (July 2026), over 2.38 million words. | Documented: https://blog.copticscriptorium.org/2026/07/23/summer-2026-release/ |
| Sefaria as a reference-format model | It is now also an AI-search model (section 1). | Documented |
| Research environment blocked most hosts | The network is open, but many hosts now block automated clients: Scaife and the Munich library show a bot challenge; HathiTrust and BiblIndex return 403. Plan on downloading bulk releases, not crawling sites. | Demonstrated |

Not re-tested: the finding that archive.org plain-text files carry no page boundaries, and the leaf-index remedy. It still stands as the route to page images.

## 1. The platforms

"Helps" means: does it materially help Faithways now?

### Texts and scholarly libraries

| Platform | Does exceptionally well | Borrow cheaply | What stays hard | Helps |
|---|---|---|---|---|
| **Perseus / Scaife Viewer**. Latest release seen v2026-03-27, about 2,700 works (snippet). "Beyond Translation" (2023) is the first form of Perseus 6, rolling out gradually (snippet). | Original and translation side by side, addressed by CTS URN (a permanent work.edition:passage name). Word-level tools. | Bulk TEI releases on GitHub (CC BY-SA 4.0); the URN for any work it holds. | Word alignment and linguistic annotation are hand labour. Mostly classical, not patristic. | Moderately |
| **First1KGreek / Open Greek and Latin** | Free TEI Greek of the first thousand years, CC BY-SA 4.0. | Download; cross-check our Greek OCR. | Coverage is uneven. | Yes, for Greek |
| **Patristic Text Archive** (Berlin academy) | Edited patristic texts with URNs and versioned permalinks; licence stated in each file (CC BY or BY-SA). | Bulk repository, Zenodo archive. | Small. Whether its DTS endpoint is live is **Unresolved** (it was on the roadmap). | Yes, small but clean |
| **Digital Syriac Corpus and Syriaca.org** | CC BY 4.0 TEI; one stable web address each for persons, places and works. | The Syriaca work number as our Syriac work ID. | Transcriptions are largely uncorrected. | Yes, for Syriac |
| **Coptic Scriptorium** | Many corpora with aligned translations; each document says whether annotation is automatic, checked or gold. | That three-step quality flag. | Licences differ per corpus. | Yes, for Coptic |
| **CCEL** | Proofed English Fathers in ThML with section IDs and tagged scripture references. | We already hold 38 files; mine the tags. | Republishing whole volumes needs permission. | Yes, strongly |
| **Corpus Corporum** (Zurich) | Very large Latin full-text collection. | Link out only. | Terms unread; reported non-commercial (snippet). **Unresolved.** | Little |
| **Sefaria** | See below. | See below. | Its link graph was built by staff and community over years. | As a model, strongly |

Sources: https://scaife.perseus.org/ ; https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/master/README.md ; https://sites.tufts.edu/perseusupdates/?p=1871 ; https://raw.githubusercontent.com/OpenGreekAndLatin/First1KGreek/master/license.md ; https://raw.githubusercontent.com/PatristicTextArchive/pta_data/master/README.md ; https://pta.bbaw.de/pta/project/roadmap ; https://raw.githubusercontent.com/srophe/syriac-corpus/master/README.md ; https://syriaca.org/documentation/uris.html ; https://raw.githubusercontent.com/CopticScriptorium/corpora/master/README.md

**Sefaria in detail** (all Documented):

- **Addressing.** A human citation such as "Genesis 1:3" is the key; editions are separate "Versions", each with its own licence.
- **Linker.** Finds citations in any text and links them; version 3 uses a machine-learned detector rather than patterns (https://developers.sefaria.org/docs/linker-v3.md , https://developers.sefaria.org/reference/post-find-refs.md).
- **Topic ontology.** A formal tree built on Basic Formal Ontology (a philosopher's scheme of kinds of thing), with typed links between topics and passages (https://developers.sefaria.org/docs/topic-ontology.md).
- **Meaning search.** Its docs say meaning search "can miss the most authoritative source on a topic, if that source isn't worded like the query", and offer an option that also returns texts the top results commonly link to (https://developers.sefaria.org/reference/post-knn-search.md). This is our central problem, named by another library, with a cheap partial answer.
- **Bulk data.** About 26 GB, 85,000 files, refreshed monthly, including a table of all links between texts (https://raw.githubusercontent.com/Sefaria/Sefaria-Export/master/README.md).
- **AI.** An assistant launched March 2026, built on Claude calling their own API. Evaluation uses three scorers: scripts (every cited link must resolve), a model as judge for behaviour rules, and subject experts who check the sources cited and whether the question was actually answered (https://developers.sefaria.org/docs/getting-evals-right-for-a-jewish-ai-chatbot.md).
- **Access.** A free API key is increasingly required (https://www.sefaria.org/developers).

### Buddhist corpora: the useful cross-language lesson

The MITRA project searches Pali, Sanskrit, Chinese and Tibetan literature. In its own benchmark (https://arxiv.org/abs/2601.06400 , Documented, selected sections read):

- Machine-translating everything into English and then embedding (turning text into a list of numbers that captures meaning) with a general model, BGE-M3, beat plain keyword search on that translation in all cases.
- Tuning the embedder on domain text helped consistently.
- A purpose-built model trained on the original languages did best, but building it required mining 1.74 million parallel sentence pairs.

For us (**Inferred**): an English pivot plus a strong general embedder is the affordable version; a custom model is not. These results are on Buddhist texts and do not prove anything about ours. CBETA, the main Chinese canon, is non-commercial (https://www.cbeta.org/en/copyright), so it is a method lesson only. GRETIL was not examined. DharmaNexus/BuddhaNexus find parallel passages (snippet).

### Aggregators and national libraries

| Platform | Does well; borrow | Hard or limited | Helps |
|---|---|---|---|
| **Digital Vatican Library** | Manuscript images over IIIF (a standard for serving page images). Link to it. | Site states all rights reserved, no reproduction without permission (https://digi.vatlib.it/). | Rarely |
| **Europeana** | One data model over thousands of institutions; free APIs (https://apis.europeana.eu/). Research reports its search is still mainly keyword matching over metadata (snippet, https://repository.tudelft.nl/record/uuid:eee447b8-857a-4493-8679-1eac1d86345e). | Metadata search, uneven quality. | Little |
| **DPLA** | Aggregation of US collections. Cleveland Public Library takes over the collection from July 2026 with US$3.25 million from four foundations; DPLA's director said the archive needs a home beyond their small nonprofit (https://www.infodocket.com/2026/03/10/cleveland-public-library-and-digital-public-library-dpla-formally-announce-new-partnership-to-chart-a-new-vision-for-the-national-digital-collection-four-foundations-sloan-mellon-macar/). The lesson: a library must be movable to another keeper. | Thin metadata, no deep text. | Lesson only |
| **Library of Congress** | Public JSON API; published Recommended Formats (UTF-8, XML with its schema first) that we can simply follow (https://www.loc.gov/preservation/resources/rfs/text.html). AI is being tested in a staff sandbox before use (https://blogs.loc.gov/thesignal/2026/08/ai-sandbox-series/). | Not a patristic text source. | Format guidance |
| **HathiTrust** | Huge scan collection, page-level identifiers, stable handles. | Blocks automated clients (Demonstrated); US rights limits abroad. | A person fetching particular volumes |
| **JSTOR** | Its AI tool is tied to the page being read and quotes it. "Dynamic search" (October 2026) runs several searches on related terms and ranks what they find (https://support.jstor.org/hc/en-us/articles/30315886380695). Borrow that: it is query expansion, cheap for us. | Paywalled; modern scholarship, not our sources. | The technique |

### Discovery indexes and reference databases

| Resource | What it is; licence | Use to us |
|---|---|---|
| **Wikidata** | CC0 (https://wikidata.org/wiki/Wikidata:Licensing). Has properties for Clavis Patrum Graecorum (P7988), Latinorum (P7980), Clavis Clavium (P7908), Bibliotheca Hagiographica Latina (P7924) and Graeca (P7987), Syriaca work (P7034), Pleiades (P1584), VIAF (P214). **Demonstrated** by query. How completely patristic works are filled in is **Unresolved**. | The free crosswalk between every other ID. High. |
| **VIAF** | Merged library name authorities; ODC attribution licence; bulk files not updated since August 2024 (https://viaf.org/en/viaf/data). | Store the number; get it via Wikidata. |
| **Clavis Clavium** | Brepols, open access to read; six "keys" listing works by number (CPG, CPL and four more) (https://about.brepolis.net/clavis-clavium). No bulk download or data licence stated. Site paused on the day checked. | Look up numbers by hand. High for work IDs. |
| **Pinakes** (Greek manuscripts) | Site unavailable on the day checked. Wikidata carries its author and work IDs. | Low until manuscripts matter. |
| **Trismegistos** | Ancient-world text and place IDs; open services CC BY-SA 4.0 (https://www.trismegistos.org/dataservices/). | Low (papyri and inscriptions). |
| **Pleiades** | Ancient places, CC BY, quarterly bulk releases (https://pleiades.stoa.org/downloads). | Worth adopting when we tag places. |
| **PeriodO** | Public-domain list of period definitions, each attributed to a scholar (https://perio.do/en/). | Useful for the Tree's eras; low priority. |
| **BiblIndex** | Index of patristic quotations of scripture. Blocks automated access; a 2026 paper states its data are not freely redistributable (https://arxiv.org/pdf/2607.24542). | Consult; do not ingest. |
| **OpenAlex, Crossref, Semantic Scholar** | Free indexes of modern scholarship. OpenAlex gives US$1 of API use a day free (https://help.openalex.org/access/pricing.md); Crossref's REST API and Semantic Scholar's API and datasets are public (https://www.crossref.org/documentation/retrieve-metadata/rest-api/ , https://www.semanticscholar.org/product/api). | For verification work: finding scholarship about a claim. Not for finding primary sources. |

## 2. Standards

| Standard | What it is | Verdict for us |
|---|---|---|
| **TEI** | XML vocabulary for scholarly texts. | Read it (bulk sources use it). Do not convert our OCR into it. |
| **CTS URN** | Permanent names for work and passage. | Record as an external ID where one exists. The old CTS web service is being retired; the names live on (earlier research). |
| **DTS 1.0** | Web API for collections, navigation and passage retrieval, published February 2026. | Keep our addresses able to feed it. Build a server only if someone asks to use it. |
| **W3C Web Annotation** (https://www.w3.org/TR/annotation-model/) | Includes the quote selector: exact words plus a little before and after. | Adopt. It lets a citation survive re-chunking and small corrections. |
| **IIIF Presentation 3.0** (https://iiif.io/api/presentation/3.0/) | Standard manifests for page images. | Embed archive.org's; host none. |
| **Dublin Core terms** (https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) | Plain field names: title, creator, rights, source and so on. | Use its names in the catalog. |
| **IFLA LRM / FRBR** (https://repository.ifla.org/handle/20.500.14598/40) | Work, expression, manifestation, item. | Use three levels only: work, edition (our file), passage. |
| **CIDOC CRM** (https://cidoc-crm.org/versions-of-the-cidoc-crm) | Detailed museum ontology of events and actors. | Skip. |
| **PROV-O** (https://www.w3.org/TR/prov-o/) | Model of who derived what from what. | Borrow the idea (each derived file names its input and tool), not the RDF. |
| **Linked open data** | Web addresses as IDs, published as triples. | Store others' IDs. Publishing our own can wait. |
| **DOI / ARK** | Persistent identifiers. ARKs are free to create (https://arks.org/about/); DOIs need a paying member, or free deposit through Zenodo (earlier research). | Mint nothing now. |
| **BagIt** (RFC 8493, https://datatracker.ietf.org/doc/html/rfc8493) | A folder of files plus a checksum list. | Adopt for exports. |
| **OCFL 1.1** (https://ocfl.io/1.1/spec/) | Versioned storage layout for repositories. | Skip; files are never edited in place and git plus new filenames already version them. |
| **RO-Crate** (https://www.researchobject.org/ro-crate/specification.html) | Research package with JSON-LD description. | Optional later, if depositing with a research archive. |
| **Data Package v2** (Frictionless, https://datapackage.org/) | A small JSON file describing tables. | Optional; one file, cheap, describes the catalog. |

## 3. Practices to adopt, ranked

| # | Practice | Effort | Payoff | Label |
|---|---|---|---|---|
| 1 | **One catalog file for the whole collection** (one JSON line per file), generated from headers, with a checksum and a controlled rights class; gaps listed, not guessed. Never writes into `cic/texts/`. | 1 day, then 1-2 days of gap review | Every source independently discoverable; portable; basis for all else | Proposed |
| 2 | **Two layers of address.** A stable citation address (edition, the edition's own section, paragraph, quote selector) and separate throw-away search chunks that point back by character offsets. Re-chunking never breaks a citation. | 1-2 days for XML; plain-text segmentation is longer and uneven | Lets search change freely | Proposed, extends `Design.md` |
| 3 | **Mine the scripture tags and footnotes** into a verse-to-passage table. A question that reaches a verse (fasting, Matthew 6) can then reach passages that discuss it in other words. Also a source of test cases. Tags mostly reflect 19th-century editors' judgement, so they are a route, not a verdict. | Hours to extract; 1 day to test | Potentially large for exactly the "never mentions fasting" case | Table size Demonstrated; benefit Unresolved |
| 4 | **Several routes, then expand.** Run a few reworded queries (JSTOR), then follow links from the best hits (Sefaria): same verse, same work section, works that cite it. | 1-2 days to prototype | Directly targets contextual relevance | Proposed |
| 5 | **Judge "did it answer?" with people in the loop**, plus a script that checks every cited address resolves. Do not count only previously cited passages as correct. | 2-3 days to set up; ongoing reading | Without this no search change can be trusted | Proposed, after Sefaria |
| 6 | **Work IDs with external numbers**, filled from Wikidata, then checked against Clavis Clavium or Syriaca; unverified stays empty. | 2-4 days for the Fathers; open-ended for the rest | Joins translations to originals; joins us to every other project | Proposed |
| 7 | **BagIt export** with SHA-256 manifest, catalog and licence notes, and a script that verifies it. Test by restoring on a clean machine. | Hours | Vendor independence, provably | Proposed |
| 8 | **Honest status on every passage**: text quality (raw OCR, corrected, proofed markup), age of translation, licence, source link. | Hours once the catalog exists | Scholar trust | Proposed (already in `Design.md`) |

## 4. What not to adopt, and why

- **A hand-built topic ontology as the way in.** Sefaria's took sustained staff and community work, and anything untagged becomes invisible. Topics may add a route; they must never be the only one.
- **CIDOC CRM, BFO, a triple store.** Modelling cost with no retrieval gain shown for our problem.
- **Converting 3,000 OCR files to TEI.** Large, error-prone, and it alters the record of what we downloaded.
- **Running DTS, CTS or IIIF servers now.** No user has asked; the data model can feed them later.
- **DOI membership, minting identifiers, OCFL.** Cost or upkeep for no present benefit.
- **Dependence on a hosted search or research service**, or crawling sites that have put up bot defences.
- **Non-commercial or unclear-licence corpora inside the Library** (CBETA, Corpus Corporum, BiblIndex data). Link to them.
- **AI summaries standing in for the source.** JSTOR's tool sits beside the text; ours should too.

## 5. Recommended identifiers and metadata core (Proposed)

### Identifiers

| Level | Our identifier | External identifiers (when verified) |
|---|---|---|
| Person | existing author slug | Wikidata Q-number (primary), VIAF |
| Work | `w:<slug or number>`, opaque, never reused, kept in `corpus-map/WORKS.yaml` | CPG, CPL, BHL, BHG, CAVT, CANT, Clavis Clavium, Syriaca work, CTS URN, Wikidata |
| Edition | the vendored filename without extension (immutable; a replacement gets a new name and a `replaces` field), plus SHA-256 | Internet Archive item, CCEL book ID |
| Passage (cited) | `cic:<file>#<section-path>/p<n>` as in `Design.md`, plus quote selector (exact, prefix, suffix) | scripture OSIS codes, archive.org leaf |
| Search chunk (disposable) | edition SHA-256 plus start and end character offsets | none; never shown or stored as a citation |

Where a plain-text file has no usable headings, the passage address is the edition plus the quote selector, labelled "section not pinpointed".

### Metadata core

The headers already carry much of this. Of the `.txt` files: 3,246 have `Title:`, 3,248 `Rights:`, 3,246 `Source:`, but only 2,279 `Language:`; 3,113 name archive.org as source. **Demonstrated** (line match over `*.txt`).

| Field | Status |
|---|---|
| `edition_id`, `sha256`, `bytes`, `format` | computed |
| `title`, `creator`, `publisher`, `issued` (print date) | in headers |
| `language` (ISO 639-3, a list) | about a third missing or free prose; needs a pass |
| `rights_class` (public-domain, cc-by, cc-by-sa, owner-free, **unknown**) and `rights_statement` | statement in headers; class derived |
| `source_url`, `retrieved` | in `Source:` line as prose; parse |
| `text_quality` (raw-ocr, corrected-ocr, keyed, proofed-markup) | from provenance note |
| `translation_of`, `translator`, `completeness` (whole, part, fragment) | add where known |
| `work_ids`, `date_composed` (range), `place` (Pleiades) | add gradually; absence must not hide a file |
| `provenance_note`, `content_note`, `replaces` | in headers, copied verbatim |

A rough first look at rights (a pattern match over the first 1,500 characters of each `.txt`): 3,167 say public domain, 38 CC BY-SA, 4 CC BY, **129 say neither or have no rights line**. Those 129 need a person's eye before any export or display. **Demonstrated** as a heuristic count, not a rights finding.

## 6. Open bulk sources that could directly help

| Source | Content | Licence | Caveat |
|---|---|---|---|
| Our own CCEL XML | 87,262 scripture tags (27,108 distinct reference strings) | our files; CCEL terms above | Demonstrated |
| [Perseus canonical-greekLit](https://github.com/PerseusDL/canonical-greekLit) and [latinLit](https://github.com/PerseusDL/canonical-latinLit) | originals with some English, aligned by section | CC BY-SA 4.0 | changes must be offered back |
| [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek) | Greek TEI | CC BY-SA 4.0 | mostly Greek only |
| [Patristic Text Archive](https://github.com/PatristicTextArchive/pta_data) | patristic TEI | CC BY or BY-SA per file | read each header |
| [OGL csel-dev](https://github.com/OpenGreekAndLatin/csel-dev) and [patrologia_latina-dev](https://github.com/OpenGreekAndLatin/patrologia_latina-dev) | machine-corrected Latin Fathers from scans | **Unresolved**: no licence file at the path tried | OCR-grade |
| [Digital Syriac Corpus](https://github.com/srophe/syriac-corpus) | Syriac TEI | CC BY 4.0 | largely uncorrected |
| [Coptic Scriptorium](https://github.com/CopticScriptorium/corpora) | Coptic with translations | per corpus, mostly CC BY | check each |
| [STEPBible data](https://raw.githubusercontent.com/STEPBible/STEPBible-Data/master/README.md) | tagged Hebrew and Greek Bible, lexicons | CC BY 4.0 | bridges verse numbering and words |
| [OpenBible cross-references](https://www.openbible.info/labs/cross-references/) | about 340,000 verse-to-verse links | CC BY | mostly from the public-domain Treasury of Scripture Knowledge |
| [SermonIndex parallel Bible](https://huggingface.co/datasets/sermonindex/bible-parallel-english) | English versions, Vulgate, Peshitta NT by verse | card says CC BY 4.0 | includes recent translations; check each version's own rights |
| [andcross open library](https://raw.githubusercontent.com/andcross-studio/open-library/master/README.md) | Christian texts, some English matched to Greek, Latin, Syriac by section | own work CC0; sources PD, CC BY, BY-SA | found by search, README read only; quality unverified |
| [Latin and Greek reuse test set](https://arxiv.org/pdf/2607.24542) (de la Selle) | expert-checked biblical reuse | code MIT; only the Augustine *Contra Faustum* data deposited | most source data not shareable |
| [PatriLaSE](https://huggingface.co/TdelaSelle/PatriLaSE) | Latin sentence-embedding model | CC BY 4.0 | tuned for reuse detection, not for answering questions |

**A warning from the nearest patristic retrieval test.** On references to the Fathers in Heinrich Bullinger's letters, keyword search found 94% of explicit citations in the top 20, but the best single dense (meaning-based) model found only 16% of implicit ones; combining both reached 22%, and a second-pass "reranker" that reads each candidate against the query reached 26% (https://arxiv.org/pdf/2611.25247 , abstract). That is reference detection, not question answering, but it says: keep keyword search, combine methods, and do not expect off-the-shelf embeddings to find allusions.

## Open questions

1. How many of our works have a CPG or CPL number already in Wikidata? **Unresolved**; a one-query check once a work list exists.
2. Do the scripture tags improve "did it answer?" scores? **Unresolved**; test before relying on them.
3. Licences for OGL's Latin repositories and Corpus Corporum: **Unresolved**.
4. CCEL permission for whole volumes: needs a person to write.
