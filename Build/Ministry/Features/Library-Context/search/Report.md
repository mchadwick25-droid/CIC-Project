# Library search: result of the 2026-12-25 run

**In short.** The new search works and is tested, and it can now find Latin and Greek passages from an English question. In English it looks better than today's search on questions it had never seen, but the difference is not proven. Nothing here is live.

## English, clean test
Blind readers graded each passage 0 to 3. "Useful" means 2 or 3. These are 30 question-bank questions on the lpc shelf that no tuning had touched.

| | today | new | new won / lost / tied | p |
|---|---|---|---|---|
| useful first result | 10 | 15 | 8 / 3 / 19 | 0.23 |
| useful passages in top 5 | 41 | 54 | 12 / 5 / 13 | 0.14 |
| useful passages in top 10 | 70 | 87 | 12 / 7 / 11 | 0.36 |
| questions with something useful in top 10 | 23 | 22 | | |

"Today" is the engine's full search: keyword and meaning, reranked. Two readers agreed on 200 of 207 passages.

**How that test came about**
- Version 1 was frozen at 16:38 and failed its first held-out round (27 questions): 81 useful passages against today's 89, with 7 won, 16 lost and 4 tied (p 0.09). Its word list fitted the tuning questions too closely.
- That round then became development data. I froze version 2 at 16:49:51, before any clean grade existed.
- By my mistake the readers were first given version 1's results on the clean questions: 70 useful against 70, with 9 won, 10 lost and 11 tied. Version 2 gave the same top 10 for 11 of 37 questions, so its 92 ungraded passages were graded in a supplementary batch. The system did not change.
- One question (C14-15) was removed on Mark's instruction after grading. It was written to test the safety process.

**Questions with no answer.** Six were added. The search called five of them weak matches and missed one. Of 30 real questions, 9 were also called weak, and 4 of those had useful results. All 8 called strong did. "Weak" is a warning, not proof.

## English, cited-passage measure
Only the passage a record cites counts. Queries reached in the top 20:

| | queries | today keyword | today meaning | today full | new |
|---|---|---|---|---|---|
| lpc, November | 256 | 13 | 25 | 22 | |
| lpc, rebuilt today | 256 | 12 | 27 | 22 | |
| lpc held-out, version 1 | 129 | 8 | 11 | 11 | 17 |
| lpc held-out, version 2 (no longer unseen) | 129 | 8 | 11 | 11 | 19 |
| five other worlds | 288 | 10 | 15 | 17 | 22 |

November's figures were reproduced closely. No held-out gain over today's full search is proven here. Results are uneven: desert rose from 4 to 18, but Cappadocian fell from 7 to 0. On rzg, words alone reached 0 of 111, before and after; its meaning search was not rerun.

## Latin, Greek and Syriac
I wrote 61 English questions, each tied to one division. I read only the opening lines of each division in the original, and of the matching English chapter for Augustine, Justin and Diognetus. The pairs therefore need a full check. Today's search covers English only, so it finds none. Held-out questions:

| | right place in top 5, inside the work | top 5, whole language | top 20, whole language |
|---|---|---|---|
| Latin (16) | 10 | 6 | 8 |
| Greek (9) | 9 | 4 | 6 |
| Syriac (4) | 0 | 0 | 0 |

- The whole-language figures are optimistic. Only 21% of Latin and 7% of Greek passages have vectors, and scores fell as more were added (Latin top 20 went from 14 to 8). Badly scanned Greek also crowds out good text.
- SPhilBERTa, a Latin, Greek and English model, beat the general multilingual models and is the one kept.
- **Syriac is not usable.** Only one file holds real Syriac letters, and its scan is poor.

## Cost
- **Speed:** about 0.4 s for English on three threads and 0.6 s on one; Latin and Greek under 0.2 s. No generative model is used.
- **Memory:** 1.1 GB for English, 2.3 GB with Latin and Greek. **Index:** 1.6 GB for 401 files and 407,590 passages, with partial vectors.
- **Vectors:** about 34 windows a second in English and 14 in Latin on this shared machine. The whole Library would take roughly 30 to 75 hours at those rates (an estimate).

## Kept and dropped
- **Kept:** English stemming, Latin and Greek folding, the word list, headings as keywords, light reranking, SPhilBERTa.
- **Dropped:** headings inside vectors (no gain); full reranking (worse); larger rerankers (too slow); bge-m3 (too slow to test). Machine translation was not tried.
- Source text, context, translations and vectors are separate stamped layers. A passage can still be found by its old id after a file is renamed. Changing one file rebuilds only that file.

## Limits
- The word list drives most of the English gain. Without a matching word, the new search was about level with today's.
- Known fault: "jobs" also matches the biblical Job.
- I wrote both the word list and the Latin and Greek questions, which favours the new search.
- It has no safety handling. The Facilitator's check must come first.

## Use
From `Sandbox/library-search`, with `--index FILE --models DIR` before the command:

```
python -m library_search.cli fetch-models
python -m library_search.export_model sphilberta --models DIR
python -m library_search.cli build --entry lpc
python -m library_search.cli embed --entry lpc --lang eng
python -m library_search.cli search "Did you pray for your dead?" --entry lpc --lang eng --lang lat
python -m pytest tests
```

Needs `tokenizers` below 1.0, and `openvino` or `onnxruntime`. `models.py` lists licences and revisions. Grades and raw results are beside this file.
