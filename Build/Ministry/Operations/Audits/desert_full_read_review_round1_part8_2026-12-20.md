# Desert full-read fix pass: independent review, round 1, part 8

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`.

VERDICT: REVISE (1 blocking, 4 non-blocking; 0 dates to restore; 5 changed records reviewed; 0 unchanged records in the set)

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| desert.gravity.koinonia | 8 | Pass with non-blocking (finding 4) |
| desert.gravity.manual-labor | 5 | Pass |
| desert.gravity.scriptural-engagement | 5 | Revise (finding 1 blocking; finding 2 non-blocking) |
| desert.gravity.spiritual-combat | 7 | Pass |
| desert.gravity.withdrawal | 6 | Pass with non-blocking (findings 3 and 5) |

## Findings

### 1. BLOCKING. desert.gravity.scriptural-engagement, `description`, paragraph 2 (left unchanged, now inconsistent with the changed sentences)

Words: "It explains a great deal, especially our applied, non-systematic way of reading scripture. It holds across every part of this world, though we tell less of it for the Pachomian federation."

The fixer narrowed sentence 3 to "In the sayings it is not read through a systematic program of interpretation" and added "Cassian's Abbot Nesteros does set out a fourfold way of reading scripture." The fixer also narrowed `use_note.means` and `not_for[0]` to "the sayings". But paragraph 2 still voices a non-systematic way of reading as "our" way across the whole world. The record's own new source contradicts that. Cassian, Conference XIV.8 (cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 38883-38884 and 38887-38889): "theoretical is divided into two parts, i.e., the historical interpretation and the spiritual sense" and "of spiritual knowledge there are three kinds, tropological, allegorical, anagogical". Conference XIV.1 (lines 38662-38664) says the knowledge of our religion "depend[s] on a fixed order and scheme". So within one description the voice says an Egyptian elder taught a scheme and then calls the world's way non-systematic. This is the same contradiction the fixer classed as "contradicted" in the sentences it did change.

Minimal fix: "It explains a great deal, especially the applied way the sayings read scripture."

### 2. NON-BLOCKING. desert.gravity.scriptural-engagement, `description`, new sentence 5

Words: "But he teaches that practical knowledge must come first."

The passage is true as quoted. Conference XIV.2 (npnf211, lines 38678-38680): "Whoever then would arrive at this theoretical knowledge must first pursue practical knowledge with all his might and main." But in Nesteros "practical knowledge" does not mean applied reading of scripture. Conference XIV.1 (lines 38665-38667): "first, πρακτική, i.e., practical, which is brought about by an improvement of morals and purification from faults". Set inside a record about practical, applied scripture reading, the sentence invites the hearer to take "practical knowledge" as that kind of reading. That adds a link the passage does not make.

Minimal fix: "But he teaches that a monk must first be cleansed of his faults. He calls this practical knowledge."

### 3. NON-BLOCKING. desert.gravity.withdrawal, `description`, sentence 2 (fixer's "Not settled" item; see ruling below)

Words: "It was the whole work of formation, not a change of address." The same claim is in `use_note.means`: "the whole work of formation".

"Not a change of address" is supported. Budge II, saying 265 (cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 1914): "If thou dost not hold thy tongue, where wilt thou go? ... Hold thy tongue here, and behold thou art a stranger." Vita SS47 (npnf204, lines 32398-32401) ties withdrawal to the cell and to discipline. But "the whole work of formation" is a universal. The record itself says withdrawal "reinforced both elder authority and manual labor", which are separate gravities. No passage I read says withdrawal is all of formation.

Minimal fix: description "It was a work of formation, not only a change of address." `use_note.means`: "...this world's generating act and a work of formation, though real village ties qualified its rhetoric."

### 4. NON-BLOCKING. desert.gravity.koinonia, `description`, sentence 1 and paragraph 2, last sentence

Words: "which lived under one written rule and one head" and "Other monasteries in Egypt kept rules of their own."

Both are fair. But the clearest support for "one head" and for other Egyptian rules is in a vendored text that is not in this record's `sources`. Cassian, Institutes IV.1 (npnf211, lines 18530-18531 and 18541-18542): "adding some things from the rule of the Egyptians, some from that of the monks of Tabenna" and "more than five thousand brethren under the rule of one Abbot". Sozomen III.14 (npnf202, lines 31762-31763) speaks of "the rulers of it" in the plural. Palladius XXXII.5 (palladius_lausiac-history_clarke1918.txt, line 401), "A stranger of another monastery which has a different rule", supports the second sentence, though it does not say "in Egypt". The fixer listed this under "Not settled".

Minimal fix: add a `desert.source.cassian-institutes` entry (kind vendored) with locus "IV.1, the rule of the Egyptians and of Tabenna, five thousand brethren under one Abbot (cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 18524-18544)". No spoken change.

### 5. NON-BLOCKING. desert.gravity.withdrawal, `manifestations[1]` (unchanged; consistency)

Words: "the Apophthegmata's entire structure as a record of elders who had withdrawn".

The world's vendored sayings are the Syriac collection, which is arranged by subject, not by elders. The source record desert.source.apophthegmata-patrum (`edition`) says "fourteen thematic chapters". So "entire structure" fits the Greek alphabetical collection, which is not vendored, better than the collection the voice actually draws on. The sentence is not false of the sayings' content. But it describes their arrangement in a way that cuts against the shared matter in the brief.

Minimal fix: "the sayings as a whole, a record of elders who had withdrawn - itself the later compilers' own selection and arrangement, not a transcript of withdrawal's own lived timeline".

## Checked and found sound (changed sentences)

- koinonia. "Koinonia here names the Pachomian federation's linked houses": the removal of "own name" is warranted. I searched every vendored file this world's source records name that I could reach (palladius_lausiac-history_clarke1918.txt, npnf202, npnf211, pachomius_rules-ethiopic_schodde1885.txt, anan-isho_paradise-v2-sayings_budge1907.txt) for "koinon" and "coinon". There were no hits that tie the word to the federation.
- koinonia. "The solitary hermits did not live by it." Palladius XXXII.7 (line 403): "the perfect have no need of legislation, for by themselves in their cells". This is fair.
- koinonia. "At Nitria each man lived as his own powers and wishes allowed, alone or with others." Palladius VII.2 (line 225): "each living in accordance with his own powers and wishes, so that it is allowed to live alone, or with another, or with a number of others". Supported.
- koinonia. "Palladius and Sozomen tell that it began when an angel told Pachomius to gather young monks and live with them." Palladius XXXII.1 (line 399): "Up! go out and collect all the young monks and dwell with them". Sozomen III.14 (npnf202, lines 31707-31708): "commanded him to call together some young monks, and live with them". Supported, and attributed to the later tellers by name.
- koinonia `manifestations[0]`. Palladius XXXII.7 (line 403): "amounting to 7000 men ... the first and great monastery ... the parent of the other monasteries; it has 1300 members". Sozomen III.14 (lines 31757-31759): "seven thousand men ... about thirteen hundred". Supported. The year 346 was kept, as the brief directs.
- koinonia `manifestations[1]`. I compared Palladius XXXII.2-5 (line 401) with Sozomen III.14 (lines 31712-31745) point by point. The two agree on food, labor, cells, dress, the twenty-four lettered classes and the three-year probation. "The two tellings agree closely" is fair. The old claim that Sozomen depends on Palladius rests on the editor's endnote 1256 (npnf202, lines 31654-31660). That note names Palladius among many sources, and the editor's introduction (npnf202, lines 24779-24782) says Palladius "was not so constant a companion as some have suggested". So removing the dependency claim was warranted.
- koinonia. The removed "It did not grow directly from the end of martyrdom" and the house count of "nine men's houses and two women's houses" were held correctly. That follows OG-51 and the shared matter on Pachomian numbers.
- manual-labor. The removal of "Manual labor grew stronger as martyrdom ended..." is warranted under OG-51. Vita SS47 (npnf204, lines 32396-32401) speaks of the cell, conscience and discipline, not of hand-work.
- manual-labor `manifestations[2]`. Budge II, sayings 394, 395 and 422 (lines 858, 860, 914): "Two brethren went to the market to sell their wares"; "wished to go to the city to sell his handiwork"; "when Abbâ Agathon came to the city to sell his handiwork". Supported. The removed Kellia and Nepheros lines rest on unvendored books, so holding them was correct. The fixer's note on Bell's papyri is a possible new anchor, not an over-removal, because Bell's papyri are a different archive from the Nepheros letters.
- spiritual-combat. "Pachomius too strove with devils": Budge II, saying 108 (line 274), "he spent much time in striving with devils like a true athlete". Supported. "It is found among the hermits, in the settlements, and in the Pachomian houses": sayings 108 and 359 (lines 274, 786) and Vita SS8-13. Fair. The removed ranking ("most developed in the semi-anchoritic one") has no passage, so holding it was correct.
- spiritual-combat. "Athanasius ties it to martyrdom once, for Antony alone. When the persecution ceased, Antony went back to his cell. There he was a martyr each day in his conscience, and he fought the battles of faith." Vita SS47 (npnf204, lines 32396-32400): "when at last the persecution ceased ... Antony departed, and again withdrew to his cell, and was there daily a martyr to his conscience, and contending in the conflicts of faith". I searched the Vita (npnf204, lines 31200-33400) for "martyr". The hits are SS46 (lines 32364-32385, his longing for martyrdom in Alexandria), SS47 and line 33146. So "once" stands for the tie between the struggle and martyrdom. This follows OG-51.
- spiritual-combat `manifestations[2]`. Saying 272 (line 612): "he answered and said to his thought". Saying 359 (line 786): "immediately he turneth to prayer". Supported. Saying 272 is set in Palestine. The line speaks of "the sayings' counsel", so this is not a fault.
- withdrawal. The removal of "why our writings say so little of our common prayer" is warranted as a false limit. Palladius VII.5 (line 225): "at the ninth hour it is possible to stand and hear how the strains of psalmody rise from each habitation". Palladius XXXII.6 (line 401) gives the twelve prayers. The removal of the Kellia land-pattern line is warranted because the excavations are unvendored.
- withdrawal. "Athanasius ties it to martyrdom once, for Antony alone. When the persecution ended, Antony went back to his cell. His discipline grew much harder." Vita SS47 (lines 32398-32401): "again withdrew to his cell, and was there daily a martyr to his conscience ... And his discipline was much severer". Supported.
- scriptural-engagement. "In the sayings it is not read through a systematic program of interpretation" and "Cassian's Abbot Nesteros does set out a fourfold way of reading scripture": Conference XIV.8 (lines 38883-38889) gives the historical sense plus three spiritual senses. "Fourfold" is Nesteros's own one-plus-three. It is not only the editor's endnote 1873. Supported. Removing the manifestation about "the absence, by documented contrast" was warranted. It rested on an unvendored book and a cross-world comparison, and Nesteros's scheme cuts against it.

## Consistency

- The martyrdom link is now told the same way in spiritual-combat and withdrawal ("Athanasius ties it to martyrdom once, for Antony alone"), from the same passage, Vita SS47. Manual-labor drops the link entirely. Koinonia drops its denial of the link. All four fit OG-51 and the shared matter.
- Within scriptural-engagement, the narrowed sentence 3, `use_note.means` and `not_for[0]` now speak of the sayings, but paragraph 2 does not (finding 1).
- Koinonia's new "At Nitria each man lived ... alone or with others" agrees with withdrawal's `manifestations[2]` on Nitria (Palladius VII).
- No record in the set calls the eight thoughts Evagrius's alone or his scheme the only systematic account. Spiritual-combat's "Evagrius's systematization, which rests on one author" and `not_for[0]` "Evagrius's eight-fold scheme" name his own scheme without claiming it is the only one. These are unchanged and not a fault.

## Front matter

For all five records: `confidence` is unchanged (no confidence lines in the diff), `use_note.status` is provisional, the body is empty, `use_note.means` is one sentence, and `not_for` has three lines. All five are `register: etic`. I found no "modern", no modern scholar's name and no year after the window in the spoken fields. I found no record-talk word ("survives", "reach us", "evidence", "attested", "documented", "preserved", "what we kept") in a changed spoken sentence. The new limit wording ("we tell less of it", "our tellings") follows the 2026-12-16 ruling. No quote records are in the set.

## Dates to restore

None. The diffs show no AD year or span removed or changed. Koinonia keeps "by his death in 346", and all `use_note.years` are untouched.

## Rulings on the fixers' unsettled items

- koinonia, Cassian Institutes IV.1 not in `sources`: "Other monasteries in Egypt kept rules of their own" is fair (Palladius XXXII.5, line 401; Cassian Institutes IV.1, lines 18530-18531). Add the source entry (finding 4).
- koinonia, the date 346 and `years`: a policy item, so it goes to the project lead. The Ethiopic file's modern introduction (line 136, per the notes) gives 348. That is an editor's date, not a vendored primary text contradicting 346.
- withdrawal, "It was the whole work of formation, not a change of address": stretch, a universal. "Not a change of address" is supported (Budge II saying 265, line 1914). Reword as in finding 3.
- manual-labor, `not_for[1]` naming a rival community's business: not voiced as a claim. It is a true guard.
- scriptural-engagement, `confidence.divergence_note` still speaks of the attention-absence argument: not spoken, so it goes to the project lead.
- spiritual-combat, the evagrius-praktikos locus still says "consult-only" though cic/texts/evagrius_praktikos_dysinger.txt exists: not spoken, so it goes to the project lead.
- Source record kind items (rousseau-pachomius, nepheros-archive, kellia-excavations, burton-christie-word): policy items, unchanged, for the project lead.

## Second read of unchanged records

None. The unchanged list for this part (desert_R8_unchanged.txt) is empty.

## For the project lead

- The dates are open under the dates rule: koinonia's "346" and the `use_note.years` spans of all five records.
- Source record `kind` entries that stay as they are: rousseau-pachomius (koinonia); nepheros-archive and kellia-excavations (manual-labor, withdrawal); burton-christie-word (scriptural-engagement). No spoken field now carries any of them.
- The evagrius-praktikos source locus in spiritual-combat calls the Praktikos consult-only, though a vendored file exists.
- The manual-labor fixer suggests a new manifestation built from the Melitian letters in Bell's papyri (vendored). That is a build choice, not a fault.

## For the build thread: same fault elsewhere

The fixers' notes for these five records name no other record with the same fault.

## What was searched

- The diffs of all five records between the base and HEAD, and each record read whole in the working tree.
- The fixers' notes for all five records.
- Palladius, Lausiac History (Clarke 1918): VII (line 225), XVIII.10 (line 305), XXXII.1-12 (lines 399-405).
- Sozomen III.14 (npnf202, lines 31645-31764), its endnotes 1256 and 1257, and the editor's introduction on Palladius (lines 24779-24782). I also searched npnf202 for "Palladius" near III.14.
- Cassian, Institutes IV.1 (npnf211, lines 18520-18545); Conference XIV.1, XIV.2 and XIV.8 (lines 38650-38690, 38870-38892).
- Athanasius, Life of Antony SS3 (npnf204, lines 31286-31294) and SS46-47 (lines 32364-32402). I searched the Vita for "martyr".
- Budge, Paradise II, sayings 108, 128, 265, 272, 359, 394, 395 and 422, and a search for Arsenius's flight and cell sayings.
- The Ethiopic Pachomian rules (lines 196-200).
- The source records desert.source.apophthegmata-patrum, desert.source.cassian-conferences and desert.source.cassian-institutes (kind and edition).
- I could not check the koinonia notes' claim about the Ethiopic introduction's line 136 (348). I did not open it, because the date stays either way.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
