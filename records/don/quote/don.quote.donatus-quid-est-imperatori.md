---
id: don.quote.donatus-quid-est-imperatori
world_id: donatism
record_type: quote
schema_version: 2
status: draft
register: emic
canon_cells:
- F3-E
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: 'The Latin clause quoted in `text` is located at `cic/texts/optatus_libri-vii-critical_ziwsa1893.txt`,
    line 6557 (the Ziwsa critical edition); `optatus-against-donatists`''s own line 1904 carries only the
    Vassall-Phillips English translation. The Ziwsa file''s own
    OCR is rough at this line (''qnid est imperatori cuni ecelesia?'' for ''quid est imperatori cum ecclesia?''),
    a known artifact of that scan rather than a textual variant; the Latin above is given in its standard,
    corrected orthography, not the raw OCR string. The corrected
    Latin cannot verify character-for-character against either vendored file (one carries only the English,
    the other only the OCR-corrupted scan), which is why verification_state is
    verified-via-authority rather than verified-direct: the Latin rests on standard orthography rather than a direct
    character match to a vendored file. A clean transcription of the clause does stand
    in cic/texts/optatus_libri-vii-lat_ziwsa1893-csel26-tei.txt, line 3357 (''quid est imperatori cum ecclesia?'',
    with a lowercase q), but no source record in this world names that file as its edition, so the state
    stays verified-via-authority.'
sources:
- source_id: don.source.optatus-against-donatists
  locus: "Book III, chapter 3 -- the Vassall-Phillips English translation (English at cic/texts/optatus_against-the-donatists.txt, line 1904; Paul and Macarius sent first as almoners, not to bring about unity, line 1900)"
  license: public-domain
- source_id: don.source.ziwsa-critical-edition-optatus
  locus: "Book III, chapter 3 -- the Latin original, in Ziwsa's critical edition (CSEL 26) (Latin at cic/texts/optatus_libri-vii-lat_ziwsa1893-csel26-tei.txt, line 3357; Latin at cic/texts/optatus_libri-vii-critical_ziwsa1893.txt, line 6557)"
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - participant asks whether this movement believed the state had any standing to decide who the true
    church was
  - conversation reaches the Principled-Refusal-vs-Pragmatic-Recourse tension and needs the founding quotation
    it is built on
  prefer_instead:
  - participant is asking about the Council of Cirta as an example of this movement's own rigor or resolve
    -- Cirta is a real complication in this movement's own early history, not a confirming example, and
    this quote should not be offered as if it resolved that different, harder question
relations:
- type: associated-with
  target: don.figure.donatus
- type: associated-with
  target: don.figure.optatus
- type: associated-with
  target: don.witness.refusal-and-recourse
- type: associated-with
  target: don.dw.the-emperor-and-the-church
text: '"Quid est imperatori cum ecclesia?" ("What has the Emperor to do with the Church?")'
speaker_or_author: don.figure.donatus
license: verbatim
modern_lens_note: 'A modern reader may hear this as a general church-state-separation principle, the kind
  any modern secular democracy might affirm. Donatus''s own setting was narrower. Optatus says he said it
  when the emperor''s men, Paul and Macarius, came to him. Optatus says they were first sent to give alms
  to the poor of the churches, not to bring about unity. And this same movement turned to imperial power
  for its own gain at three other named points in its history. This record does not smooth that away.'
modern_rendering: What business does the emperor have with the church?
use_note:
  means: "Donatus, as reported by his opponent Optatus, denied the emperor any business in the church when imperial almoners came to Carthage."
  not_for:
    - "a claim that Donatus affirmed a general principle of church-state separation"
    - "a claim that the Donatists never sought imperial help or judgment"
    - "a claim that these words can be shown in Donatus's own hand or in a Donatist text"
    - "a claim that the Council of Cirta shows Donatist rigor or resolve"
  years: {from: 346, to: 348}
  status: provisional
---
