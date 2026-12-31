# Syr full-read fix pass: independent review, round 1, part 8 (story records)

Reviewer: independent Opus review, round 1

Repo: /home/claude/cic-project, HEAD db7a083a2f9438d62af45883f0d5cc57f0918f46, base aeb86dcdc943a4d5455c239d1f830b43865761d9.

VERDICT: REVISE (1 blocking, 4 non-blocking; 0 dates to restore; unchanged set empty)

## Records reviewed

| Record | Sentences changed (spoken fields) | Result |
|---|---|---|
| syr.story.basil-legend | text 3 rewritten (6 sentences out, 6 in); telling 2 paragraphs; modern_contrast 3 phrases; use_note.means | Changes sound; 1 non-blocking (absent_detail record-talk left) |
| syr.story.edessa-flood-201 | text 1; telling 3 (para 2, 3, 4); tellable_as; absent_detail 1; use_note.means | Changes sound; 2 non-blocking |
| syr.story.ephrem-roll-and-vine | text 1; modern_contrast 2; use_note.means | Changes sound; 1 blocking (unscoped limit in absent_detail, left by fixer) |
| syr.story.jacob-nicaea | text 3 (2 removed, 2 rewritten); modern_contrast 1 | Changes sound; 1 non-blocking (over-shrink) |
| syr.story.simeon-martyrdom | text 1; use_note.not_for 1 | Pass |

Front matter, all five: no confidence mark raised; `use_note.status` is provisional in all five (edessa-flood and simeon were already provisional at base); body empty in all five; `use_note.means` one sentence in all five; `not_for` three lines in all five. Not quote records, so no `text`/`speaker_or_author`/`license` checks apply.

## Findings

1. **syr.story.ephrem-roll-and-vine, `absent_detail`. BLOCKING (false limit; left unchanged by the fixer in a changed record).**
   Words: "Nothing says when either was told, or by whom, or whether Ephraim knew of the first one."
   Source: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 11800-11812, lines given as Ephrem's own Testament: "For when I was a little child: and lay in my mother's bosom, / I saw (I was as in a dream) ... There grew a vine-shoot on my tongue: and increased and reached unto heaven". Here the vine dream is told by Ephrem himself. The fixer's own change 1 in this record used these same lines to strike "appear only in the Syriac Paradise" as a false limit. The sentence here is not scoped to the chapter (only the sentence before it is), so it now contradicts the same vendored passage the fixer relied on. The fixer's note says "each limit there is scoped to this chapter"; this one is not scoped in its words.
   Minimal fix: "This chapter does not say when either was told, or by whom, or whether Ephraim knew of the first one."

2. **syr.story.jacob-nicaea, `text`. NON-BLOCKING (over-shrink of a supported claim).**
   Old words removed: "His own city remembered him afterward as its father". The fixer called "father" an unsupported specific.
   Source: npnf213, Nisibene Hymn XIV, lines 14886-14894: "20. The first that begat the flock,—his bosom bare her infancy" and "21. The first priest who begat her,—gave milk to her infancy". The first priest of the three is Jacob (Hymn XIII title, line 14690, "Concerning Mar Jacob and his Companions"; Hymn XVII, line 15193, "a wall as Jacob, and full of tenderness as Babu, and a treasury of speech as Valgesh"). Ephrem's hymns do give Jacob a father's place in the city. The new sentence is true; it is only thinner.
   Minimal fix (optional): "Ephrem's hymns for Nisibis name Jacob first of the three bishops who led the city through its sieges. They call him the one who begat its flock, and its wall."

3. **syr.story.edessa-flood-201, `telling` paragraph 2 and `absent_detail`. NON-BLOCKING (slight conflation of two roles).**
   Words: "drawn from the archives where the city's scribes had filed it" and "The account was filed by the city's own scribes".
   Source: cic/texts/chronicle-of-edessa_cowper.txt, line 59: "Mar Yahab Bar Shemesh, and Kajuma Bar Magartat, the scribes of Edessa, recorded this event ... and Bar Din and Bulid, who are prefects over the archives of Edessa, received and deposited it". The scribes wrote it; the archive keepers filed it. The change from "royal" to "city's" is right.
   Minimal fix: telling "drawn from the archives, where the city's scribes wrote it down and its archive keepers stored it." absent_detail "The account was written by the city's own scribes and kept in its archives".

4. **syr.story.edessa-flood-201, `text` against `telling`. NON-BLOCKING (internal consistency).**
   `text` (unchanged): "more than two thousand people died in the water". `telling` (changed): "More than two thousand men were killed in that event." Source, chronicle line 53: "more than two thousand men". Both are fair English for the line, but the one record now says it two ways next to the fixer's change.
   Minimal fix: in `text`, "more than two thousand men died in the water", or leave as a style call.

5. **syr.story.basil-legend, `absent_detail`. NON-BLOCKING (record-talk the fixer removed elsewhere in the same record).**
   Words: "The genuine kernel (Basil's recorded admiration; the diaconate attested by Jerome and Palladius) stands apart from it."
   The fixer's change 3 replaced "attested" in `text` as record-talk, but left "attested" and "recorded" here. Facts are right (Sozomen III.16, npnf202 lines 32065-32066, "a great admirer of Ephraim"; Jerome De viris 115, npnf203 line 41540; Palladius XL, clarke1918 line 471).
   Minimal fix: "What is true apart from it: Sozomen tells of Basil's admiration, and Jerome and Palladius both name Ephrem a deacon of Edessa."

Checked and found sound (changed sentences):
- basil-legend `text`/`telling`: "Basil's own writings never name Ephrem" holds for the vendored Basil volume (npnf208 searched for "ephr": one hit, line 16730, an editor's footnote: "Tillemont understands Eusebius of Samosata. The Ben. note prefers Ephrem Syrus"). Hexaemeron II.6 at lines 16726-16737 matches "an unnamed Syrian ... ignorant in the wisdom of this world ... versed in the knowledge of the Truth". "None of them tells of a meeting" holds: Sozomen III.16 read through line 32175 (only "Basil ... was a great admirer of Ephraim, and was astonished at his erudition"), Jerome 115 (lines 41536-41552), Palladius XL (line 471). Removal of "Eusebius of Emesa" was warranted: the only vendored naming is the editor's note above, which names Eusebius of Samosata or Ephrem, not Emesa. "A Greek historian tells of Basil's admiration" is right (one historian). "a great bishop of the wider church" removes the "most honored" ranking; Sozomen's ranking word is "most eloquent man of his age" (line 32067).
- edessa-flood: "the oldest hard trace of a church building in our city" holds. The old "oldest hard fact of our existence" was rightly narrowed: Eusebius HE V.23 names "parishes ... in Osrhoëne and the cities there" (npnf201 lines 31286-31289), earlier than 201. The chronicle's next church notice is Conon in the year 624 (chronicle line 66). The removed quotation marks were right; the vendored line 53 reads "the city was filled with the sound of lamentation", not "mourning".
- ephrem-roll-and-vine: "all the time they ate, the clusters grew in number and in size" matches budge1907 line 1294 ("all the time they were eating the grape-clusters were increasing both in numbers and in size"). Cutting "because the institutional language was not available for it" removed an unsupported causal link. "his words" for "his hymns" is safe: the only vendored text making the leaves hymns is the Testament inside the editor's dissertation (npnf213 line 11812, "these leaves the Hymns"), which has no source record. The new `means` is true: Clarke XL (line 471) has neither vision.
- jacob-nicaea: "Theodoret ... calls him the city's bishop, guardian, and commander in chief" matches npnf203 lines 11066-11071 ("was at once bishop, guardian, ... and commander in chief"), Book II ch. XXVI (heading line 11051). "first of the three bishops who led the city through its sieges" stands on Hymn XIII lines 14690-14717 ("set them in the three dark seasons of siege"; "In the first was opened the door") with Hymn XVII line 15193 for the order. "they call him its wall" stands on Hymn XVII line 15193 and Hymn XIII line 14785 (the first priest's body "became a wall without her"). Removal of the subscription-list sentences was warranted: no vendored file carries a Nicene list; only editors say he attended (chronicle-of-edessa_cowper.txt line 280; npnf213 line 10766).
- simeon-martyrdom: "He was put to death last of all, after a hundred others whom he had urged on" matches npnf202 lines 28992-29022 ("a hundred other prisoners were ordered to be slain. Symeon beheld their execution, and last of all he was put to death"; "Amongst these victims were bishops, presbyters, and other clergy"; "Symeon, standing by those who were to be slain, exhorted them to constancy"). The old "with his clergy" was a stretch; only "two aged presbyters of his own church" suffered with him. The new `not_for` line removes a false limit; Sozomen goes on to other martyrs in II.11-14 (fixer's lines; heading of II.11 not re-read by me).
- No new ranking, universal, scheme or causal link was added in any rewrite. No "modern", modern scholar's name or post-window year was added to an emic spoken field.

## Dates to restore

None. No AD year or span was removed or changed in any of the five diffs. "In the year 325" (jacob-nicaea), "about the year 201" (edessa-flood-201) and "a Greek historian of the next century" (basil-legend) stand as before.

## Rulings on the fixers' unsettled items

- basil-legend, item 1 (legend content rests only on the unvendored Vita): FAIR as attributed Tier 3 telling. Every such sentence is told as what "the later Life" says. The vendored editor's summary does not go against it: npnf213 line 10981 says Ephrem went "taking with him an interpreter, for he was unable to speak Greek", which fits "no common language"; his answering in Greek (line 11126) comes later in the Life as a wonder. "recognized each other in the Spirit" rests only on the unvendored Vita and stays attributed. Whether a Tier 3 legend may rest on an unvendored source goes to the project lead.
- basil-legend, item 2 (the editor Gwynn treats the visit as authentic): policy question; see "For the project lead".
- basil-legend, item 3 (`tellable_as` readability): the sentence is supported; readability is a gate question, not a truth fault. For the project lead.
- basil-legend, item 4 (dates): left, as the dates rule requires.
- edessa-flood-201, item 1 (dates): left, as the dates rule requires.
- edessa-flood-201, item 2 (Bauer/Barnard dispute in unspoken fields): policy; see below.
- ephrem-roll-and-vine, item 1 (Testament and summarized Life vendored without a source record): policy; see below. It also drives finding 1 above for the spoken-adjacent `absent_detail`.
- ephrem-roll-and-vine, item 2 (dates, code field): left.
- jacob-nicaea, item 1 (dates): left. Item 2 (`narrative_tier_justification` names Gennadius, Peeters, reconstructed lists): unspoken; policy. Item 3 (loose first loci kept with exact companion loci): acceptable.
- simeon-martyrdom, items 1 and 2 (code-field years; unspoken tier justification): left; policy.

## Second read of unchanged records

The unchanged list (/home/claude/work/p2/assign/syr_RS7b_unchanged.txt) is empty. No second read was possible.

## For the project lead

- Ephrem's Testament (vine dream in Ephrem's own voice, npnf213 lines 11780-11812) and the editor's summary of the later Life (roll vision, npnf213 lines 10895-10910; Basil visit, lines 10968-11131) sit inside the vendored npnf213 file but have no source record in this world. A source record would let ephrem-roll-and-vine and basil-legend use them, and would make the unspoken claims "neither is corroborated anywhere" (`narrative_tier_justification`) and "not something this world's material settles" (`divergence_note`) in ephrem-roll-and-vine plainly false.
- basil-legend: the unspoken `narrative_tier_justification` still names Eusebius of Emesa as the Syrian on unvendored scholarship, while the vendored editor's note names Eusebius of Samosata or Ephrem, and the vendored Gwynn dissertation (npnf213 lines 10622-10624, 11143-11160) treats the visit as real. Which line the world takes is a policy call.
- edessa-flood-201 and jacob-nicaea: unspoken fields carry scholarly names (Bauer, Barnard, Gennadius, Peeters) with no vendored text.
- simeon-martyrdom: years 341-344 in a code field; the vendored editor gives A.D. 343.

## For the build thread: same fault elsewhere

- syr.quote.basil-credits-a-syrian (`divergence_note`) and syr.source.basil-hexaemeron (`divergence_note`) both say basil-legend "names Eusebius of Emesa" on modern scholarship. After this pass that name survives only in basil-legend's unspoken `narrative_tier_justification`; the fixer held the claim as unvendored. These two notes should follow whatever the project lead decides.
- syr.quote.the-temple-of-the-church-of-the-christians, `modern_rendering`: "The city was filled with the sound of mourning." The vendored line 53 reads "lamentation". It is a rendering, not a quote, so not a fault by itself; noted because the fixer struck the same words from edessa-flood-201 when they stood in quotation marks.

## What was searched

- git diff base..HEAD for each of the five records; each record read whole in the working tree; each fixer notes file read whole.
- cic/texts/npnf208_basil-letters-select-works.xml: lines 16722-16738; whole file for "ephr".
- cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml: Sozomen III.16 lines 32040-32175 (for "basil", "caesarea", "deacon"); Sozomen II.9-10 lines 28866-29030; whole file for "Nisibis".
- cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml: Jerome 115 lines 41536-41552; Theodoret I.6 lines 6245-6262; II.26 lines 11051-11075; whole file for "Mygdonia".
- cic/texts/palladius_lausiac-history_clarke1918.txt line 471; cic/texts/palladius_paradise-v1-syriac_budge1907.txt lines 1289-1294.
- cic/texts/chronicle-of-edessa_cowper.txt lines 40-75, 250-258, 278-282, 368; whole file for "temple of the church" and "Nisib".
- cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 31280-31295.
- cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml: Hymns XIII-XIV lines 14688-14900; Hymn XVII lines 15185-15196; dissertation lines 10890-10912, 10968-11131 (for "interpret", "Greek"), 11780-11814; whole file for "Nicaea/Nicene".
- cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt for "ephr", "basil" (no Ephrem-Basil meeting found).
- records/syr for "champion of the faithful", "Eusebius of Emesa", "oldest hard fact", "royal scribes", "sound of mourning", "father and guardian"; the list of vendored paths named in records/syr/source/*.md.
- Not checked: Sozomen II.11-14 beyond the fixer's line numbers; any Basil writing not in npnf208 (none vendored).


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
