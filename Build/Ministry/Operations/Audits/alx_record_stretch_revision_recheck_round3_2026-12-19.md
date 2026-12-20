Review round 3 (final, targeted recheck), alx record stretch revision, 2026-12-19

Reviewer: independent Opus review, round 3 (final), targeted recheck of the diff from 0c7ddcc7 to a1d43e03

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking)

Scope: `git diff 0c7ddcc7 a1d43e03 -- records/alx` (same as the alx part of `/home/claude/work/review/round3.diff`). Changed files: alx.dw.councils, alx.dw.empire, alx.dw.god, alx.dw.original-sin, alx.term.psyche, alx.source.athanasius-contra-gentes. Each was read whole after reading the hunks.

## Per-item table

| Item | Record | Checked against | Result |
|---|---|---|---|
| A (round 2 note 1) | alx.dw.empire `positions[2]` | Round 2 finding 1 fix text; Socrates I.8 locus | Applied word for word. The "yet" clause ("he still sent Athanasius away to Gaul") stays the voice's own. Apologia contra Arianos 87 and Festal Index VIII support it: "the Emperor ... suddenly condemned him to exile, and he set out ... to Gaul" (npnf204 64149-64154). Sound. |
| A (round 2 note 2) | alx.dw.god `positions[1]` | Round 2 finding 2 fix text; De Principiis Preface 4 (anf04 22481-22483) | Applied word for word. Now agrees with `text`. Sound. |
| A (round 2 note 3) | alx.term.psyche `divergence_note` | Round 2 finding 3 | Trailing space removed. Sound. |
| A (round 2 note 4) | alx.dw.councils `positions[2]` | Round 2 finding 4 fix text; De Decretis 25 (npnf204 28363-28367); Ad Afros 1-2 (60505-60575) | Not applied as the round 2 disposition says. The wording differs from the reviewer's fix. The applied wording is sound (finding 1 covers the disposition record). |
| B | alx.dw.councils `use_note.means` | Old three sentences; Socrates I.8 locus | "at Nicaea, where later tellers say the emperor called them and backed them": the claim is still credited to later tellers. "where" reads a little oddly ("called them" there means called them to Nicaea), but nothing new is claimed. Sound. |
| B | alx.dw.empire `use_note.means` | Festal Index, npnf204 64140-64187, 64351-64370, 64421-64434, 64445-64452 | Same claim as before; the count is not widened. The cited headnotes give five episodes: VIII "condemned him to exile ... to Gaul"; XI "he fled from the Church of Theonas"; XXVIII-XXIX "he escaped ... Athanasius, the Bishop, had fled"; XXXV "he [Athan.] left the city at once, and went up to the Thebais"; XXXVII "withdrew ... to the garden of the new river". The relative clause attaches to Athanasius. "show" for "tell of" adds no strength the notes lack. Sound. |
| B | alx.dw.god `use_note.means` | Old three sentences | Shape only; each "whose" attaches to God. Sound. |
| B | alx.dw.original-sin `use_note.means` | Old three sentences | Shape only; the three that-clauses stay under "This witness says". Sound. |
| B | alx.term.psyche `use_note.means` | Old two sentences | Shape only (semicolon). Sound. |
| C | alx.dw.god `text` | De Principiis I.1.6, anf04 lines 22788-22799 | "show how great the source of the light is" is closer to Origen than the old wording: "we can reflect how great is the supply and source of the light of the body". Sound. |
| D | (syr only) | n/a | n/a |
| E | (syr only) | n/a | n/a |
| F | alx.source.athanasius-contra-gentes `shelf_row` | `cic/corpus-map/alexandria-catechetical.yaml` lines 133-200 | The row exists, and only once across all corpus-map files: `work: Against the Heathen (Contra Gentes)`, `author: athanasius`, `locus: div1 6`, `source_file: npnf204_athanasius-select-works-letters.xml`, `role: tradition`. It names the same work and file. Its locus_ids include vi.ii.ii.i to vi.ii.ii.v. The record's cited §§31-34 (npnf204 14271-14449) sit in vi.ii.ii.ii to vi.ii.ii.v (div4 at 14261 and 14413), and the div1 "Against the Heathen. (Contra Gentes.)" opens at line 12061. Sound. |

## Findings

1. alx.dw.councils, `positions[2]`. NON-BLOCKING (audit trail, not record content).
   Record now: "Athanasius and the bishops of Egypt wrote that the whole world had agreed to Nicaea. Athanasius also said its words came from the fathers and were not new."
   Round 2 fix as worded: "... had agreed to Nicaea. In another work Athanasius said its words were received from the fathers, not invented."
   Round 2 disposition: "The four non-blocking findings are wording only and were applied as the reviewer worded them".
   Source: De Decretis 25 (`cic/texts/npnf204_athanasius-select-works-letters.xml` lines 28363-28367): "But next that they did not invent them for themselves (since this is one of their excuses), but spoke what they had received from their predecessors". Ad Afros 1 (60505-60575): "To that council, accordingly, the whole world has long ago agreed".
   Why: the applied wording fixes the round 2 problem ("He" now reads "Athanasius"), and it is true to De Decretis 25: "came from the fathers" for "received from their predecessors", and "were not new" for "did not invent them". "also" does not tie the second claim to the same letter. The record is sound. The round 2 disposition is not: it says the fix was applied as the reviewer worded it, and it was not.
   Fix: either leave the record as it stands and correct the round 2 disposition to say this note was applied in different words, or apply the round 2 wording. Neither choice changes substance.

## What was searched

- Diff: `git diff 0c7ddcc7 a1d43e03 -- records/alx`. Read whole: alx.dw.councils, alx.dw.empire, alx.dw.god, alx.dw.original-sin, alx.term.psyche, alx.source.athanasius-contra-gentes. Read: the round 2 alx recheck and its disposition.
- Loci opened: npnf204 De Decretis 25 and 27 (28355-28370, 28695-28720); Ad Afros heading and 1-2 (60495-60580); Festal Index VII-XII, XXVIII-XXX, XXXV-XLI (64130-64190, 64345-64375, 64415-64495); anf04 De Principiis I.1.1 and I.1.6 (22660-22672, 22780-22802).
- Shelf row: searched every `cic/corpus-map/*.yaml` for `npnf204_athanasius--against-the-heathen-contra-gentes` (one hit, alexandria-catechetical.yaml line 133). Located the Contra Gentes div1, div2 and the div4 sections holding the cited lines in npnf204.
- Joined sentences: compared each with its 0c7ddcc7 form for antecedent, attribution and scope.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).

## Disposition

Written by the build thread after the recheck, 2026-12-19. No blocking finding. Finding 1 is about the round 2 paperwork, not a record: the round 2 disposition has been corrected to say that the alx.dw.councils note was applied in different words, and why. The record is unchanged. The six alx records and the source record stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
