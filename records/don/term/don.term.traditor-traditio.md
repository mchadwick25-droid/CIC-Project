---
id: don.term.traditor-traditio
world_id: donatism
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- C-E
- F4-P
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: 'Doc_04 SS3.1''s own Confidence/Gravity Cross-Check splits this term in two and this record
    keeps the split. The doctrine''s existence and centrality are Documented: Petilian of Constantina''s own quoted
    proposition -- ''Conscientia namque dantis attenditur, quae abluat accipientis'' -- was re-verified directly
    against the vendored npnf104 file (Doc_05 SS1, line 10280), and the Maximianist affair''s own logic presupposes
    the doctrine as settled Donatist teaching rather than a hostile invention. The specific argumentative texture
    -- exactly how the Donatist side reasoned from traditio to invalid ordination to invalid sacrament -- survives
    substantially inside Augustine''s refutation of it, and the Acta Purgationis Felicis reaches this record through
    Optatus''s own selection and framing of his Appendix, court-acts character notwithstanding (Doc_02 SS1, Doc_03
    Cluster 1).'
sources:
- source_id: don.source.optatus-appendix-of-documents
  locus: the Acta Purgationis Felicis (314) -- the founding accusation against Felix of Aptungi
  license: public-domain
- source_id: don.source.augustine-answer-to-petilian
  locus: 'Petilian''s own quoted proposition on the conscience of the giver; Book I, ch. 1 (1): the letter a
    bishop of the schism addressed to his presbyters; Book II, ch. 8 (17): the traditor
    accounted dead while yet in life; Book II, ch. 36 (83): the water of the traditor does but work pollution'
  license: public-domain
- source_id: don.source.optatus-against-the-donatists
  locus: 'Books I-II on the 311/312 consecration of Caecilian; Book I, ch. 27: the clearing of Felix and the volume
    of acts; Book I, chs. 18-20: the Numidian bishops against Felix, the consecrator of Caecilian'
  license: public-domain
- source_id: don.source.cyprian-epistles
  locus: the third-century North African purity theology this doctrine sharpens
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - a participant uses 'traditor' or 'traditio', or asks why a minister's conduct under a past persecution mattered
    so much
  - a participant asks why one bishop's consecration split a whole church
  - the conversation reaches the origin of the schism, or who has the right to ordain or baptize
  prefer_instead:
  - the question is about persecution or martyrdom generally, with no reference to the surrender of scripture
relations:
- type: presupposes
  target: don.term.purity-ministerial
- type: presupposed-by
  target: don.term.rebaptism
- type: presupposed-by
  target: don.term.caecilianist
- type: associated-with
  target: don.term.episcopus
- type: associated-with
  target: don.term.reception-without-reordination
plain_meaning: When the persecutor came, some clergy handed the scriptures over to be burned. We called
  such a man a traditor. We held that his hand was no longer clean, and that he could not ordain, baptize,
  or bless. What flowed from that hand was nothing at all.
world_word: traditor / traditio
false_friend:
- traitor in the modern political sense -- a spy, a turncoat, a betrayer of a nation
- an old grudge over past cowardice that reasonable people would have let go of
- a procedural technicality about who signed what, rather than a claim about the sacrament itself
- handing on the faith (the ordinary, positive sense of tradere) -- here the word names the opposite act
senses:
  informational: Diocletian's edict of 303 demanded the scriptures and the sacred vessels. Some African clergy
    gave them up. Some refused and suffered. Caecilian was made bishop of Carthage in 311/312. The charge was that
    the man who consecrated him, Felix of Aptungi, had been a traditor. So the whole line that ran out of that consecration
    was held faulty at its root. Felix's own hearing on the charge, in 314, is told in the Acta Purgationis Felicis.
  evidential: Petilian of Constantina argues the doctrine in his own words. He says the traditor is dead while
    yet alive, and that his water works pollution. Augustine answered his letter clause by clause. Optatus, who
    wrote against us, tells of Felix's hearing and says its acts were kept.
  personal: 'We were not vindictive toward one long-dead man. The question was the ordinary believer''s
    own at the font, asked in public: whose hands are these, and what stands behind them? A man who gave
    up the scriptures had shown, in the one moment that tested him, what his hand was worth.'
  translational: A modern hearer asks, 'why not just forgive him and move on?' -- but forgiveness of the man was
    never the question here. The question was whether his hand could still give what he claimed to give, and a
    whole century of baptisms and ordinations hangs on the answer. To waive the charge would concede that a sacrament
    is valid whatever the minister is, which is precisely the claim this communion was founded to refuse.
quick_meaning: The one who handed over. A hand that failed then can give nothing now.
distortion_risk: high
prior_sense: 'In ordinary Latin, tradere is simply to hand over or hand on, and traditio is the handing on --
  the same root the wider church uses for the faith delivered from the apostles. The persecution narrowed it to
  one act: handing the scriptures to the man who came to burn them.'
use_note:
  means: "A traditor was a cleric who handed over the scriptures under persecution; on the Donatist view his hand could no longer ordain, baptize or bless."
  not_for:
    - "a claim that traditor means a traitor in the political sense"
    - "a claim that it was an old grudge over past cowardice that reasonable people would have let go"
    - "a claim that it was a procedural technicality about who signed what, rather than a claim about the sacrament"
    - "a claim that it means handing on the faith in the ordinary positive sense of tradere"
  years: {from: 311, to: 439}
  status: provisional
---
