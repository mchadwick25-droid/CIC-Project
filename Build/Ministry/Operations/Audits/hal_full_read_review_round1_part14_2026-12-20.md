# hal full-read fix pass: independent review, round 1, part 14

Reviewer: independent Opus review, round 1

Range reviewed: `3a71d46a..bbdb13a8`, branch `claude/records-full-read-hal`. Changed set: 4 quote records. Unchanged set: 4 quote records (all four read a second time).

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 3 non-blocking; 1 date item for the lead; 0 rulings needed on spoken sentences)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| hal.quote.buried-beneath-the-church | modern_lens_note (2 sentences reworded); status; body removed | Changes sound. Old locus off by one line (finding 1, not from this pass). |
| hal.quote.dream-follower-of-cicero | use_note.not_for[0]; status; body removed | Change sound and true. |
| hal.quote.ever-let-the-bridegroom-sport-with-you | modern_lens_note (2 sentences cut or reworded); status; body removed | Changes sound. not_for[0] now carries the held claim in negative form (finding 2). Old locus off by one line (finding 3, not from this pass). One age claim listed under Dates to restore. |
| hal.quote.fabiola-hospital | modern_lens_note (1 sentence split and reworded); status; body removed | Change sound. |

All four: `text`, `modern_rendering`, `speaker_or_author` and `license` are untouched (the diff shows no change to them). `use_note.status` is now provisional in each. Each body is empty. `means` is one sentence and `not_for` has three lines in each. No confidence mark moved. No new `sources` entry, no changed locus, no license line touched. No record-talk word in a changed field ("surviving" was taken out of buried-beneath-the-church). Pinned items hold: the dream quote's text and rendering are unchanged.

## Checks on each changed sentence

hal.quote.buried-beneath-the-church, modern_lens_note.
- New: "Psalms in three languages at one funeral is a plain detail of this community's world, and Jerome drops it in passing rather than arguing it." npnf206 lines 22129-22132: "One after another they chanted the psalms, now in Greek, now in Latin, now in Syriac; and this not merely for the three days which elapsed before she was buried beneath the church and close to the cave of the Lord, but throughout the remainder of the week." Supported. The old ranking ("the most concrete surviving detail") and the record-talk word "surviving" were rightly removed.
- New: "'Beneath the church and close to the cave' is a place a person could stand in. That is what a question about what lies in the ground is really reaching for." The quoted span matches lines 22131-22132 exactly. Fair.

hal.quote.dream-follower-of-cicero, use_note.not_for[0].
- New: "a claim that the dream literally happened as told; we have it only from Jerome's own telling". The old line ("only Jerome's written account tells it") was a mild false limit: Rufinus also tells the dream, in his Apology (registered division vi.xi, source `hal.source.rufinus-apology`), npnf203 lines 49086-49100: "he gives an account of a revelation divinely made to him ... Suddenly I was caught up in the spirit and dragged before the judgment seat of the Judge". Rufinus tells it by quoting Jerome's letter (the endnote "Id. 30"), so the new limit is true. No new `sources` entry was added. Good.

hal.quote.ever-let-the-bridegroom-sport-with-you, modern_lens_note.
- Removed: "'Sport' translates a verb of play, not of sex". No vendored Latin of Ep. 22. The only note at the word is the editor's "Cf. Gen. xxvi. 8" (npnf206 line 6222). Removal warranted (see finding 2 for what it leaves behind).
- Changed: "taken wholesale from the Song" to "taken from the Song". The passage quotes Song verses (endnote "Cant. v. 2, 4, 8", line 6227). Fair.
- Changed: "Written by a man in his forties to a girl in her teens" to "Jerome wrote this as counsel to a young girl". Ep. 22 sec. 26 opens "my Eustochium, daughter" (line 6269); sec. 25 has "us who are but young girls" (line 6251); sec. 32 has Eustochium say "I am a girl delicately reared" (line 6532). "A young girl" and "counsel" are supported. No ages are given in Ep. 22 (searched lines 5417-6971 for "girl", "young", "Eustochium" and age words). See Dates to restore.

hal.quote.fabiola-hospital, modern_lens_note.
- New: "'Hospital' here is a shelter where one woman gathered and nursed the sick, funded from her own fortune." npnf206 lines 17539-17544: she "sold all that she could lay hands on of her property ... she laid out this for the benefit of the poor. She was the first person to found a hospital, into which she might gather sufferers out of the streets, and where she might nurse the unfortunate victims of sickness and want." Supported. "At a household scale" was rightly removed: no passage gives a size.
- "modern" in modern_lens_note speaks to today's hearer by design: not a finding.

## Findings

1. NON-BLOCKING. hal.quote.buried-beneath-the-church, `sources[0].locus`: "lines 22130-22133". Not changed in this pass, but wrong. The quoted text begins on line 22129 ("<p ...>One after another they chanted the psalms, now in Greek,") and ends on line 22132 ("cave of the Lord, but throughout the remainder of the week."). Line 22133 is the next sentence ("were assembled felt that it was their own funeral"). The fixer's notes say "lines 22130-22133: matches", which is not so. Fix: change the locus to "lines 22129-22132".

2. NON-BLOCKING. hal.quote.ever-let-the-bridegroom-sport-with-you, `use_note.not_for[0]`: "a claim that 'sport' carries a sexual meaning". The fixer held "'Sport' translates a verb of play, not of sex" as unsupported, and rightly. But this not_for line still asserts the same thing in negative form, and the one note at the word points the other way: the editor's "Cf. Gen. xxvi. 8" (line 6222) sends the reader to Isaac "sporting" with his wife Rebekah. The record now says "The erotic charge is real" in its lens note while its not_for line rules out a sexual sense of the word. Nothing is voiced wrongly, but the two lines pull apart. Fix: "a claim about what the Latin word behind 'sport' means".

3. NON-BLOCKING. hal.quote.ever-let-the-bridegroom-sport-with-you, `sources[0].locus`: "lines 6222-6228". Not changed in this pass, but wrong. The quote begins on line 6221 ("<p ...>25. Ever let the privacy of your chamber guard you; ever") and ends on line 6227 ("of love.” ... Then He will reply:"). Line 6228 is the Bridegroom's reply, which the quote leaves out. Fix: change the locus to "lines 6221-6227".

No blocking findings. No over-removal found: each held claim (the sense of "sport", the two ages, "at a household scale") rests on no passage in a registered division.

## Dates to restore

Count: 1 (an age figure, not an AD year; listed so the lead can rule with the other dates).

- hal.quote.ever-let-the-bridegroom-sport-with-you, modern_lens_note. Old words: "Written by a man in his forties to a girl in her teens, which is part of what a reader should see." Removed because no passage gives either age. The ages can only come from a standard chronology of Jerome's and Eustochium's births. Note for the lead: the usual birth year for Jerome (about 347) would make him under forty in 384, so the old words may not match even the standard dating. If the lead rules that such figures stay, the old sentence goes back; if not, the new "Jerome wrote this as counsel to a young girl" stands.

No AD year was removed or changed in any of the eight records.

## Rulings on the fixers' unsettled items

None of the fixers' "Not settled" items for these eight records concerns a spoken sentence. They are dates the fixers left in place under the dates rule ("404", "384", "374", "399 or 400", "410", "412", "around 386", "382"), the word "modern" in a modern_lens_note (by design, not a finding), and the `divergence_note` generalization (a policy item, below). No ruling is needed.

## Second read of unchanged records

The unchanged set has four records; I read all four sentence by sentence.

- hal.quote.city-taken. Text matches npnf206 lines 26320-26325 with the editor's note "By Alaric, 410 a.d." left out (lines 26322-26323). "Dictating": "as I dictate" (26320-26321). not_for[0] "heard of the sack second-hand": "a dreadful rumour came from the West" (26314-26315) and "be it mine to say what I have heard" (26351). "At Bethlehem" is fair synthesis from his other letters. "410" and "412" rest on the editor's notes and chronology: left by the dates rule. No "Goths" or "Alaric" in any spoken field. Sound.
- hal.quote.detestable-monks. Text matches 8111-8115. `means` voices the death by fasting as the crowd's charge ("whispers such as these were audible in the crowd", 8110-8111), which keeps matter 2 one way. not_for[2] stands on Jerome's reply at 8117-8119. Sound.
- hal.quote.dispute-to-learn. Text matches 26166-26170. "Them" is the scriptures (26165-26166). The record says nothing of a house, of "Roman clergy" or of how she gave her answers, so matter 4 is not crossed. not_for[0] ("we have her words only in Jerome's admiring report") is true of the registered texts. Sound.
- hal.quote.eyes-of-faith. Text matches 21139-21143, at Paula's arrival in the Bethlehem cave (21132-21133), sec. 10. Stays Jerome's (pinned). "around 386" and "404" are dates left by rule. Sound.

## Consistency

- Matter 10 (the dream): dream-follower-of-cicero tells it as Jerome's own account in Ep. 22 sec. 30, with no town; its `years` "374" is the editor's dating, which OG-24 leaves open. Consistent with the world file's shape (d).
- Matter 2 (Blaesilla): detestable-monks tells death by fasting as the crowd's charge. Consistent.
- Matter 5 (the sack): city-taken does not read the fall as judgment and names no Goths or Alaric. Consistent.
- Matter 16 (Fabiola): fabiola-hospital says nothing of where she lived, so it does not carry the false limit "never lived at Bethlehem".
- The four changed records do not tell any event two ways against each other or against the four unchanged ones.

## For the project lead

- Two records (buried-beneath-the-church, ever-let-the-bridegroom-sport-with-you) keep a `confidence.divergence_note` saying a letter "in this circle means a public document with an argument to win, not private correspondence". The fixers flagged it as a generalization past any passage they read. It is unvoiced metadata; it waits on you.
- The age figures in Dates to restore above.
- `retrieval.retrieve_when` in buried-beneath-the-church still says "what physically survives of this community". It is a retrieval trigger, left by rule.

## For the build thread: same fault elsewhere

- None found. A search of `records/hal` for "forties", "in her teens", "verb of play", "household scale" and "most concrete" finds only the body of `hal.quote.boxwood-letters` ("at its most concrete"), which is not a spoken field and was not in this set.

## What was searched

- `git diff 3a71d46a bbdb13a8` for each of the four changed records; each of the eight records read whole in the working tree, with its notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/`.
- npnf206 (`cic/texts/npnf206_jerome-principal-works.xml`) printed with line numbers at 6220-6229, 6248-6254, 6476-6490, 6528-6534, 8106-8120, 17534-17550, 21128-21145, 22114-22134, 26160-26190, 26310-26328, 26345-26352. Ep. 22 (lines 5417-6971) searched for "girl", "young" and "Eustochium".
- npnf203 (`cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`) lines 49074-49100, Rufinus's telling of the dream in division vi.xi.
- Source records `hal.source.rufinus-apology`, `hal.source.jerome-ep22`, `hal.source.jerome-ep108`, `hal.source.jerome-ep77` for `work`, `edition` and scope words.
- License values on all hal `sources` entries (only "public-domain" occurs).
- I could not check the Latin of Ep. 22 sec. 25: no vendored Latin text of it has a source record in this world.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
