# hal.term.origenism

Sentences read: 13 | supported+fair: 5 | stretch: 3 | unsupported: 1 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 2 | changed: 6 | held: 3

## Changes
- plain_meaning. OLD: "It broke our oldest friendship and set us against our own bishop." NEW: "It broke an old friendship, between Jerome and Rufinus." Class: stretch (ranking "oldest") and unsupported ("set us against our own bishop"). Passage: npnf203 line 50909, Jerome's Apology I.1: "It is hard that an old friend".
- senses.informational. OLD: "This world had absorbed much of its way of reading scripture from Origen - and later needed to renounce his most contested conclusions (souls existing before birth, the nature of the resurrection body) urgently and publicly, once the wider church turned against them." NEW: "Jerome had praised Origen's zeal for the scriptures in his youth, before he fully knew Origen's errors, as he says. In the quarrel he called those teachings heresies. He pressed Rufinus on two of them: souls made long before birth, and the rising of this very flesh. Bishop Theophilus and Pope Anastasius were condemning Origen at the same time." Class: stretch (added causal link "needed to renounce ... once the wider church turned"; "absorbed much of its way of reading"). Passages: npnf203 lines 54902-54904 (Apology III.9): "Pardon me for having praised Origen's zeal for Scriptural learning in my youthful days before I fully knew his heresies"; lines 52909-52916 (II.5): "the question about the resurrection of the flesh"; lines 53073-53080 (II.8): "the souls were all made long ago ... This is the opinion of Origen"; lines 51453-51458 (I.10): "the letters of the bishop Theophilus or of the pope Anastasius, who follow out the heretic in every part of the world".
- senses.evidential. OLD: "Uniquely in this world's record, both sides survive in their own words: Rufinus's accusation and Jerome's answer, equally polemical in opposite directions. Neither account of the dispute's substance is privileged." NEW: "Both sides speak in their own words: Rufinus's charge and Jerome's answer, each a fighting reply. We give neither account the last word on what the quarrel was about." Class: contradicted ("Uniquely": the Jerome-Augustine letters also give both sides in their own words, npnf206 Epp. 56, 67, 101-105, 110-112 and npnf101 Augustine's own letters) and record-talk ("record", "survive").
- senses.personal. OLD: "became the fiercest of opponents. The controversy was also about which man's account of Jerome's own faithfulness would be believed." NEW: "A former friend, once close enough to translate the same books, became a bitter foe. The quarrel was also about whose account of Jerome's faith people would believe." Class: stretch (ranking "fiercest"); second sentence reworded only for readability, same claim.
- senses.translational. OLD: "Modern scholarship still disputes how doctrinally serious versus how personally and politically driven the quarrel was. This world's record does not settle it, and neither does this account." NEW: "We cannot be sure how far the quarrel was about teaching and how far about persons and power. Both men's books mix all three." Class: rests on unvendored scholarship; record-talk. Hedge per OG-26.
- use_note.status: reviewed to provisional. sources: Jerome's Apology locus given exact lines (I.1, I.10, II.5, II.8, III.9).

## Checked and left as it is
- quick_meaning, false_friend, use_note.means and not_for. "doctrinal, personal, and political at once": teaching (II.5, II.8), the friendship (I.1), bishops and emperors condemning Origen (I.10; III.18 chapter, lines 55193-55240).
- "translate the same books": Jerome speaks of "the false doctrines which I translated" and of Rufinus's translation of Peri Archon in the Apology (vi.xii, Book I).

## Held claims
- "set us against our own bishop": the quarrel with John of Jerusalem is named only in editor notes (npnf203 lines 46257-46258, 47097-47101, 55175-55177; npnf206 lines 1470-1511, 15147, 17660) and in unregistered works (Ep. 51, Against John of Jerusalem). Searched npnf203 vi.xi and vi.xii, npnf206 registered letters (Ep. 57 sec. 2 only shows Epiphanius rebuking Bishop John, lines 13201-13206), npnf101, npnf211, Palladius.
- "absorbed much of its way of reading scripture from Origen": softened to Jerome's own "praised Origen's zeal for Scriptural learning".
- "Modern scholarship still disputes ...": no vendored text; the scholars' contest belongs to hal.contested.origenist-substance.

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from cleared Doc_06 entry 8 (hal_lex08), the corpus's one
CT-tagged term - Contest Type: Meaning (doctrinal-vs-political weight),
carried as hal.contested.origenist-substance rather than resolved. The
translational sense states the contest openly, per the CT discipline.
```

## Not settled
- Dates: plain_meaning, quick_meaning and use_note.means say "the 390s"; use_note.years 393 to 403. Left as they are; they rest on the standard chronology.
- Possible widening for the project lead: Ep. 51 and Against John of Jerusalem (npnf206, not registered) would be needed for any line about the breach with Bishop John.

## Round 1 review fixes
- Finding 1 (part 4), sources, hal.source.jerome-apology-rufinus locus. OLD: "'an old friend', I.1, npnf203 line 50909" NEW: "'a true friend', 'our previous misunderstanding and our reconciliation', I.1, npnf203 lines 51077-51079; 'one who was formerly your friend', I.11, lines 51509-51510". Passages: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 51077-51079: "A true friend who knew what he was about would, after our previous misunderstanding and our reconciliation"; lines 51509-51510: "the expostulation of one who was formerly your friend". Line 50909 is the translator's list of chapter heads. Applied in other words: the range starts one line earlier, where the "A" of "A true friend" stands, and the two spans are quoted apart so each matches the file. "It broke an old friendship" (plain_meaning) now rests on these lines, not on the heading cited in the Changes section above.
- Finding 2 (part 4), senses.informational. OLD: "souls made long before birth, and the rising of this very flesh." NEW: "that souls were made long before birth, and what Origen taught of how the body rises." Passages: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 52913-52918 (Apology II.5): "I raise no question as to your declaration that it is this very flesh in which we live which rises again" ... "But I want to know whether you hold, what Origen denies, that the bodies rise with the same sex with which they died"; lines 53078-53081 (II.8, Rufinus as Jerome quotes him): "the souls were all made long ago" ... "This is the opinion of Origen". Applied in other words: the reviewer's "Origen's teaching on" put the field under the reading-ease floor (58.7); same claim.
- Same fault in the locus: OLD: "Rufinus pressed on the resurrection of the flesh, II.5, lines 52909-52916" NEW: "Rufinus pressed on what Origen denies, that the bodies rise with the same sex with which they died, II.5, lines 52913-52918".
- Part 6 note ("the 390s" against "393 to 403"): no change; the dates rule applies. For the build thread. Possible widening (Ep. 51, Against John of Jerusalem): left for the project lead.
