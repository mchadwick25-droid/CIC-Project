# alx full-read fix pass: independent review, round 2 (targeted recheck), part 2 (force records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-alx`, HEAD `310dbeba`. Round 1 state `ef6f6dd8`. Base `6a47f10f`.
Records: the eight ids in `alx_A2.txt` (apostolic-tradition, arian-controversy, chalcedonian-fracture, gnostic-challenge, origen-demetrius-conflict, platonic-environment, scripture-ongoing, teacher-bishop-ongoing).

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 7 of 7 round 1 findings fixed; 1 faulty ruling, none acted on and none needed; 0 dates to restore; Clement knowledge shape met)

## Round 1 findings, rulings and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | apostolic-tradition, `description` last two sentences | yes (other words) | Stromata I.6, anf02 lines 28078-28083; Contra Celsum I.9, anf04 lines 36363-36373; Stromata I.1, anf02 lines 27352-27357 |
| Finding 2 (blocking) | gnostic-challenge, `description` sentence 9 | yes | Stromata IV.13, anf02 lines 39094-39098; IV.26, lines 40512-40513 |
| Finding 3 (blocking) | origen-demetrius-conflict, `description` last sentence | yes | Jerome, De viris 54, npnf203 lines 40528-40538; Eusebius VI.8, VI.26 (record loci) |
| Finding 4 (non-blocking) | apostolic-tradition, `manifestations` line 2 | yes | Contra Celsum I.9, anf04 lines 36355-36358 |
| Finding 5 (non-blocking) | gnostic-challenge, `manifestations` line 1 | yes | Stromata II.3, anf02 lines 32105-32109; IV.13, lines 39095-39096 |
| Finding 6a (non-blocking) | chalcedonian-fracture, `description` pattern sentence | yes (second point waits on the lead, as round 1 said) | Ad Afros 2, npnf204 lines 60556-60563 |
| Finding 6b (non-blocking) | teacher-bishop-ongoing, `description` sentence 4 | yes | Eusebius VI.3.8, npnf201 lines 32795-32798; VI.8.3, lines 33210-33214 |
| Finding 7 (non-blocking) | platonic-environment, `description` paragraph 2 | yes | Eusebius VI.19.5, npnf201 lines 34984-34985 |
| Ruling: "anthology" premise | scripture-ongoing | no change needed; fixer's notes corrected | alx.source.origen-philocalia, as round 1 read it |
| Added matter: Clement on who has knowledge | gnostic-challenge, `description` and new `sources` locus | yes | Paedagogus I.6, anf02 lines 19415-19420; Stromata IV.15, lines 39234-39238; V.3, line 41341; I.12, lines 28620-28623 |
| Dates to restore | (none listed) | n/a | `git diff 6a47f10f 310dbeba` on all eight files: no AD year or span removed; "Nicaea (325)", "c. 400", "451" (name), "c. 231-234", "c. 150-300" (name), "c. 230s" (name) all stand |

Other rulings round 1 put to the project lead (Rufinus's Latin, `retrieve_when`, name fields, Chalcedon source record, Rufinus's Apology, force `use_note`) were rightly left untouched and are not raised here.

## Findings

### 1. NON-BLOCKING. alx.force.gnostic-challenge, `description`, new sentence

Record words: "They kept knowledge for themselves, as a class saved by nature."

"They" is the sentence-1 subject, "Valentinian and Basilidean movements".

Sources: Stromata II.3, anf02 lines 32103-32109: "Now the followers of Basilides regard faith as natural ... while the followers of Valentinus assign faith to us, the simple, but will have it that knowledge springs up in their own selves (who are saved by nature)". Lines 32112-32117 go on about Basilides and speak of faith only: "the followers of Basilides say that faith as well as choice is proper according to every interval ... the free gift of faith is comformable to the hope of each." Stromata IV.13, lines 39094-39096: "For he also, similarly with Basilides, supposes a class saved by nature".

Why: "A class saved by nature" fits both schools (IV.13). The claim to knowledge as their own is said of the followers of Valentinus only (II.3). For Basilides the same chapter speaks of faith as natural, not of knowledge kept to themselves. The sentence is near enough to fair synthesis that it is not wrong about the shared teaching, but it hangs a Valentinian claim on both. "Kept" also hints at hoarding or secrecy; the text says knowledge "springs up in their own selves".

Minimal fix: "The followers of Valentinus claimed knowledge as their own, as a class saved by nature. Basilides too spoke of a class saved by nature."

## Checked and found sound (new or changed sentences)

- apostolic-tradition. "Clement says a person can be a believer without learning. Yet without learning, he says, one cannot grasp what the faith declares." Stromata I.6, anf02 lines 28078-28083: "a man can be a believer without learning, so also we assert that it is impossible for a man without learning to comprehend the things which are declared in the faith." Supported, and the "So" link round 1 faulted is gone. "Origen says the great multitude of believers were made better through a simple faith." Contra Celsum I.9, anf04 lines 36363-36373: "the great multitude of believers ... reformed and improved in their habits ... which they have obtained through a simple faith". Supported. "The shared bread was for each one of the people." Stromata I.1, lines 27352-27357: "in the dispensation of the Eucharist, according to custom enjoin that each one of the people individually should take his part". Fair. The fixer's reason for dropping the washing (Origen's "washed away the mire of wickedness" is a figure) is right. Manifestation 2, "the many who do not give themselves to study": I.9 lines 36355-36358, "only a very few individuals devote themselves earnestly to study". Supported. All loci already stood in `sources`.
- gnostic-challenge. "Valentinus made death the work of the world's Maker." IV.13, lines 39097-39098: "the origin of death is the work of the Creator of the world". Supported. "Clement, our teacher, said that those who run down the body are wrong." IV.26, lines 40512-40513, verbatim in substance; no school named, and the record names none. Supported. "All the baptized stand equal before the Lord, he said." Paedagogus I.6, lines 19415-19420: "as many as were baptized into Christ ... all who have abandoned the desires of the flesh are equal and spiritual before the Lord". Supported. "Yet knowledge is not in all. It is given to few, who are trained for it." IV.15, lines 39236-39238: "'But knowledge (gnosis) is not in all,' being communicated to few"; V.3, line 41341; I.12, lines 28622-28623, "untrained hearers". Matches the fixed shape in the brief. "Knowledge for all" and "not an elite" are gone; equality is kept. Manifestation 1, "not a gift to a class saved by nature", agrees with II.3 and IV.13. The manifestation's "reached by learning" agrees with "trained for it".
- gnostic-challenge, new `sources` entry: `alx.source.clement-stromateis`, IV.15 lines 39234-39238 and I.12 lines 28620-28623. Lines exist and say what the locus says (IV.15 is div `vi.iv.iv.xiv`, "Chapter XV.—On Avoiding Offence", in Book IV). Exactly three keys. Not a duplicate of another entry (same source id, different locus).
- origen-demetrius-conflict. "Its details come from later tellers, Eusebius and Jerome." Jerome 54, npnf203 lines 40535-40538, gives the ordaining bishops and Demetrius writing "everywhere to injure his reputation"; the record's Eusebius loci give the rest. Both writers are inside the world's window. The false limit is gone.
- chalcedonian-fracture. "In our day the contest over the confession went on after Nicaea, synod after synod." Ad Afros 2, npnf204 lines 60556-60563: "already the men we refer to have held ten or more synods ... so far they have gained nothing". Supported; the universal is gone.
- teacher-bishop-ongoing. "Bishop and teacher also worked together in calmer years, not only in the sharp quarrel." Eusebius VI.3.8 (lines 32795-32798, the school "entrusted to him alone by Demetrius") and VI.8.3 (lines 33210-33214, Demetrius "urged him the more to continue his work of catechetical instruction"). Supported, and the unclear "They" is gone.
- platonic-environment. "Porphyry met Origen when Porphyry was young". Eusebius VI.19.5, lines 34984-34985: "a man whom I met when I was young". Supported.

## Self-consistency (each changed record read whole)

- apostolic-tradition: the closing four sentences now report Clement and Origen without a causal claim. They sit fairly under "the initiating ground of the whole-community formation channel". The manifestation agrees with I.9.
- gnostic-challenge: the description, both manifestations and the sources now tell one account: the rivals hold a class saved by nature; Clement holds all baptized equal, with knowledge given to few by training. No sentence denies the equality or calls knowledge open to all. "Clement, our teacher" and the later "our teacher" refer to the same man.
- origen-demetrius-conflict, chalcedonian-fracture, teacher-bishop-ongoing, platonic-environment: each reads cleanly; no sentence now contradicts another.
- All eight files parse as YAML. Every body is empty. Every `sources` entry has exactly `source_id`, `locus`, `license`, with no duplicates. No "modern", modern scholar's name, or post-window year appears in any new or changed spoken sentence.
- arian-controversy and scripture-ongoing were not changed in this round (the diff shows no lines for them), as their notes say.

## What was searched

- `git diff ef6f6dd8 310dbeba` on the eight files; `git diff 6a47f10f 310dbeba -- records/alx/force/` scanned for removed or added years; `git show 6a47f10f` of chalcedonian-fracture to confirm no year stood in its old description apart from "c. 400".
- The "Round 1 review fixes" section of each of the eight notes files.
- Passages read at the stated lines: anf02 (Stromata I.1, I.6, I.12, II.3 including the Basilides lines 32112-32117, IV.13, IV.15, IV.26, V.3; Paedagogus I.6), anf04 (Contra Celsum I.9), npnf201 (Eusebius VI.3.8, VI.8.3, VI.19.5), npnf203 (Jerome 54), npnf204 (Ad Afros 2).
- Greps in anf02 for "is not in all" and "untrained hearers" to fix line numbers.
- YAML parse, body length and `sources` key and duplicate checks by script over the eight files.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
