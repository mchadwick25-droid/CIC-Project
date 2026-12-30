# witt.story.brussels-martyrs

Sentences read: 35 | supported+fair: 30 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 0 | changed: 4 | held: 0

## Changes
1. `text`, OLD: "It is the only martyr-song we have from his hand, and the only story here in which the movement's teaching cost two people their lives." NEW: "It is the only martyr-song among his hymns. He also wrote to the Christians of Holland, Brabant and Flanders. He praised God that he had lived to see holy martyrs, and he said that his own people had not yet been found worthy to become such an offering to Christ." Class: STRETCH (a ranking over the record inventory, "the only story here"). Passage: Luther's letter XCIII, To the Christians in Holland, Brabant and Flanders, cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 8292-8331: "Christ's two precious gems, Heinrich and Johann in Brussels"; "God be praised to all eternity that we have lived to see holy martyrs. We up here have not yet been esteemed worthy to become such a precious offering to Christ". "Only martyr-song among his hymns": searched cic/texts/luther_hymns_bacon-allen.txt for "martyr"; the only other hit in a hymn is the Te Deum line "The martyrs' noble army raise" (line 3804), which is not a martyr-song.
2. `text`, OLD: "What can be said as documented fact is this:" NEW: "What we can say for certain is this:". Class: record-talk ("documented").
3. `modern_contrast`, OLD: "What this library actually holds is a song, written by a man who was not there, in a register built for singing and memory rather than documentation. That does not make the deaths themselves less real - the burning at Brussels is this library's most solidly documented single event of persecution - but it means the vivid details most likely to move a modern reader are exactly the details the ballad supplies rather than an independent record confirms." NEW: "What we have from Luther's hand is a song and a letter, written by a man who was not there. The song is built for singing and memory rather than for reporting. That does not make the deaths themselves less real. But the vivid details most likely to move a reader today are the details the ballad supplies, not details an independent witness confirms." Classes: FALSE LIMIT (only a song; the letter XCIII is held, Currie lines 8292-8331), STRETCH (ranking "most solidly documented"), record-talk.
4. `use_note.means`, OLD: "... and Luther's ballad about them is the only account we hold of it." NEW: "... and Luther wrote both a ballad and a letter about them." Class: FALSE LIMIT (same letter).
5. `sources`: added witt.source.luther-letters-currie, letter XCIII, lines 8292-8331. `use_note.status` reviewed to provisional.

## Checked and left as it is
- The ballad's quotations and the narrated details (Louvain theologians, "like rocks", monks' garb stripped before the burning, "a cheerful Amen", "Satan's mock and masquerade", "true priests of God's own making"): cic/texts/luther_hymns_bacon-allen.txt, Hymn V, lines 1741-1805, stanzas 1-6, and stanza 8 (two fires) for the order.
- "two young monks": "two youths" (line 1757), "Their monkish garb" (line 1786). Fair.
- `absent_detail` limits ("does not call them 'Augustinian'"; "We cannot check his details against a second witness"): true. The ballad never says Augustinian; only editors' notes do (Currie heading line 8297, v6 line 14034, v4 notes 4877, 8544). Files searched for limits (the editions named by records/witt/source/*.md that are vendored): luther_works-v1/v2/v3/v4/v6, luther_hymns_bacon-allen, luther_bondage-of-the-will_cole1823, luther_table-talk_bell1886, luther_letters-of-martin-luther_currie1908, luther_small-catechism_smith1994, luther_large-catechism_bente-dau1921, melanchthon_apology-augsburg-confession_bente-dau1921, melanchthon_augsburg-confession_anon-pg275, kidd_documents-illustrative-of-the-continental-reformation (source record for the Peace of Augsburg only), luther_werke-kritische-gesamtausgabe-bd-30-abt-3 and corpus-reformatorum_v27 (all under cic/texts/). Searched them for Brussels, Bruxell, Esch, Voes and martyr; Luther's own letter XCIII is the only other account, and it is Luther again, not a second witness.
- `use_note.not_for` lines: true guards.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
```
Quotations are from cic/texts/luther_hymns_bacon-allen.txt, lines 1741-1805 (Hymn V, stanzas 1-6). The two men are named John and Henry, not "Augustinian friars", following the vendored text. Reported ballad speech is framed as the ballad's own voice, never as independent reportage. Gravity links: associated-with G1 (justified by faith alone) and G7 (estate, office and calling).
```

## Not settled
- Dates: `text`, `telling`, `use_note.means` and `divergence_note` give "1 July 1523" / "the first of July, 1523"; this rests on the editor's bracket in Bacon's heading (line 1745, "[July 1, 1523]") and Bacon's introduction (line 697); the hymn's own heading says "in the year MDXXII" (line 1744). "Word ... reached Wittenberg quickly", "Within months" (`text`, `telling`, `tellable_as`) and "within the year" (`text`) rest on the same editors' dating and on Currie's heading "July 1523" for letter XCIII (line 8298). Left as they are.

## Round 1 review fixes

Review: witt_full_read_review_round1_part14_2026-12-20.md.

- Finding 1 (blocking), `modern_contrast`: applied as worded. Old "What we have from Luther's hand is a song and a letter, written by a man who was not there."; new "What we have from Luther's hand is a song, a letter, and a few words in a later writing, all by a man who was not there." Passage: cic/texts/luther_works-v4-selected_various1931.txt, The Burning of Friar Henry in Dithmarschen, lines 8730-8739: "Howbeit John and Henry of Brussels,* the first martyrs of all, became likewise two bright and shining lights through their good death". Added a `sources` entry for it under witt.source.philadelphia-edition-vols-iv, which names that vendored volume.
- Brussels date (world rule: where a record voices the date, give 1523 as later editors date it and the heading's 1522 beside it). `text`: old "On the first of July, 1523, two young monks - one named John, the other Henry - were burned at Brussels."; new "On the first of July, 1523, as later editors date it, two young monks - one named John, the other Henry - were burned at Brussels. The song's own heading gives the year as 1522." `telling`: same addition. `use_note.means`: old "on 1 July 1523, and Luther"; new "on 1 July 1523, as later editors date it, and Luther". The date itself is unchanged. Passage: cic/texts/luther_hymns_bacon-allen.txt, lines 1744-1745, "in the year MDXXII [July 1, 1523]" (the bracket is the editor's).
- Same fault elsewhere (part 2): checked; this record already voiced 1523 and now carries both years, so it agrees with the rule given for the world.
- "Within months" and "within the year" stand on the editors' dating; left for the lead with the dates rule.
- No body text to remove (body already empty).


## Build thread: one source entry taken out for the fleet gate

The fleet gate (`m9:emic-vendored-only`) does not let an emic record cite a source record whose `kind` is `unvendored`. `witt.source.philadelphia-edition-vols-iv` says in its `edition` field that volumes IV and VI are vendored, but its `kind` still reads `unvendored`. Correcting a source record is not in this pass's scope and is listed for the project lead in OG-113. So the entry below was taken out of this record's `sources`. The spoken sentences that rest on the passage are unchanged and true to it; the passage is in the vendored file named. When the source record is corrected, the entry can go back.

```text
- source_id: witt.source.philadelphia-edition-vols-iv
  locus: >-
    The Burning of Friar Henry in Dithmarschen: John and Henry of Brussels, "the first martyrs of all,"
    named beside Henry Zutphen (cic/texts/luther_works-v4-selected_various1931.txt, lines 8730-8739)
  license: public-domain
```
