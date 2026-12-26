# hal full read: independent review, round 2 (targeted recheck), part 1

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `78df7a85`, base `3a71d46a`,
round 1 state `79918c49`. Set: the eight records in `hal_H1.txt`. The round changed seven of them;
`hal.dw.believe` was not touched.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking; 0 dates missing)

"npnf206" means `cic/texts/npnf206_jerome-principal-works.xml`. "npnf203" means
`cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`.

## Round 1 items

| Id | Record, field | Fixed? | Checked against |
|---|---|---|---|
| 1 (blocking) | hal.dw.church-failure `text`, "driven out of Rome" | Yes. "He left Rome under slander, as he told it." | Ep. 45 sec. 2, npnf206 8605-8609; sec. 6, 8695-8697; Apology III.22, npnf203 55428-55433 ("choosing my own" time) |
| 2 (blocking) | hal.dw.church-failure `tensions[0]`, "we keep both" | Yes. Removed; no near-form left in the record | Record read whole |
| 3 (blocking) | hal.dw.empire `text`, "had seen this in Rome" | Yes, in other words, and true. Rufinus is named as the teller and as an opponent. The men in chains are kept apart from the clergy | Rufinus II.5, npnf203 49018-49022, with his quotation of Ep. 22 at 49034-49063; Ep. 22 sec. 28, npnf206 6355-6361 and 6367-6385 |
| 4 (blocking) | hal.dw.hell `positions[1]`, "no one is judged before the day of judgment" | Yes, and the same fault was mended in `text`, `means` and the locus | Against the Pelagians I.28, npnf206 43839-43845, 43877-43878, 43887-43890 |
| 5 | hal.dw.hell `tensions[0]` | Yes, in other words. The new clause order is clearer. "Whether he had leaned" takes no side | Apology I.27, npnf203 52280-52296; II.12, 53373-53400 |
| 6 | hal.dw.apostolic `tensions[0]` and `text` | Yes, in both fields. Rufinus is named each time | Rufinus II.38, npnf203 50529-50545; II.39, 50566-50570; II.44, 50741-50749; Preface to Jeremiah, npnf206 47902-47905, 47916-47924 |
| 7 | hal.dw.apostolic `text`, "the life our monks lived" | Yes, as worded | Ep. 22 sec. 21, npnf206 6069-6074; sec. 36, 6722-6728 |
| 8 | hal.dw.empire `text`, "that worldliness" | Yes, as worded | Ep. 108 sec. 6, npnf206 20949-20953 |
| 9 | hal.dw.authority `positions[1]` | Yes, in other words, and true. The fixer is right that the printed chapter is XCV; XCVII is the file's division number | De Viris, npnf203 41262-41274; Apology II.4, 52880-52881 |
| 10 | hal.dw.doubt `text`, "we kept both" | Yes. "we gave both" | Ep. 127 sec. 7, npnf206 26164-26170; Ep. 39 sec. 6, 8125-8128 |
| Ruling | hal.dw.authority, "We were born after Nicaea" and `means` | Fair in round 1; unchanged | Dates rule |
| Ruling | hal.dw.inner-life and hal.dw.church-failure, the scorpion | Fair in round 1; unchanged | Preface to Ezekiel, npnf206 47995-47998 |
| Part 4 | hal.dw.inner-life, locus "an old friend" resting on the editor's chapter title | Yes. The locus now rests on Jerome's own lines | Apology I.1, npnf203 51077-51080; I.11, 51509-51510 |
| Part 11 | hal.dw.hell `positions[2]`, "no census of the lost" | Yes. Removed | Record read whole |
| Parts 6, 8 | hal.dw.church-failure, "driven out" | Yes, same as finding 1 | As finding 1 |
| Dates | None listed for this part | Nothing to restore. `git diff 3a71d46a 78df7a85` removes no year or span | The eight records |

## New `sources` entries

| Record | Source | Scope | Locus | License |
|---|---|---|---|---|
| hal.dw.apostolic | hal.source.vulgate-prefaces | Inside vii.iv (div vii.iv.ix) | Right. Jerome's own words, 47916-47924, from the Preface to Book I | `public-domain`, as in every other hal entry for it |
| hal.dw.authority | hal.source.jerome-de-viris | Inside v.iii (div v.iii.xcvii) | Right. "the Nicene faith as represented by Athanasius" stands at 41269 | Same |
| hal.dw.empire | hal.source.rufinus-apology | Inside vi.xi (div vi.xi.iii.vi) | Right. The words stand at 49018-49022, around the editor's note | Same |

No record has a duplicate entry, and no entry lacks `source_id` or `locus`.

## Matters several records tell

- 1, leaving Rome: `hal.dw.church-failure` agrees.
- 2, Blaesilla: `hal.dw.inner-life` gives the crowd's charge as the crowd's. `hal.dw.doubt` names no cause of death.
- 3, the attack: `hal.dw.church-failure` agrees ("our women told", "heretics", "all our house's goods"). Ep. 137,
  npnf206 28468-28474; Ep. 139, 28596-28601.
- 4, Marcella: `hal.dw.doubt` agrees. No house and no clergy are named. `hal.dw.church-failure` cites Ep. 127
  sec. 10 rightly (26273-26286).
- 6, Paula: `hal.dw.empire` touches only her giving and her Hebrew. Nothing conflicts.
- 9, Rufinus: `hal.dw.inner-life` ("an old friend", once reconciled) agrees.
- 10, the dream: `hal.dw.believe` gives it as Jerome's own dream, with no year and no town. See finding 2 on the order.
- 11, Nicaea: `hal.dw.authority` agrees.
- 13, hell and mercy: `hal.dw.hell` agrees in every spoken field. "We did not claim to know who, in the end, finds
  that way" was not touched. It speaks of persons, and I.28 speaks of classes, so I do not find it contradicted.
- 14, limits: no "keep both" form is left in the set. "We give no answer to that" is in the community's own words.
- 5, 7, 8, 12 and 15 are not told in a spoken field of this set.

None of the nine recorded tellings is in this set.

## Findings

1. **hal.dw.empire, `text`. NON-BLOCKING.** Words: "The same letter warns against men in chains, with long hair and
   beards like those of goats." True, but a hearer will take "men in chains" for prisoners. Ep. 22 sec. 28, npnf206
   6355-6359: "Avoid men, also, when you see them loaded with chains and wearing their hair long like women ... not to
   speak of beards like those of goats, black cloaks, and bare feet braving the cold." They wear the chains for show;
   at 6365-6366 they "feign a sad mien and pretend to make long fasts while at night they feast in secret". Minimal
   fix: "The same letter warns against men who put on chains for show, with long hair and beards like those of goats."

2. **hal.dw.believe, `text`. NON-BLOCKING, outside the diff.** Words: "After that dream he swore off the old books and
   read scripture with more zeal than he had ever given them." Jerome puts the oath inside the dream. Ep. 22 sec. 30,
   npnf206 6499-6503: "Accordingly I made oath and called upon His name ... Dismissed, then, on taking this oath, I
   returned to the upper world". Only the zeal comes after (6510-6511, "thenceforth I read the books of God with a
   zeal greater than I had previously given to the books of men"). "Swore off" can mean only "gave up", so the
   sentence is not plainly false. The fixer saw this and left it. Minimal fix: "In that dream he swore off the old
   books. After it he read scripture with more zeal than he had ever given them."

## For the project lead

- `hal.dw.hell` `not_for[1]` still says "a claim that Jerome never sympathized with universal restoration; he renounced
  it under controversy". Jerome's Apology I.27 denies the sympathy. Listed in round 1; left by rule.
- The unspoken note in `hal.source.jerome-ep45` calls the departure an "informally-driven expulsion". Matter 1 now
  tells it as his own choice of time. No spoken field follows the note in this set.

## What was searched

- `git diff 79918c49 78df7a85` and the removed lines of `git diff 3a71d46a 78df7a85` for the eight records; each
  record read whole at HEAD; the "Round 1 review fixes" section of each notes file; mentions of the eight ids in every
  round 1 review file.
- Source records read: vulgate-prefaces, jerome-de-viris, rufinus-apology, jerome-ep45, jerome-apology-rufinus,
  jerome-against-pelagians. License values for the three newly cited sources across all hal records.
- Passages printed and read: npnf206 Ep. 22 secs. 21, 27-28, 30, 35-36; Ep. 39 sec. 6; Ep. 41 sec. 3; Ep. 45 secs.
  2, 6; Ep. 108 secs. 6, 15; Ep. 127 secs. 5, 7, 10; Ep. 137; Ep. 139; Against the Pelagians I.28, I.33; Prefaces to
  Jeremiah and Ezekiel. npnf203 De Viris XCV; Rufinus II.5, II.38-39, II.44; Jerome's Apology I.1, I.11, I.27,
  I.30-31, II.4, II.12, III.22. Not every passage was printed to its last line.
- Division lines in both files, to place each cited line. A grep for "swore" across the hal records.
- The front matter of the eight records was parsed; all parse, and no `sources` list holds a duplicate.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
