# ijc full read, independent review, round 1, part 9 (demonstrations)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-ijc`, HEAD `2b2fa4e6`, base `09aa8fc1`. Repo read only; this file is the one write.

VERDICT: REVISE (7 blocking, 2 non-blocking; 0 dates to restore)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| ijc.demo.hypocrisy | 3 (exchange[1]) + 1 sources entry | Changes right; entry in scope. One unchanged sentence now a stretch against the story it uses (finding 4); one non-blocking consistency item (finding 5). |
| ijc.demo.never-settled | 1 (exchange[1]) + 1 sources entry | PASS. Change right; entry in scope. |
| ijc.demo.ordinary-day | 1 (exchange[1]) + 1 sources entry | Softened limit right. New sources entry cites Confessions IX.9 and IX.11, outside the source record's scope (finding 1). Unchanged sentence on the empresses is contradicted (finding 3). |
| ijc.demo.reading-confusion | 5 (exchange[1], exchange[3]) + 1 sources entry | Softened limits right. New sources entry cites Confessions IX.6, outside scope (finding 2). One non-blocking item (finding 6). |
| ijc.demo.want-to-believe | 1 (three old sentences made one) | PASS. Corrected limit grounded on Book VIII; no entry added, as entry 61 asks. |

Front matter in all five: confidence unchanged; body emptied; no `use_note` block exists on these demonstration records, so the status and `not_for` checks do not apply. No record-talk word in the changed spoken sentences. Every license value on a new entry is `public-domain`, the value every other ijc entry for the same sources carries.

## Findings

1. **ijc.demo.ordinary-day, `sources`, BLOCKING (out-of-scope entry).** New entry: `{source_id: ijc.source.augustine-confessions, locus: "Confessions IX.9, IX.11 (npnf101 lines 13962-14231)", license: public-domain}`. The source record's `work` reads "Confessions, Book 9 ch. 7 and Book 8 ONLY", and its body: "The license does not extend to the rest of the Confessions." IX.9 and IX.11 (Monica's household and her deathbed at Ostia) are outside that scope. The softened limit ("those lives were lived, and we tell little of them") is right under the brief's rule (a), since IX.9-11 contradicts the old "none of us wrote them down". But the entry may not stand. Fix: remove the entry. Keep the softened sentence. Listed for the project lead below.

2. **ijc.demo.reading-confusion, `sources`, BLOCKING (out-of-scope entry).** New entry: `{source_id: ijc.source.augustine-confessions, locus: "Confessions IX.6 (npnf101 lines 13728-13735)", ...}`. IX.6 (lines 13731-13735, "How greatly did I weep in Thy hymns and canticles ... the truth was poured forth into my heart") is outside "Book 9 ch. 7 and Book 8 ONLY". The softened limits ("we tell little of an ordinary believer's own struggle with the Bible"; "We tell little of what the listening felt like from the inside") are right under rule (a): IX.5 (lines 13663-13666, "not understanding the first portion of the book ... laid it aside") and IX.6 contradict the old limits. Fix: remove the entry; keep the sentences. Listed for the project lead.

3. **ijc.demo.ordinary-day, exchange[1].text, record line 31, BLOCKING (false limit, contradicted; inconsistent with its own source record).** Words: "The women we tell of acting are mostly two empresses, and even they speak only through other men's accounts." Leo's letters print Galla Placidia's own letter: `cic/texts/npnf212_leo-great-gregory-great.xml` lines 7200-7210, "Letter LVI. (From Galla Placidia Augusta to Theodosius). To the Lord Theodosius ... Galla Placidia, most pious and prosperous, perpetual Augusta and mother." Ep. LVI lies inside `ijc.source.leo-letters` ("the surrounding Chalcedon-era correspondence"), and `ijc.limit.f5-ordinary-day` now cites it. That limit, which this demo says it uses "directly", was corrected in this pass to: "The women we tell of acting are mostly empresses. One of them, Galla Placidia, speaks in a letter of her own to the emperor Theodosius. Most of the others we know only through men's accounts." The same limit now opens "Most of our writing comes from courts and bishops", where the demo still says "Our writing comes from courts and bishops". The fixer checked the empresses sentence and called it fair; it is not. Fix: "The women we tell of acting are mostly empresses. One of them, Galla Placidia, speaks in a letter of her own to the emperor Theodosius. Most of the others we know only through men's accounts." Also "Most of our writing comes from courts and bishops".

4. **ijc.demo.hypocrisy, exchange[1].text, record line 25, BLOCKING (stretch: a ranking; inconsistent with the story it uses).** Words: "He judged it worse that anyone should answer for burning a Valentinian house, which he likened to a heathen temple." Ambrose, Ep. XL.16, `cic/texts/npnf210_ambrose-select-works-letters.xml` lines 43306-43308: "Shall, then, the burning of the temple of the Valentinians be also avenged? But what is but a temple in which is a gathering of heathen?" He asks whether this too should be avenged. He does not rank it worse than funding the synagogue. "worse than heathen" is the editor's summary (line 43063, "whom he declares to be worse than heathen"), and it ranks the Valentinians, not the punishment. The fixer of `ijc.story.callinicum-synagogue`, which this demo uses as "text used directly", changed the same words in that story's `text` and `telling` to "He judged it wrong too" for this reason. The demo's fixer left it. Fix: "He judged it wrong too that anyone should answer for burning a Valentinian house, which he likened to a heathen temple."

5. **ijc.demo.hypocrisy, exchange[1].text, NON-BLOCKING (consistency).** Words: "At Callinicum, on the eastern frontier". Paulinus, Life 22 (`cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 4158-4159): "in the regions of the Hast [East], in a certain fortified city"; Ep. XL.13 (line 43256): "so mean a town". "Frontier" is in no passage. The story's fixer changed the same words to "a small town in the East" on that ground. Fix: "At Callinicum, a small town in the East".

6. **ijc.demo.reading-confusion, exchange[3].text, NON-BLOCKING.** Words: "We tell of two ways: people said the creed together, and they sang hymns and psalms". The fixer found a third way our own letter tells: Ambrose, Ep. XX.4 (npnf210 lines 41476-41478), "after the lessons and the sermon, when the Catechumens were dismissed, I was teaching the creed", and XX.13 (lines 41572-41573), "whilst the lessons were being read". Ep. 20 is inside `ijc.source.ambrose-epistles`. The new wording drops "as far as we can tell" and "the ways", so it no longer denies the third way outright. It still lets the hearer think only two are told. Fix: "We tell of two ways here: people said the creed together, and they sang hymns and psalms, as they did under siege." Whether to add the hearing of the lessons is for the project lead (below).

7. **ijc.demo.who-was-jesus (unchanged), exchange[1].text, record line 26, BLOCKING (false limit; inconsistent with its own source record).** Words: "We left no devotional memoirs about Jesus. We left definitions, written by people who were ready to be exiled over them." The Confessions are mapped to this world, and Book VIII is licensed. Book VIII.12.29 (`cic/texts/npnf101_augustine-confessions-letters.xml` lines 13128-13134): "in silence read that paragraph ... but put ye on the Lord Jesus Christ ... all the gloom of doubt vanished away." `ijc.dw.jesus`, which this demo uses as "answer-ground ... used directly", had the same sentence, and its fixer classed it a FALSE LIMIT and changed it to "Our councils did not write devotional memoirs about Jesus. They wrote definitions". The demo's own fixer flagged it as not settled. The line also voices the tradition's own absence, against the ruling of 2026-12-16. Fix: "Our councils left no devotional memoirs about Jesus. They left definitions, written by people who were ready to be exiled over them."

8. **ijc.demo.someone-like-me (unchanged), exchange[1].text, record lines 30-33, BLOCKING (false limit against a world decision; inconsistent with its own source records).** Words: "Even that we know secondhand: through a bishop's account of his own standoff, and through one man who was in the city at the time and wrote it down years later." The list of tellers is closed at two. Paulinus's Life also tells the vigil: `paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 3613-3623, "an army under arms was sent to guard the doors of the church ... At this time antiphons, hymns, and vigils began first to be practiced in the church of Milan." The world file, entries 57-59: "Paulinus's Life of Ambrose also tells the vigil ... No limit line may deny these." Both of this demo's sources now name Paulinus: `ijc.story.vigil-in-basilica` absent_detail ("through Augustine's memory, Ambrose's own interested telling and Paulinus's Life of Ambrose") and `ijc.contested.office-holder-scope` (a `sources` entry for Vita Ambrosii 13, lines 3610-3625). Fix: "Even that we know secondhand: through a bishop's account of his own standoff, through one man who was in the city at the time and wrote it down years later, and later through Paulinus's Life of Ambrose."

9. **ijc.demo.someone-like-me (unchanged), exchange[1].text, record line 29, BLOCKING (breaks the ruling of 2026-12-16).** Words: "We did not set such words down, for you or for anyone." This voices a gap as the tradition's own absence, with a universal ("for anyone"). The ruling: "a gap in the Library is never voiced as the tradition's own absence ... Limit lines say what we tell." The sentence before it already says the true limit ("we cannot show you"). Fix: delete the sentence.

## Dates to restore

None. No AD year or span was removed or changed in the five diffs. "Two years later" (hypocrisy) and "the one from Nicaea in 325" (who-was-jesus) stand as before and are listed in the fixers' notes.

## Rulings on the fixers' unsettled items

- hypocrisy, "Two years later": a date resting on standard chronology. Not ruled; it stays under the dates rule. For the project lead.
- hypocrisy, `ijc.story.callinicum-synagogue` "usual remedy" and its absent_detail: resolved in this pass. The story now reads "ordered a remedy", and its absent_detail says "Paulinus, his secretary, tells it again later". Nothing left to rule.
- ordinary-day, `ijc.limit.f5-ordinary-day` "none of us wrote them down": resolved; that record now reads "those lives were lived, but we cannot tell them to you". The demo's "we tell little of them" is consistent with it. See finding 3 for the sentence that is not.
- ordinary-day, Ambrose on the death of Satyrus: no spoken sentence rests on it. Whether it may ground anything depends on source scope (it is not in the `work` line of `ijc.source.ambrose-epistles`). For the project lead.
- reading-confusion, first turn ends on a question: policy. For the project lead, unchanged.
- reading-confusion, a third channel (lessons read in church): the present sentence is fair but thin (finding 6). Adding the channel is new content. For the project lead.
- reading-confusion, `ijc.limit.reading-alone` "We do not have an ordinary believer's own account": that record was changed in this pass (see "For the build thread").
- want-to-believe, source scope of Book VIII: ruling, RIGHT. "We tell little of one heart's own struggle to believe, from inside it, wrestling as you are" is a corrected limit, true against Book VIII (for example line 12361, "Thus did my two wills ... contend within me"), and it builds no new claim. Leaving out a `sources` entry follows entry 61; the brief allows a Book VIII entry only to ground a corrected limit, so adding one would also be allowed, not required.
- want-to-believe, `ijc.limit.jesus-to-you`: that record was changed in this pass (see "For the build thread").
- who-was-jesus (unchanged), the creed's resurrection line: SUPPORTED. `cic/texts/npnf214_seven-ecumenical-councils.xml` lines 2415-2416, the 325 creed: "He suffered and the third day he rose again". `ijc.quote.nicene-creed` line 25-26 holds the same words. Whether entry 36-37 reaches this demo is for the project lead; removing it would be an over-removal.
- who-was-jesus, "We left no devotional memoirs about Jesus": ruled FALSE LIMIT (finding 7).

## Second read of unchanged records

All three were read (the list has three): ijc.demo.bread-and-cup, ijc.demo.someone-like-me, ijc.demo.who-was-jesus.

- bread-and-cup: no finding. The quoted span matches the `modern_rendering` of `ijc.quote.ambrose-blessing-changes-nature`, which renders On the Mysteries IX.50, 54 (npnf210 lines 33203-33205, 33263-33268) and adds or drops nothing. "We would not have used your word" holds; the fixer's search for "transubstantia" finds only editors' notes.
- someone-like-me: findings 8 and 9.
- who-was-jesus: finding 7. The rest holds: Leo's "equally perilous" sentence (npnf212 lines 5487-5491) follows entry 43; the quoted Leo span matches lines 5365-5372 with a marked ellipsis; "read aloud at Chalcedon" is npnf214 lines 19997-20000.

## For the project lead

- Possible widening of `ijc.source.augustine-confessions`: Confessions IX.5 (npnf101 lines 13657-13666, Isaiah laid aside), IX.6 (lines 13728-13735, weeping at the hymns), IX.9 and IX.11 (lines 13962-14231, Monica's household and death). Two fixers cited them (findings 1 and 2). They support true sentences, but the license is "Book 9 ch. 7 and Book 8 ONLY".
- Whether reading-confusion should tell that our people heard the lessons read and preached (Ep. XX.4, XX.13; Sermon against Auxentius 8).
- Whether a turn may end on a question (reading-confusion, first representative turn).
- Whether the 325 creed's resurrection clause in who-was-jesus falls under entry 36-37.
- Dates: "Two years later" (hypocrisy) and "in 325" (who-was-jesus).

## For the build thread: same fault elsewhere

- `ijc.limit.reading-alone` and `ijc.limit.jesus-to-you` (outside this set) were changed in this pass to add NEW positive sentences built on Confessions Book VIII.12: "At Milan, Augustine was torn and weeping. He picked up Paul's letters and read, in silence, the word to put on the Lord Jesus Christ, and the gloom of his doubt was gone." and "We can also tell you one private hour. At Milan, Augustine read in silence Paul's word ...". Entry 61 says no new claims are to be built on Book VIII, and the brief allows a Book VIII entry only to ground a corrected limit. Their reviewer should rule. As they stand, `ijc.demo.reading-confusion` ("What we do tell is one standoff") and `ijc.limit.reading-alone` ("two moments") now tell different things; the demo follows entry 61.
- `ijc.limit.jesus-to-you` `why_sources_cannot_answer` still reads "public worship glimpsed once, under siege", the same closed limit as finding 8 (Paulinus also tells the vigil).
- Finding 4 and 5's words came from `ijc.story.callinicum-synagogue`, already fixed there.

## What was searched

- `git diff 09aa8fc1 2b2fa4e6` for each of the five changed records, and for `ijc.limit.f5-ordinary-day`, `ijc.limit.reading-alone`, `ijc.limit.jesus-to-you`, `ijc.dw.jesus` and `ijc.story.callinicum-synagogue` (consistency).
- Every source record's `work` line and every "ONLY"/"only" in `records/ijc/source/` for scope.
- Every `ijc.source.augustine-confessions`, `ijc.source.ambrose-epistles` and `ijc.source.leo-letters` entry in `records/ijc` for license values.
- Passages opened: npnf210 (Ambrose) lines 43058-43066, 43253-43265, 43298-43312, 43560-43568, 43969-43996, 41474-41479, 41572-41577, 33200-33206, 33260-33272; Paulinus lines 3612-3630, 4155-4170, 4260-4270, and a search for hymn, vigil and psalm; npnf212 (Leo) lines 5358-5384, 7195-7215, 9079-9087, 9258-9261, 14500-14512; npnf214 lines 2404-2420, 19993-20001, 22218-22237, 22505-22540, 22576-22593; npnf101 (Confessions) lines 13655-13667, 13726-13760, 13110-13136.
- `records/ijc` searched for "usual remedy", "ordinary remedy", "eastern frontier", "worse", "glimpsed once", "devotional memoir", "refused the sacrament".

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
