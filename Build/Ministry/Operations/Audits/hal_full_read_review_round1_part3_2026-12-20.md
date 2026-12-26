# hal full-read fix pass: independent review, round 1, part 3

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`.
Set: 8 changed term records (`hal_R3_changed.txt`); the unchanged list for this part is empty.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 6 non-blocking; 1 date to restore; 11 rulings)

Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless a file is named.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| hal.term.bibliotheca | 4 (informational 2, translational 1, means 1); 2 loci | Pass, 1 non-blocking (F4) |
| hal.term.epistula | 3 (evidential); 2 loci | Pass; 1 date to restore |
| hal.term.epitaphium | 5 (evidential 3, personal 2); 2 loci | Pass, 2 non-blocking (F5, F6) |
| hal.term.exegesis-as-practiced-authority | 7 (informational 5, evidential 2); 1 locus | Pass |
| hal.term.grammaticus | 10 (informational 3, evidential 2, personal 2, translational 2, quick_meaning 1); 2 new entries | Pass, 1 non-blocking (F3); "standard accounts" to the lead |
| hal.term.hebraica-veritas | 10 (plain 1, quick 1, evidential 3, personal 4, means 1); 1 locus, 1 new entry | Pass, 2 non-blocking (F1, F2) |
| hal.term.matrona | 3 (evidential); 2 loci | Pass; held claim rightly removed |
| hal.term.monachus | 4 (evidential 2, means 1, not_for 1); 1 locus | Pass |

Front matter, all eight: no confidence mark changed (the diff touches no `confidence` key); `use_note.status`
is provisional in each; each body is empty; each `use_note.means` is one sentence; no `not_for` has more
than four lines. No changed spoken sentence carries "source(s)", "record(s)", "survives", "reach us",
"evidence", "attested", "documented" or "preserved", the word "modern", a scholar's name or a year after
420. Every new `sources` entry has `source_id`, `locus` and `license: public-domain`, the value every other
hal entry for that source carries (vulgate-prefaces 21, jerome-ep22 24, jerome-ep127 29, jerome-ep77 15,
augustine-letters 10, ep108 37, marcella-letters 10). No record holds two entries for one source.

Every new or changed locus was printed and checked:
- vulgate-prefaces (registered vii.ii-vii.iv; the Hebrew Questions and Gospels prefaces sit in vii.ii,
  before vii.iii at line 46727): 46511-46515 "by a reference to the original authority"; 46640-46644
  "call me a forger"; 46714-46716 "revised by a comparison of the Greek manuscripts"; 47064-47067
  "almost from the cradle ... grammarians, rhetoricians, and philosophers"; 47078-47082 "our poor pages
  and copies which are less remarkable for beauty than for accuracy"; 47197-47199 "in lily youth, after
  reading the flowery rhetoric of Quintilian and Tully". All exact, all inside their prefaces.
- jerome-ep22: 6460-6465 (sec. 30 begins at 6459) "forego the library which I had formed for myself at
  Rome"; 6449-6471 runs from sec. 29 "How can Horace go with the psalter" to sec. 30 Plautus and the
  prophets. Right.
- jerome-marcella-letters: Letter XLII sec. 1, 8399-8400 "The question you send is short and the answer
  is clear." Exact; XLII is registered.
- jerome-ep127: sec. 7, 26174-26189 (ends at the blank line before sec. 8 at 26190) "recourse was had to
  her", "(including sometimes priests)"; sec. 8, 26203-26209 "bridged by a constant correspondence";
  sec. 1, 25964-25967 "trace her pedigree through a line of consuls and prætorian prefects". Exact.
- jerome-ep108: sec. 3, 20869-20874 "a descendant of the Scipios and the Gracchi"; sec. 14, 21400-21401
  "among these thousands of monks"; sec. 20, 21696-21697 "a monastery for men, the charge of which she
  left to men"; sec. 34, 22188-22195. Exact except F5.
- jerome-ep77: sec. 1, 17347-17351 "the epitaph of Nepotian" (17350); sec. 2, 17364-17365 "To-day you
  give me as my theme Fabiola". Exact.
- augustine-letters (npnf101; Epp. 71, 75, 82 are in the registered list): Ep. 71 secs. 4-5,
  32516-32556 ("Thereupon arose such a tumult in the congregation", 32546-32547; "(it was in the town
  of Oea)", 32550); Ep. 75 sec. 20 (begins 33867), 33929-33933 "rendered the divine words as I found
  them understood by those who speak the Hebrew language"; Ep. 82 sec. 35 (begins 35730), 35735-35742
  "my only reason for objecting to the public reading of your translation from the Hebrew". Exact.

## Findings

1. hal.term.hebraica-veritas, `senses.informational`, second sentence (left unchanged in a changed
   record). NON-BLOCKING. Words: "The Greek is loved and quoted constantly; but when the two disagree,
   the Hebrew is heard first." This states Jerome's principle as the practice of the whole world. The
   same pass changed `plain_meaning` to "In this view it stood closer..." for exactly this reason
   (OG-15, OG-30, and the record's own not_for[1], "treating the principle as this world's consensus
   rather than Jerome's own"). The passages make it Jerome's: Hebrew Questions preface, 46513-46515,
   "to correct the faults ... in the Greek and Latin copies, by a reference to the original authority";
   Augustine's Ep. 82 sec. 35, npnf101 35736-35742, prefers the Septuagint "to which the seal of
   approbation was given by the apostles themselves". Fix: "The Greek is loved and quoted often. But in
   Jerome's work, when the two disagree, the Hebrew is heard first."

2. hal.term.hebraica-veritas, `senses.personal`, sentence 2 (split by the fixer, claim kept). NON-BLOCKING.
   Words: "It meant years with teachers outside the faith." Ep. 125 sec. 12, 25508-25513, names his first
   Hebrew teacher as "a brother who before his conversion had been a Jew", a teacher inside the faith.
   The Job preface, 47034-47036, tells of one paid teacher "a native of Lydda, who was amongst the Hebrews
   reckoned to be in the front rank"; the Daniel preface, 47205, of "a certain Hebrew who encouraged me".
   No passage gives years spent with teachers outside the faith. Fix: "It meant long, hard years of
   Hebrew. Some of his teachers were Jews."

3. hal.term.grammaticus, `senses.personal`, sentence 1. NON-BLOCKING. Words: "his habit of defending a
   rendering word by word". The old text said "letter by letter"; the new "word by word" is the stock
   phrase for literal translation, which Jerome rejects outside scripture: Ep. 57 sec. 5, 13315, "I
   render sense for sense and not word for word". A hearer may take the sentence to mean he defended
   word-for-word renderings. Fix: "his habit of defending each rendering point by point".

4. hal.term.bibliotheca, `use_note.means`. NON-BLOCKING. Words: "like the library he formed at Rome and
   kept, on which his work leaned." Ep. 22 sec. 30, 6462-6464, says he could not forego the library
   "when I was on my way to Jerusalem". The same section has him swear, 6500-6501, "if ever again I
   possess worldly books ... I have denied Thee". "kept" with no time can be heard as keeping it for
   good. Fix: "like the library he formed at Rome and took with him on his way to Jerusalem, on which his
   work leaned."

5. hal.term.epitaphium, `sources[0].locus`. NON-BLOCKING. The quoted span "'In this letter I have built'"
   is not exact. Lines 22190: In this letter “I have built” to your memory. Fix the locus to: "sec. 34,
   'In this letter "I have built" to your memory "a monument more lasting than bronze"', with the
   inscription cut on her tomb (lines 22188-22195)".

6. hal.term.epitaphium, `use_note.means` (unchanged). NON-BLOCKING. Words: "which we have mainly in
   Jerome's hand". "we have" speaks of holding texts, the record-talk near-form OG-41 bars ("what we
   kept"). Fix: "The memorial letter for the dead, which joined mourning with a lesson in holy living, and
   which Jerome mainly wrote."

No over-removal found. The one held claim (matrona: senatorial wealth "independently well established")
was rightly removed: searched Palladius (Clarke) ch. 41, line 475 ("the Roman lady Paula ... a woman of
great distinction in the spiritual life", no rank or wealth), Sulpitius Dialogi I.8-9 (npnf211, from
2889), and the registered npnf203 and npnf101 divisions; only Jerome's own letters speak of the women's
rank. The other old sentences removed (bibliotheca "not on a title or position"; epistula "the record is
almost entirely letters"; epitaphium "Nearly everything known ... from one hand"; exegesis "clergy came to
her own house"; grammaticus "best-attested", "sharpest", "every", "all"; hebraica "rioted",
"congregations", "the whole translation project") were record-talk, a stretch, or contradicted, as the
notes say. Checked: Ep. 127 sec. 7 names no house; "the whole translation project" is contradicted by the
Gospels preface (46714-46716, against the Greek) and De Viris 135 (npnf203, "the New Testament from the
Greek").

Changed sentences tested and found sound (in brief): bibliotheca informational (Job preface 47060
"barking critics", 47081-47082; Gospels preface 46715-46716) and "We do not tell its size" (searched
"librar" in all registered divisions of npnf206, npnf203 vi.xi and vi.xii, npnf101 Jerome letters: no
size); epistula evidential (Ep. 127 sec. 8, 26203-26209; Letter XLII); epitaphium evidential and personal
(Ep. 108 sec. 34; Ep. 127 sec. 1, 25948-25960; Ep. 77 secs. 1-2; hedge in the OG-26 form); exegesis
informational and evidential (sec. 7 as above; "she gave her own opinion not as her own but as from me or
some one else", 26182-26183); grammaticus informational ("my master Donatus on Virgil", npnf203
51742), evidential sentence 1, translational, quick_meaning; hebraica plain, quick, evidential (tumult,
Oea named by Augustine at npnf101 32550), means; matrona evidential (20872-20873; 25964-25967); monachus
evidential, means, not_for[0] (Ep. 108 secs. 14 and 20; Ep. 108 sec. 29, 22104 "virgins and monks" at
Paula's funeral; Jerome's Apology III.24, npnf203 55562-55564, "I sent the presbyters, Vincentius,
Paulinianus, Eusebius, Rufinus"; Apology I.21, 51987 "My brother Paulinian"; Ep. 138, 28542-28543).

Consistency. Matters several records tell, as far as this set touches them:
- 4 (Marcella): exegesis now says no house and "some who questioned her were priests", which sec. 7
  (26186-26187) bears out; `hal.gravity.marcella-authority` and `hal.force.sack-of-rome` agree.
- 7 (Bethlehem's people): monachus now says "we name few ... besides Jerome", which the Apology passages
  above bear out. `hal.core.hieronymian` and `hal.story.day-at-monastery` still carry the old limit (see
  "same fault elsewhere").
- 8 (Oea): hebraica now says "tumult" (npnf101 32546-32547); `hal.gravity.hebraica-veritas`,
  `hal.term.vulgata`, `hal.story.oea-gourd` and `hal.quote.oea-tumult` agree. `hal.figure.augustine`
  floruit still says "revolt".
- 13 ("senatorial"): matrona dropped it with the held claim; nothing in the set now voices it.
- 14 (Hebrew): hebraica-veritas keeps the fluency dispute out (not_for[2]); no contest of scholars voiced.
Within the set the eight records agree with each other (Marcella's correspondence in epistula and
exegesis; the memorial letters in epitaphium and matrona).

## Dates to restore

1. hal.term.epistula, `senses.evidential`. Old words: "hold the two poles together for decades". The fixer
   removed "for decades" because "no passage gives the span"; it rests on the standard chronology, and no
   vendored text contradicts it (Ep. 108 sec. 35, 22233-22239, gives Paula "twenty years at Bethlehem").
   Restore as: "We taught and held together by letter for decades."

## Rulings on the fixers' unsettled items

1. bibliotheca, not_for[2] ("stating the collection's size or holdings"): a guard, not spoken. It forbids
   no false statement about size; "holdings" is narrower than the texts allow (Ep. 22 sec. 30, 6467-6469,
   Cicero and Plautus). Policy: for the lead.
2. bibliotheca, possible widening (Rufinus's Apology II, npnf203 49298-49306, hostile): for the lead;
   nothing added, rightly.
3. epistula, "After 385" in `senses.personal`: stays under the dates rule. Nothing vendored contradicts it
   (Jerome's Apology III.22 gives "the month of August" and no year).
4. epitaphium, the Ep. 108 locus "formally titled Epitaphium Sanctae Paulae": supported by nothing in the
   vendored edition. Line 20791 heads it "To Eustochium."; "Epitaphium" occurs nowhere in the file. The
   locus is unspoken; the spoken fields never use the title. Minimal true locus: "whole letter (headed
   'To Eustochium' in this edition; a memorial for Paula)". For the build thread or lead.
5. epitaphium, `use_note.years` 404 to 412: editor's headnote years; stays under the dates rule.
6. exegesis, other records with Marcella's "house": `hal.gravity.marcella-authority` now names no house of
   study (checked); nothing left in this set.
7. grammaticus, "The standard accounts place his rhetoric training at Rome in general, not with Donatus
   himself." (spoken, `senses.evidential`): UNSUPPORTED by any registered passage, and it hedges with an
   appeal to later accounts, not in the voice's own words. The only vendored statement on it, the
   editor's life (npnf206 988-993, "he studied rhetoric ... under Ælius Donatus"), says the opposite, but
   an editor's note is not voiced. Jerome's own Apology I.30 (npnf203 52483-52486) speaks of standing "a
   curly youth ... before the master of rhetoric" and names neither the master nor the city. True
   rewording for the lead: "Jerome names Donatus as his master. He also tells of standing as a youth
   before the master of rhetoric, but he does not name him." This item is on the lead's waiting list
   (OG-20 "standard accounts"): the fixer rightly left it.
8. grammaticus, the `hal.source.jerome-de-viris` entry (ch. 135) supports no sentence: confirmed (npnf203
   41780-41822 never name Donatus). Leaving it is a build decision; for the lead.
9. hebraica-veritas, the `hal.source.jerome-augustine-letters` locus "Ep. 112 (the defense against
   Augustine)" points at a headnote-only division of npnf206 (world file). Unspoken. The same reply is now
   cited correctly as npnf101 Ep. 75 sec. 20. Suggest the build thread drop or repoint the old entry; no
   spoken sentence rests on it alone.
10. monachus, `hal.core.hieronymian` (line 55) and `hal.story.day-at-monastery` (line 54), "The unnamed
    members ... are never individuated": read narrowly it is true; read as "no member is named" it is
    contradicted by Jerome's Apology III.24 (npnf203 55562-55564) and I.21 (51987). True wording: "Besides
    Jerome, we name few of the Bethlehem men, and we tell little of any one of them."
11. monachus, possible widening (Against John of Jerusalem, npnf203 vi.viii, Paulinian's ordination): no
    hal source record; for the lead.

## Second read of unchanged records

The unchanged list for this part (`hal_R3_unchanged.txt`) is empty. No record was second-read. Instead the
sentences the fixer read and left in the eight changed records were read against their passages; F1 and F6
come from that read.

## For the project lead

- "standard accounts" in `hal.term.grammaticus` senses.evidential and its not_for[1] (ruling 7).
- Unvoiced fields that now disagree with corrected spoken fields (left by rule): `hal.term.bibliotheca`
  divergence_note ("attested throughout his prefaces"); `hal.term.exegesis-as-practiced-authority`
  divergence_note ("a genre modern scholarship reads as partly self-vindicating"); `hal.term.grammaticus`
  divergence_note ("Jerome's own repeated references to Donatus as his teacher": the registered texts give
  one, Apology I.16).
- Source record summaries carry editor's words not voiced: `hal.source.jerome-ep127` work line ("the
  Aventine household", "the Roman clergy's consultations of her after 385", "the 410 Gothic sack");
  `hal.source.jerome-ep108` work line ("Epitaphium Sanctae Paulae"). The voiced records in this set do not
  repeat them.
- `hal.term.epistula` not_for[0] says "the mere fact that we hold the letters", an archivist's phrase in a
  guard line. Not spoken; reword if guards are to follow OG-41.
- Possible widenings named in rulings 2 and 11, and Rufinus's Apology II on Jerome teaching grammar to
  boys at Bethlehem (npnf203 49303-49306), which the grammaticus fixer also declined to use.

## For the build thread: same fault elsewhere

- `hal.figure.augustine` floruit (line 32): "the Oea congregation's revolt over one changed word"; Augustine
  says "tumult" (npnf101 32546-32547). Floruit is a lead-only field.
- `hal.core.hieronymian` (line 55) and `hal.story.day-at-monastery` (line 54): "never individuated" (ruling
  10).

## What was searched

- The diff `3a71d46a..bbdb13a8` for each of the eight records, the records whole, and each notes file in
  `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/`.
- Source records' `work`, `edition` and body for vulgate-prefaces, jerome-ep22, jerome-marcella-letters,
  jerome-ep127, jerome-ep108, jerome-ep77, augustine-letters, jerome-augustine-letters,
  jerome-apology-rufinus, palladius-lausiac, sulpitius.
- Every new or changed locus printed by line number (listed above).
- npnf206 for "librar", "Epitaphium", "sense for sense", "word for word", "monk", "brethren", "brothers"
  within Ep. 108; npnf203 vi.xi and vi.xii for "rhetori", "Donatus", "librar", "monk"; npnf203 De Viris
  135 for "Donatus"; npnf101 for "librar" (Jerome's letters only bear); Palladius (Clarke) for "Paula";
  npnf211 for "Jerome".
- The hal records for "riot", "revolt", "her house", "individuated", "no text of ours names", "standard
  accounts", "heard first", and "Oea".
- License values of every hal entry for each source newly cited.

Nothing could not be checked within the read-only limits.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
