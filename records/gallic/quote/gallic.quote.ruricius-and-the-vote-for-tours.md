---
id: gallic.quote.ruricius-and-the-vote-for-tours
world_id: gallic-monastic-ascetic-christianity
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells:
- F6-I
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: >-
    Widely Accepted at the narrative level: Documented as Sulpitius's own text (Vita ch. IX, read at
    its locus for this record), a named author writing within Martin's lifetime or immediately after,
    of a public event in the city he describes. Sulpitius was not present, and his hostility to the
    objecting bishops is his own perspective, disclosed as such.
sources:
- source_id: gallic.source.sulpitius-vita-martini
  locus: "Life of St. Martin ch. IX (cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 1059-1083; div ii.ii.x): Ruricius's pretext, the posted crowd, the vote, and the bishops' resistance"
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks how Martin became bishop, or how a monk who did not want the office was made to take it"
  - "participant uses 'election', 'trick', 'ambush', or asks why some bishops objected to Martin"
  prefer_instead:
  - "participant wants the psalm that answered the objectors - retrieve gallic.quote.the-psalm-that-answered-defensor instead, or alongside"
  - "participant wants the southern node's version of the same shape - retrieve gallic.quote.archebius-carried-off-to-panephysis alongside, not instead"
  - "the participant asks for the psalm that answered the bishop Defensor (retrieve gallic.quote.the-psalm-that-answered-defensor)"
  - "the participant asks how far the election was a capture (retrieve gallic.contested.election-as-capture)"
text: >-
  Martin was called upon to undertake the episcopate of the church at Tours; but when he could not
  easily be drawn forth from his monastery, a certain Ruricius, one of the citizens, pretending that
  his wife was ill, and casting himself down at his knees, prevailed on him to go forth. Multitudes of
  the citizens having previously been posted by the road on which he traveled, he is thus under a kind
  of guard escorted to the city. An incredible number of people not only from that town, but also from
  the neighboring cities, had, in a wonderful manner, assembled to give their votes. There was but one
  wish among all, there were the same prayers, and there was the same fixed opinion to the effect that
  Martin was most worthy of the episcopate, and that the church would be happy with such a priest. A few
  persons, however, and among these some of the bishops, who had been summoned to appoint a chief
  priest, were impiously offering resistance, asserting forsooth that Martin's person was contemptible,
  that he was unworthy of the episcopate, that he was a man despicable in countenance, that his clothing
  was mean, and his hair disgusting. This madness of theirs was ridiculed by the people of sounder
  judgment, inasmuch as such objectors only proclaimed the illustrious character of the man, while they
  sought to slander him.
speaker_or_author: gallic.figure.sulpitius
license: verbatim
modern_lens_note: >-
  A modern reader hears an episcopal election as a career move or a procedure. Sulpitius tells it as an
  ambush of kindness: a lie about a sick wife, a crowd posted along the road, "a kind of guard." And the
  charge the objecting bishops bring is the ascetic body itself - mean clothes, disgusting hair - which
  Sulpitius turns back on them: the objection proclaims the very holiness it means to deny.
modern_rendering: >-
  Martin was called to become bishop of the church at Tours. But he could not easily be drawn out of
  his monastery. So a man named Ruricius, one of the townspeople, pretended that his wife was ill. He
  threw himself down at Martin's knees and persuaded him to come out. Crowds of townspeople had
  already been posted along the road Martin traveled. So he was taken to the city under a kind of
  guard. An unbelievable number of people had gathered, in a marvelous way, to cast their votes. They
  came not only from that town, but from the nearby cities too. Everyone had one wish and the same
  prayers. All held the same firm view: Martin was most worthy to be bishop, and the church would be
  happy with such a bishop. A few people, however, were resisting in an ungodly way. Among them were
  some of the bishops who had been called in to appoint the new bishop. They claimed, if you please,
  that Martin was a contemptible person, unworthy to be bishop. He had a despicable face, they said,
  shabby clothes, and disgusting hair. People of sounder judgment laughed at this madness of theirs.
  For while these objectors tried to slander the man, they only proclaimed how outstanding he was.
relations:
- type: associated-with
  target: gallic.story.election-at-tours
use_note:
  means: "Sulpitius narrates how Martin was drawn to Tours by a ruse, acclaimed bishop by crowds, and opposed by some bishops who scorned his appearance."
  not_for:
    - "a neutral account of the objectors, when Sulpitius openly opposed them"
    - "the election as uncontested in character, when that is contested"
    - "the psalm that answered the bishop Defensor"
    - "a standard procedure for episcopal elections throughout Gaul"
  years: {from: 397, to: 397}
  status: reviewed
---
Verified directly against the vendored cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml.
`grep -n "was called upon to undertake the episcopate"` returns one hit, line 1059. The chapter div is
`<div3 title="Chapter IX. High Esteem in which Martin was held." ... id="ii.ii.x">` (line 1052). The
excerpt is one continuous paragraph, verbatim and unbroken, at lines 1058-1083, from "Martin was called
upon to undertake the episcopate" through "while they sought to slander him."; no material internal to
this span was omitted or elided. One editorial endnote (n. 21, on the Turones
and Tours) falls after "at Tours;" and is dropped as apparatus.

Normalization: the source hard-wraps prose at fixed widths; line breaks were joined with single spaces.
No word was added, dropped, substituted, or reordered.

speaker_or_author is gallic.figure.sulpitius: this is Sulpitius's own narration in the Life of Martin.
