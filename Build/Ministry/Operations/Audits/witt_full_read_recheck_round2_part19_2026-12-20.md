# Wittenberg full-read fix pass: independent review, round 2, part 19 (honest limits, voice craft, world core)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `c577aba2`. Fix round diff: `7cca0c00..c577aba2`. Records: witt.limit.1543-treatise-not-held, witt.limit.no-outsider-witness, witt.limit.record-thinnest, witt.voice.craft, witt.core.witt. The fix round changed four of them. witt.limit.1543-treatise-not-held is unchanged (empty diff), as its notes say.

## Round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | Marburg "only" (statement, means, prefer_instead) | witt.limit.record-thinnest | yes, all three fields | Weimar 30/3 9888, 9895-9900, 10531, 10542; Currie 12744-12765 |
| F2 | Women's words counted as two | witt.limit.record-thinnest | yes, in other words; also in why_sources; new sources entry | Table Talk 2829-2841, 3141-3147; Currie 26712-26717 |
| F3 | Marburg "only" (voice_and_stance, flavor note) | witt.voice.craft | yes, both fields | as F1 |
| F4 | Marburg "only" (thinness, thin_topics Zwingli) | witt.core.witt | yes, both fields | as F1 |
| F5 | "a cost paid once", "our one martyr story" | witt.voice.craft | yes, in other words (semicolon for dash) | v4 8730-8739; Currie 9359-9361, 11138-11168 |
| F6 | Women's words in guard | witt.voice.craft | yes, in other words; flavor note too | Table Talk 2829-2841, 3141-3147; Currie 26716-26717 |
| F7 | Kidd outsider pages | witt.limit.no-outsider-witness | declined in why_sources and divergence_note (no source record; divergence_note is the lead's); statement reworded | Kidd 5694, 5780-5788, 6020-6058, 7012, 7079; v3 line 85 |
| F8 | Apology "nearest outside voice" | witt.limit.no-outsider-witness | yes | CR27 10262-10267 (cited in the record) |
| F9 | "A father examines" | witt.core.witt | yes | LC 239-242 |
| F10 | "one question" framing | witt.core.witt; witt.limit.record-thinnest | yes, all three places | Table Talk 2829-2841, 3141-3147; Currie 26716-26717 |
| R1-R13 | Rulings | all | no ruling found a sentence faulty except as F7 and the Zell note (R7, corrected in the voice.craft notes) | Currie 16076-16084 |
| Dates | Dates to restore | none listed | n/a | round 1 said none; none removed in this round |

On F7: the decline is sound. The new statement sentence "Among Rome's documents that accused us are two we answered point by point" is true and no longer reads as "only two". The founder's answer to the bull is held: `cic/texts/luther_works-v3-selected_various1930.txt` lines 85-88, "AN ARGUMENT IN DEFENSE OF ALL THE AR- TICLES OF DR. MARTIN LUTHER WRONGLY CONDEMNED IN THE ROMAN BULL (1521)", with its own source record (witt.source.luther-argument-in-defense-of-all). The Apology answers the Confutation. The why_sources line "among them the Worms dispatches" stays non-exclusive, so nothing spoken is false.

## Checks of new and changed sentences

- witt.limit.record-thinnest. "How it went from our own side, we tell from our founder's letters": true; it no longer claims the letters are all we hold. "a few lines, all in our founder's telling. Two are Katharina's": true (Table Talk 3145-3147, "At that time my wife said unto me ... we are very cold and careless in praying"; Currie 26716-26717, "the little catechism of which you once said, " This book tells all about me ""). "which he told at his table" places his telling, not her question, at table; that agrees with the fixed shape. "a godly matron at Eisleben who said in a famine that all things are possible to God": true (Table Talk 2831-2838, "a godly matron, who, in the time of the last dearth ... She said, “Yea, why not? for all things are possible to God"). "No woman wrote these down herself": true of all three. The fixer's reason for not using the round 1 words "Others set these down" is right: the catechism line is in the founder's own letter. New sources entry has exactly `source_id`, `locus`, `license`, and the source record exists. Lines 2829-2841 match.
- witt.voice.craft. "a cost paid for the promise itself by John and Henry, two young monks burned at Brussels; our one martyr-song": true. v4 8735-8737 names "John and Henry of Brussels, the first martyrs of all"; voice_and_stance already holds "burned at Brussels". "our one martyr-song" fits the fixed shape. Guard "our martyrs" fits the shape. Guard and flavor note on women's words agree with record-thinnest and the passages above.
- witt.core.witt. "A father is to examine his household once a week": LC 240-241, "it is the duty of every father of a family to question and examine his children and servants at least once a week". thin_topics women note: true and no longer exclusive.
- witt.limit.no-outsider-witness. sources[0] locus now drops the "nearest" claim; true.
- No new long quotation, ranking, universal, causal link or modern name entered any emic field. No body text in any of the four changed records. Marburg wording in all four agrees with the fixed shape (Weimar 30/3 9888 "Oſianders Bericht", 10531 "Bericht des Brenz" stand unclaimed by any "only").

## Findings

### 1. NON-BLOCKING (consistency within a changed record). witt.core.witt, thinness
Words: "We give only a line or two of any woman's own words, Katharina von Bora's among them."
Why: the same record's thin_topics note now says "a few women's own words, Katharina's question about prayer among them, are kept among us still". witt.limit.record-thinnest and witt.voice.craft now name three lines: two of Katharina's (Table Talk 3145-3147; Currie 26716-26717) and the Eisleben matron's (Table Talk 2831-2838, "She said, “Yea, why not? for all things are possible to God"). "A line or two" undercounts what the set now says. It is an idiom for "very little", so it is not plainly false. This sentence was not touched in this round.
Minimal fix: "We give only a few lines of any woman's own words, all in our founder's telling, Katharina von Bora's among them."

## Note for the build thread (not a finding)
witt.voice.craft voice_and_stance, outside the diff: "two young monks burned at Brussels in 1523". The fixed shape for the Brussels date is 1523 "as later editors date it", with the song heading's 1522 beside it. This is a date matter with the project lead, so I do not raise it as a finding.

## What was searched
- `git diff 7cca0c00 c577aba2` and `git diff --word-diff` for each of my five records; `git diff --stat` for witt.limit.1543-treatise-not-held (empty).
- Each record's "Round 1 review fixes" section in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/witt/`.
- Passages read: Table Talk 2827-2842, 3140-3150; Currie 26710-26718; v4 8730-8740; v3 80-90; LC 239-243; Weimar 30/3 9886-9900, 10529-10543.
- grep in the four changed records for "only", "one martyr", "one woman", "one question", "no second", "katharina", "martyr", "brussels", "marburg", "visitation", "matron", "modern", "scholar".
- Source record files checked to exist: witt.source.luther-selections-from-the-table-talk, witt.source.luther-argument-in-defense-of-all, witt.source.leo-bull-exsurge-domine.
- Bodies after front matter: empty in all four changed records.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
