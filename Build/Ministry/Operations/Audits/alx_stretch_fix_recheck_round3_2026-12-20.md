# Review, round 3 (final, targeted recheck): alx records after the round 2 fixes, 2026-12-20

Reviewer: independent Opus review, round 3 (final), targeted recheck of the diff from 421dbfb5 to 41f0868a

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 2 non-blocking findings. All three round 2 items are fixed. One sibling record outside this diff carries the same fault as round 2 Finding 1; it is listed under "Outside scope" and is not counted.

Scope: branch `claude/records-stretch-fix-2`, `git diff 421dbfb5 41f0868a -- records/alx` (3 records changed: alx.term.eikon, alx.dw.god, alx.dw.doubt). Repo read only. Every line number below is a line of the vendored file named, read in this review.

## Items rechecked

| Item | Checked against | Result |
|---|---|---|
| Round 2 Finding 1 (blocking): alx.term.eikon `senses.personal` and De Inc. locus | npnf204 16294-16297 (§6 title and italic summary), 16305-16308 (§6.1 body), 16708-16716 (§14 title and italic summary), 16718-16730 (§14.1-2 body), 16640-16705 (§13 body), editor's introduction 15172-15184, 15300-15316 | Fixed. The sentence now stands on Athanasius's body text. No field rests on an editor's summary. No "never erased" or "never destroyed" limit remains. |
| Round 2 Finding 3: alx.dw.god "the how and the where from" | anf04 22439-22453 (De Princ. Preface 3) | Fixed. True to the passage. Now matches alx.dw.doubt. |
| Round 2 Finding 4: alx.dw.doubt "Clement knew of people of double mind, who doubt in their hearts." | anf02 31437-31446 (Strom. I.29) | Fixed. True to the passage, quoted span exact, reads in sequence. Attribution fair (see Finding 2). |

### Item 1 detail: alx.term.eikon

- `senses.personal`, first sentence: "When death gained on men, Athanasius said, the man made in God's image was disappearing." npnf204 16305-16308, body paragraph `vii.ii.vi-p2` (class c11, not the italic c41 summary): "For this cause, then, death having gained upon men, and corruption abiding upon them, the race of man was perishing; the rational man made in God's image was disappearing, and the handiwork of God was in process of dissolution." The quoted span "the man made in God's image was disappearing" is not marked as a quotation in the record; as written it drops only "rational" and changes nothing in sense. "When death gained on men" matches "death having gained upon men". Section numbering: the paragraph's next numbered break is "2. For death" at line 16308, so this is 6.1. Correct.
- Rest of `senses.personal`: "the person was not thrown away, just as the wood of a stained portrait is kept and painted anew. The Word came to renew the image in the same person." npnf204 16718-16725: "when the likeness painted on a panel has been effaced by stains from without, he whose likeness it is must needs come once more to enable the portrait to be renewed on the same wood: for, for the sake of his picture, even the mere wood on which it is painted is not thrown away, but the outline is renewed upon it; 2. in the same way also the most holy Son of the Father, being the Image of the Father, came to our region to renew man once made in His likeness". Fair: this is Athanasius's own analogy, mapped as he maps it.
- Locus: lines 16305-16308 and 16718-16730 are both body text (paragraphs `vii.ii.vi-p2` and `vii.ii.xiv-p2`, class c11). The italic summaries sit at 16296-16302 and 16710-16716 and are no longer cited. The parenthetical gloss paraphrases the body lines and does not quote a summary.
- "Effaced" language: in Athanasius's own text the word occurs once in this range, at line 16719, and it is said of "the likeness painted on a panel" inside the analogy. The other hits are the editor's (16294, 16297, 16708, 16711 summaries and titles; 15180, 15311 introduction). So `plain_meaning` ("Athanasius said sin effaced it, like a portrait stained over") stands on 16718-16725, with "sin" supported by 16724-16725 "by the remission of sins" and by §13.6 at 16653-16654 "loaded themselves the more with evils and sins". Fair synthesis, framed by "like". `use_note.means` states the same thing without the frame (Finding 1).
- False limit: grep of `records/alx` for "never erased", "never destroy", "being effaced" finds none in alx.term.eikon. `quick_meaning`, `senses.informational`, `senses.evidential`, `senses.translational`, `not_for` and `false_friend` make no claim about whether the image was lost or kept. The editor's reading at 15310-15311 ("the image of God is defaced, but not effaced") is not voiced anywhere in the record.

### Item 2 detail: alx.dw.god

Record: "On others they said only that a thing is so. They left the how and the where from for lovers of wisdom to search out. Where the soul comes from was one such point." anf04 22447-22451: "while on other subjects they merely stated the fact that things were so, keeping silence as to the manner or origin of their existence; clearly in order that the more zealous of their successors, who should be lovers of wisdom, might have a subject of exercise". "The how" is "the manner", "the where from" is "origin". The quoted span "lovers of wisdom" matches line 22450 exactly. The next sentence stands on 22531-22537 ("with respect to the soul, whether it is derived from the seed ... is not distinguished with sufficient clearness in the teaching of the Church"). No ranking, added link or false limit.

### Item 3 detail: alx.dw.doubt

Record: "Origen marked his own searching as discussion, not fixed teaching. Clement knew of people of double mind, who doubt in their hearts. He said teaching and proofs steady a wavering mind." anf02 31437-31440: "Divinely, therefore, the power which spoke to Hermas by revelation said, 'The visions and revelations are for those who are of double mind, who doubt in their hearts if these things are or are not.'" The span "who doubt in their hearts" matches exactly. Dropping "if these things are or are not" removes the dangling "these things" that round 2 Finding 4 flagged, and claims nothing the passage does not hold. "Knew of" does not put Hermas's words in Clement's mouth; Clement brings the saying in with approval ("Divinely"). The following sentence stands on 31441-31444 ("Similarly, also, demonstrations from the resources of erudition, strengthen, confirm, and establish demonstrative reasonings, in so far as men's minds are in a wavering state"), and "double mind" leads straight into "wavering mind". It reads in sequence.

## Findings

### 1. NON-BLOCKING. alx.term.eikon, `use_note.means`
Record's words: "Eikon meant God's image, given to each person at creation to know the Logos, effaced by sin and made new by the Word."
What the file says: npnf204 16718-16725, Athanasius's body text: "when the likeness painted on a panel has been effaced by stains from without ... in the same way also the most holy Son of the Father ... came to our region to renew man once made in His likeness". His own word for the image itself at 6.1 is "disappearing" (16307).
Why it could be stronger: in Athanasius's own text "effaced" is said of the painted portrait in the analogy, not of the image directly. `plain_meaning` keeps the frame ("like a portrait stained over"); `means` drops it and states it flatly. Nothing is wrong, since the analogy maps portrait to image, but a voice speaking from `means` could present the word as Athanasius's direct statement. The editor's introduction (15310-15311) reads the same passage as "defaced, but not effaced", so the bare word is the one place a reader might push back.
Minimal fix: "Eikon meant God's image, given to each person at creation to know the Logos. Sin stained it like a portrait, and the Word came to renew it."

### 2. NON-BLOCKING. alx.dw.doubt, `text`
Record's words: "Clement knew of people of double mind, who doubt in their hearts."
What the file says: anf02 31437-31440: "the power which spoke to Hermas by revelation said, 'The visions and revelations are for those who are of double mind, who doubt in their hearts ...'"
Why it could be stronger: the sentence is true and not misattributed. It does hide that the words are Hermas's, which Clement cites with approval. Naming the source would let the voice answer "where did he say that?" truly.
Minimal fix: "Clement quoted the Shepherd of Hermas on people of double mind, who doubt in their hearts."

## Outside scope (not counted)

alx.term.homoiosis, `senses.evidential` (not in this diff; last changed before 421dbfb5): "Athanasius traces the same image's damage and restoration from the Incarnation side (De Inc. 3, the "supra-natural gift of being in God's Image"; 6-7, the image "being effaced" and humanity "restored to the Grace of God's Image")." All three quoted spans are from the editor's italic section summaries, not Athanasius's text: npnf204 16146-16147 (§3 summary: "Hence the exceptional and supra-natural gift of being in God's Image"), 16296-16297 (§6 summary: "God's image was being effaced"), 16352-16354 (§7 summary: "need to be restored to the Grace of God's Image"). This is the same fault as round 2 Finding 1, and the project's own ruling (CiC_alx_Term_Gloss_Audit_2026-10-03.md line 616, cited in round 2) treats the §7 summary as the editor's. It should be fixed in a later pass. A possible fix on Athanasius's body text: "(De Inc. 6.1, "the rational man made in God's image was disappearing"; 14.1-2, the portrait renewed on the same wood)", with lines 16305-16308 and 16718-16730.

## What was searched

- `git diff 421dbfb5 41f0868a -- records/alx`; the three changed records read whole; `git log` on alx.term.homoiosis.
- npnf204 lines 16285-16320 (§6 title, summary and body), 16640-16740 (§13 body, §14 title, summary and body), 16142-16152 (§3 summary), 16347-16358 (§7 summary), 15172-15184 and 15300-15316 (editor's introduction); boundary lines 16305, 16308, 16718, 16730 printed singly.
- "effac", "obscur", "defac" across npnf204 (Athanasius's own text uses "effaced" only at 16719 in this treatise; the rest are editor's or other works).
- anf04 lines 22436-22456 and 22528-22540 (De Princ. Preface 3 and 5).
- anf02 lines 31420-31450 (Strom. I.29).
- Grep of `records/alx` for "never erased", "never destroy", "being effaced", "how and the why", "turned away, Athanasius"; one hit, in alx.term.homoiosis (outside scope, above). Grep of npnf204 for the three homoiosis quoted spans.
- The round 2 file, `alx_stretch_fix_recheck_round2_2026-12-20.md`, for the findings and fixes asked for.

Not checked: readability scores; the Greek behind the English; records outside the three changed, except the one grep hit above.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Third and last round; no blocking finding. Both non-blocking findings are wording only and were applied in the reviewer's sense, with no further review round: `use_note.means` of `alx.term.eikon` now says "stained by sin like a portrait" (kept to one sentence, as the use-note gate requires), and `alx.dw.doubt` says Clement quoted the words spoken to Hermas (Clement's own text names Hermas; the title "Shepherd" is the editor's). The alx records in this pass stand at Cleared review. The fault the reviewer saw in `alx.term.homoiosis` is outside this pass and is listed in the world's Open Gaps entry.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
