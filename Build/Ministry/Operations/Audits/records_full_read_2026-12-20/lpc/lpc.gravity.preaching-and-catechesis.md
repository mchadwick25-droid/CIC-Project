Sentences read: 33 | supported+fair: 27 | stretch: 3 | unsupported: 1 | contradicted: 2 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

# lpc.gravity.preaching-and-catechesis

## Changes

1. Field `description`, paragraph 2. OLD: "The pastor's office depends on it as its main task." NEW: "The pastor's office leans on it." Class: STRETCH (ranking "main"); no vendored passage ranks preaching as the pastor's main task. Possidius shows it as constant work: cic/texts/possidius_vita-augustini_weiskotten1919.txt, lines 4935-4937 ("Up to the very moment of his last illness he preached the Word of God in the church incessantly").
2. Field `description`, paragraph 4. OLD: "This concern is the channel through which outside pressure reaches an ordinary believer. That is how this world tends to respond: it turns crisis into teaching. The plague is the clearest case. It produced no new concern and no new practice, only a treatise, and that treatise came entirely through preaching and teaching." NEW: "This concern is one channel through which outside pressure reaches an ordinary believer. Often this world answers a crisis with teaching. The plague shows it. Cyprian wrote On the Mortality to his people. Pontius tells how he gathered the people and taught them mercy, even toward enemies. Then the work of care was shared out among them, each as he was able." Classes: STRETCH ("the channel", "the clearest case") and CONTRADICTED ("no new practice, only a treatise"). Passage: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 27955-27994 (Pontius, Life and Passion SS9-10): "On the people assembled together in one place he first of all urged the benefits of mercy ... loved even his enemies"; "Thus the ministrations are constantly distributed according to the quality of the men and their degrees. Many who, by the straitness of poverty, were unable to manifest the kindness of wealth, manifested more than wealth, making up by their own labour a service dearer than all riches"; "what is good was done in the liberality of overflowing works to all men".
3. Field `manifestations[2]`. OLD: "De Mortalitate, Cyprian's treatise answering the plague of c. 249-262: a pressure that produced teaching, not new structure". NEW: "De Mortalitate, Cyprian's treatise for his people in the time of the plague: a pressure answered with teaching, and with shared care as well". Classes: UNSUPPORTED SPECIFIC (the date range c. 249-262 is in no vendored passage of this world; the ANF heading gives only an editor's "a.d. 252") and CONTRADICTED ("not new structure", same Pontius passage). On the Mortality itself: anf05 from line 46655.
4. `use_note.status` reviewed -> provisional.
5. `sources`: the Cyprian treatises locus pointed to the removed body; replaced with "On the Lord's Prayer; On the Mortality". Added lpc.source.pontius-life-and-passion-of-cyprian with locus SS9-10 for the changed sentences.

## Checked and left as it is

- Recurs in Augustine's sermons and Tractates on John, the works for those preparing for baptism, and Cyprian's On the Lord's Prayer: sources vendored (npnf106, npnf107, augustine_de-catechizandis-rudibus files; anf05 line 44621). FAIR.
- Links to Valerianic persecution, plague, Donatist split, Manichees and Pelagians: FAIR as statements of what the concern touches (Epistle LXXXI; On the Mortality; Augustine's anti-Donatist, anti-Manichaean and anti-Pelagian volumes npnf104, npnf105).
- "Often this world answers a crisis with teaching": kept as FAIR in softened form; On the Mortality and Augustine's controversial works answer pressures with teaching.
- Interaction statements (supports three concerns; no link shown with four others): internal classification, left.

## Held claims

None.

## Confidence

None.

## Removed body (verbatim)

```
Taken from Doc_04 §3 (Candidate 4). relations[] carries all three of Doc_04 §6's own Interaction Matrix edges for Candidate 4 (Reinforcing with G1, Reinforcing with G2, Reinforcing with G7) -- G1 and G2 appear as edges on their own records, so G7 is the only edge this record's own row adds, not the only gravity-level relationship G4 has in total -- and the gravity<->force edges (1B-3, 2A-1, 2A-2, 2A-3, 2A-4, the last four an expansion of Doc_08 §5's own prose set-reference 'every force in Cell 2A', cross-checked against lpc_Force_Index.md §3's own identical expansion) named above.
```

## Not settled

- The `name` field reads "Preaching and Catechesis as the Primary Mode of Formation". "Primary" is a ranking no passage supports and it sits uneasily with the record's own "supporting" classification and use_note. Names are not changed in this pass; flagged for the project lead.
- The other source loci (catechising, creedal works, sermons, tractates) still read "see this record's own body text"; the body is now removed. They were not tied to a changed sentence, so exact loci were not supplied. A follow-up should give each an exact locus.

## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/lpc_full_read_review_round1_part3_2026-12-20.md.

- B1 (`name`, "the Primary Mode of Formation"): not applied. The `name` field is left for the project lead by instruction. I searched the record's other spoken fields for "primary", "main", "chief" used as a ranking of preaching and found none to fix: `use_note.means` "brought the main concerns to believers" ranks the other concerns, not preaching. Ruling 1 is the same item and is left for the lead too.
- B2 (`description` paragraph 2). OLD: "The pastor's office leans on it. But nothing else leans on it the way three concerns do: the pastor's office, the discipline of penance, and keeping communion. It is the channel through which those concerns are taught and enforced." NEW: "The pastor's office leans on it. Other concerns do not lean on it the way they lean on three others: the pastor's office, the discipline of penance, and keeping communion. It is one channel through which the pastor's office and penance are taught." Applied as worded. Grounds: the record's own `not_for[1]` ("a claim that other concerns lean on it as they lean on the office, penance and communion") and paragraph 3 ("It supports three concerns: the pastor's office, the discipline of penance, and grace and human incapacity. No link has been shown with four others: keeping communion, ..."), and its `relations` (pastoral office, penitential discipline, grace and human incapacity; no keeping-communion link). The old words made keeping communion lean on preaching. "and enforced" dropped too: no passage read shows preaching enforcing anything. Paragraph FK 7.95, FRE 69.7.
- N1 (`description` paragraph 4). OLD: "It also connects to every outside pressure that kept bearing on the world. These are the Valerianic persecution, ..." NEW: "It also connects to outside pressures that kept bearing on the world. Among them are the Valerianic persecution, ..." Applied as worded. Stretch (universal): the world also has records/lpc/force/lpc.force.decian-persecution-libelli-system.md and records/lpc/force/lpc.force.vandal-invasion-siege-of-hippo.md, which the closed list left out.
- N2 (`sources[2]` to `sources[5]` loci pointing to the emptied body). Applied in other words: each now names the work and its exact span in the vendored file. Catechising: npnf103 lines 23938-26841 (div "On the Catechising of the Uninstructed."; line 23961-23968 Retractations quote, "You have requested me, brother Deogratias"). Creedal works: npnf103 lines 26842-28131 ("A Treatise on Faith and the Creed."), 28132-28695 ("Concerning Faith of Things Not Seen"), 30450-31037 ("On the Creed." with "A Sermon to the Catechumens.", lines 30455-30457). Sermons: npnf106 lines 9332-21762 (div1 "Sermons on Selected Lessons of the New Testament."). Tractates: npnf107 lines 455-13625 (div1 "Lectures or Tractates on the Gospel According to St. John."). No spoken sentence changed for this.
- Date 20 (`manifestations[2]`). OLD (after pass): "Cyprian's treatise for his people in the time of the plague: a pressure answered with teaching, and with shared care as well". NEW: "Cyprian's treatise for his people in the time of the plague of c. 249-262: a pressure answered with teaching, and with shared care as well". Span restored as at ff184f9a; the pass's other change in the line kept.
