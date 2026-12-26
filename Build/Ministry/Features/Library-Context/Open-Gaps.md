# Library-Context: open gaps

Append only. Numbers never change.

## 1. Finding held texts that disagree with a claim, automatically — unresolved (2026-12-25)

**The problem.** No method tried here reliably puts the opposing passage in front of a reader. It stays open as a future capability; it is not abandoned (project lead, 2026-12-25).

**What is known.**
- The best method so far is the first one: a reader guesses the rival view, code searches every text, a second reader confirms. On unseen audit-logged serious cases it made 12 of 34 disputes plain (`Conflict-Check.md`).
- The proof was in held, readable text in all 20 misses examined (`Conflict-Diagnosis.md`). That test could not show missing evidence.
- When the proof is in front of the reader, the reader nearly always sees it. The hard part is finding the page: the right book was shown in 75 of 88 and 76 of 90 cases, the right page in 47 and 35.
- Links between records point to disputes the records already tell: 18 of 45 recorded, 3 of 45 logged by audits (`Phase-1/Results-2.md`).
- Tried without gain: linked records beside the results, short cards to choose from, word stems, names and dates from the claim, searching the claim's own volume without a name.

**Not tried.** Meaning search across languages over the whole Library; reading the scholarship once and storing which ancient passage each page discusses; a reader free to search as often as it needs (it found more than the packet alone, 16 of 23 against 10, at about twice the tokens).

**Update, 2026-12-26.** A strong reader free to search reported 19 of 30 serious cases (`Conflict-Check.md`, "Second method"). Better than before, not proven, and still about a third missed. The gap stays open. Disputes about a text's own wording need another check, against the critical edition.

**Until then** the independent audit is the safeguard. All earlier test cases are spent; a new attempt needs new ones.

## 2. Phase 2 of the connected Library — paused (2026-12-25)

Paused by the project lead as designed. The release, its links and the lookup are kept (`Sandbox/library-release/`).

## 3. Passage-finding cannot see an opponent's book, or a later one — built, not proven with readers (2026-12-26)

**Built 2026-12-26** on `claude/library-integration`, tests first (`cic/engine/passage_finding/tests/test_testimony.py`). Finding is `net.py`: every row, with role and date as labels. Assessing is `gate.py`: the reader names one of seven kinds of testimony, a charge and an outside description kept apart as the ruling asks. Permission is `permission.py`, by the records gate's own `voicing-pair` rule. A passage a Representative may not use now ends as `evidence`, with its reasons, and is not dropped. A tradition's own writer may still charge, retell and describe in his own voice, as before. Three things are stricter than before: someone quoted in a tradition's own book must be known as one of its people; a date earlier than the book is held, because only the proposal gives it; and dates may not run past the book. On the Donatist shelf 57 rows go to the search where 7 did; gap 10 says which of them it can read.

**Not proven.** The readers' instructions changed, so the stored 95% proof no longer counts and the gate refuses to run. It needs a new proof with readers, and code now refuses any proof that did not plant a charge, a paraphrase and an editor's note passed off as testimony. The draw does not make those plants yet. The text below is the design as approved; its line numbers are of the old code.

**Verified.** Two lines in one component impose it: `cic/engine/passage_finding/net.py:23` searches only rows with role `tradition`, and `gate.py:138` accepts only those. Two more stop a later book: `net.py:27` drops a row dated outside the world's window, and `gate.py:162` fails testimony whose years miss the book's own. Nothing else in the engine stops discovery. The question lookup (`Sandbox/library-release/ask.py`) already finds such passages.

**Direction (project lead, 2026-12-26):** a book is classified by its origin, a passage found by its content, and its evidence weighed by whose testimony it keeps and how that reached us. Full text: `Build/worlds/_cross-world/LIBRARY-DECISION-LOG.md`.

**The change, approved in direction with two refinements, not built.** Keep three questions apart. No new field, index or shelf role.

1. *Can a researcher find it?* The net searches every row on the shelf, whatever its role or date, dated or not. It hands on the row's role and date as labels, never as a filter.
2. *What is it, and how far may it be trusted?* The blind reader already says who speaks. Ask one thing more, from a fixed list: the speaker's own words; their words quoted by another; their words retold; a charge or description by an outsider; an editor or scholar; cannot tell. Weigh it with the five confidence levels and the setting a proposal already has.
3. *May a Representative use it?* Only here do the world's years and voicing rules apply, as they do now: `gate.py` for the years, `voicing-pair` for the voice, `etic` until both clear.

**Two dates, never one.** The date of the testimony is the proposal's `years`, tested against the world's window. The date of the carrier is the shelf row's `date`; the edition's is `edition_date`, where given. The testimony may be older than its carrier: `gate.py:162` must allow it, and must refuse testimony younger than its carrier. A carrier with no date is searched and reported as undated.

**Indirect testimony is kept.** Words retold go forward as attributed evidence, with who retold them, and never as a quotation. They are not raised to direct testimony and not thrown away. A charge is kept as an outside view. "Cannot tell" is kept with its doubt shown. `setting.said_by` names the carrier: "Petilian, as Augustine quotes him"; "Donatists, as Augustine reports them".

**Modern scholarship, ruled 2026-12-26.** The finder may search it: for research, verification, disagreements, confidence and leads to primary evidence. It may inform scholarly apparatus and source notes, with attribution and licensing. It is never primary testimony and never brings later knowledge into a Representative's voice. This replaces the rule that scholarship is never searched (System Hub Decision Log, 2026-12-16); the rule that keeps a signposting scholar's words out of records stays. 1,865 of 2,097 outside-view rows carry no date to tell a modern scholar from an ancient writer, so the reader's "editor or scholar" does that work.

**Are the existing parts enough?**

| Part | Enough? |
|---|---|
| Speaker in context records | For finding, yes: every passage names one. For kind of testimony, no: 4,196 of 13,752 do not say if words are quoted or retold. A reader must settle the ones used |
| Speaker's tradition | Not a field, and none is needed. A quote record already ties a speaker (`speaker_or_author`) to a world (`world_id`), and a reader approved it |
| `voice_of` | Yes, for its own job: whose voice the book speaks in. It says nothing of people quoted |
| `PAIRS.yaml`, `documented_exchange` | Yes in design, empty in fact. Without them no opponent's book can be voiced |
| `voicing-pair` | Sound for a book. It does not see whether the cited passage is a quotation or the opponent's own charge. The reader is the only guard for that |
| The 95% proof | Not yet. It draws on a world's own reviewed quotes; the Donatists have 5. It also has no planted charge passed off as testimony |

**Regression tests to build.** The cases are existing evidence. Code tests feed the gate a fixed reader's reply; the last line needs readers.

| Covers | Case | Must happen |
|---|---|---|
| Direct testimony | A Donatist sermon or martyr account (`monumenta-vetera-donatistarum_migne-pl8.txt`); Pelagius to Demetrias | goes forward as now; Latin Pastoral's finds all kept |
| Quotation kept by an opponent | Petilian on free will and on Pilate (`npnf104_augustine-anti-manichaean-anti-donatist.xml` 17458, 17638); Gaudentius (`LW-00280/p8`); Pelagius (`LW-00449/p2`), Coelestius (`LW-00449/p6`), Julian (`LW-00442/p1`) | found; quoted; carrier named; `etic` until the pair and the exchange are ruled |
| Opponent's paraphrase | Augustine telling Gaudentius what the Donatists complain of (`augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt` 76784) | kept as retold; refused as a quotation |
| Charge given as testimony | Augustine's own words on the Donatist shelf (23 passages) | never Donatist testimony; kept as an outside view |
| Later book, earlier testimony | Melito, as Eusebius quotes him (`LW-00176/p4`) | found though the book is later; the testimony's years are tested, not the book's |
| Editor taken for a speaker | Monceaux; an editor's note in Petschenig | labelled editor or scholar; refused as testimony |
| Uncertain attribution | The Isaac passage headed Marculus (`monumenta-vetera-donatistarum_migne-pl8.txt` 1758); the reply to Fulgentius, printed as not Augustine's | the doubt is carried; no name is made certain |
| Later knowledge in an earlier world | Testimony whose own years fall after the world's window | a researcher finds it; the gate refuses it to the Representative |
| Shelving | Change a row's role | what may be done with a passage changes; whether it is found does not. The 427 Donatist links are the baseline |
| *With readers, needs approval* | The 95% proof with planted charges, paraphrases and editors' notes; Tyconius without his "non" (`tyconius_liber-regularum_burkitt1894.txt` 8141-8143); Pilate's wish, English against Latin | the reader catches them |

**What code may do, and what a person or an independent reader must.**

| Code | Independent reader | Project lead |
|---|---|---|
| Search every row and label it; hold the gate's rules; propose `voice_of` where one shelf claims the work; run the shelf scan; carry a role change already approved | Who speaks, and whether quoted, retold or charged; whether a claim fits the passage | Shelf corrections; which traditions knew one another; which works were part of the exchange; Frozen or live changes |

## 4. Similar shelving on other shelves — paused (2026-12-26)

29 rows on eight shelves look like the Donatist fault: `Subject-Lookup/suspected-shelving.csv`. The coordinator's reading, not a ruling. Paused by the project lead until gap 3 is settled. The scan can miss others.

## 5. `voice_of` was never filled — open (2026-12-26)

144 rows have one documented answer: `Subject-Lookup/voice_of-proposals.csv`, none resting on a suspected shelf. Proposed, not approved. 220 `voicing-pair` findings are waived until 2027-03-15 in `engine/m9/enforce.py`: don 95, gallic 55, alx 41, cappadocian 18, hal 10, pahc 1. Filling the field does not clear them alone: each also needs its pair and its exchange ruled.

## 6. Founding questions with no passage link — open (2026-12-26)

20 of 98. Seven can be linked by id, one after a look; thirteen need a person's one-line choice. Table: `Subject-Lookup/Shelving.md`. None linked.

## 7. Links are thin inside a world — open (2026-12-26)

A context record names about seven passages a work, however long. The lookup reaches 9 of the 130 passages the Donatist comparison used. Multilingual search, asked the same questions plainly, showed 7 of the 130, and found two Carthage passages nothing else did. In the Donatist comparison half of the logged faults were retrieval: the text was held and not used.

## 8. Work already built that may lean on an opponent — not examined (2026-12-26)

- *Donatist records.* 73 cite at least one of 13 Augustine source records; 56 of them speak in the world's own voice, and 12 of the 73 cite nothing else. Many rightly cite Donatist words he quotes. Nobody has checked which rest on his own charge. When their sources are tied to shelf rows, the `voicing-pair` count will rise; that is the check working.
- *Two other built worlds* have a suspected row on their shelf: gallic (3) and hal (1).
- *Briefs and stories* on Pelagianism, Novatianism and Priscillianism may have counted opponents' books as "their own sources". Not checked.
- *Conversations:* no live package changed. The lookup is connected to no product.
- *Donatist quote records* on Donatus and Emeritus are drafts whose Latin was not found by a plain search of the scan. Re-check before use.

## 9. Passage-finding: what more books on the shelf do to the twenty — open (2026-12-26)

The net still hands on twenty passages for a question, now drawn from every row. Outside books may push out a passage of the tradition's own that the old net showed. The 19 passages the Latin Pastoral run accepted still pass on dates and permission, but nobody has measured whether the wider net still shows them. Code alone can: cast the old and new nets for that world and compare. Do it before the first production run.

## 10. Passage-finding still cannot read Latin, or a file whose rows name no divisions — open (2026-12-26)

Gap 3 said nothing else stops discovery. Two other rules in `search/lens.py` do. It reads English passages only. And where a file has several rows, it skips every passage no row claims by division. The Donatist documents in Migne PL 8 fall to both, and Petschenig's edition, where Augustine retells the complaints put to Gaudentius, is in Latin. So the approved change opens the English volumes and not these. `net.json` now names the rows it could not reach (`unreached_rows`). The multilingual search reads Latin (`Sandbox/library-search`); joining it is a design choice for the project lead.
