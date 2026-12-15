# Reading-card pilot, stage 1 gate: report (2026-12-14)

The question: "What did they believe about salvation?" The world: lpc. The signposts: Benson, *Cyprian* (1897), and Duchesne, *Histoire ancienne de l'Église*, tome 1, chapter XX (1907). Both are dated (before 1930). The design is in `Design.md`. The data behind every figure is in `gate-data/`. The code: the lead finder in `Sandbox/answering-library/lead_finder/`; the card stage in `Archive/Superseded-Engine-Code/reading-cards-2026-12-15/` (Decision-Log entry 85). Mark's page, with nine card/passage pairs: https://claude.ai/artifact/6CnRB8tzkeiqVHbgudTp5W

**Verdict: the chain works end to end, but the gate does not meet its lines.** Card accuracy is far below the line, the search lift is small, and the cost per passage is about five times the design's estimate. Stage 2 is Mark's call. It is not recommended as written; see "What stage 2 would need" at the end.

## 1. Find: the scholar's sections

- The shelf was segmented fresh (401 files, 407,590 passages).
- Benson: 114 sections scored by salvation-term hits per thousand words. The rule was fixed before scoring: at least twice the median rate (median 4.4) and at least 8 hits. It chose 15 sections: grace (*To Donatus*), the lapsed and their restoration, the decision on the lapsed, *On the Lapsed*, almsgiving, the age of baptism, and the baptism controversy. `gate-data/sections.json` lists all 114 sections with their scores.
- Duchesne: chapter XX is the edition's only division on Cyprian, so it was taken whole.

## 2. Extract and resolve: the leads

| | Count |
|---|---:|
| Citations read in the chosen sections (Benson 247, Duchesne 24) | 271 |
| Number unreadable in the OCR | 32 |
| No number after the work's name | 6 |
| Citation groups (one citation can name several letters) | 254 |
| Resolved to a vendored passage on lpc's shelf | 241 |
| Too coarse: a whole letter of more than 4,000 words, no section | 7 |
| No such division in the edition (e.g. "Ep. XXX, 8"; letter 30 has no section 8) | 4 |
| Another author's letter (Augustine) | 2 |
| Distinct primary targets | 173 (130 at section level, 43 whole letters) |

29 numbers were read with an OCR repair (l→1, o→0, "i"→1). Six bare "c. N" references took the work named just above them; two of those six pointed to the wrong work (one "c. 7" was *To Demetrian*, not *On the Lapsed*). The verifier caught both. Known extractor misses: Benson's footnotes print *On Works and Alms* seven times as "De 0. et E." in the chosen sections, and the pattern did not read them.

**The wrong-work guard.** Letters resolve only inside the Hartel letters file. Pontius resolves only inside ANF 5's div iv.iii, never the volume's other works. No stored card failed the same-work check.

## 3. Verify: does the passage hold what it is cited for?

Ten Sonnet readers checked every lead against its passage, with the scholar's whole printed page. They also tagged the C4 sub-questions each passage itself bears on. They saw sub-question labels only, never the visitor wordings.

| Lead verdicts | |
|---|---:|
| holds | 204 |
| partly | 16 |
| does not hold | 34 |
| unclear | 6 |

- Targets kept: **118 of 173**. Dropped: 18 where no lead holds, 37 where the passage bears on no salvation sub-question.
- Typical "does not hold": the footnote's number points to a different section than the point it supports (Benson's "Ep. 69. 3" for a point that sits in 69.6). Other cases are Benson's own misreadings, or the OCR's.
- 8 kept targets are cited by both scholars. Whether they frame them differently was not read at the gate, so no `contested_claim` candidate is offered.

## 4. Cards

- **Passages: 124 cited (the true count, inside the 50–150 expected) and 98 neighbors, 222 cards stored.** 245 were drafted. 23 were dropped: they were bare letter-title lines ("letter 18") that the window wrongly treated as neighbors. The selection code now excludes them, and those cards are discarded, not repaired.
- Code writes the facts about the file: work, division, file, lines, and the English counterpart. For a letter, that is ANF 5 at letter level only, matched through ANF's own Oxford-number notes. Pontius is located in the ANF English. His Latin, in Hartel's opera spuria scan, is not located by section, because the scan carries no reliable section marks.
- Median card length: 154 words.

**The script check, on every card:**

| Status | Cards | Meaning |
|---|---:|---|
| ok | 9 | no fault |
| form | 148 | only form faults; indexed |
| flagged | 65 | a name, date or number not traced to the window, or a perspective lead that is not the passage's; kept out of the index |

- The 1–2 sentence rule for "what it says" was broken on 211 of 222 cards: the writers wrote 3 to 6 short sentences. Only 5 went past the 60-word cap.
- 8 cards put another passage's lead, or a mangled lead id, in "perspective".
- Most flags are translation spellings the check does not accept: Korah/Core, Noah/Noe, Easter/Pascha, Arles/Arelate. Others are ordinals with no Latin numeral next to them.

## 5. The independent re-read (Opus, random tenth: 23 cards)

| | Cards | Share |
|---|---:|---:|
| Free of tier 1 and 2 errors | 16 | 70% |
| With a tier 1 error | 5 | 22% |
| With a tier 2 error only | 2 | 9% |
| Pass line | | 95% free, tier 1 under 2% |

**Fails.** The tier 1 errors are small added characterizations, not invented events:
- "a fellow bishop" (Quintus is only "frater" in the window);
- "a friend" (Donatus is only "tu");
- "the text breaks off mid-word" (it is an OCR question mark);
- "an imagined opponent" (Cyprian ties the view to real colleagues);
- a miscount of scripture citations.

The tier 2 errors are misuse guards not named: one card fails to warn that Cyprian's account of his own withdrawal is not neutral, and another fails to warn that a council ruling bound no other church.

**The script and the reader catch different faults.** 8 of the 9 script-flagged cards in the sample read clean. All 7 cards with reader errors had passed the name check, or failed it only on form. The name check cannot see a wrong characterization. Visitor questions fit the passage on 20 of 23 cards, and partly on 3.

## 6. Against curated records

23 card/record pairs overlap (lines cited by a record fall inside a carded passage). The Opus reader's first reply left one pair out. The import refused it, and the pair was read again.

| Verdict | Pairs |
|---|---:|
| agree | 14 |
| card misses a guard the record holds | 8 |
| different focus | 1 |
| card contradicts the record | 0 |

The misses follow a pattern. A card's visitor question invites the very misuse the record guards against, such as "Could a deacon take part in readmitting someone?" beside a record that forbids saying a deacon absolved. Or the card leaves out the record's guard, such as the unnamed sister being named, or the "brightness" being supplied. The records win, and nothing was written into either.

## 7. The search check

There are two lpc indexes from the same segmenter output: plain text only, and with the card column. The card column holds the 157 cards with no fact fault, and it is never source text. The queries are the 21 visitor wordings of C4 sub-questions that have gate passages, ranked by the bench's own BM25.

| Gold set | Cases | Plain, top 20 | With cards, top 20 |
|---|---:|---:|---:|
| Gate passages the verifier tied to the sub-question | 21 | 0% | 10% (2 of 21) |
| Passages the C4 curated records cite (bench gold) | 15 | 0% | 0% |

- "Is baptism needed to be saved?" now finds a gate passage at rank 1, with 4 in the top 20. "What did you tell someone who kept falling into the same sin?" finds one at rank 19. Nothing else reaches the top 20.
- Pass line: 30%. **Fails, by far.** Most gate passages are Latin, so visitor English can reach them only through a card. With 157 cards among 103,066 passages, the long English translations and studies win the BM25 ranking.
- Note: today's lpc index holds 103,066 passages in 113 files. The 2% bench index held 116,116 in 112, so the shelf and segmenter have moved since November.

## 8. Pass lines

| Measure | Gate figure | Line | |
|---|---|---|---|
| Search from visitor words, top 20 | 10% gate gold; 0% record gold | 30% | fails |
| Card accuracy | 70% free of tier 1–2; tier 1 22% (23 read) | 95%; under 2% | fails |
| Right passage, right place | not measured at the gate (no held-out reader pass) | 3 of top 5 | — |
| New coverage | not measurable: no C4 sub-question is among lpc's 29 empty ones (C4.S6 has a usable seed) | half of 29 | — |

## 9. Cost (no metered spend)

Subagent tokens, as the harness reports them (each turn's whole context, summed):

| Step | Tokens | Per unit |
|---|---:|---|
| Verify (10 Sonnet readers) | 899,175 | 5,198 per target; 7,251 per cited passage carded |
| Cards (8 Sonnet writers) | 771,595 | 3,149 per card drafted |
| Re-read (Opus) | 72,285 | 3,143 per card read |
| Record comparison (Opus) | 61,251 | 2,663 per pair |
| **Total subagents** | **1,804,306** | **8,128 per stored card, all in** |

The main thread's own tokens are not counted here. The design estimated about 600 tokens per passage. Drafting alone measured 3,149, about five times that. At that rate, stage 2's 2,000–4,000 passages would cost about 6–13M tokens for drafting, plus the reviews, against the design's 1.5–3M.

## 10. The PM thread's caution (Mark's rule: the Representative speaks only within their time and tradition)

**(a) Which card fields could ever reach a voice.** At the gate, none: no production turn, package or record reads a card. In a future build, only these fields are candidates to reach a reader or voice: who speaks, stance, what it says, what it is doing, must not be used for, and read with. The visitor questions sit in the search column only. Perspective is etic, build-time only: it is never indexed, never in the search column, and is named and dated.

**(b) Later knowledge in voice-reachable fields.** I scanned all 222 cards for later councils, movements, scholars, "modern", "today" and dates. Nothing later than lpc's window was found. Two findings, reported and not fixed:
- 24 Sententiae cards say "the council of 1 September 256". The year is not in the Latin passage. It came from the work title the gate's own code wrote into the header ("Opinions of the Bishops at the council of 1 September 256"), which the script check then accepted as supplied text. That is a code-supplied fact passing as source, even though the date is inside the world's window.
- 2 cards use "today" in a misuse guard ("not a general account of who may use church baptism today"). These are guard lines, not claims, but they speak from the present.

**(c) Editors' notes.** Passages are cut clean. 295 editors' notes (ANF endnotes, Hartel's apparatus) lie inside the raw byte spans of carded passages. A six-word probe of each found none of their text in any passage, and no card sits on a notes division. The cards' windows and letter openings use the same clean passages.

## What stage 2 would need, if Mark wants it to run

These are not changes made here. Each is a choice for Mark.
- A card-accuracy step the script cannot replace: the tier 1 faults are characterizations, so a second reader, or a narrower card (drop stance, keep the speaker as the text names them), would have to bring tier 1 down from 22%.
- A rule for "what it says" by words, not sentences, or writers held to 2 sentences.
- Work headers carry no fact that is not in the edition's own title.
- A cost decision: at about 3,100–8,100 tokens a passage, 2,000–4,000 passages is a large share of the weekly allowance.
- For search: cards on every passage of a work, not a scattered 157, before the 30% line can be read fairly.
