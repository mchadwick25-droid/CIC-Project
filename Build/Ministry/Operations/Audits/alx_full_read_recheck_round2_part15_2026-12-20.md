# alx full-read fix pass: targeted recheck, round 2, part 15

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-alx`, HEAD `310dbeba`. Round 1 saw `ef6f6dd8`. Base `6a47f10f`.

VERDICT: PASS (0 blocking, 0 non-blocking)

The fix round touched three of my seven records: alx.contested.allegory-from-within, alx.contested.desert-attribution and alx.contested.ecology-wide-primacy. The other four (origen-positions, someone-like-me, who-was-jesus, woman-authority) are not in the round's diff. All seven front matters parse as YAML.

## Table of round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking, false limit) | ecology-wide-primacy `concedes` | Yes | Contra Celsum I.9, anf04 36365-36375; Paidagogos III.11, anf02 26367-26372; Palladius IV.1, line 211 |
| Finding 1, same fault in `use_note.means` (named in task message) | ecology-wide-primacy `use_note.means` | Yes | Same passages; alx.demo.someone-like-me |
| Finding 2 (blocking, sacramental channel removed) | ecology-wide-primacy `concedes` | Yes | Stromateis I.1, anf02 27352-27356; Paidagogos I.6, anf02 19414-19422; alx.demo.someone-like-me |
| Finding 3 (Paul the Simple as unlettered) | ecology-wide-primacy `held_against[1]`, `concedes` | Yes | Palladius XXII.1, line 355 |
| Finding 4 ("only from outside") | ecology-wide-primacy `held_against[0]` | Yes | HE VI.5.3-7, npnf201 32968-33006 |
| Finding 5 ("nearby") | desert-attribution `held_against[0]` and locus | Yes | Vita 3, npnf204 31277-31285 |
| Finding 6 ("uneven ... yet") | desert-attribution `held_against[1]`; ecology-wide-primacy `held_against[1]` | Yes, in both | Vita 72, npnf204 32982-32984; Vita 81, 33196-33201 |
| Finding 7(a) (Coracion alone) | allegory-from-within `concedes` | Yes | HE VII.24.9, npnf201 41374-41381 |
| Finding 7(b) ("Nepos of Arsinoe") | allegory-from-within `held_against[0]` | Yes | HE VII.24.1, npnf201 41288; VII.24.6, 41342-41349 |
| Faulty rulings | none (round 1 found no unsettled item about a spoken sentence) | n/a | n/a |
| Dates to restore | none listed | n/a | `git diff 6a47f10f 310dbeba` on all seven records: no year or span changed; every `use_note.years` as at base |

## Checks, item by item

**Finding 1, `concedes`.** New words: "Confirmed for those who could read, and claimed by teachers of this world for simple believers too." and "Origen says the great mass of simple believers were changed in their ways through simple faith. He says it as a teacher, about believers everywhere. Clement tells those who cannot read that faith is taught without letters. Palladius counts Didymus, who never learned to read, among those made perfect in the Church of Alexandria. But outside desert tellings such as Antony and Paul the Simple, no text here shows from within how the rural, Coptic-speaking majority of Egypt was changed."
- Contra Celsum I.9, anf04 lines 36365-36375: "the great multitude of believers, who have washed away the mire of wickedness ... to have become reformed and improved in their habits ... which they have obtained through a simple faith". Fair synthesis.
- Paidagogos III.11, anf02 lines 26367-26371: "It is said, I have not learned letters; but if thou hast not learned to read ... it is taught without letters". Matches.
- Palladius IV.1, line 211: "VERY many indeed of the men and women who reached perfection in the Church of Alexandria ... Among these was Didymus ... he had never learned to read nor gone to school." Matches.
- The old flat limits ("is not shown"; "no text here shows the unlettered being formed within") are gone. The limit now names the rural, Coptic-speaking majority, as round 1 asked. Didymus is Alexandrian, not rural, so he does not break it.

**Finding 1, `use_note.means`.** Old: "is contested and confirmed only for those who could read." New: "The claim that Scripture and the soul's change shaped all of Egypt, even the rural folk who could not read, is contested, since no text here shows it from within." The false limit is gone. "It" is the whole claim, all of Egypt. No passage I opened shows that from within; the desert tellings show single persons, and the record keeps them as bridges that only "seem" to reach past (`held_against[1]`; `not_for` "treating the Antony material as a settled bridge"). So the sentence is true and agrees with `concedes`. Checked against alx.demo.someone-like-me: that record says "What reached everyone was the water and the table ... That door, at least, we can show you was open." That speaks of the sacraments reaching all, not of the soul's change being shown from within. The `means` sentence does not deny it, and `concedes` now carries the same sacramental channel (next item). The two records now agree.

**Finding 2.** New words: "Clement says that by custom some bid each one of the people take a part in the Eucharist. He holds with Paul that bond and free were all baptized into one body." Stromateis I.1, anf02 lines 27352-27356: "as also some in the dispensation of the Eucharist, according to custom enjoin that each one of the people individually should take his part". Paidagogos I.6, anf02 lines 19419-19422: "all who have abandoned the desires of the flesh are equal and spiritual before the Lord. And again he writes in another place: 'For by one spirit are we all baptized into one body, whether Jews or Greeks, whether bond or free'". The fixer's narrowing to "some bid ... by custom" is closer to the text than round 1's wording. The fixed Clement shape holds: the record states the equality and says nothing of "knowledge for all".

**Finding 3.** New words: "Palladius calls Paul guileless and simple. He does not say whether Paul could read." Palladius XXII.1, line 355: "A certain Paul, a rustic peasant, exceedingly ... guileless and simple". Matches. `concedes` no longer counts Paul among the unlettered.

**Finding 4.** New words: "These texts show both, but mostly from outside. ... Eusebius tells that a soldier, Basilides, and many others in Alexandria came to faith after Potamiaena's death. He does not say whether they could read." HE VI.5.3-6, npnf201 lines 32970 ("Basilides, one of the officers of the army, led her to death"), 32983-32998 (he confesses, is baptized, is beheaded), and "And many others in Alexandria are recorded to have accepted speedily the word of Christ in those times." No line says whether any could read. True. The closing limit now reads "the rural majority who could not read", which agrees with Didymus.

**Finding 5.** New words: "and from other good men he went out to find." Vita 3, npnf204 line 31282: "then if he heard of a good man anywhere, like the prudent bee, he went forth and sought him". Matches. The locus phrase was changed to "good men he went forth to seek", also true.

**Finding 6.** Both records now read: "The Life says Antony had not learned letters. It also says he wrote an answer to the emperors. It does not say how he wrote it." Vita 72: "although he had not learned letters"; Vita 81: "wrote an answer approving them". The added contrast link is gone in both fields.

**Finding 7(a).** New words: "Some of the others said they were glad of the meeting." HE VII.24.9, npnf201 lines 41378-41381: "And some of the other brethren expressed their gratification at the conference". Matches.

**Finding 7(b).** New words: "Nepos, a bishop in Egypt whose teaching held the Arsinoite district". HE VII.24.1, line 41288: "Nepos, a bishop in Egypt"; VII.24.6, lines 41342-41349: "When I was in the district of Arsinoë, where, as you know, this doctrine has prevailed for a long time". Fair synthesis; agrees with `concedes` ("the teaching Nepos stood for had long prevailed").

## New `sources` loci

All checked line by line: Stromateis I.1 (27352-27356), Palladius IV.1 (211), HE VI.5.3-7 (32969-33005), Paidagogos I.6 (19414-19422) and III.11 (26363-26372), Contra Celsum I.9 (36365-36375), HE VII.24 (41288-41289, 41344-41381), Vita 3 (31277-31286). Each line range holds the words named. The two new entries, alx.source.clement-paidagogos and alx.source.origen-contra-celsum, name source records that exist, are not duplicates, and each has exactly `source_id`, `locus`, `license`.

## Findings

None.

## Self-consistency

Each changed record was read whole after the fixes. ecology-wide-primacy: `held_against[0]` ("mostly from outside"), `held_against[1]` (Paul and Antony as bridges that seem to reach past), `concedes` (readers confirmed; teachers' claim for simple believers; rural majority unshown) and `use_note.means` now tell one story. desert-attribution and allegory-from-within read cleanly. No changed field is emic. No contested `claim` changed. No "modern", modern scholar or late year was added anywhere.

## What was searched

- `git diff ef6f6dd8 310dbeba` and `git diff 6a47f10f 310dbeba` on all seven records; `--name-only` listing for the round, which touches three of them.
- The "Round 1 review fixes" sections of the three changed records' notes files.
- Passages opened: anf02 lines 19412-19423, 26360-26374, 27350-27357; anf04 36362-36376; npnf201 32966-33006, 41286-41290, 41342-41350, 41374-41382; npnf204 31276-31287; Palladius lines 209-212, 353-357. Line numbers confirmed by grep.
- `records/alx/source/` for the cited source records and for any vendored Didymus text (none).
- YAML parse of all seven front matters.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
