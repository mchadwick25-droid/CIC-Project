# witt.term.obedience

Sentences read: 16 | supported+fair: 16 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 0 | held: 0

## Changes
None. The record was read whole and found sound; nothing was edited, and its body was left in place.

## Checked and left as it is
- plain_meaning ("as though to God himself"), quick_meaning, use_note.means: cic/texts/luther_large-catechism_bente-dau1921.txt, lines 1050-1073, Fourth Commandment: honor is "a far higher thing to honor than to love one", parents to be regarded "as in God's stead, and remember that however lowly, poor, frail, and queer they may be". Fair synthesis.
- The one limit (never obey a command to sin): cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 425-428, Article XVI: "bound to obey their own magistrates and laws save only when commanded to sin; for then they ought to obey God rather than men." Supported; the quoted span matches.
- "extended to 'all that govern'": cic/texts/luther_large-catechism_bente-dau1921.txt, lines 1290-1302 (masters and rulers in the place of parents, "all called fathers"), and cic/texts/luther_table-talk_bell1886.txt, line 2422: "All that govern are called Fathers." Fair synthesis.
- senses.personal ("a majesty hidden"): cic/texts/luther_large-catechism_bente-dau1921.txt, line 1058, "deference as to a majesty there hidden". Supported.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No body text removed (record unchanged; its body was left in place).

## Not settled
- Quoted span "all that govern" in senses.informational: the vendored Table Talk reads "All that govern" (capital A). Not changed (record otherwise sound); listed for the quote checker.
- Dates: none voiced.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/witt_full_read_review_round1_part8_2026-12-20.md. Base 538bd05a, reviewed 7cca0c00.

- Finding 3 (blocking, false limit "one limit"). Confirmed. cic/texts/luther_works-v3-selected_various1930.txt, lines 13500-13510, Secular Authority (page heads "Secular Authority" at 13440 and 13557): "command me within the limits of your power on earth, and I will obey. But if you command me to believe, and to put away books, I will not obey; for in this case you are a tyrant and overreach yourself, and command where you have neither right nor power". Also cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 15022-15024, Eight Wittenberg Sermons: "what God has made free shall remain free, and you must not obey if some one forbids it". Changes:
  - plain_meaning. Old: "We owe obedience to parents and rulers as though to God himself. This obedience has one limit: we never obey when we are told to sin." New: "We owe obedience to parents and rulers as though to God himself. This obedience has limits. We never obey when we are told to sin, and no ruler may command what we believe." Applied as worded.
  - quick_meaning. Old: "We owe honor to parents and rulers. One limit: we never obey an order to sin." New: "We owe honor to parents and rulers. We never obey an order to sin." Applied as worded.
  - senses.personal. Old: "... and queer' -- limited at the one point where obeying them would be sin." New: "... and queer.' It is limited where obeying them would be sin, or where a ruler reaches past his power into faith." Reviewer's words, split into two sentences for readability (FK 8.2, FRE 69.2).
  - senses.translational. Old: "...: we mean honor of a majesty hidden in ordinary people, limited only where obedience would mean sin." New: "... general right of resistance. We mean honor of a majesty hidden in ordinary people. It stops where obedience would mean sin, or where a ruler commands our faith." Reviewer's sense, split for readability (old string failed; new FK 7.8, FRE 64.4).
  - use_note.means. Old: "..., with the single limit that no one obeys a command to sin." New: "..., limited where a command would be sin or would reach into faith." Applied as worded.
  - sources: added witt.source.luther-secular-authority-to-what-extent-it with locus "Secular Authority -- a ruler who commands what we believe overreaches his power and is not obeyed (cic/texts/luther_works-v3-selected_various1930.txt, lines 13500-13510)". No new quoted span.
  - Left: senses.informational keeps the confession's own words "save only when commanded to sin" (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 425-428), as the reviewer says. `world_word` ("obedience -- owed to parents and magistrates as to God, save only when commanded to sin") repeats the confession's phrase as the record's label; it is a label field and is left for the lead.
- Finding 1 (evidential). The brief for this round treats `senses.evidential` as read by the answering model (engine/m3/v7_read.py), so build talk there is fixed. Old: "Attested at both catechisms and the confession's own limit-clause." New: "We say it in both catechisms, and our confession says when we may not obey." Applied in other words: the reviewer's "the confession's own limit" would echo the single-limit claim of finding 3.
- Body cut (record unchanged by the pass) and `use_note.status` set from reviewed to provisional.

### Removed body (verbatim)

```
Built from Doc_06 §5 entry 7.3 (obedience, Tier 2, confirmed at Doc_03's own estimate). Register emic. Doc_06 tags: [SC][DR][RT]. Author Gravity: none. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```
