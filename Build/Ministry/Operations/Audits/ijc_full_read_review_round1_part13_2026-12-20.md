# ijc full-read fix pass: independent review, round 1, part 13

Reviewer: independent Opus review, round 1

Date: 2026-12-20. Repo `/home/claude/cic-project`, diff `09aa8fc1..2b2fa4e6`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking; 0 dates to restore; 2 rulings)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| ijc.quote.compelled-to-come-in | 2 in `modern_lens_note` (one clause held); body emptied | Pass |
| ijc.quote.constantine-bishop-outside | 1 sentence rewritten into 3 in `modern_lens_note`; body emptied | Pass |
| ijc.quote.happy-christian-emperors | 3 in `modern_lens_note`; body emptied | Pass, 1 non-blocking |

In all three: `text`, `speaker_or_author`, `license` untouched; no confidence mark changed; `use_note.status` moved from reviewed to provisional; body empty; `use_note.means` one sentence; `not_for` two lines each; `sources` entries unchanged (no new entry or locus, no license line moved). No record-talk words, no archivist wording, no dashes as punctuation in the new sentences. None of the three is a recorded telling.

## Findings

1. NON-BLOCKING. ijc.quote.happy-christian-emperors, `modern_lens_note`. New words: "His point is that some pagan rulers got these same gifts of long rule and victory." The passage (cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml, City of God V.24, lines 11060-11070) does say "These and other gifts or comforts of this sorrowful life even certain worshippers of demons have merited to receive", so the fact is supported. But "His point is" names the pagans' gifts as the whole point, when the chapter's point is the next step: "For neither do we say that certain Christian emperors were therefore happy because they ruled a long time ... But we say that they are happy if they rule justly" (lines 11060-11076). Nothing here is untrue, and `use_note.means` carries the full point, so this is non-blocking. Minimal fix: "He grants that some pagan rulers got these same gifts of long rule and victory. So such gifts are not what makes an emperor happy."

2. NON-BLOCKING (second read, unchanged record). ijc.quote.augustine-vigil-hymns, `modern_lens_note`: "'Thy'/'Thy handmaid'/'Thy servant' are the translation's own devotional register for direct address to God ... - an artifact of the English rendering, not this world's own chancery idiom." The archaic "Thy" is the translation's. But the address to God and the words "servant" and "handmaid" are part of what Augustine says: the record's own `modern_rendering` keeps "your servant" and "your handmaid", and the passage (cic/texts/npnf101_augustine-confessions-letters.xml, IX.7, lines 13765-13767) reads "prepared to die with their bishop, Thy servant. There my mother, Thy handmaid". Calling "Thy servant" as a whole "an artifact of the English rendering" claims more than any vendored text shows. Minimal fix: "'Thy' is the old English form of 'your', used here because the passage is a prayer to God. Calling Ambrose God's servant and Monica God's handmaid is how Augustine speaks to God. It is not a court title of this world."

No blocking findings. The two removals in the changed records were warranted:
- compelled-to-come-in, held clause "the verse's whole later career in the West begins here": no vendored text in this world speaks of the verse's later use. I repeated the fixer's search ("compel them to come in", "Luke xiv. 23") over the files the ijc source records name; hits are only Augustine's own uses (npnf104 treatise, npnf101 Letters XCIII, CLXXIII, CCVIII) and the editor's Prolegomena. Not an over-removal.
- compelled-to-come-in, "'in its due season' means since Constantine" replaced, not held. The new gloss stands on the same treatise, ch. 5.19 (npnf104, line 19508): "they do not consider the different character of that age, and that everything comes in its own season. For what emperor had as yet believed in Christ" and ch. 5.20 (line 19524): "Seeing, then, that the kings of the earth were not yet serving the Lord in the time of the apostles". The new words are true and no thinner in substance. The source record for this treatise states no narrower scope than the treatise.
- happy-christian-emperors, "translates beatus": no vendored file has the Latin word (searched npnf102 for "beatus", "beati", "felix": no hits). "standard" and "everything Christians boast of" were a frequency claim and an added universal. Removal right.
- constantine-bishop-outside, "self-applied metaphor for his administrative oversight role": this settled the saying's meaning, which `ijc.contested.bishop-of-those-outside` holds open ("What the remark meant ... is not recoverable from one reported sentence"). The new sentence "Eusebius ties it to his care that his subjects lead a godly life" matches Life of Constantine IV.24 (npnf201, lines 66737-66740): "And truly his measures corresponded with his words: for he watched over his subjects with an episcopal care, and exhorted them as far as in him lay to follow a godly life." The same gloss is in the contested record's `concedes`, so the two records agree.

Scope check: City of God is licensed for "Book V.24-26 ... and Book XIX.17" (`work:` line of `ijc.source.augustine-city-of-god`). The new lens words rest on V.24 only. The fixer's note cites V.23 (line 11047) only to show the term's use; no record field or `sources` entry rests on it. Not a finding.

Consistency: the three changed records tell nothing against one another. The Eusebius gloss matches the contested record. No other ijc record still carries "metaphor" for the bishop saying, "since Constantine", "standard term" or "beatus" (grep over records/ijc).

## Dates to restore

None. The diff changes no AD year or span in these three records. "c. 417", "writing after the sack of Rome" and `use_note.years` are unchanged.

## Rulings on the fixers' unsettled items

1. ijc.quote.constantine-bishop-outside, `not_for` line 2, "posthumous panegyric": SUPPORTED. The Life itself opens on the emperor's death (npnf201, Book I ch. I, line 60260 onward) and Book IV narrates his death and burial, so the work was written after he died. `not_for` is not a spoken field in any case.
2. ijc.quote.compelled-to-come-in, `speaker_or_author` "c. 417" and "imperial tribune Boniface": not a spoken sentence and the field may not be changed. Policy item; passed below unchanged.
3. ijc.quote.happy-christian-emperors, `speaker_or_author` "writing after the sack of Rome" and `use_note.years` 415: not spoken sentences. Policy items; passed below unchanged. I note that City of God V.23 itself speaks of the time "when Rome was to be taken" by barbarians who spared those in the sacred places (npnf102, lines 11039-11042), so "after the sack of Rome" has support in Augustine's own words, not only in the editor's Argument.

## Second read of unchanged records

Read sentence by sentence against their sources: ijc.quote.augustine-vigil-hymns, ijc.quote.eutropius-right-of-refuge, ijc.quote.canon28-equal-privileges (picked for limit lines, glosses and dates).

- augustine-vigil-hymns: `text` matches IX.7 (npnf101, lines 13765-13775), with the elided sentence "We, still unmelted ..." marked. Locus is inside the Confessions license (Book 9 ch. 7). `use_note.means` fair; "in 386" and years 397-400 rest on the standard dating and stay under the dates rule. One non-blocking finding (finding 2).
- eutropius-right-of-refuge: `text` matches Homily I (npnf109, lines 17737-17746). Lens note "a fugitive at the altar could not be seized" stands on line 17900 ("here the refugee was sought, and we withstood them") and the church "opposing both the wrath of the king" (lines 17720-17722). "Eutropius had used his office to abolish it" is fair on "he cut off the right of refuge here by his ordinances and divers kinds of laws" (line 17740). No finding.
- canon28-equal-privileges: `text` matches Canon XXVIII (npnf214, lines 22223-22232). `not_for` "Leo rejected its premise" stands on Leo's letter in npnf212 (line 9087: "let him not disdain a city which is royal, though he cannot make it an apostolic see"). Lens note on "the Fathers" fair: the canon opens "Following in all things the decisions of the holy Fathers" (line 22219). No finding.

Not read in second pass: ijc.quote.canon3-new-rome, ijc.quote.chalcedon-definition.

## For the project lead

- Whether `speaker_or_author` may keep "c. 417" and "imperial tribune Boniface" (compelled-to-come-in) when the date and title rest on the editor's summary (npnf104, line 19307). Fixer's item, unchanged.
- Whether `speaker_or_author` "writing after the sack of Rome" and `use_note.years` 415 (happy-christian-emperors) stand on standard dating. Fixer's item, unchanged.

## For the build thread: same fault elsewhere

None reported in these three notes files.

## What was searched

- `git diff 09aa8fc1 2b2fa4e6` for the three changed records; each record read whole in the working tree; each notes file read.
- npnf104 lines 19505-19630 (Correction of the Donatists chs. 5-7); grep "compel them to come in" over the files the ijc source records name, as the fixer did.
- npnf201 lines 66722-66742 (Life IV.24) and 60260-60300 (Book I opening).
- npnf102 lines 11036-11100 (City of God V.23-24); grep "worshippers of demons", "beatus", "beati", "felix".
- Source records `ijc.source.augustine-correction-donatists`, `ijc.source.eusebius-vita-constantini`, `ijc.source.augustine-city-of-god`, `ijc.source.augustine-confessions`, `ijc.source.chrysostom-eutropius` for scope; `ijc.contested.bishop-of-those-outside` for consistency.
- npnf101 lines 13735-13778 (Confessions IX.7); npnf109 lines 17660-17750 and grep "refuge"; npnf214 lines 22212-22234; npnf212 grep for Leo on the royal city.
- grep over records/ijc for "metaphor", "administrative oversight", "standard term", "beatus", "due season", "since Constantine".

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
