# alx full-read fix pass: independent review, round 1, part 17

Reviewer: independent Opus review, round 1

VERDICT: REVISE (2 blocking, 4 non-blocking; 0 dates to restore; 0 unsettled spoken items to rule on; 0 unchanged records in the set)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, diffed against base `6a47f10fec1d786618199a196adf3dbeee11e809`. Notes read from `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/alx/`.

## Records in this set

| Record | Sentences changed | Result |
|---|---|---|
| alx.quote.appointed-by-the-fathers-to-be-read | 3 spoken sentences (modern_lens_note, reading_card.reads_differently_today, reading_card.open), 1 source added, status | Pass; one non-blocking over-shrink (finding 6) |
| alx.quote.athanasius-death-trampled-down | 2 (modern_lens_note, reading_card.reads_differently_today), 1 source added, status | Pass |
| alx.quote.clement-bee | 3 (modern_lens_note, use_note.means, use_note.not_for line 2), 2 sources added, status | Pass with two non-blocking items (findings 4, 5) |
| alx.quote.clement-new-song | 3 (modern_lens_note, reading_card.reads_differently_today, reading_card.whose_view), 1 source added, status | Pass |
| alx.quote.couches-and-trenchers-and-bowls | 4 (modern_lens_note, reading_card.reads_differently_today, whose_view, open), 1 source added, status | Pass |
| alx.quote.ecclesiastical-and-apostolical-tradition | 1 (modern_lens_note), 1 source added, status | Pass |
| alx.quote.no-festal-letter-was-written | 1 (reading_card.reads_differently_today) | REVISE (finding 1) |
| alx.quote.to-believe-or-disbelieve | 2 (modern_lens_note, reading_card.reads_differently_today), locus range widened, status | REVISE (finding 2); one non-blocking (finding 3) |

Front matter, all eight: no confidence mark changed; `text`, `speaker_or_author` and `license` untouched in the diff; `use_note.status` is provisional in all eight; body is empty in all eight; `use_note.means` is one sentence in all eight; `not_for` has three lines or fewer in all eight. No record-talk word ("survives", "evidence", "attested", "documented", "preserved" of a text) is left in a changed sentence; the fixers removed "survives" (appointed, open) and "attest" (new-song, whose_view). Reading cards count 112 to 120 words; none is over the 120 ceiling. The card trims (appointed `reads_differently_today` and others) change no meaning that I could find.

## Findings

### 1. BLOCKING. alx.quote.no-festal-letter-was-written, reading_card.reads_differently_today

Words: "This year the bishop fled and was hunted in his own city, under a Christian emperor."

Source: `cic/texts/npnf204_athanasius-select-works-letters.xml`. Festal Index XXVIII (355-6), lines 64351-64360: "Syrianus Dux, having excited a tumult in the Church ... entered Theonas with his soldiers; but he was unable to capture [Athanasius], for he escaped in a miraculous manner." Festal Index XXIX (356-7), lines 64366-64367: "But Athanasius, the Bishop, had fled, and was sought for in the city with much oppression".

Why: the fix rightly took out "hid" (which belongs to Index XXX, lines 64375-64376, "lay concealed in the city"). But the new words put the flight in "this year". The Index puts the escape in the year before (XXVIII) and says in XXIX only that he "had fled". The new sentence is contradicted by the Index on which year he fled.

Minimal fix (keeps the card at 120 words): "This year the bishop had fled and was hunted in his own city, under a Christian emperor."

Related, not blocking and not changed in this pass: `use_note.means` ("The Festal Index for 356-7 says George came in with force, our bishop fled and was hunted") and `reading_card.source_says` ("Athanasius fled and was hunted in the city") can be read the same way. "Had fled" in both would match the Index.

### 2. BLOCKING. alx.quote.to-believe-or-disbelieve, modern_lens_note

Words: "So a participant should see that unbelief is open to a person here because each person answers for it, not as a pastoral concession."

Source: `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml`, Stromateis IV.24, lines 40327-40331: "Now that is in our power, of which equally with its opposite we are masters,—as, say to philosophize or not, to believe or disbelieve. In consequence, then, of our being equally masters of each of the opposites, what depends on us is found possible. Now the commandments may be done or not done by us, who, as is reasonable, are liable to praise and blame." Stromateis II.3, lines 32119-32123: "Nor will he who has not believed, not being the author [of his unbelief], meet with a due recompense ... the entire peculiarity and difference of belief and unbelief will not fall under either praise or censure".

Why: Clement's order runs one way. Belief and unbelief are in our power, and so we are liable to praise and blame. In II.3 being the author is the ground of recompense. The new sentence turns that around: unbelief is open "because each person answers for it". That is an added causal link that reverses the text.

Minimal fix: "So a participant should see this. Unbelief is in a person's power here, and so each person answers for it. That is not a pastoral concession."

### 3. NON-BLOCKING. alx.quote.to-believe-or-disbelieve, modern_lens_note and reading_card.reads_differently_today

Words: "That does not make unbelief harmless." and "As their masters, we answer for them in praise and blame."

Source: In IV.24 (lines 40330-40331), "liable to praise and blame" is said of doing the commandments, not of belief by name. The direct support is elsewhere in the Stromateis. II.3, lines 32119-32123 (quoted above) puts belief and unbelief under "praise or censure". Lines 37642-37644 say: "Now, to disbelieve truth brings death, as to believe, life".

Why: both sentences are true, but the record cites only IV.24 for them. Add the II.3 and later Stromateis loci to `sources` and to the card's source line. The same holds for the unchanged `historians_conclude` ("So he says people are 'liable to praise and blame' for them").

### 4. NON-BLOCKING. alx.quote.clement-bee, reading_card.reads_differently_today (consistency)

Words (unchanged in this pass): "'Sicilian bee' is high praise: a bee gathers from many flowers, an old image for wide reading made one's own."

Source: Stromateis I.6, anf02 lines 28052-28053: "Or go to the bee, and learn how laborious she is; for she, feeding on the whole meadow, produces one honey-comb."

Why: the fixer took "a stock ancient image" out of `modern_lens_note` as unsupported (rightly; see What was searched). The card still says "an old image", which is close to the same claim. The card now cites I.6, which shows Clement's own image, not an old stock one.

Minimal fix (18 words, card stays at or under 116): "'Sicilian bee' is high praise. Clement's own bee feeds on the whole meadow: wide reading made one's own."

### 5. NON-BLOCKING. alx.quote.clement-bee, use_note.means (over-shrink)

Words: "Clement praises his last teacher as a bee who fed his hearers' souls, but he gives no name, and Eusebius thinks it was Pantaenus."

Source: Stromateis I.1, anf02 lines 27493-27495: "gathering the spoil of the flowers of the prophetic and apostolic meadow, engendered in the souls of his hearers a deathless element of knowledge."

Why: the change to "Eusebius thinks" is right (HE V.11.2, npnf201 lines 28697-28699: "It seems to me that he alludes to the same person"). But the shorter sentence drops what the bee gathered from, the prophets and apostles. That is the heart of the praise. "Fed" also loosens "engendered ... knowledge".

Minimal fix (one sentence): "Clement praises his last teacher as a bee who gathered from the prophets and apostles for his hearers' souls, but he gives no name, and Eusebius thinks it was Pantaenus." Recheck readability against the floor.

### 6. NON-BLOCKING. alx.quote.appointed-by-the-fathers-to-be-read, modern_lens_note (over-shrink)

Removed words: "This is a bishop drawing a line in 367, not a description of what Alexandria had always held."

Notes class it CONTRADICTED by Letter XXXIX sec. 3 (npnf204 lines 68772-68773, "the books included in the Canon, and handed down, and accredited as Divine"). That is Athanasius's own claim about his list. It cannot by itself contradict a statement about earlier practice. A vendored passage with a source record in this world points the other way. Eusebius HE VI.14.1 (alx.source.eusebius-historia-ecclesiastica), npnf201 lines 34274-34281, says Clement gave accounts of Scripture "not omitting the disputed books,—I refer to Jude and the other Catholic epistles, and Barnabas and the so-called Apocalypse of Peter" (the edition's note markers between the words left out). Barnabas and the Apocalypse of Peter are in neither of Athanasius's two lists (sec. 4-7, lines 68775-68826).

Why non-blocking: `use_note.not_for` line 1 still bars the "always held" claim. `reading_card.open` still says "practice varied". The new note's "The line as written here is his own, drawn in 367" stays true. The record is not misleading. But the lens note lost a supported contrast.

Suggested sentence to add: "Later tellers say Clement wrote notes on Barnabas and the Apocalypse of Peter too. Neither book is on this list." Add the Eusebius VI.14.1 locus.

## Dates to restore

None. The diff changes no AD year or span in any of the eight records. "367" (appointed), "in or shortly before 318" and years 296-373 (death-trampled), and "356-7" and "February 357" (no-festal) all stand as before.

## Rulings on the fixers' unsettled items

The fixers left no unsettled item that concerns a spoken sentence. The only "Not settled" entries are dates (appointed: 367 from the edition's heading; death-trampled: the editor's "in or shortly before 318", years 296-373; no-festal: 356-7 and February 357 from the edition's year labels and Robertson). These are policy and go to the project lead unchanged.

## Second read of unchanged records

The UNCHANGED list for this set (`alx_R17_unchanged.txt`) is empty, so there was nothing to read.

## For the build thread: same fault elsewhere

The fixers' notes name no other record with the same fault. Within finding 1's record, `use_note.means` and `reading_card.source_says` carry the same tense issue ("fled" for "had fled"), as noted there.

## For the project lead

- Dates rule (open question, unchanged): appointed-by-the-fathers-to-be-read gives 367, resting on the edition's heading "(For 367.)" (npnf204 lines 68714-68716). athanasius-death-trampled-down gives "dated by its editor in or shortly before 318" and years 296-373 (Robertson's introduction, npnf204 lines 12078-12092). no-festal-letter-was-written gives 356-7 and "February 357" (the Index year labels; Robertson's Prolegomena, npnf204 lines 6028-6036).
- All eight bodies are now empty. The brief says the quote checker reads the vendored path from the body. Each fixer's notes say the quote-verbatim gate is clean. I could not run the gate (the brief forbids the CLI), so the build thread should confirm the checker still finds each path.

## What was searched

- Diffs of all eight records, base to HEAD; each record read whole in the working tree; all eight notes files.
- npnf204: Letter XXXIX sec. 2-7 (lines 68740-68830); Festal Index XXVII-XXXIII (lines 64340-64400); On the Incarnation sec. 27-29 (lines 17370-17460).
- anf02: Stromateis I.1 (27474-27502), I.6 (28044-28056), IV.24 (40322-40342), II.3 (32114-32125), line 37640-37645; a search of Stromateis lines 27400-47000 for "unbelie" and "disbelie". Protrepticus I (15095-15112, 15166-15220). Paedagogus II.3 (22104-22140) and III.11 (26390-26435). A search of Paedagogus lines 18600-27300 for "church", "house of God", "assembly", "meeting": no description of a meeting room; III.11 tells how to go to church and how to behave there, and line 26455 speaks of making "the churches resound with a kiss". The couches note's "He never describes the room" stands.
- anf04: De Principiis preface 2-3 (22419-22456).
- npnf201: HE V.11.2 (28690-28708); HE VI.14.1 (34270-34284); a search for "disputed books" and "Apocalypse of Peter".
- Bee held claim: every file named by `records/alx/source/*.md` was searched for "Sicilian bee", "like the bee", "as the bee", "as bees". Hits: anf02 line 14733 (the editor), 15257 (Clement, truth like the bee), 27493 (the quote); npnf201 lines 28501 and 28754 (the editor's notes); anf08 line 72882 (an editor's text); anf06 line 33467 (Methodius); npnf203 line 30669 (a letter in the Theodoret part, not Jerome's De viris). None of these is an ancient text from this world's sources that calls the bee a stock praise image. The fixer was right to hold "classical praise-epithet".
- `engine/m1/spoken_fields.py`: for quote records the spoken fields are `modern_rendering`, `text`, `speaker_or_author`, `sources`. `engine/m4/citation_cards.py` `_quote_label` reads only the first `sources` entry. So the added loci do not change any quote label.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
