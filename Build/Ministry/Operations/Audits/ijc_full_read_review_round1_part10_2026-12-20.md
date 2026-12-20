# ijc full-read fix pass: independent review, round 1, part 10

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-ijc`, HEAD `2b2fa4e6`, base `09aa8fc1`. Set: 8 records changed, 0 records unchanged.

VERDICT: REVISE (3 blocking, 2 non-blocking; 0 dates to restore)

| Record | Changes (fixer's count) | Result |
|---|---|---|
| ijc.demo.woman-authority | 4 in exchange, plus divergence_note and 2 sources entries | Pass |
| ijc.limit.earlier-windows | 5 | Pass with non-blocking (finding 4) |
| ijc.limit.f5-ordinary-day | 6 | Pass with non-blocking (finding 5) |
| ijc.limit.inner-life | 4 | REVISE (finding 1) |
| ijc.limit.jesus-to-you | 4 | REVISE (finding 2) |
| ijc.limit.later-questions | 1 | Pass |
| ijc.limit.marriage-money | 2 | Pass |
| ijc.limit.reading-alone | 3 | REVISE (finding 3) |

## Findings

### 1. BLOCKING. ijc.limit.inner-life: new positive claim built on Confessions Book 8

Field: `statement`. New words: "Augustine, who was with us at Milan, tells of one such hour. His mind would not settle. He went off by himself under a fig tree, wept, and asked God why his old sins could not end that very hour. Two more things we can say." Also `use_note.means` ("beyond one hour of Augustine") and `why_sources_cannot_answer` ("The licensed exception is Augustine's own hour of weeping prayer in the Milan garden (Confessions VIII.12.28), told as an outside witness.").

Passage: `cic/texts/npnf101_augustine-confessions-letters.xml` lines 13083-13102 (Confessions VIII.12.28): "I stole away from Alypius; for it suggested itself to me that solitude was fitter for the business of weeping" ... "I flung myself down, how, I know not, under a certain fig-tree" ... "Why is there not this hour an end to my uncleanness?" The lines exist and the paraphrase is faithful.

Why: tracker entry 61 and WORLD_ijc.md say no new claims are built on Book 8. Under the brief, an entry may cite Book 8 only to ground a corrected limit. The softening "they tell little of how any of them prayed alone" is right (Book 8 contradicts the old "do not tell us"), and it is true: Paulinus, Vita Ambrosii 38 (`cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 5118-5119, "His constancy in prayer also was great, day and night") tells only that Ambrose prayed, not how. The three Augustine sentences are a new positive claim and must go.

Minimal fix:
- `statement`: "... and they tell little of how any of them prayed alone. Two things we can say. When soldiers surrounded a basilica ..." (drop the three Augustine sentences; "Two more" back to "Two").
- `use_note.means`: "We say little of how our writers prayed alone, but we tell of songs in a siege and of pardon after a man repented."
- `why_sources_cannot_answer`: drop "The licensed exception is ... outside witness." Keep "nearly unrecorded" and "keeps few".
- The new `sources` entry may stay only as ground for the corrected limit. Trim its VIII.12.28 clause to say so, for example "VIII.12.28 (lines 13083-13102), grounds the limit only; IX.7.15 (lines 13764-13771), hymns and psalms sung in the besieged basilica".
- List VIII.12.28 for the project lead (below).

### 2. BLOCKING. ijc.limit.jesus-to-you: new positive claim built on Confessions Book 8

Field: `statement`. New words: "We can also tell you one private hour. At Milan, Augustine read in silence Paul's word to put on the Lord Jesus Christ, and the gloom of his doubt was gone." Also `use_note.means` ("and one private hour of Augustine") and `why_sources_cannot_answer` ("apart from Augustine's account of his turning at Milan (Confessions VIII.12.29), licensed here as an outside witness").

Passage: npnf101 lines 13132-13135 (VIII.12.29): "I grasped, opened, and in silence read that paragraph on which my eyes first fell ... but put ye on the Lord Jesus Christ ... all the gloom of doubt vanished away." Faithful, but Book 8.

Why: same bar as finding 1. The softened limit is right and true: the old "We have the church's public words about him, not its private ones" is contradicted by VIII.12.29, so "Most of what we can give you is the church's public words about him" stands. Removing "because we have no such pages" is right (gap voiced as absence).

Minimal fix:
- `statement`: drop the two Augustine sentences. Keep "Most of what we can give you is the church's public words about him. We can tell you what some of our own men went into exile rather than take back. We cannot show you one ordinary person's own answer."
- `use_note.means`: "Most of what we can give you is the church's public words on Jesus, not one plain believer's own answer."
- `why_sources_cannot_answer`: "apart from" clause may stay only as the reason the limit was softened; drop "licensed here as an outside witness".
- The new `sources` entry: keep only as ground for the limit, or remove; list VIII.12.29 for the project lead.

### 3. BLOCKING. ijc.limit.reading-alone: new positive claim built on Confessions Book 8

Field: `statement`. New words: "What we can give you is two moments when scripture met distress. At Milan, Augustine was torn and weeping. He picked up Paul's letters and read, in silence, the word to put on the Lord Jesus Christ, and the gloom of his doubt was gone. And during the siege ..." Also `use_note.means` ("we tell how Paul calmed Augustine") and `why_sources_cannot_answer` ("Two scenes show scripture meeting distress. Augustine's reading of Paul in the Milan garden ... is a reader's consolation").

Passage: npnf101 lines 13083-13135 (VIII.12.28-29), as in findings 1 and 2. Faithful, but Book 8.

Why: same bar. The change "We do not have" to "We cannot give you" is right and stays.

Minimal fix:
- `statement`: "We cannot give you an ordinary believer's own account of that struggle. What we can give you is a moment when scripture met fear directly. During the siege of our basilica, soldiers surrounded the building, and our people did not sit with it alone. ..." (the old words, which were true, with the corrected first sentence).
- `use_note.means`: "We cannot give a plain believer's own fight with the Bible; we tell how our people sang psalms in a siege."
- `why_sources_cannot_answer`: keep "barely holds" and "mainly"; drop the Augustine sentence; the siege sentence may read "One scene shows scripture meeting fear: the psalm-singing of the besieged basilica, an event, not a reader's reflection."
- The second `augustine-confessions` entry (VIII.12.28-29): remove, or fold into the first entry's locus as ground for the limit only. This also clears the duplicate entry.

### 4. NON-BLOCKING. ijc.limit.earlier-windows: second entry for the same source

Field: `sources`. The pass added a second `ijc.source.socrates-he` entry (locus "III.15 (npnf202 lines 11191-11220 ...); IV.18 (npnf202 lines 13198-13235 ...)") beside the existing one (locus "IV.29"). Both carry `license: public-domain`, the value every ijc socrates-he entry carries. Content is right: Socrates III.15, lines 11190-11217, "Martyrs at Merum in Phrygia, under Julian ... After subjecting them to all possible tortures he at last laid them on gridirons"; IV.18, lines 13195-13237, the people of Edessa "all crowded to the church" and the woman: "therefore I hasten that I may be found there." The brief lists a duplicate entry as a finding. Fix: merge the two loci into the one socrates-he entry ("IV.29; III.15 (lines ...); IV.18 (lines ...)"). The same pattern was added in ijc.limit.reading-alone (cleared by finding 3).

### 5. NON-BLOCKING. ijc.limit.f5-ordinary-day: "the emperor Theodosius" can be heard as the wrong man

Field: `statement`. New words: "One of them, Galla Placidia, speaks in a letter of her own to the emperor Theodosius." Passage: `cic/texts/npnf212_leo-great-gregory-great.xml` lines 7203-7212 (Ep. LVI): "To the Lord Theodosius, Conqueror and Emperor, her ever august son, Galla Placidia". Supported. Ep. LVI sits in the Chalcedon-era correspondence the leo-letters source record licenses. But elsewhere in this world "Theodosius" is the emperor of the massacre and the penance, and a hearer will take him so. Fix: "speaks in a letter of her own to the emperor Theodosius in the East, the younger one."

### Checked and found sound

- ijc.demo.woman-authority. "it is Augustine and our histories that name her as the one behind it": Confessions IX.7.15, npnf101 lines 13751-13764, "Justina, the mother of the boy-Emperor Valentinian, persecuted ... Thy servant Ambrose"; Sozomen VII.13, npnf202 lines 41170-41176, "Justina, the mother of the emperor, having espoused the Arian heresy, persecuted Ambrose". IX.7 is inside the source record's scope. The old "our own chronology" voiced an editor's table as the community's own; the change is right. "all we have of her part in it comes from men who took the bishop's side": true of Ambrose, Augustine, Sozomen, Theodoret V.13 and Paulinus. "We cannot give you her side of it in her own words": Leo Ep. LXXVII, npnf212 lines 7908-7919, "From Pulcheria Augusta to Leo", printed only as the editor's summary "(In which she expresses her assurance ...)". The old "nothing beyond it in her own words" and "Neither left us her own voice" were false limits; right to change. "neither woman held a church office": true of Justina and Pulcheria; the old "no woman held a church office in any account of ours" is contradicted by Chalcedon Canon XV (npnf214, deaconesses). New sources entries carry `license: public-domain`, the value the other ijc entries for those sources carry. Matches ijc.dw.women-authority-cost as it now stands.
- ijc.limit.earlier-windows. New statement sentences supported by Socrates III.15 and IV.18 (above). "grow out of" for "belong to" is right. The horizon sentence is kept. `means` and `not_for` corrected; status provisional.
- ijc.limit.f5-ordinary-day. "Most of our writing comes from courts and bishops": fair. "but we cannot tell them to you" replaces a gap voiced as absence; right. `why_sources_cannot_answer` corrected to admit Ep. LVI. Consistent with ijc.demo.woman-authority: there "either woman" is Justina and Pulcheria, whose own words the voice cannot give; here Galla Placidia speaks.
- ijc.limit.later-questions. "Our teachers did not set faith and works against each other as two sides of a dispute": the old "That is not how our teachers put the question" is contradicted by Chrysostom Homily V, `cic/texts/npnf111_chrysostom-homilies-acts-romans.xml` lines 40366-40368, "shows that it is not right to trust in faith only. For it is deeds also into which that tribunal will enquire." The new sentence keeps a negative already in the old text and adds nothing. Homily V is inside the source record's scope.
- ijc.limit.marriage-money. "Our bishop Leo also preached that the rich must use their wealth for the poor, each giving by his own means": Leo Sermon X ("On the Collections, V"), npnf212 lines 13736-13739, "requiring an account of those things which He has not so much put in our possession as committed to our stewardship"; lines 13754-13757, "if no poor folks are helped by their goods ... Rich men of this kind are needier than all the needy"; lines 13851-13852, "that every one according to his ability may join in this most sacred offering." Sermons IX-X are inside the leo-sermons scope. The old "Our preachers ... demanded a fair share of that wealth" tied the giving to the empire's wealth, which the passage does not; the narrowing is right and not an over-shrink. "We did not write those pages" was a gap voiced as absence; right to remove.
- Front matter, all 8: no confidence mark raised; `use_note.status` provisional in all seven limits (the demonstration record has no use_note, as other ijc demonstrations); bodies empty; `means` one sentence each; `not_for` at most two lines. No record-talk word, "modern", scholar's name or year after 452 in any changed spoken field. No quoted span of 8+ words added. No auxentius-letter-ulfila entry added. No telling in this set.

## Dates to restore

None. No AD year or span was removed or changed in this set. `use_note.years` {from: 312, to: 451} and "predates 312" stand as before.

## Rulings on the fixers' unsettled items

- woman-authority: first `sources` entry names a record, not a source record. Policy; for the project lead.
- woman-authority: same false limits in ijc.dw.women-authority-cost. At HEAD that record's text now reads "we cannot give you her own words" and "We cannot give you either one's own voice": fixed. Its locus still reads "the volume's chronology for 386, entry on Justina" (for the build thread).
- woman-authority: Galla Placidia's Ep. LVI not added. Supported omission; the question names two women.
- earlier-windows: Sozomen II.9-14 (Persian martyrs) not added. Fair; the statement claims no full list.
- f5-ordinary-day: Confessions IX.8-13 (Monica's household and death) outside scope. "we cannot tell them to you" is fair. Widening is for the project lead.
- f5-ordinary-day: "has no counterpart here" in `why_sources_cannot_answer`. Not spoken; fair (Concerning Widows is a treatise, not a household manual).
- inner-life: Paulinus 38 and 47 not added. "they tell little of how any of them prayed alone" is fair: line 5118 says only "His constancy in prayer also was great, day and night", and in 47 (lines 5672-5675) he prays "together with" Bassianus, not alone.
- jesus-to-you: quoted canon wording in `why_sources_cannot_answer`. Not spoken; leave; for the project lead if that field is ever voiced.
- jesus-to-you: Paulinus 47, Ambrose "saw the Lord Jesus advance to him and smiling upon him" (line 5675). Fair as possible nearest material. "We cannot show you one ordinary person's own answer" stays supported, since Ambrose is no ordinary believer.
- later-questions: Chrysostom Homily VII ("without needing works, but looking for faith only", npnf111 lines 41967-41968) and Theodoret's letter to Dioscorus ("Through faith alone I look for finding some mercy", npnf203 line 31686) lie outside their source records' scopes. Neither sets faith against works as a party dispute, so the spoken sentence is fair. If either license widens, the limit should say our preachers spoke of faith only in Paul's sense.
- marriage-money: Confessions IX.9 (Monica's married life) outside scope. "we still cannot tell you" is fair. Widening is for the project lead.
- reading-alone: Confessions IX.5 (Isaiah not understood) outside scope. "We cannot give you" is fair and not a false limit.

## Second read of unchanged records

The unchanged list for part 10 is empty. No second read was possible.

## For the project lead

- Possible widening of `ijc.source.augustine-confessions` to use Book 8 for new claims: VIII.12.28 (npnf101 lines 13083-13102, the garden and the fig tree) and VIII.12.29 (lines 13110-13135, the reading of Romans 13 and the gloom of doubt gone). Three limit records (inner-life, jesus-to-you, reading-alone) would draw on it.
- Possible widening for Confessions IX.5, IX.8-13 and IX.9 (household, death, marriage, a reader's confusion); for Chrysostom Homily VII on Romans; for Theodoret's letters in npnf203.
- A demonstration record whose first `sources` entry is another record (ijc.demo.woman-authority).
- Whether two `sources` entries for one source with different loci are allowed (findings 4 and the reading-alone pattern).

## For the build thread: same fault elsewhere

- ijc.dw.women-authority-cost, `sources` locus "Ep. XX.6-7; the volume's chronology for 386, entry on Justina": the editor's table still named as a source (from the woman-authority notes).
- Duplicate `source_id` entries also at HEAD in ijc.quote.he-held-aloof-for-a-short-time, ijc.quote.hymns-and-psalms-should-be-sung, ijc.quote.sin-is-not-done-away-but-by-tears, ijc.quote.the-reading-of-all-the-documents, ijc.quote.the-rudiments-of-the-creed (not in my set; not checked whether this pass added them).

## What was searched

- `git diff 09aa8fc1 2b2fa4e6` for all 8 records; each record read whole at HEAD; the 8 notes files.
- Passages opened and read: npnf101 lines 13740-13775 and 13080-13137; npnf202 lines 11188-11222, 13195-13237, 41165-41197; npnf212 lines 7180-7245, 7900-7922, 13700-13762, 13840-13854; npnf111 lines 40350-40372, 41958-41969; npnf203 lines 31683-31688; Paulinus lines 5114-5123 and 5670-5678.
- `grep -n "Pulcheria"` in npnf212 (letters from her: only LXXVII, as a summary).
- Scope lines (`work:`) of all 30 ijc source records.
- License values: every ijc entry at base for augustine-confessions, sozomen-he and socrates-he carries `public-domain`.
- Duplicate `source_id` scan over records/ijc at base (none in my set) and at HEAD.
- `grep -rln "VIII\.12"` over records/ijc: only the three records in findings 1-3.
- Record-talk, "modern", "scholar" grep over the changed limit records: hits only in `why_sources_cannot_answer` (not spoken).

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
