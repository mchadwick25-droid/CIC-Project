# syr.contested.papa-primacy

Sentences read: 16 | supported+fair: 14 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 1 | held: 1

Files read: cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt (entries 10-14 and the editors' notes); cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt (Synod of Isaac 410, Synod of Dadisho 424); cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt (Demonstration XIV.25).

## Changes

1. `held_against[1]`. OLD: "the succession narratives are chronicle-derived and hagiographically inflected (Chronicle of Seert, Bar Hebraeus tradition), not contemporary attestation". NEW: "the succession narratives come from much later writers, the synod acts of 424 and chronicles such as Bar Hebraeus's, whose editors set them beside the Acts of the martyrs; none comes from Papa's own time". Class: one clause rests on an unvendored text (the Chronicle of Seert has no vendored file or source record in this world) and "hagiographically inflected" is a stretch beyond what the vendored editors say. The milder form stands on: Bar Hebraeus vol. III, lines 2504-2516 (editors' note to entry 13): "S. Maruthas in Act. martt. orientt., I, 111, sqq., refert Barbascheminum ... In Actis additur sedem Seleuciensem post illius obitum vacasse, annos circiter viginti"; Synodicon, lines 18951-18960 and 19017-19036 (the acts of 424 tell of the assembly that deposed Papa). Added that locus to `sources`.

## Checked and left as it is
- `claim`: the contested claim; left.
- `held_against[0]` (five sentences): supported. Bar Hebraeus lines 1668-1676 ("Oborta inter episcopos occasione electionis ejus dissensione"); lines 1864-1884 ("Novem post concilium Nicaenum annis convenerunt episcopi orientales ... Referunt quidam eum ab episcopis ... depositum fuisse ... alii contra dicunt eum minime depositum fuisse"); lines 2058-2062 ("Ferunt hunc Simeonem, Papa adhuc vivente, ab episcopis qui ab isto recesserant ordinatum fuisse"); Synodicon lines 18951-18960 ("Mar Milès avec les vertueux évêques comme lui reçurent les témoignages de ces rebelles en qualité de juges ... ils prononcèrent la déposition et la destitution de Mar Papa").
- `held_against[2]` (title Catholicos first in the window's writings in 410, for Isaac; for Papa the later writers' word): Bar Hebraeus line 1680 ("Interfuit Papas catholicus"); Synod of 424 calls him "grand prêtre" and "patriarche" (Synodicon lines 18900 and 19023). I searched Aphrahat (Parisot, Hallock, NPNF 13) and the Ephrem hymns for the title before 410 and found none. Left.
- `held_against[3]` (341 vs c. 344): a date question; left under the dates rule.
- `concedes`: XIV.25 rebuke supported (Parisot lines 36235-36290: "Quis timet Deum? sed magis: Quis est in ordinatione antiquior?"); the vacancy of about twenty years in the Acts (editors' note above) and a longer count in Elias of Nisibis (same note: "Tumarzam iniisse episcopatum Seleuciensem anno 384").
- `use_note.means` and three `not_for` lines: fair.

## Held claims
- "Chronicle of Seert" as a named witness, and "hagiographically inflected". Searched the three files above; the Chronicle of Seert is not vendored. Would need: a vendored edition of the Chronicle of Seert with a source record in this world.

## Confidence
None. (`use_note.status` was already provisional.)

## Removed body (verbatim)
No body text.

## Not settled
- Dates: "341", "c. 344", "424", "410", "the letter of 344", `use_note.years` 315-344: left.
- `concedes` quotes 'settled parallel hierarchy' and 'no real structure' as names of positions, not of a vendored text; the gates pass, so left.
- The `claim` field fails the readability floor at base (unchanged).

## Round 1 review fixes

Finding 6 (non-blocking, notes only), applied. No record change. Correction to "Held claims" above: the reason for holding the Chronicle of Seert should read "not vendored for Papa's years, and no source record in this world". Two parts are vendored (cic/texts/chronicle-of-seert_histoire-nestorienne-premiere-partie-fasc2-patrologia-orientalis-5-ara-fra_scher-dib1910.txt and the seconde-partie PO 13 file), but neither has a syr source record, and the first-part file reaches Papa only in its index. The removal stands.
