# hal full-read fix pass: independent review, round 1, part 4

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`. Set: eight changed term records (`hal_R4_changed.txt`). The unchanged list (`hal_R4_unchanged.txt`) is empty.

VERDICT: REVISE (3 blocking, 3 non-blocking; 0 dates to restore)

| Record | Sentences changed (spoken and locus) | Result |
|---|---|---|
| hal.term.monasterium | 7 plus 2 locus clauses | Revise (finding 3, finding 6) |
| hal.term.nosocomium | 4 plus 1 locus clause | Pass |
| hal.term.origenism | 6 plus 1 locus clause | Revise (findings 1, 2) |
| hal.term.patrocinium | 8 plus 2 locus clauses | Pass |
| hal.term.pelagianism | 4 plus 2 locus clauses | Pass |
| hal.term.peregrinatio | 2 plus 1 locus clause | Pass with non-blocking (finding 4) |
| hal.term.praeceptor | 2 plus 2 locus clauses | Pass |
| hal.term.praefatio | 5 plus 1 locus clause | Pass with non-blocking (finding 5) |

Front matter in all eight: no confidence mark changed; `use_note.status` is `provisional`; body is empty; each `use_note.means` is one sentence; no `not_for` list has more than three lines. Every new or changed `sources` entry has `source_id`, `locus` and `license: public-domain`, the value every other hal entry for that source carries. No duplicate source in one record.

## Findings

1. BLOCKING. `hal.term.origenism`, `sources` (jerome-apology-rufinus locus). The new locus says "'an old friend', I.1, npnf203 line 50909". Line 50909 is not Jerome's text. It sits in the translator's "heads of the First Book" (npnf203 50906-50907: "The heads of the First Book are as follows."), right after the editor's own preface (50884: "The documents which Jerome had before him when he wrote his Apology were"). The same words recur only as the editor's chapter title at 51018. Jerome's own words in Book I are "A true friend who knew what he was about would, after our previous misunderstanding and our reconciliation" (ch. 1, 51078-51079) and "the expostulation of one who was formerly your friend" (ch. 11, 51509-51510). Rufinus says "friendship had been restored between us" (npnf203 50499). The spoken words "It broke an old friendship" are a fair summary of these passages. The locus wrongly gives an editor's heading as Jerome's word. Fix: replace that clause with "a true friend, after our previous misunderstanding and our reconciliation, I.1, npnf203 lines 51078-51079; one who was formerly your friend, I.11, lines 51509-51510".

2. BLOCKING. `hal.term.origenism`, `senses.informational`: "He pressed Rufinus on two of them: souls made long before birth, and the rising of this very flesh." "Them" refers to Origen's teachings. But the rising of this very flesh is Rufinus's own stated belief, which Jerome accepts. What Jerome presses is the point Origen denies. Apology II.5, npnf203 52913-52918: "I raise no question as to your declaration that it is this very flesh in which we live which rises again ... But I want to know whether you hold, what Origen denies, that the bodies rise with the same sex with which they died". The sentence makes the orthodox belief one of Origen's errors. Fix: "He pressed Rufinus on two of them: that souls were made long before birth, and Origen's teaching on how the body rises."

3. BLOCKING. `hal.term.monasterium`, `sources` (new jerome-apology-rufinus entry): "Book III, ch. 18 ... npnf203 lines 55229-55231". The lines are right and say "Our duties in our monastery are those of hospitality". But they stand in chapter 17, which opens at line 55195 ("17. Now,"). Chapter 18 opens at line 55247 ("18. I"). The NPNF div ids run one ahead of the chapter numbers (this chapter's id is `vi.xii.iii.xviii`), which is likely the cause. Fix: "Book III, ch. 17".

4. NON-BLOCKING. `hal.term.peregrinatio`, `senses.personal`: "At the holy places, in the telling this world kept, Paula saw with the eyes of faith ...". The fixer rewrote this sentence but kept "in the telling this world kept". That is archivist wording ("what we kept") and build-talk ("this world") in a changed spoken sentence. The rest is right: Ep. 108 sec. 9, npnf206 21098-21100 ("as though she beheld the Lord hanging upon it"), and sec. 10, 21139-21141 ("she could behold with the eyes of faith the infant Lord"). Fix: "As Jerome tells it, Paula saw with the eyes of faith what the places had held. So it was at the cross and at the manger."

5. NON-BLOCKING (consistency). `hal.term.praefatio`, `quick_meaning` ("argued the case for each book he translated") and `senses.translational` ("printed at the front of each volume"). The fixer found the universal "nearly every translated book ... its own" a stretch, because many prefaces cover a group of books (npnf206 vii.iii). The new informational now says "one for a book or for a group of books". The two untouched fields still say "each". Fix: quick_meaning "The fighting prefaces in which Jerome argued the case for the books he translated." Translational: "Think of an author's combative reply to critics, printed at the front of a volume."

6. NON-BLOCKING. `hal.term.monasterium`, `claim_guards[0]`: "we must not add daily detail to what Jerome tells of Paula's rule". The same record now says "Not an order with a written rule" (translational). "Paula's rule" can be heard as a written rule. Jerome's own word is "order" (Ep. 108 sec. 20, npnf206 21691: "I shall now describe the order of her monastery"). Fix: "we must not add daily detail to what Jerome tells of the order of Paula's monastery".

Checked and sound (no finding):
- monasterium. Every changed sentence stands on Ep. 108: sec. 10 (21194-21197), sec. 14 (21406-21412), sec. 20 (21691-21719: "the charge of which she left to men", the hours, "a certain portion of the holy scriptures", "made garments"), sec. 28 (22063-22066) and sec. 31 (22142-22146). "Jerome lived there" also rests on Jerome's "our monastery" (Apology III.17; Ep. 57 sec. 2, npnf206 13208). Removing "men directed by the scholar" was warranted. Sulpitius I.8 ("rules the church of this place") speaks of the parish church, not the men's house.
- nosocomium. Ep. 77 sec. 6 (17538-17551) bears out the sale of the property, "the first person to found a hospital", gathering sufferers "out of the streets", carrying the sick and washing wounds. Line 17579 bears out the Rome setting. The limit "Jerome alone tells of it" holds. Both held claims were rightly removed: no vendored text dates the founding before Bethlehem, and the vendored English has no Greek word.
- origenism, other sentences. III.9 (54902-54904) supports the youthful praise. I.10 (51453-51458) supports Theophilus and Anastasius. II.8 (53063-53082) supports souls "made long ago". Removing "set us against our own bishop" was warranted. In the registered divisions, John of Jerusalem appears only as the receiver of others' letters (npnf203 52698-52699, 53460-53461, 53883-53884; npnf206 Ep. 57 sec. 2, 13202-13206). Jerome's quarrel with him is told only in editor notes (npnf206 13231-13237; npnf203 46257-46258, 55175-55177).
- patrocinium. Ep. 108 sec. 14 (21406-21410), sec. 15 (21456-21458, 21480-21483), sec. 20 (21696-21697) and sec. 31 (22142-22146) support the building and the debt. Ep. 45 sec. 3 (8636-8641) supports his standing at Rome. "Jerome held no bishop's seat" agrees with "judging me worthy of the episcopate" and with Sulpitius's "presbyter". Removing the Hebrew teachers, the travel and "the community he came to lead" was warranted.
- pelagianism. Ep. 136 (28438-28439, "your letters name no individuals") shows that Jerome's own letters reached Innocent, so the new translational is right. Ep. 137 (28468-28474, 28490) supports "deplored" and "These ladies tell me". Ep. 138 (28529-28531) and Ep. 139 (28596-28600) are also cited correctly. Against the Pelagians I.1 (42671-42673) supports the teaching. The name "Pelagius" in the dialogue stands only in editor matter: the prologue summary (42443-42516), endnotes (43897-43898, 43914-43915) and the Book II summary (44241-44318). So "Those we call Pelagians" was the right repair.
- praeceptor. Apology I.13 (51617-51619: "I never spoke of him as my master"), I.16 (51742: "my master Donatus") and De Viris 117 (41567-41568: "my instructor in the Scriptures") are verbatim, and each is inside its registered division.
- praefatio. The span 46194-48233 is exactly vii.ii through vii.iv. "the mad dogs who bark and rage against me" is at 46943. Porphyry is named at 47262. Removing "often naming them" was warranted.

## Dates to restore

None. No AD year or span was removed or changed in these eight records. "390s", "416", "within the year" and every `use_note.years` stand as before.

## Rulings on the fixers' unsettled items

- monasterium, "two linked households" in `use_note.means`. This waits on OG-20, so it goes to the project lead unchanged.
- monasterium, origenism, patrocinium, pelagianism, peregrinatio: the "Dates" items. The dates rule applies, so the years stay as they are. No ruling is needed.
- patrocinium, personal "he left Rome within the year". This span rests on the editor's "August, 385" (Ep. 45 headnote, 8589-8592) and Damasus's death. The dates rule keeps it.
- patrocinium, personal "When the pope who favored him died and rumor turned". Supported. Ep. 45 sec. 3, 8638-8639: "Damasus, of blessed memory, spoke no words but mine"; sec. 2, 8605-8615, gives the rumor.
- pelagianism, "Paula the younger". The identification is the editor's endnote (28468-28470). Ep. 137's own text says "Eustochium and Paula". The lead pinned the wording in OG-19, so it is fair as the lead's wording. It is not a finding.
- pelagianism, `retrieve_when` "gates". Not a spoken field and closed to edits. It goes to the project lead.
- praeceptor, De Viris ch. 135 supports no sentence. This is a locus question, not a spoken sentence. It goes to the project lead.
- origenism, possible widening (Ep. 51, Against John of Jerusalem), and patrocinium, Ep. 84. These go to the project lead unchanged.

## Second read of unchanged records

None. The unchanged list for part 4 is empty.

## Matters several records tell (passages opened)

- Item 3, the attack (pelagianism). Ep. 139 calls the attackers "heretics" (28600). Ep. 138 has Jerome leave home "rather than to suffer contamination from heresy" (28530-28531). npnf101 Ep. 202 (registered; 54159-54166) speaks of the party of Celestius who "hated us". It does not name the attack. So "the quarrel ... came to an attack" is fair synthesis. Naming Pelagius as the man behind it rests only on the endnote at 28475-28476, and the record does not do it. "Monasteries" in the plural is the editor's (28391-28394, 28510). "Our monastery" is Jerome's (Ep. 57 sec. 2, 13208; Apology III.17, npnf203 55229). "Our house" is Ep. 139 (28596). The set tells this one way.
- Item 6, Paula. In my set, monasterium and patrocinium both say the men's house was left "in the charge of men" and drop the Hebrew teachers. They agree with each other and with sec. 20.
- Item 9, Rufinus. "An old friendship" is fair (finding 1 gives the passages). "Old friend" in Jerome's Apology appears only in the editor's heads and chapter titles (npnf203 50909, 51018, 52533).
- Item 11, the women's words (pelagianism). They "told", never "wrote". Agrees with Ep. 137.

## For the project lead

- OG-20 "two linked households" (monasterium `use_note.means`), as above.
- Possible widenings: Ep. 51 and Against John of Jerusalem for any line on the breach with Bishop John (origenism). Ep. 84 for who paid the Hebrew teacher (patrocinium).
- patrocinium anchors `hal.gravity.patronage-authority`. The record no longer says patronage "stood where church office stands elsewhere". That gravity's wording may need the same look.
- praeceptor: `divergence_note` and `use_note.means` ("only reconstructed") use build wording. The new evidential says "We cannot show". These are left by rule.
- pelagianism `retrieve_when` "the violence at the monastery gates": no passage names gates.

## For the build thread: same fault elsewhere

- `hal.dw.inner-life` sources: "Book I sec. 1 (an old friend, once reconciled, now attacking)" cites the editor's chapter title (npnf203 51018) as Jerome's word (as in finding 1).
- `hal.figure.rufinus` line 36, "the old friend who became a bitter foe": check that its locus does not rest on the same heading.
- `hal.force.transmission-ongoing` line 38: "the preface attached to nearly every translated book" (the fixer's note; see finding 5).

## What was searched

- npnf203 Jerome's Apology (vi.xii, 50868-56447): "friend", "old friend", "John", "youth". Rufinus's Apology (vi.xi, 46229-50867): "friend", "friendship", "youth", "John". I also checked the chapter openings of I.1, I.10, I.11, I.13, I.16, II.5, II.8, III.9, III.17 and III.18.
- npnf206 Ep. 108 secs. 2-35 (section openings 20854-22159). Ep. 45 (8586-8645). Ep. 57 sec. 2. Ep. 77 secs. 5-6 (17505-17585). Epp. 135-139 (28380-28610). Against the Pelagians (vi.ix): "Pelag" over 42440-46000. Prefaces vii.ii-vii.iv: div bounds and the two cited passages.
- npnf101 Ep. 202 (54137-54175), and the augustine-letters source record's list.
- Palladius (Clarke): "Eustochium".
- The source records' `work`/`edition` lines for jerome-apology-rufinus, jerome-ep108, sulpitius-dialogues, jerome-de-viris, vulgate-prefaces, rufinus-apology and augustine-letters.
- All hal records: license values per source, "50909", "oldest friend", "Hebrew teachers", "nearly every", "in the telling this world kept", "led by Jerome", "friendship".
- Could not check: the Latin behind "master" and "instructor" (praeceptor) and the Greek word in Ep. 77.6. No Latin text of these works is vendored.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
