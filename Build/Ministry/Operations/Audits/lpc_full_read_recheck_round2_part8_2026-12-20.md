# lpc full-read fix pass, part 8 (quote records): independent recheck, round 2

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-lpc`, HEAD `6e31db8d`. Round 1 state `81991cc6`. Base of the pass `ff184f9a`. Set: the 14 records in `lpc_R8a_changed.txt` and the 40 records in `lpc_R8a_unchanged.txt`. Round 1 file: `lpc_full_read_review_round1_part8_2026-12-20.md`.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 1 non-blocking finding. All 3 round 1 blocking findings fixed, all 4 round 1 non-blocking findings fixed, all 3 dates restored.

## What the fix round touched in this set

`git diff --name-only 81991cc6 6e31db8d -- records/lpc` lists 8 files from this set: a-hundred-thousand-sesterces, ancient-venom-against-my-episcopate, bishop-of-bishops, chosen-while-still-a-neophyte, clamour-and-tears, grief-and-not-without-tears, he-slept-with-his-fathers, if-from-an-angel-what-was-the-angel. No other record in either list changed in this round. (The other seven lpc quote files in that diff are not in this set.)

Verbatim fields: I parsed the front matter of every lpc quote file the round touched, at `81991cc6` and at `6e31db8d`. `text`, `speaker_or_author`, `license` and `modern_rendering` are the same in every one. No verbatim quote field changed in this round.

Other changes outside the findings: chosen-while-still-a-neophyte and he-slept-with-his-fathers had `use_note.status` set from reviewed to provisional, and their body text after the closing `---` removed. Both moves match what the pass did to every other changed record (round 1 noted empty bodies on all 14). The notes files keep each removed body word for word. bishop-of-bishops gained a sources entry (see the table). No confidence mark changed.

## Table of round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | Blocking: "the next sentence" gives the reason | if-from-an-angel-what-was-the-angel | Yes, in all three fields (claim_guards[0], not_for[1], sources[0].locus) | npnf105 lines 13931-13934 |
| F2 | Blocking: "before he had any training" | chosen-while-still-a-neophyte | Yes | anf05 lines 27705-27707, 27820-27821 |
| F3 | Blocking: guard barred the cause Possidius gives | he-slept-with-his-fathers | Yes (guard and locus) | possidius lines 4134-4148 |
| F4 | Non-blocking: "Numidian" removed | grief-and-not-without-tears (means, modern_lens_note); a-hundred-thousand-sesterces (modern_lens_note) | Yes, plus locus lines added | anf05 lines 36009-36010, 38004-38013, 38349-38352; Hartel line 14359 |
| F5 | Non-blocking: money sent away for captives | a-hundred-thousand-sesterces | Yes | anf05 lines 36011-36012, 36087-36089 |
| F6 | Non-blocking: inexact quoted span | clamour-and-tears | Yes | possidius lines 1816-1817 |
| F7 | Non-blocking: "our suffrage" in Cyprian's mouth | ancient-venom-against-my-episcopate | Yes, in other words | anf05 lines 32346, 32358-32359, 32372-32374 |
| D1 | Date: "council of 256" in means | bishop-of-bishops | Yes, same as `ff184f9a` | git diff ff184f9a 6e31db8d |
| D2 | Date: "council of 256" in retrieve_when | bishop-of-bishops | Yes, same as `ff184f9a` | git diff ff184f9a 6e31db8d |
| D3 | Date span: "a century and a half earlier" | clamour-and-tears | Yes, wording as round 1 offered | git diff ff184f9a 6e31db8d |
| R1 | Ruling (supported; sources entry asked) | bishop-of-bishops | Yes, lpc.source.cyprian-de-unitate added | anf05 lines 42285-42291 |
| R2 | Ruling (fair; ANF punctuation optional) | numidicus-remained-unwillingly | Not applied; optional, nothing faulty | anf05 line 32106 (round 1) |
| R3 | Ruling (supported; no sources entry needed) | let-us-too-be-beheaded-with-him | No change needed | round 1 |

Round 1 found no ruling sentence faulty. Items round 1 put to the lead (capitals in `text`, `years` 256, the Enchiridion date guard, the 256 against 258 question) are not re-raised.

## Checks on each fix

- if-from-an-angel. The quote ends "nor was there any other source, indeed, whence it could arise, but out of good." (line 13933). The next sentence is "I call that will bad which no evil has preceded" (line 13933). The one after is "Nevertheless, that the evil will arose out of good, could not be, because that good was made by the good God, but because it was created out of nothing—not out of God." (lines 13933-13934). The new guard says "Two sentences later, outside the quotation, he gives the reason." True. The not_for line now says "which a sentence soon after gives". True. The locus now says "the reason, two sentences after the quotation ... stands at lines 13933-13934". True.
- chosen-while-still-a-neophyte. New: "Cyprian was chosen while still new to the faith". Line 27820: "Although still in the early days of his faith". True, and no longer a universal.
- he-slept-with-his-fathers. New guard sentence: "Possidius tells earlier that Augustine fell ill with a fever in the third month of the siege." Chapter XXIX (heading line 4134, title line 4135), lines 4146-4148: "And lo, in the third month of the siege he succumbed to fever and began to suffer in his last illness." Chapter XXIX comes before the quote's chapter XXXI, so "earlier" is right. The guard's first sentence stays true of the quoted lines. The new locus line numbers are right.
- grief-and-not-without-tears and a-hundred-thousand-sesterces, "of Numidia". Ep. LIX greeting, lines 36009-36010: "Cyprian to Januarius, Maximus, Proculus, Victor, Modianus, Nemesianus, Nampulus, and Honoratus". All eight stand in the Ep. LXIX greeting, lines 38010-38013. Ep. LXXI, lines 38350-38351: "a letter which our colleagues previously wrote to our fellow-bishops presiding in Numidia". Hartel line 14359: "coepiscopos in Numidia praesidentes". Fair synthesis from Cyprian's own letters, as round 1 ruled. Quoted Latin span matches exactly.
- a-hundred-thousand-sesterces, new sentence: "the clergy and people of his own church gave it, and the bishops who wrote to him were to give it out there for the captives." Lines 36087-36089: "collected here in the Church over which by the Lord's mercy we preside, by the contributions of the clergy and people established with us, which you will there dispense with what diligence you may." Lines 36011-36012: "concerning the captivity of our brethren and sisters". True.
- clamour-and-tears. The quoted span "they demanded it with great zeal and clamor" matches lines 1816-1817 exactly ("they demanded it with great / zeal and clamor"). The restored span "a century and a half earlier" sets Cyprian's election, which the pass dates 248 to 249 elsewhere, against Augustine's ordination in 391. No vendored ancient text contradicts it.
- ancient-venom-against-my-episcopate. New: "So it is aimed at the people's suffrage and God's judgment." The letter is headed "To the People" and opens "Cyprian to the whole people, greeting" (lines 32346, 32358). Lines 32372-32374: "against my episcopate, that is, against your suffrage and God's judgment". "The people's" is right for "your". The fixer split the sentence in two for the reading floor. The meaning matches round 1's fix.
- bishop-of-bishops. Lines 42285-42291 read "prove the episcopate itself to be one and undivided ... The episcopate is one, each part of which is held by each one for the whole." The new locus describes this correctly. The restored "256" agrees with the record's own `years` and `sources[0].locus`. The notes file records that the ANF editor prints both "a.d. 258" (heading) and 256 (an endnote at line 38426). These are editor's years, not ancient text, so no finding.

## Findings

1. NON-BLOCKING. lpc.quote.a-hundred-thousand-sesterces, `sources[0].locus` (new in this round).
   Words: "the letter of these bishops on the captivity, section 1, lines 36009-36012".
   Source: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 36009-36012: "Cyprian to Januarius, Maximus, Proculus, Victor, Modianus, Nemesianus, Nampulus, and Honoratus, his brethren, greeting. With excessive grief of mind, and not without tears, dearest brethren, I have read your letter which you wrote to me ... concerning the captivity of our brethren and sisters."
   Why: these lines are Cyprian's own letter, Ep. LIX section 1. The bishops' letter is only spoken of there; it is not in the file. The locus labels Cyprian's lines as the bishops' letter. The locus is not voiced, and the line numbers are right, so nothing spoken is wrong.
   Fix: "Cyprian's reply to these bishops about the captivity, Ep. LIX section 1, lines 36009-36012".

## Read of each changed record whole

I read all eight changed records whole after the fixes. Each one agrees with itself. In a-hundred-thousand-sesterces, `means` ("sent 100,000 sesterces to buy back captive believers"), the guards and the new lens sentence agree. In he-slept-with-his-fathers, the not_for line "a claim about the day or the cause of his death" still fits, since the new guard places the fever outside this passage. In if-from-an-angel, `means`, the not_for line and the guard all place the reason outside the quote. In grief-and-not-without-tears, the guard on "who took the captives or where" is not touched by "of Numidia", which names the bishops, not the captors.

## What was searched

- `git diff 81991cc6 6e31db8d` and `git diff --name-only` on records/lpc; word diffs of all eight touched records in this set; `git diff ff184f9a 6e31db8d` on bishop-of-bishops and clamour-and-tears for the dates.
- A YAML parse of `text`, `speaker_or_author`, `license` and `modern_rendering` at both commits for every lpc quote file the round touched.
- The "Round 1 review fixes" section of each notes file under Build/Ministry/Operations/Audits/records_full_read_2026-12-20/lpc/ for these eight records and for numidicus-remained-unwillingly.
- cic/texts/npnf105_augustine-anti-pelagian-writings.xml, lines 13926-13936.
- cic/texts/possidius_vita-augustini_weiskotten1919.txt, lines 1808-1817 and 4133-4150.
- cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml: lines 27815-27838 (Pontius, Life 5); 32340-32376 (Ep. XXXIX); 36005-36013 and 36070-36090 (Ep. LIX); 37992-38016 (Ep. LXIX); 38294-38297 and 38347-38353 (Ep. LXXI); 42283-42292 (De Unitate 5).
- cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt: line 14357-14360, and a search for "numid".
- Not rechecked: sentences this round did not touch, beyond reading each changed record whole.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix or in closer words (commit e6c9df51); each record's notes file has a section "Round 2 recheck fixes". Parts 2 and 9 held one blocking finding each, so the round 2 fixes across all nine parts went to one round 3 recheck, the last the three-round cap allows: `lpc_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
