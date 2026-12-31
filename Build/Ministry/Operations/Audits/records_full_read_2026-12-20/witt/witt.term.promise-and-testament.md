# witt.term.promise-and-testament

Sentences read: 22 | supported+fair: 19 | stretch: 1 | unsupported: 1 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 3 | held: 0

## Changes
1. senses.informational. OLD: "Our confession makes the pair a rule of everything: 'wherever there is a promise faith is required, and conversely,'". NEW: "Our confession binds the two together: wherever there is a promise, faith is required, and the other way round." Class: stretch ("a rule of everything" overstates) with a quoted span that did not match (the vendored text has no comma after "required"). Passage: cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 932-935, Apology IV: "[There Paul fastens and binds together these two, thus: Wherever there is a promise faith is required and conversely, wherever faith is required there must be a promise.]"
2. senses.informational. OLD: "and even prayer rests on it -- 'besides this command also a promise.'" NEW: "Our catechism grounds even prayer the same way, on God's 'commandment and promise.'" Class: contradicted (the quoted words come from the Large Catechism's part on the Sacrament of the Altar, not its part on prayer: cic/texts/luther_large-catechism_bente-dau1921.txt, lines 4370-4373, "there is besides this command also a promise ... This is My body"). The claim about prayer stands on cic/texts/luther_large-catechism_bente-dau1921.txt, lines 3118-3124, Third Part: "pray, not of my own purpose nor upon my own worthiness, but at Thy commandment and promise".
3. senses.evidential. OLD: "the founder's New Testament preface". NEW: "the founder's treatise on the New Testament". Class: unsupported specific (the 1522 New Testament preface has no source record and is not vendored here; the source this record cites is A Treatise on the New Testament, that is the Holy Mass, cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, from line 10905).
4. sources: Large Catechism locus rewritten to the prayer passage (lines 3118-3124); Apology locus given lines 928-935. use_note.status: reviewed to provisional.

## Checked and left as it is
- "not that man begin lay the first stone, but that God alone ... must first come and give him a promise": cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, lines 11044-11047, Treatise on the New Testament. Supported.
- "a testament, as every one knows, is a promise made by one about to die, in which he designates his bequest and appoints his heirs" and "what we call the mass is the promise of remission of sins made to us by God": cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 7307-7309 and 7321-7322, Babylonian Captivity. Supported.
- "A testament is received, not offered -- the whole difference between our mass and the sacrifice we refused" and plain_meaning "We never offer it back": cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 7842-7846: "as distributing a testament, or accepting a promise, differs diametrically from offering a sacrifice ... the former is something that we receive, while the latter is something that we offer." Fair synthesis.
- personal (sacraments and prayer grounded the same way): cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 368-372 and cic/texts/luther_large-catechism_bente-dau1921.txt, lines 3118-3124. Fair synthesis.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 §5 entry 2.7 (promise / testament, Tier 1, confirmed at Doc_03's own estimate). Register emic. Doc_06 tags: [AS][TC][DR][RT]. Author Gravity: none -- the testament argument is the founder's own; 'promise' is confessional too. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```

## Not settled
- Dates: none voiced.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/witt_full_read_review_round1_part8_2026-12-20.md. Base 538bd05a, reviewed 7cca0c00.

- Finding 1 (evidential). The brief for this round treats `senses.evidential` as read by the answering model (engine/m3/v7_read.py), so build talk there is fixed. Old: "Attested across the founder's treatise on the New Testament, the sacramental treatises, and the confessional documents alike." New: "We say it in the founder's treatise on the New Testament and in his treatises on the sacraments. We say it in our confession and its Apology too." Reviewer's wording split for readability (one-sentence form scored FK 12.0, FRE 52.1; new FK 7.1, FRE 68.7).
- Finding 6 (informational). Old: "Our confession binds the two together:" New: "Our confession, following Paul, binds the two together:" Applied as worded. Passage: cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 928-935: "Wherefore he puts them together ... [There Paul fastens and binds together these two ...]".
