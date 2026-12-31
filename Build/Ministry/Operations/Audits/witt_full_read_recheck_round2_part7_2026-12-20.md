# witt full-read fix pass: independent recheck, round 2, part 7

Reviewer: independent Opus review, round 2 (targeted recheck)

World: witt. Repo HEAD c577aba2, checked against the round 1 state 7cca0c00 and the pass base 538bd05a. Set: the 12 term records in witt_W7 (household, hymn, images, indulgence, insurrection, justification, law-and-gospel, letter-and-spirit, marriage, martyr, merit, must-and-free). Eleven were changed this round; hymn was not.

VERDICT: REVISE. 1 blocking finding, 1 non-blocking finding. All 8 round 1 findings are fixed. No dates were listed to restore, and none is missing.

Plain summary. The fixers did what round 1 asked, in every field where the fault stood. Where they used other words than round 1, their words are true to the passages and in two places (images, law-and-gospel) more careful than round 1's. One reworded evidential line in indulgence turned an old build-talk phrase into a plain claim that our Apology "answers the Theses". No passage gives that link. One evidential line in martyr still carries talk about the translation.

## Table of round 1 items

| # | Round 1 item | Record(s) | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | Record-talk in `senses.evidential` | images | yes | luther_works-v2 15062-15065; Apology 7610-7611; hymns 1027-1028 |
| 1 | same | justification | yes | Apology 552-556 (Article IV heading); Bondage of the Will 13620-13630, 13664-13668 |
| 1 | same | law-and-gospel | yes | record's own informational field and loci (unchanged); years kept |
| 1 | same | letter-and-spirit | yes | fixer's search; Answer to Emser, luther_works-v3 18143-18147 |
| 1 | same | marriage | yes | Table Talk 2831-2841, 3142-3150; Currie 26716-26717 (none on marriage) |
| 1 | same | merit | yes | record's informational field and loci (unchanged) |
| 1 | same | must-and-free | yes | luther_works-v2 14790-14792 |
| 1 | same | insurrection | yes | Apology 10002-10006 (Muentzer) |
| 2 | "modern", "unattested" in spoken fields | household | yes (translational and false_friend) | grep of the record; record's own not_for line |
| 3 | Ranking "first" | must-and-free `plain_meaning` | yes | luther_works-v2 14790-14792 "as, for instance, the faith" |
| 4 | AC locus lines | household `sources` | yes, now 423-425 | melanchthon_augsburg-confession 423-425 "does not destroy the State or the family" |
| 5 | Order between "made" and "accounted" | justification `senses.translational` | yes (paraphrase, no order stated) | Apology 1082-1085; witt.contested.justification-accounted-and-made |
| 6 | "violence" in three fields | insurrection `plain_meaning`, `quick_meaning`, `use_note.means` | yes, all three | luther_works-v3 10958-10959, 10976-10977 |
| 7 | Quoted span recast | images `senses.informational` | yes | luther_works-v2 15062-15065 |
| 8 | Routing line overlapping meaning | letter-and-spirit `use_note.not_for` | yes | luther_works-v3 18143-18147 |
| R | Faulty ruling: images evidential "Attested", "read this pass" | images | yes (see item 1) | as item 1 |
| R | Faulty ruling: marriage evidential "Attested" | marriage | yes (see item 1) | as item 1 |
| D | Dates to restore | none listed | n/a | year counts and removed lines, `git diff 538bd05a c577aba2`, all 12 files: no year removed from any front-matter field; only old body lines were dropped |
| X | Cross-set item (part 18): martyr "only" limit | martyr `retrieval.prefer_instead` | yes | Currie 9358-9361 (Henry von Zutphen), 11138-11146 (Leonhard Kaiser) |
| X | Brief's evidential item, not named by round 1 | indulgence `senses.evidential` | partly: build talk gone, but see finding 1 | Apology 6365-6378 |

## Findings

### 1. BLOCKING. witt.term.indulgence, `senses.evidential`: new link "answers the Theses"

- Record (new words): "Our founding argument is in the Ninety-Five Theses. Later, our Apology tells the word's own history in its own voice. It answers the Theses and does not repeat them."
- Passage: cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 6365-6376: "Indulgences were formerly remission of these public observances, so that men should not be excessively burdened. ... And yet the name indulgences remained. ... so indulgences were incorrectly understood to free souls from purgatory."
- Why: the Apology tells the word's history, which the record rightly says. It does not speak of the Theses. A search of the Apology file for "theses", "propositions" and "1517" finds nothing. The Apology answers the Confutation, not the Theses. The old line said "one register answering the other", which was build talk about how two sources sit side by side. The new line makes that a plain claim that one text is a reply to the other. No passage gives that link.
- Fix: "Our founding argument is in the Ninety-Five Theses. Later, our Apology tells the word's own history in its own voice. It does not repeat the Theses' argument."

### 2. NON-BLOCKING. witt.term.martyr, `senses.evidential`: talk about the translation left in

- Record (field not changed this round, record changed): "Told in a hymn and in our founder's letters, all in a translator's English. His letters also name others of ours who were put to death, such as Henry of Zutphen."
- Why: the brief asks that no record-talk be left in an evidential line of this set, and names translator talk among it. "All in a translator's English" speaks about our copies of the books, not about what we say. The rest of the line is true: Currie lines 9358-9360, "Our Henry von Zutphen, the Bremen evangelist, was hanged and burned with cruel fanaticism in Dietmarschen."
- Fix: "Told in a hymn and in our founder's letters. His letters also name others of ours who were put to death, such as Henry of Zutphen."

## Checks on the fixers' own wording

- images: the fixer did not use round 1's "Both our voices say this", since the Apology does not call images free. Right. The new line stands on luther_works-v2 15062-15065, Apology 7610-7611 ("From invocation the next step was to images; these also were worshiped") and the hymns file 1027-1028 ("costly shrines of gold and silver, and images set with gems and jewels").
- justification evidential: "Our confession says this in its Article IV, and our Apology says it all through its own Article IV. Our founder says it to Erasmus." True. Bondage of the Will 13622-13623 and 13666-13668 speak of being "justified freely" and "excluding all works in the matter of justification". The fixer dropped round 1's untested "most fully". Right.
- justification translational: "It says that to be justified means that unjust men are made just, and also that they are counted just, for Scripture speaks in both ways." Apology 1082-1085 has "made" and "pronounced or accounted just" and "For Scripture speaks in both ways" (exact). The new line states no order, so it now agrees with the contested record. True.
- law-and-gospel: the fixer dropped round 1's "every kind of writing we have", a universal. Right. Years 1520 and 1531 kept.
- insurrection: "1531" kept from the old line under the dates rule. Not a finding.
- marriage: "only from the husband's side" and "no woman's own words on marriage" hold. The women's words the brief names (Katharina on prayer, Table Talk 3142-3150; the Eisleben matron, 2831-2841; Katharina on the catechism, Currie 26716-26717) are not on marriage, and the line does not say there is no woman's word at all.
- must-and-free: "all eight" dropped as untested. "The words 'must' and 'free' as a pair come from the sermons" stands on luther_works-v2 14790-14792.
- martyr `prefer_instead`: "this term holds the Brussels ballad and a few lines from our founder's letters". True to the record's own loci (Currie 8296-8335, 9358-9361). It agrees with the fixed shape for martyrs: it names no "only" and no "one martyr story".
- household translational: "Our books set it down as the place where every Christian is formed. We say it as a duty, not as what every house did." "Modern" and "unattested" are gone from both fields. The record reads as one whole: plain_meaning, translational, false_friend and not_for agree.

## Self-consistency after the fixes

Each of the 11 changed records was read whole. Insurrection now says "rise by force" in all five fields that speak of the refusal. Must-and-free's `plain_meaning`, `use_note.means` ("such as faith") and `quick_meaning` agree. Letter-and-spirit's `not_for` no longer bars its own meaning. Justification's `false_friend`, translational and `not_for` agree with the contested record. No new ranking, universal or false limit was found. No emic spoken field in the set holds "modern", a modern scholar's name or a year after the world's window.

## What was searched

- `git diff --word-diff 7cca0c00 c577aba2` for all 12 records; hymn shows no change. Each notes file's "Round 1 review fixes" section read whole.
- Dates: count of every 14xx and 15xx year in each record at 538bd05a and at c577aba2, and every removed line holding a year. The only drops (insurrection, law-and-gospel) are old body lines, which the pass removed in every record; no front-matter year was lost.
- Passages opened: melanchthon_augsburg-confession_anon-pg275.txt 419-426; Apology (bente-dau1921) 548-556, 1080-1090, 6360-6380, 7606-7612, 10002-10007; luther_hymns_bacon-allen.txt 1022-1030; luther_bondage-of-the-will_cole1823.txt 13620-13630, 13664-13669; Currie 9355-9362, 11138-11148.
- Searches: the Apology file for "theses", "propositions", "1517" (no hits) and "indulgenc"; the 12 records for "attest", "register", "library", "this pass", "documented", "confirmed", "disclosed", "modern", "weighted", "weakest", "only", translator and editor names. Hits in `divergence_note`, the `register: emic` key and `formation_confidence` are left for the lead by rule. Hits in untouched `retrieval` lines (marriage "our library holds none", household "attested practice", justification "a modern denomination's") are not spoken fields, were not touched this round, and no passage contradicts them, so they are not raised.
- `sources` in all 12 records parsed: every entry has exactly `source_id`, `locus`, `license`; no duplicates.
- Not reopened: unchanged quotations that round 1 already checked; the hymn record beyond its evidential line.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
