# hal full-read fix pass: independent review, round 1, part 17

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, diff `3a71d46a..bbdb13a8`. Line numbers are in
`cic/texts/npnf206_jerome-principal-works.xml` unless a file is named.

VERDICT: REVISE (1 blocking finding, 1 non-blocking finding; 0 dates to restore; 0 rulings needed on spoken "Not settled" items, 4 items passed to the project lead)

| Record | Sentences changed | Result |
|---|---|---|
| hal.quote.the-city-which-had-taken-the-whole-world | 1 (modern_lens_note, first sentence split in three); status; body removed | Pass |
| hal.quote.they-have-left-untold-the-name | 4 (modern_lens_note); status; body removed | Pass with non-blocking finding 2 |
| hal.quote.those-of-my-own-order | 1 (modern_lens_note, backslashes and case); status; body removed | Pass |
| hal.voice.craft | 1 (characteristic_concerns[4]); body removed | Pass |
| hal.core.hieronymian | 13 spoken sentences, 2 loci extended, 2 new sources entries; body removed | REVISE (finding 1) |

## Findings

### 1. BLOCKING. hal.core.hieronymian, `cautions` 7) and `thin_topics[3].note`: a false limit on the school and the copying work

Record words (both rewritten in this pass):
- cautions 7): "A scriptorium or a school is pieced together from other monastic houses. Never state those as known fact."
- thin_topics[3].note: "The scriptorium and the school are pieced together from other monastic communities."

The fixer searched only Ep. 108 (notes, change 10). Two registered passages tell of both things at Bethlehem:
- School. Rufinus's Apology to Apronianus II.8, registered division vi.xi (`hal.source.rufinus-apology`), `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` lines 49302-49311: "after he had settled in the monastery at Bethlehem, and indeed not so long ago, he took the office of a teacher in grammar, and explained 'his own' Maro and the comedians and lyrical and historical writers to young boys who had been entrusted to him". Rufinus is hostile, so this is his word, not ours. But it is not "pieced together from other monastic houses".
- Copying. Jerome's own preface to the books of Solomon (division vii.iii.x, inside `hal.source.vulgate-prefaces`, which registers the Vulgate Old Testament prefaces), line 47124: "you support my secretaries and copyists". `hal.term.scriptorium` already tells it this way ("Jerome kept secretaries and copyists at work, and two bishop friends sent help for their keep. No text of ours names a room or house where they worked"). So the core record now disagrees with the term record.

Why: a limit that a vendored, registered passage contradicts (the worst class), and inconsistent with `hal.term.scriptorium`.

Minimal fix:
- cautions 7): "A scriptorium or a school is pieced together from other monastic houses." becomes "Jerome tells of his secretaries and copyists. Rufinus, who was hostile, says Jerome taught boys the old authors at Bethlehem. No text of ours names a room for copying or a school house." Keep "Never state those as known fact." only if it is changed to "Never state more than that as known fact."
- thin_topics[3].note: "The scriptorium and the school are pieced together from other monastic communities." becomes "Jerome tells of his secretaries and copyists, and Rufinus, who was hostile, says he taught boys there. No text of ours names a room for copying or a school house."
- Add, if the fixer wants the loci: `hal.source.vulgate-prefaces` locus clause "preface to the books of Solomon (line 47124)"; `hal.source.rufinus-apology` locus "Apology II.8 (npnf203 lines 49302-49311)". Both are registered, so these are not widenings. A new `hal.source.rufinus-apology` entry would copy the license other hal entries for that source carry.

### 2. NON-BLOCKING. hal.quote.they-have-left-untold-the-name, `modern_lens_note`, last sentence

Record words: "Nobody in this world died at the hands of a hostile empire. The deaths it did suffer arrive in someone else's rebuke to a third party."

The fixer rightly removed the old scope "This world's only violent deaths are in that sentence" and the "one clause". With that scope gone, "The deaths it did suffer" now reads as every death the world suffered. That is too wide. Jerome himself tells, in his own memorial and not in a rebuke, that soldiers "scourged her and beat her with cudgels" and that "After a few days she fell asleep in the Lord" (Ep. 127 secs. 13-14, lines 26358, 26376), and that in Rome "lifeless in its streets and houses lie / Unnumbered bodies of its citizens" (sec. 12, Jerome quoting Virgil, lines 26342-26344). The attack's deaths do stand only in Innocent's Ep. 137 (28468-28474, 28480-28482); Ep. 135, 136, 138, 139 name none (read 28386-28610).

Minimal fix: "The deaths in that attack are told only in someone else's rebuke to a third party."

## Dates to restore

None. No AD year or span was removed or changed in this set. Kept as before: `use_note.means` "in 412" (city quote), "in 384" (own-order quote), `years` fields, core `horizon` "c. 382-420 CE" and "In the last ten years", core cautions 6) "before 382", voice.craft `identity` "from 382 to 420".

## Rulings on the fixers' unsettled items

The "Not settled" items in this set are all policy or unvoiced-field items. None concerns a spoken sentence, so none needs a ruling. Each is passed under "For the project lead":
- city quote: `use_note.means` "dictating in 412" and locus "by Alaric in 410" (dates rule; locus unvoiced).
- untold quote: `confidence.divergence_note` record-talk; locus "a.d. 417".
- own-order quote: "in 384" (dates rule).
- voice.craft: "hebraica veritas" in `flavor_notes[1]` and `characteristic_concerns[1]`; `identity` years.
- core: dates; "Author gravity" in cautions 1); the Ep. 127 source record's "Aventine household".

## Checks made on each changed sentence

hal.quote.the-city-which-had-taken-the-whole-world. "Jerome heard this as news from the West": "a dreadful rumour came from the West" (26315). "For him it was the fall of the city that had taken the whole world": "The City which had taken the whole world was itself taken" (26321-26322). "It was a turn for a whole age, not for one soul": fair reading, carried over from the old note without its ranking ("the closest thing this world has to a dated turning point" is gone). No year is voiced; "408" and "410" at this place are endnotes (26316-26317, 26323-26324). Front matter: status provisional, body empty, `means` one sentence, two `not_for` lines. Text and rendering untouched.

hal.quote.they-have-left-untold-the-name. "fell on the district of our own church": "the district belonging to their church" (28471-28472). "The two women who told the pope chose not to name him, and he wrote down that they had chosen": "they have left untold the name and motive of his human agent" (28472-28474). "We cannot give you their own words. We have them only as he tells them": "have deplored to me" (28470), "These ladies tell me" (28490); no letter of theirs is named. This now matches world shape (a). "The killers were other Christians" (kept): Jerome's "the onslaughts of the heretics" (Ep. 139) is fair support. Record-talk ("the record failed", "survives", "is lost") is gone from the spoken field. Front matter correct.

hal.quote.those-of-my-own-order. The quoted span "those of my own order" matches line 6367 exactly, lowercase. "a letter he circulated": fair; Rufinus (hostile, registered vi.xi) says others "vied with one another in copying out" the treatise (npnf203 49019-49025). No claim added or dropped. Backslashes gone (OG-12 item closed). Front matter correct.

hal.voice.craft. "We cannot give you a text the women wrote themselves": true of every vendored file I searched; the old "were never kept" voiced a gap as the tradition's own absence (OG-41). Matches the core record and the untold quote. Body removed; the record keeps `sources: []`.

hal.core.hieronymian.
- `horizon` "Marcella's household in Rome", "Rome, Marcella's circle": Ep. 127 sec. 3 "the needs of a large house" (26039-26040), sec. 5 "in Marcella's cell" (26107-26108), sec. 7 "recourse was had to her" (26177-26179). "Aventine" rightly out (only unregistered Ep. 47, line 9224, and editors' notes).
- `formation_logic` "formed by fasting and by learning scripture every day": "all had every day to learn a certain portion of the holy scriptures" (Ep. 108 sec. 20, 21714-21716). "Paula went on to learn the Hebrew itself": 22019-22021. "It did not come from a bishop's office or rule over land": Jerome is "Our fellow-presbyter" (Ep. 135, 28401); agrees with voice.craft.
- `thinness` "Few others outside his circle tell of us": agrees with cautions 8). "Eustochium and the younger Paula told Innocent of Rome of the attack in our district. I can give you their report only as he tells it": 28468-28474, 28490-28494; matches shape (a). "They appear only in passing and are never heard": Ep. 108 sec. 6 "her servants" (20963), sec. 20 the maid (21719-21721).
- cautions 1) "He gathered and listed his own writings himself": De Viris ch. 135, "one book of Letters to different persons", "one book of Epistles to Marcella" (npnf203 41786-41799). "Nearly every account of the women's agency": fair (Innocent's report is the exception).
- cautions 7) first two sentences: supported (21712-21714, 21714-21716, 21718-21719). Third sentence: finding 1.
- thin_topics[0], [2]: as above. thin_topics[3]: finding 1.
- Loci. ep108: 20960-20966 sits in sec. 6 (opens 20949); 21699-21722 in sec. 20 (opens 21691); 22017-22021 in sec. 27. ep127: 26036-26042 in sec. 3; 26107-26110 in sec. 5; 26157-26189 in sec. 7 (opens 26155). All cited words stand inside the ranges; no range starts in the section before. One entry per source; no duplicates.
- New entry `hal.source.attack-letters-416`: Ep. 137 is inside the source record's divisions v.CXXXV-v.CXXXIX. 28468 is the first line of Innocent's text; "told him of it only in part" stands on "had they spoken to me concerning it more freely than they have" (28493-28494). License `public-domain`, as the 18 other hal entries for that source carry.
- New entry `hal.source.jerome-de-viris`: ch. 135 opens at npnf203 line 41782 (the div3 for "Jerome the presbyter"), inside division v.iii. License `public-domain`, as the 5 other hal entries carry.

No new sentence in this set rests on an unregistered passage, a headnote, an endnote or a prolegomenon. No confidence mark moved. No "modern", modern scholar's name or year after 420 in a changed emic spoken field. No held claims in any of the five notes; I found no over-removal (the removed "in later life", "everything", "wholly absent", "Aventine" and "fixing a word against the Hebrew" as a universal were each a stretch or unregistered; voice.craft still keeps the Hebrew discipline as a concern).

## Second read of unchanged records

Only one unchanged record in this part: hal.quote.she-put-on-sackcloth. Read whole.
- `text` matches Ep. 77 sec. 4 at 17449-17464, the ellipsis standing for "frequenting the baths, flitting through the streets, shewing their harlot faces everywhere" (17451-17452). Locus range opens inside sec. 4 (sec. 4 opens 17447).
- `modern_lens_note`: "divorced a first husband and remarried while he lived - which this world held to be wrong": "I readily admit this to have been a fault" and "the rigour of the gospel takes away from women all pretexts for re-marriage so long as their former husbands are alive" (Ep. 77 sec. 3, lines 17425-17426 and 17441-17443). "the point of the letter is that it worked": fair; "What sins would such a penance fail to purge away?" (17464).
- `modern_rendering` adds and drops nothing of weight ("at this very time" for "at this time" is a small intensifier, not a claim).
- `means`, `not_for`: supported. No finding.

## Matters several records tell (those this set touches)

- 3, the attack. The passages bear out: the women "deplored" and "tell" (28470, 28490); "fires" (28470-28471); "the district belonging to their church" (28471-28472); Jerome's "our house" destroyed by "the heretics" (Ep. 139). Every record in this set now tells it that way. None says "letter", "burned" or "Pelagians".
- 4, Marcella. No house of hers is named as the place of study in Ep. 127 sec. 7. The core record now says "household in Rome" and "Marcella's circle", which secs. 3 and 5 bear out. No "Aventine" remains in the set.
- 5, the sack. Ep. 127 secs. 12-13 say "the City", "the soldiers", "the barbarians"; "Alaric" and "the Goth" stand only in endnotes 3577-3578 (26316-26324). Only the city quote's locus, an unvoiced field, says "by Alaric in 410". "After a few days" stands at 26376.
- 7, Bethlehem's people. Paulinian (e.g. line 18466, "My brother Paulinian") and the deacon Alentius (28543) are named. The core record's "unnamed members ... never named one by one" and "unnamed members ... never individuated" speak only of the unnamed, so they are true as worded.
- 11, the women's words. The set tells it one way: "We cannot give you a text the women wrote themselves" (voice.craft), "I cannot give you a text any of the women wrote" (core), "We cannot give you their own words" (untold quote).
- 14, Hebrew. Core cautions 4) keeps "began as a young man and partly acquired it" (22017-22019). No contest of scholars is voiced.

## For the project lead

- `hal.quote.they-have-left-untold-the-name` `confidence.divergence_note` still says the women's account "is lost, and survives only as this reply" and "reaches us". This is record-talk, and it also says "lost" of a letter that Ep. 137 never names (shape (a)). Left by rule.
- `hal.source.attack-letters-416` `work` line and body say the women's "own letter does not survive" and "whose letter is attested but lost". This disagrees with shape (a) and OG-20. It is a source record, outside this set.
- `hal.source.jerome-ep127` `work` line says "the Aventine household" and "the 410 Gothic sack". Neither stands in a registered passage of Ep. 127.
- `hal.quote.the-city-which-had-taken-the-whole-world` locus says "the sack of Rome by Alaric in 410", from endnotes only. Unvoiced.
- `hal.voice.craft` keeps "Honesty about what our writings leave silent", while the core record's fixer removed "our writings" from `thin_topics[2]` as record-talk. The word is not on the brief's list. One rule for both would help.
- `hal.voice.craft` "hebraica veritas" as the world's own label (`flavor_notes[1]`, `characteristic_concerns[1]`): the Latin phrase stands only in editor's matter (fixer's search; OG-15, OG-30).
- `hal.core.hieronymian` cautions 1) "Author gravity" is project vocabulary in a voice-facing field.
- Possible widening, from the core notes: Ep. 47 sec. 3 (lines 9220-9224), "Marcella, who has her abode upon the Aventine". Unregistered; grounds nothing now.

## For the build thread: same fault elsewhere

- None found beyond the two fields in finding 1. `hal.term.scriptorium` already tells the copyists rightly. I did not find another hal record that says the school at Bethlehem is pieced together from other houses (grep for "school" and "scriptorium" over `records/hal`).

## What was searched

- `git diff 3a71d46a bbdb13a8` for all five changed records; each record read whole at HEAD.
- npnf206: Ep. 22 sec. 28 (6362-6372); Ep. 77 secs. 3-4 (17415-17466); Ep. 108 secs. 6, 20, 27 (20949-20967, 21691-21723, 22015-22022); Ep. 127 secs. 3, 5, 7, 12-14 (26034-26043, 26105-26111, 26155-26190, 26310-26385); Epp. 135-139 (28386-28610, for "murder", "kill", "dead", "blood", "fire", "burn", "heretic", "monaster", "house"); the preface to the books of Solomon (47115-47128); greps for "copyist", "notar", "amanuens", "shorthand", "Paulinian", "Alentius".
- npnf203: De Viris ch. 135 (41780-41812); Rufinus's Apology II.5 and II.8 (49017-49027, 49283-49311); Jerome's Apology for "grammar", "boys", "school" (no admission or denial of the teaching found); division boundaries vi.x, vi.xi.
- Source records: attack-letters-416, jerome-de-viris, jerome-ep22, ep108, ep127, rufinus-apology, jerome-apology-rufinus, vulgate-prefaces (scope lines).
- License counts for every hal entry citing attack-letters-416 and jerome-de-viris.
- `records/hal` greps for "scriptorium", "school", and record-talk words, "modern", "Aventine", "Alaric", "Goth" and 3- or 4-digit years in the five changed records.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
