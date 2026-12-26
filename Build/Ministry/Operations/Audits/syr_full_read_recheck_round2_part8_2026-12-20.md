# Syr full-read fix pass: independent review, round 2 (targeted recheck), part 8 (story records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo: /home/claude/cic-project, branch claude/records-full-read-syr, HEAD e6f81dc3. Round 1 state: db7a083a. Base of the pass: aeb86dcd.

VERDICT: PASS (0 blocking, 0 non-blocking; 5 of 5 round 1 findings fixed; 2 extra fixes checked and sound; 0 dates to restore, all dates verified as at base)

## Records in scope

| Record | Changed in this round (db7a083a to e6f81dc3)? |
|---|---|
| syr.story.basil-legend | yes: `absent_detail` |
| syr.story.edessa-flood-201 | yes: `narrative_tier_justification`, `text`, `telling`, `absent_detail`, `modern_contrast` |
| syr.story.ephrem-roll-and-vine | yes: `absent_detail` |
| syr.story.jacob-nicaea | yes: one `sources` locus, `tellable_as`, `text`, `telling`, `absent_detail`, `modern_contrast`, `use_note.means` |
| syr.story.simeon-martyrdom | no (round 1 passed it; notes file says "No change made") |

## Round 1 items and their outcome

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | Unscoped false limit in `absent_detail` (blocking) | ephrem-roll-and-vine | yes | npnf213 lines 11800-11812 (Testament, "There grew a vine-shoot on my tongue"); budge1907 ch. lviij lines 1289-1294 |
| F2 | Over-shrink: Jacob as father of the city (non-blocking, optional) | jacob-nicaea | yes | npnf213 Hymn XIV (div3 line 14790), lines 14886-14894; Hymn XIII lines 14690-14717; Hymn XVII line 15193 |
| F3 | Scribes and archive keepers conflated (non-blocking) | edessa-flood-201 | yes, in both fields | chronicle-of-edessa_cowper.txt line 59 |
| F4 | "people" against "men" (non-blocking) | edessa-flood-201 | yes | chronicle line 53 |
| F5 | Record-talk "attested", "recorded" in `absent_detail` (non-blocking) | basil-legend | yes, in other words | npnf202 lines 32064-32067; npnf203 line 41540; clarke1918 line 471 |
| R | Rulings: every ruling in round 1 found the sentence fair or sent the item to the project lead; none found a sentence faulty | all five | n/a | not re-raised (brief item 8) |
| X1 | Extra: Jacob at Nicaea voiced as "Later tellers say/place" in six fields | jacob-nicaea | yes, all six | npnf203 Theodoret HE I.6 lines 6224-6271; Gennadius ch. I lines 42122-42127 |
| X2 | Extra: Bauer/Barnard dispute dropped from `narrative_tier_justification` and `modern_contrast` | edessa-flood-201 | yes, both fields | every file named in records/syr/source/*.md searched (see below) |
| D | Dates to restore | all five | none listed; verified none removed | `git diff aeb86dcd e6f81dc3` on all five: "In the year 325", "about the year 201", "around the year 201", "year 513 of the Greeks", "in 325", "about the year 201" (means) all stand; no AD year or span removed |

## Detail of each check

F1, ephrem-roll-and-vine `absent_detail`. Now: "This chapter does not say when either was told, or by whom, or whether Ephraim knew of the first one." Applied as worded. The limit is now scoped to the Paradise chapter, which is true: budge1907 line 1291 opens "ACERTAIN man among the holy Fathers saw in a dream" and names no teller or time. It no longer contradicts the Testament at npnf213 lines 11800-11812. The other limits in this record's spoken fields were already scoped ("The Greek-based text of the same chapter has neither, and the chapter does not name the first dreamer"; "The chapter gives no date for the second"). Unspoken `narrative_tier_justification` ("neither is corroborated anywhere") is still the project lead's item from round 1 and is not re-raised.

F2, jacob-nicaea `text`. Now: "Ephrem's hymns for Nisibis name Jacob first of the three bishops who led the city through its sieges. They call him the one who begat its flock, and its wall." Hymn XIV, line 14886: "The first that begat the flock,—his bosom bare her infancy"; line 14891: "The first priest who begat her,—gave milk to her infancy". Hymn XIV is the hymn that follows Hymn XIII "Concerning Mar Jacob and his Companions" (line 14690) and keeps its scheme of the first, the next and the last priest. Hymn XVII line 15193 ("a wall as Jacob, and full of tenderness as Babu, and a treasury of speech as Valgesh") fixes Jacob as the first. The new `sources` locus ("Hymn XIV (the first priest who begat the flock and gave milk to her infancy; same file, lines 14886-14894)") points to the right lines and the right hymn; it quotes nothing in marks. The entry keeps exactly `source_id`, `locus`, `license`.

F3, edessa-flood-201. `telling` now: "drawn from the archives, where the city's scribes wrote it down and its archive keepers stored it." `absent_detail` now: "The account was written by the city's own scribes and kept in its archives". Line 59: "the scribes of Edessa, recorded this event ... and Bar Din and Bulid, who are prefects over the archives of Edessa, received and deposited it". Both roles are now right in both fields. No "filed" remains.

F4, edessa-flood-201 `text`. Now "more than two thousand men died in the water". Line 53: "there were killed by that occurrence more than two thousand men". `text` and `telling` now agree.

F5, basil-legend `absent_detail`. Now: "Apart from it, Sozomen tells of Basil's admiration, and Jerome and Palladius both name Ephrem a deacon of Edessa." The fixer changed the reviewer's opening to keep the YAML valid; the claims are the same. Sozomen III.16, npnf202 lines 32065-32066: "Basil ... was a great admirer of Ephraim, and was astonished at his erudition". Jerome, npnf203 line 41540: "Ephraim, ... deacon of the church at Edessa". Palladius, clarke1918 line 471: "Ephraim, the deacon of the Church of Edessa". "Attested" and "recorded" are gone from this field. The record parses, and "it" reads back to "the legend".

X1, jacob-nicaea, six fields. `tellable_as` "what later tellers say of our own bishop standing at the great council"; `text` "Later tellers say that Jacob, bishop of Nisibis, was among them"; `telling` "Later tellers place Jacob, bishop of Nisibis, among the bishops at the great council of Nicaea" and "They tell of Jacob as one voice from our Syriac-speaking frontier"; `absent_detail` "only his presence and his stand as later tellers give them" and "The telling keeps 'later tellers say' audible rather than claiming a document from his own time"; `modern_contrast` "It is what later tellers say of our own bishop's place at Nicaea, reasonably secure but not eyewitness record"; `use_note.means` "Later tellers place Jacob of Nisibis among the bishops at Nicaea in 325, though no document from that time backs it." The plural "later tellers" holds on two vendored writers after the world's years. Theodoret HE I.6, "General Council of Nicæa" (heading line 6226), lines 6252-6254: "James, bishop of Antioch, a city of Mygdonia, which is called Nisibis by the Syrians and Assyrians, raised the dead", among the council's bishops (line 6270, "the Council looked like an assembled army of martyrs"). Gennadius ch. I, npnf203 lines 42123-42127: "bishop of Nisibis ... He was also one of those who, in the Nicean council, by their opposition overthrew the Arian perversity". "Standing with those who confessed the Son as true God" fits Gennadius's line. No field now says "the tradition remembers" or "our tradition holds" (the word "tradition" stays only in the unspoken tier justification and in a `not_for` line, both untouched). The record reads as one voice: later tellers place him at Nicaea; Ephrem, in his own city and time, praises him as its wall and first father; Theodoret, named as writing after our years, calls him its bishop, guardian and commander in chief. No new ranking, universal, scheme or causal link.

X2, edessa-flood-201. `narrative_tier_justification` now: "The church-destruction line is told as the chronicle's own line; whether it stood in the first writing is held open, and no text vendored for this world takes up that question." `modern_contrast` now: "the detail that this world's earliest church building was destroyed in the flood may not have stood in the first writing. We hold that open rather than smoothing it over." I searched every file named in records/syr/source/*.md for "interpol", "Bauer", "Barnard", "church of the Christians", "Daisan", "flood", "513". No hit takes up whether the church line is original. Cowper's own introduction (lines 28-36) speaks only of the copyist disturbing the order of time; his notes (line 272, "Dionysius places this flood in A.D. 216") concern the date, not the church line. So the new unspoken claim is true, and dropping the named dispute removes an unvendored scholarly claim from the spoken `modern_contrast`. The new spoken wording is a hedge ("may not have"), matches `text` and `telling` ("Whether the line stood in the first writing, we cannot say"), and adds no scholar's name and no year after the window.

Whole read after the fixes. All five records parse as YAML; bodies are empty; every `sources` entry has exactly `source_id`, `locus`, `license`; no duplicate entries. basil-legend, edessa-flood-201, ephrem-roll-and-vine and jacob-nicaea each read consistently from `tellable_as` through `use_note`. simeon-martyrdom is unchanged since round 1.

## Findings

None.

## What was searched

- `git diff db7a083a e6f81dc3` (word diff) on the five records; `git diff --name-only db7a083a e6f81dc3 -- records/syr` (simeon-martyrdom not touched); `git diff aeb86dcd e6f81dc3` on the five, filtered for years and "century".
- Each changed record read whole in the working tree from `narrative_tier` to the end; front matter of jacob-nicaea `sources`.
- The "Round 1 review fixes" section of each of the five notes files in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/syr/.
- YAML parse of all five front matters; check of `sources` keys and duplicates.
- cic/texts/chronicle-of-edessa_cowper.txt lines 28-36, 53-59, 272; whole file for "interpol", "genuine", "later hand", "insert", "Daisan", "flood".
- cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml: hymn headings (lines 14657, 14690, 14790, 14923); Hymn XIII lines 14684-14720; Hymn XIV lines 14800-14830 and 14880-14896; Hymn XVII lines 15190-15195.
- cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml: I.6 lines 6224-6272; whole file for "Nisib"; lines 11110-11120 (editor's note); Gennadius ch. I lines 42120-42128.
- cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml lines 32064-32067; cic/texts/palladius_lausiac-history_clarke1918.txt line 471; cic/texts/palladius_paradise-v1-syriac_budge1907.txt lines 1286-1295.
- Every vendored file named in records/syr/source/*.md (22 paths, including both Synodicon editions, Parisot's Aphrahat, Patrologia Syriaca I.2, anf08, Bar Hebraeus) for "interpolat", "Bauer", "Barnard", "church of the Christians", and for the flood ("daisan", "flood ... edessa", "year 513", "diluv", "inond", "templum ecclesiae").
- Not re-checked: sentences round 1 already passed and this round did not touch; items round 1 sent to the project lead.


## Disposition

Written by the build thread after the recheck, 2026-12-20. No finding. Nothing to apply. The records in this part stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
