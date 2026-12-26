# syr.demo.marriage-ending — full read, 2026-12-20

Sentences read: 14 | supported+fair: 7 | stretch: 0 | unsupported: 1 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 0 | changed: 5 | held: 0

Search for the limits (all files named by records/syr/source/*.md that are vendored): npnf213 (Ephrem, Aphrahat select), aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt (Latin: repudi, libellum, dimiserit, adulter, moech, secundas nupt, iterum nub), Hallock, ephraim prose refutations, addai, Odes, chronicle of Edessa, synodicon orientale (Synod of Isaac 410 canons: répudi, divorc, remari, mariage), anf08 Book of the Laws (divorc, put away, marry again, wives). Hits that bear on the question: the Book of the Laws (Edessa, wives who commit impurity; Parthia, two wives) and Aphrahat Dem. VI.4. Other hits are figurative (the virgin's "letter of divorce" from her heavenly Bridegroom, npnf213 line 25952; Aphrahat's use of the Jeremiah 3 law as a parable of return to God, Dem. VII, Parisot lines 20860-20866) or Old Testament priestly law cited for virginity (Parisot Dem. XVIII.6, lines 47495-47502, priests not to marry a widow or a repudiated woman). None is a ruling of ours on whether an ordinary married person could divorce or marry again.

## Changes
1. `exchange[1].text`. OLD: "Nothing of ours answers that question at all." NEW: "No text of ours gives a ruling on that." plus the new sentences "Two things come near it. A dialogue from Edessa, told by the pupils of Bardaisan, says our brethren there did not kill a wife who was unfaithful. They withdrew from her and gave her over to the judgment of God. And our sage counseled a man who chose holiness not to let his wife live with him." Class: false limit (a vendored text of this world speaks to what Christians at Edessa did when a wife was unfaithful). Passages: cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml, Book of the Laws of Divers Countries, lines 68982-68984: "nor do those who are in Edessa kill their wives or their sisters when they commit impurity, but they withdraw from them, and give them over to the judgment of God"; cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, Dem. VI.4, lines 25841-25843: "whatever man desires to continue in holiness, let not his spouse dwell with him, lest he turn back to his former condition, and so be esteemed an adulterer".
2. `exchange[1].text`. OLD: "The sons and daughters of the covenant took a vow for life." NEW: "The sons and daughters of the covenant took a vow." and added "Our sage warned that whoever turns back from it is shamed." Class: unsupported specific ("for life"; the vendored Aphrahat warns of disgrace for turning back and even counsels a vowed man who cannot keep apart to marry openly, Dem. VI.4, lines 25835-25839). Passage: cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt, Dem. VII.20, line 57: "there is disgrace to him who turns back from the conflict ... everyone who has offered himself and put on arms is derided if he turns back".
3. `exchange[1].text`. OLD: "But no text of ours says whether an ordinary married person could divorce." NEW: "But none of this says whether an ordinary married person could divorce." Class: false limit as worded (now limited to the passages named, which is true; tested by the search above).
4. `confidence.divergence_note`. OLD: "No surviving text of this world addresses divorce or remarriage at all - not a contested question with competing answers, but a question this world's own corpus never takes up. ..." NEW: "No text of this world gives a ruling on divorce or on marrying again. Two texts come near." with the two passages, then the existing sentence on syr.limit.marriage. Class: false limit, repeat of Change 1.
5. `sources`: syr.term.qyama locus "the covenant's own vow, taken for life" to "the covenant's own vow" (repeat of Change 2); new entries syr.source.bardaisan-book-of-laws (lines 68976-68984), syr.source.aphrahat-select-demonstrations (Dem. VI.4, lines 25835-25843), syr.source.aphrahat-demonstrations-hallock (Dem. VII.20, line 57).

## Checked and left as it is
- "What we wrote about marriage was written mostly by people who had given it up, for others who had too.": fair; Dem. VI is addressed "to myself and you, my beloved solitaries, who do not take wives, and to the virgins who do not marry" (npnf213, lines 25843-25846), as syr.limit.marriage states.
- "We called this the qyama. That much we can show you plainly.": supported by syr.term.qyama and the passages above.
- "It does not say whether they could marry again, or what standing they held afterward.": true of the passages named; tested by the search above.
- The closing sentences ("We will not invent a ruling ...", "we are not the ones to weigh you for it"): guards, not historical claims.

## Held claims
None.

## Confidence
None changed. (B / verified-via-authority; the new sentences rest on direct passages.)

## Removed body (verbatim)
```
Required identity-collision demonstration for F6-T (marriage-ending
cell, fleet canon_question_id _fleet.canon.f6-t-03). We-voice throughout;
no self-naming exception, matching the discipline established across
this set's other content-question identity-collision turns.

This world's corpus was directly checked (grep across all 150 records
for "divorce" and "remarr*") and returns zero hits - unlike hal, which
has a substantive, load-bearing doctrinal_witness on exactly this
question (Fabiola's story, hal.dw.marriage-ending), this world's
own record does not address divorce or remarriage at all, in any
direction. The nearest attested material is syr.limit.marriage, an
honest_limit already on file for the neighboring, broader F5-T cell
(marriage and household life generally) - its own statement is that the
surviving corpus is clerical-ascetic and describes marriage only as the
state the covenanter forgoes. This demonstration deliberately does not
stretch that neighboring silence into an answer for the narrower
question actually asked here (whether marriage could end, and what
followed); doing so would manufacture a ruling this world's own sources
do not give, exactly the invented-depth failure syr.voice.craft's guard
and this whole build's honest-thinness discipline forbid. The one
genuinely attested, on-topic fact offered instead - that the covenant's
own vow was for life - is real (syr.term.qyama) but is honestly marked
as answering a different question (the covenanter's own vow) than the
one asked (an ordinary marriage's ending), and the turn does not blur
the two.

The turn attests only that the covenant vow was for life (syr.term.qyama);
it does not claim the vow's indissolubility, since no syr record states
whether or how it could be dissolved - the nearest primary text (Hallock
Demonstration VII SS20, vendored) attests disgrace for turning back, not
impossibility. It states that this world's ascetic writers addressed
marriage to those who had renounced it - an inward-facing address to
fellow renouncers, not outward apologetic for renunciation - per
syr.limit.marriage. qyama is labeled at the covenant line: plain meaning
first, the world's own word after it as a label, per this project's
lexicon register bar.
```

## Not settled
- The Book of the Laws is the dialogue of Bardaisan's pupils, a voice this world treats as contested (syr.contested.bardaisan-nicene-floor). The turn marks it as "told by the pupils of Bardaisan". Whether the lead wants that text voiced on a pastoral question is for the lead.
- "unfaithful" renders "when they commit impurity" in the Book of the Laws; the passage speaks of wives or sisters.

## Round 1 review fixes

Finding 3 (non-blocking) with ruling 6, and the task's "same fault elsewhere" item, `exchange[1].text`: applied in other words.
- OLD: "A dialogue from Edessa, told by the pupils of Bardaisan, says our brethren there did not kill a wife who was unfaithful."
- NEW: "A dialogue from Edessa, told by the pupils of Bardaisan, says the Christians there did not kill a wife who fell into impurity."
- Passage: cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml, Book of the Laws of Countries, lines 68982-68984 ("nor do those who are in Edessa kill their wives or their sisters when they commit impurity, but they withdraw from them, and give them over to the judgment of God").
- Why: records/syr/source/syr.source.bardaisan-book-of-laws.md treats the dialogue as a named comparandum, never this world's own voice, so "our brethren" is dropped; the reply now credits the dialogue of Bardaisan's school. The reviewer's "written down by Bardaisan's pupils" was not used: the turn's existing "told by the pupils of Bardaisan" already stood and was passed. "fell into impurity" follows ruling 6 ("unfaithful" narrowed "commit impurity").
- `confidence.divergence_note` not touched (divergence_note is not mine to change; it already says "commits impurity").
- Left for the project lead: whether a comparandum text should answer a pastoral question at all (ruling 7).
