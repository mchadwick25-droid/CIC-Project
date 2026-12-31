# alx full-read fix pass: review, round 1, part 11 (story records)

Reviewer: independent Opus review, round 1

VERDICT: REVISE (1 blocking, 4 non-blocking; 0 dates to restore)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-alx`, HEAD `ef6f6dd8`, base `6a47f10f`. Set: four CHANGED story records; the UNCHANGED list is empty.

| Record | Sentences changed | Result |
|---|---|---|
| alx.story.arsinoite-conference | `text` 1 (Nepos quote), `absent_detail` 1, `reading_card.whose_view` 1, status, body removed | Pass |
| alx.story.john-young-robber | `text` 4 (time passed, bishop's words, the chase, John's speech), `telling` 2, status, body removed | Pass |
| alx.story.origen-demetrius | `text` 5, `telling` 6, `absent_detail` 2, `use_note.means`, `not_for` 2, `reading_card.whose_view`, `reading_card.open`, sources, status, body removed | Revise (finding 1) |
| alx.story.potamiaena | `text` 4, `telling` 2, `use_note.means`, `not_for` 1, `reading_card.source_says`, `reading_card.open`, sources locus, status, body removed | Pass with non-blocking (finding 4) |

Story length check: none of the four records has a `telling_short` or a `telling_medium` field (searched each file for both names). Nothing runs over the 103 or 184 word limits. The `telling` fields run 207, 220, 155 and 194 words.

## Findings

### 1. BLOCKING. alx.story.origen-demetrius, `telling`
Words: "Origen wrote later of a storm in Alexandria that drove him out of Egypt."

Source: Origen, Commentary on John VI.1, `cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml`, lines 24727-24731: "We proceeded as far as the fifth volume in spite of the obstacles presented by the storm in Alexandria ... We emerged from the storm, we were brought out of Egypt, that God delivering us who led His people forth from there."

Why: Origen does not say the storm drove him out. He says he came out of the storm and that God brought him out of Egypt, as God led his people out. "That drove him out" adds a causal link and moves the agent from God to the storm. The `text` field of the same record says it rightly ("Origen later wrote of a storm in Alexandria, and of being brought out of Egypt"), so the record also tells the matter two ways.

Fix: "Origen wrote later of a storm in Alexandria, and of being brought out of Egypt."

### 2. NON-BLOCKING. alx.story.origen-demetrius, `text` and `telling`
Words: "The break came with an ordination."

Source: Eusebius, HE VI.8.4, `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, lines 33217-33224: "But soon afterward, seeing that he was prospering ... the same Demetrius, overcome by human weakness, wrote of his deed as most foolish to the bishops throughout the world. But the bishops of Cesarea and Jerusalem ... ordained him a presbyter." VI.8.5, lines 33226-33233: after the ordination "his fame increased greatly ... But Demetrius ... accused him bitterly". VI.23.4, lines 35955-35958, ties "the matters that were agitated concerning him on this account" to the ordination. Jerome, De viris 54, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 40535-40538, does the same.

Why: The sentence is fair. Eusebius and Jerome both tie the open break to the ordination. Eusebius also tells of an earlier letter by Demetrius against the boyhood deed, which comes before the ordination in his telling. The sentence could note that the strain began before. This is a nuance, not an error.

Possible wording: "The break came into the open with an ordination."

### 3. NON-BLOCKING. alx.story.origen-demetrius, `narrative_tier_justification`
Words: "the structural facts (the departure, the condemnation, the disruption - Widely Accepted)".

Why: The fixer replaced "Demetrius condemned the ordination, and the teacher with it" with "Demetrius accused him bitterly", because no vendored ancient text gives a sentence of condemnation (HE VI.8.5, lines 33228-33233). I searched npnf201, npnf203, npnf202, anf04 and anf09 for "Demetrius" and found no ancient line that says he condemned Origen; "condemning" (npnf201 line 32705) and "excommunication" (line 36864) come only in McGiffert's notes. So the removal was right. The justification field still calls it "the condemnation". It is not spoken, but it now disagrees with the record.

Fix: "the departure, the bitter accusation, the disruption".

### 4. NON-BLOCKING. alx.story.potamiaena, `telling`
Words: "The tradition says the judge sentenced her to die by burning pitch, poured slowly."

Source: HE VI.5.3-4, `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, lines 32969-32980: "Thereupon she received sentence immediately ... burning pitch being poured little by little, over various parts of her body".

Why: The fixer changed this same claim in `text` to "They say she was sentenced, and burning pitch was poured on her slowly", because Eusebius does not state what the sentence was. The `telling` keeps the older form. With "the tradition says" it is close to fair, but the two fields now tell it two ways.

Fix: "They say she was sentenced, and burning pitch was poured on her slowly."

### 5. NON-BLOCKING. modern_contrast in three records (record-talk)
Words: "This world's own record frames it" (alx.story.arsinoite-conference); "This world's own record (see alx.gravity.teacher-bishop-tension)" (alx.story.origen-demetrius); "This world's own record (Tier 3, devotionally shaped tradition ...)" (alx.story.potamiaena).

Why: "record" used of the world's own testimony is on the record-talk list. These sentences were not changed in this pass and the claims are not false. See ruling below.

Fix: "This world's own telling frames it" (and the same word in the other two).

## Checks that passed (changed sentences)

- arsinoite-conference `text`: "'the truth should be loved and honored most of all.'" matches HE VII.24.4, npnf201 line 41317-41318 ("But the truth should be loved and honored most of all."), with the quote now starting after "But". "loved Nepos for his faith, his hard work in the Scriptures and his psalms" is fair for lines 41310-41315 ("for his faith and industry and diligence in the Scriptures, and for his extensive psalmody").
- arsinoite-conference `absent_detail` and `whose_view`: "Nepos's book ... we know only through the man who refuted it" and "We hear only Dionysius; Nepos's book we know through him." The flat "is lost" was McGiffert's note (lines 41296-41299, "This work of Nepos has entirely perished"). The new limit is true: the only reports of the book are Dionysius's, in HE VII.24 (lines 41288-41382), and Jerome names only Dionysius's books against Nepos. The `whose_view` wording differs from the fixer's notes ("only through him"); this is the build thread's trim, and the meaning holds.
- john-young-robber: "Time passed" matches Quis Dives 42, anf02 line 57282 ("Time passed"). The bishop's words in reported speech match lines 57290-57295. "followed with all his strength" matches lines 57302-57303 ("The other followed with all his might, forgetting his age"); the old "rode after" was rightly removed, since the robbers' outpost had stopped him (line 57299). The reported speech matches lines 57303-57310. "he would gladly endure death for him" is fair for "I will willingly endure thy death ... For thee I will surrender my life". No quotation marks remain around reworded speech. I found no other alx record with "rode after" or "Years later John".
- origen-demetrius: "this offended Demetrius" (Jerome, lines 40536-40537, "he offended Demetrius"); "Demetrius accused him bitterly, and those who had ordained him too" (HE VI.8.5, lines 33228-33233); "left the school in the city to Heraclas" (HE VI.26, lines 36331-36334); "Eusebius says church leaders gave rulings on the matter, but he wrote of them in another book" (HE VI.23.4, lines 35958-35963); "Eusebius blames Demetrius's human weakness, and Jerome his rage" (line 33219; lines 40537-40538, "so wildly enraged"); "Demetrius we hear only through others" (Demetrius's words come only in reports: HE VI.19.17, lines 35391-35396, and Jerome). "Most of what we know" is right, since Jerome and Origen also tell of it. The removed "without his own bishop's consent", "condemned", "never taught in the city again", "unrecoverable" and "synodal documents are lost" rest on McGiffert's notes or state limits no ancient vendored text gives; the removals were warranted. The new source entries (alx.source.jerome-de-viris, alx.source.origen-comm-john) name source records that exist in `records/alx/source/`.
- origen-demetrius consistency with other records: alx.force.origen-demetrius-conflict (line 41) and alx.quote.demetrius-accused-him-bitterly (lines 22-32, 48) tell the break the same way (accused after the ordination; school to Heraclas).
- potamiaena `text`: "Eusebius does not count Potamiaena among Origen's disciples. He counts Basilides" (HE VI.5.1, lines 32949-32954). "The judge, they say, threatened to hand her over to the gladiators to be abused, and she stood fast" (VI.5.2, lines 32963-32966). "In prison, he is reported to have said ..." (VI.5.5, lines 32988-32992). `telling` "In prison, brothers in the faith asked him the reason for his sudden resolve" (lines 32989-32990, "the brethren in God coming to him and inquiring the reason of this sudden and remarkable resolution"); the old line that he told the soldiers was contradicted, and the fix is right.
- potamiaena `use_note.means` ("the soldier who led her to death", line 32971) and `not_for` ("presenting words told by others as Potamiaena's own hand"): right; Eusebius (lines 32972-32976) and Palladius (Lausiac History III, `cic/texts/palladius_lausiac-history_clarke1918.txt`, line 205) report her words. `reading_card.open` now names the editor for Rufinus (lines 32930-32931).
- Front matter, all four: no confidence field changed in the diff; `use_note.status` is provisional; body is empty; `means` is one sentence; `not_for` has three lines each. No record-talk word, "modern", modern scholar or late year appears in a changed emic sentence. McGiffert is named only inside `reading_card` fields.
- Reading card trims: arsinoite-conference `whose_view`, potamiaena `source_says` ("Basilides' kindness") and `open` ("The editor notes Rufinus made her ...") differ slightly from the fixers' notes. No meaning changed.

## Dates to restore

None. No AD year or span was removed or changed in these four records. john-young-robber "Years later" became "Time passed"; that rests on Clement's own "Time passed" (anf02 line 57282), not on a dating policy, so it is not a date to restore.

## Rulings on the fixers' unsettled items

- arsinoite-conference, `use_note.years` 248 to 265: a dates policy question; left for the project lead.
- arsinoite-conference, `modern_contrast` "This world's own record frames it": fair in claim; the word "record" is record-talk. Reword to "This world's own telling frames it". Non-blocking (finding 5).
- john-young-robber, `use_note.years` 180 to 215: a dates policy question; left for the project lead.
- origen-demetrius, "around his forty-sixth year" (`text`, `telling`): fair. It is derived from Eusebius's own markers (Leonides' death "in the tenth year of Severus", npnf201 line 32523, with Origen "not quite seventeen", line 32609; the removal "in the tenth year" of Alexander, line 36331) by the standard reign chronology. No vendored text contradicts it. Left as is pending the lead's dates ruling.
- origen-demetrius, `reading_card.source_says` "About 231": rests on McGiffert's note (line 36330); a reading card may name it, but here it is unattributed. Dates policy; for the project lead.
- origen-demetrius, `reading_card.sources.open` citing Doc_05: not a spoken sentence; policy, for the project lead.
- potamiaena, `use_note.years` 203 to 211: a dates policy question; left for the project lead.
- potamiaena, Palladius "in the time of Maximianus" against "under Severus": "under Severus" is supported, since Eusebius tells her death within the persecution under Severus (HE VI.1-5). Palladius (line 205) places her "in the time of Maximianus the persecutor". The record voices only Eusebius's setting. Fair as is. The `reading_card.open` could add "and sets it under Maximianus" if room allows; not required.

## Second read of unchanged records

The UNCHANGED list for this part (`alx_R11_unchanged.txt`) is empty. No second read was possible.

## For the project lead

- The dates policy items above (four `use_note.years` spans, "around his forty-sixth year", "About 231").
- Whether `narrative_tier_justification` should be kept in step with spoken fields when a fixer removes a claim (finding 3).

## For the build thread: same fault elsewhere

- The record-talk "This world's own record" in `modern_contrast` appears in all three records named in finding 5; it likely appears in other alx records built from the same template.
- None of the fixers' notes for these four records names another record outside the set carrying the same fault. My search of `records/alx/` for "rode after", "Years later John", "executioner", "consent", "never taught in", "unrecoverable", "ancient cruelty", "condemned the ordination" and "came over authority" found only alx.story.john-young-robber `narrative_tier_justification` ("The chain before Clement is unrecoverable"), which is unspoken and was not changed.

## What was searched

- Diffs `6a47f10f..ef6f6dd8` for the four records; each record read whole in the working tree; the four notes files in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/alx/`.
- npnf201 HE VI.5 (lines 32925-33002), VI.8 (33205-33240), VI.19.17-19 (35385-35428), VI.23.4 (35950-35966), VI.26 (36322-36338), VI.32 note (36845-36870), VII.24 (41288-41383).
- npnf203 Jerome De viris 54 (40525-40545). anf09 Origen Comm. John VI.1 (24715-24745). anf02 Quis Dives 42 (57244-57330). Palladius Lausiac History III (line 205).
- grep for "Demetrius" across npnf201, npnf202, npnf203, anf04 and anf09; for "tenth year" and "seventeen" in npnf201.
- grep across `records/alx/` for the phrases listed above, and for "ordain", "condemn", "accused", "Heraclas" and "storm" in the related force, figure, quote and gravity records.
- Not checked: Dionysius's own fragments in anf06 line by line (I relied on the fixer's search for "Nepos" and on HE VII.24); Rufinus's version of Potamiaena (not vendored for this world).

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
