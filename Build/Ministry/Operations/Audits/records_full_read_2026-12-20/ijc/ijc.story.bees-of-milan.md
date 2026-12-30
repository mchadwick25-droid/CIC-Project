# ijc.story.bees-of-milan

Sentences read: 20 | supported+fair: 16 | stretch: 1 | unsupported: 3 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 7 | held: 1

(Changed also counts sound sentences reworded only for the record-talk rule: "The record cannot say more", "documents", "unverifiable", "this world's own record".)

## Changes
1. `text`. OLD: "So the tradition tells it - a story remembered, or made, to explain a life that became as full of speech as any in our record. The tradition says. The record cannot say more." NEW: "So the tradition tells it - a story remembered, or made, to explain a life that became full of words and writings. That is the tradition. We cannot say more of it." Class: stretch (ranking "as full of speech as any") plus archivist and record-talk wording ("our record", "The record"). Passage: cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt, Life of Ambrose ch. II, sec. 3, lines 3089-3094: "For that swarm of bees was generating for us the honeycombs of his writings which were to announce the gifts of heaven".
2. `absent_detail`. OLD: "Everything - the event itself is unverifiable legend in a devotional life written to edify, and the same omen is told of other famous men. What the story documents is not Ambrose's infancy but how our memory worked within a generation of his death - greatness read backward into a beginning that had to have announced it." NEW: "Everything. The event itself is a legend in a devotional life written to edify, and we cannot vouch for it. What the story shows is not Ambrose's infancy but how our memory worked within a generation of his death. Greatness was read backward into a beginning that had to have announced it." Class: unsupported ("the same omen is told of other famous men", held), with record-talk wording ("unverifiable", "documents"). The backward reading is Paulinus's own: sec. 3, lines 3088-3091 ("already at that time the Lord in the infancy of His servant was working for the fulfilment of what has been written").
3. `modern_contrast`. OLD: "Neither fits how this world's own record uses it: it is a named, dated infancy-omen convention, ... - what it documents is this world's own memory-making practice". NEW: "Neither fits how this world uses it: it is a named, dated infancy omen, ... - what it shows is this world's own memory-making practice". Class: unsupported ("convention" rests on the held recurrence claim) plus record-talk.
4. `narrative_tier_justification`. OLD: "death, using a recognizable infancy-omen topos that recurs in other late-antique saints' lives. A real source" NEW: "death. A real source". Class: unsupported (same held recurrence claim; removed from every field per FULL_ADD).
5. `use_note.status` reviewed to provisional.
6. `sources` locus given exact lines: sec. 3, lines 3010-3017 and 3081-3094; sec. 42, lines 5446-5448 ("while he was dictating the 43rd Psalm and I was taking it down"), which carries "Ambrose's own secretary". No entry added or removed; license line unchanged.

## Checked and left as it is
- "Paulinus, who had been Ambrose's own secretary, tells it this way." Sec. 42, lines 5446-5448; the preface is addressed to Augustine (line 2882: "You urge, reverend father Augustine").
- "While Ambrose lay as a baby in the courtyard of the governor's residence, where his father held office, a swarm of bees settled on his face." Sec. 3, lines 3010-3015 ("born while his father Ambrose was engaged in the administration of the Praefectureship of the Gallic provinces ... placed in a cradle within the court-yard of the governor's residence ... a swarm of bees came and covered his face").
- "They went in and out of his open mouth, then rose again without harming him." Fair: lines 3014-3016 and 3081-3087 (the servant feared they would injure the child; they flew up out of sight).
- "His father, seeing it, said that if the child lived, he would become something great." Lines 3086-3088.
- `tellable_as`, `use_note.means`, `not_for`: sound.

## Held claims
- "and the same omen is told of other famous men" (absent_detail), and the same idea as "infancy-omen convention" (modern_contrast) and "a recognizable infancy-omen topos that recurs in other late-antique saints' lives" (narrative_tier_justification). Searched every vendored file named by this world's source records for "swarm of bees", "bees" near "mouth", and the Paulinus file for "bee", "honey", "omen", "legend". The only other bees-at-the-mouth tale is Lactantius's account of the infant Jupiter (anf07 line 1251), a pagan god's fable, not famous men. A vendored ancient text giving the same omen of other men would be needed.

## Confidence
None.

## Removed body (verbatim)
```
Rebuilt from the reviewed legacy Doc_09 story 3
(Story-Chunks/ijcstory003), the inventory's one Tier 3 entry.
canon_cells deliberately empty: no canon question is directly grounded
by an infancy legend; the memory-construction practice it exhibits is
carried by ijc.force.transmission-archival, and Ambrose's documented
life by his figure record. Kept in the repository because the tradition
is real and participants ask about it - with its tier spoken inside
the telling itself.

The text is written at the register bar: short sentences, everyday words; every claim, name, quote, and reviewed constraint holds.

ijc.source.paulinus-vita-ambrosii's own translation
is vendored (see that record and
cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt); the bee-swarm
passage is confirmed present and its wording checked directly against
the file. This story's own no-verbatim-quotation choice
it was always a design choice about hagiographic legend, not merely a
stopgap for an unreachable text, and stays in force now for that reason
alone.
```

## Not settled
- Dates: `use_note.years` 412-413; `narrative_tier_justification` "some fifteen to twenty years after Ambrose's death"; `absent_detail` and `modern_contrast` "within a generation" / "a generation after Ambrose's death". These rest on the edition's front matter (lines 6-7) and the editor's introduction, not on Paulinus's text. Left as they are.
- Source record kind: `ijc.source.paulinus-vita-ambrosii` is kind vendored; no new entry added here.

## Round 1 review fixes
Review: ijc_full_read_review_round1_part7_2026-12-20.md. No finding names this record (also searched review parts 1-16 for its id: none). Read again against the brief's source-scope rule and its shapes (Callinicum, women, vigil, penance, Ambrose's election, 452 close, "window"): no fault found; record not edited.
- Left for the lead: years 412-413, "fifteen to twenty years", "within a generation" (dates rule); "modern" in `modern_contrast`.
