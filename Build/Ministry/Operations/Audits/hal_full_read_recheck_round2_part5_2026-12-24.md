# hal full-read fix pass: independent review, round 2 (targeted recheck), part 5

Reviewer: independent Opus review, round 2 (targeted recheck)

State read: `78df7a85`. Round 1 state: `79918c49`. Base: `3a71d46a`. Line numbers are in
`cic/texts/npnf206_jerome-principal-works.xml` unless a file is named.

VERDICT: REVISE (1 blocking, 2 non-blocking). All 6 round 1 findings and the 1 faulty ruling were
applied. The blocking finding is a false limit that the round 1 wording for finding 1 brought in.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 | hal.term.propositum | Yes as asked, in 6 fields; but the new words make a wider limit that a vendored note contradicts (finding 1 below) | 5488-5489; 12471-12477 |
| Finding 2 | hal.term.renuntiatio | Yes | Ep. 108 secs. 5, 14 (20936-20938, 21406-21409); Ep. 77 sec. 6 (17539-17542) |
| Finding 3 | hal.term.scriptorium | Yes | wording only |
| Finding 4 | hal.term.virginitas | Yes in `false_friend[0]`, `use_note.means` and also `senses.evidential`; partly for the record as a whole, since `senses.translational` has the same fault (finding 2 below) | npnf203 50530-50540, 50742-50749 |
| Finding 5 | hal.term.vulgata | Yes | npnf101 32540-32558 |
| Finding 6 | hal.gravity.ascetic-renunciation | Yes | Ep. 108 sec. 17 (21506-21518); Ep. 77 sec. 2 (17368-17374) |
| Ruling, evidential "standard status" | hal.term.vulgata | Yes (same edit as finding 5) | npnf101 32540-32558 |
| Dates to restore | all eight | None listed. The diff from the base removes or adds no year in a spoken field. `use_note.years` is unchanged in all eight | `git diff 3a71d46a 78df7a85` |
| Items in other parts' files | scriptorium (part 17), vulgata (parts 2 and 3) | Nothing asked of these records; they are named as already right | grep of round 1 files |

hal.term.vidua and hal.term.xenodochium had no finding and were not changed in this round.

## Findings

1. hal.term.propositum, `plain_meaning`, `senses.translational`, `quick_meaning`, `use_note.means`.
   BLOCKING (false limit; changed in this round).
   - Words: "We cannot show this Latin word used of the women of our circle in our letters."; "We
     cannot show him using this Latin word for the women of our circle, so take it as a fair name for
     that resolve, not as his own word."; "We cannot show the word itself used for the women of our
     circle."; "though we cannot show this word used of the women of our circle."
   - Passage: Ep. 54 sec. 6, Jerome to Furia, lines 12474-12477: "I have spoken thus, my daughter in
     Christ, not because I doubt that you will be faithful to your vows", with the translator's note
     on "vows": "Propositum. The word was passing from the meaning of a purpose into that of a formal
     vow." So the vendored volume shows that this is Jerome's own word, in his own letter, for a Roman
     widow's vow.
   - Furia stands close to the circle. Sec. 2 (12354-12359): "I say nothing of Paula and Eustochium,
     the fairest flowers of your stock", and "Blæsilla too I pass over who following her
     husband—your brother—to the grave". Jerome had not met her (sec. 3, 12379-12380,
     "Except by letter we have no knowledge of each other"), so one may argue she is outside "our
     circle". The words "not as his own word" fail either way.
   - Why: the scope rule says a limit is softened when a vendored text contradicts it, registered or
     not. Before this round the limit could be read as speaking of Eustochium alone, the only woman the
     record names. The new words widen it to every woman of the circle. The fixer's notes and round 1
     both list the line 12475 hit but set it aside as unregistered. That bars building on it. It does
     not save a limit it contradicts.
   - Minimal fix (narrow the limit to the woman the record names; add nothing on Ep. 54):
     - `plain_meaning`: "The vowed resolve behind a chosen ascetic life. We cannot show that Jerome
       used this Latin word to Eustochium."
     - `senses.translational`, last sentence: "We cannot show that he used this Latin word to
       Eustochium, so take it as a fair name for her resolve."
     - `quick_meaning`: "A vowed ascetic way of life. We cannot show that Jerome used the word itself to
       Eustochium."
     - `use_note.means`: "The vowed resolve that Jerome calls a monastic vow, though we cannot show that
       he used this word to Eustochium."
     - `use_note.not_for[0]`, to agree: "claiming Jerome used this exact word to Eustochium, or that the
       women of our circle used it"
   - `false_friend[1]` ("proof that the women of our circle used this exact word themselves") speaks of
     the women's own use. It is true and stands. `senses.evidential` ("We cannot show that he used this
     very Latin word for her") is already right.

2. hal.term.virginitas, `senses.translational`. NON-BLOCKING (outside the diff; the hostile-teller rule).
   - Words: "We argued for that order in public and were blamed for it in our own day."
   - Passage: the only registered ground the record cites for the blame is Rufinus. npnf203
     50535-50536: "They were read by a great many people, and almost every one was offended by them";
     50743-50744: "men were already reading them and finding fault with them".
   - Why: this round named Rufinus in the other three fields that tell this. This field still states it
     flatly as ours. It is not untrue: Jerome says the same of himself in the unregistered Ep. 48
     (9610-9611, "I am said to condemn it"). So it does not block.
   - Minimal fix: "We argued for that order in public. Rufinus says that many blamed us for it."

3. hal.term.xenodochium, `senses.informational`. NON-BLOCKING (outside the diff; matter 6).
   - Words: "She paid for that welcome with wealth she chose not to leave to her heirs."
   - Passages: Ep. 108 sec. 5 (20944-20945) "So lavish was her charity that she robbed her children";
     sec. 6 (20992-20994) "Before setting out she gave them all that she had, disinheriting herself
     upon earth"; sec. 15 (21470-21472) "My prayer is that I may die a beggar not leaving a penny to my
     daughter".
   - Why: matter 6 sets sec. 6 beside sec. 5. "Her heirs" tells only one side: Jerome also says that
     she gave her children all she had before she sailed, and the guest house came after that. Of
     Eustochium the sentence is plainly true.
   - Minimal fix: "She paid for that welcome with wealth she chose not to leave to her daughter." The
     cited sec. 15 lines carry it.

## New and changed sentences, passage by passage

- renuntiatio `senses.translational`, "had given great fortunes to the poor, and raised monasteries and
  a hospital": true. "all the riches of which she spent upon the poor" (20937-20938); "till she could
  build the requisite cells and monastic buildings" (21408-21409); "she laid out this for the benefit
  of the poor. She was the first person to found a hospital" (17541-17542). The three new locus clauses
  hold their words: sec. 5, 20936-20938; sec. 14, 21406-21409 (the guest house is named on 21409);
  Ep. 77 sec. 6, 17539-17542.
- scriptorium `false_friend[0]`, "a formal, named institution": sound. The limit "No text of ours names
  a room or house where they worked" stays true (47119-47125 names copyists, no room).
- virginitas `false_friend[0]`, `senses.evidential`, `use_note.means`: each now gives the offense or
  the withdrawal as Rufinus's word. "many" is inside "a great many people, and almost every one". The
  new locus clause is right: section 44 opens the chapter "An appeal to Pammachius", it is in Rufinus's
  own voice, and 50742-50749 hold "he withdrew them from the hands of the readers". Both sections are in
  div vi.xi, which is registered. "A virgin's life kept for God" is a fair new opening for the means.
- vulgata `senses.evidential`, "In our day it was not yet the one Latin Bible of the whole church.":
  true. A bishop "was compelled to correct your version in that passage as if it had been falsely
  translated" (npnf101 32554-32555).
- ascetic-renunciation `description`: "alms alone are not the highest virtue" is Ep. 108 sec. 17
  (21507-21508, "it is not in these that the highest virtue consists"). "the body is the harder test" is
  a fair reading of the Job argument there (21508-21514). "harder to part with pride than with gold" is
  Ep. 77 sec. 2 (17373-17374). Each is now tied to its own letter, so Ep. 77's "Her alms are greater
  still" (17368) no longer stands against it.

## Matters several records tell

- 2 (Blaesilla): renuntiatio `personal` and ascetic-renunciation `manifestations[3]` give the death by
  fasting as the crowd's word (8109-8117). Neither makes it the cause of the departure. Right.
- 4 (Marcella): ascetic-renunciation has her "household at Rome"; vidua has "a household discipline at
  Rome". No house of study, no "Aventine". Right.
- 6 (Paula): "died in debt" (21480-21481) right in renuntiatio. vidua's "the monastery she led" is the
  women's house (21691-21700). scriptorium gives the hours. See finding 3 for xenodochium.
- 7 (Bethlehem's people): scriptorium tells of secretaries and copyists as Jerome does. Right.
- 8 (Oea): vulgata says "tumult". Right.
- 14 (limits in our own words): none of the archivist phrases stands in a sentence this round wrote.
- 15 (prefaces): vulgata says "book by book" and "Some finished work was sent to Paula and
  Eustochium". It does not claim a dedication for every book. Right.
- 1, 3, 5, 9 to 13: not told in these eight records.

## For the project lead

- Possible widening: Ep. 54 to Furia (12320 on). It is the one place in the vendored volume that shows
  the word propositum in a letter of Jerome's.
- Unvoiced fields round 1 already listed stay as they were (propositum and scriptorium
  `divergence_note` and `retrieval.prefer_instead`; vulgata `world_word`). Not raised again.

## What was searched

- `git diff 79918c49 78df7a85` and `git diff 3a71d46a 78df7a85` for the eight records; each record read
  whole; each notes file's "Round 1 review fixes" section and its limit tests.
- Every locus line range added or changed in this round printed and read, with the section starts.
- npnf206 for "propositum", "Furia", "Jovinian" and wording on condemning marriage; npnf203 for
  "Jovinian"; `records/hal` for "circle", "heirs" and "gave them all".
- Source records for rufinus-apology, jerome-ep77 and jerome-ep108 (scope).
- Front matter of all eight loaded: no source appears twice, every entry has `source_id`, `locus` and
  `license`, every body is empty, every status is `provisional`. No new `sources` entry was added to
  these eight in this round. None of the eight has a recorded telling.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
