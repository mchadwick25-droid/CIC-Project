---
id: don.dw.what-we-argued-among-ourselves
world_id: donatism
record_type: doctrinal_witness
schema_version: 2
status: draft
register: emic
canon_cells:
- F1-I
confidence:
  citation_specificity: B
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: >-
    The two internal quarrels named here - the Maximianist crisis and the silencing of Tyconius - are
    Documented, and both are among the best-attested things about us, for a reason that has to be stated:
    they are attested because an opponent found them useful. Augustine quotes the Bagai decree and reports
    Parmenian's letter because each proves a point against us. Our own account of either quarrel does
    not survive in any form. The treatment of conscientia as the word nearest what a modern speaker means
    by the heart is this compilation's own reading of how the word functions in Petilian's clause, offered
    as a reading and not as a term of art we defined.
sources:
- source_id: don.source.augustine-donatist-correspondence
  locus: 'Letter LXX, Clarentius on Felicianus of Musti; Latin at cic/texts/augustine_epistulae-1-123-lat_goldbacher-csel34.txt, lines 20184-20203'
  license: public-domain
- source_id: don.source.augustine-on-baptism-against-the-donatists
  locus: the Maximianist affair and the Bagai decree, quoted repeatedly
  license: public-domain
- source_id: don.source.augustine-contra-epistulam-parmeniani
  locus: I.1 - Parmenian's rebuke of Tyconius and the reported council condemnation
  license: public-domain
- source_id: don.source.augustine-answer-to-petilian
  locus: Book II, ch. 3 - the conscience of the giver
  license: public-domain
- source_id: don.source.tyconius-liber-regularum
  locus: the Book of Rules entire - the one substantial work of interpretation we produced
  license: public-domain
- source_id: don.core.donatism
  locus: speculative and hermeneutical theology beyond Tyconius is a disclosed absence in the
    sources
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - participant asks what we believed about God, or what we argued about among ourselves
  - participant asks what our councils decided and why it mattered
  - participant asks what we meant by the heart, or who the Holy Spirit was to us
text: >-
  We argued among ourselves about two things.


  The first was a broken election. In 393 a deacon named Maximian was
  made a rival primate against our own man at Carthage - the same act
  our founders had once performed against Caecilian. A council of three
  hundred and ten of ours met at Bagai and condemned his party in
  language about shipwrecked bodies that could not so much as find
  burial. Two or three years later our party took two of the condemned bishops back into office
  without baptizing or ordaining either one again. We enforced our hard
  rule outward and suspended it once inward. Some of ours gave reasons. We have them only in Augustine's answers.


  The second was a book. Tyconius, a man of ours, argued from
  Scripture - at length, and too well to be waved off - that the church
  is spread across the whole earth. Our own bishop at Carthage saw
  exactly where that led, wrote to him, and told him never to preach it
  again. Tyconius did not recant and did not leave. He went on saying it
  from inside the party that had told him to stop. It is reported that
  he was cut off, and he was never taken back. 


  On what we believed about God, we are poorer than you would expect. We
  were not a teaching movement. We can show you no school, no system, no line of doctors. The one book of ours on Scripture that we can show
  is by that same man.


  There were others we cannot show you. Jerome, no friend of ours, says that our Donatus wrote a book on the
  Holy Spirit, and he calls its teaching Arian. We cannot put that book in your hands, so we cannot tell you
  whether he was fair.
  The councils we can see decided who might stand at an altar. None of
  them ruled on what might be said about the Godhead.


  From one clause of our bishop's, the word nearest to the heart that we
  can show you is conscientia, a man's conscience. What we look to, our
  own bishop wrote, is the conscience of the giver, to cleanse that of
  the recipient. So the conscience we were careful about was the
  minister's, not the believer's.
positions:
- "we can show two internal quarrels of ours. One was the Maximianist rival election, closed by the Bagai council. The other was the silencing of Tyconius over the extent of the church."
- at Bagai we condemned a breakaway party in the harshest terms we owned. Two or three years later we took two of its bishops back, and we repeated neither baptism nor ordination
- 'we were not a teaching movement. One work of interpretation can be shown, by Tyconius, whom
  our bishop told to stop preaching that the church spans the earth. Our councils ruled on standing, not
  on doctrine'
- the interior word our doctrine actually turns on is conscientia, and the conscience it examines is the
  minister's rather than the believer's
tensions:
- both internal quarrels are well attested precisely because an opponent found them useful against us;
  no account of either from our own side survives
- we can tell you what we argued about far better than we can tell you what we believed about God, because
  what was preserved was what was refuted
- reading conscientia as the nearest thing we had to what a modern speaker means by the heart is an interpretation
  of how the word works in one clause, not a definition we ourselves set out
relations: []
use_note:
  means: "The two internal quarrels of the Donatists that can be shown were Maximian's rival election of 393, closed at Bagai by condemnation and later reception, and Tyconius's silenced case that the church spans the earth."
  not_for:
    - "a claim that anyone can show a Donatist account of either internal quarrel"
    - "a claim that the Donatists defined conscientia as the heart"
    - "a claim that the Donatists produced a school of theology, or that Jerome was right about Donatus's lost book"
    - "a claim that these quarrels left the purity rule unreconciled with practice"
  years: {from: 311, to: 411}
  status: provisional
---
Closes F1-I. The cell's five variants pull in different directions, so
the record answers the two it can answer well (what we argued about;
what the councils decided), answers the "heart" variant with the world's
own load-bearing interior word, and declines the "what did you believe
about God" and "who is the Holy Spirit" variants rather than inventing a
Donatist pneumatology - `don.core.donatism`'s own thinness field names
speculative theology beyond Tyconius as a disclosed absence confirmed by
four separate construction documents.

The conscientia reading is flagged in both `divergence_note` and
`tensions[]` as this compilation's own reading, because the alternative -
presenting it as a defined Donatist doctrine of the heart - would be
precisely the kind of plausible-sounding synthesis the build's own
cautions forbid.

Evidence for the paragraph on Donatus: Jerome, De viris illustribus 93, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 41238-41247. No source record in this world covers that text yet, so it is named here and not in `sources`. For the date of the reception: Augustine, De gestis cum Emerito 9, cic/texts/augustine_scripta-contra-donatistas-opera-omnia-t9-lat_migne-pl43.txt, lines 46466-46483 ("post annos duos aut tres").
