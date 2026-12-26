# Desert full-read fix pass: independent review, round 1, part 15

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`. Set: 11 changed quote records, 0 unchanged records.

VERDICT: REVISE (1 blocking, 2 non-blocking; 0 dates to restore)

## Records

| Record | Sentences changed | Result |
|---|---|---|
| desert.quote.discretion-greatest-prize | 3 (rendering 1, lens note 2) plus locus | Pass |
| desert.quote.eight-principal-faults | 1 removed (lens note) | Revise (finding 1, a kept not_for line) |
| desert.quote.equal-measure-of-strength | 2 (lens note) plus locus | Pass |
| desert.quote.ethiopic-rule-eat-and-drink | 1 (lens note) | Pass |
| desert.quote.for-thirty-two-years-i-touched-no-fruit | 3 (lens note) plus locus | Pass |
| desert.quote.god-is-not-a-body | 3 (lens note) plus a new source entry | Pass |
| desert.quote.good-good-i-dont-mind | 1 (rendering) | Pass with non-blocking (finding 2) |
| desert.quote.grace-and-free-will-in-harmony | 3 (rendering, lens note, not_for) plus a new source entry | Pass |
| desert.quote.he-healed-by-the-name | 1 (lens note) plus locus | Pass |
| desert.quote.he-longed-to-suffer-martyrdom | 3 (rendering, lens note 2) | Pass |
| desert.quote.he-puts-into-us-the-beginnings | 3 (lens note 2, not_for) plus a new source entry | Pass with non-blocking (finding 3) |

Front matter, all 11: no confidence field changed; `use_note.status` is provisional in each; body is empty in each; `text`, `speaker_or_author` and `license` are untouched in each (no diff line touches them); each `use_note.means` is one sentence; no `not_for` list has more than four lines.

## Findings

1. BLOCKING. desert.quote.eight-principal-faults, `use_note.not_for` line 1: "the scheme as Cassian's or Serapion's invention, when it is Evagrian and Cassian leaves its author unnamed". The line tells the eight as Evagrius's scheme, an origin no vendored text gives. In the same Conference Serapion says the eight are common teaching: cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 30914-30916, Conference V ch. XVIII: "Serapion: Everybody is perfectly agreed that there are eight principal faults which affect a monk." Evagrius gives the same eight (cic/texts/evagrius_praktikos_dysinger.txt, lines 187-197, Praktikos [6]) but nowhere claims to have made the list. "Cassian leaves its author unnamed" also assumes a single author. The fixer checked only that Cassian never names Evagrius (true: I found "Evagri" in npnf211 only at lines 4667, 4732, 11282, 12839, 49068, all outside the Cassian division). This is the matter the world brief lists: the eight thoughts are not Evagrius's alone. Minimal fix: "the scheme as Cassian's or Serapion's own invention, when Serapion says all agree on the eight and Evagrius gives the same list".

2. NON-BLOCKING. desert.quote.good-good-i-dont-mind, `modern_lens_note`, last sentence: "Whether that is holiness, shock, or a story shaped for its ending is not something the source lets a reader settle, and this record does not settle it either." "The source" and "this record" are build talk. The same pass removed the same kind of words from sibling lens notes ("in the record's own text field" and "the reason the record exists" in desert.quote.god-is-not-a-body; "Both halves of that are the evidence" in desert.quote.equal-measure-of-strength). The claim itself is fair: cic/texts/palladius_lausiac-history_clarke1918.txt, line 355: "And laughing discreetly he called to them". Minimal fix: "Palladius does not say whether that is holiness, shock, or a story shaped for its ending. We leave it open too."

3. NON-BLOCKING. desert.quote.he-puts-into-us-the-beginnings, `modern_lens_note`, sentence 1: "Not a doctrine of irresistible grace: a list of different ways God was seen to act on different people". The words are kept from before and the "not a system" point is fair, but the same sentence of Chaeremon goes on that God "draws others who are unwilling and resisting, and forces them to a good will" (cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 38588-38590), and the quotation itself has God save men "even against their will" (line 38585). A listener could hear the lens note as saying God never overcomes resistance. Minimal fix: "Not a system of irresistible grace, though Chaeremon says God sometimes draws the unwilling and forces them to a good will. It is a list of different ways God was seen to act on different people."

## Checks that passed (changed and added sentences)

- discretion-greatest-prize. Lens note "the gift Paul names among the gifts of the Spirit, the discerning of spirits": npnf211 lines 27172-27177, "reckoned among the noblest gifts of the Spirit by the Apostle ... to another the discerning of spirits." "Our elders teach that thoughts come from three places: from God, from the devil, and from ourselves": npnf211 lines 26805-26807, Conference I ch. XIX (Moses again): "there are three origins of our thoughts, i.e., from God, from the devil, and from ourselves." Rendering now matches line 27180. Held "diakrisis": I searched the world's vendored files the fixer names and found no use of the term; the Greek hits in other `cic/texts/` files are in works with no desert source record. Removal warranted, and the new wording is richer, not thinner.
- eight-principal-faults. Removed "This list, through Gregory the Great, becomes the seven deadly sins": outside the window; npnf211 has it only in editor's notes (fixer's lines 12274, 24669, 26305). Removal warranted.
- equal-measure-of-strength. Budge vol. 1 (cic/texts/palladius_paradise-v1-syriac_budge1907.txt): line 833 "Chapter iij. The History of the Virgin Potamiaena", line 847 "Chapter v. The History of the Maiden Alexandra", line 1061 "Chapter xxx: Of the Blessed Woman Thais or Thaisis", line 1115 "Chapter xxxv: The Triumphant Deeds and Exploits and Histories of Holy Women". The new sentence is true and drops the old "after thirty-four chapters of men", which these lines contradict. This now agrees with the world brief: women do not first arrive at chapter thirty-five.
- ethiopic-rule-eat-and-drink. New "it lets both fasting and eating stand, and fits each man's work to the measure of his eating": cic/texts/pachomius_rules-ethiopic_schodde1885.txt, line 174: "according to the measure of their eating give them their work. And prohibit neither fasting nor eating". Held "competitive fasting as a route to standing": no passage says so. Removal warranted.
- for-thirty-two-years-i-touched-no-fruit. Clarke line 495: section 3 "From the time that I was initiated and born again until to-day"; section 2 "he abode in one monastery for forty years"; further first-hand marks "He said:" and "And he said this:". All three new sentences hold.
- god-is-not-a-body. New sentence on the old monk: npnf211 lines 36010-36054, Conference X ch. III: "a man of long-standing strictness of life"; "they have taken away my God from me, and I have now none to lay hold of; and whom to worship and address I know not." "long strict in his life" and "brought to see this" are fair. Held "forty years": no span of years is given for Sarapion. Removal warranted. New Cassian source entry: `desert.source.cassian-conferences` is `kind: vendored`, edition npnf211.
- good-good-i-dont-mind. "For a very long time" matches line 355 "for a very long while".
- grace-and-free-will-in-harmony. Rendering now matches npnf211 lines 38028-38030 ("seem opposed to each other, but really are in harmony"). New lens sentence and not_for line: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 43662-43671, Gennadius ch. LXXXV: "I regard as his also an anonymous book against certain works of Cassianus ... some of the opinions of Cassian and Prosper on the grace of God and on free will are at variance with one another." Voiced as later tellers: right. `desert.source.jerome-de-viris` is `kind: vendored`, edition npnf203. Held "Augustine's followers ... later went against it": rests on editor's notes only; Gennadius says the church finds Cassian's works "salutary". Removal warranted.
- he-healed-by-the-name. Section 80 is right: the numeral "80." stands at npnf204 line 33153, and lines 33169-33171 read "We are not the doers of these things, but it is Christ who worketh them by means of those who believe on Him." The paraphrase is fair.
- he-longed-to-suffer-martyrdom. npnf204 lines 32370-32383. "so instead" removed: the sentence gives no cause, right. New ellipsis note: the first ellipsis drops the judgment hall work, the martyrs he "received and brought on their way", and the judge's order "that no monk should appear in the judgment hall, nor remain at all in the city"; "his work in the judgment hall" fairly covers the first two. Held "the refusal to volunteer is the tradition's own line": only the Defence of his Flight argues it, and no desert source record covers that work. Removal warranted. The record keeps the martyrdom link to Antony alone (OG-51 kept).
- he-puts-into-us-the-beginnings. Removed "not one of cooperation either": contradicted by lines 38588-38589 ("assists some who are already willing and running") and ch. XI. Quoted span "led not by chattering words but by experience" matches lines 38571-38572 exactly. New not_for: Gennadius as above.

Consistency in the set: the two Chaeremon records now give Prosper's dispute in the same words and no longer contradict each other on cooperation. He-healed and its sibling desert.quote.christ-worketh-them-not-we agree. Discretion (three origins of thoughts) and eight-faults (thoughts that arrive) do not clash. No event is told two ways.

## Dates to restore

None. No AD year or span was removed or changed in this set. "In 399" (god-is-not-a-body), "303-311" (he-longed locus and years) and every `use_note.years` stand as before.

## Rulings on the fixers' unsettled items

- equal-measure-of-strength, divergence_note "in religious houses for women the key is customarily taken away" (not spoken): supported. Budge vol. 1, line 1129: "the key was never taken away from any one of them, as is customary in other religious houses for women".
- ethiopic-rule-eat-and-drink, divergence_note "the Coptic ... does not survive for this passage" (not spoken): could not check; no Coptic text is vendored. Policy, for the project lead.
- good-good-i-dont-mind, lens note archive wording: a spoken-field wording fault, not untrue. Ruled in finding 2 with a rewording.
- grace-and-free-will-in-harmony and he-puts-into-us-the-beginnings, divergence_note "against Augustine's followers" and "the NPNF edition's own apparatus" (not spoken): rests on editor's notes; Gennadius is the only ancient witness to the dispute. Not a spoken sentence; for the project lead.
- he-longed-to-suffer-martyrdom, a possible source record for Athanasius, Defence of his Flight (npnf204, near line 37345): policy, for the project lead.
- Dates (god-is-not-a-body "In 399", "398", years 398-400; grace and he-puts years 426-429; he-healed years 356-362; he-longed "303-311"): kept under the dates rule; for the project lead.

## Second read of unchanged records

None. The unchanged list for this part is empty.

## For the project lead

- The dates listed above rest on editor's notes or standard chronology (for example npnf211 lines 35966-35968 for 399; npnf204 lines 32366-32367 for 303-311).
- Whether `modern_lens_note` counts as an emic spoken field for the "modern" gate. Several lens notes in this set say "A modern reader" (equal-measure, ethiopic, god-is-not-a-body) or "the modern autonomy question" (grace). I did not count these as findings.
- desert.quote.eight-principal-faults, divergence_note (not spoken): "Cassian never names Evagrius - he had good reason not to ... an act of concealment about where it came from." The motive rests on no vendored text, and it carries the same Evagrius-as-author framing as finding 1.
- desert.quote.for-thirty-two-years-i-touched-no-fruit: Clarke prints ch. XLV inside square brackets (line 495), and Clarke's note 275 (line 1189) says bracketed passages there translate "Butler's Greek text, which is here a critical reconstruction." I could not confirm which chapters note 275 covers. If it covers XLV, "Palladius's own report" in the divergence_note may need a qualifier.

## For the build thread: same fault elsewhere

- The fixers' notes name the editor-based "against Augustine's followers" framing in the divergence_note of both desert.quote.grace-and-free-will-in-harmony and desert.quote.he-puts-into-us-the-beginnings (both in this set; not spoken).

## What was searched

- Diffs of all 11 records between base and HEAD; each record read whole; each notes file read.
- npnf211 (Cassian): Conference I ch. XIX (26800-26810); II ch. I (27170-27190); V ch. II (30128-30138) and ch. XVIII (30912-30920); X ch. II-III (35955-36060); XIII ch. XI (38020-38032) and ch. XVIII (38560-38595); grep for "eight principal", "all agree", "evagri".
- npnf203 Gennadius ch. LXXXV (43655-43672); source records desert.source.jerome-de-viris, desert.source.cassian-conferences, desert.source.evagrius-praktikos (kind and edition).
- evagrius_praktikos_dysinger.txt [6] and [12] (185-219).
- palladius_paradise-v1-syriac_budge1907.txt lines 833, 847, 1061, 1081, 1111-1119, and grep for "key" (1129).
- palladius_lausiac-history_clarke1918.txt lines 355, 495, and grep for "brackets" (1065, 1189).
- pachomius_rules-ethiopic_schodde1885.txt lines 154, 168-174.
- npnf204 (Life of Antony) lines 32360-32390, 33114-33172, 33318-33324.
- All of `cic/texts/` for "diakrisis", "diacrisis" and the Greek spelling.
- Each record's text for record-talk words and the "modern" gate.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
