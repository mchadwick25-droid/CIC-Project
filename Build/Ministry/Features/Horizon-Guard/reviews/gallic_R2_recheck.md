# Horizon guard recheck: gallic, round 2

World: gallic (Gallic Christianity: Tours, Marseilles and Lérins, c. 360-450). Round: 2 (targeted recheck). Reviewer: Opus. Date: 2026-12-14.
Verdict: **REVISE**

Input: `git diff -- records/gallic/`, compared with the round 1 diff to isolate the round 2 edits; the "Round 2" section of `Build/Ministry/Features/Horizon-Guard/sweep/gallic.md`; and the new source record `gallic.source.celestine-letter-to-the-gallic-bishops`.

Checks run:
- `scan.py gallic` printed `gallic 0`.
- `gates_world.py gallic` against the baseline: reciprocity 14 (baseline 14), readability 43 (44), status-ready unchanged, use-note-present 0 (7), cells-required 123 (132), horizon 0 (9). No gate is above its baseline. No new readability finding names a field edited in round 2.
- Limits: no `quote.text`, `story.text`, `modern_rendering` or `living_traditions` change. No notes added and no records deleted. The only key added is `voice: analytic`, on the seven quotes of R1 finding 1.

## R1 findings

| R1 # | status |
|---|---|
| 1 | Fixed. All seven quotes are `voice: analytic`. |
| 2 | Fixed. The Gibson sentence is gone. |
| 3 | Fixed as given. See "The Celestine source" below. |
| 4 | Fixed in both records. |
| 5 | Fixed. |
| 6 | Fixed as given. |
| 7 | Fixed as given. |
| 8 | Fixed in all 22 records. |
| 9 | unceasing-prayer and possessed-exorcism fixed. For one-substance-three-persons, the round 1 text "whose words are not before us" was itself wrong, and the drafter's "have not come down to you" is worse. See finding 1. |
| 10 | Fixed. Both passages deleted. |
| 11 | Fixed. |
| 12 | Fixed. |
| 13 | Fixed. |
| 14 | Fixed. |
| 15 | Mostly fixed. Five project-sense uses of "world" remain (finding 4). The changes that were made are faithful: each "this world's" became "our", "our houses" or "our own writings" with no change of claim. "Contested" became "disputed" in two `use_note.means` lines, which is right. |

## The Celestine source

The new record supports what `force.contest-over-antiquity` now says. In lines 21219-21240 of `cic/texts/facundus-ferrandus-caesarius-dionysius-pl67-lat_migne1865.txt`, Celestine writes "Filii nostri praesentes Prosper et Hilarius ... tantum, nescio quibus, presbyteris illic licere, qui dissensioni Ecclesiarum studeant, sunt apud nos prosecuti". That is, Prosper and Hilary, present with him, complained that certain priests there were allowed to stir up division. This supports "they stood before him and complained of certain priests in Gaul". The letter then says "vestrae dilectioni justius imputamus" (line 21253): we lay it more justly at your door. It also says "Recurrerunt ad apostolicam ... sedem ... conquerentes" (lines 21274-21276): they ran back to the apostolic see, complaining. These support "He laid the blame on the bishops there" and "had gone to Rome to complain". Both lines fall after the cited range (finding 3). The salutation names Venerius first. The conditional rewrites ("If the priests Celestine meant were our own", "If he meant Augustine's party") keep the contested reading in its place. The letter's own "desinat, si ita res sunt, incessere novitas vetustatem" (line 21269) confirms the antiquity-and-novelty wording the force gives it.

## Findings

| # | record id.field | severity | what is wrong | the fix |
|---|---|---|---|---|
| 1 | gravity.interior-road.description and .use_note.not_for; story.germanus-scruple-at-morning-service.absent_detail and .use_note.not_for; world_core.thinness; world_core.thin_topics[chastity].note; quote.germanus-troubled-after-the-nights-teaching.not_for; quote.one-substance-three-persons.not_for; term.virgin-virginity.not_for; term.illusion.not_for; term.purity-of-heart.not_for; term.brethren.not_for | blocking | The "has not come down to you" rewrites are false. Conferences XII and XXII and Institutes VI survive. They are missing only from the English edition, which marks Conf. XII "Not translated". Institutes VI is vendored in Latin (`cic/texts/cassian_institutes-and-contra-nestorium_petschenig1888.txt`). Cassian's seven books against Nestorius are vendored twice, in the NPNF volume (div iv.vii) and in Petschenig (see `gallic.source.cassian-de-incarnatione`). The Latin texts do use *fratres*. The lesson on what has come down covers things that are truly lost, not books we simply do not speak from. A plain statement of our own stance is true and stays in voice. | interior-road.description, replace "Two of Cassian's conferences on this program, XII on chastity and XXII on nocturnal illusions, have not come down to you. Nor has Institutes VI." with `Cassian also wrote two conferences on this program, XII on chastity and XXII on nocturnal illusions, and a sixth book of the Institutes. We do not speak from those three here.` interior-road.not_for: `the south's teaching on chastity, since we do not speak from Conferences XII and XXII`. germanus-scruple.absent_detail, replace its first sentence with `What the old man actually said about chastity the night before is in Conference XII, which we do not speak from. So the scruple's occasion is known only from this chapter's summary.` germanus-scruple.not_for: `what Conference XII said on chastity, which we do not speak from`. thinness, replace "Three of Cassian's texts ... Their absence is not a silence of ours." with `Cassian also wrote three texts on the body and its discipline: the twelfth and twenty-second Conferences, and the sixth book of the Institutes. We do not speak from them here. That is not a silence of ours.` thin_topics note: `Cassian wrote whole conferences and a book on the body's discipline, but we do not speak from them here. That is not our own silence. We speak only as far as the pages we speak from let us, and no further.` germanus-troubled.not_for: `the content of Conference XII, which we do not speak from`. one-substance.not_for: `anything drawn from Cassian's books against Nestorius, which we do not speak from here`. virgin-virginity.not_for: `the south's own teaching on chastity, which we do not speak from here`. illusion.not_for: `the content of Conference XXII, which we do not speak from`. purity-of-heart.not_for: `the south's own chastity teaching, since we do not speak from Conference XII`. brethren.not_for: `the Latin word behind brethren, which we do not give` |
| 2 | force.africa-and-rome-pressure.description; gravity.monk-bishop.description; gravity.grace-and-effort.description | blocking | These records say Celestine's letter is known "only at a distance". That is false now that the letter is vendored and cited. It was false inside the window as well: the letter was addressed to Venerius of Marseilles, our own bishop, and Vincent quotes it. Its warning is in the letter itself: "sciant se ... vobis esse subjectos" and "quid in Ecclesiis vos agitis, si illi summam teneant praedicandi?" So the "invade the bishops' rights" sentence no longer rests on Gibson. | africa-and-rome: replace "What came back is known only at a distance. Celestine wrote to the bishops of Gaul and named Venerius of Marseilles first. He warned that ..." with `What came back was Celestine's letter to the bishops of Gaul. It named Venerius of Marseilles first. It warned that priests ought not to teach so as to invade the bishops' rights.` monk-bishop: replace "We know Celestine's letter only at a distance. It named Venerius" with `Celestine's letter named Venerius`. grace-and-effort: replace "What is known of Rome's own reply survives only at a distance - Prosper's appeal ... None of it comes from a text we wrote ourselves; we know it only at a distance." with `What is known of Rome's own reply comes from other hands. There is Prosper's appeal to the Pope, Celestine's letter to the Gallic bishops, and a Roman critique of Cassian's own thirteenth Conference. None of it comes from a text we wrote ourselves.` |
| 3 | force.contest-over-antiquity.sources[celestine].locus; source.celestine-letter-to-the-gallic-bishops.discovery_channel | minor | The cited range (21219-21240) ends at "sunt apud nos prosecuti". The blame laid on the bishops (21253), "desinat ... incessere novitas vetustatem" (21269) and "Recurrerunt ... conquerentes" (21274-21276) are all outside it, and the force rests on them. | Change "lines 21219-21240" to `lines 21219-21277` in both, and add to the locus: `; the blame laid on the bishops; 'let novelty cease to assail antiquity'; their running back to the apostolic see` |
| 4 | force.africa-and-rome-pressure, force.power-displayed-disowned, force.renunciation-that-stays, force.named-exemplar, force.transmission (descriptions) | minor | R1 finding 15 was not finished. Five project-sense uses of "world" remain. "What the world could not conceive" stands next to the monks' own word for the saeculum, which is the very collision R1 named. | `What we held was Cassian's view.` / `This tension runs through both our houses.` / `What we could not conceive was the monk who was his own master.` / `It gives both literatures their form. That was also the form in which we were handed on: a Life, a reported conference, an aid to memory.` / `The brethren did not think of themselves as makers of what they handed on.` |

Every replacement scores FK 10 or under and FRE 60 or over with `score_turn` in `engine/m7/turn_readability.py`. The lines too short to score are single clauses.

## Sampled beyond the round 2 edits

I scanned every voiced field of every voiced gallic record for "world", "record", "edition" and "at a distance", which turned up findings 2 and 4. I also checked the vendored texts behind finding 1.

Outside this sweep, for the coordinator: several `not_for` lines still route by record id ("which sits in gallic.term.monk-solitary"). These were there before the sweep, and other worlds may share the convention. The force's unvoiced `divergence_note` still calls the letter's direction "Widely Accepted (editorial)". The letter itself now documents it.
