# C. Research and architectural recommendation

Labels: **Demonstrated** (we ran it), **Documented** (a source says so), **Inferred**, **Proposed**, **Unresolved**. Results are in `E_Evaluation.md`, sources in `research/A_...` and `research/B_...`, prices in `research/F_...`.

## 1. The recommendation

**Proposed:** keep the originals as plain files, build one search file from them, and spend intelligence on the question and on the final reading, not on describing the collection in advance.

```mermaid
flowchart TD
  O["Original texts<br/>unchanged, fingerprinted"] --> P["Passages<br/>addresses into the originals"]
  P --> W["Word search"]
  P --> M["Meaning search"]
  L["Labels: who, when, where,<br/>own voice or someone else's"] --> P
  R["Records, shelves,<br/>edition links"] -.added routes.-> J
  Q["A person's question<br/>and what was said before"] --> I["Restate it<br/>several ways"]
  I --> W
  I --> M
  W --> J["Merge"]
  M --> J
  J --> C["Careful reader<br/>best 25 passages"]
  C --> A["Passages that answer,<br/>with their addresses"]
  C --> N["Or: nothing here answers this"]
```

**What to expect (Demonstrated, on 42 books).** The full method put a direct answer in the first five for 91% of 87 kept-back questions, against 30% for ordinary combined search. The version to build first, without meaning search, reached 78%. On little-known works expect nearer 80% than 91% from the full method. Section 7 of E gives the limits.

## 2. What each part does, and why it earns its place

| Part | Responsibility | Evidence that it is needed | If removed |
|---|---|---|---|
| Original files | The only authority. Never edited | Everything else can be rebuilt from them | Nothing survives |
| Passages | An address (file, start, end, fingerprint) for each paragraph-sized piece | 42,764 of 42,764 cut again exactly from the originals | Quotations cannot be checked |
| Labels | Author, date, place, and whether the words are the author's own | Whole-Library search without them: 28% of first results from the wrong period or an editor, against about 15% with them (**Inferred** link) | More on-topic passages from the wrong century |
| Word search | Finds names, rare words, exact phrases | Free, and reaches every file. A restated question takes about 4 seconds over the whole Library | Names and quotations suffer |
| Meaning search | Finds the same idea in other words and other languages | +13 points; where no answer was in English, 64% against 14%. Not yet run over the whole Library | See the simpler version below |
| Restating the question | Completes it from what was said before, then writes several phrasings and an imagined answer in the sources' manner. The person's own words are searched too | The largest gain: 30% to 80%. Completing the question alone gives only 33% | Back to ordinary search |
| Careful reader | Judges whether a passage answers. Says so when none does | +10 points. Recognised 6 to 8 of 9 unanswerable questions, and never claimed a full answer to one | On-topic passages pass as answers |
| Records, shelves, edition links | Extra ways in, and help in reading what was found | 15% as the only route, and not a clear gain when added. Valuable for context and for checking | Less context. Search still works |

Two rules protect discovery. **A label may sort a passage or warn about it, never hide it.** And **every passage in every file is searchable from the first day**, whether or not anyone has studied it. The first prototype broke the first rule by setting aside passages under editors' headings. The independent challenge found it, and it is repaired (`H_Independent_Challenge.md`).

## 3. The simplest credible alternative

**Word search, restated questions and a careful reader, with no meaning index.** It found a direct answer for 78% on the kept-back questions. It needs one 2.6 GB file, builds in 18 minutes on one processor core, and **already runs over the whole Library**: 38 of 48 practice questions had a direct answer in the first five, and so did 47 of 64 visitor questions that we did not write, including 13 of 14 that our earlier systems had failed.

This is the right place to start. It costs nothing to hold on one computer, and it shows which questions need more. Meaning search is then added as one more list to merge. Nothing else changes.

## 4. The most promising advanced alternative

**A research agent with the same word search.** Instead of one pass, a model searches, reads, and searches again. On 16 practice questions it matched the full method (15 of 16), without a meaning index. Published work points the same way (**Documented**, in B). It uses several times the model reading per question and is slower. It suits a researcher preparing a film or a tradition better than a visitor waiting for a reply. It uses the same search file, so choosing it later costs nothing now.

## 5. What we tried or studied and do not recommend

| Option | Why not |
|---|---|
| Writing descriptions for every passage | No gain in finding an answer once the question is restated. One in 80 was seriously wrong |
| A small general re-ranking model | Did harm: 80% down to 67% |
| Searching by section, or letting neighbours lend weight | 77% against 80% on practice questions. Show the surrounding text; do not search by it |
| Records as the gateway | Reaches 1.5% of the sample's passages |
| Model-built knowledge graph | Costly, and puts machine-made claims about people between the reader and the source (**Documented** mixed results) |
| A managed search service | Works within budget, but the measured gains came from steps we would still have to supply. Worth a second look if no one wants to maintain code |
| Converting to TEI, or a formal museum data model | Large effort with no gain in finding answers. We take their best habits instead: fixed addresses, fingerprints, provenance |

## 6. What prepared material is worth having

In order of value for effort (**Inferred** from the whole-Library run):

1. **Author and date for each work, and a mark where the words are an editor's.** Start with the works that searches actually reach. This is hand work, and its hours are not yet known.
2. **Marks on damaged scans and lost scripts**, so that "nothing found" is honest.
3. **Links between editions and translations of one work**, so a Latin passage leads to its English.
4. **The 87,262 scripture references already tagged** in 36 files and used by nothing today.
5. Descriptions of passages: only if a later test shows a need.

## 7. How an application asks

The Library finds and describes evidence. The application decides what to do with it. Everything an application needs to say fits in one request, and nothing about the application's own workings goes into the Library. **Proposed**, and modelled on what the prototype already accepts.

| The application sends | The Library returns |
|---|---|
| The question, and what was said before | Passages that answer, best first, with the reader's verdict: answered, partly, or not answered |
| Limits, if it has any: dates, place, whose voice | For each passage: its words, its address, the text before and after, and the edition with its source and rights |
| How many passages, and how wide to look | What is uncertain: date range, disputed author, editor's heading, poor scan |

| Application | What it asks for |
|---|---|
| A Representative | Strict limits on time, place and voice. Uses only "answered" and "partly" |
| A storyteller or researcher | No limits, more passages, and the agent when time allows |
| A checker | An exact phrase or an address, and the trail back to the edition |

The Library never writes the reply, and never fills a gap with something merely related.

## 8. Your ten ambitions, and where each stands

| Ambition | State today |
|---|---|
| Discovery across everything | **Demonstrated.** Every file is searched, shelved or not |
| Meaning and circumstances | **Demonstrated** on 42 books. Words only on the rest |
| Historical context | **Partly.** The sample has author, date range, place and whose voice. Date of the event, manuscripts and audience are left in the edition's own words; filling them in for every work would be invented precision |
| Passage integrity | **Demonstrated.** Exact address, section, neighbours and edition |
| Many languages | **Partly.** Found direct evidence in Spanish, French, Russian, Latin and Arabic, a little of each. Weak for Chinese; Greek, Armenian and German untested. A machine translation must be marked as one |
| Relationships | **Partly.** Links between editions, shelves and records are in the package. The prototype has no stored graph, and questions about conflicting testimony were answered without one. Add a stored link only when a question fails for lack of it |
| Kinds of evidence | **Partly.** Own voice, outsider and editor are marked. Rule or practice, and eyewitness or hearsay, depend on the question, so the reader should judge them each time. No reliability scores |
| Unexpected finds | **Demonstrated** that it surfaces passages no record cites. **Proposed:** always show a researcher two or three from books nobody has used. Opposing voices were not tested as a feature |
| Traceability | **Demonstrated.** One command follows a record to its words, place, edition, origin and fingerprint. All but three of 481 quotations checked out by machine, and those three were found by eye |
| Serving any application | **Proposed** in section 7. No application was connected |

## 9. Now and later

**Now:** originals, passages, labels for the works people reach, word search over everything, restating, the reader, a log of real questions.

**Next, if the pilot supports it:** meaning search over the whole Library; restating in the languages of the sources; a deeper read when the first 25 give nothing.

**Later or never:** an agent for researchers; fine-tuned or paid models; public identifiers.

## 10. What each choice costs to undo

| Choice | Cost to reverse |
|---|---|
| Which model restates or reads | One setting |
| Which meaning model | Recompute once: $14 to $220, or about a week on one ordinary computer |
| SQLite, or any search product | Rebuild from the package in under an hour for words |
| Passage boundaries | Low before people cite them. **Afterwards, high.** Cite character ranges in the original, not passage numbers, and boundaries can change freely |
| Editing an original file | **High.** Every address into it breaks. Never do it; add a new edition |
| Rewriting the repository's history | **Cannot be undone for anyone who already cites it** |

## 11. Unresolved

- Whether a human historian agrees with the grades.
- How meaning search behaves over 3.4 million passages. More text means more near misses. Full-size vectors (14.7 GB) do not fit the proposed server; a compressed form (0.5 GB) should, and has not been tested.
- How to reach Chinese, Latin and Arabic evidence reliably. Five of eight failures were there. Restating in the sources' languages recovered three of them, but not the Chinese ones. It was designed after seeing the failures, so it needs new questions.
- Whether other meaning models do better. No paid one was tried.
- How much a mid-priced model is needed for restating. The cheapest one was clearly worse (73% against 93% on practice questions).
- Real visitors' questions. Two of the 64 came from real people.
