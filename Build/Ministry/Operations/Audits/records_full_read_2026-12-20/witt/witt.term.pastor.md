# witt.term.pastor

Sentences read: 19 | supported+fair: 16 | stretch: 3 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 3 | held: 0

## Changes
1. senses.informational. OLD: "Our Large Catechism is addressed 'to all pastors and preachers, that they should daily exercise themselves in the catechism,' and rebukes them:". NEW: "Our Large Catechism opens with a plea to all Christians, and most of all to pastors and preachers, to work daily in the catechism. It rebukes them:". Class: stretch (narrowed the address to pastors alone) with a quoted span that does not match the vendored title's wording. Passage: cic/texts/luther_large-catechism_bente-dau1921.txt, lines 42-46, Preface title: "Exhortation of Dr. Martin Luther to All Christians, but Especially to All Pastors and Preachers, that They Should Daily Exercise Themselves in the Catechism".
2. senses.informational. OLD: "They are owed honor and a living -- 'what hearers owe their pastors' -- and they starve where nobles let parishes decay." NEW: "They are owed honor and a living, as our household chart teaches under what hearers owe their pastors. They starve where nobles let parishes decay." Class: wording fix only (the quoted heading did not match the vendored capitals "What Hearers owe their Pastors"; the claim stays). Passages: cic/texts/luther_small-catechism_smith1994.txt, lines 615-630, Appendix III, The Home Chart; cic/texts/luther_large-catechism_bente-dau1921.txt, lines 1414-1422, Fourth Commandment: "to esteem them worthy of double honor who minister to their souls, that they deal well with them and provide for them"; cic/texts/luther_large-catechism_bente-dau1921.txt, lines 93-97: some of the nobility "content to let the parishes decay ... and pastors and preachers to suffer distress and hunger".
3. senses.personal. OLD: "This is the one office we rebuke, in print, in our own most-used household book -- never merely praised." NEW: "This is an office we rebuke in print, in our own catechism, and do not merely praise." Class: stretch (exclusive "the one office" and ranking "most-used"). The Large Catechism also rebukes some of the nobility (lines 93-97) and unfaithful servants (line 1804, Seventh Commandment); nothing vendored ranks the book's use, and the household book is the Small Catechism, not the Large. The rebuke itself: cic/texts/luther_large-catechism_bente-dau1921.txt, lines 49-68.
4. sources[luther-large-catechism].locus: added the preface lines (42-68). use_note.status: reviewed to provisional (spoken fields changed).

## Checked and left as it is
- plain_meaning ("called", "usually married", owed honor and a living): calling, cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, line 384, Article XIV ("unless he be regularly called"); marriage, cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 708-715, Article XXIII: "our priests were desirous to avoid these open scandals, they married wives"; honor and living, cic/texts/luther_large-catechism_bente-dau1921.txt, lines 1414-1422. Fair synthesis.
- The rebuke quotations ("very negligent...", "shameful gluttons...swineherds and dog-tenders than care-takers of souls and pastors"): cic/texts/luther_large-catechism_bente-dau1921.txt, lines 49-68. Supported; ellipses skip only the vendored bracketed glosses.
- translational ("told daily to read a page", "rebuked by name", "often poor"): cic/texts/luther_large-catechism_bente-dau1921.txt, lines 69-73 ("morning, noon, and evening, read a page or two in the Catechism") and lines 93-97 (hunger). "By name" read as named by their office ("pastors and preachers"); left.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 §5 entry 6.5 (pastor / preacher, Tier 2, confirmed at Doc_03's own estimate). Register emic. Doc_06 tags: [SC][RT][DR]. Author Gravity: none. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```

## Not settled
- Dates: none voiced.
- The Small Catechism locus keeps the quoted heading 'what hearers owe their pastors' in lower case; locus only, not voiced.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/witt_full_read_review_round1_part8_2026-12-20.md. Base 538bd05a, reviewed 7cca0c00.

- Finding 1 (evidential). The brief for this round treats `senses.evidential` as read by the answering model (engine/m3/v7_read.py), so build talk there is fixed. Old: "Attested at the catechism's own address and rebuke, and the confession's account of clerical marriage." New: "We say it in the catechism's own plea and rebuke, and in the confession's account of why our priests married." Applied as worded. Passages: cic/texts/luther_large-catechism_bente-dau1921.txt, lines 42-68; cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 710-712: "our priests were desirous to avoid these open scandals, they married wives, and taught that it was lawful for them to contract matrimony."
- Finding 9 (translational "rebuked by name"). Confirmed: the preface rebukes "many pastors and preachers" (Large Catechism lines 49-52) and names none. Old: "... told daily to read a page and rebuked by name for not doing so." New: "... rebuked in print for not doing so." Applied as worded; the sentence was also split for readability (see next item).
- Cross-set item, part 18 ("usually married", frequency stretch). Confirmed: the confession says only that our priests married and taught it was lawful (lines 710-712); no passage says how many pastors were married. Fixed in every field:
  - plain_meaning. Old: "A pastor is called to the work and is usually married." New: "A pastor is called to the work and is free to marry, as our priests did."
  - quick_meaning. Old: "A called, married leader." New: "A called leader, free to marry."
  - use_note.means. Old: "Pastor meant a called and usually married office-holder ..." New: "Pastor meant a called office-holder, free to marry, ..."
  - false_friend. Old: "... rather than a called, married, often-underpaid office-holder we ourselves rebuke in print". New: "... rather than a called office-holder, free to marry and often underpaid, whom we ourselves rebuke in print".
  - senses.informational. Old: "They are married: 'our priests ...'" New: "Our priests took wives: 'our priests ...'"
  - senses.translational. Old: "we mean a called, married office-holder, often poor, told daily to read a page and rebuked by name for not doing so." New: "we mean a called office-holder, free to marry and often poor. He is told daily to read a page, and rebuked in print for not doing so." ("a page or two", Large Catechism line 73.)
- use_note.means still scores above the readability ceiling, as it did before this round; it must stay one sentence. regate passes.
