# syr full-read fix pass: independent review, round 2 (targeted recheck), part 9 (figure records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-syr`, HEAD `e6f81dc3`. Round 1 state `db7a083a`. Base of the pass `aeb86dcd`.

VERDICT: PASS. Blocking 0. Non-blocking 0. Round 1 items checked: 4 findings (2 blocking, 2 non-blocking), 1 faulty ruling, 0 dates to restore. All fixed.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| B1 | syr.figure.rabbula, `bridge_line` | yes | anf09, lines 1916-1920 (Hogg, section 16); syr.contested.diatessaron-name lines 46-47; syr.force.transmission-ending line 52 |
| B2 | syr.figure.jacob-of-nisibis, `bridge_line` | yes (other words) | npnf203, lines 11170-11177 (Theodoret II.26); syr.story.jacob-deliverance line 53 |
| N1 | syr.figure.papa-bar-aggai, `sources` (Synodicon locus) | yes, with the optional Bar Hebraeus entry 11 locus added | Synodicon (Chabot), lines 18882, 18892-18900, 18955-18960; Bar Hebraeus vol. III, lines 2059-2064 |
| N2 | syr.figure.simeon-bar-sabbae, `bridge_line` | yes | npnf202, lines 28996-29000, 29006-29008, 29020-29022 (Sozomen II.10) |
| Ruling | syr.figure.rabbula, "not our one woven Gospel" ruled STRETCH | yes (same fix as B1) | as B1 |
| Dates | none listed | not applicable | `git diff aeb86dcd e6f81dc3` on all nine records |

## Checks, record by record

### syr.figure.rabbula (B1 and the STRETCH ruling)

New `bridge_line`: "the bishop just past this world's horizon, who bade the churches provide and read the Distinct Gospel, the Gospels set apart".

Source, `cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml`, lines 1916-1919: "“Let the presbyters and deacons give heed that in all the churches there be provided and read a copy of the Distinct Gospel,” i.e., not the harmonized or mixed gospel." The contrast with the woven Gospel, which was Hogg's gloss, is gone. "provide and read" and "Distinct Gospel" match the rule's own words. "the Gospels set apart" glosses "Distinct" in a positive form and adds no contrast or ranking. The line now agrees with syr.contested.diatessaron-name (lines 46-47: "Rabbula's canon ... orders the Distinct Gospel read in all the churches; the phrase mixed gospel there is Hogg's own gloss") and syr.force.transmission-ending (line 52: "He ruled that the Distinct Gospel be provided and read in all the churches"). Fixed in the only field where the fault stood. The `sources` locus (lines 1914-1920) covers the passage. No other field changed this round.

### syr.figure.jacob-of-nisibis (B2)

New `bridge_line`: "the bishop later tellers remember praying on the wall of the city under siege".

Source, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 11171-11177: "besought the divine Jacobus to mount the wall ... So the divine man consented and climbed up into a tower ... On his prayer followed clouds of mosquitoes and gnats". The subject of "remember" is now later tellers, not the city. That matches syr.story.jacob-deliverance, `telling` (line 53): "The story of Jacob's prayer is a tale told of the siege, and Ephrem does not sing it." The fixer's words differ from round 1's only for readability; the meaning is the same. "on the wall" stands on "mount the wall" and "climbed up into a tower".

New `sources` locus: "II.26 (the siege of Nisibis and Bishop Jacobus; Ephraim begs Jacobus to mount the wall, he climbs a tower and prays, and gnats are sent; ... lines 11170-11177)". Checked: Book II, Chapter XXVI heading at line 11051 ("Of the siege of the city of Nisibis"); line 11170 begins "Therefore the excellent Ephraim"; line 11177 holds "On his prayer followed clouds of mosquitoes and gnats". Right division, right lines, attribution right. Entry has exactly `source_id`, `locus`, `license`.

The build body was removed, as the empty-body rule asks once a record changes. It held "512" (a manuscript year) in build commentary only; round 1 listed no date to restore for it. `dates.floruit` ("the city's remembered intercessor") carries the same attribution issue as B2, but it is a `dates` field left for the project lead by rule, so it is not raised.

### syr.figure.papa-bar-aggai (N1)

New Synodicon locus tail: "the same synod tells of rebel bishops rebuked by Mar Papa, lines 18892-18900". Checked in `cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt`: line 18892 begins Agapit's speech ("Alors l'évèque Agapit"), and lines 18898-18900 read "d'évèques rebelles et indociles qui, à cause de leur conduite honteuse , avaient reçu une réprimande sévère du saint et illustre grand prêtre, le fidèle Mar Papa". The joined clause from line 18882 ("ne veulent plus avoir de chef") is gone.

New Bar Hebraeus locus tail: "entry 11, tellers say Simeon was ordained while Papa still lived, by bishops who had left him, lines 2059-2066". Checked in `cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt`: line 2059 "11 .Po5i Fapam Simeon Barsabob", lines 2062-2064 "FerunthuncSimeonem,Papa adhuc vivente, ab episcopis qui ab isto re- cesserant ordinatum fuisse." "Ferunt" is "they say", so "tellers say" is right; "ab isto recesserant" is "had left him". The range runs two lines past the sentence, which does no harm. Both entries keep exactly `source_id`, `locus`, `license`; no duplicate. No spoken field changed; the `bridge_line` ("whose headship other bishops of the East fought in his own lifetime, as later tellers say") now has its strongest support named in its own record.

### syr.figure.simeon-bar-sabbae (N2)

New `bridge_line`: "the bishop who told the king he would not worship the sun, and who urged on the clergy who died before him".

Source, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 28996-29000: "On the same day a hundred other prisoners were ordered to be slain. Symeon beheld their execution, and last of all he was put to death. Amongst these victims were bishops, presbyters, and other clergy of different grades." Lines 29006-29007: "Symeon, standing by those who were to be slain, exhorted them to constancy". "the clergy who died before him" no longer makes all of them his own clergy. First clause unchanged and supported (lines 28993-28994). The existing locus (lines 28990-29030) covers both. The record had no body.

### Records with no change this round

syr.figure.bardaisan, syr.figure.marutha, syr.figure.aphrahat, syr.figure.ephrem, syr.figure.tatian: `git diff db7a083a e6f81dc3` shows no change. Round 1 raised no finding on them. Nothing to recheck.

## Dates

Round 1 listed no dates to restore. Across the whole pass (`git diff aeb86dcd e6f81dc3`), every year removed from these nine records was in a build body (Rabbula "306", "373", "410", "411-435"; Marutha "373-410"; Jacob "512"), or was moved and kept (Marutha "410" still stands in `bridge_line`). `names` and `dates` keep Rabbula's 411-435 and 435, Jacob's 309, 325, 338 and 350, and Simeon's 341 and c. 344. No restored dates contradict each other.

## Self-consistency

Each changed record read whole after the fixes. No field now contradicts another. No "modern", modern scholar's name or post-window year was added to a spoken field in this round. (Rabbula's `names` scholarly label keeps "411-435"; unchanged, and left for the project lead by rule.)

## Findings

None.

## What was searched

- Round 1 review file, part 9, read whole.
- `git diff db7a083a e6f81dc3` and `git diff aeb86dcd e6f81dc3` on all nine assigned records; the four changed records read whole at HEAD.
- Fixers' "Round 1 review fixes" sections for papa-bar-aggai, rabbula, jacob-of-nisibis and simeon-bar-sabbae.
- anf09 lines 1912-1922 (Hogg, section 16).
- npnf203 lines 11049-11051 (chapter heading) and 11166-11180 (Theodoret II.26).
- Synodicon (Chabot) lines 18878-18962.
- Bar Hebraeus vol. III lines 2055-2067.
- npnf202 lines 28990-29024 (Sozomen II.10).
- World records for consistency: syr.story.jacob-deliverance (lines 21-64), syr.contested.diatessaron-name (lines 17, 46-47), syr.force.transmission-ending (lines 19, 52-54).


## Disposition

Written by the build thread after the recheck, 2026-12-20. No finding. Nothing to apply. The records in this part stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
