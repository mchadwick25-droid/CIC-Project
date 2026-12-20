# syr.quote.tatian-barbaric-writings

Sentences read: 15 | supported+fair: 14 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 1 | held: 0

## 1. Changes

- `modern_lens_note`, second sentence. OLD: "Tatian is a trained rhetorician saying that what convinced him was the absence of the art he had been taught." NEW: "Tatian is a trained rhetorician, as he says himself. Among the things he says won him over was the plainness of these writings, which lacked the polish he had been taught." Class: stretch (one of five reasons made the cause). Passages: Address to the Greeks ch. XXIX, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 6974-6978 (five reasons: language, writers, foreknowledge, precepts, one Being); ch. XXXV, lines 7249-7251: "I have followed rhetoric, like yourselves".
- `use_note.status` reviewed -> provisional.

## 2. Checked and left as it is

- `text` matches lines 6970-6978, except that the record capitalizes "Retiring" where the file has "retiring" mid-sentence (line 6970); the old body disclosed the clause-boundary start. Reported, not fixed.
- `modern_rendering` faithful. `use_note.means` supported.

## 3. Held claims

None.

## 4. Confidence

None.

## 5. Removed body (verbatim)

The whole body was cut; it held no sentence that only cites the passage. The quote checker resolves the vendored file from the source record's `edition` field (records gate passes).

```
Verified verbatim against the vendored file at anf02 line
6972. DISCLOSED: the sentence beginning "Retiring by myself" is the
continuation of a longer sentence whose earlier clauses list the pagan
cults Tatian is rejecting; the excerpt starts at a clause boundary and
the em-dash preceding it is dropped. The editors' bracketed note on
"barbaric" versus "barbarian" follows the passage and is not inside it.

WHY THIS ONE IS CARRIED AND NOT ONLY THE ASSYRIAN SENTENCE. This is a
professional rhetorician saying that scripture persuaded him by lacking
rhetoric. The man who wrote that is the man who then wove four Gospels
into one continuous story for churches that would read it for two
hundred years - and a world whose normative scripture is that harmony
has an interest in knowing that its maker came to the text through its
plainness rather than through argument about it. Carried as
`corroborating` rather than load-bearing: it illuminates the harmony's
maker, it does not establish anything about the harmony.

F2-I asks
"How did you read your scriptures? What did you look for in them?" and this
is a convert saying what he found in them and why he preferred them to the
philosophy he was trained in.
```

## 6. Not settled

Dates: `not_for` "Tatian wrote before 200" and `years` 160-180 rest on the standard chronology. Left as it is.

## Round 1 review fixes

Review: syr_full_read_review_round1_part13_2026-12-20.md.

- Finding 3 (the emptied body was the only place that said the quote starts mid-sentence), applied in other words. `text` is protected and `divergence_note` changes are left for the project lead, so the disclosure went into the record body as one citation sentence (the addendum's quote-body rule allows a sentence that only cites the passage):
  NEW body: "Address to the Greeks, ch. XXIX (cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 6964-6978): the quotation begins partway through the edition's sentence, at line 6970, where the edition has a dash and a lower-case "retiring"."
  Passage: anf02, line 6970: "evil,—retiring by myself, I sought how I might be able to discover"; the sentence opens at line 6964 with the list of rites Tatian had examined. The record's `text` reads "Retiring by myself". No other field changed.
- Dates: none to restore; "before 200" and years 160-180 stay (dates rule).


## Round 2 recheck fixes

Applied from the round 2 recheck (the reviewer's minimal fix, checked against the lines the reviewer cites), by the build thread:
- OLD: "lines 6964-6978)"
  NEW: "lines 6962-6978)"
