# witt: guard-text cleanup (C+), review round 1

- World: witt
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: `git diff HEAD -- records/witt/` (159 `use_note.not_for` lines rewritten across 121 records; 117 entries added to `retrieval.prefer_instead`; one voiced force description) and the "Guard text cleanup (C+)" log in `Build/Ministry/Features/Horizon-Guard/sweep/witt.md`.
- Verdict: **REVISE** (four findings; finding 1 is blocking)

## Checks run

1. **Mechanical check.** `guard_check.py HEAD witt`: 159 changed guard lines, 0 to look at. All 159 changed `not_for` lines were then read against the lines they replace. The coordinator's restored "directly" (contested.theses-door-posting) is in place. Finding 1 removes that line all the same, because it is a pure redirect.
2. **Nothing else changed.** Each of the 122 files was compared against HEAD after parsing. The body is unchanged. Every key other than `use_note.not_for`, `claim_guards` and `retrieval.prefer_instead` is unchanged, except `witt.force.popular-insurrectionary-force` `description`. The log records that change, and it is accepted ("six checked passages sit in their own quote records" became "We give six passages from them"). Every file parses as YAML.
3. **How the guard text is read.** `engine/m2/builders.py` `_guard_section` pools every non-analytic record's `not_for` lines into one world-level list. That list is headed "Our record is never a ground for:" and has no record attribution. None of the 122 changed records is analytic. So every `not_for` line in witt is read by the voice as a limit on the whole world, not on one record.
4. **Redirect targets.** Every id in the 117 new `prefer_instead` entries resolves to an existing, voiced witt record. None uses a guard phrase. Pointers on gravity and contested_claim records were dropped with no home, because those records have no `retrieval` block. Their targets are term, story or quote records with their own `retrieve_when`, or the contested and gravity records the voice already holds. **Accepted.**
5. **The "(retrieve <id>)" wording.** This form is already the fleet's: HEAD holds 254 such entries in alx, gallic and witt, against 121 in the " - retrieve" form. `gate_retrieval_negatives_structured` asks only that no entry match `GUARD_MARKERS`, and none does. `engine/m4/evidence.py` `prefer_instead_condition` (working tree) strips any "retrieve ..." tail and any record id before matching. `pytest engine/m4/tests/test_evidence.py -k prefer_instead`: 7 passed. The wording is sound. What some entries say is not: see findings 2 and 3.
6. **Scans and gates.** `scan.py witt` prints `witt 0 {}`. `gates_world.py witt` reports readability 91 and cells-required 46, against the baseline's 98 and 50. Horizon falls from 19 to 0. No gate is above the baseline, and no finding is new. In particular, there are no retrieval-negatives-structured or use-note-shape findings.

## Findings

### 1. Pure redirects left in `not_for` now read as world-level bans on the world's own teaching (blocking: the guard is wider)

Brief rule 2 says a line whose only job is "for this, use that other record" moves to `prefer_instead` and is **deleted** from `not_for`. The drafter moved 117 pointers, but in 135 lines left the bare topic behind in `not_for`. At HEAD, "the claim that every Christian is a priest, which sits in witt.term.we-are-all-priests" read in the pooled list as a routing note. Now the voice's guard section includes these lines, among others:

```
Our record is never a ground for:
- the claim that every Christian is a priest
- Christ's unique role
- faith itself as trust
- the definition of the Church
- the Supper's whole doctrine of presence
- the doctrine of prayer
- the dated letter to Albrecht, which is directly attested
- the prescribed program itself, which is attested
- purgatory
```

These lines now bar this world's own core teaching, everywhere. That is the widening the brief forbids, and it would make the Representative go hollow on its central convictions. The 24 changed lines that carry a real limit stay, because they still read true as world-level limits. They are every changed line not listed below, for example "the prescription as proof of practice", "Walter's letter as unmediated eyewitness testimony" and "the hammer-and-door posting as settled fact, which is contested". Every other changed line is a pure redirect.

**Fix: delete each of these 135 `use_note.not_for` lines.** Their redirect already sits in `prefer_instead` (or, on gravity and contested records, needs no home; see check 4). A record may be left with fewer `not_for` lines or none; the schema allows it. `witt.term.death`, for example, keeps "death as an end faced by private inner resolve, or burial as private grief" and loses "purgatory".

- `witt.contested.household-catechism-reception`:
  - `the prescribed program itself, which is attested`

- `witt.contested.justification-accounted-and-made`:
  - `the word's general meaning`

- `witt.contested.theses-door-posting`:
  - `the dated letter to Albrecht, which is directly attested`

- `witt.contested.two-governments-historical-scope`:
  - `the church-and-civil distinction itself, which is attested`

- `witt.dw.a-confession-answered-not-a-vote`:
  - `the confession's own signing story`

- `witt.dw.a-death-begun-that-a-child-receives`:
  - `the full judgment article with its endless-torment clause`

- `witt.dw.a-narrow-word-plainly-spoken`:
  - `the resurrection-and-end-of-the-world answer`

- `witt.dw.born-in-sin-fed-at-the-table`:
  - `the infant-baptism teaching`

- `witt.dw.cold-and-careless-among-us`:
  - `the open question of whether the catechism program was received`

- `witt.dw.how-the-promise-reached-us`:
  - `the teaching on who Christ is and what he did`

- `witt.dw.nothing-against-scripture-or-the-church-catholic`:
  - `the definition of the Church`

- `witt.dw.one-holy-church-forever`:
  - `the claim that our teaching departs from neither Scripture nor the ancient Church`

- `witt.dw.scripture-judges-every-other-voice`:
  - `how the Word reached us through preaching and print`

- `witt.dw.the-poor-man-at-the-door`:
  - `the full verbatim warning`

- `witt.dw.true-priests-of-gods-own-making`:
  - `the event itself as told`

- `witt.dw.truly-god-and-truly-man`:
  - `how we knew of Christ and the resurrection`

- `witt.gravity.bodily-presence`:
  - `the doctrine's own wording as a term`
  - `the teaching on sacraments in general`

- `witt.gravity.embattled-christendom`:
  - `the devil's personal reality as a term`
  - `the pope or the Turk as named enemies in their own right`

- `witt.gravity.estate-office-and-calling`:
  - `the household catechism as a teaching mechanism`

- `witt.gravity.german-for-the-people`:
  - `the hymn's own definition in the world`

- `witt.gravity.hearers-and-repeaters-of-words`:
  - `the household catechism's prescribed form`
  - `our own admission of thin evidence on practice`

- `witt.gravity.household-catechism`:
  - `a typical household's routine`
  - `Luther's own table`
  - `the definitions of the catechism and the household`

- `witt.gravity.justified-by-faith-alone`:
  - `the contest over 'accounted' and 'made'`
  - `the certainty of conscience`

- `witt.gravity.must-and-free`:
  - `the term's definition`
  - `the return to Wittenberg as narrative`

- `witt.gravity.promise-and-sign`:
  - `the presence doctrine at the Supper`
  - `confession's mechanics`

- `witt.gravity.terrified-and-comforted-conscience`:
  - `the term definitions`

- `witt.gravity.the-word`:
  - `the term-level definitions`

- `witt.gravity.two-governments`:
  - `the term-level definition`

- `witt.gravity.vows-chastity-and-marriage`:
  - `the term-level argument on vows`

- `witt.limit.no-outsider-witness`:
  - `the world's own self-definition of the Church`

- `witt.quote.article-ii-of-original-sin`:
  - `the infant-baptism teaching and the Anabaptist condemnation`

- `witt.quote.article-ix-of-baptism`:
  - `the household catechism's daily-drowning teaching on baptism, not in this article`
  - `the inborn-sin doctrine behind the article`

- `witt.quote.christs-return-to-judgment`:
  - `the one-way and outsiders answer in the world's voice`

- `witt.quote.congregation-of-saints`:
  - `the claim that our own teaching departs from neither Scripture nor the Church Catholic`
  - `the boundary with the cities who read the Supper differently, and Marburg`

- `witt.quote.nothing-that-varies`:
  - `the definition of what a church is`
  - `the Article XXI summary that our doctrine varies from neither Scripture, the Church Catholic, nor Rome's writers, which is a separate passage`

- `witt.quote.the-poor-man-who-comes-to-you`:
  - `the marriage-as-estate material`

- `witt.quote.the-sword-is-at-your-throats`:
  - `what Luther told the rulers to do once the peasants were in arms`

- `witt.quote.you-too-must-have-a-care`:
  - `the rebuke of the peasants itself`

- `witt.quote.your-own-judges`:
  - `the princes' share of the blame`

- `witt.story.augsburg-before-cajetan`:
  - `the later confrontation at Worms`

- `witt.story.brussels-martyrs`:
  - `the sense of the word 'martyr' in this world`

- `witt.story.first-german-mass-sung`:
  - `the wider vernacular teaching`

- `witt.story.household-and-kate-on-prayer`:
  - `typical household practice`
  - `the doctrine of prayer`

- `witt.story.household-catechism-lesson-typical-practice`:
  - `Luther's own table`

- `witt.story.letter-to-albrecht-and-theses-circulation`:
  - `the Theses' theological content`

- `witt.story.return-and-the-eight-sermons`:
  - `the teaching on 'must' and 'free' in full`

- `witt.story.speratus-hymn-under-the-window`:
  - `the hymn's vernacular purpose`

- `witt.story.worms-1521`:
  - `the earlier confrontation at Augsburg`

- `witt.term.assurance`:
  - `comfort for a troubled conscience in general`

- `witt.term.baptism`:
  - `the general definition of a sacrament`
  - `the claim that every Christian is a priest`

- `witt.term.both-kinds`:
  - `the Supper's whole doctrine`

- `witt.term.calling`:
  - `office as a structural term`

- `witt.term.catechism`:
  - `the household as an institution`

- `witt.term.chastity`:
  - `vows in general`
  - `marriage as the noblest estate`

- `witt.term.christ-alone`:
  - `the saints' own status and remembrance`

- `witt.term.christendom`:
  - `the local congregation`

- `witt.term.comfort`:
  - `certainty specifically`

- `witt.term.confession-and-absolution`:
  - `the keys' wider authority`

- `witt.term.congregation`:
  - `Christendom's wider, inclusive extent`

- `witt.term.conscience`:
  - `the comfort given to a conscience`

- `witt.term.contrition`:
  - `repentance's whole shape`

- `witt.term.daily`:
  - `the Lord's Prayer's full content`

- `witt.term.death`:
  - `purgatory`

- `witt.term.doctrines-of-men`:
  - `one specific instance such as fasting, vows or images`

- `witt.term.faith`:
  - `justification's technical shape`
  - `the free-will question`

- `witt.term.fasting`:
  - `Christian liberty broadly`

- `witt.term.fear-and-love-god`:
  - `the First Commandment's own definition of a god`

- `witt.term.given-for-you`:
  - `the Supper's whole doctrine of presence`

- `witt.term.good-works`:
  - `merit specifically`

- `witt.term.gospel`:
  - `the Word broadly`
  - `Law and Gospel as a reading grammar`

- `witt.term.grace`:
  - `justification's technical shape`

- `witt.term.household`:
  - `the catechism's content apart from its household setting`

- `witt.term.images`:
  - `saints and their invocation`

- `witt.term.indulgence`:
  - `purgatory itself`

- `witt.term.insurrection`:
  - `the civil ruler's power`

- `witt.term.justification`:
  - `faith itself as trust`

- `witt.term.law-and-gospel`:
  - `the Gospel's own content`

- `witt.term.letter-and-spirit`:
  - `Law and Gospel as two kinds of speech`

- `witt.term.marriage`:
  - `vows`

- `witt.term.martyr`:
  - `the account of the burning itself`

- `witt.term.merit`:
  - `satisfaction`

- `witt.term.must-and-free`:
  - `one specific 'free' matter on its own, such as fasting`
  - `the neighbor whom the second table of the Commandments protects`

- `witt.term.neighbor`:
  - `good works broadly`
  - `Christian liberty as a whole, the 'must' and 'free' distinction`

- `witt.term.obedience`:
  - `the civil ruler's institutional power`

- `witt.term.office`:
  - `the priesthood claim itself`

- `witt.term.pastor`:
  - `calling as a general concept`

- `witt.term.patience`:
  - `bearing with the weak inside liberty`

- `witt.term.perfection`:
  - `vows specifically`

- `witt.term.pope-and-antichrist`:
  - `the devil generally`

- `witt.term.prayer`:
  - `temptation as the occasion for prayer`
  - `the exchange about cold prayer at Luther's table`

- `witt.term.promise-and-testament`:
  - `the Supper's whole doctrine`

- `witt.term.purgatory`:
  - `indulgences themselves`

- `witt.term.repentance`:
  - `contrition alone`

- `witt.term.sacrament-of-the-altar`:
  - `the thinness of the evidence for this doctrine's boundary role`

- `witt.term.sacrament`:
  - `the Supper's own teaching`

- `witt.term.saints`:
  - `Christ's unique role`

- `witt.term.satisfaction`:
  - `merit generally`

- `witt.term.scripture-against-tradition`:
  - `the Word's broader power`

- `witt.term.spiritual-and-temporal-estate`:
  - `the priesthood claim itself`
  - `the mocked claimed status of the 'spiritual'`

- `witt.term.spiritual-geysterey`:
  - `the structural pairing of estates`

- `witt.term.temptation`:
  - `the devil as an agent`

- `witt.term.the-ban`:
  - `the civil ruler's power`

- `witt.term.the-cross`:
  - `temptation broadly`

- `witt.term.the-devil`:
  - `the pope as one of his instruments`

- `witt.term.the-keys`:
  - `confession's two parts`

- `witt.term.the-mass`:
  - `the doctrine of Christ's presence`

- `witt.term.the-sword`:
  - `the two governments' whole doctrine`

- `witt.term.the-turk`:
  - `the devil generally`

- `witt.term.the-word`:
  - `Scripture's authority against named traditions`

- `witt.term.to-have-a-god-is-to-trust`:
  - `faith broadly`

- `witt.term.transubstantiation`:
  - `the presence doctrine generally`

- `witt.term.vows`:
  - `chastity specifically`

- `witt.term.we-are-all-priests`:
  - `the office's own definition apart from this claim`

- `witt.term.what-does-this-mean`:
  - `the catechism's content broadly`

- `witt.term.worthy-unworthy`:
  - `the household's weekly examination apart from the Sacrament`

The same pattern is present in the gallic and cappadocian cleanups, which have already passed. Their pooled guard sections include "the term's meaning", "the gravity itself", "the story of Tours itself" and "the meaning of the two words". The coordinator should decide whether those worlds are reopened under rule 2 too. This is a fleet-level call, outside this review.

### 2. 64 new `prefer_instead` entries duplicate an entry the record already had

The log says "Two pointers already stood in the record's own `prefer_instead` and were not repeated." In fact 64 of the 117 new entries repeat a redirect already present at HEAD: the same condition and the same target, named there by its title. For example, `witt.term.death` already had "the participant means purgatory specifically (retrieve purgatory)" and now also has "the participant asks about purgatory (retrieve witt.term.purgatory)". One duplicate, `witt.term.fear-and-love-god`, also adds the word "god", which demotes the record on its own trigger "'fear and love God'" (see finding 3). Canonical records should not carry the same redirect twice.

**Fix: delete each of these new entries** (the HEAD entry it repeats stays):

- `witt.story.letter-to-albrecht-and-theses-circulation`: `the participant asks about the Theses' theological content (retrieve witt.term.indulgence and witt.term.repentance)`
- `witt.term.assurance`: `the participant asks about comfort for a troubled conscience in general (retrieve witt.term.comfort)`
- `witt.term.baptism`: `the participant asks about the general definition of a sacrament (retrieve witt.term.sacrament)`
- `witt.term.both-kinds`: `the participant asks about the Supper's whole doctrine (retrieve witt.term.sacrament-of-the-altar)`
- `witt.term.calling`: `the participant asks about office as a structural term (retrieve witt.term.office)`
- `witt.term.catechism`: `the participant asks about the household as an institution (retrieve witt.term.household)`
- `witt.term.chastity`: `the participant asks about vows in general (retrieve witt.term.vows)`
- `witt.term.christ-alone`: `the participant asks about the saints' own status and remembrance (retrieve witt.term.saints)`
- `witt.term.christendom`: `the participant asks about the local congregation (retrieve witt.term.congregation)`
- `witt.term.comfort`: `the participant asks about certainty specifically (retrieve witt.term.assurance)`
- `witt.term.confession-and-absolution`: `the participant asks about the keys' wider authority (retrieve witt.term.the-keys)`
- `witt.term.congregation`: `the participant asks about Christendom's wider, inclusive extent (retrieve witt.term.christendom)`
- `witt.term.contrition`: `the participant asks about repentance's whole shape (retrieve witt.term.repentance)`
- `witt.term.daily`: `the participant asks about the Lord's Prayer's full content (retrieve witt.term.prayer)`
- `witt.term.death`: `the participant asks about purgatory (retrieve witt.term.purgatory)`
- `witt.term.doctrines-of-men`: `the participant asks about one specific instance such as fasting, vows or images (retrieve witt.term.fasting and witt.term.vows and witt.term.images)`
- `witt.term.faith`: `the participant asks about justification's technical shape (retrieve witt.term.justification)`
- `witt.term.faith`: `the participant asks about the free-will question (retrieve witt.term.free-will)`
- `witt.term.fasting`: `the participant asks about Christian liberty broadly (retrieve witt.term.must-and-free)`
- `witt.term.fear-and-love-god`: `the participant asks about the First Commandment's own definition of a god (retrieve witt.term.to-have-a-god-is-to-trust)`
- `witt.term.given-for-you`: `the participant asks about the Supper's whole doctrine of presence (retrieve witt.term.sacrament-of-the-altar)`
- `witt.term.good-works`: `the participant asks about merit specifically (retrieve witt.term.merit)`
- `witt.term.gospel`: `the participant asks about Law and Gospel as a reading grammar (retrieve witt.term.law-and-gospel)`
- `witt.term.gospel`: `the participant asks about the Word broadly (retrieve witt.term.the-word)`
- `witt.term.grace`: `the participant asks about justification's technical shape (retrieve witt.term.justification)`
- `witt.term.household`: `the participant asks about the catechism's content apart from its household setting (retrieve witt.term.catechism)`
- `witt.term.images`: `the participant asks about saints and their invocation (retrieve witt.term.saints)`
- `witt.term.indulgence`: `the participant asks about purgatory itself (retrieve witt.term.purgatory)`
- `witt.term.justification`: `the participant asks about faith itself as trust (retrieve witt.term.faith)`
- `witt.term.law-and-gospel`: `the participant asks about the Gospel's own content (retrieve witt.term.gospel)`
- `witt.term.letter-and-spirit`: `the participant asks about Law and Gospel as two kinds of speech (retrieve witt.term.law-and-gospel)`
- `witt.term.merit`: `the participant asks about satisfaction (retrieve witt.term.satisfaction)`
- `witt.term.must-and-free`: `the participant asks about one specific 'free' matter on its own, such as fasting (retrieve witt.term.fasting)`
- `witt.term.neighbor`: `the participant asks about good works broadly (retrieve witt.term.good-works)`
- `witt.term.obedience`: `the participant asks about the civil ruler's institutional power (retrieve witt.term.the-sword)`
- `witt.term.office`: `the participant asks about the priesthood claim itself (retrieve witt.term.we-are-all-priests)`
- `witt.term.pastor`: `the participant asks about calling as a general concept (retrieve witt.term.calling)`
- `witt.term.patience`: `the participant asks about bearing with the weak inside liberty (retrieve witt.term.must-and-free)`
- `witt.term.perfection`: `the participant asks about vows specifically (retrieve witt.term.vows)`
- `witt.term.pope-and-antichrist`: `the participant asks about the devil generally (retrieve witt.term.the-devil)`
- `witt.term.prayer`: `the participant asks about temptation as the occasion for prayer (retrieve witt.term.temptation)`
- `witt.term.promise-and-testament`: `the participant asks about the Supper's whole doctrine (retrieve witt.term.sacrament-of-the-altar)`
- `witt.term.purgatory`: `the participant asks about indulgences themselves (retrieve witt.term.indulgence)`
- `witt.term.repentance`: `the participant asks about contrition alone (retrieve witt.term.contrition)`
- `witt.term.sacrament`: `the participant asks about the Supper's own teaching (retrieve witt.term.sacrament-of-the-altar)`
- `witt.term.saints`: `the participant asks about Christ's unique role (retrieve witt.term.christ-alone)`
- `witt.term.satisfaction`: `the participant asks about merit generally (retrieve witt.term.merit)`
- `witt.term.scripture-against-tradition`: `the participant asks about the Word's broader power (retrieve witt.term.the-word)`
- `witt.term.spiritual-and-temporal-estate`: `the participant asks about the priesthood claim itself (retrieve witt.term.we-are-all-priests)`
- `witt.term.spiritual-geysterey`: `the participant asks about the structural pairing of estates (retrieve witt.term.spiritual-and-temporal-estate)`
- `witt.term.temptation`: `the participant asks about the devil as an agent (retrieve witt.term.the-devil)`
- `witt.term.the-ban`: `the participant asks about the civil ruler's power (retrieve witt.term.the-sword)`
- `witt.term.the-cross`: `the participant asks about temptation broadly (retrieve witt.term.temptation)`
- `witt.term.the-keys`: `the participant asks about confession's two parts (retrieve witt.term.confession-and-absolution)`
- `witt.term.the-mass`: `the participant asks about the doctrine of Christ's presence (retrieve witt.term.sacrament-of-the-altar)`
- `witt.term.the-sword`: `the participant asks about the two governments' whole doctrine (retrieve witt.term.the-two-governments)`
- `witt.term.the-turk`: `the participant asks about the devil generally (retrieve witt.term.the-devil)`
- `witt.term.the-word`: `the participant asks about Scripture's authority against named traditions (retrieve witt.term.scripture-against-tradition)`
- `witt.term.to-have-a-god-is-to-trust`: `the participant asks about faith broadly (retrieve witt.term.faith)`
- `witt.term.transubstantiation`: `the participant asks about the presence doctrine generally (retrieve witt.term.sacrament-of-the-altar)`
- `witt.term.vows`: `the participant asks about chastity specifically (retrieve witt.term.chastity)`
- `witt.term.we-are-all-priests`: `the participant asks about the office's own definition apart from this claim (retrieve witt.term.office)`
- `witt.term.what-does-this-mean`: `the participant asks about the catechism's content broadly (retrieve witt.term.catechism)`
- `witt.term.worthy-unworthy`: `the participant asks about the household's weekly examination apart from the Sacrament (retrieve witt.term.household)`

The other 53 new entries are new redirects and stay. Two of them only look like duplicates and are not: `witt.term.catechism` "the weekly examination as attested practice" and `witt.term.household` "the prescribed routine as attested practice".

### 3. Some new conditions demote their own record on the record's own `retrieve_when`

`_prefer_instead_demotes` halves a record's score when the participant's words share any content word with a `prefer_instead` condition. I ran every `retrieve_when` line of the changed records through it, at HEAD and now. With the cleanup, 12 of those lines demote the record they were written to fetch. One is intended: `witt.story.letter-to-albrecht-and-theses-circulation` is demoted for "nailed to a door", which the contested record should take. `witt.term.fear-and-love-god` is closed by finding 2. Every other case is closed below. I checked each replacement against the record's `retrieve_when` with the engine's own functions, and none now demotes its record.

- `witt.dw.one-holy-church-forever`: replace
  `"the participant asks about the claim that our teaching departs from neither Scripture nor the ancient Church (retrieve witt.dw.nothing-against-scripture-or-the-church-catholic)"`
  with
  `"the participant asks about our teaching's agreement with Scripture and the Fathers (retrieve witt.dw.nothing-against-scripture-or-the-church-catholic)"`
- `witt.quote.congregation-of-saints`: replace
  `"the participant asks about the claim that our own teaching departs from neither Scripture nor the Church Catholic (retrieve witt.quote.nothing-that-varies)"`
  with
  `"the participant asks about our teaching's agreement with Scripture and the Fathers (retrieve witt.quote.nothing-that-varies)"`
- `witt.quote.nothing-that-varies`: replace
  `"the participant asks about the definition of what a church is (retrieve witt.quote.congregation-of-saints)"`
  with
  `"the participant asks what makes a true congregation of saints (retrieve witt.quote.congregation-of-saints)"`
  and replace
  `"the participant asks about the Article XXI summary that our doctrine varies from neither Scripture, the Church Catholic, nor Rome's writers (retrieve witt.term.scripture-against-tradition)"`
  with
  `"the participant asks about the Article XXI summary on Scripture and Rome's writers (retrieve witt.term.scripture-against-tradition)"`
- `witt.quote.christs-return-to-judgment`: delete
  `"the participant asks about the one-way and outsiders answer in the world's voice (retrieve witt.dw.a-narrow-word-plainly-spoken)"`.
  The quote's own `retrieve_when` claims the one-way and outsiders questions. Any condition naming them halves the quote on exactly those questions. The dw record has its own `retrieve_when`.
- `witt.story.brussels-martyrs`: replace
  `"the participant asks about the sense of the word 'martyr' in this world (retrieve witt.term.martyr)"`
  with
  `"the participant asks about the sense of the word 'martyr' (retrieve witt.term.martyr)"`
- `witt.term.conscience`: replace
  `"the participant asks about the comfort given to a conscience (retrieve witt.term.comfort)"`
  with
  `"the participant asks how the troubled are comforted (retrieve witt.term.comfort)"`
- `witt.term.neighbor`: replace
  `"the participant asks about Christian liberty as a whole, the 'must' and 'free' distinction (retrieve witt.term.must-and-free)"`
  with
  `"the participant asks about the 'must' and 'free' distinction as a whole (retrieve witt.term.must-and-free)"`

Avoid "whether" in a condition. The engine counts it as a content word, so it matches every "participant asks whether ..." trigger.

### 4. The log misstates the work

In `sweep/witt.md`, "## Guard text cleanup (C+)":
- "Lines rewritten: 154 `not_for` lines" should be 159. After finding 1, it becomes "159 `not_for` lines changed: 24 rewritten to keep their limit, 135 pure redirects deleted".
- "Two pointers already stood in the record's own `prefer_instead` and were not repeated" should, after finding 2, read "64 redirects already stood in the record's own `prefer_instead`, and were not repeated", with the new-entry count corrected from 117 to the number that remains (53, less the one removed in finding 3).
- "No guard's reach was widened or narrowed" was not true of the submitted state (finding 1). Restate it after the revision.

## Not findings

- Every kept rewrite holds its limit. The drafter's reworded lines are each accepted: term.catechism and term.household ("since we hold the prescription only"), dw.the-household-we-can-describe ("when what we hold is typical practice"), quote.second-article-of-the-creed ("which we do not hold"), and the two 1525 lines ("Luther's 1525 writings are given only in his own words"). quote.nothing-that-varies ("which is a separate passage") is deleted under finding 1.
- No new project language or hindsight. `scan.py` is 0, and the kept lines speak in plain words ("what we hold", "the passages we give").
- Prefer_instead entries in witt point at contested_claim records that have no `canon_cells` (the cells-required baseline). A redirect only demotes; it does not fetch. This is pre-existing and not a cleanup defect.
