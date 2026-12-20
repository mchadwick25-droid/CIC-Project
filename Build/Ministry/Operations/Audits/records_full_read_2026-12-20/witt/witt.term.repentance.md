# witt.term.repentance

Sentences read: 24 | supported+fair: 18 | stretch: 2 | unsupported: 2 | contradicted: 2 | false limit: 0 | rests on unvendored/editor: 0 | changed: 6 | held: 0

## Changes
1. senses.informational. OLD: "The first thing we said in public was a sentence about this word:". NEW: "The first of our founder's Ninety-Five Theses was a sentence about this word:". Class: unsupported specific (nothing vendored makes the first thesis the community's first public word). Passage: cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, lines 1154-1156, Thesis 1.
2. senses.informational. OLD: "-- and the second was that this could not mean 'the sacramental penance, confession and satisfaction, administered by the priests.'" NEW: "-- and the second said this word cannot mean 'sacramental penance,' that is, confession and satisfaction administered by the priests." Class: contradicted (the quoted span did not match the text). Passage: cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, lines 1158-1160, Thesis 2: "This word cannot be understood to mean sacramental penance, i. e., confession and satisfaction, which is administered by the priests."
3. senses.informational. OLD: "We used to speak of penance as having three parts, contrition, confession and satisfaction; we re-founded each one." NEW: "The old teachers made three parts of penance, contrition, confession and satisfaction; we re-founded each one." Class: contradicted (who speaks: the text gives the three parts as the Romanists' scheme). Passage: cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 8952-8956, Babylonian Captivity: "Three parts have they made of penance,--contrition, confession, and satisfaction"; re-founding, lines 8958-9163 (satisfaction is "the renewal of a man's life", lines 9161-9162).
4. senses.informational. OLD: "In the household it is daily and bodily --". NEW: "In the household it is daily --". Class: stretch ("bodily" is not in the passage). Passage: cic/texts/luther_small-catechism_smith1994.txt, lines 404-406.
5. senses.personal. OLD: "the same two-part shape, terror then comfort, that our whole doctrine runs on." NEW: "the same two-part shape, terror then comfort." Class: stretch (universal claim about the whole doctrine). The two-part shape: cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 343-347, Article XII.
6. false_friend. OLD: "our own translators had to argue for 'repent' against 'do penance'". NEW: "our founder had to argue that the Latin words name an action rather than a change of heart". Class: unsupported specific (the "Do penance" remark is the modern editor's footnote, cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, lines 1521-1523; no translator's argument is vendored). The founder's own argument: cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, lines 1674-1681, the explanatory letter to Staupitz: "they had derived their idea from the Latin words poenitentiam agere, which indicate an action, rather than a change of heart, and are in no way an equivalent for the Greek metanoia."
7. sources: Theses locus and Babylonian Captivity locus given lines. use_note.status: reviewed to provisional.

## Checked and left as it is
- Thesis 1 quotation: cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, lines 1154-1156. Supported (the vendored footnote marker after "agite" aside).
- "By 1530 we held to two parts only: 'one is contrition, that is, terrors smiting the conscience through the knowledge of sin; the other is faith, which is born of the Gospel, or of absolution.'": cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 343-346 ("consists properly of these two parts"). Fair synthesis.
- "before the writings of Luther appeared, the doctrine of repentance was very much confused": cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 4936-4937; the evidential "names the founder by name as the one who cleared the word's confusion" stands on the same lines with 4928-4932 ("very much light has been added"). Fair synthesis.
- Small Catechism baptism quotation: cic/texts/luther_small-catechism_smith1994.txt, lines 404-406. Supported.
- plain_meaning, quick_meaning, use_note.means, translational: fair synthesis of Thesis 1-2 and AC XII.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 §5 entry 1.2 (repentance / penance, Tier 1, confirmed at Doc_03's own estimate). Register emic. Doc_06 tags: [SC][DR][TC][RT]. Author Gravity: none -- both voices, every register from the first Thesis to the Apology. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```

## Not settled
- Dates: senses.informational "By 1530" rests on the editor's dating of the Augsburg Confession; left.
- senses.evidential "every register we use" was left as fair (Theses, catechism, confession all carry the word); flagged in case the lead reads it as a universal.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/witt_full_read_review_round1_part8_2026-12-20.md. Base 538bd05a, reviewed 7cca0c00.

- Finding 2 (blocking, false_friend). Confirmed: cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, lines 1674-1681: "they had derived their idea from the Latin words _poenitentiam agere_, which indicate an action, rather than a change of heart, and are in no way an equivalent for the Greek _metanoia_." Old: "... our founder had to argue that the Latin words name an action rather than a change of heart". New: "... our founder had to argue that the Latin words point to an outward act, and so do not match the Greek word, which means a change of heart". Applied as worded. Sources locus for the Staupitz letter brought in line: "'poenitentiam agere' points to an action and does not match the Greek word for a change of heart (same file, lines 1674-1681)".
- Finding 8 (informational). Confirmed: cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 8942-8956 ("this Babylon of ours"; "Three parts have they made of penance"). Old: "The old teachers made three parts of penance". New: "The teachers under the pope made three parts of penance". Applied as worded.
- Finding 1 (evidential) with the ruling that "every register we use" is fair. The brief for this round treats `senses.evidential` as read by the answering model (engine/m3/v7_read.py), so build talk there is fixed. Old: "Attested in every register we use, from the founding Theses through the household catechism to the confession signed before the Emperor; the Apology names the founder by name as the one who cleared the word's confusion." New: "We use the word in every way we speak. It stands in the founding Theses, in the household catechism, and in the confession signed before the Emperor. The Apology names our founder as the one who cleared the word's confusion." Reviewer's opening; rest split for readability (old FK 18.1; new FK 7.9, FRE 62.2). Passages as the ruling lists, and Apology "before the writings of Luther appeared, the doctrine of repentance was very much confused" (sources locus).
