# witt.force.papal-force-ongoing

Sentences read: 24 | supported+fair: 19 | stretch: 2 | unsupported: 1 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 1 | changed: 4 | held: 1

## Changes
1. description. OLD: "We hold the confession making this argument, while the practice the argument takes for granted is widely accepted." NEW: (removed). Class: rests on no vendored passage (an appeal to scholarly consensus, voiced as confidence talk). The AC sentence before it already carries the confession's own words (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 765-766, Article XXIII: "But now men, and that, priests, are cruelly put to death, contrary to the intent of the Canons, for no other cause than marriage.").
2. description. OLD: "We give the Roman side of this period only as the answering side quotes it." NEW: "The Confutation also speaks in its own Latin and German words." Class: FALSE LIMIT. The Confutation itself is vendored with a source record (witt.source.roman-confutation-of-the-augsburg-confession): cic/texts/corpus-reformatorum_v27-confutatio-et-apologia-confessionis-augustanae-lat-deu_bindseil1859.txt, lines 3645-3670, "RESPONSIO PONTIFICIA / CONPUTATIO AUGUSTANAE CONFESSIONIS ... Sacra Gaesarea Mnieatas" (Latin text begins; German from about line 12883 per the source record). The Apology's own Latin preface in the same file, lines 29070-29086, also confirms the reading before the princes and the refused copy ("quam cam Caes. Maiestas curasset etiam in consessu Principum praelegi ... rogauerunt sibi exhiberi exemplnm Confutac!onis ... Sed non potaenint id inqpctrare ... nisi pericnlosisainris conditlonibiis"). Added that source with these loci. The Apology source's locus also carried the same false limit ("the Confutation's own text is never independently vendored"); cut from the locus.
3. description. OLD: "and the confession speaks of 'the Church of Rome as known from its writers' (AC 631-633)" given as a name for the papal force. NEW: "and the confession, claiming agreement, speaks of ..." Class: STRETCH (misframing). AC lines 631-633 use the phrase to claim agreement with Rome: "there is nothing that varies from the Scriptures, or from the Church Catholic, or from the Church of Rome as known from its writers."
4. description. OLD: 'This shows in the Babylonian Captivity, "written against the bull''s year";' NEW: "This shows in the Babylonian Captivity, which closes on a rumor of new bulls against its author;" Class: UNSUPPORTED (a quoted span matching no vendored file; grep of all witt vendored files for "bull's year" finds nothing). Passage: cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 10412-10414, close of the Babylonian Captivity: "I hear a rumor of new bulls and papal maledictions sent out against me, in which I am urged to recant or be declared a heretic". Added source witt.source.luther-babylonian-captivity-of-the-church with this locus.

## Checked and left as it is
- Confutation read before the Emperor, copy refused: Ap 8447-8449 ("they were unwilling to exhibit to us a copy of their Apology") and CR 27 29070-29086 (above).
- "the adversaries": the Apology uses it throughout (e.g. Bente Apology lines 2359, 5407, 7683).
- Married priests (AC 765-766): verbatim.
- The fast and the seven hours: "the seven hours" is supported by Luther's own words, LC preface, cic/texts/luther_large-catechism_bente-dau1921.txt lines 70-72: "delivered from the unprofitable and burdensome babbling of the Seven Canonical Hours"; fasts by That Doctrines of Men are to be Rejected, v2 lines 15993-15998 ("it is an error and a lie to say that goldfasts, banfasts ... must be observed"). The Easter law: v2 15468-15470, the sixth Wittenberg sermon.
- "the pope... the Antichrist": v2 15024 (third Wittenberg sermon), "even as the pope has done, the Antichrist".
- LC 4327 "the old way under the Pope"; LC 4238-4241 "because the nonsense of the Pope has been abolished ... go one, two, three years, or even longer without the Sacrament": verbatim apart from the bracket.
- TT 3083-3084 "The Pope is a mere tormentor of the conscience": verbatim.
- "under the bench": LC 2808 "Papacy, where faith was entirely put under the bench".
- AC 797 "none are admitted except they be first examined": fair basis for "kept the gate".
- The links to the four gravities and to the vows teaching: fair synthesis, the record's own analytic frame.

## Held claims
- "the practice the argument takes for granted is widely accepted" (a consensus claim). Would need a vendored text with a source record in this world that reports executions of married priests apart from the AC's own complaint. Searched: AC, Apology (Bente), CR 27 Confutatio/Apologia, Currie letters (grep "married priest", "put to death").

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from the approved Doc_08 (Cell 2A, Force 2A-1). Cross-cell connections (Doc_08 §4): witt.force.parishes-state-as-reported (precondition-for); witt.force.inheritance-refused (enabled-by), witt.force.papal-force-initiating (enabled-by). Gravity linkage (Doc_08 §5): witt.gravity.justified-by-faith-alone (associated-with), witt.gravity.the-word (associated-with), witt.gravity.promise-and-sign (associated-with), witt.gravity.terrified-and-comforted-conscience (associated-with), witt.gravity.vows-chastity-and-marriage (associated-with), witt.gravity.embattled-christendom (associated-with), witt.gravity.hearers-and-repeaters-of-words (associated-with) -- precondition-for used exactly where Doc_08 §5's own text uses the verb 'generated' (or its own paraphrases, 'generated as the refusal of...', 'generated in response', 'generated from the inheritance refused') for this pair, associated-with for every other verb, matching Gallic's own precedent exactly (gallic.force.egyptian-standard: 'the founding relationship an initiating-cell force has to the gravity it originates'). Canon_cells left empty, matching fleet convention for gravity/force records.
```

## Not settled
- Dates: "1522-1531" in name; "Roman Confutation of 1530" (date rests on the source record and editors; left as it is).
- The record's sources list has no entry for the Large Catechism or the Table Talk though the description cites LC and TT lines; not added for unchanged sentences.
- confidence.divergence_note still says "Widely Accepted as to the practice the marriage defense presupposes"; unvoiced, left.

## Round 1 review fixes

Review: witt_full_read_review_round1_part4_2026-12-20.md.

- Finding 8 (non-blocking), applied as worded. Field `description`. Old: 'the catechism calls it "the old way under the Pope" (LC 4327), and the confession, claiming agreement, speaks of "the Church of Rome as known from its writers" (AC 631-633).' New: 'the catechism calls it "the old way under the Pope" (LC 4327). The confession, by contrast, claims agreement with "the Church of Rome as known from its writers" (AC 631-633).' Passage: cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 631-633, "there is nothing that varies from the Scriptures, or from the Church Catholic, or from the Church of Rome as known from its writers." The phrase names the church the confession claims agreement with, not the force.
- Dates restored: none listed.
- Left for the lead: "1522-1531" in `name`; "Roman Confutation of 1530" (editor's dating; dates rule). Build thread: LC and TT cited but not in `sources`.
