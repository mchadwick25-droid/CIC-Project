# Notes: syr.term.ewangeliyon-da-mhallete

## Changes
1. `plain_meaning`. OLD: "The 'Gospel of the Mixed': the one continuous Gospel story we read and heard in worship. Tatian wove the four accounts into a single narrative around 172. For some two hundred years, 'the Gospel' in our churches meant that one unfolding story, not four separate books." NEW: "The Gospel woven into one: the four Gospel accounts joined into one continuous story. Our own story of Addai tells how the people of Edessa came day by day to hear it read. It calls the harmony the Diatessaron. No writing of ours from our years calls it the Gospel of the Mixed." Classes: held name used as the record's opening gloss (syr.dw.gospel-harmony Held claim 1); worship reading as plain fact (now as our story of Addai tells); unsupported specifics ("around 172", "for some two hundred years"). Passages: cic/texts/addai_doctrine-of-addai.txt, line 65 (people "came to the prayer of the service, and to the reading of the Old and New Testament, of the Diatessaron"); anf09 Borgian subscription, lines 10422-10424 ("a compilation from the four Gospels", per the gospel-harmony evidence file). New limit tested: grep of all of cic/texts for mhallete, mehallete, da-mhal, "Gospel of the Mixed": only cic/texts/malech_history-of-the-syrian-nation-and-old-evangelical-apostolic-church-of-the-east_1910.txt (a 1910 modern work, not a world source); the gospel-harmony reviser also searched the Syriac root in the Parisot Aphrahat, Patrologia Syriaca and Ephrem Syriac-Latin files: 0 hits.
2. `senses.informational`. OLD: "The harmonized single-narrative Gospel (Tatian's Diatessaron, c. 172) that served as the standard lectionary text of Syriac-speaking churches through this world's whole window - Aphrahat quotes it; Ephrem wrote a commentary on it." NEW: "The Gospel told as one story, woven from the four. A Greek history says Tatian made this weaving and called it the Diatessaron. Our story of Addai tells of it read before the people of Edessa, with the Old and New Testament." Classes: unsupported specific (c. 172); universality ("standard lectionary text ... whole window"); held claims (Aphrahat quotes; Ephrem's commentary). Passages: Eusebius HE IV.29.6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 26424-26426 and 26433; addai line 65.
3. `senses.evidential`. OLD: "The harmony's content and use are well attested; the text itself survives only indirectly (commentary, translations, disputed fragments). Whether the Syriac name 'da-Mhallete' was in use within the window is genuinely unresolved - Ephrem himself just says 'the Gospel'." NEW: "An Arabic copy keeps the harmony's shape. It opens with John's word on the Word and runs straight on into Luke. It cannot give you our own Syriac words. Of our own writings, only our story of Addai names the harmony, and it calls it the Diatessaron." Classes: record-talk and unsupported claims ("well attested"; "Ephrem himself just says 'the Gospel'", which rests on the unvendored commentary). Passages: cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 2195-2211 (opens with John 1, runs into Luke 1); the diatessaron source record (the Arabic witnesses shape and order, never Tatian's Syriac wording). Limit tested: "Diatessaron" and "Tatian" in npnf213 (editor's introduction only, lines 12594-12603 and 13666), the prose refutations (editors' notes only), Hallock, the Chronicle of Edessa and the Odes (none). Eusebius names it, but he is a Greek writer, not "our own".
4. `quick_meaning`. OLD: "The one woven Gospel story we read in worship. The four accounts were joined into a single telling, and people simply called it 'the Gospel'." NEW: "The one woven Gospel story. The four accounts were joined into a single telling, and our story of Addai tells of it read before the people." Classes: worship reading as plain fact; unsupported claim about what people called it (the only naming text of ours, addai line 65, says Diatessaron). Named in syr.dw.gospel-harmony notes.
5. `use_note.means`. OLD: "Ewangeliyon da-Mhallete, the Gospel of the Mixed, is Tatian's harmonized single-narrative Gospel, the standard Gospel text of Syriac-speaking churches throughout our years." NEW: "The name stands for the Gospels woven into one story, which our own story of Addai calls the Diatessaron." Class: universality (named in syr.dw.gospel-harmony notes).
6. `use_note.status`: reviewed -> provisional.
7. `sources`: added precise loci for the Arabic harmony (lines 2195-2211), the Doctrine of Addai (line 65) and Eusebius IV.29.6. Existing entries left.

## Checked and left as it is
- `senses.personal` ("one unbroken story of Jesus from beginning to end"): fair to the harmony's shape (anf09 lines 2195-2211).
- `use_note.not_for` items: all still true and consistent with the changes.

## Held claims
- "around 172" (Tatian's date): no vendored passage gives it. Needed: a vendored dated witness.
- Aphrahat quoting the harmony; Ephrem's commentary; "people simply called it the Gospel". Needed: a vendored edition of Ephrem's Commentary on the Diatessaron.

## Confidence
None changed.

## Removed body (verbatim)
```
A Tier 2, CT-tagged entry. The CT contest (the vernacular name's
earliest secure attestation is unresolved - Theodoret's Greek account
vs the Syriac Eusebius gloss, per Crawford) is carried in the
evidential sense and in syr.contested.diatessaron-name. Peshitta stays
excluded as a term (name first attested with Moses bar Kepha, d. 903);
the Diatessaron-to-Peshitta transition itself is handled in
syr.contested.rabbula-peshitta and the ending forces.
```

## Not settled
- `senses.translational` keeps "the four 'separated' Gospels displaced it only after this world's window closed". No passage read in this pass dates the change (Rabbula's rule is not vendored, per syr.dw.gospel-harmony notes). It was not among the claims the revision named; left and flagged.
- `false_friend[1]` keeps "the harmony survives only in fragments and translations" (record-talk "survives" in a false_friend label). Not in question; left.
- `world_word` stays "Ewangeliyon da-Mhallete": the record exists for that name. The spoken fields now say no writing of ours from our years uses it; whether the term record should stay in the world at all is for the lead (see syr.contested.diatessaron-name).

## Round 1 review fixes
Review file: syr_stretch_fix_review_round1_part2_2026-12-20.md. 
- N1, applied as worded. senses.informational. OLD: "Our story of Addai tells of it read before the people of Edessa, with the Old and New Testament." NEW: "Our story of Addai tells how the people of Edessa heard the reading of the Old and New Testament, of the Diatessaron." Passage: cic/texts/addai_doctrine-of-addai.txt, line 65 (as above).
- R14, applied as worded (dash removed). senses.translational. OLD: "'Was your Bible the same as ours?' - the Scriptures largely yes, but the Gospel came as one woven narrative, not four books; the four 'separated' Gospels displaced it only after this world's window closed." NEW: "'Was your Bible the same as ours?' The Scriptures largely yes, but the Gospel came to us as one woven story, not four books." Class: unsupported timing limit; no vendored passage dates the change.
- R15 and N7, applied in other words. false_friend[1]. OLD: "a surviving book (the harmony survives only in fragments and translations)" NEW: "a book we hold whole in our own tongue (an Arabic copy keeps the harmony's shape, not our own Syriac words)". Class: record-talk and an unsupported "fragments". I did not keep the reviewer's "we have the harmony only in other tongues": "only" is a limit I could not test across every vendored file, so I stated what the Arabic copy is (cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 2195-2211), matching this record's own evidential sense ("It cannot give you our own Syriac words").
- R16: for the lead; left.
