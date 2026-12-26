# Can we already find evidence by subject? A read-only assessment (2026-12-26)

Asked by the project lead. Inventory and diagnosis only; nothing was built, changed or generated. Counts are from the repository on this date. "Observed" and "reading" are kept apart.

## Answer

**Mostly an existing capability that was never joined, with one real gap inside it.** The subjects, the subject-to-record tags, the subject-to-passage links and a proven finder all exist. No tool puts them together. But joining them would not have helped the Donatist questions much: together they reach 9 of the 130 passages the two sides used. For a thin world the need is to run the finder we have, not to connect more lists.

## What exists

| Structure | What it holds | Reaches |
|---|---|---|
| Question Canon (Program Spec, Appendix A) | 98 approved questions; a centre and six families, four registers: 28 cells | Each world must answer or limit every cell |
| Question-Coverage repository | 129 sub-questions and their splits, 149 in all, in 17 clusters, with everyday wordings. 85 wordings carry their canon cell | The finest subject list we have |
| Canon tags on world records | 1,417 records in 12 worlds, every cell in every world | 1,281 lead to a held text; 623 give a line |
| Coverage maps | For each world and sub-question: answered, held, or nothing | 1,689 pointers to a line, in 128 texts |
| Context records | 21,454 links from a passage to a sub-question: 12,691 passages, 137 subjects | Straight to lines, across the whole Library |
| Passage seeds | Checked passages for each sub-question, four worlds (lpc, rzg, syr, alx) | 270 passages; 85 to 111 of 130 sub-questions empty in each |
| Answers sidecar | Records for each sub-question, lpc only | Records |
| Passage-finding step | Takes the sub-question list, searches a world's shelf by words and meaning, one strict reader, one gate | Lines. Run once, on lpc |
| Lexicon | 378 terms: plain meaning, the world's own word, false friends | Nothing outside its world |
| Gravities, doctrinal witnesses | 104 gravities (62 tagged to a cell), 209 witnesses (all tagged) | Say what a world cares about and answers. They frame; they do not find |

## What is not joined (observed)

1. **The passage-to-subject links were never exposed.** The Library release holds them. The lookup tool searches record sentences and ignores the links. This was the coordinator's omission in Phase 1 and in both comparisons.
2. **Four separate lists of passages by subject** (coverage maps, context records, seeds, finder runs) use the same sub-question numbers and do not know of one another.
3. **Canon cells and sub-questions meet only in 85 wordings.** Records carry the 28 cells; everything that reaches passages uses the 149 sub-questions.
4. **Records point to works more than to lines.** 794 of 1,417 tagged records give no line; in the Donatist world, 24 of all 238 records do.
5. **The lexicon is not used as search vocabulary**, though it holds the words a world used for a subject ("Deo laudes" for praise).
6. **Routing by sub-question and the passage offer** are built into the engine and are off on every live world.

## What is missing (observed)

1. **Depth on a thin shelf.** Context records name about seven passages a work, whatever its size. On the Donatist questions they offer 0 to 44 passages each, and reach 9 of the 130 used.
2. **Voices kept inside an opponent's book.** The Donatist bishops' words survive largely inside Augustine and Optatus. `voice_of`, the shelf field made for this, is empty on every real shelf. Passage-finding searches only `tradition` rows. That leaves out Optatus and the 411 acts, which are `context`. Augustine's seventeen works against the Donatists are shelved as the Donatists' own, so it would reach Petilian there, but nothing on the shelf warns that the author is the opponent.
3. **Languages.** The multilingual index covers the Donatist texts only, and was built for these tests.

## Reading

- *For a question across the Library* ("who wrote on prayer for the dead, and where?"), the capability exists: 16 to 477 linked passages for each question tested. It needs exposing.
- *For a world's own depth*, the capability exists and is proven once: on lpc, claims the sources support rose from 72% to 84% after passage-finding (`../Passage-Finding/answer-test/lpc/Report.md`). It has not been run on other worlds.
- *The works-versus-teaching gap is real but narrower than it looked.* Context records describe works because that was their brief. The subject work was done elsewhere, by others, and left beside them.

Confidence: high on what exists and is not joined, which was counted. Moderate on how much joining would help, since only the Donatist questions were measured, and those were chosen for being gaps.

## Next steps

1. Done on 2026-12-26: the lookup answers by question (`Subject-Lookup/README.md`).
2. Open: run the existing passage-finding step on a thin world. For the Donatists two rulings come first: how Augustine's books against them should be shelved, and whether the step may search an opponent's book for the world's own quoted words.
