# Desert full-read fix pass: independent review, round 1, part 3 (term records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`.

VERDICT: REVISE. 5 blocking (1 contradiction, 4 uses of "modern" in emic spoken fields), 8 non-blocking. 0 dates to restore. 9 changed records read. The unchanged list was empty, so there was no second read.

## Records reviewed

| Record | Sentences changed (approx.) | Result |
|---|---|---|
| desert.term.anachoresis | 10 (plain, quick, means, personal 1, translational 1, evidential 5) | Blocking: "modern" (F2). Non-blocking: F9. |
| desert.term.antirrhesis | 11 (informational 5, evidential 3, not_for 2, prefer_instead 1) | Non-blocking: F6. |
| desert.term.apatheia | 13 (plain, means, informational 5, evidential 4, translational 1, not_for 1) | Blocking: F1. |
| desert.term.apophthegma | 10 (plain 2, means, informational 3, evidential 3, translational 1) | Blocking: "modern" (F3). Non-blocking: F10. |
| desert.term.apotage | 5 (informational 3, evidential 2) | Blocking: "modern" (F4). Non-blocking: F7. |
| desert.term.cheironaxia | 7 (informational 3, evidential 4) | Non-blocking: F8, F9. |
| desert.term.diakrisis | 8 (informational 4, evidential 2, means, one not_for line removed) | Non-blocking: F11. |
| desert.term.geron-abba-amma | 12 (plain, quick, informational 4, evidential 4, translational 2) | Blocking: "modern" (F5). Non-blocking: F13. |
| desert.term.hesychia | 3 (evidential) | Non-blocking: F12. |

Front matter in all nine: no confidence mark changed. `use_note.status` is provisional. The body is empty. `use_note.means` is one sentence. `not_for` has three lines or fewer. All added `sources` entries (athanasius-vita-antonii, apophthegmata-patrum, palladius-lausiac-history, cassian-conferences, cassian-institutes, socrates-historia-ecclesiastica) point to source records of kind `vendored` that name a vendored file. No unvendored-kind entry was added or removed.

## Findings

### F1. BLOCKING. desert.term.apatheia, `senses.informational`
Words: "This staged scheme is his own teaching, given while he lived at the Cells."

The passage the record itself cites says the opposite. In `cic/texts/evagrius_praktikos_dysinger.txt`, prologue 8 (lines 158-161), Evagrius gives the ladder as the fathers' words: "The habit, then is like a symbol which summarizes [these] things. And these are the words the fathers always say to them: [when conferring it] : "Faith, o [my] child is steadied by the fear of God ... from these is born apatheia [dispassion], which brings into being love. Love is the door to knowledge of nature". Prologue 9 (line 165) adds: "not [merely] what I have heard or seen, but what I have also been taught by [the elders] to say to others." The record's own linked quote, desert.quote.the-ladder-from-faith-to-love, says in `use_note.means`: "Evagrius's Praktikos gives words the fathers always say". So the new sentence contradicts its source and a linked record. It also adds a specific. No vendored passage says where the Praktikos was written. Palladius ch. XXXVIII.10 (`cic/texts/palladius_lausiac-history_clarke1918.txt`, line 459) says he "lived fourteen years in the place they call Cellia" and "composed three holy books for monks, called Antirrhetica". It names those books, not the Praktikos.

Minimal fix: "Evagrius gives this ladder as the words the fathers say when they give a monk his habit. He set it in order in his Praktikos." Keep the next two sentences, about Palladius and Amoun, as they are. For the same reason, `use_note.not_for` line 2 ("Presenting Evagrius's staged scheme as the whole movement's teaching") should become: "Presenting Evagrius's ordered system as the whole movement's teaching, when he gives the ladder as the fathers' words."

### F2. BLOCKING (gate rule). desert.term.anachoresis, `senses.translational`
Words: "'Withdrawal' or 'retreat' in the modern sense, a break to recharge or an escape from duty, reverses the meaning."

The brief makes "modern" in an emic spoken field a gate failure. The fixer left it because "the gates passed it". Fix: "'Withdrawal' or 'retreat' as people use the words today, a break to recharge or an escape from duty, reverses the meaning."

### F3. BLOCKING (gate rule). desert.term.apophthegma, `senses.translational`
Words: "Not a quote in the modern shareable sense."

Same rule. Fix: "Not a quote to be shared as people share quotes today."

### F4. BLOCKING (gate rule). desert.term.apotage, `senses.translational`
Words: "The modern picture is one big gesture."

Same rule. Fix: "The picture people have today is one big gesture."

### F5. BLOCKING (gate rule). desert.term.geron-abba-amma, `senses.translational`
Words: "Not a mentor, coach, or counselor in the modern sense, and not an office anyone appointed."

Same rule. The fixer changed "A modern hearer" in the same field to "A hearer today" for this rule but left this sentence. Fix: "Not a mentor, coach, or counselor as people use those words today, and not an office anyone appointed."

### F6. NON-BLOCKING. desert.term.antirrhesis, `senses.informational`
Words: "It pairs verses with thoughts under his eight headings."

"His" makes the eight headings Evagrius's alone. Cassian, Conference V.18 (`cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`, lines 30915-30917), has Abbot Serapion say: "Everybody is perfectly agreed that there are eight principal faults which affect a monk." Socrates IV.23 (npnf202, lines 13541-13544) gives only "distributed into eight parts, according to the number of the arguments." Fix: "It pairs verses with thoughts under eight headings." The next sentence ("The handbook and its eight parts are his own") is true of the book and can stay. Optional: Palladius ch. XXXVIII.10 (line 459) is a second vendored witness to the book: "composed three holy books for monks, called Antirrhetica, in which he taught the arts to be used against demons."

Every other changed sentence in this record checks out. The quoted span matches npnf202 lines 13542-13544 exactly. Praktikos 42 (line 350) says "first speak some words with anger to the one pressuring you", and the record makes no claim about scripture there. Antony answers with psalms at Vita SS6 and SS9 (npnf204, lines 31386-31389 and 31479-31480). In his own address (SS39-40, npnf204 line 32229) he says "I sang psalms against him".

### F7. NON-BLOCKING. desert.term.apotage, `senses.evidential`
(a) Words: "the Life records him giving away his inherited land". "Records" is archivist talk in a changed field. The wording is old, but the field changed. Fix: "the Life tells of him giving away his inherited land".

(b) Words: "and was then searched for any coin kept from his former goods". Cassian, Institutes IV.3 (npnf211, lines 18584-18586) says "they enquire with the utmost care whether he is contaminated by a single coin from his former possessions clinging to him." "Searched" says more than "enquire". Fix: "and they then asked with great care whether he still kept any coin from his former goods."

The other new sentences hold. The ten days at the gate are at lines 18575-18577. The Tabenna and Egyptian frame is at IV.1 (lines 18522-18531). The needle rule is in the Ethiopic rules (`pachomius_rules-ethiopic_schodde1885.txt`, line 222): "if there is any one who accumulates a possession, even to a needle, without his teacher knowing it".

### F8. NON-BLOCKING. desert.term.cheironaxia, `senses.informational`
Words: "It paid for alms beyond the settlements".

This is true, but the record's sources do not carry the passage. Vita SS3 says only "part he gave to the needy". The support is Cassian, Institutes X.22 (npnf211, lines 24156-24192): "collect an enormous store of provisions and food, and distribute it in the parts of Libya which suffer from famine and barrenness, and also in the cities, to those who are pining away in the squalor of prison". Fix: add a cassian-institutes source entry with the locus "Book X.22 (alms to Libya and to prisons; lines 24156-24192)".

### F9. NON-BLOCKING. desert.term.anachoresis and desert.term.cheironaxia, `use_note.not_for` (consistency)
Words: "Treating the life of a rival community as representative of this world's mainstream" (anachoresis) and "Treating a rival community's business as describing practice at Nitria, Kellia, or Scetis" (cheironaxia).

The Melitian sentences these lines guarded have been taken out of the spoken fields, so the lines no longer point to anything in the record. They are not wrong. Keep them as guards, or cut them.

### F10. NON-BLOCKING. desert.term.apophthegma, `senses.informational`
Words: "an elder's word, given orally to a specific disciple's specific need".

`plain_meaning`, `use_note.means` and `senses.translational` were changed to "often given to one person". This clause in the same record still states it as always true. Many sayings are general maxims, for example the "used to say" sayings at Budge lines 604 and 926. Fix: "an elder's word, often given orally to one disciple's need".

### F11. NON-BLOCKING. desert.term.diakrisis, `senses.evidential`
Words: "an eager newcomer asks an elder for an extreme practice and is redirected toward something more moderate".

This sentence is unchanged, inside a changed field. The fixer cites three sayings, and none has a newcomer. At Budge line 232, Agathon questions his own disciples. At line 260, Abba Joseph asks Poemen about fasting. At line 966, "an old man ... who performed many ascetic labours" comes to Ammon. The pattern holds. The "newcomer" detail does not. Fix: "a monk asks an elder about a hard practice and is turned toward a more modest one".

The changed sentences hold. Conference II.4 (npnf211, lines 27341-27346) says "it is discretion which leads a fearless monk by fixed stages to God ... For discretion is the mother of all virtues, as well as their guardian and regulator", with Abbot Moses speaking (Conference II is his). Questions and Answers no. 31 (Budge line 1436) says "By means of these certainly when they are mingled with discretion". The not_for line on "mother of all virtues" was rightly removed as a false limit.

### F12. NON-BLOCKING. desert.term.hesychia, `senses.evidential`
Words: "In our own time it is not yet a system: the later Byzantine hesychast method does not belong here."

A hearer could take "not yet a system" to mean that no set practice of quiet prayer was taught at all. Cassian, Conference X.10 (npnf211, lines 36334-36343), gives exactly such a practice: "This formula then shall be proposed to you of this system, which you want, and of prayer ... as this was delivered to us by a few of those who were left of the oldest fathers ... 'O God, make speed to save me'". It is a practice of unceasing prayer, not one named as stillness. So the sentence is not false, but it is loose. Fix: "The later Byzantine hesychast method does not belong to our time. Cassian does pass on a short verse the oldest fathers gave for unceasing prayer."

The other new sentences hold. Vita SS49 (npnf204, lines 32445-32453) says "But if you wish really to be in quiet, depart now into the inner desert." Budge no. 2 (line 56) says "Arsenius, flee, keep silence, and lead a life of silent contemplation". The record puts no quotation marks on either.

### F13. NON-BLOCKING. desert.term.geron-abba-amma, `sources` (apophthegmata-patrum locus)
Words: "the collection's entire organizing structure; in the vendored Syriac, sayings set in thematic chapters under elders' names".

This is not spoken, but it pulls against the corrected evidential sense. The vendored Syriac is arranged by theme (Budge chapter headings from line 52, for example "Chapter I: Of Flight From Men..."). The elders' names are in the sayings, not in the arrangement. Fix: "the address throughout the sayings; in the vendored Syriac, fourteen chapters set by theme, each saying naming its elder or 'an old man'".

The spoken changes hold. Mother Sarah is in Budge at lines 604, 620, 926, 1210, 1524 and 2438. Amma Talis is in Palladius ch. LIX (line 571). Syncletica and Theodora: I searched all fifteen vendored files this world's source records name. "Syncletic" occurs only in a Latin note in npnf211 (line 22163), on another matter. Palladius line 477 names "Theodora the wife of the tribune", who is not the amma of the sayings. Holding both was right.

## Checks with no finding (changed sentences confirmed)

- anachoresis `senses.evidential`: Palladius ch. VII.2-5 (line 225) says "There are seven bakeries in the mountain", "In this mountain there also live doctors and confectioners. And they use wine and wine is on sale.", and "All these men work with their hands at linen-manufacture, so that all are self-supporting." The Budge market sayings are at lines 858, 860 and 914. "Their telling also tempers the talk of flight" is fair, since flight is given in no. 659 (line 2854). The personal "harder kind of engagement" stands on no. 667 (line 2870). The martyrdom line is Antony alone, per Vita SS47 (npnf204, lines 32397-32399), which keeps OG-51.
- apatheia, all other changed sentences: "flower" is Praktikos 81 (line 497), "apatheia is the flower of the ascetical life". The Kingdom of Heaven is ch. 2 (line 174). Amoun and his wife are "both having attained impassivity" (Palladius line 231). Palladius uses "impassivity" of others too (lines 187, 251, 451), which supports "The word itself reaches wider." Cassian and Abbot Moses are at Conference I.4 (lines 26109-26112). The false limit "no English of them can be quoted here directly" was rightly removed.
- apophthegma: the Antony address is Vita SS16 (lines 31643-31645), "all the monks had assembled to him and asked to hear words from him". The thematic order is in Budge from line 52. "After our own days, later tellers wrote them down" keeps the old timing ("after this world's own close"), so it is not a date change.
- cheironaxia `senses.evidential`: Vita SS3 (lines 31288-31291) says "part he spent on bread and part he gave to the needy". Budge no. 89 (line 234) says "pass the whole week in plaiting palm leaves and twisting ropes".

## Over-removal check of held claims

- anachoresis and cheironaxia (the Kellia excavations, the Nepheros letters, Goehring): none of these is vendored. I searched Bell 1924 (`bell_jews-christians-egypt-meletian-papyri_1924.txt`) for sell, sold, trade, merchant and market. I found buying of wheat and loaves (lines 4745-4758), a sale to a Meletian priest (line 3395) and creditors (lines 5438, 5585). I found no passage on monks living by their handiwork. The Nepheros archive is a different archive from Bell's. No over-removal.
- antirrhesis ("modeled on Jesus answering the tempter"): Cassian, Conference V.6 (lines 30286-30295) says only "teach us how we ought to vanquish the tempter". It says nothing of answering from scripture. The Vita discourse (SS26, from line 31887) has the Lord silencing demons, not answering the tempter with a verse. The hold stands. On "survives chiefly in Syriac and Armenian": no vendored text says so. The hold stands.
- apatheia (Rubenson and Gould contest): both are unvendored, and the contest is still guarded in `not_for` line 3 and in desert.contested.antony-literacy. The hold stands.
- apophthegma ("unnamed editors ... from all three strands"): this rests on editor apparatus, and the Budge file header names the compiler. The hold stands.
- apotage ("without comparable paperwork"): no passage. The hold stands.
- diakrisis ("regardless of settlement"): no passage shows the spread by settlement. The hold stands.
- geron-abba-amma (Syncletica, Theodora; "coexisted unresolved"): see F13. The hold stands.

## Dates to restore

None. No AD year or span was removed or changed in the nine diffs. Every `use_note.years` is unchanged. Apophthegma's "after this world's own close" became "After our own days" (same timing). Diakrisis keeps "writing decades later".

## Rulings on the fixers' unsettled items

- anachoresis, `senses.translational` "in the modern sense" (left because the gates passed it): a gate failure under this brief. See F2.
- apophthegma, `senses.translational` "in the modern shareable sense": a gate failure. See F3.
- apophthegma, `senses.evidential` "After our own days, later tellers wrote them down": fair. The thematic arrangement in Budge shows a later ordering hand. The timing rests on the standard dating, so it stays as it is under the dates rule.
- apotage, `senses.translational` "The modern picture is one big gesture": a gate failure. See F4.
- geron-abba-amma, `senses.translational` "in the modern sense": a gate failure. See F5.
- diakrisis, `senses.evidential` "writing decades later": fair. Cassian's preface to the Institutes (npnf211, lines 16521-16523) sets the work in Gaul as "a new establishment in the West". The span rests on chronology, so it stays under the dates rule.
- hesychia, `use_note.not_for` line 2 and `claim_guards` ("a method of prayer that none of our writings give"): supported as worded. Cassian's verse (Conference X.10) is a method our writings do give, so the guard does not forbid voicing it. It forbids only supplying a method not given. No change is needed. The related evidential sentence is F12.
- cheironaxia, possible support in Bell 1924: no supporting passage found (see the over-removal check). The hold stands.
- anachoresis, apatheia, apophthegma, apotage, cheironaxia (source record kind of the unvendored entries left under the waiver), and every record (`use_note.years` left): policy matters. See "For the project lead".

## Second read of unchanged records

The unchanged list (`desert_R3_unchanged.txt`) was empty. No unchanged record was assigned, so none was read.

## For the project lead

- Four translational senses in this set still say "modern" (F2 to F5). The fixers left them because the build's gate passed them, while this brief calls the word a gate failure in emic fields. Please say which rule governs a contrast phrase like "in the modern sense".
- The DATES question is still open. `use_note.years` in all nine records rests on the standard chronology, and the fixers left them as they were.
- Unvendored-kind entries remain under the waiver in `sources` with no spoken sentence now resting on them: anachoresis (kellia-excavations, nepheros-archive, goehring-ascetics), cheironaxia (the same three), apatheia (rubenson-letters, gould-desert-fathers), apophthegma (burton-christie-word) and apotage (rousseau-pachomius). Whether entries that now support nothing should stay is a policy choice.
- `senses.evidential` is in every changed record here. Whether that field is spoken is your open question, and I did not argue it.

## For the build thread: same fault elsewhere

The fixers' notes for these nine records name no other record with the same fault. Related to F1: any record that calls the faith-to-love ladder Evagrius's own teaching would contradict Praktikos prologue 8, as apatheia now does. desert.quote.the-ladder-from-faith-to-love itself is correct. I did not search other records, because they are outside this set.

## What was searched

- Diffs base to HEAD for all nine records. The working-tree records were read whole, and so were the nine notes files in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/`.
- `/home/claude/work/p2/REVIEW_FULL_DESERT.md` and `/home/claude/work/p2/WORLD_desert.md`. The source records in `records/desert/source/` were read to map each one's kind and vendored file.
- Passages read at their lines: Praktikos prologue 8-9, chs. 2, 42-43, 81, 83-84 (`evagrius_praktikos_dysinger.txt`). Vita SS3, 6, 9, 13, 16, 25-26, 39-40, 47, 49 (`npnf204`). Socrates IV.23 (`npnf202`, lines 13530-13560). Cassian, Institutes IV.1, IV.3-4, X.22, Conferences I.4, II.4, V.2, V.6, V.18, X.10 (`npnf211`). Palladius prologue and chs. VII, VIII, XXXVIII, LIX (`palladius_lausiac-history_clarke1918.txt`). Budge vol. II lines 40-75, 104, 232, 234, 260, 604, 620, 858, 860, 914, 926, 966, 1210, 1436, 1524, 1774, 2438, 2816, 2854, 2870. The Ethiopic Pachomian rules, lines 215-225. Bell 1924, lines 4745-4758, and keyword hits.
- Keyword searches: "syncletic" and "Theodora" across all fifteen vendored files the world's source records name. "impassiv" in Palladius. Sell, sold, trade, merchant and market in Bell. "Eight principal" in npnf211. Prison and Libya in Cassian's Institutes. Answering and scripture terms across the Vita. "It is written" across npnf211. Record-talk words and "modern" or "scholar" across the spoken fields of all nine records.
- Not run: no model calls, no engine CLI, no network, and no repo changes other than this file.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
