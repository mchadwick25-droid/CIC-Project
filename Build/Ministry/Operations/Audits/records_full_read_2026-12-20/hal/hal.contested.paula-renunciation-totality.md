Sentences read: 9 | supported+fair: 6 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 4 | held: 0

# hal.contested.paula-renunciation-totality

## Changes
- `held_against[0]`. OLD: "the account belongs to the epitaph genre, whose conventions include idealizing amplification - and total-renunciation is precisely the ideal the genre exists to praise". NEW: "the account is Jerome's own memorial praise of her, which he calls a monument to her memory; he must assure readers that he adds and exaggerates nothing, against critics who say he draws on his imagination - and total renunciation is precisely the ideal such praise exists to hold up". Class: rests on an unvendored scholarly genre claim (no vendored text sets out the conventions of an "epitaph genre"; the word "epitaph" in this edition stands only in the editor's headnote, line 20807, about the tomb inscription). Kept in the form the letter supports. Passages: cic/texts/npnf206_jerome-principal-works.xml, lines 21414-21420, Ep. 108 sec. 15: "I call God to witness that I am no flatterer. I add nothing. I exaggerate nothing. On the contrary I tone down much that I may not appear to relate incredibilities. My carping critics must not insinuate that I am drawing on my imagination"; lines 22190-22192, sec. 34: "In this letter 'I have built' to your memory 'a monument more lasting than bronze'".
- `concedes`. OLD: "is widely accepted and materially evidenced by what she built." NEW: "is told throughout Ep. 108 and denied by no other teller." Class: unsupported (no vendored text gives a consensus or any material evidence; what she built is known only from Ep. 108). Limit tested: Palladius chs. 36 and 41 say nothing of her money; no other hal edition speaks of it.
- `concedes`. OLD: "fact versus the genre's perfect ideal." NEW: "fact versus the perfect ideal such praise holds up." Follows from the first change.
- `use_note.means`. OLD: "... contested, since it rests on an epitaph genre that idealizes by design." NEW: "... contested, since it rests on Jerome's memorial praise of her, which holds up that very ideal." Class: stretch, same genre claim.
- `sources[0].locus` given exact lines for secs. 15 and 34.
- `use_note.status` reviewed to provisional.
- Body cut (below).

## Checked and left as it is
- `claim` (as Ep. 108 presents it): sec. 5, lines 20936-20947: "all the riches of which she spent upon the poor ... So lavish was her charity that she robbed her children ... she was leaving to them a better inheritance in the mercy of Christ"; sec. 15, lines 21457-21483: "she borrowed money at interest ... died leaving her daughter overwhelmed with a mass of debt"; sec. 31, lines 22142-22152: "Paula has left not a single penny to her daughter ... Paula has kept nothing for herself." Fair. Note: sec. 6, lines 20993-20994, also says "Before setting out she gave them all that she had", which sits uneasily with "robbed her children"; the claim follows sec. 5 and the letter itself holds both.
- `held_against[1]`: two decades (sec. 35, lines 22236-22237, "twenty years at Bethlehem"), monasteries (sec. 20, lines 21696-21698), guest house for travellers (sec. 14, lines 21408-21410), charity (sec. 15). Supported. "cannot be checked against any independent record": true; see the limit test above.
- "enormous senatorial fortune": the Gracchi and Scipios lineage, sec. 1 (line 20815) and the "formerly wealthy house", sec. 5. Fair.
- `not_for` lines: consistent.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Carried from Doc_02 sections 1.2/6 and Doc_05's construction notes. Voice
consequence: the voice may say she gave until her household called her
poorer than those she fed, and that she built everything the community had
- both attested; it must not assert the ledger-level totality as fact.
Canon cell F5-T: the money-and-poverty question is answered honestly only
with this contest inside it.
```

## Not settled
- Dates: `use_note.years` 382-404 rests on the standard chronology; kept.
- `claim` still fails readability (FK 10.2, FRE 50.5); it was failing at the base, is unchanged, and sits inside the world's readability waiver. I did not restyle it because nothing in it is wrong.

## Round 1 review fixes
- Finding 3 (part 13), applied as worded. `held_against[0]`: old "he must assure readers that he adds and exaggerates nothing, against critics who say he draws on his imagination"; new "he assures readers that he adds and exaggerates nothing, so that carping critics may not say he draws on his imagination". Passage: cic/texts/npnf206_jerome-principal-works.xml, lines 21414-21419 (Ep. 108 sec. 15): "I call God to witness that I am no flatterer. I add nothing. I exaggerate nothing. ... My carping critics must not insinuate that I am drawing on my imagination". He heads off a charge; he does not report one.
- Finding 4 (part 13), applied as worded (the review marks it optional; applied because shared matter 6 requires sec. 6's "she gave them all that she had" to stand beside sec. 5's "robbed her children" wherever a record tells the children's inheritance, and this record's claim does). New `held_against[2]`: "the same letter also says that before she sailed she gave her children all that she had". Passage: same file, lines 20993-20994 (Ep. 108 sec. 6, which opens at 20949): "Before setting out she gave them all that she had, disinheriting herself upon earth". Sec. 5 (opens 20931), lines 20944-20947: "So lavish was her charity that she robbed her children; ... she was leaving to them a better inheritance in the mercy of Christ".
- `sources[0].locus`: two clauses added inside the existing Ep. 108 entry (no new entry): sec. 5, lines 20944-20947, and sec. 6, lines 20993-20994. Printed and checked.
- Shared matter 6 also checked: "two decades" in held_against[1] agrees with "twenty years at Bethlehem" (sec. 35, 22236-22237); "died owing money borrowed for others' needs" stands on sec. 15 (21457 "she borrowed money", 21481 "a mass of debt"). No change.
- No body (already empty). No `sources` entry added or removed.
