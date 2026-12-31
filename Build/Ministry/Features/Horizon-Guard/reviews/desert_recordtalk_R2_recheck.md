# Record-talk sweep, desert: round 2 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R1 findings and round-2 edits.
Verdict: REVISE

## R1 findings
1. `desert.story.kellia-day` `absent_detail`: resolved ("a reconstruction from several elements, each with its own ground").
2. `desert.term.geron-abba-amma` `use_note.not_for`: resolved ("Suggesting much is told of the ammas, when little is").

## Round-2 edits: findings
1. `desert.dw.melitian-power` `positions` and `use_note.not_for`: the scope has been widened from what we wrote to what anyone tells. That makes a false claim. Melitians themselves complained of violence by Athanasius's party: the charges at Tyre in 335, and the Melitian letter in P.Lond. 1914. Before: "not as documented active persecution" / "documented persecution of the Melitians". After: "not as active persecution anyone tells of" / "a persecution of the Melitians that anyone tells of". Fix: "not as active persecution in anything we wrote" / "a claim that our own writings tell of persecuting the Melitians".
2. `desert.dw.death-wish` `use_note.not_for`: the guard now contradicts itself. The world's "reported-experience framing" is itself a motive that people stated. So the guard forbids the very framing it means to keep. Before: "the inward redirection as documented motive rather than the world's own reported-experience framing". After: "as a motive anyone stated, rather than the world's own reported-experience framing". Fix: "the inward redirection as a proven motive, rather than the world's own reported-experience framing".
3. `desert.core.desert` `thinness`: round 2 changed the matching `thin_topics.note` to "We hold the sayings of named women", but this field still reads "Here the surviving sayings and the founding narrative meet" and "Named women's sayings survive. So do about fifteen narrated lives". R1 named this. Fix: "Here the sayings we keep and the founding narrative meet"; "We hold the sayings of named women, and about fifteen narrated lives".
4. Residue the widened detector still misses. These are genuine breaches of the same kind the sweep fixed elsewhere, and three were named in R1:
   - `desert.gravity.diakrisis` `description`: "most surviving teaching". Fix: "most of the teaching we keep". (Named in R1.)
   - `desert.voice.craft` `identity`: "belongs to this world's own surviving voices". Fix: "belongs to our own voices".
   - `desert.gravity.spiritual-combat` `description`: "It recurs in every kind of source". Fix: "every kind of writing we have", which matches the round-1 withdrawal fix.
   - `desert.force.evagrian-intensification` `description`: "This world's evidence suggests". `desert.contested.alexandria-continuity` `use_note.means`: "the one place the evidence raises an affinity". `desert.story.kellia-day` `tellable_as`: "rebuilt from the evidence". Fix: "What we wrote suggests"; "the one place our writings raise an affinity"; "rebuilt from what our writings tell".
   - `desert.story.virgin-who-hid-athanasius` `use_note.means` ("no other source confirms") and `absent_detail` ("neither does any other source"); `desert.story.antony-call` `absent_detail` ("the source does not give"); `desert.limit.tithe` `statement` ("No source we kept"). Fix: "no other teller backs"; "nor does any other writing"; "Athanasius does not give"; "Nothing we kept names a tithe".
   - Guards: `desert.quote.antony-on-living-near-kin` ("which reach us at two removes"; fix "which we have at two removes"); `desert.dw.never-settled` ("independently verified here"; fix "backed by any other teller here").

   Root cause: the record_talk family lacks "surviving" with sayings/teaching/voices, "survive" after a plural subject, and "source"/"evidence" as bare nouns.

## Lister
`rt_hits.py desert`: TOTAL 0. The round-2 false hit (`desert.limit.doubt-and-doctrine`, "how his death reaches you") no longer appears. I agree that it is a doctrinal use and should stay. As finding 4 shows, the count is not yet evidence of completeness.
