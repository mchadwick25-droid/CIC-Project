---
id: gallic.term.antichrist
world_id: gallic-monastic-ascetic-christianity
record_type: term
schema_version: 2
status: draft
register: emic
canon_cells:
- F4-T
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: illustrative
  formation_confidence: Documented
  divergence_note: >-
    Weighted to Sulpitius (Tours), with Vincent (Lerins) as second voice; Cassian has judgment and
    hell as motives but no Antichrist as read. This is G10's Tier-3 form; G10 is Doc_04's weakest,
    provisional gravity.
sources:
- source_id: gallic.source.sulpitius-vita-martini
  locus: 'ch. XXIV ("the coming of Antichrist is at hand"); ch. XXII ("when the day of judgment is at hand")'
  license: public-domain
- source_id: gallic.source.sulpitius-letters
  locus: 'Letter II ("a terror of judgment, a fear of punishment")'
  license: public-domain
- source_id: gallic.source.sulpitius-dialogues-ii-iii
  locus: 'II.14 ("Nero and Antichrist have first to come"; "already born ... reached the years of boyhood"; "this is the eighth year")'
  license: public-domain
- source_id: gallic.source.vincent-commonitory
  locus: 'ch. 1 [2] ("a certain awful expectation of the approach of the divine judgment")'
  license: public-domain
- source_id: gallic.source.cassian-conferences-part-ii
  locus: 'XI.6 ("the fear of hell") - the contrast term'
  license: public-domain
retrieval:
  tier: 3
  retrieve_when:
  - whether these Christians expected the end soon
  - what Martin taught about Antichrist
  - why Vincent wrote in "awful expectation"
  - participant uses "Antichrist," "end times," "apocalypse," "last judgment," "Nero"
  - the false Christs in Spain and the East; Dial. II.14's "eighth year"; Comm. ch. 1
  prefer_instead:
  - the participant means judgment executed now in the barbarian ruin (retrieve the government of God)
  - the question is about the devil's false appearances (retrieve illusion)
  - later apocalyptic systems
  - "the participant asks for Salvian's teaching that judgment is already being executed (retrieve gallic.term.government-of-god)"
relations:
- type: associated-with
  target: gallic.term.the-world-secular
- type: associated-with
  target: gallic.term.bloodless-martyrdom-confessor
- type: tension-with
  target: gallic.term.government-of-god
- type: associated-with
  target: gallic.term.the-devil-demons
- type: associated-with
  target: gallic.term.illusion
- type: associated-with
  target: gallic.term.fear-hope-love
plain_meaning: >-
  We believed the end was near. Martin taught that Antichrist was already born and was now a boy.
  Vincent wrote under "awful expectation" of the judgment.
world_word: Antichrist ("the day of judgment is at hand")
false_friend:
- apocalyptic expectation as fringe, purely metaphorical, or a vague background mood
senses:
  informational: >-
    From the false Christs in Spain and the East, Sulpitius himself infers "that the coming of Antichrist is at hand; for he is already practicing in these persons the mystery of iniquity." Asked about the end, Martin "said to us that Nero and Antichrist have first to come," and that Antichrist "was
    already born, and had, by this time, reached the years of boyhood ... Now, this is the eighth year
    since we heard these words from his lips." Vincent begins his book because "a certain awful
    expectation of the approach of the divine judgment importunately demands increased earnestness
    in religion." Cassian names "the fear of hell" only as the first of three restraints.
  evidential: >-
    Attested at Tours (Vita XXII, XXIV; Letter II; Dial. II.14) and Lerins (Comm. 1). Cassian has
    no Antichrist as read. In Salvian, in the same years, the judgment has begun.
  personal: >-
    Our religion, as Sulpitius put it, is "a weariness of the present world, a terror of judgment,
    a fear of punishment." We count the years since Martin's word.
  translational: >-
    Not a vague mood of the age. Martin said Antichrist was already a boy, and Gallus counted the years since - "this is the eighth year" - and Vincent names the same expectation as his book's own occasion; Salvian, by
    contrast, says the judgment is not awaited but under way.
quick_meaning: >-
  The end was near. Martin taught that Antichrist was already born and was now a boy. Eight years on,
  Gallus told his hearers to judge how near the end was. Vincent wrote in "awful expectation" of the
  judgment.
distortion_risk: medium
use_note:
  means: "Antichrist meant a near end: Sulpitius reports Martin teaching that he was already born and a boy, and Vincent wrote under awful expectation of judgment."
  not_for:
    - "apocalyptic expectation as fringe, metaphor or a vague background mood"
    - "Salvian's teaching that judgment is already being executed"
    - "an Antichrist teaching by Cassian, who has judgment and hell as motives but no Antichrist in what was read"
    - "a system of the last things"
  years: {from: 397, to: 434}
  status: provisional
---
Built from Doc_06 entry 076 (`galliclex076_antichrist.md`, Tier 3, tags SC DR; Doc_03 6.9).
Kept thin at the Tier-3 floor; the DR tag carried as distortion_risk: medium. G10's Tier-3 form
(Doc_06 section 2.2, section 5 item 4).

Relation typing: `tension-with` gallic.term.government-of-god - judgment-soon against Salvian's
judgment-now, the chunk's "counterpart, not the twin."

Related-Terms also names the world / secular - cross-batch at authoring time, added as relations
(typed associated-with) at the reconciliation pass once all 81 term records existed. The chunk also
names heretic / heresy and trial (in-batch); not made relations, since no dependency is stated.
