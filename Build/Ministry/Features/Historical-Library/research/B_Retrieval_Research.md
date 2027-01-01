# Workstream B — Retrieval research, judged against the Historical Library problem

Status: complete draft, 2027-01-01. Every URL was accessed on 2027-01-01.

**Claim labels.** Demonstrated = we ran or inspected it. Documented = reliable external evidence; "(read)" means I opened the paper or official page and took the number from its text or tables, "(snippet)" means I saw only a search summary or abstract. Inferred = my reasoning from documented facts. Proposed = a recommendation. Unresolved = nobody has measured it.

Nothing in this workstream was run on our own collection. All of its evidence is other people's measurements on other collections; section 6 says which experiments would turn it into our own evidence.

---

## Early picks (for the prototype builder — read this first)

### Models that run on 4 CPU cores today

Licence and parameter counts are Documented (read): taken from each model's Hugging Face API record (`https://huggingface.co/api/models/<id>`). Context lengths come from model cards or secondary tables (snippet). Speed remarks are Inferred, not measured.

| Role | Pick | Params | Licence | Max input | Languages | Why |
|---|---|---|---|---|---|---|
| Embedder, first choice | `BAAI/bge-m3` | ~568M | MIT | 8,192 tokens | 100+ modern languages | One model gives dense, learned-sparse and multi-vector outputs. Long input lets a whole passage be embedded instead of 256 tokens. It is the embedder OHRBench and the MITRA ancient-Buddhist-text study both used as their dense baseline. Slow on CPU: plan on single-digit passages per second at 512 tokens. |
| Embedder, fast alternative | `Alibaba-NLP/gte-multilingual-base` | 305M | Apache-2.0 | 8,192 tokens | 75 | About half the size, also emits sparse weights. Needs `trust_remote_code=True`. |
| Embedder, control | `intfloat/multilingual-e5-small` | 118M | MIT | 512 tokens | 94 | The old experiment's model. Keep it so new numbers are comparable. Use the `query:` / `passage:` prefixes and the full 512 tokens. |
| Embedder, instruction-aware | `Qwen/Qwen3-Embedding-0.6B` | 596M | Apache-2.0 | 32K tokens | 100+ | Accepts a task instruction with the query. A decoder model, slowest of the four on CPU. Test only if time allows. |
| Reranker, first choice | `BAAI/bge-reranker-v2-m3` | 568M | Apache-2.0 | 8,192 (use 512) | multilingual | Strongest permissive multilingual cross-encoder in the one comparison table I found (MIRACL 69.3; table published by a competitor, Jina). Rerank the top 30-50 only. |
| Reranker, fast alternative | `Alibaba-NLP/gte-multilingual-reranker-base` | 306M | Apache-2.0 | 8,192 | 75 | Half the cost. |
| Lexical | BM25 (`bm25s`, Pyserini, SQLite FTS5 or Tantivy) | none | open | n/a | any, with per-language tokenising | The baseline, and the tool an agent loop should be given. Tune k1 and b and retrieve deep (100-1,000); see 2.1. |

Do not build on (licence): `jinaai/jina-embeddings-v3`, `jina-reranker-v2` and `-v3`, `jina-colbert-v2`, `reasonir/ReasonIR-8B` and `lightonai/Reason-ModernColBERT` are all CC-BY-NC-4.0 (non-commercial). `google/embeddinggemma-300m` is under Google's Gemma licence and gated. They are usable for a private experiment, not as a dependency.

Two warnings from the evidence below:

- A small English cross-encoder trained on web search (`ms-marco-MiniLM`) made results **worse** on the benchmark closest to our problem (BM25 14.3 to 8.3 nDCG@10 when reranking 100). Do not assume any reranker helps; measure it. The early note that listed MiniLM as a speed control should be read with this in mind.
- None of these models publishes an evaluation on Latin, ancient Greek, Syriac, Coptic, Classical Armenian or Classical Chinese. "Multilingual" means modern languages until we test it.

### The six experiments most worth running (tens of thousands of passages, 4 cores, no paid API)

1. **Re-judge before re-engineering.** Take 30-50 visitor-style questions. For each, pool the top 10 from every system (BM25, each embedder, fusion, reranked). Have Claude subagents grade each pooled passage 0-3 ("answers the question" = 3, "on topic but does not answer" = 1), blind to which system returned it, with the old "gold" passages mixed in unmarked. Report nDCG@10 and "at least one grade-3 passage in the top 5". A person checks 50 of the grades. This shows how much of the old 2% was a measuring fault. Every later number depends on it.
2. **Question interpretation.** Same questions, three query forms: (a) the raw words; (b) a Claude-written interpretation, meaning three to five restatements of what kind of passage would answer it, in the vocabulary the sources would use, including the lateral answer (almsgiving for a question about fasting); (c) a hypothetical answer passage. Run each through BM25 and the embedder, fuse, judge as in 1.
3. **Rerank kind and depth.** From the fused top 100: no rerank; `bge-reranker-v2-m3` on the top 50; a Claude subagent ordering the top 20-30 against the interpreted question. Shows whether a small local reranker can make the "does this answer it" call or whether that needs a language model.
4. **Passage-side enrichment.** Prepend a one-line header built from existing metadata (author, work, book and chapter, date, tradition) to every passage: this costs nothing. On about 2,000 passages, also have subagents write a one or two sentence situating note and three "questions this passage answers". Index raw, with header, with note, with questions. Compare recall@50 under the judging of experiment 1.
5. **Original language against English.** For Latin passages that have an English translation in the collection: English question against the Latin, English question against the translation, and both fused. Shows whether cross-lingual embedding works on patristic Latin at all, or whether an English translation has to be the search surface.
6. **Agent loop against pipeline.** Give one Claude subagent a BM25 search tool and a "read this passage with its neighbours" tool, 8-10 tool calls per question, on 15 questions. Judge its evidence set the same blind way as the best pipeline from 1-3.

Optional seventh: passage size and parent retrieval (search on about 200-word units, return the surrounding 800 words), because the old run cut every passage at 256 tokens.

---

## 1. What the research says in one page

The closest public analogue to our central problem is the BRIGHT benchmark (2024): questions whose useful documents share reasoning with the question, not vocabulary. Five findings from it and its follow-ups carry most of the weight for us.

1. **Ordinary retrieval really is this bad on this kind of question.** The embedding model that led the standard leaderboard at 59.0 scored 18.3 on BRIGHT; BM25 scored 14.3. Documented (read), https://arxiv.org/html/2407.12883. Our old 2% is partly a measuring fault, but the underlying difficulty is real and not peculiar to us.
2. **The largest cheap gain is on the question side.** Having a language model reason about the question and then searching with that reasoning lifted BM25 from 14.3 to 27.0, which beat every embedding model in the original paper. Documented (read), same paper and https://brightbenchmark.github.io/.
3. **A weak reranker hurts; a strong language-model reranker helps.** MiniLM cross-encoder: 14.3 to 13.1 (top 10) and 8.3 (top 100). GPT-4 as reranker: 14.3 to 17.4. Documented (read), BRIGHT Table 3.
4. **Systems at the top all use a language model somewhere in the loop.** An independent reproduction (Waterloo, 2025) states this of the leaderboard as of August 2025, when the best score was about 46. Documented (read), https://arxiv.org/html/2509.02558.
5. **Specially trained "reasoning" embedders now do much better than general ones, but they are large and mostly non-commercial.** Reason-Embed-4B scored 36.9 and Diver-Retriever-4B 29.1 as first-stage retrievers in the Waterloo reproduction, against 14.8 for BM25 in that setup. Documented (read). The leaderboard today lists self-reported entries up to 75.6 (dated 31 December 2026). I could not verify those top entries, and a benchmark with public answers invites over-fitting, so I treat everything above about 50 as Unresolved.

The second body of evidence concerns **agents that search repeatedly**. On BrowseComp-Plus, a fixed collection built to test research agents, a well-tuned BM25 tool in the hands of a strong model reached 83.1% answer accuracy and 94.7% evidence recall, ahead of published agents using a large embedding model; tuning BM25 alone added 18 points of accuracy. Documented (read), https://arxiv.org/html/2605.10848 (Waterloo, 2026). The original benchmark paper found the opposite ordering with the models of mid-2025 (GPT-5 with BM25 55.9%, with an 8-billion-parameter embedder 70.1%). Documented (read), https://arxiv.org/html/2508.06600. The fair reading: the more capable the model doing the searching, the less the retriever behind it matters, and the gap has been closing.

The third concerns **how we measured**. Crediting only passages that earlier research had already cited is known to understate systems badly. When reviewers compared a modern system's top result with the single official "right answer" in the largest public test set, they preferred the system's result more often. Documented (read), https://arxiv.org/html/2109.00062. Section 4 treats this fully because it overturns the old conclusion.

---

## 2. Techniques, one by one

Each entry gives: what it is; the demonstrated gain; who measured it; relevance to us; cost; verdict. Verdicts are adopt now / test / defer / skip.

### 2.1 Lexical search (BM25)

BM25 scores a passage by the rare words it shares with the query. It is weak when question and answer share no words (14.3 on BRIGHT) and very strong when they do: on Google DeepMind's LIMIT test, built to expose the limits of embeddings, BM25 "comes close to perfect scores" while leading embedders stayed under 20% recall@100. Documented (read), https://arxiv.org/html/2508.21038. The same paper shows the reverse when words are swapped for synonyms: BM25 dropped nearly 90%. Independent academic measurements in every case.

Relevance: high. Names, places, councils, scripture references, technical terms and quoted phrases are the historian's queries, and BM25 is unbeatable on them. It also copes with any language if tokenised sensibly, which no embedder can promise for Syriac or Coptic. Cost: trivial; an index over the whole 4 GB fits on a laptop. Two cautions: default settings cost real accuracy (the 18-point tuning gain above), and OCR errors break exact matching (2.16).

**Verdict: adopt now.** It is the floor, the safety net for rare languages, and the agent's tool.

### 2.2 Learned sparse (SPLADE and relatives)

A neural model that outputs weighted words, including related words absent from the text, searched with the same kind of index as BM25. In the Waterloo BRIGHT reproduction, SPLADE-v3 averaged 15.6 against BM25's 14.8: no real help on reasoning questions. Documented (read). SPLADE-v3 is English; multilingual options are the sparse output of `bge-m3` and OpenSearch's multilingual sparse encoder (Apache-2.0, 15 languages per its model record).

Relevance: low to moderate. The added vocabulary comes from modern web text, not patristic usage. **Verdict: defer.** The sparse output of bge-m3 comes free if that model is used; do not build anything around it.

### 2.3 Dense embeddings (single vector)

Each passage becomes one list of numbers; nearness stands for similarity of meaning. Strong on paraphrase, weak on exactness and on reasoning: 18.3 on BRIGHT for the best general model; BGE-large averaged below BM25 on the StackExchange part (15.7 against 17.6). Documented (read). The LIMIT paper argues from theory and experiment that one vector cannot represent every combination of passages a query might need. Independent.

Relevance: moderate. Embeddings find passages on the same subject in other words, which is useful and is exactly the "on topic, does not answer" behaviour Mark has seen. They are a recall device, not a judge. The old test (256 tokens, 118M-parameter model) was the weakest reasonable configuration, so a fair retest is owed. Cost: roughly a day or more of CPU for 100,000 passages with a 568M model (Inferred); index size about 4 KB per passage at 1,024 dimensions before compression.

**Verdict: adopt now as one of two recall channels; do not expect it to solve the central problem.**

### 2.4 Hybrid search and fusion

Run BM25 and dense search, merge the two lists. Reciprocal rank fusion (RRF) merges by rank position and needs no tuning. Evidence: Anthropic's own test found adding BM25 to embeddings cut top-20 failures from 3.7% to 2.9% once both had context added (vendor; read, https://www.anthropic.com/news/contextual-retrieval). The Waterloo reproduction found fusion with BM25 consistently improved the general-purpose neural retrievers but did not help the reasoning-trained ones. Documented (read). Across 75 tasks in six benchmarks, fusing two BM25 variants typically matched or exceeded the better single run.

Relevance: high; the two channels fail on different questions. Cost: negligible. **Verdict: adopt now** (RRF, no weights to tune).

### 2.5 Contextual retrieval (Anthropic) and its replications

Before indexing, a language model writes 50-100 tokens placing each chunk within its document ("This is from Augustine's Letter 211, giving rules for a community of women…"), and that text is prepended for both BM25 and embedding. Anthropic reports top-20 retrieval failures falling from 5.7% to 3.7% (contextual embeddings), 2.9% (plus contextual BM25) and 1.9% (plus reranking), on codebases, fiction and scientific papers, at about $1.02 per million document tokens. Vendor measurement (read).

Independent work: Merola and Singh (2025) compared it with late chunking and found contextual retrieval with rank fusion the stronger of the two, noting that BM25 benefits because it can now match words in the added context; they could only run it on 20% of one dataset because of its compute cost. Documented (read), https://arxiv.org/html/2504.19754. I found **no** independent replication of Anthropic's specific numbers. Unresolved.

Relevance: the mechanism fits us unusually well. A paragraph of a sermon rarely names its author, occasion, opponent or the scripture under discussion; the header supplies the words a question would use. But note what it fixes: missing context, not the gap between a question and a lateral answer. Cost: at Anthropic's published rate the whole collection (on the order of a billion tokens; Inferred from 4 GB) would cost around $1,000 once, far above the budget. A header built mechanically from metadata we already hold captures part of the benefit for nothing.

**Verdict: adopt the free metadata header now; test model-written context on a sample (experiment 4); defer the full run until the sample shows a gain worth the money.**

### 2.6 Late chunking and contextual embeddings

Late chunking embeds a whole long document, then cuts the result into chunk vectors, so each chunk "knows" its surroundings; no language model needed. The proposers (Jina) report gains. Independently, Merola and Singh found it "does not consistently outperform" ordinary chunking, and with bge-m3 on one dataset ordinary chunking won. A 2026 reproduction found it improves search across a collection but degrades finding the right spot within one document, and that simple structure-based splitting beat model-guided splitting for collection search. Documented (read), https://arxiv.org/html/2602.16974. Contextual Document Embeddings (Cornell, 2024) condition each embedding on neighbouring documents and report the largest gains in specialised domains; authors' own measurement (abstract and introduction read), https://arxiv.org/html/2410.02525.

Relevance: moderate; cost low but it ties the index to one model's internals. **Verdict: defer.** Split on the sources' own structure (chapter, section, paragraph) and spend effort elsewhere.

### 2.7 Multi-vector search (ColBERT, PLAID and compact variants)

Keeps one small vector per word and matches query words to passage words individually. More expressive than a single vector: on LIMIT a ColBERT model "does significantly better than single-vector models (although far from solving the task)". Documented (read). Costs: PLAID compression cuts index size by up to about ten times, yet a 20-million-passage index still needed nearly 100 GB of memory in one 2025 report (snippet). Newer compact schemes (MUVERA, LEMUR) exist; I did not read them. The strong open models are English (`GTE-ModernColBERT`, Apache-2.0) or non-commercial (`jina-colbert-v2`, `Reason-ModernColBERT`). bge-m3 offers a multilingual multi-vector output.

Relevance: moderate in theory; in practice it adds an index format, memory and a narrower choice of hosts. **Verdict: defer.** Reconsider only if experiments show the candidate pool (recall@100) is the bottleneck after question interpretation.

### 2.8 Reranking: cross-encoders and language-model reranking

A reranker reads the question and each candidate together and re-orders a short list. Evidence is mixed in an instructive way. On ordinary factual benchmarks rerankers are the most dependable single gain (Anthropic's 2.9% to 1.9%; vendor). On BRIGHT, the small web-trained cross-encoder made things worse, GPT-4 helped (+3.1 on BM25), and in the Waterloo study a weaker reranker reduced the score of the strongest retriever by 1.2 points while GPT-class rerankers gave the best result for every retriever. Documented (read). Listwise reranking means the model sees 20 or so candidates at once and orders them; it is the form used in those studies.

Relevance: very high, because "does this passage answer this question?" is a reading judgement, and this is the step where that judgement can be made. The evidence says the judge has to be good: a model that learned relevance from web search will favour topical match, which is our old failure. Cost: a local 568M cross-encoder on 50 passages is seconds to tens of seconds on CPU (Inferred); a language model reading 20-30 passages costs roughly 10,000-20,000 input tokens per question.

**Verdict: test both (experiment 3). Expect to adopt a language-model reranker for conversation and research use, with the local cross-encoder as a cheap pre-filter only if it is shown not to discard answering passages.**

### 2.9 Hierarchical and parent-document retrieval

Search on small units, return the larger unit around them; or build a tree of summaries (RAPTOR) and search the summaries too. RAPTOR's authors report a 20% absolute gain on one reading benchmark (snippet; authors' claim). I found no independent controlled evaluation of parent-document retrieval. Unresolved.

Relevance: the "return the surrounding text" half is simply good scholarly practice: a historian needs the passage in its context, and our sources already have book, chapter and section structure. Summary trees are a different matter: a summary is our words, not the source's, and the commission requires that summaries only add routes. **Verdict: adopt the small-to-large return now (it is storage design, not a technique); test passage size as the optional seventh experiment; defer summary trees.**

### 2.10 Question interpretation, rewriting and decomposition

A language model restates, expands or splits the question before searching. This is the best-supported lever for our problem: +12.7 points for BM25 on BRIGHT with GPT-4 reasoning (14.3 to 27.0); +12.2 at best across retrievers; the Waterloo team found systems using language-model query expansion score more than ten points above those using the raw query. Documented (read). ReasonIR's authors show their retriever keeps improving as rewritten queries get longer (section headings read; numbers not extracted).

Why it fits: the vocabulary gap between "what if poverty prevents me from fasting?" and a passage about almsgiving is bridged by knowing how the tradition thinks. A language model knows a good deal of that; an embedding model does not.

Risks, all documented: expansion "improves scores for weaker models, but generally harms stronger models" (Weller et al., read, https://arxiv.org/html/2309.08541), with the exception that it helps nearly all models when queries are long; and it degrades results when the model lacks knowledge of the subject or the question is ambiguous (Abe et al., SIGIR 2025; snippet). For us the specific danger is that the interpreter imports a modern or wrong-tradition answer and steers the search towards it. Guard: keep the raw question as one of the fused queries, and write interpretations as "kinds of passage to look for", not as answers.

Cost: one model call per question. **Verdict: adopt now for conversational and research use; measure in experiment 2.**

### 2.11 HyDE and query2doc (hypothetical answers)

A special case of 2.10: the model writes a made-up answer passage and that is embedded or searched. Proposed in 2022-23 by their authors with gains on standard benchmarks (not re-opened today; arXiv 2212.10496 and 2303.07678). The independent cautions in 2.10 apply with more force, because a hypothetical answer is the model's guess at the content. A 2025-26 line of work finds the method works better when expansion terms are weighted instead of pasted on (snippet). **Verdict: test as arm (c) of experiment 2; do not adopt on faith.**

### 2.12 Document expansion with questions (doc2query)

At indexing time a model writes questions each passage could answer, and these are indexed with it. Weller et al. found it follows the same rule as query expansion: helps weak retrievers, tends to hurt strong ones. Documented (read). Relevance: attractive because the cost is paid once and the generated questions could be in plain modern English over a Latin passage. Risk: the questions reflect what a model expects people to ask, which is the "anticipated questions" trap the commission warns against; passages with no generated question must not become harder to find. It must stay a separate added field, never a replacement. **Verdict: test on a sample (experiment 4).**

### 2.13 Multilingual and ancient-language retrieval

What has actually been measured:

- **Latin and Ancient Greek.** Gretino (LREC 2026) is the first retrieval benchmark for the two: 240 queries, 40 of them hand-built from real classical texts. It tested only classics-specific models (GreBERTa, LaBERTa, PhilBERTa, SPhilBERTa). The sentence model trained to align Greek and Latin (SPhilBERTa) was the only one usable across the two languages; the single-language models collapsed to near zero cross-lingually, and every model scored lower on the real-text set than on the machine-assisted one. Documented (read: tables 1 and 2), https://aclanthology.org/2026.lrec-1.70/. It did **not** test general multilingual embedders (e5, bge-m3) and has no English-question setting, so it does not answer our question. SPhilBERTa is Apache-2.0, 135M parameters, but was run at 128 tokens.
- **A translation pivot works.** One Latin system scored 2.97/5 when the benchmark was translated first against 2.09/5 directly on Latin (snippet, CEUR short paper). The MITRA project for Sanskrit, Pāli, Buddhist Chinese and Tibetan retrieves through machine translation into English, then runs BM25 and bge-m3 on the English; a domain-trained embedder beat both, and bge-m3 fine-tuned on in-domain pairs consistently beat stock bge-m3. Documented (read), https://arxiv.org/html/2601.06400.
- **Language models on ancient languages.** Translation studies report frontier models competent on Ancient Greek and markedly worse, with more fabrication, on Coptic (Wannaz and Miyagawa 2024; snippet). An expert evaluation on Galen found rare terminology predicts translation failure (2026 preprint; snippet). Language models are a credible starting point for tagging Classical Armenian, Old Georgian and Syriac, with morphology and script still hard (snippet).
- **Syriac, Coptic, Classical Armenian, Ge'ez, Arabic patristic texts: I found no retrieval evaluation of any embedder.** Unresolved.
- **Instructions across languages.** mFollowIR found most multilingual retrievers fail to change their ranking when given a detailed instruction. Documented (abstract and introduction read), https://arxiv.org/html/2501.19264.

Reading for us (Inferred): for Latin and Greek, cross-lingual embedding may work and must be tested; for the rarer languages, plan on (a) BM25 over the original text for scholars who search in the language, and (b) an English translation, existing or machine-made and labelled as such, as the search surface for everyone else, always returning the original beside it. A machine translation is a route to the source, never a source.

**Verdict: test Latin now (experiment 5); adopt the "search the translation, show the original" design as the default for rare languages; defer any fine-tuning.**

### 2.14 Knowledge graphs and GraphRAG

A model extracts people, places and relations into a graph, and sometimes writes summaries of graph communities. Microsoft's own paper reports wins on whole-collection questions (not re-opened today). Independent controlled comparisons: Han et al. found plain retrieval better on single-step and detail questions and GraphRAG better on multi-step ones, with 13.6% of questions answered only by the graph system and 11.6% only by plain retrieval on one dataset. Documented (read), https://arxiv.org/html/2502.11371. GraphRAG-Bench (ICLR 2026) opens by noting that GraphRAG "frequently underperforms vanilla RAG on many real-world tasks", cites a 13.4% accuracy loss on Natural Questions, and observes that for simple fact retrieval the graph can add noise. Documented (read), https://arxiv.org/html/2506.05690.

Relevance: two separate things hide under this name. Model-extracted graphs over a billion tokens of OCR are expensive, error-prone, and put machine-made assertions about historical persons between the reader and the source, which is a fabrication risk under this project's rules. Curated authority data (which work is by whom, when, in which tradition, citing what scripture) is ordinary library cataloguing and is valuable as filters and headers. **Verdict: skip model-built GraphRAG; adopt curated metadata as filters (already part of the collection's records); defer anything more.**

### 2.15 Contextual compression

Trimming retrieved passages to the sentences that matter before a model reads them. I found no evidence that it improves finding the answer; it exists to save reading cost. For a scholarly library it cuts against showing evidence in context. **Verdict: skip.** Highlighting the relevant sentences inside the full passage gives the benefit without the loss.

### 2.16 OCR noise

OHRBench (ICCV 2025) measured the chain from OCR to answer: even the best OCR system cost at least 14% relative to clean text, and "both the sparse retriever BM25 and the dense retriever BGE-M3 suffer consistent performance declines", meaning embeddings are not a shield against recognition errors. Documented (read), https://arxiv.org/html/2412.02592. A 2026 study reports cases where 82.9% OCR accuracy yields 53.0% answer accuracy, and that reading-order and layout faults hurt even when characters are nearly perfect (snippet). These are modern documents; for nineteenth-century print with long-s, ligatures, Greek and footnotes running into the text, ours is likely worse. Unresolved for our material.

Relevance: high and easy to overlook. Much of the collection is archive.org OCR; a passage that cannot be matched will never be judged. **Verdict: adopt a per-file OCR quality score now (cheap: proportion of dictionary words, by language) and carry it as metadata; test retrieval on a clean/noisy pair of the same work when one exists; defer re-OCR or model correction to the files that score worst and matter most.**

### 2.17 Agentic and iterative retrieval

A language model searches, reads, decides what is missing, searches again. Evidence in section 1: strong and improving with model capability; with the best models a tuned BM25 tool is competitive with or ahead of embedding-based agents. A second study, on conversation-memory questions, found an agent with plain text search (grep) more accurate than the same agent with vector search in every inline configuration, and that the harness around the model changed results as much as the retriever did. Documented (read), https://arxiv.org/html/2605.15184. Its collection is small and unlike ours, so it supports the direction only. Practitioner reports say text search wins on small collections and embeddings earn their place as collections grow (snippet; not peer reviewed). Han et al. found iterative retrieval improved both plain and graph systems.

Why it fits: the historian's question in the commission ("evidence they would not have known to look for") is a research task, not a lookup. An agent can try "fasting", find a passage that points to almsgiving, and follow it. It also degrades gracefully across languages because it can search the original words once it has seen them. Cost: 10-30 searches and much reading per question, so minutes and tens of thousands of tokens; fine for a researcher or a verification job, too slow and costly for every conversational turn.

**Verdict: adopt for research and verification use; test against the pipeline (experiment 6). For live conversation use the one-shot pipeline of 2.10 plus 2.8.**

### 2.18 Long context instead of retrieval

Putting whole works into the model's window. Studies disagree by task: one finds long context generally ahead of retrieval on question answering; LaRA finds the choice depends on model, length and task; a 20-model study found most models improve then decline as context grows (all snippet). Anthropic's own guidance is that under about 200,000 tokens one can skip retrieval altogether (vendor, read). Relevance: the collection is thousands of times that, so long context cannot replace search, but it changes the unit: once search has found the right work or book, the model can read the whole chapter instead of a fragment. **Verdict: adopt as the reading step after retrieval (return generous context); skip as a replacement.**

### 2.19 Reasoning-trained retrievers

Embedders trained on synthetic reasoning-style questions (ReasonIR, Reason-Embed, DIVER, BGE-Reasoner). Gains are large on BRIGHT (2.5 times BM25 for Reason-Embed-4B in independent hands). They are 4-8 billion parameters, need a GPU, and the ones I checked are non-commercial (ReasonIR-8B: CC-BY-NC-4.0). They are trained on English science and coding forums; transfer to Latin sermons is Unresolved. **Verdict: defer.** Worth revisiting when a permissive model of about 0.5 billion parameters appears, or if rented GPU time is budgeted for a one-time indexing run.

### 2.20 Instruction-following retrieval

Telling the retriever what counts as relevant ("passages that would console someone, not passages that define the term"). Promptriever's authors report +14.3 on the FollowIR instruction measure (snippet; authors' claim); the original FollowIR work found models needed several billion parameters to follow instructions at all (snippet); mFollowIR found most multilingual models do not. Relevance: the idea is right for us, but the place to apply instructions is the language-model reranker, which follows them reliably, not a small embedder, which mostly ignores them. **Verdict: skip for embedders; the need is met by 2.8.**

### 2.21 Evidence sufficiency and abstention

Google's "Sufficient Context" work (ICLR 2025) separates "relevant" from "enough to answer". A prompted model judged sufficiency with 93% accuracy against human labels. Models given retrieved text answer wrongly more often than they abstain when that text is insufficient; in one standard dataset 55.4% of cases lacked sufficient context. Using the sufficiency signal to decide when to answer raised accuracy among answered questions by 2-10%. Documented (read), https://arxiv.org/html/2411.06037. Vendor research, peer reviewed.

Relevance: this is Mark's central problem under another name, and it answers a project rule directly: a system that says "the collection has passages on fasting, but none I found addresses poverty as an obstacle" is honest where a fluent answer would be fabrication. Cost: one extra model judgement per answer. **Verdict: adopt now** as an explicit step with three outcomes: answers it / bears on it / does not address it.

### 2.22 Diversity, novelty and serendipity

Reordering results so they are not near-copies of each other (MMR is the classic method). Recent reviews are unenthusiastic: one 2026 paper summarises results in which MMR showed no significant advantage over plain nearest-neighbour retrieval and sometimes lost relevance (snippet). I found no study of serendipity in historical archives. Unresolved.

Relevance: real but better served by structure than by a formula. Our collection holds the same text in several editions and translations, so near-duplicates will crowd a top-10; and "overlooked experiences" means results from outside the famous authors. **Verdict: adopt two plain rules: collapse duplicates by work, and cap results per author/work in the first page so other voices appear. Defer anything cleverer.** Genuine discovery is more likely to come from the agent loop (2.17) than from a diversity parameter.

---

## 3. Hosted equivalents and what the collection would cost

Prices are Documented (read) from the vendors' own pricing pages unless marked. The collection is about 4 GB of text; at roughly four characters per token that is on the order of one billion tokens (Inferred; OCR and non-Latin scripts will push it higher).

| Service | Price per million tokens | Whole collection, once (≈1B tokens) | Note |
|---|---|---|---|
| Voyage `voyage-4-lite` | $0.02 | ≈ $20 | First 200M tokens free per account. https://docs.voyageai.com/docs/pricing |
| Voyage `voyage-4` | $0.06 | ≈ $60 | Same free allowance. |
| Voyage `voyage-4-large`, `voyage-context-4` | $0.12 | ≈ $120 | `voyage-context-4` is a contextual-embedding model. |
| Voyage `rerank-3` / `rerank-3-lite` | $0.05 / $0.02 | per query: 50 passages × 500 tokens ≈ 25K tokens ≈ $0.001 | |
| OpenAI `text-embedding-3-small` | $0.02 | ≈ $20 | https://developers.openai.com/api/docs/pricing |
| OpenAI `text-embedding-3-large` | $0.13 | ≈ $130 | |
| Google `gemini-embedding-001` | $0.15 ($0.075 batch) | ≈ $75-150 | Free tier exists for standard use. https://aistudio.google.com/docs/pricing |
| Google `gemini-embedding-2` | $0.20 ($0.10 batch) | ≈ $100-200 | |
| Cohere Embed / Rerank | not obtained | — | The pricing page I opened listed no rates. Unresolved. |
| Anthropic-style contextual notes | ≈ $1.02 per million document tokens (Anthropic's estimate with caching) | ≈ $1,000 | Model-written context for every chunk. |

Two points follow. Embedding the whole collection once with a hosted model is a one-off of tens of dollars, which is inside the budget and far faster than four CPU cores; the recurring cost is only new material and queries. Against that: it sends the text to an outside service (all of it is public-domain editions, but that is Mark's decision), ties the index to a vendor's model (re-embedding on a change of vendor costs the same again), and none of these vendors reports results on ancient languages either. Keeping the text, the passage boundaries and the metadata as the portable asset, and treating any embedding index as disposable, is what makes either route safe.

---

## 4. How we measure: the old benchmark's fault, and the trap in fixing it

**Holes.** A test collection only knows about the passages someone judged. Everything else is counted as wrong. The BEIR benchmark's authors reported that for some dense models 14-32% of top-10 results had never been judged (snippet of BEIR paper). On one dataset, when the missing judgements were added afterwards, neural models improved by up to 0.52 nDCG@10. Documented (read), https://arxiv.org/html/2407.07790. On MS MARCO, where 94% of questions have a single known answer, crowd workers preferred a modern system's top passage over the official one more often than not, which the authors call being "better than perfect". Documented (read), https://arxiv.org/html/2109.00062. Another group found 70% of top-ranked unlabelled passages were in fact relevant (quoted in the same paper).

Our old test had this fault in its purest form: the only credited passages were those 47 records already cited, in a shelf of 102,415. A system that found a better passage scored zero. **The 2% figure therefore cannot support "route to records, not passages".** It does not show the opposite either. Inferred.

**Pooling** is the standard remedy: gather the top results of every system under test, judge them all, and score against that pool. Any system added later must have its new results judged too.

**Language-model judges.** The UMBRELA method (a model grades passages 0-3) ranked the systems at TREC 2024 in close agreement with human judges overall (Kendall's tau 0.89). The critique by Clarke and Dietz, which I read in full, shows three limits: agreement at the top of the table, where it matters, was only 0.56; human assessors were stricter, and the model more often credited a passage by an inference the humans thought unwarranted; and if systems use the same model to rerank that is later used to judge, scores inflate and rankings scramble (correlation fell to 0.63 overall and turned negative among the top five). Documented (read), https://arxiv.org/html/2412.17156.

What this means for our experiments (Proposed):

- Use Claude as judge to build the pool, because no human will grade 15,000 passages; it is good enough to tell a broken system from a working one.
- The leniency finding is exactly our central problem: a model judge will tend to pass "on topic" as "answers". The grading instructions must define the difference with examples, and a person must check a sample, with extra attention to grade 2 and 3.
- The comparison between "Claude reranks" and "no Claude reranking" cannot be settled by a Claude judge. For that one comparison, a person judges a small blind sample (for example the top 5 from each arm on 15 questions).
- Keep the judged pool as a permanent, growing asset. It is the start of a real test collection for this library, and it is worth more than any index.

---

## 5. Summary table

| Technique | Best evidence of gain | Measured by | Fit to our problem | Cost | Verdict |
|---|---|---|---|---|---|
| BM25, tuned, deep | Near-perfect on LIMIT; +18 pts from tuning in agent use | Independent | High for names, terms, rare languages | Trivial | Adopt now |
| Learned sparse | 15.6 vs 14.8 on BRIGHT | Independent | Low | Low | Defer |
| Dense embedding | 18.3 on BRIGHT (best general model) | Independent | Recall channel only | CPU-days or ≈$20-120 hosted | Adopt now |
| Hybrid + RRF | Failures 3.7% to 2.9%; consistent gains for general retrievers | Vendor + independent | High | Negligible | Adopt now |
| Metadata header on passages | Part of contextual retrieval's gain | Inferred | High | Free | Adopt now |
| Model-written context | Failures 5.7% to 2.9% | Vendor; partial independent support | High | ≈$1,000 for all | Test on sample |
| Late chunking | Inconsistent | Independent | Moderate | Low | Defer |
| Multi-vector (ColBERT) | Better than single vector on LIMIT | Independent | Moderate | High complexity | Defer |
| Small cross-encoder reranker | Hurts on BRIGHT (14.3 to 8.3); helps on factual sets | Independent | Uncertain | Seconds per query | Test |
| Language-model reranker | +3.1 on BM25; best for every retriever | Independent | Very high | ~10-20K tokens per query | Test, expect to adopt |
| Small-to-large return | No controlled study found | — | High (scholarly practice) | Storage design | Adopt now |
| Question interpretation | +12.7 on BRIGHT for BM25 | Independent | Very high | One call per query | Adopt now, measure |
| HyDE | Gains on weak retrievers, losses on strong | Authors + independent caution | Moderate | One call | Test |
| Generated questions per passage | Same pattern as above | Independent | Moderate, with a bias risk | One-off, large | Test on sample |
| Cross-lingual embedding, ancient languages | Only classics-specific models tested | Independent | Unknown | — | Test (Latin) |
| Translation as search surface | 2.97 vs 2.09 of 5 (Latin); used by MITRA | Independent | High for rare languages | Translation cost | Adopt as default design |
| GraphRAG (model-built) | Mixed; often below plain retrieval | Independent | Low, fabrication risk | High | Skip |
| Contextual compression | None found | — | Against scholarly use | — | Skip |
| OCR quality score | ≥14% loss from OCR; both retriever kinds suffer | Independent | High | Cheap | Adopt now |
| Agent loop with BM25 | 83.1% with tuned BM25 vs embedding agents | Independent | Very high for research | Minutes, many tokens | Adopt for research; test |
| Long context as reader | Task-dependent | Mixed | Reading step only | Tokens | Adopt as reading step |
| Reasoning-trained embedders | 36.9 vs 14.8 | Independent | High in principle | GPU, non-commercial | Defer |
| Instruction-following embedders | +14.3 p-MRR | Authors | Met by reranker | — | Skip |
| Sufficiency check | 93% judge accuracy; +2-10% selective accuracy | Vendor, peer reviewed | Very high | One call per answer | Adopt now |
| Diversity reordering (MMR) | No reliable gain | Independent | Low | Low | Skip; use duplicate collapse and per-work caps |

---

## 6. What I would bet on

### The simplest architecture

1. **One passage store** that is the portable asset: the text split on the sources' own structure, each passage with a stable identifier, its place in the work, a metadata header, the neighbouring passages, language, and an OCR quality score.
2. **Two recall channels over every passage**: tuned BM25 and one multilingual dense embedding (bge-m3 locally, or a hosted model if Mark accepts that), fused with RRF, retrieving deep (100 or more).
3. **A language model at both ends**: before search, it interprets the question into several searches, keeping the raw question among them; after search, it reads the top 20-30 in context and sorts them into answers it / bears on it / does not address it, and says so when nothing answers.
4. **The same tools given to an agent** for research and verification work, where minutes per question are acceptable.
5. **A growing pool of judged question-passage pairs**, checked in part by a person, as the measure of everything above.

This is two indexes, two model calls per question, and no technique whose evidence I could not find independently. Records, shelves and summaries sit beside it as additional routes and as filters; they never stand between a question and the passages.

### The most promising advanced alternative

An **agent-first library**: no embedding index at all, only tuned BM25 over originals and over English translations, rich metadata filters, and a capable model that searches, reads and follows leads for every question that deserves it. The 2026 evidence (83.1% with BM25 alone; grep ahead of vectors in agent loops) says this may already match the pipeline on hard questions, it is the most portable design possible, and it improves each time the models do without re-indexing anything. Its weaknesses are cost and latency per question, and the synonym weakness of lexical search when the model does not think of the right words.

I would not combine the two from the start beyond what the simple architecture already shares with it. Experiment 6 decides how far to lean this way.

### What would change my mind

- **If blind re-judging (experiment 1) still shows under about 10% of questions with an answering passage in the top 20 for every first-stage system**, the problem is recall, not measurement, and the deferred options (reasoning-trained embedders on rented GPU, multi-vector search, generated questions at scale) move up.
- **If question interpretation (experiment 2) gains little under human-checked judging**, the BRIGHT result does not transfer to historical sources, and the weight shifts to passage-side enrichment or the agent loop.
- **If the local cross-encoder matches a Claude reranker (experiment 3)**, the running cost per question falls sharply and the design gets simpler.
- **If English-to-Latin embedding search fails (experiment 5)**, translations become a required search surface for every non-English source, which is a large preparation task and should be costed before any infrastructure is chosen.
- **If the agent with BM25 alone matches the full pipeline (experiment 6)**, drop the embedding index from the first build.
- **If a human check finds the Claude judge passing "on topic" as "answers" more than occasionally**, none of the numbers can be trusted until the grading instructions are fixed, and that repair comes before everything else.

---

## 7. Limits of this survey

- Read in full or in the relevant sections and tables: BRIGHT; the Waterloo BRIGHT reproduction; Pi-Serini; BrowseComp-Plus; "Is Grep All You Need?"; Clarke and Dietz on LLM judges; Sufficient Context; OHRBench; Han et al. and GraphRAG-Bench (findings sections); Merola and Singh; the 2026 chunking reproduction; LIMIT; Weller et al. on expansion; Gretino; MITRA; the Touché and MS MARCO judging studies; Anthropic's contextual retrieval post; Voyage, OpenAI and Google pricing pages; the BRIGHT leaderboard.
- Known only from abstracts or search summaries, marked (snippet) above: the long-context studies, FollowIR and Promptriever numbers, RAPTOR, MMR reviews, ColBERT storage figures, the ancient-language translation studies, Abe et al., the BEIR hole rates.
- Not re-opened today and cited from general knowledge of the field: HyDE, query2doc, RRF, the original GraphRAG and UMBRELA papers. No number in this document rests on them.
- Not found after searching: any retrieval evaluation of a general-purpose embedder on Latin, Greek, Syriac, Coptic, Armenian, Ge'ez or Arabic historical texts; any independent replication of Anthropic's contextual retrieval figures; any controlled study of parent-document retrieval; any study of serendipity in historical archives; Cohere's current prices.
- CPU speeds and the collection's token count are estimates, not measurements.
- The BRIGHT leaderboard is self-reported; entries above roughly 50 are unverified by anyone independent that I could find.
