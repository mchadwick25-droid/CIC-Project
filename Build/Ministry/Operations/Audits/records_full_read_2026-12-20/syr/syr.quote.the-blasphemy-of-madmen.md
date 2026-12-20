# syr.quote.the-blasphemy-of-madmen

Sentences read: 10 | supported+fair: 7 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 3 | held: 0

## 1. Changes

- `modern_lens_note`, whole field. OLD: "The failure this shows is not violence but erasure by argument. Ephrem is unusually self-aware here - to reach a man who has walked off the road you have to step off it yourself, and he knows the step is risky - but the men he is walking out to fetch are 'madmen', and what happened to Marcion's and Bardaisan's own books in this language is that they did not survive. This world met disagreement with refutation rather than with courts or force, which reads better than the alternative until you notice the result: the losers are now reconstructed from the sentences their opponent chose to quote." NEW: "Ephrem knows how this sounds. To reach a man who has walked off the road, he says, you must go a little way off it after him. Yet in the same breath he calls the men he goes out to fetch madmen. In these discourses, Mani, Marcion and Bardaisan speak only in the lines Ephrem chose to quote. Bardaisan's teaching can also be heard in a dialogue that his disciple Philip wrote down."
  - FALSE LIMIT: "Bardaisan's own books in this language ... did not survive" and "the losers are now reconstructed from the sentences their opponent chose to quote". Contradicted by the vendored Book of the Laws of Divers Countries, cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml, lines 67898-69032 (the dialogue with Bardesan as speaker, the narrator addressed as "Philip", line 68100), and by Eusebius IV.30, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 26634-26642: Bardesanes "committed them to writing in his own language ... Among them there is also his most able dialogue On Fate".
  - STRETCH (universal): "This world met disagreement with refutation rather than with courts or force". No passage sets out how the whole world met disagreement. The `not_for` guard on courts or force stays.
  - STRETCH (added claims): "erasure by argument", "he knows the step is risky". The passage says the words are "considered blasphemous, though it is not blasphemous" and that one must go "a little from the way after him into the wilderness" (cic/texts/ephraim_prose-refutations_mitchell1912-1921.txt, line 358); the new "knows how this sounds" stands on that.
- `use_note.status` reviewed -> provisional.

## 2. Checked and left as it is

- `text` matches line 358 (the edition's page marker "[Ov. p. 53, l. 2.]" inside the run is not reproduced, as the divergence note says).
- `modern_rendering` faithful. `use_note.means` supported. `not_for` guards harmless.
- New sentence "In these discourses ... speak only in the lines Ephrem chose to quote" is true of the Discourses to Hypatius as a work by Ephrem alone.

## 3. Held claims

None.

## 4. Confidence

None.

## 5. Removed body (verbatim)

The whole body was cut; it held no sentence that only cites the passage. The quote checker resolves the vendored file from the source record's `edition` field (records gate passes).

```
This quote serves F3-P; syr.dw.failures alone grounds that cell, and its one vendored locus reads
'the polemic's own harshness' - a body of text that needed direct reading rather than citation alone.

Chosen over the harsher lines nearby ('their Will is more hateful than Satan') because the cell asks
what this world DID with failure, and a sentence in which Ephrem states his method and calls his
opponents madmen in the same breath shows the thing whole.

modern_rendering is a modern-English translation of this record's own text field, not a summary; nothing is added from the source beyond it. It keeps short sentences, everyday words, and translation fidelity, with the original wording staying as this record's text and shown at Level 3.
```

## 6. Not settled

The unvoiced `divergence_note` says "Ephrem's opponents - Mani, Marcion, Bardaisan - are quoted only by him", which the Book of the Laws (anf08, lines 67898-69032) contradicts for Bardaisan. Left as it is, outside the spoken fields; the project lead may want it corrected. Dates: `years` 340-373 standard chronology, left as it is.

## Round 1 review fixes

- Finding 1 (part 13): asks to change `confidence.divergence_note` ("quoted only by him", contradicted for Bardaisan by anf08, lines 67898-69032). Left for the project lead; divergence_note is not mine to change in this assignment. Record not edited.
