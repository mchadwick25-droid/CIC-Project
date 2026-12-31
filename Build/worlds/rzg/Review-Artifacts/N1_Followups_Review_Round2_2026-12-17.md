# N1 follow-ups (ledger items 3 and 4), independent review round 2

Independent Opus 5.5 targeted recheck, round 2, 2026-12-17. The reviewer did not draft or fix any of these records. Scope: only what changed since round 1 (`git diff f229ad127e -- records/rzg Build/worlds/rzg/Open_Gaps_Tracking.md`, uncommitted working tree on `claude/project-thread-fgwhws`), checked against `N1_Followups_Review_Round1_2026-12-17.md`.

Records checked: `rzg.witness.marriage-a-holy-ordinance`, `rzg.witness.using-this-worlds-goods`, `rzg.story.berthelier-and-the-supper`, `rzg.quote.marriage-a-good-and-holy-ordinance`, `rzg.quote.the-wifes-equal-right-in-divorce`, `rzg.limit.no-teaching-on-wealth-or-marriage`, `rzg.limit.consistory-case-narrative`, `rzg.source.calvin-letters-vol2`, `rzg.source.ecclesiastical-ordinances-1541`; `Open_Gaps_Tracking.md` entry 102. Code files: none in this world's scope (gate B is reviewed in the cappadocian round 2 file).

**Overall verdict: PASS** (0 BLOCKING, 1 NON-BLOCKING).

## Method

Every changed sentence was read against its cited lines: `calvin_institutes-christian-religion-vol3_beveridge1845.txt` 23124-23136; `calvin_institutes-christian-religion-vol2_beveridge1845.txt` 13668-13678, 13728-13742, 13786-13795; `calvin_letters-vol2_bonnet1858.txt` 19714-19808; `calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt` 2815-2823, 2836-2852, 3238-3247, 3260-3265, 3290-3296, 3351-3359, 3408-3434, 7810-7819. Voiced fields (per `engine/m1/spoken_fields.py`) were dumped and sentence lengths counted. No quote `text` changed. `python -m engine.m10.cli records rzg`: PASS. `python -m pytest engine/m1` (with `test_rendering_fidelity.py` left out, since it imports the API client): 565 pass. `python -m engine.m9.enforce`: clean. `tools/check_live_commentary.py --base origin/main --enforce`: no REWRITE or ROUTE lines. No model keys were set.

## Round 1 findings

1. **BLOCKING, RESOLVED.** `rzg.story.berthelier-and-the-supper`: the claim that the letter looks toward a Sunday is gone. `absent_detail` now reads "Calvin's letter does not say what Berthelier had done to be barred from the Supper. It does not tell how the case was settled." `claim_guards[1]` and `use_note.not_for[1]` are as round 1 gave them. The tier note's dating is now conditional on reading "ith" as "4th" (19724) and says the letter does not mention the Sunday. This agrees with 19786-19787.
2. **BLOCKING, RESOLVED.** `rzg.witness.using-this-worlds-goods` `tensions[0]` now gives Calvin's refusal ("what I by no means concede", vol2 13673-13674) and "this law" (13788-13794): indulge as little as possible, cut off all show of superfluous abundance. It no longer says he would not bind the conscience. The guard is merged into `not_for[1]` ("or left the use of goods wholly to each person's own judgment"), which keeps the list at four items.
3. **NON-BLOCKING, RESOLVED in `text`** ("Young people below a set age needed their father's consent to marry. Even so, no father could force a child..."). The same overstatement remains in `positions[1]`; see new finding N1.
4. **NON-BLOCKING, RESOLVED.** `text`: "farming, building, shoemaking and even shaving. These too are lawful orders of God" (vol3 23127-23130). `positions[0]`: "as he set up farming and shoemaking". The quote's `use_note.means` now says "lawful orders such as farming".
5. **NON-BLOCKING, RESOLVED.** "The Council was slow to act on it". The editors say "paraît avoir longtemps hésité" (2819-2820), and the registers of 1550-1551 that they cite show delay.
6. **NON-BLOCKING, RESOLVED.** `positions[2]` keeps the two provisos apart: for the husband, "not pressed against his will" (3416-3419); for the wife, "good counsel may first try to reconcile them" (3431-3432).
7. **NON-BLOCKING, RESOLVED.** `positions[1]` now follows III.10.3 (vol2 13733-13741): "unfit to worship God or do the work of their calling", "admire themselves and look down on others", "Both forget the God who gave the gift." The sentences run 11-16 words.
8. **NON-BLOCKING, RESOLVED.** The witness `text` sentence 1 is split. The story `text` sentence 7 is split as in `telling`. No changed voiced sentence is over 25 words.
9. **NON-BLOCKING, RESOLVED.** `text` and `telling` now read "That was about a year and a half before. Since then he had kept quiet." This agrees with 19741-19747.
10. **NON-BLOCKING, RESOLVED.** The lens note reads "He denies that God gave it an outward rite to confirm a promise." The witness reads "because God gave it no outward ceremony to make a promise sure." "of grace" and "only" are dropped. The late wording "make a promise sure", in place of "confirm", says what Calvin says ("an external ceremony appointed by God to confirm a promise. That there is nothing of the kind in marriage", vol3 23131-23134), and the horizon gate passes.
11. **NON-BLOCKING.**
   - (a) **NOT RESOLVED. Logged correctly.** The corpus-map row does not yet name the 1545 draft. It is entered in OG 102(a) for the Library thread.
   - (b) **RESOLVED.** The limit cites the 1545 draft at its Consistory lines (3240-3246, 3262-3264, 3292-3295, 3353-3358). Each line is checked and each names the Consistory. The 1541 rule is cited under `rzg.source.ecclesiastical-ordinances-1541` (7812-7818, checked). That source's body names the locus.
   - (c) **RESOLVED.** The consistory limit gives file lines 19719-19801. `rzg.source.calvin-letters-vol2` names letter CCCXXV.
   - (d) **RESOLVED.** `speaker_or_author` is "John Calvin".

The two late fixes hold. The "make a promise sure" wording is covered under finding 10. The merged `not_for` line is covered under finding 2.

## New findings

**N1. NON-BLOCKING.** `records/rzg/doctrinal_witness/rzg.witness.marriage-a-holy-ordinance.md`, `positions[1]`, sentence 2. This is voiced (`doctrinal_witness.positions`, evidence-head).
- Current: "Until a child reaches a set age, the father must give his consent, but he cannot force the child into a marriage."
- Evidence: the 1545 draft gives no power to marry without the father's leave "sinon quilz fussent parvenuz a age legitime: a scavoir le filz a 24 ans et la fille a 20". It goes on: "Et qu'après ledict aage passe ilz eussent requis ou fait requérir leurs pères de les marier et que iceux n'en eussent tenu compte" (Opera X.1 file lines 2843-2852). Past the age, a child still had to ask the father first. "Until ... must" implies that consent simply lapsed at the age. Round 1 finding 3 fixed this in `text` but not in this sibling field.
- Fix: replace the sentence with "Below a set age, a child needs the father's consent, and an older child must still ask him first. But no father can force a child into a marriage."

## Not findings

- The letter's range 19719-19801 stops short of the signature at 19803. It covers all the cited content.
- Some `use_note.means` lines in these records run past 25 words. They are unchanged since round 1 and were not raised there.
- OG 102 is accurate to the working tree, numbered in sequence, and lists what is still open. Its items (b), (c) and (d) are real and correctly left open.
