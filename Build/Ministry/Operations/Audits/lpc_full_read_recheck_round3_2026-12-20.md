# lpc full-read fix pass: independent recheck, round 3 (final targeted recheck)

Reviewer: independent Opus review, round 3 (final targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-lpc`, HEAD `e6c9df51`. Round 2 saw `6e31db8d`. Range checked: `git diff 6e31db8d e6c9df51 -- records/lpc` (16 record files). Read-only. The only file written is this one.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking). All 17 round 2 findings are fixed, both blocking ones included. Each fix is in the field the round 2 reviewer named, and each outcome is true to the passage cited.

## Table of round 2 findings

| Part | Id | Record | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | F1 (non-blocking) | lpc.force.confessors-claim-to-grant-peace, description | yes, as worded | anf05 lines 30223-30227 |
| 1 | F2 (non-blocking) | lpc.force.congregational-acclamation-overriding-preference, description | yes, as worded | anf05 lines 27705-27706 |
| 1 | F3 (non-blocking) | lpc.force.manichaeism-and-pelagian-anthropology, description | yes, as worded | Possidius lines 3003-3005 |
| 2 | F1 (BLOCKING) | lpc.force.standing-legal-condition-unlicensed-religion, description p5 | yes, as worded | Optatus line 1061; Possidius lines 1806-1818 |
| 2 | F2 (non-blocking) | lpc.force.recurring-contest-failed-member, description p4 | yes, as worded | record's own p4 |
| 2 | F3 (non-blocking) | lpc.force.transmission-asymmetric-span-133-year-silence, sources (On Baptism) | yes, as worded | npnf104 lines 11354, 11369-11374 |
| 3 | none | n/a | n/a | n/a |
| 4 | F1 (non-blocking) | lpc.term.heresy, senses.informational | yes, as worded | npnf101 lines 26253, 26275-26280, 26288-26289; npnf104 line 19664 |
| 4 | F2 (non-blocking) | lpc.term.heresy, sources locus | yes | npnf101 lines 26288-26289 |
| 5 | F1 (non-blocking) | lpc.term.reconciliation-penitential-discipline, sources[0].locus | yes | anf05 lines 29958, 29963, 29987, 29992, 30012, 30022-30025 |
| 5 | F2 (non-blocking) | lpc.term.the-lapsed, senses.informational | yes, as worded (see finding 2) | anf05 lines 35065-35073 |
| 6 | F1 (non-blocking) | lpc.limit.womens-own-voice, statement | yes, as worded | npnf105 lines 14379, 15774 |
| 6 | F2 (non-blocking) | lpc.limit.rural-punic-berber-life, why_sources_cannot_answer | yes | diff |
| 7 | F1 (non-blocking) | lpc.contested.compel-coercion-development, held_against[3] | yes, in other words (see below and finding 1) | npnf104 lines 555, 557, 565, 10701, 10741, 10750-10752 |
| 7 | F2 (non-blocking) | lpc.contested.de-unitate-recensions, sources (Chapman locus) | yes | von Soden lines 1858-1859, 7060-7062 |
| 8 | F1 (non-blocking) | lpc.quote.a-hundred-thousand-sesterces, sources[0].locus | yes | anf05 lines 36009-36012 |
| 9 | F1 (BLOCKING) | lpc.quote.the-branch-cut-from-the-vine, sources[1].locus | yes | npnf104 lines 11579, 11867, 11884, 11886, 11896 |
| 9 | F2 (non-blocking) | lpc.quote.the-psalms-hung-upon-the-wall, sources[0].locus | yes | Possidius lines 4884-4887 |

## Checks on each fix (no finding unless marked)

- **confessors, description p4.** Now: "If a lapsed person lay dying, held a martyr's certificate, had confessed, and had received the laying on of hands for repentance, Cyprian let him be received in peace." anf05 lines 30223-30227: "if any who had received a certificate from the martyrs were departing from this life, having made confession, and received the imposition of hands on them for repentance, they should be remitted to the Lord with the peace promised them by the martyrs." The pronoun slip is gone. The paragraph reads straight through to "The rest he put off".
- **congregational, description p1.** Now: "Pontius says the liberal arts may have shaped his mind before he became a Christian. Roughly two or three years after his conversion, while he was still a beginner in the faith, the people of Carthage chose him". anf05 lines 27705-27706: "He may have had pursuits previously, and liberal arts may have imbued his mind while engaged therein". The hedge "may have" is kept, and the restored span is anchored to the conversion again. "Still a beginner in the faith" agrees with anf05 lines 27820-27821 ("while still a neophyte ... still in the early days of his faith"). No new link.
- **manichaeism, description p1.** Now: "The controversy over it ran through the 410s and 420s. Possidius says Augustine labored against it for almost ten years. It fills a corpus of thirteen works." Possidius lines 3002-3005: "Against the Pelagians also ... against these he labored for almost ten years, writing and publishing many books". The ten years is now Possidius's figure, so the two spans no longer read as a clash. The split sentence leaves "It fills a corpus" with "it" still meaning the Pelagian teaching, as it did before this round ("and it fills a corpus"). Nothing new is claimed; noted only.
- **standing-legal, description p5 (round 2 blocking).** Now: "Even after the faith was established, Augustine wept when the people of Hippo seized him to be ordained a presbyter. The move from illegal to established had already ended this condition." "Later" is gone. The paragraph now gives one order of events, and it agrees with paragraph 4 ("In the second phase, the condition was removed"). Optatus line 1061 puts a time "under a Christian Emperor" when "Pagans were not allowed their sacrilegious rites", before the Edict of Julian (line 1063), well before Augustine's ordination. Possidius lines 1809-1818: "laid hands on him ... brought him to the bishop to be ordained ... while he wept freely". Fixed.
- **recurring-contest, description p4.** Now: "Beyond penance and this charge, we find a family resemblance to two other concerns". The traditor charge is now plainly part of the return, and the resemblance is what lies beyond it. Reads consistently with the next sentences.
- **transmission, On Baptism locus.** Added "ch. 6 sec. 9, the charge against those who delivered up the sacred books, lines 11369-11372". Chapter 6 opens at line 11354 (Book II); line 11369 begins "9. Or is it perhaps that schismatics ... but that it is brought by those who deliver up the sacred books?"; line 11372 "if you had then brought true evidence against those whom you were accusing". Right division and right lines.
- **heresy, senses.informational.** Now: "The other side has its own bishop in Hippo. It has its own bishops and councils in other towns too." npnf101 line 26253 ("in Hippo itself it is already affirmed that Proculeianus"), lines 26278-26280 ("my special charge does not extend beyond the Church of Hippo ... as it affects Proculeianus and myself"), lines 26275-26277 (Constantina, "Milevis, because there, as they say, they are soon to hold a council"), npnf104 line 19664 ("their bishops at Carthage"). No rival council in Hippo is now implied. "The other side" still follows "two congregations stand divided", so it is not dangling.
- **heresy, locus range.** "lines 26287-26289". Line 26288 "who calls himself a bishop", line 26289 "of so many years’ standing". Matches.
- **reconciliation, locus.** "Epistle XI 1 and 3". Section 1 opens at line 29963, section 2 at line 29992, section 3 at line 30012. Line 29987 ("wishes of each one shall be looked into in your presence, and with your") is in section 1; lines 30022-30025 ("with many of my co-bishops ... in the presence of the confessors") are in section 3. Right.
- **the-lapsed, senses.informational.** Now: "When men come back from the schism, our brethren rejoice at the less guilty. They murmur when the violent come back, or those stained by sacrifices who are proud as well. Our bishop can scarcely persuade them to receive such men." anf05 line 35065 "perverse men return from schism"; line 35068 "rejoice and are glad when those who are endurable and less guilty return"; lines 35070-35072 "the incorrigible and violent, and those who are contaminated either by adulteries or by sacrifices, and who, in addition to this, are proud besides"; line 35073 "Scarcely do I persuade the people". True to the passage. "Proud as well" now matches "proud besides". See finding 2 on "the schism".
- **womens-own-voice, statement.** Now: "That holds in our early years and our later ones. It is not because one half of our writings is thinner than the other. [Quartillosia sentences] ... That is one voice, kept inside a text men wrote, and not a body of women's writing. Augustine also read an account of the martyr Perpetua's dreams. He says it may be her own, or may be another's." The "not because" sentence again sits next to the sentence it explains, and "It" reads as the absence just stated. The Perpetua sentences now come after the Quartillosia voice, so "also" fits and they no longer sit straight after "we have no text a woman wrote herself". npnf105 line 14379: "nor does the saint herself, or whoever it was that wrote the account"; line 15774: "St. Perpetua, for instance, seemed to herself in dreams to be wrestling with an Egyptian". "It may be her own, or may be another's" is a fair gloss. Whether the account falls inside "our years from 246 to 430" stays with the lead, as round 2 said; it is not a finding.
- **rural, why_sources_cannot_answer.** Comma restored after "(Fussala, forty miles from Hippo, and the search for a bishop who knew Punic)". The list reads as three items.
- **compel, held_against[3] (deliberate change from the reviewer's wording).** Now: "A nineteenth-century translator read this warrant as an ancestor of later persecution. The translator's preface in the 1887 English edition of his anti-Donatist writings says his principles of coercion found their natural development in the intolerance of the Papacy and the horrors of the Inquisition." Checked:
  - npnf104 line 555: "The Writings Against the Donatists. These were well translated by the Rev. J. R. King, of Oxford". Line 557: "The literary introduction of Dr. Hartranft, in connection with the translator’s historical preface". The "Preface." div opens at line 10701, straight after Hartranft's introduction, which ends "the reviser desires to commend the fidelity and lucidity of the translation made by the Rev. J. R. King". The Preface is signed at lines 10750-10752: "J. R. King ... Oxford, March, 1870." So the preface is the translator's, and the translator is of the nineteenth century. Both claims stand.
  - Line 10741: "he enunciates principles of coercion which, though in him they were subdued ... yet found their natural development in the despotic intolerance of the Papacy, and the horrors of the Inquisition." The record's second sentence is a fair shortening ("despotic" and the concession dropped, nothing added).
  - "1887 English edition": the volume's Editor's Preface is dated at line 565, "New York, June, 1887." The record says the preface is "in" that edition, which is true. King wrote it in 1870 (line 10752) for the Edinburgh edition (line 10049, "Edinburgh. T. & T. Clark. 1872"). The record does not say when it was written, so nothing is false.
  - "read this warrant as an ancestor of later persecution" is fair synthesis of "natural development in ... the Inquisition".
  - The fixer's wording is more exact than round 2's suggested "Nineteenth-century English scholars", which would have made one man into a group. See finding 1 on the locus.
- **de-unitate, Chapman locus.** Now "De Unitate 4". No "4-5" is left in the record. Von Soden lines 1858-1859 ("den Text des 4. Kapitels so, daß er eine Spitze gegen Novatian erhielt") and 7060-7062 ("im 4. Kapitel ... wie Chapman ausführlich gezeigt hat") support chapter 4.
- **sesterces, locus.** Now "Cyprian's reply to these bishops about the captivity, Ep. LIX section 1, lines 36009-36012". Line 36009 "1. Cyprian to Januarius, Maximus, Proculus,"; line 36011 "I have read your letter which you wrote to me". Right.
- **branch-cut, locus (round 2 blocking).** Now "Book III, chapter 18, section 23". The Book III div opens at line 11579 ("Book III."). Chapter 17 opens at line 11867, chapter 18 at line 11884, and line 11886 reads "Chapter 18—23." No later chapter div opens before line 11896, which holds "those also who are more openly without the Church, if they have received the same sacraments, are not freed from their sins on coming, after correction, to the unity of the Church, by a repetition of baptism". Fixed. The notes file was corrected too (notes line 24).
- **psalms, locus.** "Latin lines 4882-4887". Line 4887 begins "non debere. Quod et ipse fecit". The sentence now ends inside the span.

## Findings

### 1. NON-BLOCKING. lpc.contested.compel-coercion-development, sources (lpc.source.augustine-answer-to-petilian entry), locus

Record words (record lines 49-51): "the 1887 English edition's Preface to the anti-Donatist writings, on his principles of coercion finding their natural development in the intolerance of the Papacy and the horrors of the Inquisition (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 10741)".

Source: npnf104 line 557, "the translator’s historical preface"; lines 10750-10752, "J. R. King ... Oxford, March, 1870."

Why: the spoken held_against sentence now names the writer as "A nineteenth-century translator" and the text as "The translator's preface". That is true, but the locus cites only line 10741, which does not say who wrote the preface. The lines that carry the new attribution are not cited. Nothing spoken is wrong.

Minimal fix: in the locus, change "the 1887 English edition's Preface to the anti-Donatist writings" to "the translator's Preface to the anti-Donatist writings in the 1887 English edition (signed J. R. King, Oxford, 1870, lines 10750-10752; called 'the translator’s historical preface' at line 557)".

### 2. NON-BLOCKING. lpc.term.the-lapsed, senses.informational

Record words (record line 96): "When men come back from the schism, our brethren rejoice at the less guilty."

Source: anf05 line 35065, "when those evil and perverse men return from schism"; the schism is named only in section 16, line 35082, "those who have now sailed to you with Felicissimus".

Why: the fix is true to the passage. But "the schism" takes a definite article, and nothing earlier in this field names a schism. A listener cannot tell which one is meant, and may take it for the confessors' rival peace mentioned just before. The passage itself says "from schism" with no article. Nothing is false.

Minimal fix: "When men come back from schism, our brethren rejoice at the less guilty." (or "from Felicissimus's schism").

## What was searched

- The Findings section of all nine round 2 files (part 3 has none), and each file's verdict line.
- `git diff --name-only` and `git diff --word-diff=plain 6e31db8d e6c9df51 -- records/lpc` for all 16 records. `git status` clean.
- Working-tree text around each change: standing-legal description (all five paragraphs), womens-own-voice statement and sources, the-lapsed senses.informational, heresy senses.informational and sources, congregational description, manichaeism description and manifestations, confessors description, recurring-contest description p3-p4, transmission sources and description, compel sources and held_against, de-unitate sources (grep for "4-5" and "Chapman").
- Passages opened: npnf104 lines 548-565, 10049, 10695-10752, 11354, 11369-11374, 11579, 11867, 11884-11897, 19660-19666; npnf101 lines 26248-26292; npnf105 lines 14376-14381, 15772-15776; anf05 lines 27700-27712, 27820-27821, 29958-29992, 30012, 30021-30026, 30221-30228, 36005-36013, 35058-35084; Possidius lines 1806-1820, 3000-3006, 4882-4888; Optatus lines 1055-1063; von Soden lines 1857-1860, 7059-7063.
- Greps: "1887", "1872", "Edinburgh", "J. R. King", "translator’s historical preface", "natural development" in npnf104; "novice", "neophyte" in anf05; Ep. LIV phrases in anf05; Letter XXXIV phrases in npnf101; the fixer's notes files for the branch-cut and heresy changes.
- Not checked again: sentences this round did not touch, and items earlier rounds put to the project lead.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Verdict: pass, no blocking finding. This was the third and last round. The two non-blocking findings change no claim and were applied directly with no further review: "from the schism" became "from schism" in lpc.term.the-lapsed, and the locus for the 1887 preface in lpc.contested.compel-coercion-development now also names line 557 and lines 10750-10752. The records of the lpc full read stand at Cleared review. Nothing here is Frozen; that is the project lead's to assign.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
