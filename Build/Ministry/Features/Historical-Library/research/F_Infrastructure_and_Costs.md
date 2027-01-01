# Historical Library: infrastructure, costs and migration

Workstream F. All prices accessed 2027-01-01, US East where a region applies. The numbers come from `Sandbox/historical-library/cost_model.py` (run `python3 cost_model.py`; it prints every table and the source page for every price).

Labels on claims: **Demonstrated** (run or inspected here), **Documented** (read on an official page; source listed), **Inferred** (reasoned from the first two), **Proposed** (a recommendation), **Unresolved** (not established).

## 1. The answer in plain words

1. Holding the whole collection in a searchable form does not have to cost much. Storing the original texts costs about 10 cents a month. Turning every passage into a "vector" (a list of numbers that lets a computer match by meaning) is a one-time cost of about $14 to $220, depending on the model. (Inferred from Documented prices and Demonstrated sizes.)
2. The money goes on the search service that has to stay awake, not on the data. The same collection costs from under $2 a month to $350 a month depending on which service holds it. (Inferred.)
3. **Proposed preferred setup:** keep the originals and the prepared passages as ordinary files in object storage (cheap file storage such as Amazon S3 or Cloudflare R2). Build one search file from them with SQLite (a free database that lives in a single file) holding word search, vectors, source details and relationships. Host it on a small separate Render server when an application needs it: about **$33 a month**, **$34 to $46** with query assistance at 1,000 to 10,000 questions a month.
4. **Cheapest credible hosted setup:** Amazon S3 Vectors, which now does word search and meaning search together: about **$2 to $15 a month** in the same range. It is cheaper and needs no server, but it is less capable for scholarly checking (section 7).
5. **Building and testing need no monthly hosting at all.** The search file can be built and queried on one computer.
6. **Yes, the collection should leave GitHub**, but as a planned move, not an urgent one, and without deleting history until Mark decides (section 10).
7. **Nothing here has measured which option finds better answers.** Cost and fit can be compared from price pages; relevance cannot. The choice of embedding model and reranker should wait for the evaluation.

## 2. How big the problem is

**Demonstrated** (measured on `cic/texts`):

| Measure | Value |
|---|---|
| Files | 3,382 |
| Size | 4.23 billion bytes (4.0 GB on disk) |
| Characters / words | 4.00 billion / 607 million |
| Largest file | 18.7 MB |
| Characters outside plain English letters | Greek about 2.5%, Cyrillic 1.6%, other accented Latin 0.7%; small amounts of Arabic, Syriac, Ethiopic, Hebrew |
| Passages (200-word windows, stepping 170 words) | about 3.6 million (340,000 measured on a 400 MB sample, scaled) |
| Characters per token | 3.50 with the bge-m3 tokenizer, 2.52 with the Qwen3 tokenizer (1,500 random samples) |

A "token" is the unit a model charges by. With the overlap between passages, embedding the collection means **1.35 billion tokens** (base case) or **1.86 billion** (high case, for a tokenizer like Qwen3's). The brief expected 4 to 8 million passages; at 150 to 250 words the measured figure is nearer 3 to 4.5 million. Shorter passages would push it toward 8 million and raise vector storage in proportion.

Commercial models use their own tokenizers, which were not measured (**Unresolved**); the base and high cases are meant to bracket them.

### Vector storage

"Dimensions" is the length of each list. `float32` is full precision, `int8` a quarter of the size, `binary` one thirty-second.

| Dimensions | Number type | 1x | 2x | 5x |
|---|---|---|---|---|
| 256 | float32 / int8 / binary | 3.7 / 0.9 / 0.1 GB | 7.4 / 1.8 / 0.2 | 18.4 / 4.6 / 0.6 |
| 512 | float32 / int8 / binary | 7.4 / 1.8 / 0.2 GB | 14.7 / 3.7 / 0.5 | 36.8 / 9.2 / 1.2 |
| 1024 | float32 / int8 / binary | 14.7 / 3.7 / 0.5 GB | 29.4 / 7.4 / 0.9 | 73.5 / 18.4 / 2.3 |

This is the crux. A database that must keep full-precision 1024-number vectors and their index in memory needs a large, expensive machine. One that searches binary vectors first and then re-checks the best few hundred with finer numbers needs almost nothing. **Demonstrated:** comparing one query against 3.5 million 1024-bit vectors, with no index at all, took 0.26 seconds on one processor core (random data, shared machine; this measures speed, not quality).

**Demonstrated:** SQLite's built-in word search (FTS5) on a 400 MB sample produced a file 2.0 times the size of the source text, including its own copy of the overlapping passages, built in 35 seconds. Scaled, about 8.5 GB. Most queries took 2 to 25 milliseconds; a query full of common words ("what", "the", "if") took 170 milliseconds, which would be 1 to 2 seconds at full size. Removing those words from queries is the standard remedy and should be built in.

## 3. Which jobs one component can do

| Job | What it means here | Can combine with |
|---|---|---|
| Preservation | The original files, unchanged, with fingerprints (hashes) proving it | Backup. Nothing else: it must not depend on any search product |
| Metadata | Edition, author, date, language, tradition, rights, file and line | Full-text, vectors, relationships |
| Full-text search | Exact words and phrases | Metadata, vectors, relationships |
| Vector search | Matching by meaning | Same store as full-text |
| Relationships | Work-to-author, quotation, reply-to, records | An ordinary table in the same store. No graph database is justified at this size |
| Query processing | Restating a visitor's question into several searches | Application code plus a small model |
| Reranking | A second, slower model re-orders the top 50 to 100 | Separate model call; some managed services include it |
| Inference | Running the models | Bought per call, or on your own machine |
| API | The one doorway applications use | Same small server as the search file |
| Backup | Second copies, restore | Object storage |

**Proposed:** one component (the SQLite file) carries metadata, full-text, vectors and relationships. Preservation stays separate, in files. Models stay behind the API, so they can be swapped without touching the store.

## 4. Options evaluated

Monthly cost of holding and searching the whole collection (1x), before reranking or query assistance:

| Option | 1k queries | 10k | 100k | Fit and limits |
|---|---|---|---|---|
| Amazon S3 Vectors, hybrid | $1.39 | $1.68 | $4.65 | Word and meaning search in one index. float32 only. Language-aware analysis for 10 modern languages, none of Latin or Greek; other text is matched word for word. Word search there is new |
| turbopuffer | $16.00 | $16.00 | $16.00 | Managed word and vector search; $16 is the plan minimum. A small vendor outside the current stack |
| Cloudflare AI Search | $9.07 | $15.82 | $83.32 | Plus about **$1,012 one-time** to ingest at $0.75 per million tokens. Text files over 10 MiB must be split |
| Bedrock Managed Knowledge Base | $21.90 | $30.90 | $121 | $5 per GB of source per month, $1 per 1,000 searches, embedding and reranking included (section 8) |
| SQLite on its own Render server | $32.58 | $32.58 | $32.58 | $25 server (2 GB memory) plus a 30 GB disk. Predictable. We maintain the code |
| Own virtual server (Hetzner) | $35.14 | $35.14 | $35.14 | 8 GB. We also maintain the operating system. Euro price converted at an assumed 1.15 |
| Cloudflare Vectorize + D1 | $45.81 | $45.90 | $46.82 | D1 databases are capped at 10 GB each, so 2x forces splitting. Vectorize: float32, at most 20 million vectors an index, so 5x nearly fills it |
| AWS RDS Postgres + pgvector | $50.90 | $50.90 | $50.90 | 4 GB machine; only with compressed (binary) indexing, untested at this size |
| OpenSearch Service, one node | $58.17 | $58.17 | $58.17 | 4 GB, one copy, no failover |
| Render Postgres + pgvector, binary index | $62.50 | $62.50 | $62.50 | One familiar vendor. Built-in word ranking is weak (below) |
| Render Postgres, half-precision index | $168 | $168 | $168 | The straightforward way, without compression |
| OpenSearch Serverless, next generation | $40 | $176 | $176 | Worst case; see below |
| OpenSearch Serverless, classic | $351 | $351 | $351 | Two-unit minimum. Over budget |

Other managed databases, monthly floor at a workable size: Neon $86 (4 GB always on), Supabase $127 (8 GB), Aurora Serverless $178 (4 GB always on), Weaviate Cloud $45 minimum.

Notes on particular options:

- **Postgres word search.** Documented: its ranking functions "do not use any global information", and ranking "requires consulting the tsvector of each matching document". In plain words, it does not give rare words more weight, as the usual method (called BM25) does, and it slows down on common words. Extensions that add BM25 were not checked on Render.
- **OpenSearch Serverless** can now scale to zero (next generation only), after 10 idle minutes, with a 10 to 30 second wake-up on the first request. A visitor in conversation would feel that. Each lone query also keeps it awake for 10 minutes. The table assumes one compute unit while awake (**Unresolved**); at 0.5 units it is $20 / $88, at 2 units $80 / $351.
- **Typesense and Meilisearch** are search servers. Typesense documents keeping its index in memory at 2 to 3 times the searchable text, so roughly 8 to 12 GB before vectors. Meilisearch Cloud starts near $20 with 1 GB of memory, far too small; the larger sizes' prices were not read (**Unresolved**).
- **Qdrant** publishes a formula, not prices (**Unresolved**). Its free tier (1 GB memory, 4 GB disk) is too small. Self-hosted, it is a good vector engine on the same virtual server, but word search would still need setting up.
- **LanceDB** is a free library that searches files on local disk or object storage, with word and vector search. It is the natural second candidate if SQLite outgrows itself. Not tested here.
- **Tantivy and Lucene** are the word-search libraries inside larger products. Using one directly gives better language handling than SQLite at the price of more code.
- **sqlite-vec** (vector search inside SQLite) calls itself pre-version-1 and warns of breaking changes. A few lines of our own code over binary and int8 files can do the same job.
- **Backblaze B2** is the cheapest second copy ($6.95 per TB-month, downloads free up to three times what is stored).

## 5. Models and query-time costs

### One-time embedding (also the price of every re-embedding)

| Model | 1x | 1x, high token case | 5x |
|---|---|---|---|
| Amazon Titan v2, batch | $13.50 | $18.60 | $68 |
| bge-m3 via DeepInfra | $13.50 | $18.60 | $68 |
| bge-m3 or Qwen3-0.6B on Cloudflare | $16.20 | $22 | $81 |
| Voyage 4 lite; OpenAI small; Titan v2 on demand | $27 | $37 | $135 |
| Voyage 4 | $81 | $112 | $405 |
| Gemini Embedding 001, batch | $101 | $140 | $506 |
| Cohere multilingual v3 (Bedrock) | $135 | $186 | $675 |
| Cohere Embed v4 (Bedrock); Voyage 4 large | $162 | $223 | $810 |
| OpenAI large | $176 | $242 | $878 |
| Open model on a rented GPU | about $14 to $170 | | |

The rented-GPU range assumes 2,000 to 20,000 tokens a second; that speed was not measured (**Unresolved**). Free allowances (Voyage offers 200 million tokens on newer models) are ignored. Cohere's own price page showed no figures; Bedrock's are used. Together AI's embedding prices were not found (**Unresolved**).

Two things matter more than price:

- **The same model must embed each question.** A closed model ties every query to that vendor for as long as the vectors are used. An open model (bge-m3, Qwen3) can be bought from several sellers or run yourself.
- **Latin, Greek, Syriac, Russian and damaged scan text** are the hard cases, and no price page says which model handles them. This is an evaluation question.

The repository's current rule is that model spend goes through AWS Bedrock, and that no build work makes a model call without Mark's approval of a named test with a cap. Every figure in this section is therefore a request for approval, not a plan already authorized.

### Per month, on top of hosting

| Add-on | 1k | 10k | 100k |
|---|---|---|---|
| Interpret the question, Claude Haiku 5.5 | $0.30 | $3 | $30 |
| The same on Haiku 4.5 | $3 | $30 | $300 |
| Rerank, Cloudflare bge-reranker-base | $0.04 | $0.45 | $4.50 |
| Rerank, Voyage rerank-3-lite | $0.30 | $3 | $30 |
| Rerank, Amazon Rerank | $1 | $10 | $100 |
| Rerank, Cohere 3.5 on Bedrock | $2 | $20 | $200 |
| Haiku 5.5 reads 30 passages and judges which answer | $1.50 | $15 | $150 |
| Interpret the question, Sonnet 5.6 (mid-priced) | $6 | $60 | $600 |
| Sonnet 5.6 reads 30 passages | $30 | $300 | $3,000 |

**Correction after the experiments (Demonstrated).** The cheapest model read passages about as well as the mid-priced one, but restated questions clearly worse: 73% against 93% on practice questions when it did both. So the working budget is the mid-priced model to restate and the cheap one to read. On the SQLite server that is about **$40 a month at 1,000 questions and $108 at 10,000**, against $34 and $51 with the cheap model for both, and $69 and $393 with the mid-priced model for both. On S3 Vectors, take about $31 off each. The tier table below assumes the cheap model throughout.

Assumptions: 1,500 tokens in and 300 out to interpret; 12,000 in and 600 out to judge; 50 passages of about 300 tokens to rerank. Writing the visitor's answer is existing conversation spend and is not counted.

The judging step is the one aimed most directly at the central problem (a passage that is on topic but does not answer). At up to 10,000 questions it costs $15 or less, so cost is no reason to leave it untested.

## 6. Tiers: one-time and recurring

| Tier (monthly) | What fits | One-time | Recurring |
|---|---|---|---|
| **$0 (build and test)** | SQLite file built and queried locally; originals copied to object storage | $0 words only; $14 to $220 to add vectors | Under $1 |
| **$10 to $25** (or less) | S3 Vectors hybrid with interpretation and rerank up to 10k ($2 to $15); turbopuffer ($16); Managed Knowledge Base at very low traffic ($22) | $14 to $220 embedding plus about $4 upload; none for Managed KB | $2 to $22 |
| **$25 to $50** | SQLite on Render with interpretation and rerank up to 10k; Managed KB up to 10k ($34) | $14 to $220 | $33 to $46 |
| **$50 to $100** | SQLite on Render at 100k with a cheap reranker (about $67); Postgres binary index; RDS medium | $14 to $220; 1 to 3 weeks of added build work for Postgres (judgment) | $51 to $93 |
| **$100 to $250** | Managed KB at 100k ($151); SQLite at 100k with Amazon Rerank ($163); half-precision Postgres; OpenSearch Serverless kept busy | As above | $150 to $190 |
| **Beyond $250** | OpenSearch Serverless classic; Postgres in memory at 2x to 5x ($365 to $788); LLM judging on every query at 100k with premium rerank | As above | $350 and up |

The whole studio runs on about $400 a month. **Proposed:** a ceiling of $50 for the Library, and no monthly bill until an application actually uses it.

### Growth (hosting only, 10k queries)

| Option | 1x | 2x | 5x |
|---|---|---|---|
| S3 Vectors | $1.68 | $3.33 | $7.75 |
| turbopuffer | $16 | $16 | $35 |
| SQLite on Render | $33 | $40 | $123 |
| Managed Knowledge Base | $31 | $52 | $114 |
| Vectorize + D1 | $46 | $91 | $226 |
| Render Postgres, binary | $63 | $115 | $198 |
| Render Postgres, half-precision | $168 | $365 | $788 |

At 5x the SQLite route needs the bigger $85 server, and a vector index in place of the simple full scan (which would take about 1.3 seconds at that size, by extrapolation).

### Should only part of the collection be embedded?

| Share embedded | One-time (Cohere v4) | S3 Vectors monthly | float32 vectors |
|---|---|---|---|
| 10% | $16 | $0.29 | 1.5 GB |
| 25% | $41 | $0.52 | 3.7 GB |
| 100% | $162 | $1.68 | 14.7 GB |

**Proposed:** make every passage searchable by words on day one; embed in priority order only so that quality can be checked on a sample before paying for the rest; then embed everything. On a low-cost store, partial embedding saves little and creates a hidden two-class collection in which unprioritized material is harder to find by meaning, which is exactly what the commission wants to avoid. Partial embedding saves real money only on memory-hungry databases or costly models.

## 7. Recommendation

### Preferred initial setup (Proposed)

- **Originals:** unchanged files in S3 or R2, with a manifest of fingerprints kept in git.
- **Prepared passages:** plain files (one line per passage: stable identifier, file, line range, text, language). These, not any database, are the Library's working asset.
- **Vectors:** saved as plain files next to the passages, with the model name and version. Never stored only inside a service.
- **Search:** one SQLite file built from the above. FTS5 for words, binary vectors for a fast first pass, int8 for re-checking, ordinary tables for source details and relationships.
- **Hosting:** none while building. Then a separate Render service (not the production conversation engine, so a Library fault cannot reach a conversation).
- **Models:** behind the API, one setting each. Chosen by evaluation.

Why this over the cheaper S3 Vectors:

1. A historian needs exact phrase search, "show me every occurrence" and a truthful "nothing found". SQLite does all three. S3 Vectors returns a ranked top list; phrase search was not found in its documentation.
2. The ranking can be inspected and adjusted. S3 Vectors combines the two result lists by a fixed method.
3. The whole index can be copied to a researcher's laptop, rebuilt anywhere and handed to a successor.
4. The price is flat. A traffic spike cannot raise it, apart from model calls.

What counts against it: we own the code; one server can be down during a deploy; SQLite's handling of word forms in Latin, Greek and other inflected languages is minimal (so is S3 Vectors'). If maintenance time is the scarcer thing, S3 Vectors is the sensible choice instead, and the file formats above make switching cheap.

### Cheapest credible (Proposed)

S3 Vectors hybrid over the same passage and vector files: $2 to $15 a month up to 10,000 queries.

### Triggers for changing

| Signal | Move to |
|---|---|
| Upkeep exceeds 2 hours a month | S3 Vectors or a managed service |
| Typical search takes over 1 second after removing common words | LanceDB or Tantivy on the same server; or turbopuffer |
| Collection passes about 2x | Add a vector index; bigger server |
| Many people editing source details or relationships live | Postgres for those tables only; search stays a built file |
| Traffic steady above 100k a month or an uptime promise is made | Two servers behind a balancer, or a managed service |
| Evaluation shows a managed service finds clearly better evidence | Use it, keeping our passage files as the source of truth |

## 8. The case for Bedrock, judged fairly

**For.** Bedrock is already the project's model provider, with one bill and one set of credentials. The Managed Knowledge Base (Documented) includes parsing, an embedding model, combined word-and-meaning search and a reranker for $5 per GB of source a month plus $1 per 1,000 searches, with no charge to ingest. At $22 to $34 a month it is inside budget, needs almost no upkeep, and can be stood up in a day. It is the best honest baseline to test our own build against.

**Against.**

- The included embedding model is unnamed and its vectors stay inside the service. Choosing your own model loses the included reranker.
- Chunking is fixed-size or none, and cannot be changed after a source is connected; nor can the embedding choice. Passage boundaries that respect chapters, and line-accurate citation, would need us to pre-cut the text into millions of small files. Whether the service handles that many well is **Unresolved**.
- No exact phrase or exhaustive search was found in what was read.
- Price grows with raw size: $52 at 2x, $114 at 5x, for data that is cheap to store.
- ThML XML was not among the accepted file types listed; those 38 files would need converting.
- Quality on Latin, Greek and Syriac is unknown.

**The customer-managed Knowledge Base** (you pick the vector store) is less attractive: over S3 Vectors its documentation describes meaning search only, and over OpenSearch Serverless you inherit that service's cost pattern.

Bedrock's models are a separate and stronger case than its knowledge base: Titan v2 is among the cheapest embedders, Cohere multilingual is a serious candidate, and Haiku 5.5 on Bedrock lists at $0.10 / $0.50 per million tokens.

## 9. Switching, backups, upkeep and traps

### Switching provider

| Change | Cost | Time (judgment) |
|---|---|---|
| New search store, same vectors | $0 to $36 in upload fees | 1 to 5 days of work |
| New embedding model | $14 to $220, plus re-running the evaluation | Days; the evaluation is the real cost |
| New reranker or language model | Evaluation only | Hours to days |
| Leaving Managed Knowledge Base | Full re-embedding, since vectors do not come out | Days |

A portable export is then simply the manifest, the passage files, the vector files and the relationship tables. Any store above can be loaded from those four things.

### Backups and restore

| Copy | Monthly |
|---|---|
| Originals, S3 Standard with versioning and Object Lock (blocks deletion for a set period) | $0.10 |
| Second copy, Backblaze B2 or S3 Deep Archive (restores take hours) | under $0.05 |
| float32 vectors, S3 Standard | $0.34 |

- Originals: two providers, plus one offline copy on a drive.
- Search file: do not treat as precious. It is rebuilt from passages and vectors; **Proposed** target, under 2 hours (not timed at full size).
- Restore drill: twice a year, rebuild from the second copy and compare fingerprints.
- Render Postgres, if used, keeps point-in-time recovery for 3 days on the free workspace plan and 7 on paid; logical exports are kept 7 days (Documented).

### Maintenance hours per month (judgment, not measured)

Managed Knowledge Base 0.5 to 1; S3 Vectors 1 to 2; SQLite on Render 1 to 3; managed Postgres 2 to 3; OpenSearch 2 to 4; own virtual server 3 to 6. Building the passage pipeline is the same work on every option and is the larger effort.

### Traps

- **Minimum charges:** OpenSearch Serverless classic (about $350), Weaviate ($45), turbopuffer ($16).
- **Idle clusters:** any provisioned database bills all month. Next-generation OpenSearch bills any minimum capacity you set, even with no collections.
- **Transfer fees:** R2 charges none; Render charges $0.15 per GB beyond the plan allowance. Passage results are small (about 7 GB at 100k queries, estimated). AWS internet transfer rates were not read (**Unresolved**).
- **Price changes:** R2 storage rises from $0.015 to $0.0185 per GB-month from today for new subscriptions (existing ones on 15 March 2027). Press and third-party reports say Hetzner raised prices twice in 2026, sharply on some lines; only its current list page was read.
- **Lock-in:** closed embedding models and managed stores that will not export vectors.
- **Long prompts:** Haiku 5.5 costs five times more for prompts over 100,000 tokens.
- **Full re-uploads:** rebuilding a managed index from scratch repeats ingestion fees (Cloudflare AI Search: about $1,000 each time).

## 10. Should the collection leave GitHub?

**Yes.** Findings:

- **Demonstrated:** the repository's packed history is 3.09 GiB; the texts are 4.0 GB checked out. A full clone needs about 3 GB of download and 7 GB of disk.
- **Documented:** GitHub recommends repositories "ideally less than 1 GB, and less than 5 GB is strongly recommended", lists an on-disk limit of 10 GB, limits a single push to 2 GB, and lists 3,000 entries as the directory width limit. `cic/texts` holds **3,382** entries in one folder, already past that.
- **Demonstrated** (repository files): the automated checks already work around the size, with partial checkouts and a texts cache whose own comment says checkout took 3 to 10 minutes or more.
- At 2x the history would likely exceed 5 GB; at 5x the collection could not live there at all (Inferred).
- No single file is a problem (largest 18.7 MB; GitHub blocks at 100 MB).

**Who reads `cic/texts` today** (root `README.md`, `engine/Dockerfile`, workflows): the Render build copies the whole folder to compile, then keeps only cited editions; the engine's checking gates read it at build time, never while serving a conversation; the corpus tools in `cic/engine/`; and several GitHub workflows. Each needs a "fetch the texts by fingerprint" step before the files can move.

**Not Git LFS** (GitHub's add-on for large files): the free plan includes 10 GiB of storage and 10 GiB of download a month, which a few builds of a 4 GB collection would use up.

**Proposed sequence.** Copy to object storage now and verify fingerprints (safe, reversible, costs cents). Later, change readers to fetch from there and stop adding large texts to git. Removing the texts from the current files does not shrink history; only rewriting history or starting a fresh repository does, and both break references to past commits. **That decision is Mark's.**

## 11. Migration: what can start now and what should wait

**Safe before any infrastructure choice** (no monthly cost, all reusable):

1. Fingerprint manifest of every file.
2. Passage cutting with stable identifiers and line references.
3. Word-only SQLite index, built locally.
4. A relevance test set with judged answers, including non-English questions.
5. A second copy of the originals outside GitHub (needs an approved account and the cents it costs).
6. A written export format (the four things in section 9).

**Wait for the evaluation:** the embedding model; embedding the full collection; the reranker; any always-on hosting; any managed knowledge base beyond a capped trial.

**Wait for Mark:** any paid model run; moving the collection and rewriting history; accepting a new vendor; the monthly ceiling.

**Proposed next step:** build the word index locally, then ask Mark to approve one capped comparison (suggested cap $50) on a sample: two open models and one Bedrock model, with and without reranking and passage judging, and a one-month Managed Knowledge Base trial on the same sample as the outside baseline.

## 12. What remains uncertain

- No option was deployed or load-tested; no resource was created.
- Hosting sizes for Postgres, RDS and OpenSearch are estimates of memory need, not tests.
- Monthly figures omit tax, logging, and small request and transfer charges.
- S3 Vectors word search appears recent; behavior and speed at 3.6 million passages are untested.
- Prices marked unresolved above: Qdrant Cloud, Meilisearch larger sizes, Cohere direct, Together embeddings, AWS internet transfer.
- The 100k tier assumes traffic spread over the month; bursts would strain a single small server.

## Sources

All read 2027-01-01. The per-price list prints at the end of `cost_model.py`'s output.

- AWS price list files: `https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/<service>/current/us-east-1/index.json` for AmazonS3, AmazonES, AmazonRDS, AmazonBedrock, AmazonBedrockFoundationModels
- https://aws.amazon.com/bedrock/pricing/ , https://aws.amazon.com/s3/pricing/ , https://aws.amazon.com/opensearch-service/pricing/
- https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-create.html , .../kb-managed-customize-ingestion.html , .../kb-managed-quotas.html
- https://aws.amazon.com/blogs/machine-learning/migrate-to-amazon-bedrock-managed-knowledge-base-with-your-coding-agent/
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html , .../s3-vectors-configuring-full-text-search.html , .../s3-vectors-limitations.html , .../s3-vectors-bedrock-kb.html
- https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-scale-to-zero.html , .../serverless-scaling.html , .../serverless-vector-search.html
- https://platform.claude.com/docs/en/about-claude/pricing
- https://render.com/pricing , https://render.com/docs/postgresql-backups , https://render.com/docs/postgresql-extensions
- https://developers.cloudflare.com/r2/pricing/ , /d1/platform/pricing/ , /d1/platform/limits/ , /vectorize/platform/pricing/ , /vectorize/platform/limits/ , /workers-ai/platform/pricing/ , /ai-search/platform/limits-pricing/
- https://docs.voyageai.com/docs/pricing , https://developers.openai.com/api/docs/pricing , https://ai.google.dev/gemini-api/docs/pricing.md.txt , https://deepinfra.com/pricing
- https://modal.com/pricing , https://www.runpod.io/pricing
- https://neon.com/pricing , https://supabase.com/pricing , https://weaviate.io/pricing , https://qdrant.tech/pricing/ , https://turbopuffer.com/pricing , https://www.meilisearch.com/pricing , https://typesense.org/docs/guide/system-requirements.html
- https://www.hetzner.com/cloud/regular-performance/ , https://www.backblaze.com/cloud-storage/pricing
- https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github , .../creating-and-managing-repositories/repository-limits , https://docs.github.com/en/billing/concepts/product-billing/git-lfs
- https://www.postgresql.org/docs/current/textsearch-controls.html , https://github.com/pgvector/pgvector , https://github.com/asg017/sqlite-vec , https://github.com/lancedb/lancedb
