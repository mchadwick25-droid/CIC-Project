# ijc.contested.office-holder-scope

Sentences read: 11 | supported+fair: 8 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 0 | changed: 3 | held: 0

## Changes

1. `held_against[1]`. OLD: The one direct congregational glimpse (the 386 vigil, through Augustine's eyes) shows ordinary people as participants in an office-holders' contest - it cannot carry the weight of their whole religious lives. NEW: The most direct congregational glimpses (the 386 standoff in Milan, told by Ambrose himself, by Augustine, who saw it, and later by Paulinus) show ordinary people as participants in an office-holders' contest - they cannot carry the weight of their whole religious lives. Class: false limit ("the one ... through Augustine's eyes"; Ambrose and Paulinus tell it too, per the world's ruling of entries 57-59). Passages: cic/texts/npnf101_augustine-confessions-letters.xml, Confessions IX.7, lines 13764-13772 ("the pious people kept guard in the church, prepared to die with their bishop"); cic/texts/npnf210_ambrose-select-works-letters.xml, Ep. XX.3-5, lines 41466-41500 ("the people clamoured against it ... a certain Castulus ... had been seized by the people"); cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt, Vita 13, lines 3610-3625 ("did not at all prevent the Catholic people from entering the church").
2. `held_against[2]`. OLD: ...is precisely what an office-holding record does not preserve. NEW: ...is largely what an office-holding record does not preserve; where it does show it, as in the Milan people's resistance of 386, a bishop tells it. Class: false limit (the Milan people's resistance to a law is told). Passage: Sermo contra Auxentium 24, npnf210 lines 42450-42468 ("giving bloody laws with his mouth, writing them with his hand, and thinking that the law can order a faith"), with Ep. XX.3-5 above.
3. `use_note.means`. OLD: ...we wrote nothing of their lives, so this stays open. NEW: ...we wrote little of their own lives, so this stays open. Class: false limit (Augustine and Ambrose write of the people's guard, hymns and resistance). Same passages. `use_note.status` set from reviewed to provisional.
4. `sources`: Augustine locus no longer says "the one attested congregational interior" and gives exact lines; new entries for ijc.source.ambrose-epistles (license public-domain, copied from the 19 existing entries), ijc.source.ambrose-sermo-contra-auxentium (public-domain, copied from 7 entries) and ijc.source.paulinus-vita-ambrosii (referenced-only, copied from its 5 entries). All three source records are kind vendored; this record is etic.

## Checked and left as it is

- `claim`: the contested position.
- `held_against[0]`: every voice a bishop, emperor, court or circle; no ordinary believer's own testimony. Augustine in 386 was a teacher of rhetoric at Milan and writes as a bishop later; Paulinus was Ambrose's secretary; Ammianus is a soldier-historian and no believer. Fair.
- `concedes`: fair.
- `not_for`: bars a general claim about reception; fair.

## Held claims

None.

## Confidence

None.

## Not settled

- Dates: "386" in `held_against[1]` and `held_against[2]`, and `use_note.years` 312-451, rest on the standard chronology; left as they are.
- `use_note.means` reads at FK 13.2 (it did before; the regate does not grade it). It must stay one sentence.

## Removed body (verbatim)

```
The world's central honest limit made a first-class record - the ijc
counterpart of Alexandria's ecology-wide-primacy claim, and the guard
against the exact institution-misattribution failure mode the
verification discipline names: a real, sourced fact about office-holders
silently widened to the whole community. Grounded in Step 0 SS4.2's
binding skew disclosure, Doc_02 SS6, and Doc_05 SS1-2's honestly-thin
finding. Every F5 record and honest_limit in this world points here.
canon_cells: F5-I (walk me through an ordinary day among your people -
the answer must carry this limit or it is not honest) and F5-E (how do historians even
know about daily life like yours) - this record answers
both questions.
```

## Round 1 review fixes

Review part 11, findings B3 (blocking, false limit) and N2 (non-blocking). Both applied as worded.

- B3, `concedes`. Old: "the record's silence about their interior lives is a fact about transmission, not about them." New: "the record's near-silence about their interior lives is a fact about transmission, not about them." Passage: `cic/texts/npnf101_augustine-confessions-letters.xml` lines 13766-13772 (Confessions IX.7, inside the licensed Book 9 ch. 7): "The pious people kept guard in the church, prepared to die with their bishop ... There my mother, Thy handmaid, bearing a chief part of those cares and watchings, lived in prayer ... hymns and psalms should be sung, lest the people should pine away in the tediousness of sorrow". This also matches the record's own `use_note.means` ("we wrote little of their own lives") and the world shape ("silence" becomes "near-silence").
- N2, `held_against[2]`. Old: "where it does show it, as in the Milan people's resistance of 386, a bishop tells it". New: "where it does show it, as in the Milan people's resistance of 386, a bishop or a bishop's own circle tells it". Passage: `cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 3610-3622 (Vita 13): the soldiers "did not at all prevent the Catholic people from entering the church" and "with the people likewise acclaimed the Catholic faith". Paulinus was no bishop; the Life's own title, line 43 and line 2824, "A PAULINO EIUS NOTARIO", places him in Ambrose's circle.
- No `sources` entry added or removed. `use_note.status` was already `provisional`.
