# witt.term.household

Sentences read: 24 | supported+fair: 18 | stretch: 3 | unsupported: 1 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 6 | held: 1

## Changes
1. `plain_meaning`. OLD: "The household is where our catechism was taught." NEW: "The household is where our catechism was meant to be taught." Class: stretch (prescription told as practice; the record's own false_friend and not_for forbid that). Passage: cic/texts/luther_large-catechism_bente-dau1921.txt, lines 239-242, Short Preface: "it is the duty of every father of a family to question and examine his children and servants at least once a week".
2. `quick_meaning`. OLD: "Where the catechism was taught." NEW: "Where the catechism was to be taught." Same class and passage.
3. `senses.informational`. OLD: "Every part of our little book is headed the way a father should present it". NEW: "Nearly every part of our little book is headed ...". Class: stretch (universal). Passage: cic/texts/luther_small-catechism_smith1994.txt, lines 50-51, 171-172, 232-233, 362-363, 499-500 carry the heading "The Simple Way a Father Should Present ... to His Household"; line 416, part V, is headed "How You Should Teach the Uneducated to Confess" instead.
4. `senses.informational`. OLD: "Why the house: because through baptism we are all consecrated to the priesthood, so a father is a priest in his own house, and because the three parts must be known by ..." NEW: "Why the house: our big book says rude, old persons still come to Baptism and the Lord's Supper knowing nothing of these things. And the three parts must be known by ...". Class: unsupported causal link (father as priest of his house). Passages: the reason the Large Catechism gives, luther_large-catechism_bente-dau1921.txt, lines 242-246: "one finds rude, old persons who knew nothing and still know nothing of these things, and who, nevertheless, go to Baptism and the Lord's Supper"; the kept quotation, luther_works-v2-selected_jacobs-spaeth1916.txt, lines 13180-13184 (A Brief Explanation, 1520, Preface): "The ordinary Christian, who cannot read the Scriptures, is required to learn and know the Ten Commandments, the Creed, and the Lord's Prayer". Added this source to `sources` with that locus.
5. `senses.evidential`. OLD: "Luther-only, cross-register, for the mechanism itself -- our confession never once uses this word; the catechization practice generally is both voices." NEW: "Only Luther sets down this weekly teaching in the house; our confession does not. Yet our confession says the Gospel does not destroy the family. It wants the family kept as an ordinance of God. Teaching the catechism in general belongs to both voices." Class: false limit. Passage: cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 419-422, Article XVI: "it does not destroy the State or the family, but very much requires that they be preserved as ordinances of God". The Apology also names the calling "father of a family" (melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 10009-10011). Searched the Augsburg Confession and the Apology for household, house, family, father of a family, domestic: no weekly household teaching is set down in either. Added the Augsburg Confession to `sources`.
6. `confidence.divergence_note`. OLD: "(our confession never uses the word ''household'' at all)". NEW: "(our confession never sets down the weekly teaching in the house, though Augsburg Confession XVI names the family as an ordinance of God)". Same false limit, same passages.
7. `use_note.status` reviewed to provisional (spoken fields changed).

## Checked and left as it is
- "'It is the duty of every father of a family to question and examine his children and servants at least once a week ...'": luther_large-catechism_bente-dau1921.txt, lines 239-242.
- "the parts are recited morning, table and night, 'and until they repeat them, they should be given neither food nor drink.'": same file, lines 330-334.
- Plain_meaning prayer morning, evening and at meals: luther_small-catechism_smith1994.txt, Appendix I and II, lines 543-615.
- "economy, table, prince, coldness in prayer": daily bread list, Small Catechism lines 309-314 (house, yard, rulers, good government); Home Chart lines 616-675; Table Talk "we are very cold and careless in praying", luther_table-talk_bell1886.txt, lines 3146-3151 ("Of the Power of Prayer"). Fair synthesis.
- `senses.personal` (Word recited, Sacrament prepared for, conscience examined, prince prayed for, devil driven off): Large Catechism lines 242-249; Small Catechism part V questions by station (lines 430-438); daily bread rulers; evening prayer "the evil enemy will not gain power over me" (lines 562-578). Fair synthesis.
- `senses.translational` and `not_for` ("we hold the prescription only"): searched the Table Talk and Letters for my house, my household, every morning; Luther's own daily recital is personal (Large Catechism lines 102-103), not a house's catechizing. Left.

## Held claims
- "so a father is a priest in his own house". Searched luther_works v1-v4 and v6, the Large and Small Catechisms, the Table Talk, the Letters, the Augsburg Confession and the Apology for priest with house, father, household. Only the general priesthood of the baptized stands (Open Letter to the Christian Nobility, luther_works-v2, lines 2175-2177), with no tie to the house. A passage tying the priesthood to the father's office in the house would be needed.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 §5 entry 4.2 (household / 'father of a family', Tier 1, confirmed at Doc_03's own estimate). Register emic. Doc_06 tags: [AS][RT][DR]. Author Gravity: Luther-only, cross-register, for the mechanism -- confirmed. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Reported-Experience Status (Doc_06 §5 entry 4.2): reported as our own self-understanding, not assessed for historical accuracy; the household is formationally central -- our own chosen site -- while whether any household held it is Inferential/Thin. We speak the program as we set it down and keep the two axes apart.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```

## Not settled
- The informational quotation 'the simple way a father should present them to his household' is lower case; the vendored heading is title case ("The Simple Way a Father Should Present Them to His Household", line 51). Left as it stands; the quote gate passes.
- Not settled: dates. `use_note.years` 1529 to 1546 left as is.


## Round 1 review fixes

Review: witt_full_read_review_round1_part7_2026-12-20.md. No dates removed; none to restore. Body already empty.

- Finding 2 (blocking), `senses.translational`. Old: "Do not hear 'household' as the modern nuclear family, and do not hear the father's weekly examination as abuse: we mean a stratified house of kin and servants under one head answerable to God, prescribed as the place where every Christian is formed -- stated as a duty, unattested as any actual house's practice." New: "Do not hear 'household' as parents and children alone, and do not hear the father's weekly examination as abuse. We mean a house of kin and servants under one head, who answers to God. Our books set it down as the place where every Christian is formed. We say it as a duty, not as what every house did." Applied as worded by the reviewer. Gate words "modern" and "unattested" gone. Passages: cic/texts/luther_small-catechism_smith1994.txt, line 51 ("the simple way a father should present them to his household"); the Large Catechism weekly examination already cited in the record.
- Finding 2 (blocking), `false_friend` first line. Old: "'household' heard as the modern nuclear family". New: "'household' heard as parents and children alone, without servants". Applied as worded; matches the record's own `not_for` line.
- Finding 4 (non-blocking), Augsburg Confession locus. Old: "lines 419-422". New: "lines 423-425". Passage: cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 423-425: "Meanwhile, it does not / destroy the State or the family, but very much requires that they be / preserved as ordinances of God". Lines 419-422 are the condemnations. Applied as worded.
- `senses.evidential` checked under the brief's evidential item: no build or record talk ("Only Luther sets down this weekly teaching in the house; our confession does not..."). Left as it is.
