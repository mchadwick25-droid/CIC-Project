# syr full-read fix pass: independent review, round 1, part 1

Reviewer: independent Opus review, round 1

Scope: branch `claude/records-full-read-syr`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`, head `db7a083a2f9438d62af45883f0d5cc57f0918f46`. Changed set (7): syr.dw.born-again-endtimes, syr.dw.corpus-and-its-edges, syr.dw.death-judgment, syr.dw.decides, syr.dw.one-church, syr.dw.penitence-prayer, syr.dw.physician. Unchanged set (1): syr.dw.apostolic.

VERDICT: REVISE (5 blocking, 5 non-blocking)

## Table of changed records

| Record | Sentences changed | Result |
|---|---|---|
| syr.dw.born-again-endtimes | text 2, positions 1, means 1, locus 1 | Pass. All changes check out. |
| syr.dw.corpus-and-its-edges | text 6, positions 1, means 1, sources 3 | Revise. Front-matter defect (finding 1). Two non-blocking (6, 7). |
| syr.dw.death-judgment | text 2, sources 3 | Revise. Front-matter defect (finding 2). New limit is false (finding 3). |
| syr.dw.decides | tensions 1 | Pass. |
| syr.dw.one-church | text 3, means 1, sources 3 | Pass with one non-blocking (finding 8). |
| syr.dw.penitence-prayer | text 2, positions 1, means 1, loci 2 | Revise. positions[2] adds a link the passage turns the other way (finding 4). One non-blocking (9). |
| syr.dw.physician | text 2, loci 2 | Pass with one non-blocking (finding 10). |

Front matter, all seven: no confidence mark changed (no `confidence` line in any diff). `use_note.status` is `provisional` in all seven. Body is empty in all seven. `use_note.means` is one sentence in all seven. `not_for` has four lines or fewer in all seven. No record-talk gate word in any changed `text`. The two YAML defects are findings 1 and 2.

## Findings

### 1. BLOCKING. syr.dw.corpus-and-its-edges, `sources` (front matter)
The new `doctrine-of-addai` entry was pasted between the Aphrahat entry's `locus` and its `license`. Result in the working tree:
```
- source_id: syr.source.aphrahat-select-demonstrations
  locus: "the two dated composition phases; and XXI, ..."
- source_id: syr.source.doctrine-of-addai
  locus: "the story runs past Abgar's death ..."
  license: public-domain
  license: public-domain
```
A YAML parse (SafeLoader with a duplicate-key check) shows `syr.source.aphrahat-select-demonstrations` now has no `license`, and the Addai entry has the key `license` twice. Base had `license: public-domain` on the Aphrahat entry.
Fix: move one `license: public-domain` line up so it sits under the Aphrahat `locus`, and leave one under the Addai `locus`.

### 2. BLOCKING. syr.dw.death-judgment, `sources` (front matter)
Same paste fault. `syr.source.ephrem-nisibene-hymns` now has no `license`; the new `syr.source.bardaisan-book-of-laws` entry has `license` twice. Base had `license: public-domain` on the Nisibene entry.
Fix: move one `license: public-domain` line up under the Nisibene `locus`.
A scan of every record in `records/syr/` found these two files and no others with a duplicate key or a source entry with no license.

### 3. BLOCKING. syr.dw.death-judgment, `text`
New words: "Our sage set out degrees of punishment, each by its deeds. But we made no list of who exactly burns."
The first sentence is supported: npnf213 lines 28435-28450, "Also in respect of penalty, I say that all men are not equal ... every man according to his works shall receive his requital."
The second sentence is a new limit, and our own texts name who goes to Gehenna by kind of sin:
- Ephrem, Homily On Admonition and Repentance (source record syr.source.ephrem-three-homilies; homily opens at npnf213 line 23824), lines 23963-23965: "lo! thy portion shall be with the adulterers, and thy hell with the fornicators." Lines 23887-23889: "cleanse thy soul from wrath; for if it should go to Sheol with thee, thy road will be straight to Gehenna."
- Aphrahat, Demonstration VIII, npnf213 lines 26735-26736: "But as for the wicked who are not faithful, in the Resurrection woe to them".
The fixer's note says "searched npnf213 ... for 'Gehenna' ... no passage names groups who burn". The search terms would have hit line 23889. The note's claim is wrong.
What is true: no text names persons or peoples. The texts do name sins that lead there.
Minimal fix: "Our sage set out degrees of punishment, each by its deeds. Our teachers warned that some sins lead to Gehenna. But they named no person or people who must burn."

### 4. BLOCKING. syr.dw.penitence-prayer, `positions[2]`
New words: "prayer that seemed unheard was a real question to us; we endured it, as God's people of old waited many years to be set free".
Passage: npnf213 lines 27604-27606, "As to those that reproach us (saying):- 'Ye are persecuted and are not delivered,' let them be ashamed themselves, that at every time they have been persecuted, even for many years before they were delivered." The "they" is the taunters' own people, Israel. The sage goes on (lines 27615-27631) to say they "did not amend", that God said "In vain have I smitten your sons, for they did not accept chastisement", and that they "forsook Him, and worshipped idols". So the sage uses Israel's long wait as a retort to the taunter, and as chastisement. He does not hold it up as a model of patient endurance. The added link "as God's people of old waited" is a Stretch. The model the sage does give is XXI.8-9, lines 27636-27642: "the persecuted ... have received a great reward", then Jacob, Joseph and the rest.
Positions is the spoken fallback for this record type (engine/m1/spoken_fields.py line 137).
Minimal fix: "prayer that seemed unheard was a real question to us; our sage answered that the persecuted of old waited long and won a great reward".

### 5. BLOCKING. syr.dw.apostolic (unchanged record, second read), `text` and `positions[1]`, `positions[2]`, `use_note.means`
Words: "What our other writings show is practice older than proof. When they begin, the practices are already there: assembly on the first day, fasting, ..." and "Our writings show it only from the point where they begin."
Source of first-day assembly and fasting: The Book of the Laws of Divers Countries, anf08 lines 68966-68971: "On one day, the first of the week, we assemble ourselves together, and on the days of the readings ... we abstain from taking sustenance." That is the dialogue of Bardaisan's school. Every other record in this world keeps it apart from "our" writings: syr.dw.death-judgment `text`, "The dialogue from Bardaisan's school said ..."; syr.dw.one-church `not_for`, "a claim that the 'one name' line is the community's own rather than from Bardaisan's dialogue"; syr.dw.god positions, "we stand near the dialogue of Bardaisan's school". Calling it "our other writings" misattributes a rival school's text to the community.
Minimal fix (text): "The other writings of our time show practice older than proof. A dialogue from Bardaisan's school already speaks of Christians who gather on the first day and fast on the days of the readings. Our sage's letters show the covenant already set enough to need correcting." Adjust `positions[1]`, `positions[2]` and `means` to "the writings of our time" in the same way.

### 6. NON-BLOCKING. syr.dw.corpus-and-its-edges, `text` and `positions[1]`
New words: "That line is the oldest dated word about a church of ours in Edessa".
Eusebius, Church History I.13 (source record syr.source.eusebius-historia-ecclesiastica), npnf201 line 9772, dates the Thaddeus preaching at Edessa: "These things were done in the three hundred and fortieth year." That is a dated word about the church of Edessa in the community sense, though it is legend and names no building. The chronicle's flood line (chronicle-of-edessa_cowper.txt line 53, "they destroyed the temple of the church of the Christians") is the oldest dated line about a church building.
Minimal fix: "That line is the oldest dated word about a church building of ours in Edessa". Same in `positions[1]`.

### 7. NON-BLOCKING. syr.dw.corpus-and-its-edges, `text` (over-shrink)
Removed: "to give our church an apostolic beginning". The purpose is not in a vendored text, so removing "to give" was right. But what the story does is in it: addai_doctrine-of-addai.txt line 89, Palut "received the hand of the priesthood from Serapion ... from the succession of the hand of the priesthood of Simon Cephas", and throughout, "Addai the Apostle". The new text says only that the story runs past the king's death.
Minimal fix: add after "So it was written down after the king's day.": "It tells that our church began from an apostle."

### 8. NON-BLOCKING. syr.dw.one-church, `text`
New words: "Their teaching we answered by name in prose. Later tellers say our poet also met their songs with songs of his own."
Sozomen III.16, npnf202 lines 32084-32101, and Theodoret IV.26, npnf203 lines 15057-15066, speak of the songs of Harmonius, son of Bardesanes, and no one else. "their songs" reads as the songs of all the rivals just named, Marcion's and Mani's people too.
Minimal fix: "Later tellers say our poet also met the songs of Bardaisan's son with songs of his own."

### 9. NON-BLOCKING. syr.dw.penitence-prayer, `text`
New words: "God's own people, he said, were persecuted for many years before they were delivered."
The words are true to lines 27604-27606, but the sage says it of the taunters' own people, as a retort (see finding 4). As worded it reads as a word of comfort.
Stronger wording: "Their own fathers, he said, were persecuted for many years before they were delivered."

### 10. NON-BLOCKING. syr.dw.physician, `positions[1]`
Words (unchanged): "God does not reject the penitent - concealment, not sin, is what blocks healing".
The fixer dropped "the only thing" from `text` because Demonstration VII names other hindrances: Hallock line 43 (VII.6, "the healing of him who has been smitten a second time will be difficult") and line 62 (VII.25, "there is one who confesses his sin, and penitence is not given to him"). positions[1] still reads as the one cause. It is the spoken fallback.
Minimal fix: "God does not reject the penitent; hiding the wound, not the wound itself, is what lets it fester".

## Dates to restore

- syr.dw.corpus-and-its-edges, `text`. Old words: "It was written down long after the king's day". New: "So it was written down after the king's day." The fixer's note gives the class as resting on later scholars. This is not an AD year or a counted span. It is listed only so the lead can rule on whether a vague span like "long after" falls under the dates rule. No AD year was removed or changed in any of the seven records (checked every diff for digits; "201", "344" and "410" stand as before).

## Rulings on the fixers' unsettled items

- syr.dw.born-again-endtimes, Nativity Hymn I (npnf213 line 17614) not in sources. Not a spoken sentence. The text does not lean on it, and it agrees with the text ("the rest that are not buried, are last caught up to meet Him"). No change needed.
- syr.dw.corpus-and-its-edges, "the flood of 201" in `means`. Dates policy. Under "For the project lead".
- syr.dw.corpus-and-its-edges, "though we cannot be sure it stood in the first writing". Spoken. Ruling: unsupported by any vendored text (I searched chronicle-of-edessa_cowper.txt for "interpol", "later hand", "added", "genuine", "authentic"; no hit raises the doubt). It is a hedge that lowers the claim, not a Stretch. It can stand. If the lead wants every hedge grounded, the true wording would be: "That line is the oldest dated word about a church building of ours in Edessa."
- syr.dw.corpus-and-its-edges, `tensions` "the record itself". Not a spoken field for doctrinal_witness (spoken = `text`, with `positions` as fallback; engine/m1/spoken_fields.py lines 135-138). Not a gate failure. No change needed.
- syr.dw.decides, "the sage never names his own office". In `tensions`, not spoken. Ruling: fair. Parisot's preface, lines 955-963, gives the two places most often read as self-naming: XIV.1, "[nos] episcopi, presbyteri, diaconi" (Parisot text lines 33095-33100), and XIV.25, the laying on of hands "quam homines ... a nobis accipiunt". Parisot himself calls both "dubiae ... significationis" (line 965). So the sage counts himself in a group that includes clergy, but names no office of his own. A fuller true wording, if wanted: "the sage never names his own office in plain words, though one letter speaks of ordination received from us".
- syr.dw.decides, "the year 344" and "In 410". Dates policy. Under "For the project lead".
- syr.dw.penitence-prayer, `tensions` "techniques for quieting the mind are not this world's own idiom" against Demonstration VI. Ruling: fair. npnf213 lines 25846-25851 praise the one who "shall take up Thy yoke in his youth, and sit alone and be silent" as counsel for the celibate solitary life, not a technique for quieting the mind. Not a spoken field.
- syr.dw.physician, `tensions` "an unconditioned modern acceptance". Not a spoken field for doctrinal_witness, so not a horizon gate failure. Policy question for the lead whether the horizon rule should reach `tensions`.

## Second read of unchanged records

Only one unchanged record was in the set, so I read it: syr.dw.apostolic. Sentence by sentence:
- "Addai the apostle came to Edessa, healed the king, and set the church's life in order." Supported: addai line 31 ("he was cured of the plague of the disease"), line 75 ("he built churches ... appointed in them deacons and elders ... and the orders of the ministry within and without he taught").
- "the king's scribe wrote these things down, and the keeper of the king's writings laid them up." Supported: addai line 91 ("Labubna ... the king's scribe, wrote these things of Addai ... Hannan also, the Tabularius ... placed it among the records").
- "Our own account of how we knew our practices went back to the apostles was a story." Fair. I searched npnf213 (lines after 14000) for "Thomas", "Addai", "Addaeus": the only hit, line 16501 and the hymn around it (lines 16490-16510), speaks of the Apostle's bones in Edessa, not of practice handed down.
- "the people coming daily to the service to hear the Diatessaron read." Supported: addai line 65.
- "assembly on the first day, fasting" as "our other writings": finding 5.
- "the covenant already established enough to need correcting." Fair: npnf213 lines 25834-25848 (Demonstration VI, counsel to the solitaries and virgins).
- "practice older than proof"; "Our writings show it only from the point where they begin." Fair synthesis once finding 5 is fixed.

## For the project lead

- Dates: "the flood of 201" (corpus-and-its-edges `means`; the vendored edition's own note in the removed body computes 202), "the year 344" and "In 410" (decides). All left as before, as the brief requires.
- Vague spans: whether "long after the king's day" counts under the dates rule (see "Dates to restore").
- Horizon: syr.dw.corpus-and-its-edges speaks of "our city chronicle" in the voice. Assemani's introduction (chronicle-of-edessa_cowper.txt line 32) puts the chronicler about 550, after this world's window (to 410). The sentence that names the chronicle predates this pass; the fixer added a second one ("For the last decades before the synod, our city chronicle gives ..."). Whether the voice may call a later compilation "our" chronicle is a policy question.
- Whether the horizon and record-talk rules should reach `tensions` (physician "modern"; corpus "the record itself"; one-church "a modern visitor", "the record's ironies").

## For the build thread: same fault elsewhere

- The paste fault in findings 1 and 2 appears in no other syr record (full scan of `records/syr/`).
- The limit in finding 3 appears only in syr.dw.death-judgment (searched `records/syr/` for "who burns", "roster", "no list of", "damned").
- No other syr record calls the Book of the Laws "our" writings (searched `records/syr/` for "our writings", "our other writings", "Book of the Laws", "Bardaisan's school").

## What was searched

- Diffs: `git diff aeb86dcd db7a083a` for each of the seven changed records; the full working-tree text of all eight records; all eight fixer notes.
- YAML: each syr record parsed with a duplicate-key check, and each `sources` entry checked for `license`.
- npnf213: Dem XXII lines 28430-28500; Dem XXI lines 27419-27431 and 27600-27642; Dem VI lines 25834-25854 and 26340-26347; Dem VIII lines 26725-26800; Nisibene lines 15886-15892, 16118-16135, 16168-16172, 16490-16510, 16790-16848, 16984-16999; Nativity line 17610-17616; Ephrem homilies lines 23393-23411, 23824 heading, 23884-23892, 23955-23965, 24218-24226. Grep (lines after 14000) for "gehenna", "everlasting fire", "unquenchable", "outer darkness", "shall burn", "torment"; for "bardes", "bardai", "marcion", "mani", "manich"; for "communion", "fellowship", "excommun"; for "thomas", "addai", "addaeus".
- Hallock: lines 38-43 and 62.
- Parisot: lines 930-965 and 33095-33115; grep "a  nobis  accip".
- chronicle-of-edessa_cowper.txt: lines 26-145 and notes 262-280; grep "interpol", "later hand", "added", "genuine", "authentic", "christian".
- addai_doctrine-of-addai.txt: lines 31, 65, 75, 85-91; grep for "year".
- npnf201: grep "340th" and "three hundred and fortieth"; lines 9745-9772.
- npnf202 lines 32083-32104; npnf203 lines 15055-15067; anf08 lines 68960-68982.
- ephraim_prose-refutations_mitchell1912-1921.txt lines 683, 959, 981-983, 991, 1015, 1541, 1551; grep "communion", "fellowship".
- engine/m1/spoken_fields.py, engine/m1/gates.py, engine/m1/schemas.py, engine/m1/cross_world.py, to learn which fields are spoken and whether `license` is required.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
