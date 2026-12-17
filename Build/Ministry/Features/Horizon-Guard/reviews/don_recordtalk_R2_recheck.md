# Record-talk sweep, don: round 2 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R1 findings and round-2 edits.
Verdict: REVISE

## R1 findings
1. "reaches you" (room-for-dissent, who-decides-a-disputed-case, doubt-and-reception): resolved with the R1 wording.
2. "reaches us" / "has come down to us" (optatus, bagai-reconciliation, tyconius-condemnation, silver means, washed-for-the-first-time): resolved.
3. who-decides-a-disputed-case minutes and "Some of the proceedings survive": resolved. "are in our hands, though only as our opponents quoted or kept them" keeps the limit.
4. undiscovered-traditor: resolved ("No text of ours says how we fitted those two things together.").
5. circumcellion "confirmed": the word is gone, but the R1 fix brought in an antecedent error. See round-2 finding 2.
6. written-by-our-opponents "better known for": resolved ("better kept").
7. Detector coverage: partly resolved. The lister reads TOTAL 0, but genuine record-talk remains in voiced and guard fields. See round-2 finding 6.

## Round-2 edits: findings
1. `don.core.donatism` `thinness`: the meaning has flipped. The old text said that the less a claim can be checked without a hostile hand, the better the evidence for it survives (abundance comes from hostile hands). The new text says "the more we have to say about it". That reads as if the Donatists talked most about what cannot be checked, which hints at bluster. Before: "the better this world's evidence survives for it". After: "the more we have to say about it". Fix: "the more of it was written down, and by hostile hands."
2. `don.contested.circumcellion-agonistici` and `don.contested.circumcellion-character` `use_note.means`: "those books" has no antecedent. Neither `means` line names any books (one speaks of "lawless brigands", the other of "the hostile portrait"). After: "only that they existed is told outside those books". Fix: "only that they existed is told outside the books written against them: an imperial law names them and fines them."
3. `don.dw.written-by-our-opponents` `positions`: this line was rewritten in round 2, but its archivist head was left in place. After: "nearly the entire textual record of us was produced by our opponents, and we have our own writers mostly as quotation". Fix: "nearly everything written about us was written by our opponents, and we have our own writers mostly as quotation".
4. `don.core.donatism` `thin_topics.note`: this line was rewritten in round 2, but its first sentence kept archivist framing. After: "A hostile-mediated record structurally does not preserve these." Fix: "Writing kept by hostile hands does not hold these." This matches the `thinness` line.
5. `don.dw.who-jesus-was-among-us` `positions`: the rewrite is hard to parse. After: "the aspect of Christ the speech of ours we can show reaches for is Christ standing condemned before lawful". Fix: "in the speech of ours we can show, the Christ we reach for is Christ standing condemned before lawful".
6. "confirms" as an evidence-grading verb. R1 finding 5 rejected this frame, but it is still present in lines that round 2 rewrote. In `don.demo.death-wish` `exchange` and `don.dw.not-a-death-wish` `text`, the after-text reads "the one text outside their enemies' telling, an imperial law, confirms only that they existed". Fix: "shows only that they existed", which is the wording `don.gravity.circumcellion-agonistici` uses. In `don.gravity.principled-refusal-vs-pragmatic-recourse` and `don.gravity.refusal-against-recourse` `description`, the after-text reads "Augustine's own writing confirms the legal moves". Fix: "Augustine's own writing tells of the legal moves".
7. Residue the widened detector still misses. These are genuine breaches in voiced fields (and two guards) of the same kind the sweep fixed elsewhere:
   - `don.craft.fidelis-voice` `characteristic_concerns`: "in this communion's own record". Fix: "in this communion's own texts".
   - `don.dw.forgiving-a-man-and-trusting-a-hand` `text`: "Whoever kept our record was arguing against us". Fix: "Whoever wrote about us was arguing against us". This matches the round-2 fix in what-belonging-cost.
   - `don.demo.woman-authority` `exchange`: "A hostile source that needs a woman's agency". Fix: "A hostile writer...". This matches dw.hypocrites-and-those-who-left.
   - `don.limit.doubt-and-reception` `use_note.means`: "The Donatist record does not preserve what wavering believers felt". Fix: "No Donatist text keeps what wavering believers felt".
   - `don.limit.the-room-we-cannot-show-you` `use_note.means`: "the touchable evidence is a few Deo laudes stones". Fix: "all we can show you to touch is a few Deo laudes stones".
   - `don.limit.womens-own-voice` `statement`: "even by the one source that draws the comparison". Fix: "even by the one writer who draws the comparison".
   - `don.story.lucilla-consecration-dispute` `absent_detail`: "not an independently established fact". `don.story.macrobius-letter-isaac-maximianus` `absent_detail`: "not independently verified occurrences". `don.contested.augustine-precipice-charge` `use_note.means`: "not an independent report". `don.gravity.ministerial-purity` `use_note.means`: "Petilian's words attest it". Fix: "not something anyone else tells", "not events anyone else tells of", "not a report from anyone else", "Petilian's words state it".
   - Guards: `don.contested.bishop-count-411-conference` ("cross-checked or independently corroborated"), `don.contested.circumcellion-character` ("independently corroborated"), `don.gravity.ministerial-purity` ("known independently of Augustine's refutation"), and `don.story.lucilla-consecration-dispute` / `macrobius-letter-isaac-maximianus` ("independently established/verified"). Fix: use the "told by anyone but..." form used elsewhere.

   Root cause: the record_talk family still lacks "record" as an evidence noun, "source" in the singular, "evidence" without "for", "attest" in the base form, and "independently" plus corroborated/verified/established. Widen the detector, then sweep.

## Lister
`rt_hits.py don`: TOTAL 0. I agree with the listed false hits: the moral-standing "record", "court record", the books that "reached us through Africa", "comes down to this", and "surviving eyewitness memory". The count is not yet evidence of completeness, for the reasons in finding 7.
