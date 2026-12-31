# Syriac world full-read fixes: independent review, round 1, part 7 (story records)

Reviewer: independent Opus review, round 1

Repo state read: branch `claude/records-full-read-syr`, HEAD `db7a083a2f9438d62af45883f0d5cc57f0918f46`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`.

VERDICT: REVISE (1 blocking, 8 non-blocking; 0 dates to restore)

| Record | Sentences changed (fixer's count) | Result |
|---|---|---|
| syr.story.abgar-addai-legend | 5 | Pass. All three spoken changes match the Doctrine of Addai lines. |
| syr.story.choirs-tradition | 14 (retold from Sozomen and Theodoret) | Pass with non-blocking findings 1 to 4. The new telling is true to both passages. The record no longer tells the choir tradition it is named for. |
| syr.story.ephrem-famine-death | 1 | Pass with non-blocking finding 9 (locus line numbers). |
| syr.story.jacob-deliverance | 4 | Pass with non-blocking findings 5 and 6. |
| syr.story.qyama-morning | 6 | Revise: blocking finding 7 (added source locus misreads its passage); non-blocking finding 8. |

## Findings

### 1. syr.story.choirs-tradition, `narrative_tier_justification` (unvoiced). NON-BLOCKING.
Words: "the earliest attestation is Jacob of Serug's memra, c. 500 - roughly 125 years after Ephrem's death". The record now tells Sozomen III.16 and Theodoret IV.26, not Jacob. So the field no longer describes the story told. Also, `syr.story.ephrem-famine-death` tells a story from the same Sozomen chapter (III.16, npnf202 lines 32138-32161) at Tier 2 ("collected tradition"). The new choirs telling still honors Tier 3 in its voice: every spoken sentence is framed "Later tellers tell", "In their telling", "the tellers say". That is more cautious than Tier 2, so nothing is overclaimed. But the justification is stale and the tier choice is now open.
Fix: replace the justification's first sentence with "Tier 3 (later tradition): the story is told by later historians, Sozomen and Theodoret, writing after this world's window; the separate claim that Ephrem founded the women's choirs comes only from a still later homily." Leave the tier number to the project lead (see "For the project lead").

### 2. syr.story.choirs-tradition, `text`, `telling`, `absent_detail`, `use_note.means`. NON-BLOCKING.
Words: text "These tellers do not say that Ephrem gathered the daughters of the covenant into choirs, or that he founded and led them."; telling "These tellers do not say that Ephrem founded or led choirs of women."; absent_detail "the claim that Ephrem himself founded and led choirs of women, which these tellers do not make."
Each limit is true of its passages. Sozomen III.16 (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 32085-32103) gives choirs only to Harmonius: "these verses he delivered to the choirs". Theodoret IV.26 (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 15057-15066) names no choirs or women. I searched the rest of Sozomen III.16 (lines 32103-32175) and found no women singers; the only women there are the woman who rebukes him and "he refrained from the very sight of women".
The problem is what the record no longer says. Its id, its `retrieve_when` ("whether Ephrem founded or led the women's choirs; how the later tradition remembered him"), its `not_for` lines and its `modern_contrast` all speak of "the women's choirs" as a known later claim. The spoken fields now never say that any teller makes that claim. A participant who asks "Did Ephrem lead women's choirs?" can now only be told "these tellers do not say so", which is easily heard as "no one says so". The world's own source record `syr.source.ephrem-vita-tradition` says the opposite: its `work` names "the choir-founding tradition", and its `attribution_status` says it is "licensed only for told-as-later-memory story records". Under this pass's rule the fixer could not voice Jacob's content from an unvendored source, so this is not an over-removal by the brief's test. But the record now answers its own purpose question thinly and a little misleadingly.
Fix, if the project lead keeps the unvendored rule: add one sentence to `text` and `telling` that states only the fact of a later claim, not its content: "A later telling, from after these tellers, says more about the choirs than they do." Otherwise see "For the project lead".

### 3. syr.story.choirs-tradition, `text`. NON-BLOCKING (over-shrinking).
Removed words: "The very music that had carried error became the carrier of the faith." This was not held; it went out with the Jacob telling. Theodoret IV.26 supports it directly (npnf203, lines 15062-15064): "Ephraim adopted the music of the songs, but set them to piety, and so gave the hearers at once great delight and a healing medicine." The new text keeps only "wrote songs of the same kind, true to the church's teaching".
Fix: after "true to the church's teaching." add "The tellers say the same music now gave the hearers both delight and healing."

### 4. syr.story.choirs-tradition, `modern_contrast`. NON-BLOCKING.
Words: "This world's own record marks it plainly as later memory instead: later tellers say Ephrem took up the tunes of Harmonius for true teaching, and they do not say that he founded the women's choirs." "It" is the choir-founding claim. After the colon nothing says any later memory makes that claim, so "marks it plainly as later memory" no longer follows.
Fix: "A modern reader is likely to take Ephrem's founding of the women's choirs as fact from his own lifetime. This world does not. The later tellers it draws on say only that Ephrem took up the tunes of Harmonius for true teaching."

### 5. syr.story.jacob-deliverance, `telling`. NON-BLOCKING.
Words: "Ephrem's hymns sing that Nisibis was saved when it was besieged. They say nothing of gnats." The notes say a grep of the Nisibene Hymns (npnf213 lines 13699-17504) "finds no gnat or mosquito". That is not so: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, line 16765, inside that range: "Thou penitent who strainest out gnats, and swallowest the just". It is a Gospel image, not the siege. In context the spoken line is fair, but it is literally false and the notes' search claim is wrong.
Fix: "They say nothing of a plague of gnats."

### 6. syr.story.jacob-deliverance, fixer notes, "Removed body (verbatim)". NON-BLOCKING (notes).
The notes give a body that begins "Re-derived from syrstory003 (Tier 2; kept deliberately distinct from the Tier 3 siege legend ...". That is the body of `syr.story.jacob-nicaea` (its own notes give the same block). The body actually removed from this record, per the diff, begins "Re-derived from syrstory006 (Tier 3), with both legacy corrections carried" and includes the verified gnats quotation. The record change is right; the notes misrecord it.
Fix: replace the notes' block with the removed lines from the diff.

### 7. syr.story.qyama-morning, `sources` (new entry for syr.source.ephrem-epiphany-hymns). BLOCKING.
Added locus: "Hymns II and X: one feast sings of the birth in the days of Augustus, and of the birth joined to the baptism (... lines 20137-20160 and 21133-21160)". It is offered as support for the spoken sentence "The feast this season keeps the Lord's birth and his baptism together, in one observance."
Hymn X does not speak of a feast or a calendar. The words are about the course of Christ's life (npnf213, lines 21157-21160): "His Birth flowed on and was joined to His Baptism;—and His Baptism again flowed on even to His Death;—His Death led and reached to His Resurrection,—a fourfold bridge unto His Kingdom". Using it as a witness to one observance misreads it. Hymn II is a birth hymn with the response "To Thee be praise Who in this feast makest all to exult!" (lines 20141-20142), inside the cycle "Fifteen Hymns For the Feast of the Epiphany" whose Hymn I ends on the baptism ("The heavens are opened, the waters break forth, the dove is in glory", line 20130). That pairing is the only vendored basis, and the world's own source record warns against leaning on it: `syr.source.ephrem-epiphany-hymns` `attribution_status` reads "disputed - Beck argued the Epiphany cycle is not authentically Ephrem's ... the Epiphany-specific material appears only in ninth-century manuscripts".
Ruling on the spoken sentence: fair for a declared Tier 4 composite marked Inferential-Thin, but thin. The locus overstates its support.
Fix: replace the locus with "Hymns I-II: in the cycle for the feast of the Epiphany, Hymn I sings the baptism and Hymn II sings the birth 'in this feast'; the cycle's authorship is disputed (cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 20126-20160)". Drop Hymn X.

### 8. syr.story.qyama-morning, `absent_detail`, `retrieval.prefer_instead`, `narrative_tier_justification`. NON-BLOCKING.
The fixer removed "as this city then did" and "belongs to pre-363 Nisibis specifically" because only Beck's judgment ties the combined feast to Nisibis. The fixer kept "must not be generalized to Edessa after the move or to the Persian-side communities" (absent_detail), and left "the calendar detail does not travel" (prefer_instead) and "the calendar finding specific to pre-363 Nisibis" (tier justification). These rest on the same judgment. The kept guard also implies that Edessa after 363 kept the feasts apart, which no vendored text says. I searched the Nativity Hymns (npnf213 lines 17505-20027) and Epiphany Hymns (lines 20028-21772) for Nisibis, Edessa and January and found no place tie in the hymn text.
Fix (absent_detail): "The calendar detail (birth and baptism kept together) is told for this scene only. It must not be told as the practice of every Syriac community." Make the same change to the prefer_instead line: "other places or times (the calendar detail is told for this scene only)".

### 9. syr.story.ephrem-famine-death, `sources` (new Palladius Paradise entry). NON-BLOCKING.
Locus: "lines 1293-1294". In cic/texts/palladius_paradise-v1-syriac_budge1907.txt, line 1293 holds the whole cited account ("he began to fence off in the streets places ... three hundred beds ... every day he performed for them ... the constant service"); line 1294 is blank; the end of the famine and the death are on line 1295 ("when that year of famine had been fulfilled"). The notes also cite "budge1907, line 1294" for "died after a month".
Fix: locus "line 1293"; in the notes, cite line 1295 for the death after a month.

## Checks that passed (changed sentences)

- abgar-addai-legend, text: "the work he was sent for was finished, and he was going up to his Father" matches cic/texts/addai_doctrine-of-addai.txt line 27: "that for which I was sent here is now finished, and I am going up to my Father, who sent me". "He lodged with Tobias, son of Tobias the Jew" matches line 29: "he dwelt at the house of Tobias, son of Tobias the Jew". "Years after Abgar died, one of his sons had Aggai's legs broken, and Aggai died before he could ordain Palut" matches line 87 ("years after the death of Abgar the king, one of his rebellious sons ... sent, and broke his legs, as he was sitting in the church and expounding") and line 89 ("he died suddenly and quickly, he was not able to place the hand upon Palut"). The old "struck down by a rival" and "finish his work where he was" were rightly changed. New absent_detail keeps "not as history" and adds no claim. Removed "The community wrote its longing for legitimate origin into its past": no vendored passage; removal warranted.
- choirs-tradition, text and telling: every sentence matches Sozomen III.16 (npnf202 lines 32085-32103: "was the first to subdue his native tongue to meters and musical laws"; "not altogether free from the errors of his father"; "charmed with the elegance of the diction and the rhythm of the melody"; "apprehensive, lest they should imbibe the same opinions"; "composed similar poems in accordance with the doctrines of the Church"; "From that period the Syrians sang the odes of Ephraim according to the law of the ode established by Harmonius") or Theodoret IV.26 (npnf203 lines 15057-15066: "These songs are still used to enliven the festivals of our victorious martyrs"). Both are later historians and are voiced as "later tellers". No editor's note is voiced (the footnotes at lines 15054-15056 giving Harmonius's date and Bardesanes' birth year are not used). No ranking, universal or scheme was added.
- ephrem-famine-death, absent_detail: the old limit ("how the work was organized day to day ... not told") was false against Budge line 1293 ("every day he performed for them ... the constant service of which they were in need") and Clarke line 471 ("provided day by day hospitality and assistance"). The new wording is true.
- jacob-deliverance: Theodoret II.26 (npnf203 lines 11171-11173) says "besought the divine Jacobus to mount the wall ... So the divine man consented and climbed up into a tower". No "aged" or "old man" for Jacob in Theodoret II.26 or in Nisibene Hymns XIII-XIV (lines 14690-14923); the "old man" hits at lines 15237, 15328 and 15527 are in the hymns on Abraham and do not name Jacob. Removal warranted. No Sapor, Shapur or named Persian king in the Nisibene Hymns text (lines 13699-17504); the only "Persian" hit is the editor's heading "The Persian Invasion" at line 13712. Moving Shapur's name into "In the tale" is right.
- qyama-morning: "until the whole gathering holds the argument by heart" has no support in Nisibene Hymns, Sozomen III.16 or Theodoret IV.26; removal warranted. "accounts" for "sources" is a wording fix only.

## Front matter checks

All five: no confidence mark changed; `use_note.status` is provisional; body empty after the closing `---`; `use_note.means` is one sentence; `not_for` has three lines; no "modern", modern scholar's name or post-window year in `text`, `telling` or `tellable_as`; no record-talk word ("source", "record", "survives", "attested", "documented", "preserved", "evidence") in those fields. None is a quote record.

## Dates to restore

None. In syr.story.choirs-tradition the fixer removed "A century and more after Ephrem died" (text), "around the year 500" and "more than a century after Ephrem died" (telling), and "in a homily about the year 500" (use_note.means). These went out with the whole Jacob of Serug telling, not because of their dating, and they would be wrong for the new Sozomen and Theodoret telling. So they are not dates to restore under this pass's rule. If the Jacob telling comes back, they come back with it.

## Rulings on the fixers' unsettled items

- choirs-tradition, dates: not a date-only removal (see above). Policy part goes to the project lead.
- choirs-tradition, possible new source records (Jacob's memra; Ephrem's Hymns against Heresies in the vendored Benedictus edition): policy, to the project lead.
- choirs-tradition, "a thinner answer than before": fair, but see finding 2. The answer is true and now risks being heard as a wider limit.
- abgar-addai-legend, dates (years 200-410, "c. 200 attested start"): unvoiced or in use_note; policy, left.
- abgar-addai-legend, citation specificity A with locus "whole text": policy, to the project lead. The new line-level entry covers only the changed sentences.
- abgar-addai-legend, footnote 86 (line 269) calls the Palut paragraph a later insertion: rightly not voiced. The record tells Palut as part of "our own story", which is supported (line 89). Fair.
- ephrem-famine-death, dates (372-373, Palladius c. 420): policy, left.
- ephrem-famine-death, two Palladius recensions differ: fair. "The early notices" picks no reading; "a month later by one account and a few days later by another" is supported by Palladius ("died after a month", Clarke line 471) and Sozomen ("after the lapse of a few days, he expired", npnf202 line 32161).
- jacob-deliverance, candidate siege years 338, 346, 350: policy, left.
- qyama-morning, "handed to Persia in 363" and years 337-363: policy, left. The cession itself is supported (Socrates, npnf202 line 11697, "giving up also Nisibis").
- qyama-morning, `tellable_as` readability: not a claim; outside this review's scope; pre-existing.

## Second read of unchanged records

The unchanged list (/home/claude/work/p2/assign/syr_RS7a_unchanged.txt) is empty. No second read was possible.

## For the project lead

1. syr.story.choirs-tradition: the world's source record `syr.source.ephrem-vita-tradition` licenses Jacob of Serug's homily "only for told-as-later-memory story records", which is what this record used to be. This pass's rule removes anything resting on an unvendored source. The two rules conflict here. Should a story record voice an unvendored, in-copyright source as later memory when the world's source record licenses it for that use? Until you rule, the record cannot say who claims Ephrem founded the choirs (finding 2).
2. syr.story.choirs-tradition: with the Sozomen and Theodoret telling, is Tier 3 still right, given that `syr.story.ephrem-famine-death` uses the same Sozomen chapter at Tier 2? And does the record id still fit a story that is now about the tunes of Harmonius?
3. syr.source.ephrem-epiphany-hymns: the combined birth-and-baptism feast in `syr.story.qyama-morning` rests on a hymn cycle the source record calls disputed. Is that enough for a Tier 4 scene?
4. Possible new source record: cic/texts/ephraim_opera-syriace-latine-t2-sermones-adversus-haereses-syr-lat_benedictus1740.txt is vendored and has no syr source record. Its Hymn LIII is Ephrem's own word on Bardaisan's hymns (as the fixer noted).

## For the build thread: same fault elsewhere

- syr.story.jacob-deliverance notes carry the removed body of syr.story.jacob-nicaea (finding 6).
- syr.term.madrasha `senses.evidential` tells the same Harmonius account ("Later tellers say Harmonius ... gave his songs ... to choirs in Osroene. They say Ephrem learned those meters and that music"). It agrees with the new choirs telling; no fault, listed only so both stay in step.

## What was searched

- Diffs base to HEAD for all five records; each record read whole at HEAD; each notes file read.
- Sozomen III.16: npnf202 lines 32075-32175 (whole Ephraim passage). Theodoret IV.26: npnf203 lines 15045-15070. Theodoret II.26: npnf203 lines 11045-11050 and 11125-11190.
- Doctrine of Addai lines 25, 27, 29, 75, 87, 89.
- Palladius: Budge Paradise lines 1288-1297; Clarke line 471.
- Nisibene Hymns range npnf213 lines 13699-17504: grep for Sapor, Shapur, Persia, "king of", gnat, mosquito, aged, "old man"; read the hits at 13712, 14019, 15237, 15328, 15527, 16765; hymn headings 14449-15460.
- Epiphany Hymns: npnf213 lines 20028-20040, 20130-20162, 21128-21162. Gwynn's introduction lines 11235-11258 (editor's account of a nuns' choir; not voiceable).
- Ephrem, Prose Refutations (Mitchell): grep for psalm, hymn, song, melody, tune, sweet; read lines 975-990 and 2498. No passage says Mani's songs charmed Edessa or that the people were charmed by Bardaisan's songs.
- Harmonius across all vendored .txt files and npnf2 and anf XML files: only Sozomen and Theodoret name him among files with syr source records.
- Source records read: syr.source.ephrem-vita-tradition, syr.source.ephrem-epiphany-hymns, syr.source.ephrem-prose-refutations, syr.source.palladius-paradise-syriac.
- Other syr records grepped for Tobia, Aggai, "struck down by a rival", choir, Jacob of Serug: syr.figure.ephrem, syr.term.qyama, syr.term.madrasha, syr.force.transmission-ending, syr.gravity.covenant-life; all consistent with the changed records.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
