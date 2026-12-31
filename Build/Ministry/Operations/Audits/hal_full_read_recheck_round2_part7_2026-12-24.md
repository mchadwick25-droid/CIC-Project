# hal full read, recheck round 2, part 7 (force records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-hal`, HEAD `78df7a85`; round 1 state `79918c49`; base `3a71d46a`. Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless a file is named.

VERDICT: PASS (0 blocking, 0 non-blocking; 8 records; 5 changed in the fix round, 3 untouched by it)

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | hal.force.pagan-backlash, manifestations[2] | Yes | Ep. 45 sec. 4, 8657-8664: "the only ones that caused scandal were Paula and Melanium, who, despising their wealth ... they would have been saluted as ladies of high rank and saintliness". The new line no longer says who would hail them. No other field held the fault. |
| Finding 2 (blocking) | hal.force.roman-ascetic-movement, manifestations[1] | Yes | Ep. 127 sec. 7, 26177: "after my departure from Rome"; sec. 8, 26190-26203: "Monastic establishments for virgins became numerous ... monasticism which had before been a term of reproach became subsequently one of honour". The line now says "after Jerome left". |
| Finding 3 (non-blocking) | hal.force.origenist-controversy, manifestations[3] | Yes, in other words | npnf203 51278-51286 (Apology I.6): "that I have translated into the Latin tongue the books of Origen ... Your letters, my brother Pammachius, and those of your friends, have compelled me". The fixer wrote "Origen's Peri Archon" for "Origen's book". The passage names that work, so the wording is true. |
| Finding 4 (non-blocking) | hal.force.pelagian-attack, manifestations[1] | Yes | Ep. 139, 28596-28600: "completely destroyed by the onslaughts of the heretics". Ep. 138 is no longer cited for these words. The quoted span matches. |
| Finding 5 (non-blocking) | hal.force.sack-of-rome, manifestations[2] | Yes | Ep. 127 sec. 12, 26314-26321: "a dreadful rumour came from the West ... My voice sticks in my throat; and, as I dictate, sobs choke my utterance". The build talk and the dash are gone. |
| Ruling: Pachomian line and "c. 404" | hal.force.monastic-template | Nothing to fix | Round 1 upheld the removal. The line has not come back. |
| Rulings: years kept | monastic-template ("385-386"), origenist-controversy ("about 393 to 403", "397", "401-403"), sack-of-rome ("410") | Nothing to fix | All stand as at `3a71d46a`. |
| Other rulings | marcella-household, monastic-template, sack-of-rome, transmission-ending | Nothing to fix | Left for the lead, or sound as ruled. |
| Dates to restore | none listed | Not applicable | The base diff of all eight records shows no other AD year or span removed from a spoken field ("c. 404" went out with its unsupported claim). |

Other round 1 parts name two of these records, only to say they agree with the text: part 3 line 130 (sack-of-rome) and part 8 line 118 (pagan-backlash). Neither asks for a change.

## Other changes in the fix round

- sack-of-rome, description and manifestations[1]: "She died a few days later" and "her death a few days later, with Principia beside her". Ep. 127 sec. 14, 26376-26380: "After a few days she fell asleep in the Lord ... When she closed her eyes, it was in your arms". True.
- roman-ascetic-movement locus: now "secs. 7-8", lines 26177-26178 and 26190-26203. Printed. The departure stands on 26177. The ladies, the houses for virgins and the honor stand in 26198-26203. Right.
- origenist-controversy locus: now lines 51278-51286, npnf203. Printed. The translation is at 51278-51280 and the letters at 51282-51283. Section 6 opens just above. Right.
- No new `sources` entry was added in these records this round. No entry is duplicated or lacks `source_id` or `locus`. Every license reads `public-domain`.

## Matters several records tell (spoken fields, all eight records)

- Matter 1 (leaving Rome): only roman-ascetic-movement touches it ("after Jerome left"). It agrees.
- Matter 2 (Blaesilla): pagan-backlash gives the crowd's anger at the monks (8109-8117). It does not state death by fasting and draws no link to the departure.
- Matter 3 (the attack): pelagian-attack agrees. The women "told" and "deplored to" Innocent (28468-28474). The attackers are "heretics" (28600). The house is "our house" (28596). No spoken field names Pelagius or Pelagians, a burned monastery, or a letter of the women. The opening line, "came as fire at the community's door", rests on "fires" (28471) and says no house of ours burned. "Our own earlier stand" is a fair reading of Ep. 138 (28528-28533), "rather than to surrender the true faith".
- Matter 4 (Marcella): marcella-household, sack-of-rome, roman-ascetic-movement and origenist-controversy agree with secs. 5 and 7-10. Marcella's house appears only as the place the soldiers entered (26350-26351). "Priests among them" fits "including sometimes priests" (26187). "Aventine" is not voiced.
- Matter 5 (the sack): sack-of-rome agrees. No "Goths" or "Alaric" in a spoken field. It does not tell the judgment reading and need not.
- Matter 6 (Paula): monastic-template says she set up a monastery for men and three companies of virgins (21696-21702). It does not say who ruled the men.
- Matter 9 (Rufinus): "old friendship" agrees. Rufinus's charge about Bishop John is voiced as his word (npnf203 47095-47097).
- Matter 14 (limits): "we give no year for it" and "We name no one who took up that work after him" are in the community's own words.
- Matter 15 (letters and prefaces): transmission-ending says "Book by book, Jerome defended his translation in its prefaces". It does not say that each book has a preface, so I do not count it as a fault. marcella-household makes no claim that all his letters answered her.
- Matters 7, 8 and 10 to 13 are not told in these records.

## Findings

None. After the fixes each of the five changed records reads as one consistent account.

## For the project lead

These were listed in round 1 and are not raised again as findings.

- Unspoken `name` fields still tell two matters another way: `hal.force.pelagian-attack` ("monasteries") and `hal.force.sack-of-rome` ("Gothic").

## What was searched

- `git diff 79918c49 78df7a85` and `git diff 3a71d46a 78df7a85` for all eight records; each record read whole at HEAD; the "Round 1 review fixes" section of each notes file; every round 1 part file searched for these eight ids.
- Source records: jerome-ep127, jerome-apology-rufinus, jerome-ep45, attack-letters-416, rufinus-apology, vulgate-prefaces.
- Printed: npnf206 8600-8676, 8104-8128, 20962-20982, 21380-21412, 21690-21720, 25966-25990, 26030-26100, 26155-26215, 26236-26290, 26310-26392, 28385-28610, 46936-46950, 47052-47066; npnf203 47040-47112, 51040-51085, 51225-51300, 54880-54896, 55896-55906; npnf101 54145-54200.
- Tools, read-only: the hal record check passes. The schema, use-note shape, horizon, build-attribution, voice-perspective, quote-verbatim, quote-locus and reading-card checks show 0.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
