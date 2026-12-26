# ijc full-read fix pass: independent review, round 1, part 11

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-ijc`, diff `09aa8fc1..2b2fa4e6`.
Set: 8 records changed in this pass, 0 records read and left unchanged.

VERDICT: REVISE. 7 blocking findings, 2 non-blocking findings, 0 dates to restore.

| Record | Sentences changed (fixer's count) | Result |
|---|---|---|
| ijc.contested.bishop-of-those-outside | 4 | Pass. Every change checked against Vita IV.24. |
| ijc.contested.canon-28-meaning | 1 | Pass. |
| ijc.contested.constantine-conversion | 3 | Pass with one non-blocking finding (N1). |
| ijc.contested.damasine-decretals | 3 | Revise (B1). |
| ijc.contested.homoian-content | 1 changed, 1 held | Revise (B2: a false limit the fixer read and left). |
| ijc.contested.office-holder-scope | 3 | Revise (B3), one non-blocking (N2). |
| ijc.contested.primacy-reception | 2 | Pass. |
| ijc.core.imperial-juridical | 6 | Revise (B4, B5, B6, B7). |

Front matter, all eight: no confidence mark was raised. Every body is empty. No `license:` line moved, and no entry is duplicated or missing `source_id` or `locus`. Every new entry's license matches what other ijc entries for that source carry: ambrose-epistles public-domain (19 entries), ambrose-sermo-contra-auxentium public-domain (8), paulinus-vita-ambrosii referenced-only (6, all alike), chalcedon-acts public-domain (25), augustine-confessions public-domain. For a contested_claim, `engine/m1/spoken_fields.py` (line 149) lists only `claim` as spoken. The two records whose `claim` or `use_note.means` changed (bishop-of-those-outside, office-holder-scope) moved to `provisional`. The others kept `reviewed` with `claim` untouched. That is consistent. No contested `claim` holds "modern", a modern scholar's name, or a year after 452. No new quoted span of 8 or more words was added. The one changed long span (bishop-of-those-outside `claim`, 11 words) now matches the edition exactly.

## Findings

### B1. ijc.contested.damasine-decretals: new `sources` entry outside its source record's scope, and an added link. BLOCKING

- Field `sources[2]` (new): `ijc.source.chalcedon-acts`, locus "Percival's introduction to the councils (npnf214 lines 890-905, forgeries such as the false decretals made to advance papal claims) and his note on the canonical collections (lines 2218-2232)".
- Field `held_against[1]` (new words): "The transmission channel (later compilers of canon collections) is itself an interested party - Percival, the councils' own editor, names the false decretals as forgeries made to advance papal claims".
- Scope: `records/ijc/source/ijc.source.chalcedon-acts.md` line 17, work: "The Definition of Faith, the Canons (esp. Canon 28), and Percival's extracts from the Acts of the Fourth Ecumenical Council". Its body places the council at "file line 18936" on. Lines 890-905 belong to Percival's general preface on the papal claims at all seven councils. Lines 2218-2232 belong to his survey of the canonical collections. Neither is Chalcedon material.
- The link: npnf214 lines 897-899 say only "Forgeries, as the false decretals, to advance papal claims we are unfortunately familiar with". Lines 2219-2225 say the collection "bearing the name of Isidore Mercator, and containing the 'false decretals'" was "made somewhere about the year 850, and possibly at Mayence". Neither passage names Damasus or says that the decretals under his name are among the false decretals. Line 2216 lists, in the earlier collection, "the Papal Decretals from Siricius to Anastasius II", which also does not name Damasus. So the new clause ties the record's subject to the Pseudo-Isidorian forgeries on no vendored passage.
- Fix: take out `sources[2]`. Make `held_against[1]` read: "The transmission channel (later compilers of canon collections) is itself an interested party." List npnf214 lines 890-905 and 2218-2232 for the project lead as a possible widening of `ijc.source.chalcedon-acts` (or a new source record for Percival's apparatus).
- The rest of the record is sound. Theodoret V.10, npnf203 line 16082: "Inasmuch as your love renders to the apostolic see the reverence which". De Viris 103, npnf203 lines 41380-41382: "had a fine talent for making verses and published many brief works in heroic metre". The held "epigraphic program ... physical" and "who worked in his chancery" were rightly removed. No vendored text with a source record carries either.

### B2. ijc.contested.homoian-content: a false limit left in place. BLOCKING

- Field `held_against[1]` (unchanged): "The one substantial piece of Homoian self-testimony (Auxentius on Ulfila) survives as partly-erased marginal material in a single manuscript".
- Passages: Socrates II.37, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 8549-8565 and on, gives the creed of Ariminum in full ("We believe in one only and true God ... like to the Father who begat him, according to the Scriptures"). Socrates II.41, lines 9537-9575, gives the Acacian creed confirmed at Constantinople in full ("we affirm that the Son is like the Father, in such a manner as the sacred Scriptures declare and teach"). Hilary, De Synodis 11 (npnf209 lines 7933-7990, the record's own new locus), gives the Sirmium formula in full. These are the Homoian establishment's own creeds in their own words, though handed on by opponents. The record's own `concedes` says "the formulae's texts survive verbatim in Hilary". So the letter on Ulfila is not "the one substantial piece". `ijc.source.socrates-he` covers 305-439, with no narrower scope.
- Fix: "The one substantial piece of Homoian self-testimony outside the creeds (Auxentius on Ulfila) survives as partly-erased marginal material in a single manuscript". The creeds themselves come to us through Hilary and Socrates.

### B3. ijc.contested.office-holder-scope: `concedes` still says "silence". BLOCKING (false limit, and the record now says otherwise)

- Field `concedes` (unchanged): "the record's silence about their interior lives is a fact about transmission, not about them."
- Passage, inside the licensed Book 9 ch. 7: `cic/texts/npnf101_augustine-confessions-letters.xml` lines 13765-13772: "The pious people kept guard in the church, prepared to die with their bishop ... There my mother, Thy handmaid, bearing a chief part of those cares and watchings, lived in prayer ... hymns and psalms should be sung, lest the people should pine away in the tediousness of sorrow". The fixer's own new `use_note.means` now reads "we wrote little of their own lives", and the new `held_against[1]` names three tellings of the people at Milan.
- Fix: "the record's near-silence about their interior lives is a fact about transmission, not about them."

### B4. ijc.core.imperial-juridical: new Confessions entry cites books outside the license. BLOCKING

- Field `sources[4]` (new): `ijc.source.augustine-confessions`, locus "Confessions IX.6-7 (his baptism and tears at the hymns; the Milan standoff; npnf101 lines 13728-13808); IX.9, IX.11 (npnf101 lines 13962-14231)".
- Scope: `records/ijc/source/ijc.source.augustine-confessions.md` line 17: "Confessions, Book 9 ch. 7 and Book 8 ONLY". Line 32: "licensed for two passages only". IX.6, IX.9 and IX.11 are outside it.
- The fixer used IX.6 (lines 13728-13735) to soften `thin_topics[3].note` from "not what we wrote down" to "seldom what we wrote down". Under rule (a) the softening is right. The new limit is true, and IX.7 itself (lines 13770-13772, the hymns sung "lest the people should pine away in the tediousness of sorrow") also tells worship. But the entry may not cite IX.6, IX.9 or IX.11.
- Fix: cut the locus to "Confessions IX.7 (the Milan standoff; hymns and psalms sung lest the people pine away; npnf101 lines 13764-13775)". List IX.6, IX.9 and IX.11 (npnf101 lines 13728-13735, 13962-14231) for the project lead as a possible widening.

### B5. ijc.core.imperial-juridical `cautions` item 6: "Most come from the Confessions". BLOCKING (rests on unlicensed passages, and is false as licensed)

- Old: "One is what he saw in Ambrose's Milan, told in the Confessions. The others are short passages from the City of God and from his letter on the correction of the Donatists." New: "Most come from the Confessions, among them what he saw in Ambrose's Milan."
- The fixer's note says the new count stands on other records in this same pass that now cite Confessions I.11, IX.6, IX.9 and IX.11. All of those lie outside the license. As licensed, the world draws on Confessions IX.7 (Book 8 is mapped, and entry 61 says no record yet draws on it), City of God V.24-26 and XIX.17 (`ijc.source.augustine-city-of-god` line 17), and Letter 185. That is one Confessions passage against three others, so "Most" is false. The old wording was true and was no false limit.
- Fix: restore the old words: "One is what he saw in Ambrose's Milan, told in the Confessions. The others are short passages from the City of God and from his letter on the correction of the Donatists."

### B6. ijc.core.imperial-juridical `cautions` item 5: the Damasine doubt in the voice's diet. BLOCKING (breaks a world decision)

- Field `cautions` (unchanged): "5) CONTESTED DATING AND ATTRIBUTION are carried openly. ... They are the authenticity of much Damasine decretal material."
- `engine/m1/spoken_fields.py` lines 98-102 list `cautions` as a "voice-diet" field. The world file says: "The doubt over the rulings that go under Damasus's name is a modern scholars' doubt: it is NOT voiced; `ijc.contested.damasine-decretals` carries it." The fixer saw this and sent it to the project lead without changing it. A record that breaks a ruled decision is a finding.
- Fix: drop that sentence. Item 5 then names two contested matters: "They are the two divergent conversion accounts (Eusebius vs. Lactantius). They are also what Constantine meant by calling himself a bishop of those outside."

### B7. ijc.core.imperial-juridical `thin_topics[0].note`: "structurally absent". BLOCKING (false limit, and it conflicts with office-holder-scope)

- Field (unchanged): "ordinary believers' lived experience is structurally absent from what our office-holders wrote".
- Passages: Confessions IX.7 (npnf101 lines 13765-13772, above). Ambrose Ep. XX.3-5 (`cic/texts/npnf210_ambrose-select-works-letters.xml` lines 41475-41500): "the people clamoured against it ... a certain Castulus ... had been seized by the people". Both are written by office-holders, and both tell the people's own conduct and grief. In the same pass the fixer of `ijc.contested.office-holder-scope` changed "we wrote nothing of their lives" to "we wrote little of their own lives". So the world now says this two ways. The fixer marked this note "fair".
- Fix: "ordinary believers' lived experience is seldom told in what our office-holders wrote, and then through the office-holders' eyes".

### N1. ijc.contested.constantine-conversion `held_against[1]`: what Lactantius 48 says. NON-BLOCKING

- New words: "the Milan decree that followed the victory, as Lactantius gives it, still speaks broadly of 'the supreme Divinity'".
- Passage: `cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` line 10680. Chapter 48 opens "Not many days after the victory, Licinius ...". That victory is Licinius's over Daia, not the Milvian Bridge, and Licinius promulgates the edict at Nicomedia. The interview at Milan did come after the Milvian Bridge (ch. 45, line 10639: "Constantine having settled all things at Rome, went to Milan"), and the edict speaks in both emperors' names (line 10684: "When we, Constantine and Licinius, emperors, had an interview at Milan"; "that thus the supreme Divinity, to whose worship we freely devote ourselves"). So the record's sentence is not false. But the fixer's note quotes "Not many days after the victory" as if it meant Constantine's victory, and the record does not say the edict is joint.
- Fix (optional): "the decree agreed at Milan in the names of Constantine and Licinius, as Lactantius gives it, still speaks broadly of 'the supreme Divinity'".
- The rest checks. Shields: line 10620, "he marked on their shields the letter Χ ... being the cipher of Christ". Standard: npnf201 lines 61316-61320, "the symbol of the Saviour's name, two letters". Baptism at the end: Vita IV.61-62, npnf201 from line 67742. Coinage was rightly removed. It stands only on the editor's note ("The various coins given by Venables", lines 61324-61325), which does not say whose coins they are.

### N2. ijc.contested.office-holder-scope `held_against[2]`: "a bishop tells it". NON-BLOCKING

- New words: "where it does show it, as in the Milan people's resistance of 386, a bishop tells it".
- The record's own `held_against[1]` names Paulinus as a teller. Paulinus was not a bishop. `cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 3610-3622 tell the soldiers who "did not at all prevent the Catholic people from entering the church" and "with the people likewise acclaimed the Catholic faith".
- Fix: "a bishop or a bishop's own circle tells it".
- The rest checks. Ep. XX.3-5, lines 41475-41500. Sermo contra Auxentium 24, lines 42450-42455: "thinking that the law can order a faith for man to hold". Confessions IX.7 lies within the license. Paulinus 13 is the section before "14. Per idem tempus" (line 3582), so the locus is right.

## Checked and sound (summary)

- bishop-of-those-outside: npnf201 lines 66730-66740. The quoted span "ordained by God to overlook whatever is external to the Church." matches. Endnote 3324 says "This saying of Constantine has occasioned a deal of exegesis and conjecture", so "much exegesis and conjecture" is fair and named as the edition's note. Eusebius heard it "in my hearing" when "entertaining a company of bishops". The gloss "he watched over his subjects with an episcopal care, and exhorted them as far as in him lay to follow a godly life" matches the new `concedes`. The removed "seed" clause was a development link with no passage, and removing it was right. The ranking "the world's most interested witness" was rightly replaced.
- canon-28-meaning: Leo Ep. CIV.3, npnf212 lines 9081-9087: "things secular stand on a different basis from things divine"; "Let him not disdain a city which is royal, though he cannot make it an Apostolic See". The unbroken continuity was rightly cut. npnf214 lines 14470-14484 (under the heading "Hefele.", line 14455) say "for many centuries Rome did not recognize this change" until 1215 and 1439. `divergence_partners` is not a spoken field.
- primacy-reception: npnf204 lines 23550-23551 ("the custom has been for word to be written first to us") and 23561-23562 (endnote: "the prerogative of the Roman see is limited, as Coustant observes, to the instance of Alexandria") match the quotes. Apol. c. Ar. 35 lies inside the Julius letter, which the source record licenses. "single most load-bearing" and "continuous" were rightly changed.
- homoian-content: removing the Hanson sentence was right. "Hanson" is in no vendored file. Cutting the universal "every ijc record ... carries that difference" was right.
- core `horizon` ("growing" cut), `formation_logic` ("through all" to "in"), `cautions` 3 (motive and comparison cut) and `thin_topics[1].note` ("never" to "seldom"): all sound. Leo's collection prints Ep. LVI in full, "From Galla Placidia Augusta to Theodosius Augustus" (npnf212 lines 7189-7199 on), and Ep. LVI is in the Chalcedon-era correspondence the Leo source record covers. `thinness` still says women's words are "thin to silent" and that "we know them only through others" (Justina, Pulcheria). That holds: Pulcheria's Ep. LXXVII is given only in the editor's summary.

## Dates to restore

None. No AD year or span was removed or changed in this set. Every year the fixers named was left as it was.

## Rulings on the fixers' unsettled items

- bishop-of-those-outside, years 312-340: dates; left as they were. Not a spoken sentence. No ruling needed.
- canon-28-meaning, years and "381's", "451's": dates; left. `divergence_partners` speaking of present-day traditions: a policy question, below. Not a spoken field.
- constantine-conversion, locus wording "decades later", "within a few years", years 312: dates; left.
- damasine-decretals `held_against[0]` ("judged of contested or doubtful authenticity in the modern scholarship"): fair in this record. The world's ruling makes this record the one place that carries the doubt, and `claim` is the only spoken field of a contested record. Rufinus on Jerome acting for Damasus: no source record, so it goes to the project lead below.
- homoian-content, the clauses resting only on `ijc.source.auxentius-letter-ulfila` (`held_against[1]`, the `concedes` clause on the fragment): unsupported by any vendored text, but allowed. This is an etic record citing the unvendored record under its old entry, by design, and neither field is spoken. The opening words of `held_against[1]` are contradicted, as B2 says. The Ambrose Sermo 22 passage (npnf210 lines 42414-42427, "He is called by one name in the parts of Scythia, he is called by another here") supports the double name only.
- office-holder-scope, the year "386" and years 312-451: dates; left. `use_note.means` at FK 13.2: one sentence, as required. Fair.
- core `cautions` 5 (Damasine doubt in the voice's diet): ruled a finding, B6.
- core `formation_logic` "Its typical products are canon, decretal, council act, and imperial edict": fair. Leo's letters give binding rulings in his own name. For example, Ep. IV ch. II, named in the Leo source record, forbids the ordaining of slaves.
- core, dates in `horizon`, `thinness`, `cautions` 7, `time_window`: left. No ruling needed.

## Second read of unchanged records

The list of unchanged records for this part is empty, so no second read was possible. Instead I read every unchanged sentence of the eight changed records against its sources. B2, B6 and B7 came from that read.

## For the project lead

- Possible widening of `ijc.source.augustine-confessions`: Confessions IX.6 (npnf101 lines 13728-13735), IX.9 (lines 13962-14009 and on) and IX.11 (to line 14231), now cited by the core record. B4 asks for them to be taken out until you rule.
- Possible widening of `ijc.source.chalcedon-acts`, or a new source record for Percival's own apparatus: npnf214 lines 890-905 (the preface on the papal claims and forgeries) and 2218-2232 (the false decretals of about 850).
- Rufinus, npnf203 from line 45583, on Jerome acting for Damasus: no source record in this world.
- `divergence_partners` in contested records name present-day traditions and modern scholars (canon-28-meaning, primacy-reception). These are not spoken fields. Whether they need a vendored anchor is a policy question.
- canon-28-meaning `held_against[3]` says "this build's own apparatus": build talk in an etic, non-spoken field. The fixer left it.

## For the build thread: same fault elsewhere

These records are outside this part. At HEAD their Confessions entries cite passages outside the "Book 9 ch. 7 and Book 8 ONLY" license, or cite Book 8 in a way that needs checking against entry 61. The core record's fixer named this set of loci.
- ijc.demo.ordinary-day: "Confessions IX.9, IX.11 (npnf101 lines 13962-14231)".
- ijc.demo.reading-confusion: "Confessions IX.6 (npnf101 lines 13728-13735)".
- ijc.dw.baptism-threshold: "Confessions I.11.18 ... IX.6.14".
- ijc.dw.marriage-ranked: "Confessions IX.9.19 (npnf101 lines 13969-14009)".
- ijc.dw.room-for-hesitation: "VI.4.6 (npnf101 lines 9077-9078) and VII.19.25 (npnf101 lines 11390-11392)".
- ijc.limit.inner-life, ijc.limit.jesus-to-you, ijc.limit.reading-alone: Book 8 (VIII.12.28-29). Allowed only if the entry grounds a corrected limit, not a new claim.

## What was searched

- Diffs `09aa8fc1..2b2fa4e6` for all eight records, each record read whole at the working tree, and each notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/ijc/`.
- Source passages read at the lines given: npnf201 (Vita IV.24 at 66720-66742, I.31 at 61290-61330, IV.61-62 from 67742); anf07 Lactantius chs. 44, 45, 48 (lines 10612-10625, 10639, 10672-10690); npnf212 Leo Ep. CIV.3 (9074-9092) and Ep. LV-LVI (7185-7250); npnf214 (885-906, 2212-2234, 14440-14486); npnf203 Theodoret II.17 (10190-10200), V.10 (16060-16082), De Viris 103 (41376-41386); npnf202 Socrates II.37 and II.41 (chapter heads at 8450 and 9484, creeds at 8549-8565 and 9537-9575); npnf101 Confessions IX.7 (13755-13785); npnf204 Apol. c. Ar. 35 (23545-23564); npnf210 Ep. XX.3-5 (41466-41500) and Sermo 24 (42450-42468); the Paulinus file (3575-3628).
- Scope lines of all 30 source records (`grep -n "^work:\|ONLY\|only" records/ijc/source/*.md`), and the full chalcedon-acts source record.
- License values of every ijc entry for the sources newly cited. Every augustine-confessions locus in `records/ijc`.
- `engine/m1/spoken_fields.py` for which fields are spoken (contested_claim: `claim`; world_core: horizon, formation_logic, thinness, cautions).
- The eight records for "hunt", "inscription", "epigra", "settled", "Julian", "never", "only", "survive", "preserv", "modern" and "scholar".
- Not done: Socrates II.37 and II.41 were read only at the creed lines, and the Paulinus Latin apparatus was not read.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
