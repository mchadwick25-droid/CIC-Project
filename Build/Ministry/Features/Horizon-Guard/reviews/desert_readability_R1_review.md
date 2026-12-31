# desert: readability pass (regate), review round 1

- World: desert
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the 16 fields listed for desert in the readability pass, `git diff HEAD -- records/desert`, and the "Readability pass (regate)" log in `Build/Ministry/Features/Horizon-Guard/sweep/desert.md`.
- Verdict: **REVISE** (two blocking findings)

## Checks run

1. `python -m engine.m10.cli regate desert --base origin/main` prints `regate desert: PASS`. The notes it prints are fields unchanged from the base.
2. `scan.py desert` prints total 0.
3. Each of the 16 fields was read against its HEAD text.

## The coordinator's check: the Pachomian rule

The rule is now handed-down tradition, and no version is named.
- desert.force.authority-tension-ongoing: "as the Latin Rule passes them on" becomes "as the tradition hands them down".
- desert.core.desert `horizon`: "Pachomius's written rule" becomes "a written rule that tradition ascribes to Pachomius".

Both match the ruling the sweep applied to the quotes ("the rule handed down under Pachomius's name"). No field in this pass names the Latin, Ethiopic or any other recension.

## Judgment by field

| record id | field | judgment |
|---|---|---|
| desert.contested.alexandria-continuity | claim | Kept. |
| desert.contested.antony-literacy | claim | Finding 1. |
| desert.contested.strand-porousness | claim | Kept. All three patterns and "not just a result of how the sayings were arranged" stay. |
| desert.dw.melitian-power | positions[2] | Kept. |
| desert.force.authority-tension-ongoing | description | Kept; see the Pachomian check above. |
| desert.force.evagrian-intensification | description | Kept. Both hedges stay ("suggests", "appears to have"), and so do "in that setting only" and "replaced none of them". |
| desert.force.melitian-rivalry | description | Kept. |
| desert.gravity.authority-tension | description | Finding 2. |
| desert.gravity.economic-embeddedness | description | Kept. |
| desert.gravity.evagrian-systematization | description | Kept. logismoi, praktike, apatheia, theoria, antirrhesis and diakrisis stay, each introduced in plain words. |
| desert.gravity.koinonia | description | Kept. |
| desert.gravity.manual-labor | description | Kept. Cheironaxia stays, and so does the "soft" tension with Evagrius. |
| desert.gravity.withdrawal | description | Kept. |
| desert.core.desert | cautions | Kept. All seven cautions keep their rule. |
| desert.core.desert | horizon | Kept. "concurrent discipline" becomes "second discipline", which is close enough given "as" and the list form. |
| desert.core.desert | thinness | Kept. The fifteen lives of named women, the missing first-person account, the Melitian voice and the never-acted-out tension all stay. |

## Findings

| # | field | severity | problem | replacement |
|---|---|---|---|---|
| 1 | desert.contested.antony-literacy `claim` | blocking | The contested claim is about literacy. HEAD said "the unlettered rustic"; the pass says "the plain, unschooled man". "Unschooled" means without schooling, not unable to read, so the word the dispute turns on is gone. The claim now says less than the side of the dispute it states. "needed no philosophical training" also became "needed no philosophy", which says he had no wisdom of that kind rather than no training in it. | "Antony was mostly the plain country man Athanasius shows in the Vita, a man who never learned his letters. Athanasius says he 'could not endure to learn letters'. He needed no philosophy to out-argue educated Greek visitors. His wisdom came from grace and ascetic discipline. It did not come from school." (FK 7.1, FRE 62.9.) This restores "unlettered" and "rustic". It leaves "needed no philosophy", because the restored literacy clause and "did not come from school" now carry the point that he had no training. "Training in philosophy" would push FRE below 60. |
| 2 | desert.gravity.authority-tension `description` | blocking | The third paragraph lost its subject. HEAD: "This tension explains why the Pachomian federation needed a written Rule ... The tension persists, unresolved". The pass: "That is why the federation needed a written Rule. The hermits and the cell settlements already had the elder model. It lasts, unresolved, across this world's whole span." "That" now points back to how life felt in each place, and "It lasts, unresolved" now reads as the elder model lasting unresolved. Both change the claim. | Replace the third paragraph with: "This tension is why the federation needed a written Rule. The hermits and the cell settlements already had the elder model. The tension is never settled in this world's span. Like koinonia, it grows out of one problem: how to copy Antony's path on a larger scale." With the first two paragraphs as they now stand, the whole field grades FK 7.5, FRE 61.2. |

## Notes (not findings)

- desert.force.evagrian-intensification still calls Evagrius "one participant", and several fields say "this world". These words were there at HEAD, so this pass did not bring them in.
