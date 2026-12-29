# lpc full-read fix pass: independent review, round 1, part 1 (force records)

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-lpc`, HEAD `81991cc6e1acc831fda00c280ae6e1fece18f4af`, diffed against base `ff184f9a2bf3c43d60c46791778be095ee7ca48b`. Read-only review. Notes read from `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/lpc/<record-id>.md`.

VERDICT: REVISE. 3 blocking, 6 non-blocking. 10 dates to restore. Unchanged list for this part was empty, so no second read was owed.

## Records

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| lpc.force.augustine-engagement-cyprian-conciliar-acts | 9 changed, 2 held | Pass on content. Dates to restore (256 twice, 133 years). Notes misstate the dating basis (finding 6). |
| lpc.force.confessors-claim-to-grant-peace | 7 changed, 2 held | REVISE: finding 1 (blocking). Finding 5 (non-blocking). |
| lpc.force.congregational-acclamation-overriding-preference | 11 changed, 4 held | REVISE: finding 2 (blocking). Findings 4 and 7 (non-blocking). Dates to restore (391, two spans). |
| lpc.force.corpus-outliving-the-world | 3 changed, 2 held | Pass. |
| lpc.force.decian-persecution-libelli-system | 14 changed, 2 held | Pass with finding 8 (non-blocking). |
| lpc.force.donatist-schism | 9 changed, 2 held | Pass. One span listed under dates to restore. |
| lpc.force.illegal-to-established-shift | 6 changed, 1 held | Pass. Dates to restore (two spans). |
| lpc.force.inherited-latin-theological-vocabulary | 5 changed, 2 held | Pass with finding 9 (non-blocking). |
| lpc.force.manichaeism-and-pelagian-anthropology | 6 changed, 2 held | REVISE: finding 3 (blocking). Date span to restore. |

Front matter, all nine: no confidence field changed (diff shows no change to `citation_specificity`, `formation_confidence`, `evidentiary_weight` or `status`). None of the nine has a `use_note` block, at base or at HEAD, so the `use_note` checks do not apply. Body is empty in all nine. No record-talk words in name, description or manifestations (searched for source, record, surviv, reach us, evidence, attested, documented, preserved; the one hit, "People who survived interrogation" in the confessors record, is unchanged and not about texts). Every added `source_id` resolves to a file under `records/lpc/source/`. No dashes as punctuation remain in changed text.

## Findings

### 1. BLOCKING. lpc.force.confessors-claim-to-grant-peace, description
Record words: "He let the dying who held a martyr's certificate be received in peace."
Source: `cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml`, Epistle XIV 3, lines 30223-30227: "if any who had received a certificate from the martyrs were departing from this life, having made confession, and received the imposition of hands on them for repentance, they should be remitted to the Lord with the peace promised them by the martyrs."
Why: the rewrite drops Cyprian's two conditions, confession and the laying on of hands for repentance. As voiced, the certificate plus dying is enough. That is the confessors' position, which this record exists to set against the bishop's regulated peace. The sentence misleads on the very point of the force.
Fix: "If one of them lay dying, held a martyr's certificate, had confessed, and had received the laying on of hands for repentance, Cyprian let him be received in peace."

### 2. BLOCKING. lpc.force.congregational-acclamation-overriding-preference, description
Record words: "The man chosen drew back. Cyprian gave place to men of older standing, and Augustine wept and at first refused the higher office."
Source: `cic/texts/possidius_vita-augustini_weiskotten1919.txt`. Ch. IV (presbyterate), lines 1816-1817: "they demanded it with great zeal and clamor, while he wept freely." Ch. VIII (episcopate), lines 2137-2139: "the presbyter refused to accept the episcopate contrary to the custom of the Church, since his bishop was still living."
Why: the sentence joins the weeping to "the higher office". Possidius puts the tears at the seizure for the presbyterate, and gives a different reason for the later refusal: church custom, because Valerius still lived. Read as written, Augustine wept over the episcopate out of reluctance. That misattributes the detail and drops the stated reason.
Fix: "Augustine wept when the people seized him to be a presbyter. Later he at first refused to be made bishop, because his own bishop still lived."

### 3. BLOCKING. lpc.force.manichaeism-and-pelagian-anthropology, description (record line 63)
Record words: "This force drew out the world's fullest written teaching on grace and human incapacity."
Why: the fixer removed "our single densest body of text" as a ranking, then added a new ranking, "fullest". No passage the notes give ranks this body of teaching against the rest of the world's writing. Possidius XVIII (lines 2999-3006) says only that "he labored for almost ten years, writing and publishing many books". The brief bars a rewrite that adds a ranking.
Fix: "This force drew out much of the world's written teaching on grace and human incapacity."

### 4. NON-BLOCKING. lpc.force.congregational-acclamation-overriding-preference, description
Record words: "Cyprian was a man of the liberal arts and of rich eloquence who became a Christian."
Source: `anf05_hippolytus-cyprian-caius-novatian.xml`, Pontius 2, line 27706: "liberal arts may have imbued his mind". Line 27669: "the profuse fertility of his eloquence".
Why: Pontius hedges the liberal arts with "may have" and passes over Cyprian's life before conversion. The rewrite states it flatly.
Fix: "Cyprian was a man of rich eloquence who became a Christian. Pontius says the liberal arts may have shaped his mind before that."

### 5. NON-BLOCKING. lpc.force.confessors-claim-to-grant-peace, description; consistency with lpc.force.decian-persecution-libelli-system
Change: "The Decian edict made confessors a large class with a claim." became "The persecution made many confessors, and each could press this claim." The notes give the reason as RESTS ON EDITOR: Decius is named only in the ANF editor's notes.
Source: `cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml`, City of God XVIII.52, lines 37345-37348: "They reckon as the first that made by Nero ... the seventh by Decius, the eighth by Valerian". lpc.source.augustine-city-of-god exists in this world.
Why: a vendored text in this world names a persecution by Decius, so the stated reason is wrong. The new sentence is still true, so nothing in the record misleads. But the pass is now inconsistent: the Decian record still voices "The Decian persecution worked through certificates", while this record removed "Decian" on a ground that would apply to both.
Fix (optional): restore "Decian": "The Decian persecution made many confessors, and each could press this claim." Correct the reason in the notes.

### 6. NON-BLOCKING. lpc.force.augustine-engagement-cyprian-conciliar-acts, notes (dating basis)
Notes say the council's year "appears only in the ANF editor's proem, which says 'a.d. 258' (line 56838), not 256."
Source: `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`, line 11253, the NPNF editor's endnote at On Baptism II.2, inside the range the fixer cites (11243-11303): "The Council of Carthage, A.D. 256, in which eighty-seven African bishops declared in favor of rebaptizing heretics."
Why: two vendored editors' notes disagree, 256 (NPNF) and 258 (ANF proem). Neither is a primary text. So the removal of "256" rests only on editors' dating. It falls under the dates rule, not under "contradicted". See Dates to restore.
Fix: correct the notes. Restore per the dates rule.

### 7. NON-BLOCKING. lpc.force.congregational-acclamation-overriding-preference, description (held claim)
Removed: "as he later told our people himself" and "from Augustine's own sermons and letters". Notes say "no vendored sermon located".
Source: `cic/texts/augustine_sermones-341-396-et-appendix-lat_migne-pl39.txt`, Sermo 355, lines 5548-5552: "Veni ad istam civitatem propter videndum amicum ... Apprehensus, presbyter factus sum, et per hunc gradum perveni ad episcopatum."
Why: Augustine did tell his people of his seizure in a vendored sermon. I found no lpc source record for this file (searched `records/lpc/source` for "341-396", "pl39" and "355"), so this is not an over-removal under the brief's test. The kept wording, "as he later told us himself", is still true. The notes' "no vendored sermon" is wrong.
Fix: none needed in the record. The project lead may add a source record for Sermo 355. Then "as he later told his people in a sermon" could be restored.

### 8. NON-BLOCKING. lpc.force.decian-persecution-libelli-system, description (record line 59)
Record words: "The demand reached into each household."
Source: Epistle LI 13, `anf05_hippolytus-cyprian-caius-novatian.xml` lines 33683-33686: one man "has protected his wife and his children, and his whole family, by himself undergoing the danger"; another "has compelled his inmates or friends to the crime".
Why: the passage shows the demand reaching households. "Each" adds a small universal it does not give.
Fix: "The demand reached into households."

### 9. NON-BLOCKING. lpc.force.inherited-latin-theological-vocabulary, description
Record words: "Before our years begin, North African Latin Christianity already had its own writers."
Sources given: Optatus I.9 (`cic/texts/optatus_against-the-donatists.txt` line 139) names "Tertullian of Carthage" among other champions: "Victorinus of Pettau ... Zephyrinus of Rome". Reply to Faustus XIII.4 (`npnf104...xml` line 5571) names Tertullian and Cyprian.
Why: the only earlier African writer the given passages name is Tertullian. The plural rests on him alone.
Fix: "Before our years begin, North African Latin Christianity already had a writer of its own in Tertullian of Carthage."

## Dates to restore

These were removed or changed only because an editor's dating or standard chronology gives them. Per the dates rule they stay as before until the project lead rules. None is counted as blocking.

1. lpc.force.augustine-engagement-cyprian-conciliar-acts, description: "the ruling on rebaptism made by Cyprian's council of 256". Note for the lead: the vendored editors disagree. The NPNF note at line 11253 gives 256; the ANF proem at line 56838 gives 258. Other lpc records (for example lpc.gravity.conciliar-authority-theory and lpc.gravity.collegial-communion-preserved) still voice "Council of 256".
2. Same record, manifestations: "Augustine reading the rebaptism ruling of Cyprian's council of 256".
3. Same record, description: "across the 133 years between the two bishops". The sentence that held it, "No other force carries as much of our formation across the 133 years", was rightly removed as a ranking. Restore the span only, for example "It tests, across the 133 years between the two bishops, whether communion can hold".
4. lpc.force.congregational-acclamation-overriding-preference, description: "Roughly two or three years later, the people of Carthage chose him" (span; Pontius gives only "while still a neophyte").
5. Same record, description: "In 391 Augustine was seized at Hippo".
6. Same record, description: "A few years later he was made bishop beside Valerius".
7. lpc.force.donatist-schism, description: "for most of the century between the two phases" (span). The rest of that sentence, "dominant across large parts of North African Christian life", is fairly replaced by Possidius VII.
8. lpc.force.illegal-to-established-shift, description: "and a century and a third later, the emperors could be asked, and eventually were" (span only; the sentence's "Cyprian never asked the magistrate for anything" was rightly held).
9. Same record, manifestations: "a century and a half afterward". Note for the lead: items 8 and 9 disagreed with each other before this pass.
10. lpc.force.manichaeism-and-pelagian-anthropology, description: "The controversy over it ran through the 410s and 420s".

## Rulings on the fixers' unsettled items

1. lpc.force.decian-persecution-libelli-system, name field "The Decian Persecution and the *libelli* System (250)". "Decian": supported. City of God XVIII.52 (`npnf102...xml` lines 37345-37348) names a persecution "by Decius", as others reckoned it. "(250)": a year from editors only. It falls under the dates rule and stays as it is. For the project lead.
2. lpc.force.augustine-engagement-cyprian-conciliar-acts, relation to lpc.force.transmission-asymmetric-span-133-year-silence and Optatus. Not a spoken sentence of this record. For the project lead.
3. Same record, etic register speaking in "we". Policy. For the project lead.
4. lpc.force.illegal-to-established-shift, sources now carry three entries where the old body called the list "deliberately empty". Policy. For the project lead. The three loci check out: Epistle LXXXI lines 41167-41169; Possidius XII lines 2464-2496; Letter XCIII 17 lines 38244-38256.
5. lpc.force.inherited-latin-theological-vocabulary, divergence_note says no Tertullian source record exists, but lpc.source.tertullian-de-pudicitia now exists. Not spoken. The note is stale. For the project lead.

## Second read of unchanged records

The unchanged list for this part (`lpc_R1_unchanged.txt`) is empty. No unchanged records were read.

## For the project lead

- The dates rule decision, with the two vendored editors disagreeing on the year of Cyprian's rebaptism council (256 at NPNF IV line 11253; 258 at ANF V line 56838).
- Whether the etic force records should keep speaking in "we".
- Whether a source record should be made for Augustine's Sermo 355 (PL 39 file), which tells his seizure at Hippo in his own words.
- The five unsettled items above that I ruled policy.

## What was searched

- `git diff` base..HEAD for each of the nine records. The full working-tree text of each record, and each notes file.
- Every locus the notes cite for a changed or added sentence, read at the given lines in `anf05_hippolytus-cyprian-caius-novatian.xml` (Epistles XIV, XXXIX, LI, LXXXI; Pontius 1-5; On the Lapsed 4, 8, 27; Seventh Council of Carthage), `npnf104_augustine-anti-manichaean-anti-donatist.xml` (On Baptism I.1, II.1-3, Book VI and VII headings; Correction of the Donatists 8-13; Reply to Faustus XIII.4), `npnf105_augustine-anti-pelagian-writings.xml` (Against Two Letters of the Pelagians IV.21; On the Gift of Perseverance 53), `npnf101_augustine-confessions-letters.xml` (Letters XXI and XCIII 17), `possidius_vita-augustini_weiskotten1919.txt` (ch. IV, VII, VIII, IX, XII, XVIII, XXXI), `augustine_retractationes-lat_knoll-csel36.txt` (Prologus; closing note to Book II), `anf04_tertullian4-minucius-felix-commodian-origen1-2.xml` (On Modesty XXII), `optatus_against-the-donatists.txt` (I.9).
- "Decius" and "Decian" in `anf05` and `npnf102`. "256" and "258" in the lpc records and in `npnf104`. "proconsul" and "magistrate" across the Cyprian section of `anf05` (lines 27500-57000), to test the held limit that Cyprian never asked the magistrate for anything; no request by Cyprian found, so holding it was sound.
- "Apprehensus" in `augustine_sermones-341-396-et-appendix-lat_migne-pl39.txt`; "341-396", "pl39" and "355" in `records/lpc/source`.
- Record-talk words in the spoken fields of all nine records. Existence of every `source_id` in `records/lpc/source`.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 6e31db8d), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Each year or span under "Dates to restore" was put back as it stood before the pass; whether such dates may be voiced is the project lead's open question and is carried in the world's Open Gaps entry OG-181. Each record's notes file in `records_full_read_2026-12-20/lpc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in OG-181. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
