# hal full-read fix pass: independent review, round 2, part 4

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-hal`, HEAD `78df7a85`, fix round `79918c49..78df7a85`, base `3a71d46a`. Set: eight term records. The fix round changed six (monasterium, origenism, patrocinium, pelagianism, peregrinatio, praefatio). nosocomium and praeceptor are unchanged in this round.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 0 dates missing)

## Round 1 items

File short names: npnf206 is `cic/texts/npnf206_jerome-principal-works.xml`; npnf203 is `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`; npnf211 is `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`.

| Item | Record and field | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | origenism, Apology locus | Yes. The chapter head at line 50909 is gone. | npnf203 51077-51079: "A true friend who knew what he was about would, after our previous misunderstanding and our reconciliation"; 51509-51510: "the expostulation of one who was formerly your friend". Both ranges are exact. All quoted spans match. |
| Finding 2 (blocking) | origenism, senses.informational | Yes, in other words that keep the claim: "what Origen taught of how the body rises" | npnf203 52913-52918 (II.5): "I raise no question as to your declaration that it is this very flesh" and "what Origen denies, that the bodies rise with the same sex with which they died"; 53063-53082 (II.8): "the souls were all made long ago", "This is the opinion of Origen" (53078-53081) |
| Finding 2, same fault in the locus | origenism, Apology locus, II.5 clause | Yes. The new range 52913-52918 holds every cited word. | as above |
| Finding 3 (blocking) | monasterium, Apology locus | Yes. It now says "Book III, ch. 17". | npnf203 55195 ("17. Now,"), 55229-55231 ("Our duties in our monastery are those of hospitality"), 55247 ("18. I") |
| Finding 4 | peregrinatio, senses.personal | Yes, as worded | npnf206 21098-21100: "as though she beheld the Lord hanging upon it"; 21139-21141: "she could behold with the eyes of faith the infant Lord" |
| Finding 5 | praefatio, quick_meaning and senses.translational; the fixer also mended plain_meaning ("book by book") | Yes, in all three fields. No "each book" or "each volume" is left. | npnf206 46727-47411: one preface serves Joshua, Judges and Ruth (46777), Samuel and Kings (46794), Solomon's books (47111), the Minor Prophets (47275). Real critics: 46943, "the mad dogs who bark and rage against me" |
| Finding 6 | monasterium, claim_guards[0] | Yes, as worded | npnf206 21691: "I shall now describe the order of her monastery" |
| Faulty rulings | none in part 4 | - | - |
| Dates to restore | none in part 4 | Confirmed. No year or span is missing against `3a71d46a`. "390s", "416", "within the year" and all `use_note.years` stand. | `git diff 3a71d46a 78df7a85` on the eight records |
| Items from other parts | part 6 notes only "the 390s" beside "393 to 403" (origenism) | Left by rule | part 6, line 66 |

## Other sentences this round changed

- patrocinium, senses.informational: "A visitor says that he ruled the church of Bethlehem, but as a presbyter, under Jerusalem's bishop." True. npnf211 2889-2892: "The presbyter Jerome ... rules the church of this place; for it is a parish of the bishop who has possession of Jerusalem". It is voiced as the visitor's word. The translational sentence says the same.
- patrocinium, new `hal.source.sulpitius-dialogues` entry. The passage is in Dialogue I.8, inside the registered I.8-9. The range 2889-2892 is exact. The license line is the one every other hal entry for this source carries. There is no duplicate.
- pelagianism, false_friend: "for us it came to our own house as an attack". True. npnf206 28596-28600: "As for our house ... completely destroyed by the onslaughts of the heretics".
- pelagianism, not_for: "quoting the women's own words to Innocent". Agrees with Ep. 137 (28468-28472, "have deplored to me"; 28490, "These ladies tell me").

Each of the six changed records was read once whole. None contradicts itself after the fixes. All eight parse. Each entry has a `source_id`, a `locus` and the usual license line.

## Findings

1. NON-BLOCKING (outside the diff; matter 3). `hal.term.pelagianism`, `quick_meaning`: "The fight over grace and sinlessness that brought an attack on our own monastery in 416." "Brought" states a cause as fact. In the registered letters only the editor ties the attack to this quarrel by name (npnf206 28391-28394, "the Pelagians exulting in their success made an attack"; 28475-28476, "supposed to have been instigated by Pelagius"). The ancient lines say "the devil has perpetrated" and "left untold the name and motive of his human agent" (28470-28474), and "the onslaughts of the heretics" (28600). The link itself is a fair piecing together. Jerome says he left home "rather than to suffer contamination from heresy" (28530-28531). His last letter says that the followers of "the heresy of Celestius" "hated us" (npnf101 54159-54166). A vendored text this world does not register also reports the link as hearsay (Augustine, On the Proceedings of Pelagius ch. 66, npnf105 10582 on: "Certain followers of Pelagius are said to have"). It cannot ground a line here, but it does not speak against this one. So nothing here is contradicted, and round 1 passed the link. But this field is the only one in the record that says the quarrel caused the attack. The plain_meaning, personal and false_friend lines say it "came to" or "reached" our house. Fix: "The fight over grace and sinlessness. In 416 it came to an attack on our own monastery."

## Matters several records tell

| Matter | Records in this set | Result |
|---|---|---|
| 1 Leaving Rome | patrocinium ("rumor turned", "the pope who favored him", "he left Rome within the year") | Agrees. No "driven out", no port, no "protection". |
| 3 The attack | pelagianism | Agrees, apart from finding 1. The attackers are not named. The women "told". "Our house" and "our own monastery" are in the singular. No "burned", no "letter" of theirs. |
| 6 Paula | monasterium, patrocinium, peregrinatio | Agrees. The men's house was left "in the charge of men". She left debt. The hours and tasks are owned as Jerome's telling. "Bishop's seat" now stands beside the visitor's word in both senses that state the limit. |
| 9 Rufinus and Origen | origenism | Agrees. "An old friendship", "a former friend". Origen's teaching is kept apart from Rufinus's belief. |
| 12 Names | praeceptor ("a Jew"), pelagianism ("Paula the younger") | Agrees. No "Pelagius" is voiced. |
| 14 Limits in our own words | all eight | Agrees. "The telling this world kept" and "this world experienced it" are gone. |
| 15 Prefaces | praefatio | Agrees. "One for a book or for a group of books". |
| 2, 4, 5, 7, 8, 10, 11, 13 | none | Not touched in spoken fields. |

No record in this set carries a recorded telling.

## For the project lead

- pelagianism `retrieve_when`, "the violence at the monastery gates": no passage names gates (carried from round 1).
- monasterium `use_note.means`, "two linked households" (OG-20), and praeceptor `divergence_note` and De Viris ch. 135 locus: carried from round 1, unchanged.

## What was searched

- The fix-round diff and the whole-pass diff for the eight records, their "Round 1 review fixes" notes, and every mention of the eight ids in the other round 1 review files.
- npnf203, Jerome's Apology: I.1 (51070-51084), I.10 (51440-51460), I.11 (51505-51512), I.13 (51605-51620), II.5 (52900-52930), II.8 (53055-53085), III.9 (54890-54912), III.17-18 (55190-55250), III.22 (55420-55432). De Viris 117 (41560-41570).
- npnf206: Epp. 135-139 (28385-28610); Ep. 45 secs. 2-3 (8604-8642); Ep. 77 sec. 6 (17535-17582); Ep. 108 secs. 3, 9, 10, 14, 15, 20, 28, 31 (cited ranges); Against the Pelagians I.1 (42668-42674); the division list of the prefaces and the two cited passages.
- npnf211 2870-2935 (Dialogue I.8). npnf101 Ep. 202 (54137-54175). npnf105 10580-10592 (read only as a check).
- Source records: sulpitius-dialogues, jerome-apology-rufinus, attack-letters-416, vulgate-prefaces, jerome-against-pelagians.
- All hal records for "Pelagi", and `hal.force.pelagian-attack` and `hal.story.attack-416` whole, to compare how matter 3 is told.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
