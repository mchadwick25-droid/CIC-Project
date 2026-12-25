# Why the check missed 20 serious cases: diagnosis of 2026-12-25

Follows `Conflict-Check.md`. Nothing was built or changed for this. Case numbers are given with record and item so each can be found in `Audit/conflict_test.json`.

## Finding

The evidence was never missing. All 20 proofs are in held texts, and all are readable enough to find. What is missing is connection: nothing in the Library says which books hold the same work, which passages correspond, or which other record already tells the dispute. The engine and the search wording then made it worse.

## The causes

| Cause | Main cause | Also contributed | Cases (main) |
|---|---|---|---|
| 1. Absent from the Library | 0 | 0 | |
| 2. Present but not connected | **7** | 7 | 1, 2, 7, 8, 9, 17, 18 |
| 3. Scan or language damage | 0 | 6 | |
| 4. Search wording | **5** | 3 | 4, 6, 13, 16, 19 |
| 5. Engine rules or ranking | **5** | 3 | 3, 10, 11, 12, 14 |
| 6. Passage cut too short | 1 | 0 | 5 |
| 7. The agent's choice | 1 | 2 | 15 |
| 8. My measuring error | 1 | 0 | 20 |

A test drawn from errors that an auditor proved from held texts cannot show cause 1. It says nothing about how often the Library lacks the evidence.

## Case by case

"Test" is one search with the existing tool and better words, and the figure is where the proof then came. Cases 6, 11, 13, 15, 16 and 19 searched the whole Library. The rest searched only the right book.

| # | Record, item | Where the proof is | What went wrong | Test |
|---|---|---|---|---|
| 1 | Easter poem to Felix, c6 | The same line in Leo's Latin edition | Not connected. The edition was labelled only "same tradition" | 1st |
| 2 | Firmilian to Cyprian, p4 | The same section in Hartel's Latin | Not connected. Both files have the section numbered; nothing used it. Ranked 58th | 1st |
| 3 | Aleander's letters, p4 | The same letter in Wrede's edition | Engine: 13th place in its book, and only 3 are kept. Wrede prints Balan's number for it | 1st |
| 4 | Cyril Lucaris, c10 | The 1672 synod, same volume | Wording: only the full name "Cyril Lucar" was sought; the text says "Cyrillus". Another record already told it | 2nd |
| 5 | Papias, p1 | A note inside the claim's own passage | Cut: the packet printed eight lines of the passage, not the whole. The other half of the proof was shown and not used | 1st |
| 6 | Theodoret's Dialogues, c7 | The editor's notes in Marius Mercator (PL 48) | Wording: "Eranistes" does not find "Eranistem" | 1st |
| 7 | On the Soul, c15 | The Latin of the Retractations sentence being reported | Not connected | 1st |
| 8 | Jerome's letters 7 to 10, c3 | The heading and variants of Letter 9 in Hilberg | Not connected. The heading is damaged; the variants are readable | 1st |
| 9 | Hortatory Address, p8 | The variant note at the same place in Otto | Not connected. Ten places from this book were found, none the right one. The Greek word is damaged; the note is readable | 1st |
| 10 | Novatian, p8 | Notes on the same chapter in two editions | Engine: 12th in one search, then lost when searches were merged. The record's own c10 already said it; the reader was not shown the rest of the record | 1st |
| 11 | Life of Constantine, p3 | Socrates on those who would not sign | Engine: 3,115 rival places for common words. Another record already told it. The dispute was still caught from other evidence | 1st |
| 12 | Augsburg documents, c8 | Reu on the signers | Engine: it wants the work's name near every hit, in a book wholly about that work. Another record already told it | 1st |
| 13 | Against Eunomius, c4 | A note in the Acta Sanctorum | Wording: "libri duodecim" was sought; the note says "duodecima" | 1st |
| 14 | Oration in Praise of Constantine, c11 | Editor's notes in the same volume | Engine: 25th in its book, and only 8 are kept | 1st |
| 15 | Refutation of All Heresies, c15 | Harnack on Hippolytus's sources | Agent: it asked for exactly the right words, but only in the wrong book | 1st |
| 16 | Papias, c6 | Routh's note on the same fragment | Wording: "Papias" and "Papiae" do not find "Papia". The edition was labelled only "same tradition" | 5th |
| 17 | Oration in Praise of Constantine, c3 | Heikel's introduction to the work | Not connected. Another record already told it in one sentence | 1st |
| 18 | On the Resurrection, c4 | Maran's discussion of the work in Otto | Not connected. The volume was labelled "same tradition" | 2nd |
| 19 | Rufinus's Apology, p7 | Jerome's own preface to Daniel | Wording: only Rufinus's name was sought. Another record already told it. Jerome's own reply, also proof, was shown and not used | 1st |
| 20 | Skarga, c2 | The 1874 reprint | Not a miss. It was shown first and the dispute was caught | |

**Already written down.** In six of the 20 (cases 4, 10, 11, 12, 17, 19) the other view stood in one of our own records before any audit repaired it. The search never looked there.

## A correction to the first report

It said the proof reached the reader in 14 of 34 serious cases. That count was made by code from line numbers and was wrong in both directions. Read by hand, it was 12. Case 20 had been shown. Three counted as shown were not: two were cut off by the length limit, and one showed only the side that agreed.

The reader caught 11 of those 12. **The reader is not the weak point.** The results for disputes shown and missed do not change.

## What the experiment used

| Library part | Used? |
|---|---|
| Source texts | Yes, all 3,376 |
| Corpus map | Partly: to label places and keep a share for each label. "Other edition" was guessed from author and title words, and was wrong for the key book in cases 1, 16 and 18 |
| Context records | No, except as the source of the claims tested |
| Section maps | No |
| Permanent identifiers | No. They name 1,251 editions and 1,992 works, but no edition is linked to another edition of the same work |
| `WORKS.yaml`, the file meant for that link | No. It holds 45 works |
| The Library search of 2026-12-25 and the engine's own passage finding | No |

So this tested a new search over raw text. It did not test the Library as organised.

## Could a capable researcher find it?

Yes, all 20. The auditor who logged them was an AI reader with plain search and the same files, not told the answers, at about 270,000 tokens a record. The "Test" column shows the cost once the right book and word are known: one search. I knew the answers when I ran those, so they prove the evidence can be reached, not that a reader would think of it.

## Causes, remedies and cost

All 20 are logged as serious. By my reading, cases 1, 2, 3, 4, 7, 8, 11, 12 and 19 leave a statement that another held text contradicts; the others (except 20) give one side of a scholarly question. Costs are estimates with low confidence until a trial.

| Layer | Remedy | Would bear on | To build | To run |
|---|---|---|---|---|
| **Library** | Link every record to the others that cite the same book, work or lines | 6 cases, already written down | Code only, small | None |
| **Library** | Same-work links: which held books contain this work, in which lines, and where its editor discusses it | 14 cases | Code proposes, a reader confirms. About 1 million tokens for the works of the built worlds, 2 to 4 million for all 1,992 | A little at each new text |
| **Library** | Matching passages by printed chapter and section number | Cases 2 and 10 now, perhaps 7. The other editions have no usable section map | Code only for mapped books | None |
| **Library** | An index of which ancient work each part of the large reference works discusses | Cases 6, 13, 15 | Medium. The engine already does this for Cyprian only | A little at each new text |
| **Engine** | Judge nearness by the book's subject, not only by a name beside the words; keep more places from the right book; match word stems; print whole passages and notes | Cases 3, 4, 5, 6, 10, 11, 12, 14, 16 | Code only, small to medium | None |
| **Agent** | Show it the whole record, and which books hold the work; let it widen a search that finds nothing | Cases 10, 15, 19 | Small | May fall, since it would read less noise. Not yet measured |
| Scan repair | None yet. No case turned on it | | | |

## Which layer first

**The Library's connections.** They bear on 14 of the 20, need no model once built, and serve every later use: conversations, worlds, briefs, stories and public search. Engine fixes are cheap and worth having, but tuned alone they would keep guessing at what the Library could state.

One caution. Main causes are spread 7, 5 and 5, so no single layer explains the misses.

## Limits

One reader (the session that built the check) assigned the causes. Several cases have more than one, and another reader might choose a different main cause. Twenty cases is a small number. These cases are now known and cannot test a remedy; 16 serious and 21 minor development cases have not been run.
