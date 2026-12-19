Review round 2 (targeted recheck), alx record stretch revision, 2026-12-19, reviewer: independent Opus subagent

Verdict: PASS WITH NON-BLOCKING

Scope: branch `claude/records-stretch-revision`, commit 0c7ddcc7 (round 1 reviewed 28da8c69). Records rechecked: `records/alx/doctrinal_witness/alx.dw.councils.md`, `alx.dw.empire.md`, `alx.dw.god.md`, `alx.dw.original-sin.md`, `records/alx/force/alx.force.post-nicene-authority-shift.md`, `records/alx/term/alx.term.psyche.md`; `records/alx/source/alx.source.athanasius-contra-gentes.md` is not in the diff and was not reopened. Read: the round 1 alx file and its disposition; `git diff 28da8c69 HEAD -- records/alx/`; a word-level diff (whitespace collapsed) of each file, which shows every real change maps to a round 1 finding or a listed new locus. Opened: npnf203 Jerome De viris, chapter heading "Chapter LIV" (Origen) and lines 40520-40540; npnf202 Socrates I.13 (chapter heading 3846-3847, text 3895-3916 with endnote 201); anf02 Protrepticus (div2 "Exhortation to the Heathen" at 15090; Chapter XI heading and 18236-18256); npnf204 Festal Index VIII-XI (64140-64190) and Ad Afros heading (60495-60506). Source records for the new loci exist and name the cited files (alx.source.jerome-de-viris -> npnf203; alx.source.socrates-historia-ecclesiastica -> npnf202; alx.source.clement-protrepticus -> anf02, thml_div vi.ii). All six front matters parse as YAML; bodies empty; `use_note.status: provisional` where present.

## Recheck of round 1 findings

1. FIXED. "Eusebius says a deed of Origen's youth was all Demetrius could hold against him. Jerome says Demetrius was angry that bishops in Palestine had ordained him." npnf203 40534-40538 (De viris LIV): "journeying to Athens, by way of Palestine ... having been ordained presbyter by Theoctistus and Alexander, bishops of Cæsarea and Jerusalem, he offended Demetrius, who was so wildly enraged at him that he wrote everywhere to injure his reputation." Supported; division right. ("Palestine" stands at 40534, one line above the cited range; harmless.) not_for[3] still says Eusebius gives only the boyhood deed and the false-belief ground is later; consistent with the new text.
2. FIXED. The blanket "After 325 the empire stood behind the council" is gone; text now attributes the summons and the edict to later tellers and says "Yet the emperor also turned on our own bishop." See new finding 1 for positions[2].
3. FIXED. positions[3]: "Clement called the Word our teacher and the physician of soul and body. Origen called God the physician of souls, who may wait so the cure is full." Now agrees with `text`.
4. FIXED. Protrepticus XI locus added and right (anf02 18243-18251, Chapter XI under "Exhortation to the Heathen": "Man, that had been free by reason of simplicity, was found fettered to sins"). use_note.means reworded as proposed.
5. FIXED. "From then on each of us sins by our own free choice."
6. FIXED. positions[1]: "Clement asked how a newborn who has done nothing could fall under Adam's curse. One conceived in sins, he said, is not himself in sin." Matches the Latin round 1 checked.
7. FIXED WITH NOTE. The stale sentence is deleted; the string now ends with a stray trailing space ("as Rufinus gave him. "). See new finding 3.
8. FIXED. "The wise soul lives in the body as a sojourner, ready to leave when called."
9. FIXED. "a soul is a substance that feels and moves."
10. FIXED. "Origen used a likeness from the sun."
11. FIXED. "And the Father is not without his Son, for the Son is with the Father."
12. FIXED in `text` ("Origen wrote that the apostles taught ..."). positions[1] still voices it flat; see new finding 2.
13. FIXED. Socrates I.13 locus added to councils and empire. npnf202 3911-3915: "in the consulate of Paulinus and Julian, on the 20th day of May"; endnote "May 20, 325 a.d.". Division right (Chapter XIII heading 3847). "In 325" and "in 325" in empire now stand on a cited locus.
14. FIXED. positions[2] "Athanasius and the bishops of Egypt wrote ...". npnf204 60499-60500: "Letter of Ninety Bishops of Egypt and Libya, including Athanasius." See new finding 4 for the pronoun that follows.
15. FIXED. "Athanasius said the council did not invent its words. It used them to guard what the fathers had handed down." The spoken citation is gone.
16. FIXED. "Later tellers" in both records.
17. NOT APPLIED as worded (reason holds). The text now reads "They say Gregory came into the city as bishop four days after one flight", "They" being the yearly notes. Festal Index XI, npnf204 64184-64187: "he was pursued in the night, and the next day he fled from the Church of Theonas ... Then, four days after, Gregorius the Cappadocian entered the city as Bishop." Supported by an already-cited locus (64140-64187); the Socrates II.11 conflation is no longer voiced. Nothing blocking remains.
18. FIXED. "Our bishop Dionysius fled under Decius and was sent away under Valerian."
19. FIXED. "Athanasius says the emperor gave him no hearing and sent him away into Gaul." Index VIII (64149-64150, "presented himself before the Emperor Constantine, and spoke plainly") no longer contradicts a flat statement.
20. FIXED. "Yet under an imperial command Athanasius rebuilt the Caesareum".
21. FIXED. The closing frame is deleted; the text now ends "It brought both help and a heavy hand at once." and reads whole.
22. FIXED. divergence_note: "it names only the first an exile outright; the others it tells as flights or withdrawals, though it counts his return in 362 among the pardon of those in exile."
23. FIXED WITH NOTE (applied in part; nothing blocking). The lead sentence no longer frames the yearly letters as written to hold churches to Nicaea. The kept sentence "With other bishops he also wrote to the churches of Africa" is close to the heading "To the Bishops of Africa" (60495-60496); "churches" for "bishops" is loose but not wrong.
24. FIXED. manifestations[0] "most years"; description "Most years"; now consistent with manifestations[2] and the description's last sentence.

## New findings

1. alx.dw.empire, `positions[2]`
   Record: "The emperor who stood behind Nicaea still sent him away to Gaul."
   Source: the only cited basis for the emperor summoning Nicaea and backing it by edict is Socrates I.8 (npnf202 2682-2690, 2962-2966), which `text` and the divergence note voice as "Later tellers say"; Apologia contra Arianos 59 and 87 (npnf204 24808-24858, 26114-26128), cited for Constantine, speak of his threat to Athanasius and the exile, not of his support for the council.
   NON-BLOCKING. The position states flat what the text now attributes; the claim itself is true to the later account, so the field is inconsistent rather than wrong.
   Fix: "Athanasius shows that empire and church did not simply merge. Later tellers say the emperor stood behind Nicaea, yet he still sent Athanasius away to Gaul."

2. alx.dw.god, `positions[1]`
   Record: "The Father is not without his Son, and the Spirit shares their honor. Our teachers did not all speak of this in one way."
   Source: anf04 22481-22483 (De Principiis, Preface 4, Rufinus): "the apostles related that the Holy Spirit was associated in honour and dignity with the Father and the Son"; the endnote at 22486-22492 quotes Jerome: "Origen declares the Holy Spirit to be third in dignity and honour".
   NON-BLOCKING. `text` now names Origen as the reporter (round 1 finding 12); the position still voices the Spirit's shared honor as the community's own flat claim. The second sentence softens it.
   Fix: "The Father is not without his Son. Origen wrote that the apostles taught the Spirit shares their honor. Our teachers did not all speak of this in one way."

3. alx.term.psyche, `confidence.divergence_note`
   Record: "... which is Origen as Rufinus gave him. " (closing quote after a trailing space)
   Source: n/a (left by the deletion in round 1 finding 7).
   NON-BLOCKING. Cosmetic.
   Fix: remove the trailing space before the closing quotation mark.

4. alx.dw.councils, `positions[2]`
   Record: "Athanasius and the bishops of Egypt wrote that the whole world had agreed to Nicaea. He said its words were received from the fathers, not invented."
   Source: npnf204 60499-60500 (Ad Afros, by ninety bishops); De Decretis 25 and 27 (npnf204 28363-28367, 28701-28717), Athanasius's own work.
   NON-BLOCKING. After the new compound subject, "He" no longer points clearly to Athanasius, and the second claim rests on a different work.
   Fix: "... had agreed to Nicaea. In another work Athanasius said its words were received from the fathers, not invented."

Checked and found sound in the diff beyond the findings: all other changed lines are re-wrapping only. Changed quoted spans in spoken fields: none new; existing quotes ("of the essence", "one in essence") untouched. No leftover sentence depends on a deleted one (councils "His only charge" sentence and empire "After 325" and "And it shows" sentences are gone without orphaned references). Cross-record: Nicaea's summons and Arius's exile are told the same way ("Later tellers say") in councils and empire; the Ad Afros letter is now told the same way in councils and the force record; Clement's and Origen's physician sayings agree across god, original-sin and psyche.

## Disposition

Written by the build thread after the recheck, 2026-12-19. No blocking finding. The four non-blocking findings are wording only and were applied with no further review round: alx.dw.empire positions, alx.dw.god positions and the trailing space in alx.term.psyche's divergence note as the reviewer worded them, and alx.dw.councils positions in different words. (Corrected after round 3, which found that this line had said all four were applied as worded: the reviewer's sentence for alx.dw.councils failed the readability gate, so the record carries "Athanasius also said its words came from the fathers and were not new." Round 3 checked that wording against De Decretis 25 and found it sound.) The six alx records and the source record stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
