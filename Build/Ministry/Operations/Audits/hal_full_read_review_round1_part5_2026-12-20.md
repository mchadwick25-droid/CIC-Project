# hal full-read fix pass: independent review, round 1, part 5

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`. Line numbers are in
`cic/texts/npnf206_jerome-principal-works.xml` unless a file is named.

VERDICT: PASS WITH NON-BLOCKING (8 changed records; 0 blocking findings; 6 non-blocking findings;
0 dates to restore; 0 unchanged records in this part)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| hal.term.propositum | 7 spoken or guard sentences, 1 locus | Pass; one non-blocking (finding 1) |
| hal.term.renuntiatio | 4 spoken sentences, 2 loci, 1 new entry (ep39) | Pass; one non-blocking (finding 2) |
| hal.term.scriptorium | 4 spoken sentences, 1 locus, 1 new entry (vulgate-prefaces) | Pass; one non-blocking (finding 3) |
| hal.term.vidua | 2 spoken sentences, 1 guard line, 2 loci | Pass |
| hal.term.virginitas | 5 spoken or guard sentences, 2 loci, 1 new entry (rufinus-apology) | Pass; one non-blocking (finding 4) |
| hal.term.vulgata | 4 spoken sentences, 1 locus, 1 new entry (augustine-letters) | Pass; one non-blocking (finding 5) |
| hal.term.xenodochium | 3 spoken sentences, 1 guard line, 2 loci | Pass |
| hal.gravity.ascetic-renunciation | description, 2 manifestations, means, 1 guard line, 2 loci, 2 new entries (ep127, ep39) | Pass; one non-blocking (finding 6) |

Front matter in all eight: no confidence mark changed; `use_note.status` is `provisional`; body is
empty; each `use_note.means` is one sentence; no `not_for` has more than three lines. No AD year was
added, removed or changed in any of the eight diffs. No record in this set carries a recorded
`telling`. No new `sources` entry rests on an unregistered passage. Every new entry carries
`license: public-domain`, the one value every other hal entry for that source carries (ep127: 29
entries; ep39: 10; ep108: 37; ep77: 15; rufinus-apology: 13; augustine-letters: 10;
vulgate-prefaces: 21). No record has two entries for one source.

## Findings

1. hal.term.propositum, `plain_meaning`, `senses.translational`, `quick_meaning`, `use_note.means`.
   NON-BLOCKING. Words: "We cannot show this Latin word used of these women in our letters"; "We
   cannot show him using this Latin word for these women"; "for these women"; "used of these
   women". The fixer rightly dropped "four" because the record named no four women, but "these
   women" now has no referent either: the only woman the record names is Eustochium (Ep. 22 sec. 3,
   lines 5488-5489, "I would have you draw from your monastic vow not pride but fear"). The limit
   itself is true (no registered passage in English gives the Latin word; the only hits are the
   editor at line 1025 and an endnote to unregistered Ep. 54 at line 12475). Fix: write "the women
   of our circle" in place of "these women".

2. hal.term.renuntiatio, `senses.translational`. NON-BLOCKING. Words: "the same women who gave
   until they were called poor had spent great fortunes raising monasteries and a hospital." The
   passages put the fortunes first on the poor and tell the building beside it: Ep. 108 sec. 5
   (20935-20936) "all the riches of which she spent upon the poor"; Ep. 77 sec. 6 (17539-17541)
   "turning it into money she laid out this for the benefit of the poor. She was the first person to
   found a hospital"; Ep. 108 sec. 14 (21407-21409) "till she could build the requisite cells and
   monastic buildings". Nothing is wrong, but the new wording makes the buildings the use of "great
   fortunes", a small added link. Fix: "had given great fortunes to the poor, and raised monasteries
   and a hospital."

3. hal.term.scriptorium, `false_friend[0]` (unchanged line in a changed record). NON-BLOCKING.
   Words: "a formally documented, named institution". "documented" is record-talk. The fixer
   cleaned the same word out of every sense but left this line. Fix: "a formal, named institution".

4. hal.term.virginitas, `false_friend[0]` and `use_note.means`. NON-BLOCKING. Words: "even at Rome,
   where a friend withdrew the copies from sale"; "in hard words that upset many at Rome". Both rest
   only on Rufinus, a hostile teller (Apology to Apronianus, npnf203 50530-50541: "They were read by
   a great many people, and almost every one was offended by them, you yourself, as was believed,
   amongst them. Did you not on that occasion withdraw from circulation the copies which had been
   exposed to sale publicly in the forum"; told again as fact at npnf203 50742-50749: "he withdrew
   them from the hands of the readers"). The evidential sense correctly says "Rufinus ... tells".
   These two lines state it as ours. Nothing in them is untrue, and Rufinus frames it as a thing
   Jerome himself remembers. Fix: "even at Rome, where, as Rufinus tells, a friend withdrew the
   copies from sale"; means: "... in hard words that, Rufinus says, upset many at Rome."
   Note on the passage at 50530-50541: Rufinus puts these words in a model reply he says Jerome
   should have written to Pammachius ("would there have been anything uncourteous in such a reply as
   this", 50528-50529). The second telling at 50742-50749 is in Rufinus's own voice, so "Rufinus ...
   tells how our friend Pammachius took those books off sale at Rome" stands. The locus could add
   lines 50742-50749.

5. hal.term.vulgata, `senses.evidential`, third sentence (unchanged; the fixer's open item). NON-BLOCKING.
   Words: "Its later standard status belongs to centuries after this world's close." "this world's
   close" is build talk in an evidential sense, and no registered ancient passage gives the later
   standard status; only the editor's prolegomena do (line 2455-2456, "After his death it won its
   way to become the Vulgate or common version of Western Christendom"). The line is true as a fact
   for today's hearer, so it is not blocking. Fix, true in our own years: "In our day it was not yet
   the one Latin Bible of the whole church." Ground: Augustine Letter LXXI sec. 5 (npnf101
   32540-32558): the bishop "was compelled to correct your version in that passage as if it had been
   falsely translated, as he desired not to be left without a congregation".

6. hal.gravity.ascetic-renunciation, `description`, last two sentences. NON-BLOCKING. Words: "Yet he
   says that giving alone is not the highest virtue. It is harder to master the body and to part
   with pride." The first sentence is Ep. 108 sec. 17 (21506-21508: "it is not in these that the
   highest virtue consists"; 21512-21514: "many persons while they have given alms have yet given
   nothing which touches their bodily comfort"). "Harder to master the body" is a fair reading of
   that passage, which argues from Job's "skin for skin" but does not say "harder". The pride half
   is Ep. 77 sec. 2 (17372-17374, "It is harder for us to part with arrogance than with gold and
   gems"). But the same cited lines in Ep. 77 rank alms above fasting: 17368 "Shall I praise her
   fasts? Her alms are greater still." So Jerome ranks these two ways in two letters, and the
   description gives one ranking as simply what "he says". Fix: "Yet in his letter on Paula he says
   that alms alone are not the highest virtue, and the body is the harder test. Of Fabiola he says it
   is harder to part with pride than with gold." The new `not_for[2]` ("treating the giving away of
   money as the highest virtue Jerome praised") is true of both letters (Ep. 77 sec. 2 puts "the
   glow of her faith" above her alms, 17369) and stands.

## Checks that passed (by record)

- propositum: Ep. 22 lines 5488-5489, 5561-5564 ("He will not give her a crown"), 5780-5781,
  5959-5960, 6837-6839 all exist, sit in div v.XXII, and say what the record says. Sec. 19 "the
  life on which I have resolved" is a line Jerome gives the virgin to say; "speaks of ... the life on
  which she has resolved" is fair. Held claims ("real period wording", "wider ascetic literature",
  "structured") have no registered passage: removal warranted.
- renuntiatio: Ep. 108 sec. 15 (21480-21483) "died leaving her daughter overwhelmed with a mass of
  debt" supports "Paula gave so freely that she died in debt" (and 21457-21458, "she borrowed money
  at interest"). Ep. 77 sec. 8 (17663-17669) "to live in poverty where she had once been rich".
  Ep. 39 sec. 6 (8109-8117) "She weeps for her daughter, killed with fasting", told as the crowd's
  word. The held "wider evidence for senatorial renunciation" has no registered passage.
- scriptorium: Preface to Proverbs, Ecclesiastes and the Song (div vii.iii.x, inside the prefaces
  record's vii.ii-vii.iv), 47119-47125: "you support my secretaries and copyists". Ep. 108 sec. 20
  (21691-21719): the hours, "a certain portion of the holy scriptures", "made garments". The limit
  "No text of ours names a room or house where they worked" is true: I searched npnf206 for
  copyist, amanuens, notaries, shorthand writer, scriptori; every hit is a copyist or scribe, none a
  room or house.
- vidua: Ep. 108 sec. 20 (21691-21723, ending "All the sisters were clothed alike") contradicts the
  old "no rule, no habit" for Paula; the fix is right. Ep. 127 sec. 3 (26035-26041) "such monks and
  clergy as the needs of a large house required her to interview". "Marcella kept it as a household
  discipline at Rome" claims no house as the place of study (world shape (e)).
- virginitas: Against Jovinianus I.3 (34033-34056, "while we honour marriage we prefer virginity")
  and I.36 (36267-36274, "What others will hereafter be in heaven, that virgins begin to be on
  earth") sit in div vi.vi, sections 3 and 36, ranges inside their sections. Ep. 22 sec. 19
  (5964-5968) "I do not detract from wedlock when I set virginity before it". Rufinus passage is in
  div vi.xi (begins 46229; Jerome's Apology vi.xii begins 50868), chapter 38. "senatorial" to "noble":
  Ep. 22 does not use "senatorial".
- vulgata: Preface to the Four Gospels (46631-46647) "the command is given by you who are the
  supreme bishop"; the record does not name Damasus (named only in the editor's heading, 46626).
  "In Rome" for the Gospels is fair with Ep. 45 (Damasus at Rome) and registered Ep. 27 to Marcella.
  Job preface (47003-47005), Daniel preface (47267-47270), Psalms preface (47361-47365, after the
  editor's headnote that ends at 47359). Augustine Letter LXXI sec. 5 (npnf101 32540-32558) uses
  "tumult" (world shape (f)); LXXI is in the augustine-letters record's list.
- xenodochium: Ep. 108 sec. 14 (21406-21411) "a guest house for passing travellers"; Ep. 77 sec. 10
  (17696-17718) "a crowd flocked into it ... for large numbers", which makes the old "scale not" a
  false limit; the new "gives no count of guests for either" is true. Sec. 5 (20944-20947) and sec.
  15 (21470-21472, "not leaving a penny to my daughter").
- ascetic-renunciation: Ep. 127 sec. 1 (25967-25969), sec. 3 (26035-26038), sec. 4 (26067-26070, "She
  abstained from eating flesh"), sec. 6 (26135-26136, "lived the ascetic life for many years"), sec.
  7 (26157-26158, "at length brought me to Rome"). "Aventine" and "decades" held: right (Aventine
  stands only at 1170 and 7079, editor's, and 9224, unregistered Ep. 47). The old "the heart of the
  women's own ascetic life" and "not preparation ... the formation itself" are partly against Ep. 108
  sec. 17; removal warranted.

## Consistency

- Blaesilla (matter 2): renuntiatio `senses.personal` and ascetic-renunciation `manifestations[3]`
  both tell the death by fasting as the funeral crowd's word (Ep. 39 sec. 6, 8109-8117). Neither
  says her death turned Rome against the circle. Consistent.
- Paula (matter 6): renuntiatio says she "died in debt" (21480-21483), as the world decision says.
  The two hostels are kept apart (xenodochium). vidua says Paula "lived it inside the monastery she
  led"; Ep. 108 sec. 20 says she gathered the virgins into three companies and left the men's
  monastery "to men" (21696-21697); no record in this set says Jerome led the men's house.
- Marcella (matter 4): "Aventine" is gone from ascetic-renunciation; no record in this set names a
  house of hers as a place of study.
- Oea (matter 8): vulgata says "tumult", as Letter LXXI does.
- "senatorial" (matter 13): gone from virginitas and renuntiatio; vidua says "of this rank".
- Fabiola (matter 16): no record in this set says she never lived at Bethlehem.
- Within records: renuntiatio's "had spent great fortunes" and ascetic-renunciation's "the money
  behind all we built" tell the same thing one way (see finding 2 for the wording).

## Dates to restore

None. No AD year or span was removed or changed in any of the eight records.

## Rulings on the fixers' unsettled items

- hal.term.vulgata, evidential, "Its later standard status belongs to centuries after this world's
  close": unsupported in the voice (rests only on the editor, 2455-2456) and build talk; true as
  fact. Rewording in finding 5.
- hal.term.vulgata, translational, "we were making the Latin Bible that later people read": fair.
  The hearer's own question ("Is your Bible the same as ours?") sets the later frame, and the
  translational sense speaks to today's hearer by design. Listed for the project lead with the
  "modern" question.
- hal.term.vulgata, `world_word` "(later called the Vulgata)": not a spoken sentence; for the
  project lead.
- hal.term.propositum, `divergence_note` and `retrieval.prefer_instead` still say "these four named
  women" and "well-attested": unvoiced fields left by rule; for the project lead.
- hal.term.scriptorium, `divergence_note` "surviving sources": unvoiced; for the project lead.
- hal.term.virginitas, Epp. 48-50: policy (possible widening); for the project lead.
- hal.gravity.ascetic-renunciation, Ep. 47 sec. 3 "Aventine": policy (possible widening); for the
  project lead.

## Second read of unchanged records

The unchanged list for part 5 (`hal_R5_unchanged.txt`) is empty. No unchanged record was assigned,
so none was read.

## For the project lead

- Possible widening: Epp. 48-50 (Jerome's own side of the withdrawal of the books against Jovinian,
  from line 9245) for hal.term.virginitas; the against-jovinianus source record names them in its
  `work` line but registers only vi.vi.
- Possible widening: Ep. 47 sec. 3 (9219-9224, "who has her abode upon the Aventine") for
  hal.gravity.ascetic-renunciation.
- Unvoiced fields that now disagree with the corrected spoken fields: propositum `divergence_note`
  and `retrieval.prefer_instead` ("four named women", "well-attested generically"); scriptorium
  `divergence_note` ("surviving sources") and `retrieval.prefer_instead` ("documented").
- Horizon lines about the work's later fate: vulgata evidential and translational, and its
  `world_word`.

## For the build thread: same fault elsewhere

None reported by the fixer notes for these eight records.

## What was searched

- Every diff `git diff 3a71d46a bbdb13a8` for the eight records; each record read whole; each notes
  file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/`.
- Every new or changed locus line range printed and checked for its words and its division start
  (npnf206 and npnf203 and npnf101 as named).
- Source record scope read for jerome-ep22, vulgate-prefaces, against-jovinianus, rufinus-apology,
  augustine-letters (`work`, `edition`, body).
- npnf206 for "propositum", "copyist", "amanuens", "notaries", "shorthand writer", "scriptori";
  npnf203 for "Jovinian" after line 46229 (Rufinus and Jerome Apologies).
- Licence values of every hal entry for the seven sources involved.
- The eight records for record-talk words, "modern", "senatorial", "Aventine", years after 420, and
  body text.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
