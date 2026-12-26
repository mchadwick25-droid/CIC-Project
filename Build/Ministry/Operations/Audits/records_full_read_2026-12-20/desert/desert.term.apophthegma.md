# desert.term.apophthegma

Sentences read: 15 | supported+fair: 8 | stretch: 4 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 2 | changed: 6 | held: 1

## Changes
- `plain_meaning`. OLD: "The saying: a short word from an elder, given to one person for one moment of need. It was our main way of teaching." NEW: "The saying: a short word from an elder, often given to one person for one moment of need. It was a common way of teaching among us." Classes: STRETCH (universal: many sayings are general maxims, "Abbâ Poemen used to say ..."; e.g. cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 664) and STRETCH (rank, "main": Antony also taught at length, Vita SS16, npnf204 lines 31643-31649: "all the monks had assembled to him and asked to hear words from him, he spoke to them in the Egyptian tongue as follows").
- `use_note.means`. OLD: "... given to one person for one moment of need, and it was this world's main way of teaching." NEW: "An apophthegma was a short word from an elder, often given to one person in a time of need, and a common way we taught." Same classes.
- `senses.informational`. OLD: "The terse saying is how this world taught: ... Outside Evagrius, this world produced almost no sustained treatise - teaching that could not travel as a saying largely did not survive in the world's own idiom." NEW: "The terse saying was a common way this world taught: ... Longer teaching was given too, as when Antony spoke at length to the monks gathered round him, in his Life. But much of our teaching travels as sayings." Classes: STRETCH (universal, "is how this world taught"); FALSE LIMIT ("almost no sustained treatise", "did not survive"): the Vita gives Antony's long address (SS16-43, npnf204 lines 31643 to about 32300), Cassian's Institutes and Conferences and the fifty Macarian homilies are vendored, and "did not survive" is barred record-talk. The middle clause (a week of solitary work) is kept: Budge no. 89 (line 234): "Go and pass the whole week in plaiting palm leaves and twisting ropes thereof".
- `senses.evidential`, rewritten. OLD: "The collections that preserve the sayings were compiled in writing after this world's own close, by unnamed editors who selected and arranged material from all three strands - so every saying reaches us through a compiler's hands, and honesty about that layer is part of telling any of them. The sayings themselves were spoken and first passed on much earlier, while this way of life was still being lived." NEW: "Our elders spoke these words to their disciples while this way of life was still being lived, and others passed them on. After our own days, later tellers wrote them down and set them in order by theme. So each saying now stands where their hands placed it, and honesty about that is part of telling any of them." Classes: record-talk barred in this field ("preserve", "reaches us"); "unnamed editors" rests on the editor's front matter (the Syriac compiler is named there) and is dropped. Passages: the fourteen thematic chapters (Budge, headings from line 52, e.g. line 376 "Chapter V: Of Voluntary Poverty"); "They used to say" sayings (line 860); and the later layer in Questions and Answers (from line 1362; no. 667, line 2870: "The brethren said, 'Abbâ Anthony used to say ... explain these words to us.'").
- `senses.translational`. OLD: "and it was first given to one person." NEW: "and it was often first given to one person." Class: STRETCH (universal).
- `sources`: apophthegmata locus extended with the thematic chapters, no. 89 and Questions and Answers lines; added desert.source.athanasius-vita-antonii (kind vendored), SS16, lines 31643-31649.
- `use_note.status`: reviewed to provisional.

## Checked and left as it is
- `quick_meaning`; `senses.personal` (asking for a word: Budge line 132, "What shall I do?" and the reply; line 1656); `use_note.not_for` all three lines (claims, true).
- The rest of `senses.translational` ("The anthology form is the later editors' doing, and the teaching never had that shape") is fair: the thematic arrangement is the collection's own, and the teaching was given as words and addresses.

## Held claims
- "by unnamed editors who selected and arranged material from all three strands" (the selection across strands rests on the editor's apparatus, not on a passage).

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from Doc_06 SS1.8 (Tier 1 as the dominant teaching-
transmission genre; tags AS TC RT). Serves F2-E because the honest
answer to "isn't this legend collected centuries later" runs straight
through this term: yes the collections are later; here is what that
does and does not mean (compiler screen, Doc_02 SS1.5/SS2.3).

The personal sense's "asking an elder for a word" is a reported request,
not a quoted formula, since no vendored text attests an exact phrase
for it. The evidential sense states the timing plainly: the sayings
were spoken and passed on while this way of life was still being
lived.
```

## Not settled
- Source record kind: burton-christie-word (`kind: unvendored`) stays under the waiver; no spoken sentence rests on it now.
- Dates: `senses.evidential` keeps the timing "After our own days, later tellers wrote them down" (old: "compiled in writing after this world's own close"); it rests on the standard dating of the collections, not on an ancient passage. `use_note.years` 320-430 left.
- `senses.translational` still says "in the modern shareable sense"; gates passed it, so left.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/desert_full_read_review_round1_part3_2026-12-20.md. No dates to restore in this record. Other review parts were searched for this id.

- F3 ("modern" in `senses.translational`): left as it is per the assignment brief (the field speaks to today's hearer by design); listed for the project lead. Words: "Not a quote in the modern shareable sense.".
- F10, `senses.informational`. OLD: "an elder's word, given orally to a specific disciple's specific need," NEW: "an elder's word, often given orally to one disciple's need,". Applied as worded. Passage: general maxims among the sayings, cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, lines 604 and 926 ("used to say" sayings), against one-to-one sayings such as no. 89, line 234. Now consistent with `plain_meaning`, `use_note.means` and `senses.translational`.
- Part 4 ("modern" list): same as F3, left for the lead.
- Sources (license check of every entry): the `desert.source.apophthegmata-patrum` entry had no `license` line. Added `license: public-domain` (Budge 1907, cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt; the same entry carries public-domain in other desert records). Unvendored-kind entries without a license line were left as they are under the waiver.
- Unvendored-kind entries (burton-christie-word) carry no `license` line; left as they are under the waiver (for the project lead).
