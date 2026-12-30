# hal.dw.apostolic: full read

Sentences read: 19 | supported+fair: 14 | stretch: 2 | unsupported: 3 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 5 | held: 1

Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless another file is named.

## Changes

1. `text`, sentences 1-2. OLD: "Some of our practices went back to the apostles, and some were new. Our baptism, our eucharist, and our scriptures came from the whole church." NEW: "Some of our practices we held to be apostolic, and some were new. We kept one Lent fast a year by the tradition of the apostles, and the whole world kept it with us." Class: unsupported (no registered passage says baptism, eucharist or scripture came from the apostles or the whole church; this was also the open OG-20 item). Passage that decides it: Ep. 41 (To Marcella) sec. 3, lines 8318-8331: "We, according to the apostolic tradition (in which the whole world is at one with us), fast through one Lent yearly". Ep. 41 is registered under `hal.source.jerome-marcella-letters` (letters 40-44). New `sources` entry added for it.
2. `positions[0]`. OLD: "the common sacraments and scriptures are received as apostolic inheritance". NEW: "the one Lent fast a year was kept as the apostles' tradition, with the whole church". Class: unsupported (same claim). Passage: as in change 1.
3. `use_note.means`. OLD: "This witness holds that the community received its sacraments and scriptures as apostolic but defended its new ascetic life from scripture's patterns, admitting its novelty." NEW: "This witness holds that we kept the Lent fast as the apostles' way, argued for our new life from scripture, and owned that it was new." Class: unsupported (same claim). Passage: as in change 1; Ep. 127 sec. 5 for the novelty.
4. `text`, sentence "We said that what the monks were doing was what scripture had always pointed toward." NEW: "We said that scripture had set the first examples of the life our monks lived." Class: stretch (universal "always"). Passage: Ep. 22 sec. 36, lines 6722-6731: "Paul introduced this way of life; Antony made it famous, and—to go farther back still—John the Baptist set the first example of it. The prophet Jeremiah describes one such". Ep. 22 sec. 21, lines 6069-6072: "Elijah lived a virgin life, so also did Elisha and many of the sons of the prophets."
5. `tensions[0]`. OLD: "contemporaries inside the church contested whether the ascetic ranking of life went beyond scripture - the world's own allies flinched at its harshest defense". NEW: "some readers in the church took offense at the books that set virginity above marriage. Friends were among them. Our own allies flinched at our hardest defense". Class: stretch / unsupported specific ("went beyond scripture" is in no registered passage; OG-20 open item). Passage: Rufinus, Apology to Apronianus (npnf203, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`), Book II sec. 38, lines 50530-50540: "You remember what you did when I had sent my books against Jovinian to Rome, and when some persons understood them in a different sense ... They were read by a great many people, and almost every one was offended by them, you yourself, as was believed, amongst them. Did you not on that occasion withdraw from circulation the copies ... and send them ... to me"; sec. 39, lines 50566-50570: "You yourself in the books you published against Jovinian ... declare marriage to be so disgraceful a state that its stain cannot even be washed away by the blood of martyrdom"; sec. 44, lines 50742-50748 (Pammachius withdrew the books and sent them back to the author). These also now carry the existing text sentences "Our own friends pushed back at the time. Some said we had set virginity too far above marriage. We answered them at length", which had rested on the unregistered Ep. 48. New `sources` entry `hal.source.rufinus-apology` added (Book II secs. 38-39, 44). Rufinus's account is hostile and is put in Jerome's mouth as the reply Rufinus says he should have made; the facts it states (offense at Rome, the copies withdrawn and returned, Jerome's defense) are stated as known.

Also: `sources` locus of `hal.source.jerome-ep22` now names what sec. 36 carries; `hal.source.jerome-against-jovinianus` locus adds Book II (the rich young man, lines 37957-37963: "If thou wilt be perfect, go and sell all that thou hast").

## Checked and left as it is
- "But our own special way of life was new within living memory, and we knew it." and "People could remember when no highborn lady in Rome dared call herself a nun." Ep. 127 sec. 5, lines 26084-26087: "In those days no highborn lady at Rome had made profession of the monastic life, or had ventured ... publicly to call herself a nun"; Antony "then still alive" (26091). Supported.
- "We argued from the patterns in scripture: the prophets' hard simplicity, John the Baptist, the advice to the rich young man, Paul on staying single." Ep. 22 sec. 21 (6069-6080: Elijah, Elisha, Jeremiah; "The apostle gives the same counsel"); sec. 36 (John the Baptist); Against Jovinianus Book II (37957-37963). Supported.
- "We did not claim an unbroken line from the apostles." Limit tested. Searched npnf206 registered divisions for "apostolic tradition", "from the apostles", "handed down by the apostles"; only Ep. 41 sec. 3 (Lent) and unregistered passages hit. De Viris Illustribus ch. XI (npnf203 lines 39643-39652, registered `hal.source.jerome-de-viris`) says the first church at Alexandria "was such as now the monks desire to imitate" and that Philo called their dwellings monasteries: that is a pattern to imitate, not a claimed line of descent. Ep. 22 sec. 36 names Paul and Antony as founders of the hermit life. The limit holds.
- "That way of life meant monasteries, vowed virgins, widows in rough dress, and fortunes given away." Fair synthesis across Ep. 22, Ep. 108 sec. 15 (rough goat's hair, giving), Ep. 127.
- "and the argument was real on both sides." Fair synthesis of Rufinus Bk II secs. 38-39 (the offense, the withdrawn books, Jerome's defense).
- `positions[1]`, `not_for` lines: fair.

## Held claims
- "Our baptism, our eucharist, and our scriptures came from the whole church." Searched npnf206 (Epp. 22, 41, 107, 108, 125, 127, Against Jovinianus, Against the Pelagians, prefaces), npnf203 (both Apologies, De Viris) for "apostolic", "tradition", "baptism", "eucharist" with "apostles". No registered passage says this. A registered passage of Jerome tracing baptism or the eucharist to the apostles would be needed.

## Confidence
None.

## Removed body (verbatim)
```
The novelty admission is Ep. 127 sec. 5's own
testimony ('In those days no highborn lady at Rome had made profession of
the monastic life' - verified verbatim in the vendored text) - an
unusually honest evidential asset: the world dates its own practice's
newness. hal.source.jerome-ep127 is named in sources[] for this claim.
```

## Not settled
- `positions[1]` keeps its pre-existing readability failure (FK 15.1, FRE 24.4); not changed because its content is sound.
- The world file lists a source record for Ep. 48 as waiting on the project lead. The friends' objection now rests on Rufinus's registered Apology instead; the lead may still want Ep. 48 registered as Jerome's own account.
- `use_note.status` set from reviewed to provisional.

## Round 1 review fixes

Review file: `hal_full_read_review_round1_part1_2026-12-20.md` unless another part is named. Where these entries differ from the sections above, these are later and stand.

1. Part 1 finding 6, `tensions[0]`. Applied as worded. OLD: "some readers in the church took offense at the books that set virginity above marriage. Friends were among them. Our own allies flinched at our hardest defense". NEW: "Rufinus tells that many readers took offense at the books against Jovinian, and that a friend sent them back to Jerome. Jerome wrote a defense of them". Passages: Rufinus, Apology Book II sec. 38, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 50534-50540: "They were read by a great many people, and almost every one was offended by them ... Did you not on that occasion withdraw from circulation the copies"; sec. 44, lines 50742-50748: "he sent the books back to the author". Jerome's own word for the defense: Preface to the Commentary on Jeremiah, `cic/texts/npnf206_jerome-principal-works.xml`, lines 47917-47924: "Let him read the Apology for the same work which was directed against his master, and was received by Rome with acclamation many years ago".
2. Part 1 finding 6, `text`. Same fault (a hostile teller voiced flatly as ours), fixed in our own words because the review worded only the tension. OLD: "Our own friends pushed back at the time. Some said we had set virginity too far above marriage. We answered them at length, and the argument was real on both sides." NEW: "Rufinus tells that many readers took offense at our scholar's books against Jovinian, and that a friend sent them back to him. Some said we had set virginity too far above marriage. Our scholar wrote a defense of the books, and the argument was real on both sides." Passages as in 1; for "too far above marriage", Rufinus Book II sec. 39, lines 50566-50570 ("declare marriage to be so disgraceful a state"), and Jerome's Jeremiah preface, 47903-47905 ("he (Jovinianus) laments that virginity is preferred to marriage").
3. Part 1 finding 6, `sources`. New entry `hal.source.vulgate-prefaces`, "Preface to the Commentary on Jeremiah, Book I (Jerome's Apology for the work against Jovinian)", so that the defense stands on Jerome's own registered words (div vii.iv.ix, inside the source record's vii.ii-vii.iv). The Rufinus locus now says "Rufinus tells of".
4. Part 1 finding 7, `text`. Applied as worded. OLD: "We said that scripture had set the first examples of the life our monks lived." NEW: "We said that scripture had set the first examples of the virgin life and the hermit's life." Passages: Ep. 22 sec. 21, `cic/texts/npnf206_jerome-principal-works.xml`, lines 6069-6070 ("Elijah lived a virgin life, so also did Elisha"); sec. 36, lines 6723-6728 ("the third class, called anchorites ... John the Baptist set the first example of it").

Left for the project lead: Ep. 48 as Jerome's own account of the friends' objection (not registered).
