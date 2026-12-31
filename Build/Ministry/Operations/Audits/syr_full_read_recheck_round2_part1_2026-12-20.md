# syr full-read fix pass: independent review, round 2 (targeted recheck), part 1

Reviewer: independent Opus review, round 2 (targeted recheck)

Scope: branch `claude/records-full-read-syr`, round 1 state `db7a083a`, head `e6f81dc3`, pass base `aeb86dcd`. Records: syr.dw.born-again-endtimes, syr.dw.corpus-and-its-edges, syr.dw.death-judgment, syr.dw.decides, syr.dw.one-church, syr.dw.penitence-prayer, syr.dw.physician, syr.dw.apostolic. The fix round touched all of these except syr.dw.born-again-endtimes, which round 1 passed and which was not edited.

VERDICT: REVISE (1 blocking, 1 non-blocking)

## Round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | Paste fault in `sources` (blocking) | corpus-and-its-edges | yes | Duplicate-key YAML load of every syr record; each entry has exactly `source_id`, `locus`, `license` |
| F2 | Paste fault in `sources` (blocking) | death-judgment | yes | Same YAML load |
| F3 | False limit "no list of who exactly burns" (blocking) | death-judgment | partly | Fixed for sins (npnf213 23887-23889, 23963-23965; 26731-26736). New wording is itself contradicted by npnf213 16120-16122. See finding 1 |
| F4 | Added model link in `positions[2]` (blocking) | penitence-prayer | yes | npnf213 27604-27631 (retort and chastisement), 27635-27640 (great reward; Jacob, Joseph). Same link also removed from `means` |
| F5 | Book of the Laws called "our other writings" (blocking) | apostolic | yes, in `text`, `positions[1]`, `positions[2]`, `means` | anf08 68966-68975; npnf213 25834-25848 |
| F6 | "a church of ours" too wide (non-blocking) | corpus-and-its-edges | yes, in `text`, `positions[1]`, `means` | npnf201 9772; chronicle-of-edessa_cowper.txt 53 |
| F7 | Over-shrink, apostle origin dropped (non-blocking) | corpus-and-its-edges | yes | addai 29, 89 |
| F8 | "their songs" too wide (non-blocking) | one-church | yes | npnf202 32084-32101; npnf203 15057-15066 |
| F9 | "God's own people" reads as comfort (non-blocking) | penitence-prayer | yes ("Their own fathers") | npnf213 27604-27606, 27615-27631, 27635-27637 |
| F10 | positions[1] reads as one cause (non-blocking) | physician | yes | Hallock 40 (VII.3), 43 (VII.6) |
| Date | "long after the king's day" | corpus-and-its-edges | yes, restored as at `aeb86dcd` ("long after the king's day"), with the pass's "So" kept | `git diff aeb86dcd e6f81dc3`; no other year changed ("201", "344", "410" stand) |
| Ruling | "though we cannot be sure it stood in the first writing" may stand | corpus-and-its-edges | no change needed; none made | |
| Ruling | "the sage never names his own office" fair | decides | no change needed; none made | |
| Extra | Theodoret locus I.7 to I.6 | decides | yes | npnf203 6226-6228 "Chapter VI.—General Council of Nicæa"; 6244-6253 and 6269-6270 lie before "Chapter VII" at 6362-6364 |

No item from round 1's "For the project lead" list is re-raised here.

## Reworded `positions` lines (readability only)

Eight such lines fall in my records. Each was read against its passage.

| Record | New words | Passage | Result |
|---|---|---|---|
| corpus-and-its-edges `positions[3]` | "our gaps are plain and named: common believers, the women's own words, the enslaved, our rivals' own voices" | record's own `text` ("Ordinary believers left no writings ... The women of the covenant had not one line ... The Jewish answers to our teachers we hold only as our teachers tell them") | Same claim. Pass |
| death-judgment `positions[0]` | "Sheol's rule is already broken; the hymns show death's own defeat" | npnf213 15889, 16131-16171 (Death trembles; plundered by the Son of Mary) | Pass |
| decides `positions[0]` | "our bishops had real power: local bishops, synods at times, and one bishop at Nicaea" | Parisot XIV; npnf203 6269-6270 (James of Nisibis at Nicaea) | Same claim as "episcopal authority was real". Pass |
| decides `positions[3]` | "we met false teaching by answering it and drawing the line, not by trial" | record's own `text` ("teaching, with answers in writing, and with our own boundary - not with a standing court") | Pass |
| one-church `positions[2]` | "we were one people with one name, across every border we knew" | anf08 68966-68968 ("wherever we are, we are all called after the one name of Christ") | Same claim; the line stays credited to the dialogue in `tensions` and `not_for`. Pass |
| penitence-prayer `positions[0]` | "the healer must not refuse healing or tell what he sees" | Hallock 41 (VII.4): "you should not withhold healing from him who needs healing ... when he has revealed to you do not publish it" | Pass |
| penitence-prayer `positions[1]` | "healing is real: the healed go back to the full life and struggle of the church" | Hallock 40 (VII.3): "he who is not ashamed has his wound healed, and again returns to go down into the conflict"; "the king ... numbers and considers him with his army" | Pass |
| physician `positions[2]` | "the sinful woman's welcome is our own picture of how he takes in the unworthy" | npnf213 23395-23410 | Same claim. Pass |

The task message names nine such lines across the round; the ninth is not in my records.

## Findings

### 1. BLOCKING. syr.dw.death-judgment, `text`
New words: "Our teachers warned that some sins lead to Gehenna. But they named no man and no nation who must burn."

The first sentence is true (npnf213 23888-23889, "if it should go to Sheol with thee, thy road will be straight to Gehenna"; 23963-23965, "thy portion shall be with the adulterers, and thy hell with the fornicators").

The second sentence is a new false limit. Our own hymn names one man bound for Gehenna. Nisibene Hymns, npnf213 lines 16120-16122: "For Thy compulsion gives life to sinners also: Iscariot would rather again choose for himself the death of Sheol, than the life of Gehenna." Line 16122 sits inside this record's own Nisibene locus ("lines 15889, 16122 and 16131-16171"). The fixer's search covered "gehenna" from line 13600, which hits line 16122, and the note still says no human person is named.

"No nation" holds: a grep of npnf213 after line 13600 for "gehenna", "outer darkness", "unquenchable fire", "everlasting fire", "eternal fire" finds no people or nation sent there (hits at 16122, 16846, 16871, 16899, 17498, 20798, 21194, 23889, 25715, 26732, 28437, all read).

`positions[2]` ("the fate of each outsider is not mapped ... not in a roster") and `means` still stand, since Judas is no outsider.

Minimal fix: "Our teachers warned that some sins lead to Gehenna. Beyond Judas the betrayer, they named no man and no nation who must burn."

### 2. NON-BLOCKING. syr.dw.penitence-prayer, `sources` (Aphrahat select entry)
New locus words: "XXI.1 and XXI.7-8 (... the persecuted have received a great reward, as Jacob and Joseph; ... lines 27419-27431 and 27604-27640)".
The great-reward line is XXI.8 (npnf213 27635-27637, "I will instruct thee about the persecuted, that they have received a great reward"). Jacob and Joseph are XXI.9: line 27638, "9. Jacob was persecuted, and Esau was a persecutor"; line 27640, "Joseph was persecuted". The line range is right; the section label is short by one.
Minimal fix: "XXI.1 and XXI.7-9".

## Whole-record reads after the fixes

- syr.dw.apostolic: consistent. Every "our writings" now reads "the writings of our time", and the Book of the Laws is named as Bardaisan's school's dialogue. `not_for` agrees.
- syr.dw.corpus-and-its-edges: consistent. "church building" now in `text`, `positions[1]` and `means`. The new sentence "It tells that our church began from an apostle" fits "We tell it as our legend, not as our history." New Addai locus checked: line 29 ("Judas Thomas sent to Abgar, Addai the Apostle, who was one of the seventy-two Apostles"), lines 87-89 (Palut "received the hand of the priesthood from Serapion ... from the succession of the hand of the priesthood of Simon Cephas").
- syr.dw.death-judgment: consistent apart from finding 1. New loci checked: VIII.19 at npnf213 26731-26736 ("afraid of the second death ... in outer darkness ... But as for the wicked who are not faithful, in the Resurrection woe to them"); On Admonition and Repentance at 23887-23889 and 23962-23965.
- syr.dw.decides: consistent. Theodoret locus now agrees with the chapter heading.
- syr.dw.one-church: consistent. "the songs of Bardaisan's son" matches Sozomen and Theodoret.
- syr.dw.penitence-prayer: consistent. `text`, `positions[2]` and `means` all now give the great reward as the sage's answer, with the long wait said of the taunters' own fathers. No sentence now joins the two.
- syr.dw.physician: consistent. `positions[1]` now agrees with `text` ("The shame that hides a wound lets it fester until it cannot be healed").

No changed emic spoken field has the word "modern", a modern scholar's name, or a year after the window. No new ranking, universal, scheme or causal link found in the diff other than finding 1's limit.

## What was searched

- `git diff db7a083a e6f81dc3` for all eight records; `git diff --name-only` for the round; `git diff aeb86dcd e6f81dc3` for corpus-and-its-edges and for digits in all doctrinal_witness records.
- Fixer notes, "Round 1 review fixes", for all eight records.
- YAML: every file in `records/syr/` loaded with a duplicate-key check; every `sources` entry checked for exactly `source_id`, `locus`, `license`. All pass.
- npnf213: 16118-16124, 16840-16847, 16897-16900, 17496-17499, 23885-23890, 23960-23966, 26725-26737, 27600-27642, 28430-28452; grep after line 13600 for "gehenna", "unquenchable fire", "everlasting fire", "eternal fire", "outer darkness"; grep 24500-29000 for "fire" with "jew", "people", "nation"; line numbers of "Jacob was persecuted" (27638) and "Joseph was persecuted" (27640).
- Hallock (aphrahat_demonstrations-2-7_hallock1932.txt): lines 38-44.
- addai_doctrine-of-addai.txt: lines 29, 87-89.
- anf08: lines 68962-68976.
- npnf203: lines 6226-6230, 6244-6253, 6269-6270, 6360-6364.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 65028ceb); each record's notes file has a section "Round 2 recheck fixes". Parts 1 and 12 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `syr_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
