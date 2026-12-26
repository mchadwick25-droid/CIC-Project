# hal full read, review round 1, part 13

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`. Repo read only; this file is the one write.

VERDICT: PASS WITH NON-BLOCKING (6 changed records; 0 blocking findings, 5 non-blocking findings; 0 dates to restore; 2 unchanged records read again, no faulty sentence).

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| hal.contested.marcella-agency | claim (4 new sentences), held_against[0], concedes (one clause), locus, status, body cut | Pass. One non-blocking note on held_against[1] (unchanged count). |
| hal.contested.origenist-substance | claim (first sentence), held_against[0], both loci, status, body cut | Pass with two non-blocking locus fixes. |
| hal.contested.paula-jerome-relationship | concedes (two clauses), held_against[1] removed, both loci, status, body cut | Pass. |
| hal.contested.paula-renunciation-totality | held_against[0], concedes (two clauses), use_note.means, locus, status, body cut | Pass with two non-blocking notes. |
| hal.quote.a-follower-of-cicero-and-not-of-christ | divergence_note (one clause), locus line range, status, body cut | Pass. Pinned text and rendering intact. |
| hal.quote.a-man-truly-catholic | divergence_note, modern_lens_note (second sentence), use_note.means, not_for[1], locus, status, body cut | Pass. |

Front matter in all six: no confidence mark raised; `use_note.status` is provisional; body empty; `use_note.means` one sentence; `not_for` at most four lines; quote `text`, `speaker_or_author` and `license` untouched; no `sources` entry added or removed, no license line moved. No "modern", modern scholar's name or year after 420 is left in any contested `claim`.

## Findings

1. hal.contested.origenist-substance, `sources[1].locus` (Jerome's Apology), NON-BLOCKING. The locus says "Book I ch. 7 (... lines 51291-51296)" and "Book I ch. 15 (... lines 51668-51676)". The line numbers are right and hold the cited words ("the lapse of human souls, his prevarications about the resurrection ... on the restitution of all to a state of equality", 51291-51296; "due to sheer malice ... now that he is angry with me", 51674-51676). But the chapter labels follow the CCEL div ids (vi.xii.i.vii, vi.xii.i.xv), not the printed section numbers. The printed numbers are "6." (line 51265) and "14." (line 51650). Other hal records cite the same lines by the printed number: a locus elsewhere reads "Book I, secs. 3, 6 (... lines 51135-51144, 51282-51286)". Fix: write "Book I sec. 6" and "Book I sec. 14".

2. hal.contested.origenist-substance, `sources[0].locus` (Rufinus's Apology), NON-BLOCKING. "the three teachings charged, Book I ch. 10 (... lines 46795-46802)". Those lines name two: "there is to be a restitution of all things" and "souls have been made before their bodies" (npnf203, 46795-46801). The risen body is not in them; it is in Jerome's Apology at 51293-51294 and in Rufinus's own creed before ch. 10 (46768-46790). Fix: "two of the teachings charged, Book I ch. 10".

3. hal.contested.paula-renunciation-totality, `held_against[0]`, NON-BLOCKING. New words: "he must assure readers that he adds and exaggerates nothing, against critics who say he draws on his imagination". Ep. 108 sec. 15 (npnf206, 21415-21420): "I call God to witness that I am no flatterer. I add nothing. I exaggerate nothing. ... My carping critics must not insinuate that I am drawing on my imagination". Jerome heads off a charge; he does not report that critics made it. Fix: "he assures readers that he adds and exaggerates nothing, so that carping critics may not say he draws on his imagination".

4. hal.contested.paula-renunciation-totality, `claim` (unchanged) and `held_against`, NON-BLOCKING (could be stronger). The claim says Paula "left her children's expected inheritance to God's poor ... as Ep. 108 presents it". Sec. 5 (20945-20947) bears it: "she robbed her children ... she was leaving to them a better inheritance in the mercy of Christ". But sec. 6 (20993-20994) says "Before setting out she gave them all that she had". The letter holds both, and this tension bears straight on the contested "totality". The fixer saw it and left it. Fix (optional): add to `held_against`: "the same letter also says that before she sailed she gave her children all that she had".

5. hal.contested.marcella-agency, `held_against[1]` (unchanged), NON-BLOCKING. "a dozen-plus scriptural questions answered by Jerome". Several of the letters counted print in this edition only as the editor's summaries: Ep. 25 (line 7176), 26 (7189), 28 (7296), 29 (7315), 34 (7527), 59 (14174, "An answer to five questions put to Jerome by Marcella"). The count leans on the editor for its number, though her questions also stand in letters given in full (Ep. 42 sec. 1, "The question you send is short", line 8399). The field is etic and the point is true. Fix (optional): "many scriptural questions answered by Jerome".

## Checks that passed (changed sentences)

- marcella-agency `claim`: Ep. 127 sec. 7 (26177-26189): "after my departure from Rome, in case of a dispute arising as to the testimony of scripture on any subject, recourse was had to her to settle it"; "the male sex many of whom (including sometimes priests) questioned her concerning obscure and doubtful points". No house; "at times priests", not "Roman clergy". True. `held_against[0]`: sec. 1 "allowed two years to go over without making any sign" (25958-25959); sec. 7 "not as her own but as from me or some one else" (26182-26184); sec. 9 she "threw herself into the breach ... publicly withstood its teachers" after "the confutation set forth by my supporters" (26239-26248); sec. 10 "ill natured persons might fancy me ... to be giving vent to my own rancour" (26286-26289). True. Locus ranges begin inside their sections (sec. 9 opens at 26211, sec. 10 at 26249). Removal of "modern analysis (Cain)": Cain is in no vendored file; right to remove, and the point is kept on the letter itself.
- origenist-substance `claim`: "broke the friendship of Jerome and Rufinus": Jerome's Apology, next chapter, "This abandonment of friendship" (npnf203, 51680). The three teachings: 51291-51296. True; "our community" rightly gone (etic record). `held_against[0]`: Rufinus Book II sec. 29 (50142-50147) "no care for the faith or for truth ... nothing but rivalry with his fellow men in his heart, nothing but malice and envy in his mind"; Jerome Book I sec. 14 (51671-51676). Jerome puts his charge as a dilemma that ends in "sheer malice" and "angry with me"; "come from malice and anger" is a fair short form. Removal of "Elizabeth Clark's The Origenist Controversy": unvendored; right.
- paula-jerome-relationship `concedes`: "twenty years at Bethlehem": Ep. 108 sec. 35 (22236-22237) "five years at Rome and twenty years at Bethlehem". Shape (b) holds. "a witness hostile to Jerome": Palladius ch. 36 (Clarke, line 435, chapter head 431) "qualities of temper so disastrous", ch. 41 (line 475, head 473) "he hindered her by his jealousy". Both inside the source record's scope (chs. 36 and 41). Quotations in `held_against[0]` match line 475 and line 435 word for word. Removal of the Feichtinger line: unvendored; right; the contest stays whole in `held_against[0]`.
- paula-renunciation-totality: "a monument to her memory": sec. 34 (22189-22190) "In this letter 'I have built' to your memory 'a monument more lasting than bronze'". "told throughout Ep. 108 and denied by no other teller": Palladius chs. 36 and 41 say nothing of her money; no other hal edition speaks of it. True. "epitaph genre" removed: the word stands only in the editor's headnote (line 20807); right.
- follower-of-cicero `divergence_note`: "from many years before the letter": Ep. 22 sec. 30 (6461) "Many years ago". The vow and the defence: Jerome's Apology Book I sec. 31 (npnf203, 52448-52452) "He brings against me the charge of perjury and sacrilege ... the promise which I once made when I dreamed" and the next section "throws in my teeth a mere dream" (52538). New range 6461-6489 opens at the "30." line and holds the quote (6479-6489). Pinned `text` and `modern_rendering` unchanged.
- a-man-truly-catholic: Postumianus as speaker. Dialogue I.7 runs on in the first person ("Accordingly, when I came to Alexandria", npnf211, 2869-2870) into I.8 ("setting out from that place, I made for the town of Bethlehem", 2885-2886), and I.9 names the speaker: "Let rather, Postumianus, your discourse to us about the East ... be resumed. 'Well,' says he, 'as I had commenced to relate, I stayed with Hieronymus six months'" (2948-2952). The new locus clause cites I.9, inside the source record's scope (Dialogi I.8-9). It corrects the speaker of an existing quote and adds no claim that rests on I.7. "at a distance" rightly gone: I.8 "Having already in my former journey become acquainted with Hieronymus" (2891-2892). New lens sentence: the quote says "This fact influenced me greatly"; "what weighed with this speaker" is fair; the old "trustworthy ... because he had changed his mind publicly" was an added causal link and is rightly gone.

## Dates to restore

None. No AD year or span was removed or changed on the editor's dating. "nineteen years" became "twenty years at Bethlehem" in paula-jerome-relationship because Ep. 108 sec. 35 says twenty: a span a vendored text contradicts, not a date to restore (see the lead item on OG-24).

## Rulings on the fixers' unsettled items

- marcella-agency, "After 385" and years 385-410: policy (dates rule); kept; for the lead.
- marcella-agency, the count in `held_against[1]`: fair as an etic statement, but the number leans partly on the editor's summaries; non-blocking (finding 5).
- marcella-agency, house and "Roman clergy" elsewhere: listed below for the build thread.
- origenist-substance, years 393-403: policy; kept.
- origenist-substance, `relations` to the Philocalia: never-change field; left.
- paula-jerome-relationship, years 385-404: policy; kept.
- paula-jerome-relationship, "nineteen years" and OG-24: contradicted. Ep. 108 sec. 35 (22236-22237) gives "twenty years at Bethlehem"; the fix is right. The OG-24 entry is for the lead.
- paula-jerome-relationship, Palladius ch. 46 and Clarke's endnote 292.4 for "a milieu friendly to Rufinus": outside the source record's scope (chs. 36, 41); not used; possible widening for the lead.
- paula-renunciation-totality, years 382-404: policy; kept.
- paula-renunciation-totality, claim readability: not a truth matter; no ruling needed. The claim itself: fair as "as Ep. 108 presents it" (secs. 5, 15, 31), with the sec. 6 tension noted in finding 4.
- follower-of-cicero, "writing to Eustochium in 384" and years 374-384: policy; kept.
- follower-of-cicero, locus "the dream at Antioch during the illness of 374": the town and year are the editor's (Ep. 22 sec. 30 says only "on my way to Jerusalem", 6464). The locus is not spoken; for the lead.
- follower-of-cicero, no `sources` entry for Jerome's Apology though the divergence_note cites it: the sentence is supported (52448-52452, 52538); adding an entry is optional and not a fault in this pass.
- a-man-truly-catholic, "around 404" and years 393-404: policy; kept.
- a-man-truly-catholic, `speaker_or_author` "Sulpitius Severus, Dialogues" while the words are Postumianus's: supported reading is Postumianus (I.9, 2948-2952); never-change field; for the lead (always-at-his-books already names Postumianus).
- a-man-truly-catholic, Sulpitius I.7 scope: already on the lead's list.

## Second read of unchanged records

Both unchanged records in this part were read sentence by sentence (there were only two).

- hal.quote.always-at-his-books: `text` matches npnf211 lines 2960-2962 word for word, in Dialogue I.9 (inside scope). Speaker Postumianus: 2948-2952. "at Bethlehem": I.8 (2885-2889). `modern_rendering` adds and drops nothing. `not_for` true. No faulty sentence.
- hal.quote.boxwood-letters: `text` matches npnf206 lines 20402-20404 word for word, Ep. 107 sec. 4. "Laeta": sec. 2 "Laeta my most devout daughter" (20318). "infant daughter Paula": the headnote says "infant", and the letter's own words bear it ("the little one's faltering lips", 20300-20301; "Its tongue must be steeped while still tender", 20398). Limit "no text of ours says it was practiced": "boxwood" occurs once in npnf206; Ep. 108's notice of the child tells nothing of letters. True. No faulty sentence.

## Matters several records tell (as my set touches them)

- 4, Marcella: Ep. 127 sec. 7 names no house; "sometimes priests"; "as from me or some one else". marcella-agency now tells it that way. No record in my set tells it otherwise.
- 6, Paula: "twenty years at Bethlehem" (sec. 35). paula-jerome-relationship and paula-renunciation-totality ("two decades") agree.
- 9, Rufinus: origenist-substance says "broke the friendship"; it does not say "oldest" or "since their student days". Agrees.
- 10, the dream: follower-of-cicero voices no town or year; Jerome's Apology calls it "a mere dream" (npnf203, 52538) and answers the "perjury and sacrilege" charge (52448-52449). Agrees.
- 13, "senatorial": paula-renunciation-totality `concedes` keeps "an enormous senatorial fortune" (unchanged words). Ep. 108 never says "senatorial"; it gives "Of the stock of the Gracchi and descended from the Scipios" (20814-20815) and a "formerly wealthy house" (20937). I rule it fair as an etic gloss on that lineage. No finding.

## For the project lead

- The dates rule items above ("after 385", "384", "around 404", use_note.years), all kept.
- OG-24 lists "nineteen years" as waiting on you; the pass followed Ep. 108 sec. 35 and wrote "twenty". Confirm.
- Possible widening: Palladius ch. 46 for Rufinus's side; Sulpitius I.7 for a-man-truly-catholic (already listed).
- `speaker_or_author` of a-man-truly-catholic names Sulpitius; the speaker is Postumianus.
- follower-of-cicero locus still names Antioch and 374 (editor's).
- `hal.figure.marcella` `dates.floruit` still says "a standing point of scriptural reference for Roman clergy" (a never-change field), now against the corrected claim of marcella-agency.

## For the build thread: same fault elsewhere

- `hal.figure.marcella` `dates.floruit`: "for Roman clergy" (Ep. 127 sec. 7 says "sometimes priests").
- `hal.story.marcella-standing` `retrieval.retrieve_when`: "Marcella's standing among the Roman clergy" (never-change field; note only).
- `hal.contested.ep46-authorship` `held_against`: "the scholarly consensus (Nautin's stylistic analysis; Cain)", the same unvendored-scholar fault the pass removed from three records in my set.
- The fixer's notes also name `hal.gravity.marcella-authority` description and manifestations[0] for the house and "Roman clergy" (outside my set; not re-checked here).

## What was searched

- `git diff 3a71d46a bbdb13a8` for the six changed records; each record read whole; each notes file read.
- npnf206: Ep. 127 secs. 1, 7, 9, 10 (25946-25962, 26170-26292; section heads at 26211, 26249); Ep. 108 secs. 1, 5, 6, 14-15, 34, 35 (20805-20818, 20936-20994, 21410-21483, 22186-22237); Ep. 22 sec. 30 (6455-6490); Ep. 107 secs. 1-4 (20265-20410, and "Laeta" in the letter); editor's summaries of Epp. 25, 26, 28, 29, 34, 37, 59; "senator" across the file.
- npnf203: Rufinus's Apology Book I sec. 10 (46768-46832), Book II sec. 29 (50099-50150); Jerome's Apology Book I secs. 4, 6, 14-16, 31-32, Book III sec. 22 (51181-51298, 51648-51680, 52440-52466, 52533-52557, 55415-55432); the chapter list of both works to match printed numbers to div ids; "dream" after line 50800; every hal locus citing `hal.source.jerome-apology-rufinus`.
- npnf211: Dialogue I.7-I.9 (2834-2964) and its chapter heads.
- Palladius (Clarke): chapter heads 420-476; lines 435 and 475.
- Source records: jerome-ep127, jerome-ep22, palladius-lausiac, sulpitius-dialogues (scope lines).
- Across `records/hal/`: "nineteen", "Roman clergy", "her own house", "Cain", "Feichtinger", "Clark", "senatorial".
- Not checked: readability scores (no tool run); records outside my set beyond the greps named.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
