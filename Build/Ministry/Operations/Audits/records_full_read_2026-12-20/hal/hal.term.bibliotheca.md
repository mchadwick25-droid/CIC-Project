Sentences read: 13 | supported+fair: 9 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 3 | held: 0

# hal.term.bibliotheca

Fields read: plain_meaning, quick_meaning, false_friend (2), senses.informational, senses.evidential, senses.personal, senses.translational (4 sentences), use_note.means, use_note.not_for (3). divergence_note is unvoiced and left.

## Changes
1. `use_note.means`. OLD: "The books Jerome gathered and worked from, which his reputation as a learned man visibly rested on, though his own use of this word for his collection is unconfirmed." NEW: "The books Jerome gathered and worked from, like the library he formed at Rome and kept, on which his work leaned." Class: FALSE LIMIT (and archivist wording, "unconfirmed"). Passage: Ep. 22 sec. 30, cic/texts/npnf206_jerome-principal-works.xml, lines 6460-6465: "when I was on my way to Jerusalem to wage my warfare, I still could not bring myself to forego the library which I had formed for myself at Rome with great care and toil." Jerome's own words in this edition name his own collection a library. The Latin is not vendored, so the claim guard against calling the Bethlehem collection by this word (not_for[0]) stays.
2. `senses.informational`. OLD: "A scholar's standing here was inseparable from the books he could access, copy, and cite - his reputation rested visibly on what he had gathered and could produce from it, not on a title or position." NEW: "A scholar's standing here was bound up with the books he could reach, copy, and cite. Jerome answered his critics by pointing to the copies he had gathered and compared, which he prized more for accuracy than for beauty." Class: STRETCH ("inseparable"; added contrast "not on a title or position": the Gospels preface itself rests the work on Damasus's command, lines 46645-46646, "the command is given by you who are the supreme bishop"). Passages: Job preface (vii.iii.viii), lines 47078-47082, "if only they will leave for me and mine, our poor pages and copies which are less remarkable for beauty than for accuracy"; Gospels preface (vii.ii.viii), lines 46714-46716, "revised by a comparison of the Greek manuscripts. Only early ones have been used."
3. `senses.translational`, sentence 3. OLD: "No source gives its size." NEW: "We do not tell its size." Class: record-talk ("source"). The limit is true: searched every registered division for "library", "librar", "books", "volumes" (npnf206 registered letters and vii.ii-vii.iv, npnf203 vi.xi, vi.xii and v.iii, npnf101 Jerome letters); no passage gives a size.
4. `sources`: vulgate-prefaces locus now names the two preface passages with lines; added `hal.source.jerome-ep22` (sec. 30, lines 6460-6465), license copied from other hal entries for that source (public-domain).
5. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- plain_meaning and quick_meaning ("The books Jerome gathered and worked from, which his standing as a scholar rested on."): fair synthesis of the prefaces above and the Job preface's "what he objects to in me, is the result of sound learning" (lines 47089-47090).
- senses.evidential: supported. Gospels preface (46714-46716); Job preface, "the original Hebrew, Arabic, and occasionally the Syriac" (47025-47026) and the Hexapla (47072); Hebrew Questions preface, correcting copies "by a reference to the original authority" (46511-46515).
- senses.personal ("When a reader questioned his translation, Jerome pointed to the Hebrew or Greek text he had checked."): supported by the Job preface, which answers critics who "charge my translation with being a censure of the Seventy" (47004-47006) by appeal to the Hebrew and Greek.
- senses.translational sentences 1, 2 and 4: fair.
- false_friend and not_for lines: none forces a false statement.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Imported from the old system's fuller lexicon development document (hal_Doc_06, Tier-2 entry 6,
"Bibliotheca"). The old record's citation of a
modern secondary source (Megan Hale Williams, "The Monk and the Book") is omitted here since the new
source registry carries only primary texts; the old record's own verification caveat - that Jerome's
direct self-reference to this specific term for his Bethlehem collection was not independently pinned
down - is carried forward rather than resolved.
```

## Not settled
- not_for[2] bars "stating the collection's ... holdings". Ep. 22 sec. 30 (lines 6466-6469) shows he read Cicero and Plautus on the journey, and the Job preface names Philo, Josephus, Origen and Eusebius (47057-47058). The line forbids no false statement, so it stays; the lead may wish to narrow it.
- Possible widening for the project lead (not used): Rufinus's Apology II (npnf203, vi.xi, lines 49298-49306) tells of a book with a dialogue of Cicero and one of Plato brought "from Bethlehem", and of Jerome teaching Virgil and the comedians to boys at the Bethlehem monastery. It is hostile witness inside a registered division; I added nothing from it.

## Round 1 review fixes
- Finding 4. Field use_note.means. OLD: "The books Jerome gathered and worked from, like the library he formed at Rome and kept, on which his work leaned." NEW: "The books Jerome's work leaned on, like the library he made at Rome and took with him on his way to Jerusalem." Applied in other words: the reviewer's sentence scores grade 11.8; this one scores 9.1 and says the same. Passage: Ep. 22 sec. 30, cic/texts/npnf206_jerome-principal-works.xml, lines 6462-6465, "when I was on my way to Jerusalem to wage my warfare, I still could not bring myself to forego the library which I had formed for myself at Rome with great care and toil". The oath in the same section (lines 6499-6502, "if ever again I possess worldly books") is why "kept" with no time came out.
- Ruling 1 (not_for[2], "size or holdings"): left for the lead; the guard forces no false statement.
- Ruling 2 (Rufinus's Apology II, possible widening): left for the lead; nothing added.
- divergence_note ("attested throughout his prefaces"): the review lists it for the lead; not touched.
