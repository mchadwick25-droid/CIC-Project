# Review of the syr full-read fix pass, part 10: contested-claim and demonstration records

Reviewer: independent Opus review, round 1

Date: 2026-12-20. Repo `/home/claude/cic-project`, HEAD `db7a083a2f9438d62af45883f0d5cc57f0918f46`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`. Read-only; this file is the only write.

VERDICT: REVISE. 3 blocking, 4 non-blocking. Dates to restore: 0.

## Changed records

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| syr.contested.aphrahat-episcopacy | 6 changed, 1 held | REVISE: one false limit (finding 1); two non-blocking (findings 1b, 5) |
| syr.contested.edessa-origins | 5 changed, 1 held | REVISE: one misleading use of Pratten (finding 2) |
| syr.contested.jacob-death-year | 5 changed (plus `use_note.means`), 1 held | REVISE: Theodoret's editor misreported (finding 3); one non-blocking (finding 7) |
| syr.contested.papa-primacy | 1 changed, 1 held | PASS WITH NON-BLOCKING (finding 6, notes only) |
| syr.demo.physician | 2 changed | PASS WITH NON-BLOCKING (finding 4) |
| syr.demo.someone-like-me | 1 changed | PASS |

Front matter, all six: no confidence field changed in any diff. `use_note.status` is `provisional` on all four contested records (three moved from `reviewed`; papa-primacy was already provisional). The two demonstrations have no `use_note`. Bodies are empty in all six. Each `use_note.means` is one sentence; no `not_for` list is over four lines. No record-talk words in the emic spoken turns of the two demonstrations. No quote records in this set.

## Findings

### 1. BLOCKING. syr.contested.aphrahat-episcopacy, `held_against[2]`: false limit

Record: "the only text that names his see is a heading in a manuscript dated 1364, calling him 'Bishop of Mar Mathai'. It is very late. Gwynn, who accepts it, can only guess that it came from a collection made by Bar Hebraeus"

The quoted span "Bishop of Mar Mathai" matches npnf213 line 13229 ("Jacob, Bishop of Mar Mathai"), and "very late" matches line 13225 ("in a very late ms."). The limit "the only text that names his see" does not hold. Gennadius, about 495, gives the author of these same books a see. `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 42120-42134 (Gennadius, De viris illustribus I): "James, surnamed the Wise, was bishop of Nisibis the famous city of the Persians ... All his writings are contained in twenty-six books namely On faith, Against all heresies, On charity towards all, On fasting, On prayer ...". The record's own source, Gwynn's introduction, says the same: npnf213 lines 13151-13155: "Misled by it, the Armenian translator, and Gennadius in his biographical work, fell into the error of identifying the Jacob who wrote the Demonstrations with a namesake, the earlier and more conspicuous Jacob of Nisibis". So two earlier witnesses (the Armenian version and Gennadius) made the author a bishop with a named see. Gwynn judges that a mix-up, but the texts exist, and a voice told "the only text" would deny them. The npnf203 file has a source record in this world (syr.source.jerome-de-viris; it names div v.iii, Jerome, not v.iv, Gennadius), and the Gwynn passage sits under the record's own source.

1b (part of the same fix, non-blocking on its own). "can only guess" slants Gwynn. Lines 13392-13405 (note 341): "An examination of this ms. leads to the conclusion that its scribe was probably well informed in this matter ... It may be conjectured that this ms. ... may have obtained this passage of Aphrahat, and the heading which assigns his see, from some collection made by Gregory". He offers a reasoned guess and calls the scribe "probably well informed".

Minimal fix: "Only a heading in a manuscript dated 1364 gives him a see of his own, calling him 'Bishop of Mar Mathai'. It is very late. Gwynn accepts it and guesses that it came from a collection made by Bar Hebraeus. Earlier, the Armenian version and Gennadius made the author a bishop of Nisibis, but only by mixing him up with Jacob of Nisibis."

### 2. BLOCKING. syr.contested.edessa-origins, `held_against[3]`: Pratten quoted against his own view

Record: "outside the legend, no early writing tells by what route or hands Christianity first reached Edessa. Pratten grants that it came early, but says of the date: 'How early, is not so certain.'"

The quoted span is exact: `cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml`, lines 60919-60920: "How early, is not so certain." But Pratten's next sentence answers that question. Lines 60920-60923: "But the evidence furnished by the later portions of these Documents, which there is nothing to contradict and much to confirm, proves that early in the second century Christianity had already made many converts there." Cutting the quote at "not so certain" makes Pratten sound unsure of the date when he holds it proven for the early second century. The first sentence (no early writing gives the route) is fair; I searched the same files the notes list and found no route outside the Addai story.

Minimal fix: "outside the legend, no early writing tells by what route or hands Christianity first reached Edessa. Pratten says 'How early, is not so certain,' but he holds that it had many converts there early in the second century."

### 3. BLOCKING. syr.contested.jacob-death-year, `held_against[2]` and `concedes`: Theodoret's editor misreported

Record, `held_against[2]`: "Gwynn, and the charge reported by Theodoret's own editor, hold that he confused the sieges". Record, `concedes`: "and the later editors of both volumes side with 338."

The editor's note is `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 4022-4035 (note 127): "Ceillier (x. 42) repeats the charge of distinct errors in chronology in ... (e) the siege of Nisibis in 350 confounded with that of 359 ... According to Valerius Volagesus, and not Jacobus, was bishop of Nisibis in 350." Two problems. First, the charge he reports is a confusion of 350 with 359, not of Jacob's siege with the siege of 350. In a sentence about the 338 and 350 sieges, "the sieges" reads as Gwynn's confusion, which it is not. Second, the editor only reports Ceillier and Valesius. He gives no year for Jacob's death and says nothing of 338, so "the later editors of both volumes side with 338" is unsupported for him. Gwynn does hold 338 (npnf213 lines 11989-11991: "The siege in which St. Jacob was within the city took place in the year 338, and he died the same year").

Minimal fix, `held_against[2]` last clause: "Gwynn holds that he confused that siege with Jacob's siege of 338. Theodoret's own editor reports Valesius's view that Volagesus, not Jacob, was bishop in 350." Minimal fix, `concedes`: "and Gwynn, the editor of Ephrem's volume, sides with 338."

### 4. NON-BLOCKING. syr.demo.physician, `exchange[1].text`, sentence 1: narrowed to one teacher

Record: "We would call him by a name our teacher gave him: the Physician."

Removing "most often" was right; no passage ranks the names. But the rewrite reads as if Aphrahat gave the name, and it drops the poet. Hallock lines 39-41 have Aphrahat say "our wise Physician" and "our illustrious Physician", with "our" showing a name already shared. Ephrem uses it too, in a source this record now cites: npnf213 line 23613 (On Our Lord): "He was the good Physician, who came forth to go to the sinful woman"; line 24455 (On the Sinful Woman): "lo! the great Physician is in thy house"; line 17871 (Nativity hymns): "Blessed be the Physician Who came down". Minimal fix: "We would call him by a name both our sage and our poet used: the Physician."

### 5. NON-BLOCKING. syr.contested.aphrahat-episcopacy, `use_note.means` against `concedes`

`use_note.means` (unchanged): "resting on an inference from Demonstration 14's synodal circular". The new `concedes`: "Gwynn argues from it, and from the 1364 heading, that he was a bishop". Gwynn does argue from both (npnf213 lines 13388-13391: "evidence confirmed by, and in its turn confirming, the statement of the fourteenth-century scribe"). The record now gives two grounds in one field and one in another. Minimal fix to `means`: "resting on an inference from Demonstration 14's synodal letter and on a very late heading".

### 6. NON-BLOCKING. syr.contested.papa-primacy, notes accuracy (no record change asked)

The notes say under Held claims: "the Chronicle of Seert is not vendored". Two parts of it are vendored: `cic/texts/chronicle-of-seert_histoire-nestorienne-premiere-partie-fasc2-patrologia-orientalis-5-ara-fra_scher-dib1910.txt` and `...seconde-partie-po13-ara-fra_scher1919.txt` (REGISTRY.yaml lines 9622 and 17935). Neither has a source record in this world, and the vendored first-part file reaches Papa only in its index (line 16985: "Papa. catholicos, 20, 28. 67. 82. 86."); the part that tells of Papa is not in it. So the removal stands under the brief's test. The note's reason should read "not vendored for Papa's years and no source record in this world". The new `held_against[1]` is fair: Bar Hebraeus vol. III lines 2504-2516 set the editors' note beside "Act. martt. orientt." and give the twenty-year vacancy.

### 7. NON-BLOCKING. syr.contested.jacob-death-year, `concedes`: hedge dropped

`held_against[1]` says Ephrem's hymns tell for 338 only "on that reading" (Gwynn's naming of the three bishops, npnf213 lines 12095-12098, note 285). `concedes` then sets "Ephrem's hymns" against Theodoret as a plain witness. The hymn itself names no year and, in this translation, no names (Hymn XIII.1-2, lines 14690-14704; Hymn XVII.2, lines 15128-15132). Minimal fix: "Theodoret's story against the Chronicle of Edessa and Ephrem's hymns as Gwynn reads them".

## Dates to restore

None. No AD year or span was removed or changed for resting on an editor's dating. In aphrahat-episcopacy, "fourteenth-century" became "dated 1364", a year Gwynn's text gives (line 13225); that keeps the date. In jacob-death-year, "350" left with the Chronicon Paschale claim, which was removed because the vendored report of that chronicle says the opposite (npnf213 lines 12189-12193), not because of its dating; `use_note.means` still voices 350.

## Rulings on the fixers' unsettled items

- aphrahat-episcopacy, dates (`use_note.years` 336-345, "1364"): policy; left as is. See "For the project lead".
- aphrahat-episcopacy, Gwynn's introduction outside the source record's div: policy.
- edessa-origins, dates ("early fourth century", "c. 200", "the 201 flood", "160-170"): policy. "160-170" is Pratten's own (anf08 line 60895), so it is not an editor-only year in question; the 201 flood rests on Cowper's year 513 and his note.
- edessa-origins, `claim` readability: not a truth question; policy.
- edessa-origins, syr.source.segal-edessa still listed: no sentence rests on it alone; I confirm. Policy whether to drop the listing.
- jacob-death-year, dates: policy.
- jacob-death-year, whether `formation_confidence: Contested` should stand: policy. I note only that the record is now true as Contested once finding 3 is fixed, since Theodoret's narrative and the Chronicle of Edessa do conflict.
- jacob-death-year, Gwynn's introduction outside the source record's div; `claim` readability: policy.
- papa-primacy, `concedes` quoting 'settled parallel hierarchy' and 'no real structure': fair. They name the record's own claim and its opposite pole; neither is presented as a text's words.
- papa-primacy, dates: policy.
- someone-like-me, long unvoiced `divergence_note`: policy.
- physician: none.

## Second read of unchanged records

Only two records were left unchanged, so I read both: syr.demo.authority and syr.demo.woman-authority. No faulty sentence found.

syr.demo.authority. Checked: Nisibene Hymn XVII.11 (npnf213 lines 15188-15194, "a wall as Jacob, and full of tenderness as Babu, and a treasury of speech as Valgesh"); XVII.4 (15140-15145, "length of days proved him as a crucible"); XVII.6 (15155-15158, "the Hand to his disciple, the Throne ... the Key ... the Flock"); XV.9 (14958-14961, "a solitary recluse from his early days"); Parisot Dem. XIV.1 (aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt, lines 33066-33080, "[nos] episcopi, presbyteri, diaconi, totaque ecclesia Dei"). The letter sentence follows the Parisot reading, which the vendored edition prints; Gwynn calls the reading disputed (npnf213 lines 13305-13318). The sentence is fair, but see the build-thread note below on how it sits beside aphrahat-episcopacy.

syr.demo.woman-authority. Checked: Dem. VI (npnf213 lines 25843-25846 and 25929-25951); Hymn XXI.5 (15491-15494); Hymn VI.26 (14360-14368, "my virgins with their fasts"); Hallock VII.20 (line 57, "everyone who has offered himself and put on arms is derided if he turns back"). Limit "In named office we cannot show you a woman at all": I searched for deaconesses in the Synodicon, Doctrine of Addai, NPNF 13, Chronicle of Edessa, Bar Hebraeus vol. III, ANF 8 and Palladius's Paradise. The only ordination of a deaconess is in the Synod of George I (Synodicon line 32403, a synod of the 670s), outside the window. ANF 8's Doctrine of Addai speaks of "the entire state ... of the men and the women" in "watchfulness touching the ministry" (lines 62415-62428), but names no office; the bracket naming deaconesses is the American editor's. The limit holds. "We hold not one line written by a woman of our own": no vendored file named by this world's source records has a woman author. True.

## For the project lead

- Dates rule (pending): `use_note.years` and "1364" in aphrahat-episcopacy; "c. 200", "201", "early fourth century" in edessa-origins; "c. 309", "325", "337/338", candidate years in jacob-death-year; "341", "c. 344", "410", "424", "344" in papa-primacy. All left as they were.
- Gwynn's introductions in NPNF 13 (divs iii.iii.ii and iii.iii.iii) are now cited under source records that name other divs. The same is true of Gennadius (npnf203 div v.iv) under syr.source.jerome-de-viris (div v.iii). A source record for the NPNF 13 introductions, and one for Gennadius, would settle this.
- Whether syr.contested.jacob-death-year should stay `Contested` now that the vendored editors favor 338.
- The Chronicle of Seert is vendored (two Patrologia Orientalis volumes) but has no syr source record, and the volume that covers Papa is not vendored.

## For the build thread: same fault elsewhere

- syr.figure.jacob-of-nisibis, `dates.died`: "the Chronicon Paschale has him defending Nisibis in 350". This is the claim the fixer removed from jacob-death-year as contradicted: npnf213 lines 12189-12193 report that the Paschal Chronicle "makes Vologeses (Valgesh), not Jacob, Bishop of Nisibis in 350", and that it "does not say that he was Bishop at the time of the siege". The same field leans on the unvendored Martyrologium Hieronymianum. The `name` line there also says "died 338 or 350 - a genuine primary-source conflict".
- syr.gravity.authority-ambiguity, `description` and `held_against`, and syr.demo.authority: "Aphrahat writes a letter in the name of bishops, priests, deacons and the whole church". This follows Parisot's text and is fair, but aphrahat-episcopacy now says the opening "can be read with the bishops either as the writers or as the people written to". The project may want one telling across the three.
- syr.source.bar-hebraeus-chronicon-ecclesiasticum, body line 39: names the Chronicle of Seert as a ground for the succession being "chronicle-derived". Unvoiced; listed for consistency only.

## What was searched

- Diffs base to HEAD for all six changed records; working-tree text of all eight records; the fixer notes for all eight.
- npnf213 (Gwynn's introductions to Aphrahat and to Ephrem; Nisibene Hymns VI, XIII, XV, XVII, XXI; Homilies On Our Lord and On the Sinful Woman; "Physician" across the file; "Mar Math"/"Mar Matt" across all vendored files).
- npnf203 (Jackson's introduction note 127; Theodoret HE II.26 and its notes for any year or editor comment; Gennadius I on James of Nisibis; "Nisib" across the file).
- npnf201 (McGiffert on HE I.13, lines 9450-9512); chronicle-of-edessa_cowper.txt line 26; anf08 lines 60794-60928 and the Doctrine of Addai deaconess note.
- Bar Hebraeus vol. III lines 2498-2520; Hallock lines 38-41, 57, 60; Parisot lines 33060-33112.
- Deaconess terms across the seven files named above; the Synodicon section heading before line 32403.
- File list and REGISTRY.yaml for the Chronicle of Seert; all syr source records for their vendored paths.
- grep of records/syr for "Paschal", "marginal note", "anachronis", "Mar Matt", and Aphrahat's rank.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
