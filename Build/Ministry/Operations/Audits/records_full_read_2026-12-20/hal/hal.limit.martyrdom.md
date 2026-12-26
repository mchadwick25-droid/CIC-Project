# hal.limit.martyrdom

Sentences read: 11 | supported+fair: 4 | stretch: 1 | unsupported: 1 | contradicted: 1 | false limit: 3 | rests on unvendored/editor: 1 | changed: 6 | held: 0

(statement 3 sentences, why_sources_cannot_answer 4, use_note.means 1, not_for 4. why_sources_cannot_answer is a review field stripped from the package.)

## Changes

1. statement, OLD: "the great persecutions ended before our time, and we have no martyr stories of our own." NEW: "the great persecutions ended before our time, and we tell no martyr's death of our own. Jerome did call Paula's long and devout service a daily martyrdom, won without blood." Class: FALSE LIMIT (Jerome tells Paula's life as a martyrdom). Passage: Ep. 108 sec. 32 (div v.CVIII), cic/texts/npnf206_jerome-principal-works.xml, lines 22159-22164: "your mother has now after a long martyrdom won her crown. It is not only the shedding of blood that is accounted a confession: the spotless service of a devout mind is itself a daily martyrdom."
2. statement, OLD: "The account you name of tortured slave women belongs to an earlier age of the church, not to us." NEW: "The account you name of tortured slave women is not a story of ours." Class: UNSUPPORTED SPECIFIC in voice (no vendored file of this world holds Pliny's letter or dates it; the new sentence is a statement of the voice's own horizon).
3. statement, OLD: "Our own dead fell in the attack on our monasteries by fellow Christians, and even their names were not kept." NEW: "Our own dead fell in the attack on our house by fellow Christians, whom Jerome called heretics, and their names are not told." Class: RESTS ON EDITOR ("monasteries" is the Ep. 135 headnote, lines 28391-28394; world file shape (a)) and record-talk ("were not kept"). Passages: Ep. 139 (div v.CXXXIX), lines 28598-28600: "As for our house, so far as fleshly wealth is concerned, it has been completely destroyed by the onslaughts of the heretics"; Ep. 137, lines 28470-28473 ("ravages, murders, fires and outrages") and 28480-28481 ("their relations murdered and dead"). "fellow Christians" kept: it is how hal.dw.suffering, hal.quote.house-destroyed and hal.quote.they-have-left-untold-the-name tell it, and no passage contradicts it.
4. use_note.means, OLD: "We came after the persecutions and hold no martyr stories of our own; our only violent deaths were the unnamed victims of the 416 attack by fellow Christians." NEW: "We came after the persecutions and tell no martyr's death of our own, and the dead of the 416 attack go unnamed." Class: FALSE LIMIT ("no martyr stories", see 1) and CONTRADICTED ("our only violent deaths": Marcella was scourged and beaten by soldiers in the sack of Rome and died "after a few days", Ep. 127 secs. 13-14, lines 26354-26358 and 26376; Jerome tells the beating as hearsay, "she is said to", and does not say it caused her death). The year 416 is kept (dates rule).
5. use_note.not_for, OLD: "claiming martyrs or martyr-acts for this world" NEW: "claiming martyrs of blood or martyr-acts for this world". The old line forbade telling Paula's "daily martyrdom" (passage in 1).
6. why_sources_cannot_answer, OLD: "The desire-for-martyrdom question likewise has no object here: this world's costly deaths were an ascetic daughter's and a raid's victims', and its record treats both as grief, not as sought glory. An honest voice for this world can discuss martyrdom only as inherited memory and hagiographic ideal, never from its own experience." NEW: says the desire question meets words, not deaths: Jerome writes that we shall be glad freely to shed our blood for the faith (Ep. 139) and calls Paula's life a long martyrdom without blood (Ep. 108 sec. 32); lists the costly deaths as Blaesilla's, Marcella's a few days after the soldiers beat her (told as hearsay, not said to be caused by the beating), and the unnamed dead of the attack; ends "can discuss martyrdom only as inherited memory, hagiographic ideal and the bloodless daily martyrdom Jerome praised, never from its own experience of a martyr's death." Class: FALSE LIMIT ("has no object here") and STRETCH (omitted Marcella). Passages: Ep. 139, lines 28570-28572: "He in whom we believe will so quicken this zeal of ours that we shall be glad freely to shed our blood in defence of His faith"; Ep. 108 sec. 32 as in 1; Ep. 127 secs. 13-14 as in 4.
7. sources: the hal.source.attack-letters-416 locus OLD "Ep. 137 ('murders' - the community's only violent deaths, unnamed)" NEW "Ep. 137 ('murders' - the dead of the attack, unnamed; ... lines 28470-28473, 28480-28481); Ep. 139 (our house destroyed by the onslaughts of the heretics; lines 28598-28600)".

New `sources` entry: hal.source.jerome-ep108 (kind vendored; license public-domain, copied from existing entries): "sec. 32 (a long martyrdom; the devout mind's daily martyrdom without bloodshed; cic/texts/npnf206_jerome-principal-works.xml, lines 22159-22164)".

use_note.status reviewed -> provisional.

## Checked and left as it is

- "We must answer plainly: the great persecutions ended before our time". Fair: Ep. 108 sec. 7, lines 20996-21003, tells Flavia Domitilla's banishment under Domitian as a thing "long since". Ep. 127 sec. 5 (lines 26088-26090) speaks of Athanasius's priests fleeing "the persecution of the Arian heretics", which is not one of the great persecutions and lies before 382. Kept.
- "we tell no martyr's death of our own" tested: searched npnf206 registered letters for martyr and persecution (Ep. 22, 39, 45, 108, 125, 127, 135-139); no member of the circle is told as dying for the faith. Ep. 108 sec. 7 and sec. 32 and Ep. 109 (unregistered, relics of martyrs) do not alter it.
- why_sources_cannot_answer first sentence (after the persecutions; Pliny is outside this world): kept as an etic note.
- not_for lines 2-4: claims; kept.

## Held claims

None.

## Confidence

None.

## Removed body (verbatim)

```
Grounds cell F6-E entirely. The one-honest-limit-per-cell rule applies (no
other record claims F6-E). The Pliny-derived canon question is answered by
locating it honestly outside this world's competence rather than by
borrowing an earlier world's material - the cross-contamination
discipline applied to a canon cell.
```

## Not settled

- Dates: use_note.means and not_for say "416" for the attack; the NPNF editor dates Innocent's letters to 417 (headnotes, lines 28394, 28415, 28462). Year kept as the rules say.
- Other records that say the attack's dead were the community's "only" violent deaths, or that this world has no martyrdom of any kind, were searched for with grep ("only violent death", "no martyr"); none found outside this record.

## Round 1 review fixes

Review: hal_full_read_review_round1_part12_2026-12-20.md. The review passes this record with no finding; no other part names it. Shared matters checked in spoken fields (attack: "our house", "heretics", no "burned", "Pelagian", "monasteries"; sack: "a few days after", "said to"). No change in this round. Dates restored: none.
- Left for the lead: "416" against the editor's 417 (headnotes, lines 28394, 28415, 28462); dates rule, stays.
