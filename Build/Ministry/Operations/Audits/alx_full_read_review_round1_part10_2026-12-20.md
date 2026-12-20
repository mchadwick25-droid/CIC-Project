# alx full-read fix pass: review round 1, part 10 (story records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 9 non-blocking; 0 dates to restore; 11 rulings)

| Record | Sentences changed (per diff) | Result |
|---|---|---|
| alx.story.didymus-meeting | 7 spoken or card sentences, 1 locus, 1 source added, status, body | Pass; 1 non-blocking |
| alx.story.gregory-formation | 5 spoken or card sentences, 2 sources added, 1 locus, status, body | Pass; 2 non-blocking |
| alx.story.leonides-martyrdom | 4 spoken or card sentences, 1 locus, status, body | Pass; 1 non-blocking |
| alx.story.origen-daring-deed | 8 spoken or card sentences, 1 not_for line, 1 locus, status | Pass; 3 non-blocking |
| alx.story.plague-nursing | 5 spoken or card sentences, 1 locus, status, body | Pass; 2 non-blocking |

Every changed sentence was checked against the passage the notes name. All lines exist and say what the record says. Every quoted span of three or more words matches its file. No confidence mark was raised. Every record with changed spoken fields is now `provisional`. Every body is empty. Each `use_note.means` is one sentence. No `not_for` list runs over four lines. No story record in this set has a `telling_short` or `telling_medium` field, so the 103-word and 184-word limits had nothing to apply to. The `telling` fields run 100, 194, 147, 173 and 122 words.

## Findings

1. NON-BLOCKING. alx.story.didymus-meeting, `reading_card.reads_differently_today`: "He learned by hearing, and he could explain the Bible word by word." The `text`, `telling` and `modern_contrast` now give the hearing claim to later tellers ("Later tellers say that what others took in with their eyes, he took in through his ears and held"). The card voices it as plain fact. Source: Socrates HE IV.25, npnf202 lines 13815-13816: "For what he could not learn by seeing, he was enabled to acquire through the sense of hearing". Palladius IV (palladius_lausiac-history_clarke1918.txt line 211) does not say it. The same matter is told two ways in one record. Fix: "Later tellers say he learned by hearing. He could explain the Bible word by word."

2. NON-BLOCKING. alx.story.gregory-formation, `text` and `telling`: "Later tellers say this was at Caesarea". True as far as it goes: Gregory never names Caesarea. But Gregory himself places the meeting in Palestine. Address V, anf06 lines 2815-2817 and 2845-2847: "the city Berytus, which is a city not far distant from this territory"; "The then governor of Palestine suddenly took possession of a friend of mine ... and carried him off here". A hearer may take the whole place as later report. Could be stronger: "He tells of a journey to Palestine. Later tellers say it was Caesarea, and that he stayed five years."

3. NON-BLOCKING. alx.story.gregory-formation, `reading_card.open` and `telling`. The old card line "Nautin disputed its authorship and date" was removed, and the old telling hedge "though we cannot say who gave it, or when" became "given as he left, with Origen there to hear." The new telling is supported: Address XVIII, anf06 lines 4201-4207: "this address, which I have had the boldness to deliver in a presence wherein boldness least became me ... as those are wont to do who go abroad in separation from friends"; Jerome De viris 65, npnf203 lines 40784-40787: "Theodorus, on his departure, wrote a panegyric of thanks to Origen, and delivered it before a large assembly, Origen himself being present." The removal follows the pass's rule, since no vendored text names Nautin. But this world's own `alx.source.gregory-address-to-origen` (lines 14-18) and `alx.figure.gregory-thaumaturgus` (lines 15, 28) still hold the authorship and date as Contested. The story now gives no sign of that anywhere a reader sees. Nothing spoken is wrong. See "For the project lead".

4. NON-BLOCKING. alx.story.leonides-martyrdom, `narrative_tier_justification` (unvoiced) still says "he says, from Origen's own letters", and `reading_card.sources.setting` cites that field. The fixer corrected the same claim in `telling`. Eusebius VI.2.1, npnf201 lines 32514-32518: "gathering them from certain letters, and from the statement of persons still living who were acquainted with him." The "Origen's own letters" reading is McGiffert's endnote (line 32473: "he had also a large collection of Origen’s epistles"). Fix: "written a century later from certain letters and from people still living who knew Origen, as he says."

5. NON-BLOCKING. alx.story.origen-daring-deed, `telling`: "He meant to keep the Savior's word, and also to give unbelievers no cause for scandal. It speaks of those who \"have made themselves eunuchs ...\"". The new sentence was put between "a hard verse from Matthew" and "It speaks of", so "It" now follows the sentence about scandal. The meaning holds, but the reference is loose. Source is right: Eusebius VI.8.1, npnf201 lines 33197-33201: "in order to fulfill the Saviour's word, and at the same time to take away from the unbelievers all opportunity for scandal". Fix: move the aims sentence after the quoted verse: "Eusebius says Origen took a hard verse from Matthew in the most literal sense. It speaks of those who \"have made themselves eunuchs for the kingdom of heaven's sake.\" He meant to keep the Savior's word, and also to give unbelievers no cause for scandal."

6. NON-BLOCKING. alx.story.origen-daring-deed, `text` (unchanged sentence beside a changed one): "and wanted no one to accuse him of wrongdoing because of it." The fixer called the telling's one-motive version a stretch and gave both aims there. The `text` still gives only the scandal aim, and it widens "unbelievers" to "no one". Eusebius VI.8.1, lines 33199-33200: "to take away from the unbelievers all opportunity for scandal". Fix: "He wanted to keep the Savior's word, and to give unbelievers no cause for scandal, since he taught men and women together."

7. NON-BLOCKING. alx.story.origen-daring-deed, `reading_card.sources.open` still cites "McGiffert's note, npnf201 lines 33180-33190". That is the note on Origen's later repentance (lines 33186-33189: "That he afterward repented his youthful act ... is clear from what he says in his Comment. in Matt. XV. 1"), which the card no longer uses. Likewise alx.story.gregory-formation `reading_card.sources.open` still cites "alx.source.gregory-address-to-origen, confidence.divergence_note" (the Nautin note), which the card no longer uses. Fix: drop the stale citations.

8. NON-BLOCKING. alx.story.plague-nursing, `reading_card.open`: "Names, numbers and the disease are unknown." The fixer rewrote the same limit in `absent_detail` because "not recoverable" was too broad, but left the card's "unknown". Dionysius's earlier letter gives a census picture of the loss: Eusebius VII.21.9, npnf201 lines 41004-41010: "why this great city no longer contains as many inhabitants ... as it formerly contained". Fix: "Dionysius names no one, gives no count of the dead, and does not name the disease."

9. NON-BLOCKING. alx.story.plague-nursing, `sources[1]` (alx.source.dionysius-extant-fragments) locus now cites "cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 41084-41110". That file is the Eusebius source record's edition. The Dionysius source record's edition is anf06, where the same letter reads differently: anf06 lines 11484-11521: "treated them for their healing in Christ" and "appeared to come in nothing beneath martyrdom itself". The quoted span "to lack nothing of martyrdom" (npnf201 line 41110) is right, and sources[0] already covers npnf201 VII.22. Fix: give anf06 lines 11484-11521 for sources[1], and keep the npnf201 lines under sources[0]. Also, unchanged by this pass: the sources[0] locus puts "buried its dead with open hands" in quotation marks, but npnf201 line 41111 reads "took the bodies of the saints in their open hands"; drop the quotation marks.

Changed sentences checked and found sound (no finding): didymus `text` and `telling` hearing sentence (Socrates IV.25, lines 13815-13816); "Jerome, who asked Didymus to write some of his books" (De viris 109, npnf203 line 41461: "five books On Zechariah, written at my request"); didymus `absent_detail` (Palladius IV.3 tells of his cell, line 211, so dropping "his room" was right); didymus `modern_contrast` ("so it was said, the passage of scripture was fulfilled in him: 'The Lord maketh the blind wise.'", line 211); gregory "set out to study law, and was brought instead to Origen" (Address V, anf06 lines 2812-2817, 2893-2902); gregory "later a bishop in Pontus" (Eusebius VI.30, npnf201 lines 36681-36684: "both of them were honored with a bishopric in the churches of Pontus"); leonides "and so kept him home" (VI.2.5, line 32553: "thus compelled him to remain at home"); leonides `absent_detail` (VI.2.6-10, lines 32555-32599); leonides card trim to "Editor McGiffert reads that as 201-202 and says the Chronicle agrees" (lines 32456-32459; meaning kept); daring-deed "He also accused the bishops of Caesarea and Jerusalem, who had made Origen a presbyter" (VI.8.4-5, lines 33224 and 33232); daring-deed `absent_detail` (VI.8.4, lines 33215-33219: "soon afterward, seeing that he was prospering ... overcome by human weakness"); plague `modern_contrast` and `contributes` (VII.22.7-8, lines 41086-41110); plague `absent_detail` (VII.22.8 names only "some presbyters and deacons", no persons). The build thread's card trims in this set (leonides `historians_conclude`, plague `reads_differently_today`) change no meaning.

Removals checked ("held"):
- didymus "Later tradition called him the seer": the name is only in Rufinus's Apology (npnf203 lines 49431, 49510: "the pupil of Didymus the seer") and an endnote (line 48653). No alx source record covers Rufinus's Apology; `alx.source.jerome-de-viris` covers De viris only. Removal warranted. The old "later tradition" frame was also wrong, since the name is reported as Jerome's own.
- didymus "who studied with him briefly": Jerome's own claims are in npnf206 and npnf203 Rufinus (line 49231: "and Didymus as my teachers in the Scriptures"), neither with an alx source record. Removal warranted.
- didymus "most books are lost": no vendored passage. Warranted.
- gregory "Neo-Caesarea, in Pontus" as homeland: De viris 65 (line 40778) says he "went from Cappadocia to Berytus". Warranted; the new "later a bishop in Pontus" keeps what is supported.
- daring-deed "Origen himself later judged the verse differently": only McGiffert's endnote (npnf201 lines 33186-33189) and the Greek Commentary on Matthew XV file carry it. `alx.source.origen-comm-matthew` exists, but its edition is anf09, Books X-XIV only; I searched anf09 for "eunuch" and found only the Diatessaron (line 6009) and Acts 8 (line 21017). anf04 hits are Tertullian and Minucius Felix (line 18582 is Minucius Felix, div1 "iv" from line 17024). Removal warranted under the pass's rule; see "For the project lead".

## Dates to restore

None. The diffs change no AD year or span. "about the year 202", "writing in 392 or 393", "By about the Easter of 263", McGiffert's "201-202" and every `use_note.years` are as they were.

## Rulings on the fixers' unsettled items

1. didymus, Rufinus's Apology as a source record: policy; see "For the project lead".
2. didymus, "Didymus's own books cannot be quoted here" (`absent_detail`) while the Mingarelli De Trinitate file is vendored without a source record: supported. It is a statement about this telling, and it holds while no source record covers that file.
3. didymus, `confidence.divergence_note` still discusses the seer name: not spoken; no ruling needed.
4. didymus, `reading_card.contributes` reading grade: content fair (Palladius IV, line 211; Socrates IV.25). Not a fault.
5. gregory, `narrative_tier_justification` names Nautin: not spoken; policy; see "For the project lead".
6. gregory, `reading_card.setting` reading grade: content supported (Eusebius VI.30, npnf201 lines 36681-36684; De viris 65, npnf203 lines 40775-40787).
7. leonides, `narrative_tier_justification` "Origen's own letters": unsupported. Eusebius VI.2.1, lines 32514-32518, says "certain letters". Rewording in finding 4.
8. leonides, `reading_card.setting` "Eusebius at Caesarea": fair. Socrates calls him "Eusebius bishop of Cæsarea" (npnf202 line 4230). "At Caesarea" reads as his see, which is supported.
9. daring-deed, possible source record for the Lommatzsch Commentary on Matthew XV file: policy; see "For the project lead".
10. daring-deed, `narrative_tier_justification` "from Alexandrian church memory": unsupported. Eusebius names no informant in VI.8 (lines 33135-33240). Rewording: "written decades after the event; Eusebius does not say here where he learned it."
11. plague, "which a telling should not sharpen further" in `absent_detail`: fair as content, but it is an instruction to the speaker inside a spoken field, and `use_note.not_for` already carries it ("sharpening Dionysius's rhetorical contrast with the heathen"). Minimal rewording: "His letter contrasts the community's conduct with 'the heathen'. That contrast is a bishop's frame, written for his own churches." Plague, dionysius-extant-fragments locus: ruled in finding 9.

## Second read of unchanged records

The UNCHANGED list for this set (`alx_R10_unchanged.txt`) is empty, so there were no unchanged records to read.

## For the project lead

- Contested authorship kept only on source records. The Gregory Address's authorship and date are held Contested on `alx.source.gregory-address-to-origen` and `alx.figure.gregory-thaumaturgus` (Nautin), but no vendored text states it. This pass removed it from the story's reading card, which the brief says may name a modern scholar in `open`. Should a caveat carried on a source record's own confidence block stay in `reading_card.open` even when no vendored text states it?
- Same-work, other-edition files. `alx.source.origen-comm-matthew` names the anf09 edition (Books X-XIV). The Greek Lommatzsch file holding Book XV.1 is vendored but not named by any source record. Does a source record cover a work, or only the edition it names? With a ruling for the work, Origen's later judgment on the verse could return to alx.story.origen-daring-deed.
- Possible new source records: Rufinus's Apology and Jerome's own works (npnf203, npnf206) for the "seer" name and Jerome's study under Didymus; the Mingarelli Didymus De Trinitate file.
- Every story `modern_contrast` in this set opens "A modern reader may ...". The brief lists "modern" in an emic spoken field as a gate failure. I read `modern_contrast` as the field whose job is to name the modern reading, and did not report it. Please confirm.

## For the build thread: same fault elsewhere

- alx.quote.gregory-spark, `reading_card.setting` (lines 53-54): "Gregory, a law student from Pontus". The gregory-formation fixer removed "from Pontus" because De viris 65 (npnf203 line 40778) says he "went from Cappadocia to Berytus". Fix: "Gregory, a law student and later a bishop in Pontus".

## What was searched

- Diffs base to HEAD for the five records; each record read whole in the working tree; each fixer's notes file.
- npnf202 Socrates IV.25 (lines 13800-13830); Palladius Clarke line 211; npnf203 De viris 54, 65, 109 (lines 40515-40540, 40770-40790, 41445-41470); npnf203 for "Didymus" with teacher, pupil or seer (lines 41690, 44086, 44305, 48653, 49231, 49431, 49510); npnf201 Eusebius VI.1-2 (lines 32425-32615), VI.8 (lines 33130-33240), VI.30 (lines 36565-36686), VII.21-22 (lines 41000-41130); npnf201 and npnf202 for Eusebius as bishop of Caesarea; anf06 Address V and XVIII (lines 2799-2910, 4195-4215); anf06 Dionysius plague letter (lines 11480-11530); anf09 and anf04 for "eunuch"; `cic/texts` file list for Origen, Jerome and Didymus files; `records/alx/source/` for which files have source records.
- `records/alx` for the same claims elsewhere: "seer", "studied with him", "shame kept", "Origen's own letters", "Neocaesarea", "resurrection hope", "eunuch", "presbyter", "Pontus".
- Spoken fields (`tellable_as`, `text`, `telling`, `absent_detail`, `modern_contrast`) of all five records for record-talk words, "modern", modern scholar names and "editor". Only "modern" in `modern_contrast` and the verb "record" ("Palladius does not record") turned up.
- Not checked: whether the gates pass; I ran no gate or engine command.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
