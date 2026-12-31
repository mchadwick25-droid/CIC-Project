# Review of the full-read fix pass, ijc world, part 15 (quote records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-ijc`, HEAD `2b2fa4e6`, base `09aa8fc1`. Date 2026-12-20.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 4 non-blocking; 0 dates to restore)

| Record | Sentences changed | Result |
|---|---|---|
| ijc.quote.leo-things-secular | 1 (`modern_rendering`); body emptied | Sound. Non-blocking: no `use_note` block, so no status could be set (finding 1) |
| ijc.quote.let-the-ancient-customs-prevail | 1 changed, 2 split (`modern_lens_note`); status; body emptied | Sound |
| ijc.quote.milan-edict | 2 changed, 1 added (`modern_lens_note`); status; body emptied | Sound. Non-blocking wording (finding 3) |
| ijc.quote.no-power-but-of-god | 4 changed, 1 removed (`modern_lens_note`); locus clause added; status; body emptied | Sound |
| ijc.quote.nothing-further-can-it-add | 5 changed, 1 removed (`modern_lens_note`); locus clause added; status; body emptied | Sound. Non-blocking order of events (finding 2) |

In every changed record, `text`, `speaker_or_author`, `license`, the `confidence` block and every `license:` line of `sources` are untouched (checked in the diff). No confidence mark was raised. No new `sources` entry was added. No body sentence that cited a vendored path was lost (the quote checker reads the path from the locus in these records, and the removed bodies held only build notes; the bodies are kept verbatim in the fixers' notes).

## Findings

1. ijc.quote.leo-things-secular, front matter. NON-BLOCKING. A spoken field changed (`modern_rendering`), but the record has no `use_note` block at all, so `use_note.status` could not be set to provisional. It had none at base `09aa8fc1` either (`git show 09aa8fc1:records/ijc/quote/ijc.quote.leo-things-secular.md | grep use_note` finds nothing). `grep -L use_note records/ijc/quote/*.md` returns only this record, so it is the one quote record in the world without one. The rendering change itself is right: Ep. CIV ch. III, cic/texts/npnf212_leo-great-gregory-great.xml, lines 9079-9080: "long enjoy your clemency’s rule"; the new words "let it long enjoy the rule of Your Clemency" add and drop nothing, and the old "your merciful rule" did turn a title into a claim about mercy, which the record's own lens note (lines 33-34 of the record) warns against. Fix (build thread): add a `use_note` with `means` in one sentence (for example "Leo tells the emperor that Constantinople's civil rank does not give it rank in the church, which rests only on the rock the Lord laid."), at most four `not_for` lines, `years: {from: 452, to: 452}`, and `status: provisional`.

2. ijc.quote.nothing-further-can-it-add, `modern_lens_note`. NON-BLOCKING. Words: "The judges and the great Senate presided, and the Holy Gospels were placed beside the bishops. The judges then asked each bishop to declare whether Leo's letter agreed with the faith of Nice and Constantinople." Each sentence is supported: npnf214, lines 20099-20101: "The most magnificent and glorious judges and the great Senate said: Let the reverend council now declare what seems good concerning the faith"; lines 20123-20128: "Since we see that the Holy Gospels have been placed alongside of your holiness, let each one of the bishops here assembled declare whether the epistle of most blessed archbishop Leo is in accordance with the exposition of the 318 fathers assembled at Nice and with the decrees of the 150 fathers". But the note tells the judges' question before Paschasinus's recitation (lines 20106-20118) and before the bishops' answer (lines 20119-20122), and then tells the answer last. In the acts the question comes after both. A hearer can take the bishops' answer "together" as their reply to the question put to "each bishop". This world already ruled (Entry 41) that a telling must not put the questioning before an acclamation. Fix: move the sentence to the end and mark the order: "After that, the judges asked each bishop to declare whether Leo's letter agreed with the faith of Nice and Constantinople."

3. ijc.quote.milan-edict, `modern_lens_note`. NON-BLOCKING. Words: "'Commonweal' is old English for the common good or the state." Spoken aloud, "old English" is heard as Old English, the language before 1100, which is not meant. The rest of the note is supported: Lactantius ch. XLVIII, cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml, line 10684: "so that that God, who is seated in heaven, might be benign and propitious to us" (the 7-word quoted span matches exactly; it is under the 8-word limit) and "the supreme Divinity, to whose worship we freely devote ourselves". Fix: "'Commonweal' is an old word for the common good or the state."

4. ijc.quote.leo-tome-each-form (unchanged; second read), `modern_lens_note`. NON-BLOCKING. Words: "'Form' translates the technical Latin forma (the divine or human mode of being)". The Latin word is not printed in the vendored Tome: `grep -n -w forma cic/texts/npnf212_leo-great-gregory-great.xml` finds only line 15365, in another work; "utraque forma", "forma servi" and "forma Dei" are not in the file. The gloss of the sense is supported by the passage itself (lines 5371-5381: "each form does what is proper to it ... the Word performing what appertains to the Word, and the flesh carrying out what appertains to the flesh"). Fix: "'Form' here means the divine or the human way of being, as the next words show: the Word and the flesh. It is not the everyday sense of shape or formality."

## Checks of each changed sentence (no finding)

- let-the-ancient-customs-prevail. The removed words "and it is the opposite of the move a modern reader expects a church council to make" were an unsupported claim about what readers expect; removal is warranted, and no vendored passage carries it. The splits change no claim. "The clause about Rome is a comparison" stands on Canon VI, npnf214, lines 3405-3408: "since the like is customary for the Bishop of Rome also". "Later centuries argued about" stands on the editor's note, lines 3426-3429: "a whole library of works has been written upon it, some of the works asserting and some denying what are commonly called the Papal claims" (see rulings).
- no-power-but-of-god. Checked against npnf111, lines 53973-53993. "The whole argument depends on it not meaning the one who holds the office": lines 53991-53993, "Hence he does not say, “for there is no ruler but of God;” but it is the thing he speaks of". "In the next breath he will not say that any one ruler was chosen by God": lines 53987-53988, "is every ruler then elected by God? This I do not say". "So obedience is owed to rule as God's order, with no claim that its holder was picked by God": fair, lines 53984-53993. "Note also whom he names as bound: apostles, evangelists, prophets, priests and monks, and not only people in secular life": lines 53973-53979, "these regulations are for all, even for priests, and monks, and not for men of secular occupations only ... if thou be an Apostle even, or an Evangelist, or a Prophet". Removed: "which is exactly the distinction English blurs" (a claim about English, unsupported), "A modern reader arrives at Romans 13 expecting ..." (unsupported), "That leaves obedience owed to an office by someone who may hold its occupant to be a criminal" (I searched Homily XXIII, lines 53973-54120, for "wicked", "criminal", "unjust", "tyrant": the only hits are the editor's endnote at lines 54003-54007, "The question of obeying unjust rulers ... the apostle does not raise", and line 54098, "chastising the wicked", which is about the ruler punishing others); the old order "binds first ... before anyone" is not in the passage. All removals warranted. New locus clause: the quoted span "it is the thing he speaks of" matches lines 53992-53993 exactly; it lies in Homily XXIII, inside the source record's stated scope (`ijc.source.chrysostom-homilies-romans`, `work:` "Homily XXIII on Romans 13:1 ... and Homily V"); the quoted lines stay first.
- nothing-further-can-it-add. "imperial commissioners" correctly replaced ("imperial" is only in the editor's bracket, line 20131). "the open Gospels lay on a table in the middle" correctly replaced (no "open", "table" or "middle" in lines 20093-20135). "every bishop present was then polled one by one until 161 separate opinions had been recorded" is contradicted by the bracket itself, lines 20129-20132: "the bishops answered one by one, until 161 separate opinions had been given, when the rest of the bishops were asked by the imperial judges to give their votes in a body"; removal right. "TRANSMISSION" to "a faith handed on" is the same claim (lines 20106-20118). "this one is claiming it cannot [decide doctrine]" overstated "nothing further can it add nor can it take aught away" (lines 20117-20118); removal right. "not in anything they saw" was an added contrast the acclamation does not make (lines 20119-20122); removal right. "They placed the faith they held in their own baptisms" is fair on "So we all believe, so we were baptized, so we baptize". The 9-word span is unchanged, so the world's count of 8+ word spans is unchanged. New locus clause: lines 20099-20102 and 20119-20128 say what it claims; it lies in Percival's extracts from the Acts, inside `ijc.source.chalcedon-acts`'s scope.
- Record-talk words: none in any changed sentence ("transmission" was removed). No scholar's name, no year after 452, no archivist's limit wording.
- Consistency: `grep -rn "161\|one by one\|imperial commissioners\|open Gospels\|merciful rule\|clemency" records/ijc/` outside source records finds only leo-things-secular itself, so no other ijc record tells Session IV or Ep. CIV the old way.

## Dates to restore

None. No AD year or span was changed or removed in any of the five records (diff checked); `use_note.years` 325, 313, 390-398 and 451 stand.

## Rulings on the fixers' unsettled items

- leo-things-secular, "seventy years before" in the removed body: not a spoken sentence; nothing to rule.
- let-the-ancient-customs-prevail, `modern_lens_note`, "that is just what later centuries argued about": FAIR. npnf214, lines 3426-3429, the editor: "a whole library of works has been written upon it, some of the works asserting and some denying what are commonly called the Papal claims". A lens note speaks from outside the world, so a later fact may stand there. Whether it should name later commentators is a policy question (below).
- milan-edict, `retrieval.retrieve_when` "participant asks when it stopped being illegal and what changed": not a spoken field, so it goes to the project lead (below). As a claim it would be wrong: Lactantius ch. XXXIV (anf07, from line 10480) gives Galerius's edict, and `ijc.force.constantine-alliance` line 30 says "The legal end of persecution had already begun with Galerius's own edict of 311."
- no-power-but-of-god, `confidence.divergence_note` "One preacher, at Antioch, in the 390s" and "this world holds no other": not a spoken field; to the project lead. I found no other ijc record that reads Romans 13 (`grep -rln "Romans 13\|Rom. 13" records/ijc` gives only this record and its source record). I did not find "Antioch" tied to the Romans homilies in the vendored volume by a short search; not settled.
- nothing-further-can-it-add, the 9-word span: unchanged; count unchanged. Date 451: stays.

## Second read of unchanged records

All three were read sentence by sentence: ijc.quote.leo-tome-each-form, ijc.quote.nicene-creed, ijc.quote.peter-has-spoken.

- leo-tome-each-form: `text` matches npnf212, lines 5365-5381, with note markers cut. Rendering faithful. `means` and `not_for` supported. Lens note: finding 4.
- nicene-creed: `text` matches npnf214, lines 2408-2418, with the Greek and Latin glosses cut at lines 2411-2413 and marked. Rendering faithful. Lens note fair: the creed's anathema (lines 2418-2424) sets "begotten" against "made of things that were not" and "a creature". `not_for` third line true: no burial, crucifixion, Pilate or Virgin in lines 2408-2418. No finding.
- peter-has-spoken: `text` matches npnf214, lines 19996-20000, with "Peter has spoken thus through Leo" as Entry 43-45 requires. `not_for` first line is supported by Leo's refusal of the canon (Ep. CIV, npnf212, lines 9077-9090) and does not put the Tome and Canon 28 in one session. No finding. The body (not spoken) says "three weeks later"; that rests on standard chronology and is not voiced.

## For the project lead

- Three lens notes in this set lost sentences about what "a modern reader expects" (let-the-ancient-customs-prevail, no-power-but-of-god, nothing-further-can-it-add). The fixers removed them as unsupported claims about readers, not for the word "modern". I agree the claims were unsupported. Whether lens notes may make such claims at all is your open question on "modern" in lens notes.
- Lens notes that rest on an editor's notes (the "later centuries argued" line): should they name later commentators as such?
- milan-edict `retrieve_when` "when it stopped being illegal": a cue in a participant's words, but it routes that question to 313 when the world's own force record starts the legal end in 311. Possible rewording: "participant asks when Christians were given freedom of worship in law and what changed".
- no-power-but-of-god `divergence_note`: "at Antioch" and "this world holds no other" were not tested by the fixer; the second holds within the ijc records (search above).

## For the build thread: same fault elsewhere

- `ijc.quote.leo-tome-each-form` `retrieve_when` "participant asks what a bishop wrote to settle a dispute about it": not spoken, but it uses "settle" where Entry 43-45 says the Tome "defined". Consider "to define who Christ is".
- No fixer's notes in this set name another record with the same fault.

## What was searched

- `git diff 09aa8fc1 2b2fa4e6` for each of the five changed records; full working-tree reads of all eight records; the eight notes files.
- npnf212 (Leo) lines 5360-5382, 9070-9092, line 41518, `grep -c -i "your clemency"` (30 hits), `grep -w forma`, `grep "forma servi|forma Dei|utraque forma|formam"`.
- npnf214 lines 2404-2426, 3400-3440, 19990-20002, 20093-20140; `grep 161`.
- npnf111 lines 53970-54010, 54085-54105; grep of lines 54000-54120 for "wicked|criminal|bad|unjust|tyrant"; grep for "Antioch".
- anf07 lines 10674-10686 (ch. XLVIII) and 10480-10484 (ch. XXXIV).
- `grep -n "^work:\|ONLY\|only"` in the source records for Chrysostom on Romans, Chalcedon acts, Leo's letters, Lactantius and Nicaea's canons.
- `grep -rn` across records/ijc for the old Session IV and Ep. CIV wording, for "stopped being illegal", for "Romans 13"; `grep -L use_note records/ijc/quote/*.md`.
- Not checked: whether the vendored Chrysostom volume places the Romans homilies at Antioch (short search found nothing either way).

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
