# lpc.term.certificates-letters-of-peace

## Changes
1. senses.informational. OLD: "What actually arrives is often not that: a name, and an open door behind it". NEW: "But Cyprian hears that some certificates are not that: a name, and an open door behind it". Class: stretch (frequency). Passage: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 29935-29940, Epistle X 4: "For I hear that certificates are so given to some as that it is said, 'Let such a one be received to communion along with his friends'". Cyprian reports this of some certificates, not of most.
2. use_note.not_for line 3. OLD: "a claim that the confessors' side is heard beyond one general letter". NEW: "a claim that the confessors who granted peace speak for themselves beyond a few short letters". Class: false limit (the guard told the voice to deny that the confessors speak anywhere but Epistle XVI). Passage: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 30696-30703, Epistle XXI 2, Lucian, a confessor, to Celerinus: "all of us whom the Lord has condescended in such tribulation to call away, by our letters, by mutual agreement, have given peace to all." Epistle XX (lines 30536-30665) is the confessor Celerinus asking Lucian for peace for his sisters. The record's own senses.evidential already names Epistles XX-XXI, so the old guard also contradicted the record.
3. sources[0].locus. Added Epistles XX-XXI with lines 30536-30665 and 30696-30732, since senses.evidential relies on them and the locus did not name them. Short quote "have given peace to all" matches line 30703.
4. use_note.status reviewed to provisional (spoken fields changed).
5. Body cut (see below).

## Checked and left as it is
- "thousands of certificates": cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 30204-30205, Epistle XIV 2: "thousands of certificates were daily given, contrary to the law of the Gospel".
- Naming by name and the friends clause: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 29933-29946, Epistle X 4.
- Epistle XVI as the one confessors' certificate: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 30386-30391: "to all, concerning whom the account of what they have done since the commission of their sin has been, in your estimation, satisfactory, we have granted peace". Epistle XXI is a letter between confessors about granting peace, not a certificate carried by a lapsed person, so "the confessors' own certificates survive only in one general letter" (divergence_note, senses.evidential) was left.
- Count in senses.evidential: 42 hits of certificate(s) in the Cyprian division of cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml (lines 27373-59723), 38 with editorial notes removed. Matches the record.
- The existing locus line ranges for Epistles X, XIV, XVI were reopened and match.

## Held claims
None.

## Confidence
None. citation_specificity A and verified-direct now hold for every passage the record relies on.

## Removed body (verbatim)
```
Derived from Doc_06 §2.4 and Lexicon-Chunks/lpclex019_certificates-letters-of-peace.md. world_word is the singular 'certificate'.
```

## Not settled
None.

## Round 1 review fixes

Review: lpc_stretch_fix_review_round1_part2_2026-12-20.md.

- F10 (non-blocking), applied in other words, `senses.evidential`. Class: record-talk. No claim changed.
  - OLD "certificates survive only in one general letter of theirs" NEW "Of the confessors' own certificates, we have only one general letter of theirs".
  - OLD "Epistles XX-XXI do preserve two confessors writing" NEW "Epistles XX-XXI do give two confessors writing".
  - OLD "as close as our record comes to their own side." NEW "the nearest we come to hearing their own side."
  - Also, in the same field and of the same kind: OLD "re-verified at source, scoped to his own division" NEW "counted in his own division"; OLD "the figure that attests the term" NEW "the figure that counts".
- Whether `senses.evidential` is spoken at all is the lead's question; this only removes the named record-talk words.
