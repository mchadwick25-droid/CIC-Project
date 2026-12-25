---
id: rzg.limit.marburg-bolsec-perrinist-narrative
world_id: the-reformed-cities-zurich-and-geneva
record_type: honest_limit
schema_version: 2
status: draft
register: emic
canon_cells:
- F1-E
confidence:
  citation_specificity: B
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: rzg.core.the-reformed-cities-zurich-and-geneva
  locus: 'this world''s own thinness field: Calvin''s own letters give first-hand accounts of Bolsec and of
    the Perrin conflict; for Marburg, the participants'' reports are in the Library (Weimar edition 30/3) but no story is built from them'
  license: public-domain
- source_id: rzg.source.calvin-letters-vol2
  locus: letter CCLXXXV, To the Ministers of Switzerland, Statement of the controversy with Bolsec regarding Election, Geneva, October 1551; the letters to and about Amy Perrin, 1546 to 1553 (letters CLXIV, CLXXIII; this volume ends in 1553, before the 1555 crisis)
  license: public-domain
- source_id: rzg.source.calvin-opera-vol8
  locus: "the acts of the trial of Jerome Bolsec, 1551 (lines 10240-16960; his requests at 12219, 12495, 13681 and 13935; the sentence at 16956)"
  license: public-domain
relations:
- type: associated-with
  target: rzg.force.bolsec-controversy
- type: associated-with
  target: rzg.force.perrinist-crisis
- type: associated-with
  target: rzg.force.marburg-colloquy
statement: You ask when belief was disputed among us, and who had the right to decide. We can name three
  real disputes. The first is the Marburg Colloquy in 1529, where our founder met Luther himself and the
  two sides could not agree on the Supper. The second is the Bolsec controversy in 1551, when a public
  challenge to our doctrine of election was raised at Geneva. The third is the Perrinist crisis, fought
  out at Geneva and largely settled by 1555. All three happened. All three mattered. For the Bolsec dispute we have the papers of his trial. They give what he said, what the ministers answered, his own requests from prison, and the sentence that banished him. For the earlier Perrin quarrels, up to 1553, we have Calvin's own letters, written as he lived them. They give one man's side, not the whole account. For Marburg, men who sat in the room wrote reports
  of it. We cannot walk you through it the way we can walk you through the First Disputation at Zurich.
why_sources_cannot_answer: 'Doc_09_Story_Inventory.md SS6/SS7 item 3 states this directly: all three events
  ''are Documented as historical fact and all three function as forces or gravity-tests throughout this
  build, but none currently has a vendored primary narrative source comparable to Hegenwald''s preface,
  Calvin''s own prefatory letter, or Myconius''s own biography of Zwingli.'' The acts of Bolsec''s trial are in the Library (Calvini Opera VIII, file lines 10240-16960). Calvin''s own letters (vol. 2 of the vendored Bonnet edition) also give first-hand accounts of the Bolsec controversy, including his statement of
  October 1551 to the Ministers of Switzerland, and of the Perrin conflict; they are one party''s letters, not
  a narrative comparable to those three. Only Marburg lacks a built story: Myconius''s own biography mentions it once, in passing (''He made also the long
  journey to Marburg... He feared nothing there, for the place was suitable''), too thin to support a story chunk
  on its own. The participants'' own reports are in the Library, in the Weimar edition 30/3 (the reports of Hedio, the
  anonymous reporter and Collinus from file line 7649, Osiander''s from 9888, Brenz''s from 10531, a summary from a Zurich
  manuscript from 11059, and the Marburg Articles from 11161). No story has been built from them.'
nearest_material:
- rzg.force.marburg-colloquy
- rzg.force.bolsec-controversy
- rzg.force.perrinist-crisis
- rzg.gravity.council-led-authority-vs-consistorial-independence
use_note:
  means: The Marburg Colloquy, the Bolsec controversy and the Perrinist crisis are events we know of, but
    Marburg was reported by men who sat in the room, Bolsec's trial papers give both sides, and for the Perrin conflict the first-hand telling is Calvin's own letters.
  not_for:
  - a claim that a detailed narrative of Marburg, Bolsec or the Perrinist crisis can be told in full
  years:
    from: 1529
    to: 1555
  status: provisional
---
Celled to F1-E ('When belief was disputed, who had the right to decide -- and how do we know how that worked?') -- a strong, direct fit: Bolsec and the Perrinist crisis are both exactly this question (a predestination dispute; an authority dispute), and this record states honestly that the deciding is Documented as fact while the how-it-unfolded narrative is not. Distinguished from rzg.limit.ordinary-daily-practice (a population-scale absence) and from the already-built forces (which state each event as a Documented fact, register etic) -- this record's own limit is specifically the missing FIRST-PERSON NARRATIVE genre, not the underlying facts, which this world's own record does affirm. relations[] links to all three named forces (the specific events this limit names) -- reciprocal edges added directly to all three files after this script runs.
