# N1 follow-ups 5 and 6 (witt): independent review, round 2

Independent Opus 5.5 targeted recheck, round 2, 2026-12-17. The reviewer did not draft or fix any of this work. No model or API calls were made, and no record was edited. Scope: only what changed since round 1 (`git diff f229ad127e -- records/witt Build/worlds/witt/Open_Gaps_Tracking.md`, uncommitted working tree on `claude/project-thread-fgwhws`), checked against `N1_Followups_Review_Round1_2026-12-17.md`, OG-111 and OG-112.

Records checked: `witt.gravity.two-governments`, `witt.demo.record-thinnest`, `witt.force.imperial-force-ongoing`, `witt.force.absent-inputs-1525-and-1555`, `witt.force.popular-insurrectionary-force`, `witt.force.the-turk`, `witt.term.the-turk`, `witt.contested.two-governments-historical-scope`, `witt.source.peace-of-augsburg-1555`. Read for agreement: `witt.core.witt` and `witt.voice.craft`; `git diff origin/main` on both is empty. Code files: none in this world's scope (gate B is reviewed in the cappadocian round 2 file).

**Overall verdict: PASS** (0 BLOCKING, 0 new NON-BLOCKING; two round 1 housekeeping items remain open and are logged).

## Method

- **Changed quotes.** Each was opened at its lines:
  - `luther_works-v4-selected_various1931.txt` 9957-9961, 10060-10076, 10396-10404, 10419-10420, 11758-11768, 11945-11948;
  - `luther_letters-of-martin-luther_currie1908.txt` 9698-9708, 12209, 21366-21395, 23366-23370, 23744-23749;
  - `kidd_documents-...1911.txt` 20555-20559, 20594-20610, 20630-20640.
- **Voiced text.** Every voiced field in the witt world (per `engine/m1/spoken_fields.py` and `voiced_records`) was scanned for 1555, the Peace, the Twelve Articles, Kidd, and wording that states a Library absence.
- **Restored records.** Three were diffed against `origin/main`:
  - `witt.gravity.two-governments` `description`: identical to origin/main. Only `not_for[2]` differs.
  - `witt.demo.record-thinnest` `exchange`: identical.
  - `witt.force.imperial-force-ongoing` `description`: identical.
- **Commands.** No model keys were set.
  - `python -m engine.m10.cli records witt`: PASS.
  - `engine/m1` tests: 565 pass.
  - `engine.m9.enforce`: clean.
  - `check_live_commentary.py --base origin/main --enforce`: no REWRITE or ROUTE lines.

## Findings 1 and 5 together (the OG-112 reversal)

These are checked together, as the brief asked.

- **The core.** `witt.core.witt` `horizon` and `thinness`, and the "after 1546" note, are back to origin/main. The horizon says the years after the founder's life "are told here through the book's gathering of what had already been taught". `witt.voice.craft` `voice_and_stance` says "Of the years after his death you tell only what that book gathered" and "We tell that year through his writings, not through the peasants' own words."
- **The three voiced lines.** None now quotes or claims to give the Peace or the Articles:
  - `witt.force.imperial-force-ongoing`: "One piece is not told here: this force's legal settlement of 1555."
  - `witt.gravity.two-governments`: "For 1525 we give the founder's own writings, not the war's own documents. Of the settlement of 1555 we say nothing here."; "That is the war of 1525, told here through the founder's own writings, and the settlement of 1555."; "Its climax, in 1525, is told here through the founder's own writings."; "We do not describe its legal settlement of 1555."
  - `witt.demo.record-thinnest` `exchange[1]`: "A legal peace made after our founder's life closed lies outside what we describe."
  - Each line states what the world tells, not what the Library lacks.
- **The fleet scan.** It finds no other voiced field that quotes the Peace or gives the Articles' wording. `witt.force.popular-insurrectionary-force` names the twelve articles without quoting them, which matches voice_craft. `witt.force.confessional-territorial-transformation` says "We claim nothing here about 1555", which is unchanged. The source records' `work` and `citation` are labels, and no voiced quote cites them.
- **The analytic fields.** They say the limit is the horizon's and that the Library holds the Peace:
  - the `witt.demo.record-thinnest` divergence note and source locus: Kidd No. 149, file lines 20568-20638, checked;
  - the `witt.force.imperial-force-ongoing` divergence note;
  - the `witt.gravity.two-governments` divergence note: origin/main text, which names the Articles and the Kidd text as held.
- **Dropped source.** Dropping `witt.source.peace-of-augsburg-1555` from the imperial force's sources matches its voiced text. The source record has no relations to un-reciprocate.

Result: finding 1 and finding 5 are both resolved. Every voiced field agrees with the horizon and voice_craft, and no voiced field states a Library absence.

## Round 1 findings

1. **BLOCKING, RESOLVED** by the OG-112 restoration (above). No voiced field claims to give the Twelve Articles.
2. **BLOCKING, RESOLVED.** `held_against[0]` now reads "not one doctrine in his own usage". It also says each pairing is called "two kingdoms" in a different writing (v4 12778-12780; Co 14747-14759) and that no vendored text joins the two. This now agrees with `held_against[1]`. `concedes` matches.
3. **BLOCKING, RESOLVED.** `witt.force.absent-inputs-1525-and-1555` (analytic) gives the charge to the lords: "nothing but flay and rob" (v4 10402). It gives the counsel to both sides: "a little of your tyranny and oppression" (11763) and "grasp too far and too high" (11766). It adds "in body and soul" (11947-11948). All are verbatim.
4. **BLOCKING, RESOLVED.** "and depose him if he conducted himself improperly" (v4 9960-9961).
5. **BLOCKING, RESOLVED** by the OG-112 restoration (above). The first option, which changed the horizon, was undone. The core now matches origin/main.
6. **NON-BLOCKING, RESOLVED.** "free, yet not "entirely free"" and "in all proper and Christian matters" (v4 10064-10076), both verbatim.
7. **NON-BLOCKING, RESOLVED.** "dated by Currie May 15, 1525" appears in the divergence note, the locus and the manifestation. "it is God's will that fear should be instilled into the people" is verbatim (Currie 9703-9704).
8. **NON-BLOCKING, RESOLVED.** `witt.force.the-turk` (voiced) now gives the call to prayer first (Currie 21375). It then gives the admonition with "two plagues: the Turk, and a war the papists might start" (21380-21393). This agrees with the letter.
9. **NON-BLOCKING, RESOLVED.** Section 18 is in the analytic record and its locus (Kidd 20594-20609). The paraphrase "give up his see and its income" agrees with "his archbishopric, bishopric, prelacy and other benefices, together with all their income ... shall be abandoned". The `edition` notes Brandi and Reich (20555-20557). The 1555 placing is Widely Accepted on "By it Lutheranism obtained legal recognition" (20557-20558).
10. **NON-BLOCKING, RESOLVED.** Every corrected locus was checked:
    - Currie 12209; 21370-21375; 21370-21393; 23369-23370; 23748-23749;
    - Kidd 20633-20638;
    - v4 11758-11768;
    - "It is the judgment of God" at Currie 9707.
    `witt.term.the-turk` carries the same corrections.
11. **NON-BLOCKING, RESOLVED or MOOT.** The `witt.force.the-turk` split was made ("...on his house. He asked to..."). The gravity and demo sentences were removed by the restoration. The popular-insurrectionary sentence was removed (see 12). No changed voiced sentence runs past 25 words.
12. **NON-BLOCKING, RESOLVED.** The voiced `witt.force.popular-insurrectionary-force` `description` no longer quotes the open letter. The passage stays only in `manifestations` and `sources` and in analytic records, none of which is voiced. Voiced 1525 wording is back within the six quote records.
13. **NON-BLOCKING, RESOLVED.** "The Library holds both." The bodies of the contested claim, `witt.term.the-turk`, `witt.force.popular-insurrectionary-force` and `witt.force.imperial-force-ongoing` now state what the record is. The one open item dropped from a body (Doc_06 §7 not re-run for the Turk) is kept in OG-111. The G6 classification question is logged for the lead (OG-111, "Not applied" 1).
14. **NON-BLOCKING, partly RESOLVED.** The stronger ground for the removal (LC 2959-2962) is recorded in OG-111. The witt package is still not rebuilt or repinned. It is logged in OG-111 item 3, open.

## New findings

None.

## Not findings

- **OG-111 now out of date.** It says the horizon "now ends" with the Peace. OG-112 records that this was reversed. The log is append-only, and OG-112 states the reversal plainly, so this is not a defect.
- **"how such spirits act".** The analytic description has this for Currie's "how such haughty spirits act" (9702). It is a paraphrase outside quotation marks, and OG-111 item 4 already notes it.
- **Pre-existing long sentences.** `witt.force.imperial-force-ongoing` and `witt.gravity.two-governments` have sentences over 25 words in text that is unchanged from origin/main. They are outside this recheck.
