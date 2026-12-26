# hal.dw.inner-life: full read

Sentences read: 21 | supported+fair: 14 | stretch: 3 | unsupported: 1 | contradicted: 3 | false limit: 0 | rests on unvendored/editor: 0 | changed: 7 | held: 0

Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless another file is named.

## Changes

1. `text`. OLD: "Our founding scholar said his own desert years were anything but peaceful." NEW: "Our scholar said his own desert years were anything but peaceful." Class: unsupported specific ("founding": no registered passage makes Jerome the founder; Ep. 108 sec. 14, 21407-21409, and sec. 20, 21696-21698, give the building of the monasteries to Paula).
2. `text`. OLD: "Our own great teacher never managed it. His quarrels outlived the people he quarreled with." NEW: "Our own great teacher did not show us the way. He was reconciled once with an old friend, and then the quarrel broke out again in bitter books. He wrote with scorn of one enemy even after that man had died." Classes: contradicted ("never managed it": Jerome was once reconciled with Rufinus), stretch (plural "quarrels ... people" for one case). Passages: Jerome, Apology Bk I sec. 1 (npnf203 51018-51099), lines 51078-51080: "A true friend who knew what he was about would, after our previous misunderstanding and our reconciliation, have avoided all appearance of suspicious conduct"; Bk I sec. 31, lines 52570-52573: "a vast discord you have stirred up after a slight and pretended reconciliation"; Ezekiel Commentary, Preface to Book I (npnf206 vii.iv.x), lines 47996-47999: "the scorpion lies beneath the ground with Enceladus and Porphyrion, and the many-headed Hydra has at length ceased to hiss at us". New `sources` entries: `hal.source.jerome-apology-rufinus` (Bk I secs. 1, 31) and `hal.source.vulgate-prefaces` (Ezekiel, Bk I preface).
3. `positions[2]`. OLD: "on forgiving those who will not repent, our writings show more failure than teaching, and they say so". NEW: "on forgiving those who will not repent, our writings show more failure than teaching". Class: contradicted ("and they say so": the writings do not call it a failure; Jerome defends his replies, Apology Bk I sec. 11, npnf203 51566-51569).
4. `tensions[0]`. OLD: "the discipline that steadied some destroyed another - the same regimen praised in the letters is implicated in a young woman's death, and this world carried both facts". NEW: "the discipline that steadied some was blamed by a Roman crowd for a young woman's death, and this world carried both the praise and the charge". Class: contradicted (world decision: death by fasting is the crowd's charge). Passage: Ep. 39 sec. 6, lines 8110-8113: "When you were carried fainting out of the funeral procession, whispers such as these were audible in the crowd. 'Is not this what we have often said. She weeps for her daughter, killed with fasting.'" Locus of `hal.source.jerome-ep39` adds sec. 6.
5. `use_note.not_for[0]`. OLD: "a claim that Jerome reached inner peace or forgave his enemies". NEW: "a claim that Jerome reached inner peace or that his reconciliation with an old friend held". Class: stretch (the old guard would deny the reconciliation the Apology names). Passage: as in change 2.
6. `use_note.not_for[1]`. OLD: "a claim that the ascetic regimen was always safe; it is tied to Blaesilla's death". NEW: "a claim that the ascetic regimen was always safe; a Roman crowd blamed it for Blaesilla's death". Class: stretch (cause stated as ours; it is the crowd's charge). Passage: as in change 4.
7. `sources`: locus of `hal.source.jerome-ep22` extended to sec. 35 for "work for the hands" (kept). Ep. 22 sec. 35, lines 6698-6699: "Each day has its allotted task, and this being given in to the dean". The world file notes this phrase was earlier tied to Ep. 125 sec. 11, which is outside Ep. 125's registered scope (sec. 12 only); Ep. 22 sec. 35 carries it within scope.

## Checked and left as it is
- "His body starved among the rocks while his mind burned with the pleasures of Rome and crowds of girls." Ep. 22 sec. 7, lines 5614-5630 ("how often did I fancy myself among the pleasures of Rome ... I often found myself amid bevies of girls. My face was pale and my frame chilled with fasting; yet my mind was burning with desire"). Supported.
- "The discipline he taught was to fill the mind: psalms, fixed hours of prayer, work for the hands, a text to wrestle with." Ep. 22 sec. 37, lines 6741-6749 ("we ought to have fixed hours of prayer ... at the third, sixth and ninth hours, at dawn and at evening ... go over the parts of Scripture which we know by heart"); sec. 35, line 6670 ("they meet together to sing psalms") and 6698-6699 (allotted task); sec. 17, lines 5898-5900 ("Read often, learn all that you can. Let sleep overcome you, the roll still in your hands"). Supported.
- "On prayer that meets silence, our writings are thinner and sadder. Our comfort letters were written after deaths, and they offer hope. They do not report that the silence broke." Ep. 39 (registered whole) is a consolation after Blaesilla's death and argues toward hope; Ep. 108 likewise after Paula's. Searched both for a prayer answered or a sign given: none. Limit holds.
- `positions[0]`, `positions[1]`, `means`, `not_for[2]`: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
F4-personal answer-ground. The forgiveness answer deliberately leads with
the world's own failure (the unrepaired Rufinus rupture) rather than
importing counsel the sources don't contain. The desert-years material is
narrated within Ep. 22 (a within-window text recounting earlier
experience) and is used as teaching content, per the source record's
caution. The love-the-knowledge-of-scripture counsel is Ep. 125 (To
Rusticus, in the same vendored volume), wording verified against the text
('love the knowledge of scripture, and you will no longer love the sins
of the flesh') and carried as indirect paraphrase since Ep. 125 has no
source record of its own yet.

The text is written at the register bar: short sentences, everyday words; every claim, name, and reviewed constraint holds.
```

## Not settled
- `positions[0]` keeps its pre-existing readability failure (FK 13.9, FRE 25.4); content sound, not changed.
- The scorpion of the Ezekiel preface is left unnamed here ("one enemy"); `hal.dw.church-failure` reads it as a former friend with "seems".
- `use_note.status` set from reviewed to provisional.

## Round 1 review fixes

Review file: `hal_full_read_review_round1_part1_2026-12-20.md` unless another part is named. Where these entries differ from the sections above, these are later and stand.

1. Part 4, "same fault elsewhere", `sources` locus for Jerome's Apology. OLD: "Book I sec. 1 (an old friend, once reconciled, now attacking)". NEW: "Book I sec. 1 (our previous misunderstanding and our reconciliation); Book I sec. 11 (one who was formerly your friend)". The old label rested on the editor's chapter title (`cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, line 51018). Jerome's own lines: 51077-51080 ("A true friend who knew what he was about would, after our previous misunderstanding and our reconciliation, have avoided all appearance of suspicious conduct") and 51509-51510 ("the expostulation of one who was formerly your friend"). The text's "He was reconciled once with an old friend" stands on these; unchanged.
2. Rulings (the scorpion as "one enemy"; the crowd's charge over Blaesilla; "an old friend"): fair, no change.
