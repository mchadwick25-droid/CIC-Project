# ijc full-read fix pass: independent recheck, round 2, part 3

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-ijc`. Round 1 saw `2b2fa4e6`; this recheck reads `1c1f8d56`. Base of the pass: `09aa8fc1`. Set (assignment `ijc_J3.txt`): ijc.term.homoios, ijc.term.homoousios, ijc.term.imperator-intra-ecclesiam, ijc.term.martyrium, ijc.term.nea-rhome, ijc.term.presbeia, ijc.term.primatus, ijc.term.tomus.

VERDICT: PASS (0 blocking, 0 non-blocking; 7 round 1 findings all fixed; 0 dates to restore)

## Table

| # | Record | Round 1 item | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | ijc.term.martyrium | Finding 1 (blocking): Damasus's verses set in a martyr-shrine sense | yes | Both Damasus sentences out of `senses.informational`; the Jerome sentence out of `senses.evidential`. No other field speaks of Damasus. npnf203 lines 41382-41385 (De Viris CIII) names no shrine. |
| 2 | ijc.term.primatus | Finding 2 (blocking): Jerome's verse notice as a ground of primacy | yes | "Jerome tells that Damasus had a fine talent for verse." removed from `senses.evidential`. No spoken field of the record names Damasus, verse or inscriptions. |
| 3 | ijc.term.tomus | Finding 3 (blocking): false limit "the one Tome we tell of" | yes, in other words | NEW "It is the Tome we tell of most, and through it we see what a Tome is." No longer denies another tome. npnf214 lines 14689-14692, Canon V: "In regard to the tome of the Western [Bishops]". No other field says "one Tome". The optional added sentence was declined; that is allowed. |
| 4 | ijc.term.homoios | Finding 4 (non-blocking): one creed's anathema made the rule | yes | NEW "The creed brought to Seleucia also condemned anyone who called the Son unlike the Father." npnf202 line 9264 (II.40 heading: "Acacius ... dictates a new Form of Creed in the Synod at Seleucia") and lines 9322-9328: "a new term has recently been coined by some who assert the anomoion of the Son to the Father ... we utterly anathematize the last". The Socrates locus already names II.40. |
| 5 | ijc.term.homoousios | Finding 5 (non-blocking): years 381 and 451 added | yes | NEW "The council at Constantinople ruled that the faith of Nicaea must not be set aside, and Chalcedon declared it pre-eminent." Matches Canon I (npnf214 lines 13969-13976) and the Definition (lines 20215-20222). "in 325" stays as at `09aa8fc1`. |
| 6 | ijc.term.primatus | Finding 6 (non-blocking): "later tellers" names the wrong party | yes | NEW "is a question the churches after us still argue over." As the reviewer worded it. |
| 7 | ijc.term.martyrium | Finding 7 (non-blocking): "metre" | yes | The word went out with the sentence in finding 1. No "metre" left in the set. |
| R | all eight | Rulings | n/a | Round 1 found no sentence faulty in its rulings; each ruling put a policy point to the project lead. Not re-raised. |
| D | all eight | Dates to restore | none listed | `git diff 09aa8fc1 1c1f8d56` checked for every year in every record of the set. Spoken years stand as at the base: homoios "about two decades", "half a century"; homoousios "325", "357 onward", "from 335", "Decades later"; imperator "386"; nea-rhome "330", "two generations", "381", "451"; presbeia "381"; primatus "341". The only year gone is "360" from a homoios `sources` locus, which is not spoken and which the pass corrected to II.37 (Ariminum). |

## Changes in this round beyond the round 1 findings

- ijc.term.primatus, `false_friend`: "read back into this window" became "read back into our years". This follows the world rule that no line calls our years a "window". "modern" in that line is by design. Sound.
- No `sources` entry or locus changed in any record of the set this round. The waived `ijc.source.auxentius-letter-ulfila` entry in homoios is unchanged. No entry was added or removed.
- The cross-set item from part 16 (homoios `retrieval.prefer_instead`, "this world's record does not directly reconstruct") is a retrieval line, not spoken. The fixer left it. Not a finding.
- The cross-set item from part 4 (primatus "still voices the epigram program"): at `1c1f8d56` no spoken field of primatus names epigrams, inscriptions, building or Damasus's verse. Done.

## Findings

None.

## Whole-record read after the fixes

Each of the eight records was read whole at `1c1f8d56`.

- martyrium now speaks only of the Milan finding (Confessions IX.7.16, inside the Augustine record's "Book 9 ch. 7"). The fields agree with each other. The `ijc.source.jerome-de-viris` entry and `retrieve_when` "Damasus's building or inscription program" now ground or route to nothing spoken. Round 1 put both to the project lead; not re-raised.
- primatus keeps its `ijc.source.jerome-de-viris` entry, which now grounds no spoken sentence. Round 1 put that to the project lead; not re-raised. "Julius asserted it in writing in 341" does not say Julius wrote first, so it does not cut against the world's shape on Julius answering the Eastern bishops.
- tomus: "defines" stands in `plain_meaning`, `quick_meaning` and `use_note.means`, as the world's entries 43-45 require. No field says "the one Tome".
- homoios: no line calls the Auxentius letter the one piece of Homoian self-testimony. The evidential field names Hilary and Socrates as giving the creeds, which fits the world's shape.
- imperator-intra-ecclesiam (unchanged this round): "So the standoff is told by two men who were there" says who was present. It does not deny that Paulinus tells the vigil too. Not a finding.
- nea-rhome and presbeia (unchanged this round): nothing new to test.

Spoken fields of all eight: no "window", "boundary", archivist wording ("our record", "what survives", "evidence", "what we hold", "what we kept"), "scholar" or "today". "modern" stands only in `false_friend` (imperator, primatus, tomus) and `senses.translational` (presbeia), which is by design.

## What was searched

- The brief, the world file, the round 1 review for part 3, and `grep` of every round 1 part for each of the eight ids (hits in part 4 line 85 and part 16 line 112).
- `git diff 2b2fa4e6 1c1f8d56` for each record (five changed: homoios, homoousios, martyrium, primatus, tomus; three unchanged).
- `git diff 09aa8fc1 1c1f8d56` for each record, scanned for every three-digit year and every span word.
- Each record's notes file, section "Round 1 review fixes".
- Passages opened: npnf202 lines 9260-9330 (Socrates II.40, Seleucia); npnf214 lines 14686-14693 (Constantinople Canon V).
- Passages relied on as quoted and line-checked in round 1, with wording unchanged in this round: npnf203 lines 41382-41385; npnf214 lines 13969-13976 and 20215-20222.
- `grep` of the eight records for "window", "boundary", "our record", "survive", "evidence", "we hold", "we kept", "scholar", "modern", "today", "only one", "alone", "metre", "epigra", "inscription", "in stone"; `grep` of `records/ijc/term` for "tome".
- Not done: no network, no model calls, the engine CLI not run, no repo change but this file.
