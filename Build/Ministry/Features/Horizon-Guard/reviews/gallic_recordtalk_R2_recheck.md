# Record-talk sweep, gallic: round 2 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R1 findings and round-2 edits.
Verdict: REVISE

## R1 findings
1. The four quote guards that said "confirmed by a second witness" (brictio, martin-raises-the-catechumen, paphnutius, the-cloak-divided): resolved with "told by more than one teller".
2. `gallic.quote.the-fathers-and-the-angels-twelve`: resolved ("a known event, when Cassian names no witness").
3. `gallic.gravity.monk-bishop` `description`: resolved ("tells of without Cassian").
4. The `absent_detail` that R1 named as outside the diff, `gallic.story.bishop-archebius`: also resolved ("No one outside Cassian tells of Archebius").

## Round-2 edits: findings
All round-2 and residue edits keep the limit at the same strength and scope. None adds or drops a fact, and the grammar is sound. Examples: "we have nothing" (the island), "not one woman's own word is in any book we hold", "Egypt stands as little more than a byword", "an event seen by anyone but Martin" (it was Martin's own vision), "a witness any other teller backs", and "naming that it is not a name of ours" (which is more accurate than "not in our record", since these are later labels). The "Gallic practice any text of ours tells" guards are awkward but correct.

1. Residue of the class the residue pass targeted ("independent record/witness/source"): two guard lines still use evidence-grading terms.
   - `gallic.quote.sulpitius-on-the-secular-judge-in-an-ecclesiastical-cause` `use_note.not_for`: "independent corroboration of the Dialogues' Treves account, when both come from the same author". Fix: "the Dialogues' Treves account as backed by any other teller, when both come from the same author".
   - `gallic.quote.martin-kept-the-virtues-of-a-monk` `use_note.not_for`: "an independent report rather than an admiring biographer's summary judgment". Fix: "a report from anyone but his admiring biographer, rather than that biographer's summary judgment".

   ("an independent traveler's judgment" in `gallic.quote.postumianus-you-have-conquered-all-the-eremites` means a traveler outside the dialogue's fiction. It is a plain description, and it can stay.)

Outside the lister's fields, and not counted: "our record" in the `tensions` of four gallic.dw records, and "survives" in the `held_against` of two contested records, as the drafter escalated. Whether those fields are voiced is for Mark or the caller to decide.

## Lister
`rt_hits.py gallic`: TOTAL 0. The drafter's "False hits: none" is correct. The detector does not match "independent corroboration" or "independent report", so finding 1 is not on the lister.
