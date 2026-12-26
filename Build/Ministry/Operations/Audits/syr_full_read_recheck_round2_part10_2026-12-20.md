# Recheck of the syr full-read fix pass, part 10: contested-claim and demonstration records

Reviewer: independent Opus review, round 2 (targeted recheck)

Date: 2026-12-20. Repo `/home/claude/cic-project`, branch `claude/records-full-read-syr`, HEAD `e6f81dc3`. Round 1 state `db7a083a`; base `aeb86dcd`. Read-only; this file is the only write.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking, 1 non-blocking. All 3 round 1 blocking findings fixed; all 4 non-blocking findings applied. Dates to restore: none were listed, and none were lost.

## Table of round 1 items

| Round 1 item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking): false limit "the only text that names his see" | syr.contested.aphrahat-episcopacy, `held_against[2]` | yes | npnf213 lines 13151-13155 (Gwynn on the Armenian translator and Gennadius); 13225-13229 (1364 heading); npnf203 lines 42120-42134 (Gennadius) |
| Finding 1b: "can only guess" | syr.contested.aphrahat-episcopacy, `held_against[2]` | yes | npnf213 lines 13392-13405 (note 341) |
| Finding 2 (blocking): Pratten cut short | syr.contested.edessa-origins, `held_against[3]` and locus | yes | anf08 lines 60918-60923 |
| Finding 3 (blocking): Theodoret's editor misreported | syr.contested.jacob-death-year, `held_against[2]` and `concedes` | yes, in both fields | npnf203 lines 4022-4035 (note 127); npnf213 lines 11989-11994, 12098-12101 |
| Finding 4 (non-blocking): Physician name narrowed to one teacher | syr.demo.physician, `exchange[1].text` and Ephrem locus | yes (see finding 1 below on a side effect) | Hallock lines 39, 41; npnf213 line 24455 |
| Finding 5 (non-blocking): `means` gave one ground | syr.contested.aphrahat-episcopacy, `use_note.means` | yes | npnf213 lines 13388-13391 |
| Finding 6 (non-blocking): notes on the Chronicle of Seert | syr.contested.papa-primacy, notes only | yes (notes corrected; no record change, none asked) | notes file "Round 1 review fixes" |
| Finding 7 (non-blocking): hedge dropped on Ephrem's hymns | syr.contested.jacob-death-year, `concedes` | yes | npnf213 lines 12095-12098 (note 285) |
| Build-thread note: one telling of Demonstration 14's opening | syr.demo.authority, `exchange[1].text` and new Parisot source | yes (softened) | Parisot lines 961-967 (preface), 33095-33109 (Dem. XIV.1); npnf213 lines 13305-13322; syr.contested.aphrahat-episcopacy `held_against[0]` and `concedes` |
| Dates to restore | (none listed) | n/a | `git diff aeb86dcd e6f81dc3` on all eight records: no year voiced at base is missing except the Chronicon Paschale "350" in jacob-death-year, which round 1 ruled removed for being contradicted, not for its dating; "350" still stands in that record's `held_against[2]`, `held_against[3]` and `use_note.means` |
| Rulings found faulty | none | n/a | Round 1 found no ruling faulty; policy items left for the lead are not re-raised |

## Checks of each fix

### syr.contested.aphrahat-episcopacy

New `held_against[2]`: "only a heading in a manuscript dated 1364 gives him a see of his own, calling him 'Bishop of Mar Mathai'. It is very late. Gwynn accepts it and guesses that it came from a collection made by Bar Hebraeus. Earlier, the Armenian translator and Gennadius made the author Jacob, bishop of Nisibis; Gwynn holds that they mixed him up with that more famous namesake".

- The false limit is gone. "a see of his own" sets the 1364 heading apart from the Nisibis see the earlier witnesses gave by confusion. True.
- "Bishop of Mar Mathai" matches npnf213 line 13229: "of the Sage Aphrahat, who is Jacob, Bishop of Mar Mathai." "very late" matches line 13225: "in a very late ms." "dated 1364" matches line 13226.
- "Gwynn accepts it and guesses": note 341, lines 13392-13405: "its scribe was probably well informed in this matter ... It may be conjectured that this ms. ... may have obtained this passage of Aphrahat, and the heading which assigns his see, from some collection made by Gregory". Fair.
- "the Armenian translator and Gennadius made the author Jacob, bishop of Nisibis": lines 13151-13155: "the Armenian translator, and Gennadius in his biographical work, fell into the error of identifying the Jacob who wrote the Demonstrations with a namesake, the earlier and more conspicuous Jacob of Nisibis". Gennadius himself, npnf203 line 42120: "James, surnamed the Wise, was bishop of Nisibis". The judgment is named as Gwynn's ("Gwynn holds"), which is more careful than round 1's wording. "more famous" for "more conspicuous" is fair.
- New locus lines 13148-13156 hold that passage. Three keys only; well formed.
- `use_note.means` now "resting on an inference from Demonstration 14's synodal letter and on a very late heading": agrees with `concedes` and with lines 13388-13391.
- Whole record read: `held_against[0]`, `concedes` and `means` now tell one story. No "modern", no scholar voiced in an emic field (the record is etic).

### syr.contested.edessa-origins

New `held_against[3]` clause: "Pratten says 'How early, is not so certain,' but he holds that it had many converts there early in the second century". anf08 lines 60918-60923: "How early, is not so certain.  But the evidence furnished by the later portions of these Documents ... proves that early in the second century Christianity had already made many converts there." Quote exact; sense now whole. Locus widened to 60923 and names the converts. Whole record: no clash with `concedes` ("attested hard" by c. 200) or `means`; Pratten's view and the firmly attested church sit side by side as different strengths of claim.

### syr.contested.jacob-death-year

New `held_against[2]` end: "Gwynn holds that he confused that siege with Jacob's siege of 338. Theodoret's own editor reports the view that Volagesus, not Jacob, was bishop in 350". npnf213 lines 12098-12101: "In confusing this siege (of 350, in the time of Valgesh), with the previous one (of 338, in the time of Jacob), our biographer ... has been misled by following Theodoret's narration". npnf203 lines 4034-4035: "According to Valerius Volagesus, and not Jacobus, was bishop of Nisibis in 350." The 350/359 charge is no longer misapplied. The fixer named no one for the view, since the vendored note prints "Valerius" where Gwynn (npnf213 line 12188) names Valesius; that avoids a wrong attribution. Sound.

New `concedes`: "Theodoret's story against the Chronicle of Edessa and Ephrem's hymns as Gwynn reads them - and Gwynn, the editor of Ephrem's volume, sides with 338." Both round 1 faults (finding 3 and finding 7) fixed. Gwynn: lines 11989-11991, "The siege in which St. Jacob was within the city took place in the year 338, and he died the same year." Whole record consistent with `held_against[1]` ("on that reading").

### syr.demo.authority (extra)

New sentences: "Our sage also wrote a letter for a church gathered together. Its opening may name bishops, priests and deacons as the writers with him, or only as the ones it was sent to."

- Parisot's Latin of Dem. XIV.1 (lines 33095-33109) names the orders twice: first "[nos] episcopi, presbyteri, diaconi, totaque ecclesia Dei" (with the "we" in his brackets), then "fratribus nostris ... episcopis, et presbyteris et diaconis ... Seleuciae et Ctesiphonte". So the letter surely goes to the orders of Seleucia and Ctesiphon; only the first list is in doubt. The new sentence says exactly that: the opening names them as writers, or "only" as addressees. True.
- Parisot's preface, lines 963-967: "Sed quia utrumque locum (licet, nostra quidem sententia, optimo iure in hanc partem interpretatum), dubiae esse significationis ... propter incertam in priore vocabulorum flexionem episcopi, presbyteri, diaconi". He prefers the writers reading but grants doubt. The new locus words "the editor grants the opening is of doubtful meaning, since the case of the words bishops, priests, deacons is uncertain" are a fair English gloss.
- Gwynn agrees the reading is disputed, npnf213 lines 13313-13318: "may be read so as to make the 'Bishops, Priests, etc.,' either, the 'we' who write,—or, the 'brethren' who are written to."
- Against syr.contested.aphrahat-episcopacy: `held_against[0]` "its opening can be read with the bishops either as the writers or as the people written to", and `concedes` "to the bishops, priests, deacons and people of Seleucia and Ctesiphon". The two records now tell one story.
- "a church gathered together": Parisot line 33095-33096, "Consilium cepimus omnes nos dum congregati sumus"; Gwynn line 13319-13320, "on behalf of a body of men assembled in council". Fair.
- Emic check: no "modern", no scholar's name, no year past the window. The new `sources` entry has exactly `source_id`, `locus`, `license`; syr.source.aphrahat-demonstrations-parisot exists and its `work` covers the "prefaces and notes".
- Small locus point, not a finding: the XIV.1 range 33093-33108 stops one line short of "pax multa" at 33109; everything the sentence rests on lies inside it.

### syr.demo.physician

New: "We would call him by a name both our sage and our poet used: the Physician." Hallock line 39 "disciples of our wise Physician"; line 41 "disciples of our illustrious Physician"; npnf213 line 24455 (Homily on the Sinful Woman) "lo! the great Physician is in thy house". The homily's source record attributes it to Ephrem per the edition. Locus gloss "the great Physician is in his house" means Simon's house; fair. See finding 1.

### Unchanged this round

syr.contested.papa-primacy, syr.demo.someone-like-me and syr.demo.woman-authority: no change between `db7a083a` and `e6f81dc3`. None was owed. The papa-primacy notes now carry the corrected reason for holding the Chronicle of Seert.

## Findings

### 1. NON-BLOCKING. syr.demo.physician, `exchange[1].text`, sentences 1 and 3

Record: "We would call him by a name both our sage and our poet used: the Physician. A physician was there for wounds. Our own teacher taught that of all who ever put on a body, only one carried no wound."

Source: Hallock line 38 (Dem. VII.1): "Of all those who are begotten, who have put on a body, there is only One innocent". The teacher is Aphrahat, the same man the new first sentence calls "our sage".

Why: nothing is wrong, but after "our sage and our poet", the phrase "Our own teacher" can read as a third person. Before the fix, "our teacher" stood in both sentences and the link was plain.

Minimal fix: "Our sage taught that of all who ever put on a body, only one carried no wound."

## What was searched

- The round 1 review file; the "Round 1 review fixes" sections of all eight notes files.
- `git diff db7a083a e6f81dc3` and `git diff aeb86dcd e6f81dc3` on all eight records (years removed and added, field by field); the working-tree text of the five changed records, read whole.
- npnf213: lines 13140-13160, 13220-13232, 13300-13325, 13385-13406 (Gwynn on Aphrahat); 11980-12000, 12090-12104, 12185-12199 (Gwynn on Jacob and the sieges); 24418-24456 (Homily on the Sinful Woman).
- npnf203: lines 4020-4036 (note 127); line 42120 (Gennadius, read in round 1 and confirmed by the fixer's quote).
- anf08: lines 60905-60925 (Pratten).
- Parisot: lines 940-985 (preface p. xix) and 33088-33111 (Dem. XIV.1); the source record syr.source.aphrahat-demonstrations-parisot.
- Hallock lines 38-41.
- Source record syr.source.ephrem-three-homilies for attribution; grep of the syr demonstrations for "our sage" and "our poet".
- `sources` entries in all eight records for the three-key shape.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 65028ceb); each record's notes file has a section "Round 2 recheck fixes". Parts 1 and 12 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `syr_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
