# witt.term.marriage

Sentences read: 17 | supported+fair: 12 | stretch: 3 | unsupported: 0 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 5 | held: 0

## Changes
1. `plain_meaning`. OLD: "Our own pastors are married. Priests were once killed simply for marrying." NEW: "Our own priests have married wives. In our own day priests have been put to death for no other cause than marriage." Classes: stretch (universal "our pastors are married") and contradicted in time ("once", where the confession speaks of its own day). Passages: Augsburg Confession XXIII, cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 713-715: "our priests were desirous to avoid these open scandals, they married wives"; lines 764-766: "But now men, and that, priests, are cruelly put to death, contrary to the intent of the Canons, for no other cause than marriage."
2. `use_note.means`. OLD: "with pastors married and priests once put to death for marrying". NEW: "with our priests marrying wives and priests in our own day put to death for marrying". Same classes and passages.
3. `senses.informational`. OLD: "Our own founder's marriage reaches us as patience:" NEW: "Our own founder names his wife among the patiences of his life:". Class: stretch (one table remark made the sum of his marriage) and record-talk ("reaches us"). Passage: Table Talk, "That Patience is necessary in every Particular", cic/texts/luther_table-talk_bell1886.txt, lines 3011-3015: "I must have patience with my servants: I must have patience with Kate my wife; to conclude, the patiences are so many, that my whole life is nothing but patience."
4. `senses.personal`. OLD: "The noblest estate of all, before which even the clerical and civil estates bow -- and the household in which our whole formation is meant to happen." NEW: "It is the noblest estate of all. Even the clerical and civil estates bow before it. And it is the household where our catechism is meant to be taught." Class: stretch ("our whole formation"). Passages: Large Catechism, Sixth Commandment, luther_large-catechism_bente-dau1921.txt, lines 1712-1717 ("both ecclesiastical and civil estates must humble themselves"); Short Preface lines 239-242 (the father to examine "his children and servants at least once a week"); Small Catechism headings "The Simple Way a Father Should Present Them to His Household" (luther_small-catechism_smith1994.txt, line 51 and after). Also brings the field under the readability ceiling.
5. Exact locus added for the Augsburg Confession; `use_note.status` reviewed to provisional.

## Checked and left as it is
- Large Catechism quotations, lines 1693-1696 and 1712-1717. Match.
- Augsburg Confession quotations, lines 713-714, 751, 754-756, 764-766. Match.
- Table Talk quotation, lines 3014-3015. Matches.
- "God ordained it at creation, before any monk's vow existed": Large Catechism lines 1692-1693 ("He has instituted it before all others"). Fair synthesis.
- `senses.evidential`, `confidence.divergence_note`, `use_note.not_for` ("a woman's own voice on marriage, which we do not hold"): a limit. Searched luther_table-talk_bell1886.txt, luther_letters-of-martin-luther_currie1908.txt and luther_hymns_bacon-allen.txt for "my wife", "Kate", "Katherine", "she said", "wife said": Katherine speaks once at table, on prayer (Table Talk lines 3146-3148), and letters are written to her, not by her. The limit holds for marriage.
- `senses.translational`, `false_friend`, `quick_meaning`: supported or fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 §5 entry 8.3 (marriage / matrimony, Tier 1, confirmed at Doc_03's own estimate). Register emic. Doc_06 tags: [SC][DR][RT]. Author Gravity: none -- both voices, catechesis, exhortation, conversation, confession. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```

## Not settled
- Not settled: dates. `use_note.years` 1519 to 1546 left as is.
- `senses.evidential` keeps the word "Attested"; the content is true and the gates pass.


## Round 1 review fixes

Review: witt_full_read_review_round1_part7_2026-12-20.md. No dates removed; none to restore. Body already empty.

- Finding 1 (blocking), `senses.evidential`. Old: "Attested at every register we use -- catechesis, exhortation, table, confession; documented only from the father's side, no woman's own voice on this term is in our library." New: "We speak of it in our catechisms, our exhortations, at table, and in our confession. We speak of it only from the husband's side. We give no woman's own words on marriage." Applied as worded. Limit tested: Table Talk women's words (cic/texts/luther_table-talk_bell1886.txt, lines 2831-2841 matron on faith; 3142-3150 Katharina on prayer) and Katharina's saying in Currie, lines 26716-26717 ("This book tells all about me", of the little catechism); none is on marriage.
