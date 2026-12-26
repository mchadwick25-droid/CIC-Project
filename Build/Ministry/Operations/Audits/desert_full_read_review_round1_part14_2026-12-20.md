# Desert full-read fix pass: independent review, round 1, part 14

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`. Set: five changed quote records and six unchanged quote records.

VERDICT: REVISE. 1 blocking finding, 4 non-blocking findings, 0 dates to restore.

| Record | Sentences changed | Result |
|---|---|---|
| desert.quote.an-old-man-in-the-next-village | 3 (modern_rendering 1, modern_lens_note 2); body cut; status | Pass |
| desert.quote.antony-not-worsted | 4 (modern_lens_note); locus extended; body cut; status | Pass with non-blocking (finding 3) |
| desert.quote.arch-drawn-from-the-centre | 1 (modern_lens_note); body cut; status | Pass |
| desert.quote.christ-worketh-them-not-we | 2 (modern_lens_note); locus extended; body cut; status | Pass with non-blocking (finding 2) |
| desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus | 2 (modern_lens_note); locus extended; body cut | REVISE (finding 1) |

In all five, `text`, `speaker_or_author` and `license` are untouched (the diff shows no line in those fields), no confidence mark changed, and the body is now empty. Four records moved `use_note.status` from reviewed to provisional. The Palladius rubric record has no `use_note` at all (before or after), so there was no status to move; see "For the project lead".

## Findings

### 1. BLOCKING. desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus, `modern_lens_note`

Words (new sentence, with the kept sentence it leans on):
"So the first lines already show that someone gathered and arranged the sayings after the elders spoke them: a seventh-century Syriac compiler arranging fourth-century Egyptian material that had already passed through a fifth-century Greek book. The chain names some of its links, a bishop and the prefect he wrote for."

What the passages say:
- cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 52: "Chapter I: Of Flight From Men, And Of Silent Contemplation, And Of Dwelling Continually In The Cell, [A Work] Which Was Composed By Bishop Palladius For The Prefect Lausus". Line 2722 repeats the credit: "which were composed by the holy and excellent Palladius, Bishop of the City of Helenopolis, & which be wrote to Lausus the Prefect." This is the compiler's own credit. It is a claim, not a fact the record may vouch for.
- cic/texts/palladius_paradise-v1-syriac_budge1907.txt, line 479 (source record desert.source.palladius-paradise-syriac, kind vendored), Budge on this very Second Part: "Though Ânân-Îshô attributes all of them to Palladius, it is very doubtful if more than a few of them were collected by him. Large numbers of them are found in Greek manuscripts of the sixth century".
- cic/texts/palladius_lausiac-history_clarke1918.txt (source record desert.source.palladius-lausiac-history): the name "Arsenius" occurs 0 times (case-insensitive search), and neither does "Sisoes" or "Sarmata". Yet Chapter I, the chapter the heading credits to Palladius, opens with Arsenius (Budge v2, line 54: "WHEN Abbâ Arsenius was in the palace"; line 56: "2. And when Arsenius was living the ascetic life in the monastery") and goes on to Sisoes (saying 4, 8) and Sarmata (saying 9). Palladius's own book does not hold these sayings.

Why: The lens note tells the participant, as settled fact, that this material "had already passed through a fifth-century Greek book", and the new sentence makes the bishop and the prefect named "links" of the chain. The new sentence was meant to fix "named stages", but it keeps the same fault: it takes the compiler's credit as true. The vendored Lausiac History does not contain the opening sayings, and Budge's own introduction calls the credit very doubtful. A participant who asks "who actually wrote these sayings down and when" (a `retrieve_when` line) would be told something the texts do not bear out. The record's whole point is to read the rubric honestly, so the honest reading must include that its credit is doubtful. Calling the prefect a "link" also misstates his part: he is the one the book was written for, not a stage the sayings passed through. Two smaller points in the same sentence: "seventh-century" is a date after the world's window in an emic spoken field (it rests on the vendoring header, line 7, and Budge v1, lines 45 and 105). The rewording below says "later" and moves no date out of a field it was in, so nothing goes to "Dates to restore"; if the project lead rules that the century may be voiced, it can stay.

Minimal fix (replace the two sentences):
"So the first lines already show that someone gathered and arranged the sayings after the elders spoke them. The arranger was a later Syriac compiler. The heading credits the chapter to Bishop Palladius's book for Lausus. But that book does not hold these sayings of Arsenius, so the credit is the compiler's claim, not a sure link."
Keep the last sentence ("What it cannot give is a saying you can date to the man whose name is on it.") as it is.

### 2. NON-BLOCKING. desert.quote.christ-worketh-them-not-we, `modern_lens_note`

Words (new): "The narrator makes the same point about him again at SS84 (see desert.quote.he-healed-by-the-name)."

Passage: cic/texts/npnf204_athanasius-select-works-letters.xml, lines 33320-33322, Vita 84: "So that it was clear to all that it was not he himself who worked, but the Lord who showed mercy by his means and healed the sufferers." The claim is supported.

Why: The sentence carries a record id, a build cross-reference, in a spoken field. In this same set the fixer removed exactly this kind of cross-reference from desert.quote.antony-not-worsted ("see desert.story.antony-tomb-combat's own explicit instruction"), calling it process talk. The two records now differ. Nothing in the sentence is untrue.

Minimal fix: "Athanasius makes the same point later. He says it was not Antony who worked, but the Lord who healed by his means."

### 3. NON-BLOCKING. desert.quote.antony-not-worsted, `modern_lens_note`

Words (new): "The demons' \"shapes of brute beasts\" risks two opposite modern misreadings."

Why: The rewrite kept the word "modern" in an emic record's spoken note. The world brief names "modern" in an emic spoken field as a gate failure. The content of the new note is sound: Vita 23 (lines 31815-31817) "they attempt to strike fear, changing their shapes, taking the forms of women, wild beasts" and Vita 28 (lines 31965-31968) "like actors on the stage changing their shape ... despised as shewing their weakness" support the last two sentences, and both sections lie inside Antony's address to the monks (the heading at line 31640: "His address to monks"). Marked non-blocking because the field is the lens field itself and the build thread's gate pass let it stand; the question is listed for the project lead.

Minimal fix: "The demons' \"shapes of brute beasts\" can be misread today in two opposite ways."

### 4. NON-BLOCKING (second read). desert.quote.arsenius-flee-tace-quiesce, `modern_lens_note`

Words: "\"Flee\" risks a modern misreading as anxious avoidance - running from a problem rather than facing it, the opposite of what contemporary therapeutic language usually recommends. In this world's own idiom it names a disciplined strategy, not evasion, matching the same risk desert.term.anachoresis's own translational note names for \"withdrawal.\""

Why: A record id and a reference to another record's "translational note" sit in a spoken field (the same class as finding 2), and "modern" appears in an emic spoken field (as in finding 3). The claim itself is fair with Budge v2, line 56: "for these are the fundamental causes which prevent a man from committing sin."

Minimal fix: "\"Flee\" can sound today like running from a problem instead of facing it. Here it names a chosen discipline, not escape. The voice gives the reason: these things keep a man from sin."

### 5. NON-BLOCKING (second read). desert.quote.charity-is-the-offspring-of-apatheia, `confidence.divergence_note`

Words: "so his system is the most systematic thing this world produced and the least representative of it."

Why: This is a ranking with no passage behind it. Cassian's Conferences give their own ordered teaching (the world brief notes that Evagrius's scheme is not "the only systematic account", Conference XIV). The fixers treat `divergence_note` as an unspoken confidence field, so this is non-blocking. The same note says the condemnation "shaped what survives and in which language", which is archivist talk; harmless in an unspoken field. The other facts check out: Palladius, Lausiac History 38 (cic/texts/palladius_lausiac-history_clarke1918.txt, line 457) "He was ordained reader by the holy Basil ... Gregory Nazianzea ... ordained him deacon", and line 459 "he lived fourteen years in the place they call Cellia".

Minimal fix: "so his system is one of the most ordered things this world produced, and not typical of it."

## Checks that passed (changed records)

- desert.quote.an-old-man-in-the-next-village. New `modern_rendering` words "Instead, everyone who wanted to take heed to themselves practiced this discipline alone" match Vita 3 (npnf204, lines 31278-31280): "and no monk at all knew of the distant desert; but all who wished to give heed to themselves practised the discipline in solitude near their own village." "Instead" renders "but" fairly. New `modern_lens_note`: "Here the Life of Antony admits that its hero did not invent this way of life" and "he copied a man whose name the Life does not give" match lines 31280-31283 ("an old man who had lived the life of a hermit from his youth up. Antony, after he had seen this man, imitated him in piety"); I read Vita 3-4 (lines 31268-31302) and the man is not named. The limit is said in the Life's terms, not an archivist's. The last sentence ("they go back at least to an unnamed neighbor") does not deny Piamun's telling, so it does not break OG-42.
- desert.quote.antony-not-worsted. New locus lines are right: Vita 23 begins at line 31809 and Vita 28 at line 31925; the quoted phrases sit at lines 31815-31821 and 31962-31968. The rewrite removed the old claim that a literal reading is a misreading, which set the note against Antony's own teaching; the new wording matches the record's `not_for` ("the scene as a neutral factual report of a supernatural event").
- desert.quote.arch-drawn-from-the-centre. New sentence "The vigilance is vigorous, but its shape is constant reference to one point" matches Conference XXIV.6 (npnf211, lines 47382-47386): "the rise and circle of all his thoughts be vigorously restricted to it; viz., to the recollection of God, as when a man ... must constantly draw a line round from its exact centre". The `not_for` line "watchfulness as anxious self-policing or constant strain" still stands beside it. That is not a contradiction: "vigorous" is not "anxious".
- desert.quote.christ-worketh-them-not-we. New wording "the healing points to Christ, not to Antony" is supported by Vita 80 (npnf204, lines 33153-33154: "these signs are sufficient to prove that the faith of Christ alone is the true religion") and lines 33169-33171 ("We are not the doers of these things, but it is Christ who worketh them"). The new locus lines are right.
- desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus. The new locus line 52 is right. "court official" for the prefect is fair with Clarke, Lausiac History, the letter heading "TO LAUSUS THE CHAMBERLAIN" (line 179).
- Removed bodies. All five bodies were build talk (cells, verification process, rationale). No body sentence was a spoken claim, so no over-removal. No "Held claims" in any of the five notes.

## Dates to restore

None. No AD year or span was removed or changed in the five diffs. Every `use_note.years` value stands as before.

## Rulings on the fixers' unsettled items

- desert.quote.an-old-man-in-the-next-village, `use_note.years` {268, 275}: not spoken; dates question for the project lead. Left as is.
- desert.quote.antony-not-worsted, `use_note.years` {356, 362}: same. Left as is.
- desert.quote.arch-drawn-from-the-centre, `use_note.years` {385, 429}: same. Left as is.
- desert.quote.christ-worketh-them-not-we, `use_note.years` {356, 362}: same. Left as is.
- desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus, the lens-note clause "a seventh-century Syriac compiler arranging fourth-century Egyptian material that had already passed through a fifth-century Greek book": the centuries match Budge (v1, line 45: "probably early in the seventh century"; line 105: "the latter half of the sixth and the first half of the seventh century") and the vendoring header; whether to voice them is the dates question. But "had already passed through a fifth-century Greek book" is unsupported, and the vendored texts tell against it (Budge v1, line 479; no Arsenius in the Lausiac History). Ruling: unsupported. See finding 1 for the rewording.
- Second-read records (notes' dates items for charity {385, 399} and "condemned in 553", arsenius {320, 430}, near-kin {385, 429}): unspoken fields; dates question for the project lead.

## Second read of unchanged records

I read these three sentence by sentence: desert.quote.charity-is-the-offspring-of-apatheia (ranking and a late date in the confidence note), desert.quote.antony-on-living-near-kin (a universal in the confidence note and a gloss of a Greek term), desert.quote.arsenius-flee-tace-quiesce (a limit about later writers).

- charity-is-the-offspring-of-apatheia: `text` matches Praktikos 81 (cic/texts/evagrius_praktikos_dysinger.txt, line 497). The rendering, the lens note ("That is a claim about everyone, not only about monks", fair with "exists naturally even in those who have not yet believed in God") and `use_note` are sound. One non-blocking ranking in `divergence_note` (finding 5).
- antony-on-living-near-kin: `text` matches Conference XXIV (npnf211, lines 47573-47587). The lens note's "this world treats as a discipline rather than a misfortune" is fair with Conference XXIV.2 (lines 47221-47223): "this pilgrimage and absence from your kinsfolk, which you ought rather to endure with your heart". The rendering is faithful. The `divergence_note` says "almost all Antony material reaches us" this way, a universal in archivist wording, but in an unspoken field and true of the vendored texts (Athanasius and Cassian), so no finding.
- arsenius-flee-tace-quiesce: `text` matches Budge v2, line 56; the `not_for` line on saying 1 is right (line 54). The limit that the triad is "the form later writers give" holds: the Latin "Fuge, tace, quiesce" appears in a later writer's citation (cic/texts/theodore-studite_opera-omnia-pg99-grc-lat_migne1860.txt, line 72007), and the body cites Peter of Damascus and others in vendored files. One non-blocking spoken-field fault (finding 4).

## For the build thread: same fault elsewhere

- desert.quote.arsenius-flee-tace-quiesce, `modern_lens_note`: carries a record id ("desert.term.anachoresis's own translational note"), the class removed from desert.quote.antony-not-worsted. Listed as finding 4.
- A search of every `modern_lens_note` in records/desert/quote/ for a "see desert." cross-reference found only desert.quote.christ-worketh-them-not-we (finding 2). The fixers' notes in this set name no other record with the same fault.

## For the project lead

- Whether the word "modern" in `modern_lens_note` of an emic record counts as the gate failure the world brief names. Findings 3 and 4 depend on it. If the lens field is exempt, both drop.
- Whether a century after the world's window ("seventh-century") may be voiced when only an editor gives it. Finding 1's rewording avoids the question.
- desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus has no `use_note` block, so its spoken-field change could not be marked provisional. It has had none since before this pass.
- The dates question for every `use_note.years` above.

## What was searched

- `git diff` base to HEAD for each of the five changed records and each of the six unchanged ones (the six show no change).
- The five fixer notes and the three second-read notes in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/.
- cic/texts/npnf204_athanasius-select-works-letters.xml: Vita 3-4 (lines 31268-31302), 9-10 (31490-31512), 16 opening (31640-31652), 23 (31809-31824), 28 (31925-31970), 80 (33148-33175), 84 (33314-33326); section heads at 31700-31980.
- cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml: Conference XXIV.2 (47216-47226), XXIV.6 (47372-47395), the Antony anecdote (47183-47189, 47568-47590).
- cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt: header (1-40), lines 50, 52, 54, 56, 2722; searched for Anan, Palladius, Lausus, Greek.
- cic/texts/palladius_paradise-v1-syriac_budge1907.txt: header, lines 45, 105, 479; searched for Anan-Isho, Sayings, Greek, seventh.
- cic/texts/palladius_lausiac-history_clarke1918.txt: searched for Arsenius, Sisoes, Sarmata (no hits) and Evagrius; read lines 160-180 and chapter 38 (453-459).
- cic/texts/evagrius_praktikos_dysinger.txt, line 497.
- All of cic/texts/ for "fuge, tace", the Greek triad, and xeniteia; source records desert.source.palladius-paradise-syriac, desert.source.palladius-lausiac-history, desert.source.apophthegmata-patrum (all kind vendored).
- records/desert/quote/ lens notes for record-id cross-references; records/desert for other tellings of the Palladius credit (none).
- Could not check: nothing in this set needed an unvendored book.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
