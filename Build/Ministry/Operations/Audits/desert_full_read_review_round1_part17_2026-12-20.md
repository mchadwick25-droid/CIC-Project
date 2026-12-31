# Desert full-read fix pass: independent review, round 1, part 17

Reviewer: independent Opus review, round 1

Date: 2026-12-20. Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`.

VERDICT: REVISE (1 blocking, 2 non-blocking; 0 dates to restore)

## Records reviewed

All nine changed records are quote records. For every one, the diff shows `text`, `speaker_or_author` and `license` untouched. No confidence mark was changed. `use_note.status` is now `provisional` in all nine. `use_note.means` is one sentence and `not_for` has four lines or fewer in all nine. Eight bodies are empty. `desert.quote.so-perfectly-silent` keeps a one-sentence citation body (file and line), which the brief allows for quote records.

| Record | Sentences changed (notes) | Result |
|---|---|---|
| desert.quote.piamon-judge-of-the-earth | 2 | Pass |
| desert.quote.rule-for-the-weak | 2 | Pass |
| desert.quote.sin-and-grace-in-one-soul | 2 | Pass |
| desert.quote.so-perfectly-silent | 2 | Pass |
| desert.quote.talida-key-never-taken | 4 | Pass |
| desert.quote.taor-not-compelled-to-market | 1 | Pass with non-blocking (finding 3) |
| desert.quote.the-coming-of-christ-made-thee-weak | 1 | Pass |
| desert.quote.the-deeds-of-christ-prove-him | 3 | Pass |
| desert.quote.the-eight-generic-thoughts | 3 | Revise (finding 1, blocking; finding 2, non-blocking) |

## Findings

1. BLOCKING. `desert.quote.the-eight-generic-thoughts`, `use_note.not_for` line 2: "what all desert monks taught, when this is the scheme of one learned teacher, Evagrius". The reason clause tells the eight as one man's scheme. Cassian has Abbot Serapion say the opposite. cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, Conference V.2, lines 30132-30137: "There are eight principal faults which attack mankind; viz., first gastrimargia, which means gluttony, secondly fornication ..."; Conference V.18, line 30916: "Serapion: Everybody is perfectly agreed that there are eight principal faults which affect a monk." Both books have source records in this world (desert.source.cassian-conferences). The brief names this matter: the eight thoughts are not Evagrius's alone. What is Evagrius's own is his wording and order (Praktikos ch. 6, evagrius_praktikos_dysinger.txt lines 188-197, has sadness fourth and anger fifth; Cassian has anger fourth and dejection fifth). The old line ("least typical author") was rightly changed, but the new reason adds a false limit on the scheme. Minimal fix: "what all desert monks taught, when this is Evagrius's own wording and order of the eight".

2. NON-BLOCKING. `desert.quote.the-eight-generic-thoughts`, `modern_lens_note`: "'acedia' is left in its Greek form here." Dysinger prints "sixth acedia;" (evagrius_praktikos_dysinger.txt line 194). "acedia" is the Latin spelling of the Greek word, not its Greek form. The fixer was right to drop the unshown reason ("because no English word carries it"). Minimal fix: "'acedia' is left untranslated here."

3. NON-BLOCKING. `desert.quote.taor-not-compelled-to-market`, `modern_lens_note`, rewritten sentences: "That is the reason she gives. Palladius adds that she had lived thirty years in the house, in rags, at her work at all hours. That makes the refusal a consequence of enclosure rather than a mortification chosen for its own sake." The new sentences match Budge (palladius_paradise-v1-syriac_budge1907.txt line 1133: "who had lived therein for thirty years ... saying, 'I do not require [them], for I am not compelled to go down into the market.' ... this virgin used to remain by herself in the nunnery dressed in rags, and she would sit at her work at all hours"). Nothing is wrong. But the second vendored telling, with a source record in this world, gives her reason the other way round: cic/texts/palladius_lausiac-history_clarke1918.txt, ch. LIX [2], line 573: "saying: 'I do not need them, lest I be forced also to go out.'" There she refuses the clothes to keep from being made to go out. "A consequence of enclosure" fits Budge only. Also, "That" in the third sentence now points to Palladius's added details, not to her reason. Minimal fix: "Her reason makes the refusal part of staying in, not a hardship chosen for its own sake. In another telling of Palladius she says she refuses them so she will not be forced to go out."

## Changed sentences checked and found sound

- piamon: "who sends for the church elders" matches Budge line 1123 ("Then she sent and called the elders of the church of her village") and Clarke ch. XXXI [2], line 395 ("sending for the elders of the village"). The narrowed "an ascetic in a village, caught up in a local quarrel, with the standing to be begged and to refuse" matches line 1125 ("they fell down at her feet and made supplication unto her ... And the virgin would not undertake to go forth"). Removing "where most ascetics actually were" was warranted: one case. Locus widened to 1123-1125 is correct.
- rule-for-the-weak: new words match Schodde line 176 ("for those who have no advisers"; "the perfect do not desire for themselves an ordinance, for they themselves in their dwellings have resigned their whole lives to the Lord"). Taking out the abba link was warranted; Clarke ch. XXXII [7], line 403, reads "as many as have not a discerning mind", so "advisers" is not fixed to the elder in either telling. "The rule does not set itself above those who have given their whole lives to the Lord" is fair on line 176.
- sin-and-grace: "one sentence of exhortation" is right (macarius_fifty-spiritual-homilies_mason1921.txt lines 7719-7721: "Only if affliction and war come upon you, you ought to resist, and to hate it."). "these homilies take it as given that a baptized person can still have sin AND grace" stands on Homily XV.14, lines 5063-5071 ("all that have been baptized have had bad thoughts at times ... So even after baptism the thief is free to enter"). The new locus is right.
- so-perfectly-silent: "synaxes" appears once in the vendored Cassian (line 17399; searched the file for "synax"). The gloss "a general name for the course of the ecclesiastical offices" sits inside endnote 697, so removing "explains" and "broader" was warranted. "the evening and night offices" stands on Book II's title (line 16979, "Of the Canonical System of the Nocturnal Prayers and Psalms") and II.4, line 17114 ("fixed at twelve both at Vespers and in the office of Nocturns"). This record is `register: etic`, so "attests" and "term record" in `modern_lens_note` are not gate failures.
- talida: the rendering now follows line 1129 without the added gloss. "He tells this fact ... only in passing, as praise for an exception" is fair (line 1129; Clarke line 571, "no key even was fixed on the outer wall of the monastery, as in other monasteries"). "the state Evagrius calls the flower of the ascetic life" matches Praktikos ch. 81, line 497 ("apatheia is the flower of the ascetical life (praktike)"). "lay her hands on a visiting man's shoulders with boldness and freedom" matches line 1129. "survives" and "evidence" are gone.
- coming-of-christ: "where the Saviour stripped the demons in the Cross and made an example of them" matches npnf204 lines 32104-32106 ("in it the Saviour stripped them, and made an example of them"). The Colossians 2:15 naming rests only on endnote 1063 (scripRef "Col. ii. 15", line 32106), and no desert source record names a Bible text (searched records/desert/source/, 31 files). Removal follows the rule. See "For the project lead".
- deeds-of-christ: "the same men who wrote of the Cross wrote of the resurrection" matches lines 33067-33068 ("For the same men who told us of the latter wrote the former"). "He bids them read the Scriptures and see" matches lines 33073-33074. "one omitted sentence" is right (line 33073: "To me you seem to do yourselves much injustice and not to have carefully read our Scriptures."). "'Proof' here is not a case weighed in court" is fair: in the same disputation Antony sets faith against "demonstrative argument" (lines after 33078: "faith which comes through the inworking (of God) or demonstration by arguments? ... the inworking through faith is better and stronger than your professional arguments").
- eight-generic-thoughts: "the closing clause draws the line" is fair on line 197. The new Clarke locus (ch. XXXVIII, lines 453-457: "ordained reader by the holy Basil ... ordained him deacon ... skilled in argument against all heresies") supports "learned teacher", but see finding 1 on the rest of that line.

## Dates to restore

None. The diff changes no AD year or span in any of the nine records.

## Rulings on the fixers' unsettled items

None of the unsettled items concerns a spoken sentence. Factual rulings on each, for the record:

- piamon, `confidence.divergence_note` "the elders of a village church come to an ascetic woman, are refused, and fall at her feet": contradicted. Budge line 1123, "Then she sent and called the elders"; line 1125, they fall at her feet before she refuses. Not a spoken field; for the project lead.
- rule-for-the-weak, `confidence.divergence_note` "unmarked by quotation glyphs": partly true. No opening glyph after "the angel said to him:" (line 176), but a closing glyph stands after "shining countenance." (line 180). Not a spoken field.
- sin-and-grace, `confidence.divergence_note` on the Messalian condemnation and the catalog: rests on the editor's notes and an outside catalog (the brief records this as held). Not a spoken field.
- so-perfectly-silent, locus and `divergence_note` "glossing": supported as the fixer says; the gloss is endnote 697 (line 17399). Not spoken.
- talida, `divergence_note` "unusual in this book": not tested by me either. Not spoken.
- the-eight-generic-thoughts, "condemned in 553": a date resting on standard chronology; leave per the dates rule. "the least representative" and "the most systematic thing this world produced": a ranking; Cassian's Conferences give their own ordered account of the eight (Conference V). Not spoken; for the project lead.
- coming-of-christ, a Bible source record for this world: a policy question; for the project lead.
- pachomius-angel-tablet (unchanged), body "line 397": true that the tablet's words are at line 401 and 397 is the chapter heading. Body, not spoken.
- pachomius-angel-tablet (unchanged), "writing around 420": a date resting on standard chronology; leave.
- sarah-man-among-you (unchanged), body "Paraphrase, not verbatim quotation": contradicted by the record's own `license: verbatim` and the text at anan-isho_paradise-v2-sayings_budge1907.txt line 2438. Body, not spoken.

## Second read of unchanged records

Only two unchanged records were assigned, so I read both: `desert.quote.pachomius-angel-tablet` and `desert.quote.sarah-man-among-you`.

- pachomius-angel-tablet: `text` matches Clarke ch. XXXII [2], line 401 (the page marker "|113" sits inside it). `use_note.means` matches lines 399-401 ("he gave him a brass tablet on which this was inscribed"). `not_for` 2, "Palladius names no informant", holds: ch. XXXII names Aphthonius only as "my intimate friend" (line 405), not as the teller. No faulty sentence.
- sarah-man-among-you: `text` matches line 2438. The `modern_lens_note` reading of "man" and "women" as virtue words is fair on Clarke line 475 and Budge Paradise line 1118, as the fixer notes. `not_for` 3, "nothing dates Sarah individually": I searched the Budge sayings file for "Mother Sarah" (lines 604, 620, 926, 1210, 1524, 2438) and Palladius and Cassian for her; no date is given. No faulty sentence.

## For the project lead

- Whether a vendored English Bible (cic/texts/webbe_world-english-bible-british-edition.xml) should get a source record in this world, so that plain scriptural echoes such as Colossians 2:15 in `desert.quote.the-coming-of-christ-made-thee-weak` can be named.
- Non-spoken `confidence.divergence_note` lines that tell a passage wrongly or rank: piamon (elders "come to" her), rule-for-the-weak (quotation glyphs), the-eight-generic-thoughts ("least representative", "most systematic").
- Whether `modern_lens_note`, which by design speaks of "a modern reader", counts as an emic spoken field for the "modern" gate. I did not count it.

## For the build thread: same fault elsewhere

None named in the fixers' notes for this set.

## What was searched

- The diff base..HEAD for each of the nine changed records, and each record whole in the working tree; the notes file for all eleven records.
- cic/texts/palladius_paradise-v1-syriac_budge1907.txt lines 1123, 1125, 1129, 1133.
- cic/texts/palladius_lausiac-history_clarke1918.txt lines 393-395, 397-405, 453-457, 569-573.
- cic/texts/pachomius_rules-ethiopic_schodde1885.txt lines 164-180.
- cic/texts/macarius_fifty-spiritual-homilies_mason1921.txt lines 5053-5072, 7714-7724.
- cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml: every "synax" (one hit, line 17399); lines 16979, 17100-17116, 17380-17412; "eight principal" (Conference V.2 at 30132, V.18 at 30916).
- cic/texts/npnf204_athanasius-select-works-letters.xml lines 32095-32108, 32247-32259, 33062-33180.
- cic/texts/evagrius_praktikos_dysinger.txt lines 110-118, 186-198, 493-499.
- cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt for "Mother Sarah".
- records/desert/source/ (31 files) for any Bible source record; cic/texts/ file names for vendored Bibles.
- Record-talk words ("evidence", "surviv", "attest", "documented", "preserved", "reach us", "source", "record") across the nine changed records.

Could not check: the Greek wording behind "stripped" in the Life of Antony (no Greek text of the Life was opened); the divergence-note claims the fixers also left untested.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
