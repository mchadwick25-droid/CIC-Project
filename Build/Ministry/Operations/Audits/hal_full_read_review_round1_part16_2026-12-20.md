# hal full-read fix pass: independent review, round 1, part 16

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`.

VERDICT: REVISE (1 blocking, 1 non-blocking; 0 dates to restore)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| hal.quote.oea-tumult | 2 (modern_lens_note; not_for[1]) plus one locus clause; body cut to citation sentence | Pass |
| hal.quote.paula-escaped-his-envy | 3 (divergence_note one sentence; modern_lens_note sentences 1-3 into 2; means) | Revise: finding 1 |
| hal.quote.portus-strangers | 2 (modern_lens_note; not_for[2]); body emptied | Pass |
| hal.quote.rome-resounded | 1 (means); body emptied | Pass with non-blocking finding 2 |
| hal.quote.rufinus-writes-because-rome-is-where-the-news-is | 1 field (modern_lens_note, whole); body emptied | Pass |

Front matter, all five: `use_note.status` is now provisional; no confidence mark raised; `means` is one sentence; `not_for` has at most three lines; `text`, `speaker_or_author` and `license` untouched (diff shows no change to them); bodies are empty or hold one citation sentence only; no new `sources` entry; no license line moved or added. No record-talk word, "modern", scholar's name or year after 420 in a changed spoken field.

## Findings

1. BLOCKING. hal.quote.paula-escaped-his-envy, `modern_lens_note`, new sentence: "The Greek speaks of temper; here the charge is envy and evil-eyedness". This sets temper against envy as the difference between the two lines. The Greek also charges envy. `cic/texts/palladius_lausiac-history_clarke1918.txt`, line 435 (ch. 36, secs. 6-7): "showed qualities of temper so disastrous ... The noble Paula, who looks after him, will die first and be freed from his bad temper, so I think. [7] And because of this man no holy man will dwell in these parts, but his envy will include even his own brother." The Syriac (`cic/texts/palladius_paradise-v1-syriac_budge1907.txt`, line 1233) has "the vices of envy and evil-eyedness ... that she might escape from his envy". The true difference is what Paula is freed from: temper in the Greek, envy in the Syriac. The added contrast says more than the passages. Minimal fix: "In the Greek, Paula is freed from his bad temper; here she escapes his envy." (The unchanged divergence_note words "names the fault as temper" carry the same narrowing; they were not changed in this pass, and the fix above does not need them changed. The lead may want "names her escape as from his temper".)

2. NON-BLOCKING (over-removal). hal.quote.rome-resounded, `use_note.means`. OLD: "Jerome, leaving Rome in August 385, claims ...". NEW: "Jerome, leaving Rome in 385, claims ...". The fixer removed "August" as editor-only on the strength of world-file shape (c). Jerome gives the month himself in a registered division: `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 55425-55431 (Apology against Rufinus III.22, div vi.xii.iii.xxiii; `hal.source.jerome-apology-rufinus` registers div vi.xii): "In the month of August, when the etesian winds were blowing ... I went on board ship at the port of Rome, choosing my own time". The year 385 there is the editor's endnote (n. 3182). The fixer's held-claim note ("rests only on the editor's headnote ... no month is named") is true of Ep. 45 alone, not of the world's registered texts. Nothing in the record is now wrong, but a supported detail went out, and the record now tells the departure less fully than `hal.force.clerical-precarity`, which cites Apology III.22 for "the departure of August 385". Minimal fix: restore "Jerome, leaving Rome in August 385, claims ..." and, if the lead wants the month cited on this record, add a `hal.source.jerome-apology-rufinus` entry with locus "Book III sec. 22 (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 55425-55431)" and `license: public-domain` (the value the other hal entries for that source carry).

No other finding. Checks made for each changed sentence:

- oea-tumult `modern_lens_note`, NEW "'The Greeks' names a group within the congregation at Oea; Augustine does not say more about them." Supported: npnf101 lines 32547-32550, "such a tumult in the congregation, especially among the Greeks ... (it was in the town of Oea)". The limit is true: "Oea" and "among the Greeks" occur in the npnf101 file only at 32548-32550 and in Jerome's quotation of it at 33951-33954; Jerome's answer (Ep. 75 sec. 22, 33962-34003) says nothing of the Greeks. The removed gloss ("Greek-speaking portion of a North African congregation, not people from Greece") has no passage; removal warranted.
- oea-tumult `not_for[1]`, NEW "a neutral report; Augustine tells it to show that Jerome may be mistaken". Supported: lines 32557-32558, "From this case we also are led to think that you may be occasionally mistaken." Removed "the translation project's most serious critic" was a ranking; removal warranted. New locus clause: lines 32557-32558 printed; the words stand there, inside Letter LXXI ch. 3 sec. 5 (section opens at 32539); range does not start in another letter. Same entry, no duplicate.
- paula-escaped-his-envy `divergence_note`, NEW "Palladius writes with open hostility to Jerome, and the Syriac line passed through a later redactor's hands." Hostility: Syriac line 1233 and Clarke line 435 themselves. Redactor: the source record's own author line ("the Syriac recension as 'Anan-Isho' of Beth 'Abhe redacted it, early seventh century") and Budge's preface (lines 45, 105). Etic analytic field; the editor's dating is not voiced. Removed "six further centuries" matches neither Budge's redactor dating nor his manuscript dating (thirteenth or fourteenth century, line 43); removal warranted, and it is not a date to restore (it was removed because no dating gives it, not because it rests on one). Removed "Origenist-adjacent milieu": no passage within the Palladius source records' scope (Clarke chs. 36, 41; Syriac ch. l) says it; removal warranted.
- paula-escaped-his-envy `modern_lens_note`, NEW sentence 1 "'Evil-eyedness' is named beside envy as a vice." Supported, line 1233 "the vices of envy and evil-eyedness". Sentence 2: finding 1. Removed evil-eye "real mechanism" gloss: I searched npnf206, npnf203, npnf101 and the Clarke file for "evil eye", "evil-eye", "fascinat", "bewitch", "envious eye"; the hits (npnf206 5767, 8644, 12781; npnf203 8220, 15311, 25170, 58624; npnf101 several) are ordinary uses or lie in unregistered divisions, and none states the evil eye as a working harm. Removal warranted.
- paula-escaped-his-envy `use_note.means`, NEW "... to escape Jerome's envy, and it charges him with envy and evil-eyedness while conceding his great skill." Supported, line 1233.
- portus-strangers `modern_lens_note` and `not_for[2]`, "travelers and voyagers". Supported: npnf206 lines 17707-17709, "The seas carried voyagers to find a welcome here on landing. Travellers left Rome in haste". "Pilgrims" has no word in sec. 10 (17691-17718); removal warranted.
- rome-resounded `use_note.means`: finding 2. "Leaving Rome" stands on Ep. 45 sec. 6, lines 8694-8698, "as I go on board". The year 385 is kept under the dates rule.
- rufinus `modern_lens_note`, NEW five sentences. "He says he cannot come in person": npnf203 line 45949-45950, "It was impossible for me to do this in person." "He has just come home after nearly thirty years away": 45950-45955, "I have just returned to my family ... after an absence of nearly 30 years". "the long journey has left him too weak to travel again": 45957-45958, "The labour also of my long journey has left me too weak to begin the journey again." "So he makes his position clear in a letter": 45948-45949. "it does not read as a court": a fair reading of the letter's own terms (a report heard, a defense in writing). These lines sit just past the cited span (45939-45949) and in the unregistered division vi.ix; they reword content the old lens already carried ("his own reasons for not going are that he has just come home after thirty years away"), so nothing new was added on an unregistered passage. Removed claims: "Rufinus has not been summoned", "the outcome was not a verdict", "Anastasius ... left Rufinus to his own conscience", "the accusers were a Roman widow and a senator", "Rome is where such reports collect" rest on the editor's introduction (45898-45938) and the unregistered Anastasius letter (div vi.x). Jerome's registered Apology tells it otherwise: "the letter of Pope Anastasius condemning you" (div vi.xii.iii.xxi, line 55334 heading and 55337-55344, with "while Rome was begging you to give her the honor of your presence"), and Ep. 127 sec. 10 (npnf206 26274-26286), "She it was lastly who called on the heretics in letter after letter to appear in their own defence ... let the case go against them by default". Removal warranted; no over-removal.

## Consistency

- Matter 1 (leaving Rome). Opened Ep. 45 secs. 3 and 6 (npnf206 8630-8641, 8690-8698) and Apology III.22 (npnf203 55425-55431). They bear out: Jerome writes Ep. 45 "as I go on board"; by his own later account he sailed "in the month of August ... at the port of Rome, choosing my own time". "Ostia" and the year 385 are the editor's (headnote 8589-8592; endnote 3182). In my set only rome-resounded touches it, and it now drops the month that `hal.force.clerical-precarity` tells (finding 2). rome-resounded's quote says "Damasus ... spoke no words but mine" (8638-8639); no record in my set calls Damasus "protection", "shelter" or Jerome's "secretary". No record in my set says he was "driven out".
- Matter 8 (Oea). oea-tumult tells a "tumult" and renders it "uproar"; never "riot" or "revolt". It does not touch who gave way.
- Matter 9 (Rufinus). The Rufinus quote record does not tell the friendship, its age, or Bishop John.
- Matter 16 (Fabiola). portus-strangers keeps the Portus home apart from the hospital (not_for[0]); it says nothing of Fabiola at Bethlehem.
- Within the set: the Palladius charge is told one way in paula-escaped-his-envy after finding 1 is fixed. rufinus's `not_for[0]` and `not_for[2]` ("summoned or tried by a Roman court", "ended in a formal verdict") guard the quote's use; they deny nothing and do not clash with the removed lens claims.

## Dates to restore

None. Every AD year and span in the five records stands as before (403; 404-420; 395-400; 385 and 382-385; "around 400" and 400-401). "August" is a month that a registered primary text gives; it is reported as finding 2, not here. "six further centuries" went out because no dating gives it (see the check above).

## Rulings on the fixers' unsettled items

- oea-tumult, years 403 (editor's "(a.d. 403.)", npnf101 line 32442): a dates-rule matter; kept; for the project lead.
- paula-escaped-his-envy, Tertullian On the Veiling of Virgins XV (anf04 3586-3604): policy, a possible widening; for the project lead. Not voiced; the removal stands.
- paula-escaped-his-envy, the same "Origenist-adjacent" and "six more centuries" wording in other records: confirmed in three (see "Same fault elsewhere"); `hal.contested.paula-jerome-relationship` no longer carries it (lines 30-35 read "Palladius writing as a witness hostile to Jerome").
- paula-escaped-his-envy, years 404-420: dates rule; kept.
- portus-strangers, `retrieve_when[0]` "travelers, pilgrims and the poor": not a spoken field and left by rule; for the project lead.
- portus-strangers, years 395-400: dates rule; kept.
- rome-resounded, 385 in means and years 382-385: dates rule; kept. The year is the editor's (8592; npnf203 endnote 3182).
- rome-resounded, outside-set "August 385" in `hal.force.clerical-precarity` and `hal.source.jerome-ep45`: the month is SUPPORTED as Jerome's own (Apology III.22, npnf203 55425-55431); the year is the editor's. clerical-precarity's month is true.
- rufinus, the lens clause on his reasons resting on npnf203 45949-45958, past the cited span: SUPPORTED as Rufinus's own words at those lines. The same reasons are also reported, as a hostile teller's word, in the registered Apology II.2 (div vi.xii.ii.iii, npnf203 lines 52782-52788, "He says that he would have wished to come himself, were it not that he had lately returned, after thirty years' absence ... too infirm to begin his labours again"). Widening the locus is for the project lead, with the source record for Rufinus to Anastasius already waiting.
- rufinus, `confidence.divergence_note` quoting "was not what it afterwards became": fair as it stands; it names the volume's editor as the speaker, in an unvoiced field.
- rufinus, "around 400" and years 400-401 (editor, line 45938): dates rule; kept.

## Second read of unchanged records

All three were read sentence by sentence (the part has three): hal.quote.partially-acquired-hebrew, hal.quote.paula-hebrew-psalms, hal.quote.recourse-to-marcella. `git diff --stat` shows no change to any of them in this pass.

- partially-acquired-hebrew: text matches npnf206 22016-22019 (Ep. 108 sec. 27); rendering faithful; means keeps "as a young man" and "partially acquired" (shape g, OG-17/18); not_for lines true. No finding.
- paula-hebrew-psalms: text matches 22019-22022; rendering faithful; not_for[0] "a measure of Paula's fluency that any other teller backs" tested: I searched the registered prefaces (npnf206 46194-48700) for Paula and Hebrew; the prefaces address Paula and Eustochium but none speaks of their Hebrew; Palladius ch. 41 has no Hebrew. True. not_for[1] true (22019-22023 name Paula and Eustochium only). No finding.
- recourse-to-marcella: text matches 26177-26179 (Ep. 127 sec. 7); lens note fits 26186-26188 ("many of whom (including sometimes priests) questioned her"); not_for[1] fits 26182-26185 ("as from me or some one else"); not_for[2] limit true on the fixer's search and mine (no other registered passage tells disputes brought to her). No finding.
- Bodies (not spoken, unchanged): partially-acquired-hebrew names a modern scholar ("the Williams analysis") and build talk; paula-hebrew-psalms carries "to this day" inside a quotation and build talk; recourse-to-marcella build talk. Not findings under this brief; noted for the lead.

## For the project lead

- Whether the month "August" should be restored on rome-resounded, and whether that record should cite Apology III.22 for it (finding 2).
- Locus for the rufinus lens note: its reasons stand at npnf203 45949-45958, outside the cited span, in the unregistered div vi.ix; Jerome's registered Apology II.2 (52782-52788) reports the same reasons as his opponent's claim.
- Possible widening: Tertullian, On the Veiling of Virgins XV (anf04 3586-3604), for any evil-eye gloss.
- `hal.quote.portus-strangers` `retrieve_when[0]` still says "pilgrims"; left by rule.
- `hal.quote.rufinus-writes-because-rome-is-where-the-news-is` still rests wholly on the unregistered Apology to Anastasius (already waiting).
- The dates kept under the dates rule, listed above.

## For the build thread: same fault elsewhere

- `hal.source.palladius-paradise-syriac`, divergence_note lines 18-19: "Palladius wrote from an Origenist-adjacent milieu with reason to dislike Jerome, and the Syriac line had six more centuries to harden."
- `hal.source.palladius-lausiac`, body line 42: "Palladius writes from an Origenist-adjacent, Evagrian-influenced milieu".
- `hal.quote.hindered-by-jerome`, body line 66: "Origenist-adjacent milieu hostile to Jerome".

## What was searched

- `git diff 3a71d46a bbdb13a8` for the five changed records; `git diff --stat` for the three unchanged and for `hal.force.clerical-precarity` and `hal.contested.paula-jerome-relationship`.
- npnf101 lines 32438-32560 (Ep. 71), 33940-34005 (Ep. 75 secs. 21-22); grep "Oea", "among the Greeks", "gourd".
- Syriac Paradise lines 40-50, 100-110, 1225-1236; Clarke lines 430-440.
- npnf206 8586-8594, 8630-8642, 8690-8698 (Ep. 45); 17688-17720 (Ep. 77 sec. 10); 22010-22025 (Ep. 108 sec. 27); 26174-26190, 26240-26290 (Ep. 127 secs. 7, 9-10); prefaces 46194-48700 for Paula, Marcella and Hebrew.
- npnf203 45896-45962 (Rufinus to Anastasius and the editor's introduction); 52755-52800 (Jerome's Apology II.1-2); 55334-55345, 55382-55392, 55418-55434 (Apology III.20-22); div boundaries vi.x 46090, vi.xi 46229, vi.xii 50868, vi.xiii 56448; grep "Anastasius", "scorpion", "thirty years", "too weak".
- Evil-eye terms in npnf206, npnf203, npnf101 and Clarke.
- Source records: palladius-paradise-syriac, jerome-ep77, augustine-letters, jerome-ep45, rufinus-apology, jerome-apology-rufinus, jerome-ep127 (work and edition lines).
- Records: grep for "Origenist-adjacent", "six ... centuries", "August", "pilgrims" across `records/hal/`.
- Not run: the project's tests and the quote checkers (read-only review; `engine.m9.cli` not run). I did not check that the quote-locus checker accepts the two-range locus now on oea-tumult.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
