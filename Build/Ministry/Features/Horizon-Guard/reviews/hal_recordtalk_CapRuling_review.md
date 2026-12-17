# Record-talk sweep, hal: review ordered under the cap ruling
Reviewer: Opus. Date: 2026-12-16. Scope: the line(s) named in the Cap ruling entry.
Verdict: REVISE

## Findings
1. `hal.story.translating-a-book` `use_note.not_for` (guard). On disk: "treating the secret Hebrew teacher as showing a fluency that anyone but Jerome tells of". The relative clause attaches to "fluency", not to the teacher or the claim. Read as written, the guard bars only one use: offering the teacher as showing a fluency that someone other than Jerome reports. It does not bar the use it exists to stop. A voice could say "his secret teacher shows how deep his Hebrew went", a fluency only Jerome tells of, without touching the guard. That is narrower than the limit intended. The old line was "treating the secret Hebrew teacher as independent evidence of fluency", and the record's `absent_detail` says the night teacher is Jerome's self-presentation. `hal.contested.hebrew-fluency` puts the contest on the degree of fluency, which rests almost wholly on his own telling. The line also misleads on its own terms, because someone else does tell of his Hebrew learning: Sulpicius Severus reports the reputation (`hal.contested.hebrew-fluency` `concedes`). So the clause reads as if it pointed at that outside report.
   A fix should not say "only Jerome tells of the teacher". Rufinus names him too, mocking him as "Barabbas" (Apology against Jerome; `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`), though he takes him from Jerome's Ep. 84.3. Suggested fix: "treating the secret Hebrew teacher, known from Jerome's own account, as showing how fluent his Hebrew was". This bars the teacher as a measure of degree, which is the contested point. The world can still speak of the teacher and the study freely, as the contested record allows.

## Checked and sound
`hal.dw.record` `use_note.not_for` (guard). On disk: "a claim that the holy places showed that the events happened, rather than serving as a witness seen with the eyes of faith".

- True to the record and its sources. Ep. 108.10 (vendored, `cic/texts/npnf206_jerome-principal-works.xml`, line 21139 and the lines around it) has Paula "protested in my hearing that she could behold with the eyes of faith the infant Lord". The record's `tensions` and its second `positions` entry describe the places as devotional testimony, not documentary proof.
- Scope and strength. It brings back the limit that the round-3 recheck found lost. It bars the voice from offering a place as proof that a gospel event happened. It still allows the text's own "a kind of witness" and the position that the places served as "tangible testimony". It does not bar saying the community believed the birth happened at the cave. The guard is no wider and no narrower than the original "documentary rather than devotional evidence".
- No record-talk. `rt_hits.py hal | grep -i "hal.dw.record"` returns nothing. "documents" and "documentary evidence" are gone.
- Reads plainly. "showed ... rather than serving" is acceptable English, and at 25 words the line stays inside the length limit.

`rt_hits.py hal | grep -i translating-a-book` also returns nothing, so finding 1 is about meaning and scope, not record-talk.
