# don: record-talk sweep, reading bar for the touched fields (regate), review round 1

- World: don
- Reviewer: Opus
- Date: 2026-12-17
- Cycle reset: the regate rewrites are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
- Subject: the 24 field(s) rewritten in commit f8094e2d (`git show HEAD -- records/don/`), each compared old (HEAD^) against new (HEAD), and the table under "## Reading bar for the fields the sweep touched (regate), 2026-12-17" in `Build/Ministry/Features/Horizon-Guard/sweep/record-talk/don.md`.
- Verdict: **REVISE**

## Checks run

1. `PYTHONPATH=. python3 -m engine.m10.cli regate don --base origin/main` prints `regate don: PASS`. Every note it prints is a field unchanged from the base.
2. `rt_hits.py don` (the sweep's record-talk scan) prints `TOTAL 0`.
3. `PYTHONPATH=. python3 -m engine.m10.cli records don` prints `records don: PASS`.
4. Each rewritten field was compared with its HEAD^ text for (a) lost or changed claims, names, dates, numbers, qualifications and honest limits; (b) added material; (c) voice, fluency and flattening; (d) record-talk, false absence and out-of-window writers. Every replacement text below was scored with `engine.m7.turn_readability.score_turn`.

## Field verdicts

| record | field | verdict | note |
|---|---|---|---|
| `don.contested.maximianist-reception` | claim | REVISE | Finding 1. The "sign that" link is cut, so the proposition changes; two pronouns are unclear. |
| `don.contested.refusal-against-recourse` | claim | REVISE | Finding 2. "naming it meant closing it" reverses the old sense of "require". |
| `don.dw.how-we-read-and-heard` | positions[1] | PASS | Combative, single-subject, two visible churches, hated not favored: all kept. |
| `don.dw.hypocrites-and-those-who-left` | positions[0] | PASS | Same claim. |
| `don.dw.hypocrites-and-those-who-left` | positions[4] | PASS | "Only inside the story told against her" keeps the limit. |
| `don.dw.silver-and-the-goods-of-the-poor` | positions[0] | PASS | Four hundred pieces, Carthaginian laywoman, oath, consular hearing kept. |
| `don.dw.silver-and-the-goods-of-the-poor` | positions[2] | PASS | Same claim. |
| `don.dw.the-books-they-came-for` | positions[2] | PASS | Three centuries and the unbroken line of ordaining hands kept. |
| `don.dw.the-emperor-and-the-church` | positions[3] | PASS | 313, basilicas, breakaway party, "openly" kept. The repeated "We did so" works as the world's own litany. |
| `don.dw.the-line-we-actually-drew` | positions[2] | PASS | Same claim. |
| `don.dw.washed-for-the-first-time` | positions[3] | PASS | Same claim. |
| `don.dw.what-belonging-cost` | positions[0] | PASS | Buildings, clergy, edict, graded fines, ten pounds of silver kept. See optional note 1. |
| `don.dw.what-belonging-cost` | positions[2] | PASS | "Names no one" and "gives no number" kept. See optional note 2. |
| `don.dw.what-we-argued-among-ourselves` | positions[0] | PASS | Both quarrels, Bagai and Tyconius kept. |
| `don.dw.what-we-did-with-the-power-we-had` | positions[0] | PASS | Court transcript, founding generation, "because it was true" kept. |
| `don.dw.what-we-did-with-the-power-we-had` | positions[4] | PASS | Same limit. |
| `don.dw.what-we-never-settled` | positions[0] | PASS | Same claim and limit. |
| `don.dw.what-we-never-settled` | positions[1] | PASS | "We appear to" hedge kept. |
| `don.dw.who-decides-a-disputed-case` | positions[1] | PASS | Cirta, Cebarsussi, Bagai, 411 transcript kept. |
| `don.dw.who-decides-a-disputed-case` | positions[2] | PASS | Order of day, mandate, persons, cause kept. |
| `don.dw.who-decides-a-disputed-case` | positions[4] | PASS | Same claim. |
| `don.dw.who-jesus-was-among-us` | positions[1] | PASS | Same image: Christ condemned before lawful authority, the judge's chair refused. |
| `don.dw.written-by-our-opponents` | positions[0] | PASS | Same claim. |
| `don.dw.written-by-our-opponents` | positions[2] | PASS | "Epigraphic" is glossed correctly as cut in stone; the closing line keeps its edge. |

## Findings (blocking)

**Finding 1. `don.contested.maximianist-reception` claim.** (a) The old proposition was that the reception without re-ordination or re-baptism *is a decisive sign that* the two bodies shared one formation pattern, and so *proof* they were never distinct communions. The new text says "That is a decisive sign." and then states the shared pattern and the single communion as two bare facts. The sign is left without an object, and the claim's inference becomes plain assertion. Two pronouns also slip: "when they returned" can be read as the Primianists returning, and "It was more than a point of shame" has no clear subject. Replacement:

> The Primianists were the main Donatist party. When Maximianist clergy came back, the Primianists took them in. They did not repeat the ordination or the baptism. That is a decisive sign that the two Donatist bodies shared one pattern of formation all along. It proves they were never truly separate communions. It was more than a point of shame in debate that Augustine happened to use.

Score: FK 7.3, FRE 62.4.

**Finding 2. `don.contested.refusal-against-recourse` claim.** (a) The old last sentence was "naming it was never thought to require closing it": naming the gap did not oblige anyone to close it. The new "Nobody thought that naming it meant closing it" says that naming did not amount to closing, which is a different claim. "Nobody" also widens "was never thought" to every person, and "under the same conviction" loosens "inside the same conviction", the record's own image of the exceptions held inside the refusal. Everything else (313, Constantine, 361, Julian, the basilicas, the 390s laws, the Maximianists, "not opportunism all along") is kept. Replacement, the drafter's text with the last two sentences restored:

> We turned to imperial and proconsular machinery three times. In 313 we petitioned Constantine. In 361 we petitioned Julian to give back our seized church buildings. In the 390s we used laws against heretics that already existed. We aimed them at our own Maximianist dissidents. We name these three turns. We do not deny them. They are exceptions inside a principled refusal. They do not show that the refusal was opportunism all along. We held the gap in the open, inside the same conviction. Naming it was never thought to require closing it.

Score: FK 6.8, FRE 60.8.

## Optional notes (not blocking)

1. `don.dw.what-belonging-cost` positions[0]: "the institutional cost is told ... It lists" makes the cost do the listing. "That side lists confiscated buildings, exiled clergy and an edict of unity." points to the state's side (FK 6.7, FRE 63.6).
2. `don.dw.what-belonging-cost` positions[2]: after "Kin search the dead ...", "It names no one" points back to the sermon across a sentence. "In it, kin search the dead for each other after the Carthage massacre. The sermon names no one. It gives no number." makes that clear (FK 5.3, FRE 70.7).

Verdict: REVISE
