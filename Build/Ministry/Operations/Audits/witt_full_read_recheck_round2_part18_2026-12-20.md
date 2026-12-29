# witt full-read fix pass: independent review, round 2 (targeted recheck), part 18 (demonstration records)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: PASS WITH NON-BLOCKING (blocking 0, non-blocking 5)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 state `7cca0c00`, base `538bd05a`. Round 1 file: `witt_full_read_review_round1_part18_2026-12-20.md`. Records: the ten ids in `witt_W18.txt`. The fix round touched six of them (record-thinnest, someone-like-me, the-way-in, true-priests-by-no-ordination, who-held-authority, women-own-words). bread-and-cup, faith-alone, scripture-alone and what-he-wrote-in-1525 are unchanged since `7cca0c00`.

## Round 1 items

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 visitation testimony | record-thinnest | Declined as worded; limit reworded. Outcome true | Brief: Kidd Nos. 96-97 have no source record and are not cited. New words "The visitors' written protocols are not among what we hold" follow the shared shape. "We tell it from our founder's own testimony" asserts no "only". Currie 10941-10942 "The Prince sent me the report of the visitation" still backs "wrote down what it found". |
| F2 visitation limit | the-way-in | Yes (in other words, the shared shape) | Kidd 12127-12131 (not cited); Currie 10941-10942. See finding 3 for wording. |
| F3 "Later tellers" | the-way-in | Yes | Table Talk (Bell) 134-140, 2394-2395 |
| F4 matron "among us" | women-own-words, record-thinnest | Yes, both | Table Talk 2831-2833 "At Eisleben, said Luther, I was well acquainted with a godly matron" |
| F5 "that gate" | someone-like-me | Yes | Record line 53 "at the church door before the Supper" gives "the door" its antecedent |
| F6 father-priest locus | who-held-authority | Yes | Locus now "'through baptism all of us are consecrated to the priesthood'; the public office fenced" |
| F7 "God had blinded them" | record-thinnest | Yes | Currie 12766 "I consider God has blinded them, that they cannot" (see finding 2 on the line range) |
| F8 Brussels year | true-priests-by-no-ordination | Yes (in other words) | Bacon hymns 1744-1745 "in the year MDXXII [July 1, 1523]"; 149-151 "Which took place in the year 1522." [The real date of the event was July 1, 1523" (see finding 1 on the locus lines) |
| Ruling 1 dates in record-thinnest | record-thinnest | Stand | "starting in 1527", "In 1529", "1525", "1543" all present |
| Ruling 2 Brussels date | true-priests-by-no-ordination | Restored with shared shape | "Later editors date it the first of July, 1523, though the song's own heading gives 1522." |
| Ruling 3 "in 1525" | what-he-wrote-in-1525 | Stands, unchanged | |
| Dates to restore (round 1) | none listed | n/a | Brief's listed restored date in this set (true-priests) stands as above |
| Cross-set: Katharina's question placed at table | women-own-words, record-thinnest | Yes | Table Talk 3142-3146 "At that time my wife said unto me, Sir! how is it" |
| Cross-set: "no second saying of Katharina's" | women-own-words | Yes | Currie 26716-26717 "the little catechism of which you once said, " This book tells all about me "" |
| Cross-set: "our own household prayed" | women-own-words | Yes, now "we" | Table Talk 3146 "in Popedom they pray so often ... but we are very cold and careless in praying" |
| Cross-set: 1555 Peace "outside what we describe" | record-thinnest | Yes | Kidd 20568 "No. 149. The Peace of Augsburg, 25 Sept. 1555"; core horizon wording (see finding 5) |
| Cross-set: martyr locus ranking | true-priests-by-no-ordination | Yes, ranking words removed | Currie 9359-9361, 11168-11170 |
| Cross-set: Marburg locus "no text tells" | record-thinnest | Yes | Currie 12747-12766; no "only" asserted |

Every new quoted span was checked: "This book tells all about me" (Currie 26716-26717), "I consider God has blinded them" (Currie 12766, locus only), "in the year MDXXII" and "[July 1, 1523]" (Bacon 1745), "at that time" (Table Talk 3145, "At that time"). All match. No new span of 8 or more words. No modern scholar named, no "modern" in an emic field. All `sources` entries in the ten records have exactly `source_id`, `locus`, `license`; no duplicate ids. The shared matters agree with the fixed shapes: Marburg (no "only"), martyrs ("one martyr-song", Zutphen and Kaiser named), women's words (a few sayings; no "one question"), visitation (protocols not held; no "no report exists"), father-priest (absent), Brussels (1523 as later editors date it, 1522 beside it).

## Findings

All are non-blocking.

**1. witt.demo.true-priests-by-no-ordination, `sources` (witt.source.luther-ein-neues-lied-wir-heben locus).**
Words: "the heading's 'in the year MDXXII' beside the editor's '[July 1, 1523]' (lines 1741-1742)".
File: `cic/texts/luther_hymns_bacon-allen.txt`. Lines 1741-1742 read "V. Ein neues Lied wir heben an." / "By help of God I fain would tell." The heading is at lines 1744-1745: "A Song of the Two Christian Martyrs burnt at Brussels by" / "the Sophists of Louvain in the year MDXXII [July 1, 1523]." (grep "MDXXII" hits only line 1745.)
Why: the locus points two lines short of the words it names. The claim is true; the lines are off. (Round 1 gave the same lines.)
Fix: change "(lines 1741-1742)" to "(lines 1744-1745)".

**2. witt.demo.record-thinnest, `sources` (witt.source.luther-letters-currie and witt.force.reformed-rival-by-absence loci).**
Words: "'we object to be brethren' yet wish to live at peace, 'I consider God has blinded them' (lines 12739-12765)"; and "our side of that break is told from the founder's letters (Currie, lines 12739-12765)".
File: `cic/texts/luther_letters-of-martin-luther_currie1908.txt`, line 12766: "I consider God has blinded them, that they cannot". Line 12765 is blank.
Why: the quoted words sit one line past the range. The brief's shared shape says "about" these lines, so this is small.
Fix: change "12739-12765" to "12739-12766" in the Currie locus. The reformed-rival locus may stay, or take the same change.

**3. witt.demo.the-way-in, exchange.**
Words: "The visitors' written protocols are not among what we hold. Those who gathered his table talk say our founder taught his own family at home".
Why: this turn never names a visitation, so "the visitors" has nothing to point to for the listener. And "his table talk" comes before "our founder" is named, so "his" reads as the father of the sentences before. Both sentences are true (Currie 10904-10906, 10941-10942; Table Talk 2394-2395, 134-140); only the reference is loose.
Fix: "The written protocols of the church's visitors to the parishes are not among what we hold. Those who gathered our founder's table talk say he taught his own family at home".

**4. witt.demo.women-own-words, exchange.**
Words: "Beyond these, we hold no letter in a woman's own hand. Our founder's letters speak of her household cares, but in his words, not hers."
Why: before the fix, "her" followed "Katharina's". Now it follows "a woman's own hand", so "her" no longer clearly means Katharina. Also, the turn has just given one saying of hers from his letter (Currie 26716-26717), so "not hers" should not read as a second limit on that.
Fix: "Our founder's letters speak of Katharina's household cares, but mostly in his words, not hers."

**5. witt.demo.record-thinnest, exchange (new sentence).**
Words: "A peace was made at Augsburg in 1555, but we did not live those years, and we say little of them."
File: Kidd, line 20568: "No. 149. The Peace of Augsburg, 25 Sept. 1555." The sentence is true to it.
Why: the brief's rule 7 counts a year after the world's window in an emic spoken field as a finding, and the brief says this window closes with the founder's life. But `witt.core.witt` sets `time_window` to 1517-1580 and its horizon says "The years after our founder's life closed are told here only thinly: through the peace made at Augsburg in 1555". The new sentence matches the core exactly. I list it only so the lead can rule which window governs. No change is needed if the core's window stands.
Fix, only if the lead rules the window closes in 1546: "A peace was later made at Augsburg, but we did not live those years, and we say little of them."

## Whole read after the fixes

- record-thinnest: reads in order. Visitation, Marburg, women's words, the years after, and the two writings now agree with each other and with the loci. "These sayings" now covers three items; the text no longer counts them. No new ranking or universal.
- women-own-words: "a few sayings", "The first ... The second ... The third" and "a few short sayings" agree. The `divergence_note` still says "Katharina's one recorded question ... at table"; that field is left for the lead and is not a finding.
- true-priests-by-no-ordination: "What we hold is two named men and a dated burning" still fits, now that the date carries both years. The `divergence_note` and the brussels-martyrs locus still say "1 July 1523" without the 1522 heading; that is left for the lead.
- the-way-in, someone-like-me, who-held-authority: each reads whole and consistent, apart from finding 3.

## What was searched

- `git diff 7cca0c00 c577aba2` and `git diff 538bd05a c577aba2` over `records/witt/demonstration/` for the ten records; "Round 1 review fixes" in each notes file under `records_full_read_2026-12-20/witt/`.
- Currie letters: lines 9359-9361, 10904-10907, 10941-10942, 11138-11175, 12739-12766, 13716-13719, 26700-26718; grep "God  has  blinded" (line 12766 only).
- Table Talk (Bell): lines 130-143, 2829-2842, 3140-3152.
- Bacon hymns: lines 145-151, 1736-1748; grep "MDXXII" and "July 1, 1523" (lines 151 and 1745).
- Kidd: lines 20568-20580 (No. 149).
- `witt.core.witt` and `witt.voice.craft` for "1555", "thinly", "window", "horizon".
- The ten records for "only", "visitat", "Marburg", "martyr", "priest in", "Antichrist", "1522", "1523", "one question", "second saying", "modern", "Attested", "library", "register"; none of these left a fault in a spoken field beyond the findings above.
- A YAML parse of each record's `sources` for entry keys and duplicate ids: none malformed, none duplicated.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
