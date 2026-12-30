# Recheck of the lpc full-read fix pass, round 2, part 9 (quote records R8b)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-lpc`, HEAD `6e31db8d`. State the round 1 reviewer saw: `81991cc6`. Base of the pass: `ff184f9a`. Set: the 13 records in `lpc_R8b_changed.txt` and the 39 in `lpc_R8b_unchanged.txt` (52 quote records). Round 1 review: `Build/Ministry/Operations/Audits/lpc_full_read_review_round1_part9_2026-12-20.md`.

VERDICT: REVISE (1 blocking, 1 non-blocking; all 8 round 1 findings fixed or rightly left; 0 dates to restore, none missing)

## Round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | Blocking: "wicked certificates" over-removal | lpc.quote.thousands-of-certificates-daily | yes (other words) | anf05 lines 44358-44364 (De Lapsis 27); lines 33696-33707 (Ep. LI section 14) |
| F2 | "Pentecost" restored in claim_guards[0] | lpc.quote.who-should-despair-of-the-forgiveness-of-his-sins | yes | npnf106 line 13577; npnf108 line 26751 (Ps. 133 section 2) |
| F3 | Fixer's reason wrong; no record change asked | lpc.quote.the-people-kept-watch-at-the-door | yes (notes corrected; record rightly unchanged) | notes file; Knopf line 4881 |
| F4 | "a man" narrows "That person" | lpc.quote.the-mildest-condemnation-of-all | yes (other words: "one who") | npnf105 line 2558 |
| F5 | "is arguing against" added a contrast link | lpc.quote.the-branch-cut-from-the-vine | yes in the spoken field; new `sources` locus is wrong (finding 1) | npnf106 lines 12466, 12931; npnf104 lines 11867-11896 |
| F6 | "felt at its own worst point" | lpc.quote.shepherd-wounded-in-the-flock | yes | anf05 lines 43724-43733 |
| F7 | "had taught" suggests public teaching | lpc.quote.the-psalms-hung-upon-the-wall | yes (minor locus point, finding 2) | Weiskotten lines 4882-4887, 4919-4925 |
| F8 | not_for line too broad | lpc.quote.the-trees-and-the-trembling-executioner | yes | Knopf lines 4924-4926 |
| R1 | Acta "official trial record" vs "compilation" | lpc.quote.thanks-be-to-god | left for the project lead (not re-raised) | n/a |
| R2 | "Decian" unsupported | lpc.quote.thousands-of-certificates-daily | yes (stays out) | record modern_lens_note |
| Dates | None listed | all 52 | n/a; no `years` line differs from `ff184f9a` | script compare |

Notes on the fixes in other words:
- F1. New words: "The 'wicked certificates' were papers that said a person had made the sacrifice. Some got one from the magistrate and did not sacrifice." Both halves stand. De Lapsis 27 (anf05 lines 44358-44364): "although they have not polluted their hands with abominable sacrifices, yet have defiled their conscience with certificates ... He says that he has done what another has actually committed". Ep. LI section 14 (lines 33705-33707): "I either went or charged some other person going to the magistrate, to say that I am a Christian, that I am not allowed to sacrifice". The record now agrees with lpc.term.libelli. No emperor is named.
- F4. "one who teaches" keeps the breadth of "That person ... who teaches" (npnf105 line 2558). Fair.

## Findings

### 1. BLOCKING. lpc.quote.the-branch-cut-from-the-vine, sources[1].locus (new in this round; wrong division)

Record words: "On Baptism, Against the Donatists, Book III, chapter 17, section 22 (those baptized outside the Church are not freed from sins on coming to unity by a repetition of baptism); English at cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 11896".

The line is right but the division is not. In npnf104, Chapter 17 opens at line 11867 (`<div4 type="Chapter" n="17" ...>`, "Chapter 17.—22."). Chapter 18 opens at line 11884 (`<div4 type="Chapter" n="18" ...>`), and line 11886 reads "Chapter 18—23. 'As my Father hath sent me,' says our Lord". Line 11896, the cited words ("those also who are more openly without the Church, if they have received the same sacraments, are not freed from their sins on coming, after correction, to the unity of the Church, by a repetition of baptism"), falls inside Chapter 18, section 23. The fixer's notes file gives the same wrong division.

The spoken sentence it backs ("That is close to the Donatist view, which Augustine rejected.") is sound; only the citation is wrong.

Minimal fix: change "chapter 17, section 22" to "chapter 18, section 23" in the locus (and in the notes file).

### 2. NON-BLOCKING. lpc.quote.the-psalms-hung-upon-the-wall, sources[0].locus (new span stops one line short)

Record words: "the sentence before (in private talk he often told us that even good Christians should not die without repentance), English lines 4921-4924, Latin lines 4882-4886".

The Latin sentence ends on line 4887: line 4886 "dotes absque digna et competenti poenitentia exire de corpore", line 4887 "non debere. Quod et ipse fecit". The verb "non debere" is outside the stated span. The main locus (Latin 4887-4899) covers line 4887, so nothing is lost, and the gloss is true to the words. Fix: "Latin lines 4882-4887".

## Checks on every new or changed sentence

- shepherd-wounded-in-the-flock, modern_lens_note: "The shepherd is wounded most when his flock is wounded" stands on anf05 line 43727, "the shepherd that is chiefly wounded in the wound of his flock". "He says the enemy's darts struck his own limbs too" stands on lines 43731-43732, "My limbs are at the same time stricken with those darts of the raging enemy". New locus 43724-43733 is right. No new link or ranking.
- the-branch-cut-from-the-vine, modern_lens_note: "That is close to the Donatist view, which Augustine rejected." The rejection stands on npnf104 line 11896 (see finding 1 for the division). It no longer makes the sermon an argument with Donatists. The rest of the note is as round 1 passed it.
- the-mildest-condemnation-of-all, modern_lens_note: quoted span "greatly deceives both himself and others" matches npnf105 line 2558.
- the-psalms-hung-upon-the-wall, modern_lens_note: "often told his friends that even good Christians should repent before death" stands on Weiskotten lines 4921-4924, "in private conversations frequently told us that even after baptism had been received exemplary Christians and priests ought not depart from this life without fitting and appropriate repentance"; Latin line 4884, "dicere nobis inter familiaria colloquia consueverat". "Friends" is a fair gloss of "inter familiaria colloquia ... nobis".
- the-trees-and-the-trembling-executioner, not_for[2]: "a claim that the Acta tells of the trees, Zacchaeus or the strengthened hand" is true (Knopf lines 4917-4927: "in agrum Sexti", no trees, no Zacchaeus, no hand made strong) and no longer denies the shared covered eyes (lines 4924-4926).
- thousands-of-certificates-daily, modern_lens_note and two new loci: see F1. Ep. LI section 14 starts at anf05 line 33691 (">14. Since, then, there is much") and runs past line 33707; De Lapsis 27 starts at line 44357 ("27. Nor let those persons"). Both divisions right.
- who-should-despair-of-the-forgiveness-of-his-sins, claim_guards[0] and new locus: "at Pentecost, after the Holy Spirit came" stands on npnf106 line 13577 and npnf108 line 26751, "on whom when gathered into one place the Holy Spirit descended on the day of Pentecost". Psalm 133 opens at npnf108 line 26724; section 2 (">2. For") runs before line 26751 and no section 3 starts before it. Division right. use_note.means did not carry Pentecost and rightly stays as it was.
- All four new `source_id` values exist under records/lpc/source/.
- No modern editor or scholar is voiced in any changed emic field.

## Whole-record reads

Each of the seven records this round touched was read whole after the fixes. Each is self-consistent. Each changed record's front matter parses as YAML. `use_note.status` moved from reviewed to provisional in shepherd-wounded-in-the-flock, the-branch-cut-from-the-vine, the-psalms-hung-upon-the-wall and the-trees-and-the-trembling-executioner, as the fixer's notes say. The free-text body after the closing `---` was removed in those four records; each notes file keeps the removed body verbatim. This matches the 13 changed records round 1 saw (body empty in each) and is not a finding. The thousands-of-certificates-daily modern_lens_note keeps one long unwrapped line; it still parses.

## Verbatim fields

A script compared `text`, `speaker_or_author` and `license` in all 52 records at `81991cc6` and at `ff184f9a` against `6e31db8d`: no difference in any record. No verbatim quote field changed in this round. The `years` line is the same in all 52 records at all three states, so no date was removed and none needed restoring.

## What was searched

- `git diff 81991cc6 6e31db8d` and `git diff ff184f9a 6e31db8d` for all 52 records; `git diff --name-only 81991cc6 6e31db8d -- records/lpc` (seven of this set touched: shut-up-in-two-cells and the other six changed records with no round 1 finding were not touched).
- The "Round 1 review fixes" section of the notes file for the eight records with findings, in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/lpc/.
- Passages opened: anf05 lines 43724-43733, 44356-44365, 33600-33707 (section breaks), 33696-33707; npnf104 lines 11860-11917 (chapter breaks 17, 18, 19); npnf108 lines 26690-26751 (Psalm 133 sections); Weiskotten lines 4880-4887, 4919-4926.
- Existence of records/lpc/source/ files for lpc.source.augustine-on-baptism-against-the-donatists, lpc.source.augustine-expositions-on-the-psalms, lpc.source.cyprian-epistles, lpc.source.cyprian-de-lapsis.
- Not rechecked: passages round 1 already confirmed for sentences this round did not touch; the readability scores the fixer reports.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix or in closer words (commit e6c9df51); each record's notes file has a section "Round 2 recheck fixes". Parts 2 and 9 held one blocking finding each, so the round 2 fixes across all nine parts went to one round 3 recheck, the last the three-round cap allows: `lpc_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
