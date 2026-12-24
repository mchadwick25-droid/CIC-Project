# hal.dw.authority: full read

Sentences read: 17 | supported+fair: 12 | stretch: 3 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 3 | held: 0

Line numbers are in `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` (Jerome's Apology is div vi.xii, from line 50868; Rufinus's is div vi.xi, from line 46229).

## Changes

1. `text`. OLD: "Our faith came to us as the church's settled confession, not as the invention of a vote." NEW: "Our faith came to us as the church's settled confession." Class: stretch (added contrast; no registered passage speaks of a vote or of the faith not being an invention). Passage that carries the kept half: Jerome, Apology Book II sec. 4, lines 52880-52881: "You confess a Trinity in one Godhead. The whole world now confesses this". Locus added to the `hal.source.jerome-apology-rufinus` entry.
2. `positions[1]`. OLD: "the Nicene faith was received as the church's confession, not experienced as an imposition". NEW: "the faith in a Trinity in one Godhead was received as the church's settled confession". Class: stretch (same added contrast; "Nicene" names a council no registered passage of either Apology mentions; searched both Apologies for Nicaea, Nicæa, Nicene: no hit). Passage: as in change 1. The new wording also passes the readability gate (it failed before).
3. `tensions[0]`. OLD: "how much doctrine and how much personality decided this world's own great dispute is contested in its own two surviving accounts, and modern scholarship divides the same way - the record cannot settle what the record itself is the battlefield of". NEW: "the two Apologies, Jerome's and Rufinus's, argue both ways on how much belief and how much temper drove our great quarrel. Our writings cannot settle a fight they carry". Class: rests on no vendored text ("modern scholarship divides the same way" is carried by no registered text) plus record-talk ("surviving accounts", "the record"; OG-41). Passage: both Apologies throughout, for example Jerome's Bk I sec. 11 (51566-51569: "You should rejoice in my invectives") and sec. 31 (52570-52573: "a vast discord you have stirred up after a slight and pretended reconciliation") against Rufinus's Bk II secs. 38-39 (50522-50590) on Jerome's books and conduct.

## Checked and left as it is
- "When belief was disputed among us, no single court decided it." and "both sides appealed to everything at once: to scripture, to the councils' faith, to the bishop of Rome, to the bishop of Alexandria, to local bishops, and to the judgment of whoever was reading." Fair synthesis: Jerome Bk I sec. 10 (51445-51480, the condemnation by Theophilus and Anastasius); Bk I sec. 11 (51562-51564: "let each of them be touched by the censor's rod of the reader"); Rufinus Bk II sec. 47 (50838-50867, "A Synod, if called on to condemn Origen, must condemn Jerome also"); Jerome Bk II on the letter to "the Bishop John" (53461). Scripture is appealed to throughout both.
- "Our scholar wrote that the whole world confessed the Trinity in one Godhead." Supported (Bk II sec. 4, 52880-52881).
- "But we are the wrong witness for what happened inside the council hall. We were not there, and we say so." A statement of the voice's own horizon; left (FULL_ADD, fourth-world addendum).
- `positions[0]`, `not_for` lines: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
The how-do-we-know honesty for the world's
own dispute lives at hal.contested.origenist-substance (related contest;
the tension above states it in-cell). The voted-God-at-a-council question
answered with this world's reception-era standpoint plus an explicit
wrong-witness limit rather than an anachronistic eyewitness claim.
```

## Not settled
- Not settled: dates. `text` "We were born after Nicaea." rests on the standard chronology only; no registered passage of this world names Nicaea (Nicaea appears in npnf206 only in unregistered Epp. 15, 69, 84, the Dialogue against the Luciferians, and editor's notes). Left as it is under FULL_ADD rule 1. `use_note.means` ("Nicaea was received as settled faith") and the second `not_for` line lean on the same sentence and were left with it.
- `positions[0]` keeps its pre-existing readability failure (FK 17.0, FRE 5.3); content sound, not changed.
- The text was rewrapped (line breaks only) where the edited sentence sat.
- `use_note.status` set from reviewed to provisional.

## Round 1 review fixes

Review file: `hal_full_read_review_round1_part1_2026-12-20.md` unless another part is named. Where these entries differ from the sections above, these are later and stand.

1. Part 1 finding 9, `positions[1]`. Applied in other words (the review's sentence fails the readability floor, FRE 56.3). OLD: "the faith in a Trinity in one Godhead was received as the church's settled confession". NEW: "we received the Nicene faith, a Trinity in one Godhead, as the settled faith of the church". Passages: De Viris Illustribus, Chapter XCV, Lucifer the bishop, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, line 41269: "would not condemn the Nicene faith as represented by Athanasius" (the review says XCVII, which is the division's id number; the printed chapter is XCV, line 41264); Jerome, Apology Book II sec. 4, lines 52880-52881: "You confess a Trinity in one Godhead. The whole world now confesses this".
2. `sources`: new entry `hal.source.jerome-de-viris`, "Chapter XCV, Lucifer the bishop (the Nicene faith as represented by Athanasius)", required by finding 9.
3. Ruling on "We were born after Nicaea." and `means`: fair, kept under the dates rule. Part 2's ruling agrees. The note above that no registered passage names Nicaea is corrected by entry 1 so far as the Nicene faith goes; the council itself is named in none.
