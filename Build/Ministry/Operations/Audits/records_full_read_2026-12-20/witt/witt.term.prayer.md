# witt.term.prayer

Sentences read: 21 | supported+fair: 19 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 0 | changed: 2 | held: 0

## Changes
1. senses.informational. OLD: "And the one sentence we have from the household's other side is about it:". NEW: "And at table our founder told of his wife's question about it:". Class: false limit (an exclusive claim I could not show: "the one sentence we have" from Kate) and who is speaking (the Table Talk has Luther telling of her question). Passage: cic/texts/luther_table-talk_bell1886.txt, lines 3143-3150: "When my wife, said Luther, was sick ... At that time my wife said unto me, Sir! how is it, that in Popedom they pray so often with great vehemence, but we are very cold and careless in praying?" Searched: cic/texts/luther_table-talk_bell1886.txt and cic/texts/luther_letters-of-martin-luther_currie1908.txt for Kate's own words (wife said, she said, Katherine); the letters hold letters to her, not from her, and I could neither confirm nor rule out other reported sayings, so the exclusive claim goes.
2. senses.evidential. OLD: "Attested at both voices, and by the one non-founder voice in our whole library, who asks a question about this very practice." NEW: "Attested at both voices, and in a question the founder's wife put about this very practice, as he told it at table." Class: false limit (the world's library holds many non-founder voices, Melanchthon's Augsburg Confession and Apology first among them, both cited in this very record). Same passage.
3. sources[table-talk].locus: lines added. use_note.status: reviewed to provisional.

## Checked and left as it is
- "Prayer is therefore as strictly and earnestly commanded as all other commandments": cic/texts/luther_large-catechism_bente-dau1921.txt, lines 3015-3016. Supported.
- "at Thy commandment and promise, which cannot fail or deceive me" and "God anticipates us, and Himself arranges the words and form of prayer for us": cic/texts/luther_large-catechism_bente-dau1921.txt, lines 3121-3130. Supported.
- "the prayer of a few godly men intervened like a wall of iron on our side": cic/texts/luther_large-catechism_bente-dau1921.txt, lines 3193-3194. Supported.
- "we always prayed in Popedom conditionaliter": cic/texts/luther_table-talk_bell1886.txt, line 3063. Supported.
- plain_meaning "We admitted that we often prayed too coldly": cic/texts/luther_table-talk_bell1886.txt, lines 3150-3152 ("we, indeed, are ice cold therein, and negligent"). Fair synthesis.
- senses.personal "the household's frame": cic/texts/luther_small-catechism_smith1994.txt, lines 540-614, morning and evening devotions and grace at meals. Supported.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 §5 entry 9.5 (prayer, Tier 2, confirmed at Doc_03's own estimate). Register emic. Doc_06 tags: [SC][RT]. Author Gravity: none -- both voices; the one non-founder voice in the library is about this very practice. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```

## Not settled
- The confidence divergence_note still says "the one non-founder voice in our library"; it is a confidence field, not voiced, and I did not edit it. It carries the same false limit fixed in senses.evidential.
- Dates: none voiced.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/witt_full_read_review_round1_part8_2026-12-20.md. Base 538bd05a, reviewed 7cca0c00.

- Finding 1 and finding 4 together (evidential). The brief for this round treats `senses.evidential` as read by the answering model (engine/m3/v7_read.py), so build talk there is fixed. Old: "Attested at both voices, and in a question the founder's wife put about this very practice, as he told it at table." New: "Both our voices speak of it. At table our founder was said to tell of a question his wife put about this very practice." Reviewer's two wordings joined.
- Finding 4 (informational). Old: "And at table our founder told of his wife's question about it:" New: "And at table our founder was said to tell of his wife's question about it:" Applied as worded. Passage: cic/texts/luther_table-talk_bell1886.txt, lines 3141-3147: "At that time my wife said unto me, Sir! how is it ...". The question itself is placed "at that time" (her sickness), not at table; only the telling is given as table talk.
- Same matter, brief's consistency rule (the question not placed at the table): retrieval.prefer_instead line and use_note.not_for line said "the exchange about cold prayer at Luther's table"; now "the exchange about cold prayer that Luther told of at table". Same passage.
- Finding 7 (divergence_note "the one non-founder voice in our library"): left for the lead by rule. It is false: lines 2831-2840 give the Eisleben matron's words.
