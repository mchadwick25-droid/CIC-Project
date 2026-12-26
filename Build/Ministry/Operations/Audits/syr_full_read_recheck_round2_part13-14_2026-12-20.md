# syr full-read fix pass: targeted recheck, round 2, parts 13 and 14 (quote records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-syr`, HEAD `e6f81dc3`. Round 1 state `db7a083a`. Base `aeb86dcd`. Set: the 34 quote records in `syr_RS12_changed.txt`, `syr_RS12_unchanged.txt`, `syr_RS13_changed.txt` and `syr_RS13_unchanged.txt`. Round 1 files: `syr_full_read_review_round1_part13_2026-12-20.md` and `syr_full_read_review_round1_part14_2026-12-20.md`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking; 0 dates to restore, 0 dates missing)

The fix round touched six of the 34 records: syr.quote.pearl-mysteries, syr.quote.tatian-barbaric-writings, syr.quote.symeon-and-usthazanes (an extra, from the part 13 second read), syr.quote.ephrem-keeper-of-strangers, syr.quote.tatian-born-assyrian and syr.quote.the-wedding-feast-continues-for-but-seven-days. The other 28 show no diff from `db7a083a` to `e6f81dc3`. Every new sentence stands on its passage. The two findings are both about a cited line range that stops short of the words it supports.

## Protected fields

I loaded the front matter of all 34 records at `db7a083a` and at `e6f81dc3` and compared them. `text`, `speaker_or_author`, `license` and `confidence` are the same in all 34. The only `license:` line added is inside the new `sources` entry of the wedding-feast record (`public-domain`), which is not the quote's license; the quote's own `license: verbatim` is unchanged. Every `sources` entry in the 34 records has exactly `source_id`, `locus` and `license`, and none is duplicated. `use_note.status` stays `provisional` on all six changed records.

## Table of round 1 items

| # | Round 1 item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| P13-1 | Finding 1, `divergence_note` "quoted only by him" | syr.quote.the-blasphemy-of-madmen | Not changed; left for the project lead by rule (`divergence_note`). Not a finding. | Fixer note; record shows no diff |
| P13-2 | Finding 2, `divergence_note` "carried by the image rather than stated beside it" | syr.quote.on-a-certain-day-a-pearl | Not changed; left for the project lead by rule (`divergence_note`). Not a finding. | Fixer note; record shows no diff |
| P13-3 | Finding 3, no disclosure that the quote starts mid-sentence | syr.quote.tatian-barbaric-writings | Yes, in the body instead of `divergence_note`. Range start is off; see finding 1. | anf02 lines 6962, 6970, 6978 |
| P13-4 | Finding 4, `modern_rendering` article and dash | syr.quote.pearl-mysteries | Yes | npnf213 lines 21794-21797; syr.quote.a-pearl-upon-the-palm and syr.quote.on-a-certain-day-a-pearl, `modern_rendering` |
| P13-R | Second read, `modern_lens_note` "itself the danger", "the opposite of the imperial-church story" | syr.quote.symeon-and-usthazanes | Yes, in other words. Locus stops one line short; see finding 2. | npnf202 lines 28870-28891 |
| P13-R | Rulings: divergence_note items for blasphemy-of-madmen and on-a-certain-day-a-pearl | (as above) | Left for the project lead by rule | Fixer notes |
| P14-1 | Finding 1, Aphrahat sentence invites a link to the crowd | syr.quote.ephrem-keeper-of-strangers | Yes, as worded | npnf213 lines 27123-27133 |
| P14-2 | Finding 2, "Later editors place it in Mesopotamia" | syr.quote.tatian-born-assyrian | Yes, as worded, in `modern_lens_note` and in the `sources` locus | anf02 lines 5545-5546, 5631-5634 |
| P14-3 | Finding 3, nothing sets Aphrahat's own view of marriage beside the put-down | syr.quote.the-wedding-feast-continues-for-but-seven-days | Yes, in other words ("virginity" for "the single life"), with a new `sources` entry | Parisot lines 47848-47853, 47982-47984 |
| P14-4 | Finding 4, `not_for` "which we do not hold here" | syr.quote.the-wedding-feast-continues-for-but-seven-days | Yes, as worded | npnf213 lines 25940-25947 |
| Dates | "Dates to restore" in part 13 | none listed | Nothing to restore | Part 13 review |
| Dates | "Dates to restore" in part 14 | none listed | Nothing to restore | Part 14 review |

Dates: neither round 1 file lists a date to restore. I also scanned `git diff aeb86dcd e6f81dc3` for all 34 records for removed lines with a year or `years`. The only hits are old bodies and old loci that round 1 already reviewed, and every `use_note.years` field is present at HEAD. No date is missing.

## Checks on each change

- **pearl-mysteries, `modern_rendering`.** New: "In it I saw mysteries of the Kingdom, likenesses and symbols of the Majesty. It became a fountain, and from it I drank mysteries of the Son." This is word for word the shared opening of syr.quote.a-pearl-upon-the-palm and syr.quote.on-a-certain-day-a-pearl. Source npnf213, lines 21794-21797: "I saw in it mysteries pertaining to the Kingdom; semblances and types of the Majesty; it became a fountain, and I drank out of it mysteries of the Son." No article before "mysteries", and the dash is gone. Fixed. The whole record now agrees with itself: `use_note.means` "mysteries of the Kingdom, types of the Majesty, and mysteries of the Son".
- **tatian-barbaric-writings, body.** New: "Address to the Greeks, ch. XXIX (cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 6964-6978): the quotation begins partway through the edition's sentence, at line 6970, where the edition has a dash and a lower-case "retiring"." It is one sentence, and it only cites the passage and says where the quote begins in it. It is a citation sentence. Line 6970 reads "evil,—retiring by myself, I sought how I might be able to discover", so "a dash and a lower-case "retiring"" and "at line 6970" are both true. The record's `text` opens "Retiring by myself". One point is off: the sentence opens at line 6962 ("Wherefore, having seen these things, and moreover"), not 6964. See finding 1.
- **symeon-and-usthazanes, `modern_lens_note`.** New: "Sozomen tells it in two steps. As the Christians grew in number, formed churches and appointed priests and deacons, the Magi grew deeply angry. Then the Jews charged the bishop, Symeon, with being a friend of the Caesar of the Romans, and Sapor believed them." Source npnf202, lines 28873-28877: "When, in course of time, the Christians increased in number, and began to form churches, and appointed priests and deacons, the Magi ... became deeply incensed against them." Lines 28885-28891: "The Jews ... were likewise offended. They therefore brought accusations before Sapor ... against Symeon ... and charged him with being a friend of the Cæsar of the Romans ... Sapor believed these accusations". The three causes are all kept, the charge is given to the Jews as Sozomen gives it, and the added contrast with the West is gone. "the bishop" fits the chapter heading at line 28870, "Symeon, Bishop of Persia". "two steps" describes the order of the telling, not a scheme. Fixed and true. The rest of the record agrees: `not_for` line 2 ("rather than visible organization, as the provocation") still fits. See finding 2 on the locus.
- **ephrem-keeper-of-strangers, `modern_lens_note`.** New: "He is not speaking of this crowd or of Ephrem." Source npnf213, Dem. XVII sec. 3, lines 27123-27133, speaks of "righteous men" and Moses ("I have made thee a God unto Pharaoh") and names neither Edessa's citizens nor Ephrem. True. It closes the link round 1 flagged, and the `not_for` line "a claim that anyone in this world believed Ephrem was God" still stands beside it.
- **tatian-born-assyrian, `modern_lens_note` and `sources` locus.** New: "A later teller, Epiphanius, says he came from Mesopotamia. A later editor places him by the Euphrates and the Tigris." Source anf02, lines 5631-5634: "know nothing very definite either as to the time or place of his birth. Epiphanius (Hær., xlvi.) declares that he was a native of Mesopotamia". Lines 5545-5546: "another Assyrian follows the Star of Bethlehem, from Euphrates and the Tigris". Both attributions are now right, and the new locus names each note at the right lines. The field names no modern scholar; "a later editor" is unnamed, and the field is not spoken for quotes. The record agrees with itself: `not_for` "a precise birthplace or city for Tatian" fits a region named by a later teller.
- **the-wedding-feast, `modern_lens_note`.** New: "Aphrahat also wrote that God set marriage in the world, that it is very good, and that he would not fault it, though he held virginity better." Source Parisot, Dem. XVIII sec. 8, lines 47848-47852: "Coniugium autem a Deo in mundo constitutum, absit nobis vitio quodam modo vertere ... Nihilominus alia inveniuntur aliis meliora"; lines 47982-47984: "Tandem creavit coniugium, ad generationem temporalem, et bonum est valde ; praestabiliorautem est virginitas." Every part is supported, and both ranges sit inside sec. 8 (sec. 9 opens at line 47985). The fixer's "virginity" is closer to "virginitas" than round 1's "the single life". The new `sources` entry names `syr.source.aphrahat-demonstrations-parisot`, which exists in `records/syr/source/` with Parisot's edition, and has exactly three keys. The record now agrees with itself: the lens note's "a man arguing that the celibate life is better" and the new sentence say the same thing from two sides.
- **the-wedding-feast, `use_note.not_for` line 2.** New: "married people's own view of marriage, which this passage does not give". True of npnf213 lines 25940-25947, where married people appear only as "the daughters of Eve" set against the vowed. Fixed as worded.

## Findings

1. NON-BLOCKING. syr.quote.tatian-barbaric-writings, body. Words: "(cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 6964-6978): the quotation begins partway through the edition's sentence". The sentence the body speaks of opens at line 6962: "Wherefore, having seen these things, and moreover". Line 6964 falls in the middle of that sentence ("examined the religious rites performed by the effeminate and the pathic,"). The fixer's note also says "the sentence opens at line 6964", which is not so. The body's claim is still true; only the range start is off. Minimal fix: change "lines 6964-6978" to "lines 6962-6978".

2. NON-BLOCKING. syr.quote.symeon-and-usthazanes, `sources[1].locus` (supports the new `modern_lens_note`). Words in the lens note: "and Sapor believed them." The second locus reads "lines 28883-28890". The words "believed these accusations" stand on line 28891: "believed these accusations, and at first, ground the Christians with". Line 28890 ends on the name "Sapor". The fixer's note says "Both sources entries already cover these lines; no locus change", but the range stops one line short. Minimal fix: change "lines 28883-28890" to "lines 28883-28891".

No blocking finding. No round 1 fix was left half done in any field where the fault stood. No new ranking, universal, causal link, staged scheme or false limit was added. No emic spoken field gained the word "modern", a modern scholar's name or a later year.

## What was searched

- `git diff db7a083a e6f81dc3 -- records/syr/quote/` and `git diff --name-only` for the same range; per-record `git diff --quiet` for all 34 ids.
- A read-only front-matter comparison, `db7a083a` against `e6f81dc3`, of all 34 records: `text`, `speaker_or_author`, `license`, `confidence`, every changed key, body text, and the key set and uniqueness of every `sources` entry.
- `git diff aeb86dcd e6f81dc3` for all 34 records, scanned for removed lines with a year or `years`.
- Fixer notes, "Round 1 review fixes" sections, in `records_full_read_2026-12-20/syr/` for the six changed records and for the-blasphemy-of-madmen and on-a-certain-day-a-pearl.
- Whole records at HEAD: pearl-mysteries, tatian-barbaric-writings, symeon-and-usthazanes, ephrem-keeper-of-strangers, tatian-born-assyrian, the-wedding-feast-continues-for-but-seven-days; `modern_rendering` of a-pearl-upon-the-palm and on-a-certain-day-a-pearl.
- anf02 lines 5543-5547, 5629-5636 (editor's preface and translator's notice), 6962-6980 (Tatian XXIX); `grep -n` for the sentence start, "evil,—retiring" and "as centred in one Being".
- npnf202 lines 28870-28892 (Sozomen II.9); `grep -n` for "The Jews, who through envy", "charged him with being a friend", "believed these accusations".
- npnf213 lines 27118-27134 (Aphrahat XVII.2-4).
- Parisot lines 47844-47856 and 47978-47986 (Dem. XVIII sec. 8 to the start of sec. 9).
- `records/syr/source/syr.source.aphrahat-demonstrations-parisot.md` (id and edition).


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 65028ceb); each record's notes file has a section "Round 2 recheck fixes". Parts 1 and 12 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `syr_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
