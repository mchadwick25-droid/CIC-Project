# Witt full-read fix pass: independent review, round 2, part 1 (2026-12-20)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 state `7cca0c00`. Base `538bd05a`.
Round 1 file rechecked: `Build/Ministry/Operations/Audits/witt_full_read_review_round1_part1_2026-12-20.md`.

VERDICT: PASS (0 blocking, 0 non-blocking)

## Records in this set

| Record | Changed this round? |
|---|---|
| witt.dw.a-confession-answered-not-a-vote | yes (positions[0]) |
| witt.dw.a-death-begun-that-a-child-receives | no |
| witt.dw.a-narrow-word-plainly-spoken | yes (text paragraph 2, tensions[1], retrieval.prefer_instead[0]) |
| witt.dw.born-in-sin-fed-at-the-table | yes (text paragraph 1, use_note.status, body cut) |
| witt.dw.cold-and-careless-among-us | yes (text paragraphs 2 and 3, positions[2], tensions[0] and [1], sources locus, retrieval.prefer_instead[1] and [2], not_for[2], use_note.status, body cut) |
| witt.dw.how-the-promise-reached-us | yes (positions[3], tensions[0], sources locus) |
| witt.dw.nothing-against-scripture-or-the-church-catholic | no |

## Round 1 findings, rulings and dates

| Round 1 item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking), positions[3] | how-the-promise-reached-us | yes | Small Catechism (cic/texts/luther_small-catechism_smith1994.txt) lines 201-211 and 543-554 |
| Finding 2 (blocking), text paragraph 3 and positions[2] | cold-and-careless-among-us | yes, in all fields where it stood (also not_for[2], prefer_instead[2]) | Table Talk (cic/texts/luther_table-talk_bell1886.txt) lines 3142-3151; file header line 12 |
| Finding 3 (non-blocking), positions[0] | a-confession-answered-not-a-vote | yes, as worded | Currie lines 14458-14466; Apology lines 153-156 and 4913-4915 |
| Finding 4 (non-blocking, optional), Kidd No. 122 | a-confession-answered-not-a-vote | declined; sent to the lead by round 1 | not a finding (lead's question) |
| Finding 5 (non-blocking, optional), Treatise on Usury | a-death-begun-that-a-child-receives | declined; sent to the lead by round 1 | not a finding (lead's question) |
| Finding 6 (non-blocking), text paragraph 2 | a-narrow-word-plainly-spoken | yes, as worded | Large Catechism lines 2958-2965 |
| Finding 7 (non-blocking), text paragraph 1 | born-in-sin-fed-at-the-table | yes, as worded | Augsburg Confession lines 192-197 |
| Finding 8 (non-blocking), tensions[1] and prefer_instead[0] | a-narrow-word-plainly-spoken | yes (prefer_instead[0] in the fixer's own words) | process talk gone; no library limit kept |
| Finding 8, tensions[1] | cold-and-careless-among-us | yes, as worded | text of the field |
| Finding 8, tensions[0] | how-the-promise-reached-us | yes, as worded | text of the field |
| Finding 9 (non-blocking), prefer_instead[1] | cold-and-careless-among-us | yes, as worded | Argula source record is `kind: unvendored`; no vendored witt text gives a woman's word on a woman's authority |
| Ruling: nothing-against "four centuries before our own founder" | nothing-against-scripture-or-the-church-catholic | left (ruled fair, not blocking; span under the dates rule) | not a finding |
| Ruling: a-narrow-word use_note.years | a-narrow-word-plainly-spoken | left (code field, lead's policy) | not a finding |
| Ruling: born-in-sin Concord of Wittenberg | born-in-sin-fed-at-the-table | left for the lead | not a finding |
| Build-thread item: "not held in our library" in tensions[0] | cold-and-careless-among-us | yes | visitation shape in the brief |
| Dates to restore | all seven | none listed by round 1 | `git diff 538bd05a c577aba2`: no year or span in this set was removed; "In 1530", "centuries before our founder was born", "fourteen hundred years", "fourteen centuries", "four hundred years", "four centuries", "In 1522", "In 1529" all stand |

## Findings

None.

## Notes on the fixes (all confirmed)

1. how-the-promise-reached-us, positions[3]. New words: "The household's catechism states it and ends with a settled 'Yes, this is true.' Our catechism had each household say the Creed itself morning and evening." Small Catechism lines 201-211 close the Second Article's explanation with "just as He is risen from death, lives and reigns forever. Yes, this is true." Lines 543-554: "How a Father Should Teach His Household to Conduct Morning and Evening Devotions ... Then, kneeling or standing, say the creed and pray the Lord's Prayer" (again at the evening devotions). The phrase now belongs to the catechism's explanation, and the Creed is the thing said morning and evening. The misattribution is gone. "Had each household say" fits a book of instruction. The new `sources` locus quotes lines 210-211 exactly and is well formed.
2. cold-and-careless-among-us. Text now: "Our founder told of a question his wife Katharina once asked him." Table Talk lines 3142-3148: "When my wife, said Luther, was sick ... At that time my wife said unto me, Sir! how is it, that in Popedom they pray so often with great vehemence, but we are very cold and careless in praying?" Luther tells it; the question is no longer placed at the table. "He told this at his table, and others wrote it down, though the exact words are not certain" rests on the collection being "recorded table conversation" (file header, line 12) and keeps the hedge. positions[2] ("our founder's wife once asked him ... He later told it at his table") agrees with the text. The old phrase "Katharina's table question" is gone from not_for[2] and prefer_instead[2]. Nothing says she asked one question only.
3. cold-and-careless-among-us, visitation. Text paragraph 2 and tensions[0] now say "The visitors' written protocols are not among our books". This matches the fixed shape: it says the protocols are not held, and no longer says no parish report exists. positions[1] ("It is not a report from any actual parish") speaks of his testimony only and stays true.
4. a-confession-answered-not-a-vote, positions[0]. "We argued it from Scripture, and we addressed it to the Emperor and to Rome's own theologians." The Apology speaks to the Emperor in writing (line 155, "His Imperial Majesty will discover"; line 4914, "O Charles most invincible Emperor") and answers the writers of the Confutation. The text paragraph keeps the reading "before the Emperor himself" for the Confession, which Currie 14461-14465 supports. The two do not clash.
5. a-narrow-word-plainly-spoken, text paragraph 2. "Though they worship one true God, it says, they do not know his mind toward them, for they have not the Lord Christ." Large Catechism lines 2961-2964: "although they believe in, and worship, only one true God, yet know not what His mind towards them is ... For they have not the Lord Christ". It now covers all the groups named, as the catechism does.
6. born-in-sin-fed-at-the-table, text paragraph 1. "bringing eternal death to those not born again through baptism and the Spirit." Confession lines 196-197: "bringing eternal death upon those not born again through Baptism and the Holy Ghost". Matches.
7. Status and body. born-in-sin and cold-and-careless now carry `use_note.status: provisional` with empty bodies; the cut bodies are saved verbatim in their notes files.

## Whole-record reads
Each of the five changed records was read whole after the fixes. Each holds together: no field contradicts another, and no new ranking, universal, causal link, scheme or false limit appears. `sources` in all seven records have exactly `source_id`, `locus` and `license` with no duplicates. In the spoken fields of the changed records there is no "modern", no modern scholar's name and no year after the world's window. The two remaining hits for "modern" and "scholarly" are in born-in-sin tensions[1] and cold-and-careless divergence_note, both unspoken and untouched this round.

## What was searched
- Round 1 file, read whole. The brief, read whole, with its "Added for this world" section.
- `git diff 7cca0c00 c577aba2` for the seven records (five changed, two unchanged); `git diff 538bd05a c577aba2` for years and spans in all seven.
- The "Round 1 review fixes" section of each of the seven notes files in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/witt/`.
- Passages opened: Small Catechism lines 186-230 and 538-575, and a search for "this is true" (lines 190, 211, 230); Table Talk lines 1-20 and 3138-3153; Large Catechism lines 2955-2967; Augsburg Confession lines 190-200; Currie lines 14458-14466; Apology lines 153-156 and 4913-4915.
- Women's-word check: `records/witt/source/witt.source.argula-womans-voice-in-the-reformation.md` (`kind: unvendored`); file names under `cic/texts/` for Argula, Grumbach, Zell and women; "Argula" in Currie (lines 9191, 13776, 13816, mentions by Luther only).
- `sources` shape checked by parsing the front matter of all seven records; "modern" and "scholar" searched in the five changed records.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
