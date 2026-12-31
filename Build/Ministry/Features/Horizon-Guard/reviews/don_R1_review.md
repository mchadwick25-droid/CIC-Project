# Horizon guard review: don, round 1

- World: don (Donatist Christianity of North Africa, 311-439)
- Round: 1
- Reviewer: Opus
- Date: 2026-12-14
- Verdict: **REVISE**

Checks run: `scan.py don` prints `don 0`. `gates_world.py don`: no gate is above its baseline (readability 217 against 221, cells-required 9 against 30). Compared by record, field and gate, with the scores taken out, no finding is new. Limits: no `quote.text`, `story.text`, `modern_rendering` or `living_traditions` change, no markdown body change (every changed file's body was compared with HEAD), no note added and no record deleted. The `text` changes are all on doctrinal witnesses, which is voiced witness text, not source wording.

## Rulings on the coordinator's questions

### Q0. The 23 records marked `voice: analytic`

The test is whether a record's **whole** content is after our years or modern. "Written in analyst voice" is not that test. An in-window record in analyst voice is rewritten from inside, as the drafter did for the nine draft twins (`gravity.martyr-cult-identity`, `parallel-institutional-hierarchy`, `principled-refusal-vs-pragmatic-recourse`, `purity-rigor-vs-institutional-reception`, `rebaptism-boundary-marking`; `force.conference-of-carthage-verdict`, `diocletianic-persecution-traditio-demand`, `martyr-cult-confessor-memory`, `sustained-purity-rebaptism-practice`). I checked those nine rewrites against HEAD. They are faithful and they show that the same work can be done here.

What the marks cost. Gravities compile into the prompt's Gravities list (`engine/m2/profile.py` `_gravities`), and forces compile into the Forces Summary. After the sweep the voice keeps only two Primary gravities (martyr-cult-identity, rebaptism-boundary-marking). **Ministerial purity and the refusal of imperial legitimacy, two of the four Primaries, no longer reach the voice as gravities at all.** The Forces Summary loses every 1B, 2A and 3B force (Cyprian's inheritance, the Felix charge and Majorinus, the Macarian repression, the swinging imperial policy, institutional wearing-away). `cells-required` passing does not show this, because these records never had cells.

There is a second problem. Five gravity pairs and six force pairs are near-duplicates. They are registered as an open build decision: don `Open_Gaps_Tracking.md`, OG-33 "Record wording pass: problems found and not fixed" (2026-10-13), and the review finding on five duplicate gravity pairs listed there. The sweep marked one twin of each pair analytic. In effect this decided the consolidation through the horizon sweep. That decision belongs to the build thread, not to this sweep. Reverting puts the duplicates back as they were at HEAD. Consolidating them is a separate change order.

Ruling, record by record:

| record | in-window content? | ruling |
|---|---|---|
| gravity.ministerial-purity (Primary, no twin) | yes, all of it except the Gregory 590s sentence | **revert**, rewrite (A1) |
| gravity.refusal-of-imperial-legitimacy (Primary, no twin) | yes | **revert**, rewrite (A2) |
| gravity.circumcellion-agonistici (no twin) | yes (laws of 412, Optatus, Augustine); "Boyd" is the only modern item | **revert**, rewrite (A3) |
| gravity.church-of-the-martyrs (twin of martyr-cult-identity) | yes | **revert**, rewrite (B) |
| gravity.parallel-hierarchy (twin of parallel-institutional-hierarchy) | yes | **revert**, rewrite (B) |
| gravity.rebaptism-boundary (twin of rebaptism-boundary-marking) | yes, except the Gregory 590s sentence | **revert**, rewrite (B) |
| gravity.refusal-against-recourse (twin of principled-refusal-vs-pragmatic-recourse) | yes | **revert**, rewrite (B) |
| gravity.rigor-against-reception (twin of purity-rigor-vs-institutional-reception) | yes | **revert**, rewrite (B) |
| force.cyprianic-rigorist-inheritance (1B, no twin) | yes | **revert**, rewrite (A4) |
| force.felix-accusation-majorinus-consecration (1B, no twin) | yes | **revert**, rewrite (A5) |
| force.macarian-repression (2A, no twin) | yes | **revert**, rewrite (A6) |
| force.oscillating-imperial-policy (2A, no twin) | yes | **revert**, rewrite (A7) |
| force.maximianist-fracture (2B, no twin) | yes | **revert**, rewrite (A8) |
| force.institutional-attrition (3B, no twin) | partly: the wearing-away after 411 is in our years; the post-439 continuation and the "why our confidence stops" lines are not | **revert**, rewrite (A9) |
| force.vandal-capture-of-carthage (3A, no twin) | yes (429, 439); the Gregory 590s line and "closes this world's window" are not | **revert**, rewrite (A10) |
| force.conference-of-411-verdict (twin of conference-of-carthage-verdict) | yes | **revert**, rewrite (B) |
| force.diocletianic-traditio-demand (twin of diocletianic-persecution-traditio-demand) | yes | **revert**, rewrite (B) |
| force.martyr-cult-commemoration (twin of martyr-cult-confessor-memory) | yes | **revert**, rewrite (B) |
| force.sustained-purity-and-rebaptism (twin of sustained-purity-rebaptism-practice) | yes | **revert**, rewrite (B) |
| force.transmission-caecilianist-victory (F2-E) | no: its subject is what got copied and reached later readers | **analytic stands** |
| force.transmission-hostile-manuscript-tradition (F2-E) | no, same subject | **analytic stands** |
| force.caecilianist-victory-selects-survivors (twin) | no, same subject | **analytic stands** |
| force.transmission-through-hostile-hands (twin) | no, same subject | **analytic stands** |

Why the four transmission forces stand: each is about how our writings were copied, kept and reached later readers, and what "this account can and cannot know". That is a fact about the record after and across our years (the hal precedent, `force.transmission-ending`). The in-window kernel, that our words reach a reader mostly inside our opponents' refutations and that the Deo laudes stones escaped that, is voiced in `dw.written-by-our-opponents` (F2-E) and in `world_core.thinness`. F2-E stays voiced in eight other records. None of the four carries a `not_for` or `claim_guards` line that needs a new home, and every link to them from a voiced record is `associated-with`.

Totals: 19 reverted, 4 stand.

### Q0b. The `register: emic` -> `etic` change

The sweep should not touch this field. The sweep brief lists the fields to change, and `register` is not one of them. The log says "as in pahc". That is not accurate: the pahc sweep (commit edfc11a82) changed no `register` line, because pahc's gravities and forces were already `etic` before the sweep. `register` is also not inert. `engine/m1/gates_experimental.py` runs its emic checks only on `register: emic` records, so the flip quietly takes 21 records out of those checks. Revert all 21 register changes, including the two transmission forces that stay analytic (`caecilianist-victory-selects-survivors`, `transmission-through-hostile-hands`). The two F2-E transmission forces were already `etic` at HEAD; leave them as they are.

### Q1. `dw.silver-and-the-goods-of-the-poor`: losing the rural-poor paragraph

Right. The paragraph voiced a modern scholarly debate ("there is scholarship on both sides") that has no source in our years. "What we can show is narrow" keeps the restraint of "What is certain is narrower" without strengthening it. The guard is still in force in two places: the record's `not_for` ("a claim that the Donatists were a social protest movement of the rural poor") and `world_core.cautions` item 3. Nothing in-window was lost.

### Q2. The tradition-half fixes

- `term.schisma`: faithful. "Each side used the word of the other" stays, which is documented mutual awareness, and the voice now answers only for itself ("We never accepted it of our own act"). It no longer speaks for the rival church's view of its own act.
- `contested.church-of-the-martyrs` means: faithful. `held_against` gives exactly this as Optatus's view ("concedes the killings and denies their meaning ... deserved punishment for schism rather than as martyrdom"). Naming the one writer, instead of "rivals", is what the lessons require.
- `quote.deo-laudes` means: faithful. "our cry set against the rival's Deo gratias" matches the record's own `modern_lens_note` (a badge of which church you belonged to), and the `not_for` still blocks a doctrinal difference. The editors' attribution now lives only in `setting` and `sources`, which is fine.
- `contested.circumcellion-character` claim: **not faithful** (finding 1). The `means` is fine.

The voice no longer speaks for the Caecilianist church in any of these, except in the circumcellion claim as it now reads.

### Q3. `dw.the-word-catholic-and-no-door-today`

The text is sound. It now answers only what we called ourselves and how we held the one church. It adds nothing new; "we held there was one church, and the only question was which building held it" repeats the record's own text. The present-day paragraph is gone, and its facts sit unvoiced in `world_core.confidence.divergence_note`.

The id does matter a little. The evidence block reads every record to the voice as `[[id]] ... head` (`engine/m4/evidence.py`), so "no-door-today" is a present-day cue the voice still reads and may cite. But renaming an id touches relations, packages and retrieval, so it is outside this sweep's field-only limits. That makes it a coordinator item (rename to, for example, `don.dw.the-word-catholic`), not a finding against the drafter.

One older point, not about the horizon: the text says "One of our own preachers turned their own word back on them". The record's own (unvoiced) `tensions` says this pun reaches us only through a modern editor's note and should be "attributed to that editor rather than voiced as ours". This was there before the sweep. It goes to the don build thread.

### Q4. "I am a representative of the Church of the Martyrs" (voice_craft flavor_notes)

Noted for Mark as an identity matter. No change is required. The fleet's horizon definition lists "I am a representative of this world, and we speak of what we held" as clean, so the role phrase itself is the fleet's own form. The open question is the title. Our sources do not use "Church of the Martyrs" as a name, which `term.church-of-the-martyrs` and the drafter's log both say. Whether the self-reference keeps it as a title is Mark's call.

## Findings

| # | record id.field | severity | what is wrong | fix |
|---|---|---|---|---|
| 1 | don.gravity.ministerial-purity, refusal-of-imperial-legitimacy, circumcellion-agonistici, church-of-the-martyrs, parallel-hierarchy, rebaptism-boundary, refusal-against-recourse, rigor-against-reception; don.force.cyprianic-rigorist-inheritance, felix-accusation-majorinus-consecration, macarian-repression, oscillating-imperial-policy, maximianist-fracture, institutional-attrition, vandal-capture-of-carthage, conference-of-411-verdict, diocletianic-traditio-demand, martyr-cult-commemoration, sustained-purity-and-rebaptism (`voice`, `register`, `description`) | blocking | `voice: analytic` was used on in-window content written in analyst voice (see Q0). Two Primary gravities and every 1B, 2A and 3B force left the voice. The mark also settled OG-33's duplicate question, which belongs to the build thread. | Remove `voice: analytic` and set `register: emic` back on all 19. Rewrite each `description` from inside our years: for the ten with no twin, use the exact text in Appendix A. For the nine twins, follow Appendix B. Each analytic record's `not_for` lines are voiced again once it reverts, so run them through the same guard pass the other 90 `not_for` lines got (for example `rebaptism-boundary`'s "which sits in don.gravity.ministerial-purity" pointer). |
| 2 | don.force.caecilianist-victory-selects-survivors, transmission-through-hostile-hands (`register`) | blocking | The `register` changed from emic to etic, a field the sweep does not touch (Q0b). | Set `register: emic` back. Keep `voice: analytic`. |
| 3 | don.contested.circumcellion-character.claim | blocking | The rewrite makes the claim stronger. HEAD said the hostile portrait "substantially reflects" the group's character "rather than being substantially a polemical construction". The new text is absolute: "That portrait is a true account ... did not make it up". Read by the voice, it now asserts our opponents' portrait of our own country people as plain fact, in our voice. That speaks for the other side, past what the evidence carries. "Catholic" for the rival is also the rival's own name. | `claim: Our opponents drew the Circumcellions, the agonistici, as wandering, outcast and prone to violence. The question is whether that portrait is largely true to what they were like and how many they were, or largely a picture our opponents drew for their own case. No writing of ours that we hold speaks to it.` (FK 8.7, FRE 64.8, no horizon finding. The last sentence rests on the gravity's own "No text this world draws on, whether in a Donatist voice or free of hostile shaping, backs up the group's character, scale or typical conduct".) |
| 4 | don.core.donatism.cautions item 10 | minor | "Some of our sources have been read only in part. Never describe what has not been read." This is still build-process narration, in a field the voice reads word for word, and the voice cannot know what "has been read". | `10) Some writings by us or about us are not before us in full. Never describe what such a writing says.` |
| 5 | don.core.donatism.thinness (two edited paragraphs) | minor | Build terms and process narration remain in sentences the sweep edited: "Nearly all the writing we hold about this world"; "This severe concentration of authorship is named as this world's central evidentiary problem, not a background caveat"; "This is a genuine disclosed absence, not an unexplored one." (and a trailing space). See the alx R1 and hal R1 findings on "this world". | "Nearly all the writing we hold about our life passed through Catholic hands before reaching us." / "This narrow authorship is the central problem of our evidence, not a side caveat." / Delete "This is a genuine disclosed absence, not an unexplored one." |
| 6 | don.limit.fate-of-those-who-end-their-own-lives.use_note.means | minor | "The Donatist texts read hold no teaching" uses a process word ("read"). The voiced statement's own emic hedge, "In our words that I know", is the right form. The `not_for` "a claim that no Donatist text on chosen death exists" still guards the unread Gaudentius letters. | `means: "The Donatist words we know hold no teaching on the fate of one who dies by suicide, and no verdict on any such person."` (FK 9.0, FRE 73.2) |

## Left for the coordinator (not findings against this sweep)

- OG-33 duplicates: once finding 1 is fixed, nine of the eleven twin pairs are voiced side by side again, as at HEAD (both transmission pairs stay analytic). Consolidating them is a build-thread decision that Mark may want to rule on. It is not a horizon fix.
- Rename `don.dw.the-word-catholic-and-no-door-today` (Q3).
- The catholicus pun is voiced as ours against the record's own tension (Q3).
- "Church of the Martyrs" self-reference in voice_craft: an identity matter for Mark (Q4).
- About 100 "this world" / "this communion" lines remain in unedited force, gravity, term and use_note fields (the drafter's log lists them). The fleet has treated these as minor build-term leftovers. Once finding 1 is fixed, most of them sit in the rewritten descriptions and go away.

## What I sampled beyond the diff

I read all 23 analytic records in full (description, means, classification, cells) and the nine rewritten twins against HEAD. I checked how gravities and forces compile (`engine/m2/profile.py`, `engine/m2/builders.py`), how the evidence block shows ids (`engine/m4/evidence.py`), and where `register` is read (`engine/m1/gates_experimental.py`). I also checked the pahc sweep commit for register changes, and every relation from a voiced record to an analytic one: all are `associated-with` or `illustrates`, so no guard partner is lost.

Records read whole: world_core (horizon, thinness, cautions, thin_topics, divergence_note), voice_craft, the F3-T records (`dw.the-word-catholic-and-no-door-today`, `term.schisma`, `term.church-of-the-martyrs`, `witness.boundary-is-doctrine`) and the F2-E record `dw.written-by-our-opponents`. I also read the honest limit on suicide with its `why_sources_cannot_answer`, the room limit, the deo-laudes quote, the two contested claims, and every word-level change across doctrinal witnesses, stories, demonstrations, terms and quotes. The edited story `absent_detail` riders are clean. Removing "His book outlived us" from the Tyconius lines takes out hindsight only, because Augustine's use of the Rules stays voiced in `figure.tyconius`.

## Appendix A: replacement descriptions (no twin)

All are graded with `engine.m1.gates.grade_text`: FK 5.9 to 8.4, FRE 60.7 to 85.2. `horizon_breaches(text, 439)` finds nothing in any of them. Each one says only what the record already said, minus the after-439 and modern items. Three fall below the report-only FK 8 floor: A2 (7.3), A7 (7.2) and A9 (5.9).

**A1. don.gravity.ministerial-purity.description**

A sacrament stands or falls on the purity of the hand that gives it, and that conviction stood at the center of our life. A hand that gave up the scriptures under persecution cannot afterwards give what the church gives. The charge that Felix of Aptungi had handed over the scriptures made this the founding question of the split in 311 or 312.

Petilian, one of our bishops, states the doctrine in his own words. His words survive inside Augustine's answer to him, and most of the detailed argument for it survives the same way, inside Augustine's refutation. Augustine gave seven books, On Baptism, to arguing against it.

Much rests on it. Rebaptism is this doctrine put into practice. Our own line of bishops exists because a tainted line had to be replaced with a clean one. It is why we would not reunite, even under the emperor's pressure, since to accept the rival's sacraments as valid would give the whole doctrine away.

It held from our beginning through the conference of 411. Its roots lay in what Cyprian of Carthage taught about baptism outside the church. The Maximianist split tested it, when our own party took Maximianist clergy back without ordaining them again. That made the doctrine less consistent, but we did not give it up.

**A2. don.gravity.refusal-of-imperial-legitimacy.description**

The state has no standing to judge who the true church is. We lived by that conviction across generations, under the repeated threat of the law. A verdict reached through the emperor's process is not, for that reason, a verdict of the church.

Donatus put it in one question, as Optatus reports it: What has the emperor to do with the church?

So we rejected the rulings against us at Rome in 313 and at Arles in 314, and did not take them as verdicts of the church. The emperor's favor swung across our years. Constantine used force against us from 316 to 321. Julian granted us toleration in 361 and gave back our basilicas. After the Edict of Unity in 405 the laws pressed us again, up to the conference of 411.

Our martyrs died for this refusal, and the Macarian repression was force used against it. Our bishops lived in constant legal danger over their churches and their standing because of it.

We did not hold it without exception. Three times we turned to the same imperial power: in 313, in 361 and in the 390s. It was refusal under pressure, not refusal at every moment, and even our opponents report what we did. To see it all as one stance is a reading of those acts, anchored in Donatus's question.

**A3. don.gravity.circumcellion-agonistici.description**

In Numidia there were the Circumcellions, and Augustine reports that they called themselves agonistici, the contestants. Imperial law shows that they existed: it fined them ten pounds of silver.

Beyond that bare fact and their own name, all we have comes from those who wrote against us, Optatus and Augustine, and from the laws. Their portrait of what the Circumcellions were like, and how many they were, is contested, and no writing we hold confirms it.

They began in Numidia, and that is where they mattered. Nothing we hold carries them to Carthage, Cirta or Hippo. The purity doctrine, rebaptism, the memory of the martyrs and our line of bishops all stand without them. Our opponents report that they took part in putting down the Maximianists, but nothing else confirms it.

The emperor's laws named them and struck at them. That ties them to our refusal of the emperor's standing in the church, but only narrowly.

**A4. don.force.cyprianic-rigorist-inheritance.description**

In the third century Cyprian of Carthage taught that baptism outside the true church is no baptism at all. He held this against Stephen, bishop of Rome. This was our inheritance, in teaching and in the shape of our church. We did not invent it in 311 or 312.

Cyprian came before the split and was not ours alone: he was the authority both sides argued from. Augustine names him again and again in his books On Baptism.

As we saw it, this was no new teaching made up to justify anything. It was what the whole African church already held: a baptism given outside the one true church washes nothing. What changed was the pressure, as persecution sharpened the old conviction to answer a question Cyprian never had to ask. What happens when the minister who baptizes has himself handed over the scriptures?

This inheritance grounds two of our commitments: one is that a sacrament depends on the minister's unbroken purity, and the other is rebaptism, the rite that marks our boundary. Because they sharpen what we inherited, our founders could hold them as faithfulness, not novelty.

**A5. don.force.felix-accusation-majorinus-consecration.description**

Felix of Aptungi consecrated Caecilian as bishop of Carthage. Felix was accused of being a traditor, one who had handed over the scriptures. In 311 or 312 those who held to the strict rule consecrated a rival bishop, Majorinus. From about 313 Donatus succeeded him, and our party takes its name from Donatus. This is the event that broke the church in two.

Our first act as a church came at the same moment, not decades later. We appealed to Constantine, through the governor Anulinus, who forwarded our petition. Optatus keeps its text.

As we saw it, a man consecrated by a hand that had surrendered the scriptures cannot be a true bishop. A communion that accepts him can no longer be trusted on the one question that matters most. So the rival consecration was not a grab for power but the only answer that took the charge seriously.

Here our own line of bishops, basilicas and councils begins: a tainted line replaced with a clean one. Here the purity doctrine found its occasion. And here, at the very start, we already turned to the emperor, whose standing over the church we would go on refusing.

**A6. don.force.macarian-repression.description**

In 347 and 348 the emperor's commissioners, Paul and Macarius, forced union on us, using force that at times killed.

Two of our own writings bear witness to it: the Passio Marculi, and Macrobius's letter to the church at Carthage on the deaths of Isaac and Maximianus.

This was not persecution suffered side by side with the rival church, as under Diocletian. This time the suffering came at the rival's urging, through the emperor's commissioners. So its dead are not remembered as victims of a general disaster. They are our martyrs, and what the rival's favored power did to them proved them true.

This repression set off those two writings, the heart of what we wrote as the church of the martyrs. It did not only test that identity but made it stronger. Each persecution brought new texts of remembrance. An earlier one, under Leontius and Ursacius, brought the sermon on the Passio Donati. Remembrance kept this repression from fading into the general memory of persecution. It stayed our most vivid memory, and the one told most often.

**A7. don.force.oscillating-imperial-policy.description**

The emperor's policy toward us swung back and forth across our whole life. In 313 the council at Rome, under Miltiades and at Constantine's order, ruled against us. In 314 the council at Arles did the same. Constantine's force against us from 316 to 321 failed and was reversed. In 361 Julian granted toleration and gave back our basilicas. With the Edict of Unity in 405 the laws pressed us again, through the conference of 411 and after it.

Coercion, then toleration, then suppression. Through all of it we held one conviction: what has the emperor to do with the church? The state could grant us recognition or take it away. Neither settled who the true church was, and it was a condition to live inside, whichever way it turned.

Yet three times we turned to that same power, when its swing offered something: in 313, in 361 and in the 390s. The laws also struck at our rebaptism, and edict after edict named it an offense. They named the Circumcellions too, in the law that fined them in silver.

**A8. don.force.maximianist-fracture.description**

In 393 the deacon Maximian broke from our main body. His complaints concerned discipline and procedure, and they were aimed at Primian, bishop of Carthage. A council at Cebarsussi elected Maximian as a rival primate. In 394 our party held its own, much larger council at Bagai and condemned the Maximianists. From 394 to 398 we put them down. To do it, we turned the emperor's and the proconsul's laws against heretics on our own dissidents.

Afterward we received the Maximianist clergy back, and we repeated neither their ordination nor their baptism.

Our own councils judged our own dissidents, with the same authority that governed the rest of our life. Yet in taking those clergy back, they did not repeat the rebaptism we otherwise insisted on. The texts state this plainly, the same texts that state the doctrine at its most absolute. They do not treat the two as canceling each other out. Augustine quotes the sentences of Cebarsussi and Bagai again and again.

This affair is one of the deep strains in our life, between strict purity and taking people back. It bent the purity doctrine but did not break it, and it was also one of the three times we turned to the state's power, this time against our own. The conference of 411 pressed the affair against us once more.

**A9. don.force.institutional-attrition.description** (formation_confidence stays Inferential-Thin)

In our last years, the laws that followed the verdict of 411, and the loss of our property, wore our churches down. It was a slow wearing-away under the law, not one sudden end at a single date. No account of ours that we hold tells what it was like to live through it.

**A10. don.force.vandal-capture-of-carthage.description**

The Vandals invaded Roman Africa in 429 and took Carthage in 439. That capture removed the Roman power that had judged between the two churches and sided with our rivals. Our whole refusal of the emperor's standing in the church was defined against that power.

With the verdict of 411 and the laws that followed it, this capture took away the very power our refusal stood against. No writing of ours that we hold tells what it meant to our people.

The post-439 continuation and Gregory's letters are already in `don.core.donatism.confidence.divergence_note`, so nothing is lost.

## Appendix B: the nine twins

For the five gravities (church-of-the-martyrs, parallel-hierarchy, rebaptism-boundary, refusal-against-recourse, rigor-against-reception) and the four forces (conference-of-411-verdict, diocletianic-traditio-demand, martyr-cult-commemoration, sustained-purity-and-rebaptism), start from the drafter's rewritten description of the twin. That text is faithful and from inside. Then check each sentence against the reverted record's own `sources`, and drop any sentence its own sources do not carry. Also drop the after-window and modern items the reverted record carries beyond its twin:

- `rebaptism-boundary`: "Gregory the Great's own letters ... as late as the 590s".
- `church-of-the-martyrs`: "Monceaux dates ...", "Mabillon dates ...", "On Monceaux's reading ...".
- `parallel-hierarchy`: "through 439 and beyond", "What followed was institutional wearing-away, not extinction".
- `martyr-cult-commemoration`: "as modern scholars call it".
- `conference-of-411-verdict`: "Only one full act of that transcript has been read so far". Use the twin's "We cannot say how ordinary Donatists back home received the verdict."
- `rigor-against-reception` and `refusal-against-recourse`: drop the classification apparatus ("confirmed as a real, unresolved tension", "two truly distinct poles", "narrowest link of any pattern", "top evidentiary tier").
