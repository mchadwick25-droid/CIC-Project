---
id: don.story.macrobius-letter-isaac-maximianus
world_id: donatism
record_type: story
schema_version: 2
status: draft
register: emic
canon_cells: []
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: Widely Accepted to Documented at the narrative level (a named author, his own office,
    a real congregation, close in time to the events); Widely Accepted to Contested for the supernatural
    framing elements specifically (the omen, the vision), consistent with Tier 1's own allowance for author-perspective
    caveats (Story-Chunks/donstory003, Tier Justification).
sources:
- source_id: don.source.passio-isaac-et-maximiani
  locus: Macrobius, letter on the passion of Isaac and Maximianus, in Monumenta
    Vetera ad Donatistarum historiam pertinentia (Migne, Patrologia Latina 8)
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - participant asks for this tradition's own most directly-attested account of a specific martyrdom,
    with a named author writing close to the events
  - participant asks about the Macarian persecution from a source closer to documentary than hagiographic
    register
  - conversation needs a contrast case against don.story.passio-marculi's fuller hagiographic register
  prefer_instead:
  - participant wants the fullest hagiographic-convention martyrdom account (don.story.passio-marculi
    serves that need more precisely)
  - participant's question is about the anniversary sermon's own commemoration practice rather than this
    specific pair of deaths
relations:
- type: associated-with
  target: don.story.passio-marculi
- type: associated-with
  target: don.figure.macrobius
- type: associated-with
  target: don.figure.isaac-and-maximianus
narrative_tier: 1
narrative_tier_justification: 'Tier 1 (Doc_09 SS3): Macrobius names himself, identifies his own office
  (bishop) and the specific congregation he addresses, and writes close in time (347-348) to the events
  described -- every element Tier 1 requires, and the element that donstory001 and donstory002 both lack.
  This is a disclosed departure from Doc_05 SS11''s own handoff, which grouped all three Macarian-persecution
  martyr texts together as ''Tier 2/3 material''; this text alone, of the three, carries a named author
  writing in his own voice to a real, identified audience (Story-Chunks/donstory003, Tier Justification).'
tellable_as: A bishop named Macrobius writes to the people of Carthage. He tells
  them how two of their own, Isaac and Maximianus, died.
text: >-
  Macrobius, a bishop of ours, wrote to the people of Carthage to tell
  them what had happened to two of their own.


  Maximianus, a soldier of Christ in the tradition's own description, was
  chosen to face the Roman proconsul first. The night before, at a shared
  meal, wine in his cup seemed to take the shape of a crown, shining with
  the mingled colors of blood and light -- an omen, Macrobius wrote, of
  what the next day would ask of him. He was beaten with leaded whips,
  then with rods. Isaac was flogged alongside him, and in the middle of it
  he called out to the men doing the flogging, naming them traditores and
  telling them to come and be cured of their madness of 'unity'. Both men
  were condemned to exile and shut in prison, and there Isaac died.


  Isaac had been given a vision first, in a short sleep: he saw himself
  in combat, first against the emperor's own ministers, and then against
  the emperor himself, whose eye he struck out in the dream -- and then a
  bright youth appeared and crowned him. The Roman proconsul, wanting
  neither of them venerated as relics afterward, ordered both bodies
  thrown into the sea, weighted down with jars filled with sand.


  The sea would not keep them. Macrobius's letter says the bodies rose and
  were driven back toward shore again and again, for six days, until
  finally both were delivered up whole to the congregation waiting for
  them, who received them with embraces and joy and gave them a proper
  burial.


  Macrobius closes his letter by turning to his readers directly. The two
  martyrs, he tells them, are waiting with their arms stretched out from
  heaven, and he urges the living to hurry after them.
absent_detail: 'The wine-cup omen and Isaac''s combat-vision are Macrobius''s own reported interpretation of these events, not events anyone else tells of. Isaac''s own cry to his tormentors is given as reported speech, not as his exact words.'
modern_contrast: 'A modern reader may assume a bishop writing to comfort a grieving congregation would
  soften what happened. Macrobius''s letter does the opposite: it closes by telling the living that the
  two are waiting for them and that they should hurry after them -- using a specific, recent death as a direct formation instrument
  for those still alive, not a private consolation kept separate from what it asks of them next.'
use_note:
  means: "Macrobius wrote to the Carthage congregation about the deaths of Isaac and Maximianus, including an omen and a vision that are his own interpretation."
  not_for:
    - "a claim that the wine-cup omen and the combat-vision are told of by anyone but Macrobius"
    - "a claim that Isaac's cry is a verbatim quotation"
    - "a claim that the letter comforts without asking anything of the living"
  years: {from: 347, to: 348}
  status: provisional
---
Mapped directly from Story-Chunks/donstory003_macrobius-letter-isaac-maximianus.md. Slug shortened from the chunk's own filename stem (already matches).

The dream was Isaac's. The letter tells it straight after his death in prison, says he completed his martyrdom so that the revelation in his vision should not fail ("ne in aliquo visionis ejus revelatio falleretur"), and only then turns to Maximianus as the one who confessed first and outlived him: cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 1628-1668 and 1745-1767. Monceaux, Histoire litteraire V, reads it the same way ("la vision d'Isaac").
