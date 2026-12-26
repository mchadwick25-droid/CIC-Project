# hal.term.virginitas

Sentences read: 13 | supported+fair: 7 | stretch: 3 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 6 | held: 0

## Changes
1. senses.evidential. OLD: "The theological argument survives in Jerome's own exhortation and polemic. That virginity held superior standing in this world's self-understanding is widely accepted; that any one articulation's severity speaks for the whole community is not - Jerome's own Roman friends tried to withdraw his harshest book from circulation." NEW: "Jerome teaches it in his letter to Eustochium and in his books against Jovinian. Rufinus, who wrote against Jerome, tells how our friend Pammachius took those books off sale at Rome. So many readers had taken offense at them." Class: record-talk ("survives"); scholarly-consensus talk ("widely accepted") voiced; the withdrawal story rested only on unregistered Epp. 48-50 and was told with a plural ("friends") and "tried". The registered passage is Rufinus's: Apology to Apronianus, Book II, sec. 38 (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 50530-50540): "You remember what you did when I had sent my books against Jovinian to Rome ... They were read by a great many people, and almost every one was offended by them, you yourself, as was believed, amongst them. Did you not on that occasion withdraw from circulation the copies which had been exposed to sale publicly in the forum". It is a hostile witness, so it is voiced as Rufinus's telling.
2. senses.personal. OLD: "To choose it was to choose against the whole expected shape of a senatorial daughter's life - and the choice was defended with words sharp enough to wound." NEW: "To choose it was to turn from the whole expected shape of a noble daughter's life. The choice was defended with words sharp enough to wound." Class: unsupported specific ("senatorial": Ep. 22 and Ep. 108 do not use it); Ep. 22 sec. 15 (cic/texts/npnf206_jerome-principal-works.xml, 5840): "a virgin of noble birth in Rome". Split for readability (old FK above 10).
3. senses.translational. OLD: "... in an explicit ranking this world argued for publicly and was criticized for, then and since." NEW: "... marriage was honored as good and virginity as better. We argued for that order in public and were blamed for it in our own day." Class: stretch past the horizon ("and since" voices later criticism, which no registered passage carries). Passages: Against Jovinianus I.3 (cic/texts/npnf206_jerome-principal-works.xml, 34035-34036): "while we honour marriage we prefer virginity"; Rufinus II.38 as above.
4. false_friend, parenthesis. OLD: "even among this world's own friends". NEW: "even at Rome, where a friend withdrew the copies from sale". Class: stretch (plural; Rufinus names one friend, "as was believed"). Passage: Rufinus II.38 as above.
5. use_note.means. OLD: "Lifelong consecrated virginity, ranked above marriage in an explicit hierarchy that Jerome argued severely and that drew criticism even from friends." NEW: "Virginity kept for God for life, which Jerome set above marriage in hard words that upset many at Rome." Class: stretch (plural friends); readability (old FK 17.3). Passages: Ep. 22 sec. 19 (cic/texts/npnf206_jerome-principal-works.xml, 5965-5968): "I do not detract from wedlock when I set virginity before it ... Wedded women may congratulate themselves that they come next to virgins"; Rufinus II.38.
6. sources: ep22 and against-jovinianus loci given exact lines; NEW entry hal.source.rufinus-apology (license public-domain, copied from the nine existing entries).
7. use_note.status reviewed to provisional.

## Checked and left as it is
- plain_meaning and quick_meaning ("highest"): Against Jovinianus I.3 (cic/texts/npnf206_jerome-principal-works.xml, 34040-34056): the hundred-fold is the crown of virginity, sixty widows, thirty marriage. Supported.
- informational (a foretaste of the redeemed life): Against Jovinianus I.36 (cic/texts/npnf206_jerome-principal-works.xml, 36267-36270): "In the resurrection of the dead they will neither marry nor be given in marriage, but will be like the angels. What others will hereafter be in heaven, that virgins begin to be on earth." Ep. 22 sec. 19 (cic/texts/npnf206_jerome-principal-works.xml, 5992-5993): "Now paradise is your home too."
- not_for (two lines): name claims not to make.

## Held claims
None. (The withdrawal is kept in the form Rufinus gives it.)

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from cleared Doc_06 entry 4 (hal_lex04), with the
Against-Jovinianus evidence (and the circulation-withdrawal episode, Epp.
48-50) added from this branch's step-2 pass. The severity-vs-uniform-voice
caution (Doc_05 section 9) is carried in the evidential sense.
```

## Not settled
- Possible widening for the project lead: Epp. 48-50 (to Pammachius, cic/texts/npnf206_jerome-principal-works.xml from line 9245) carry Jerome's own side of the withdrawal; unregistered, so not used. The source record hal.source.jerome-against-jovinianus names them in its work line.

## Round 1 review fixes
- Part 5, finding 4. Passages (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml): Rufinus's Apology, Book II, sec. 38, lines 50530-50540, "They were read by a great many people, and almost every one was offended by them"; sec. 44, lines 50742-50749, "men were already reading them and finding fault with them, he withdrew them from the hands of the readers".
  - false_friend[0] (applied as worded). OLD: "even at Rome, where a friend withdrew the copies from sale". NEW: "even at Rome, where, as Rufinus tells, a friend withdrew the copies from sale".
  - use_note.means (applied in other words). OLD: "Virginity kept for God for life, which Jerome set above marriage in hard words that upset many at Rome." NEW: "A virgin's life kept for God, which Jerome set above marriage in hard words that, Rufinus says, upset many at Rome." The reviewer's "Rufinus says" is used; the opening is reworded because the old opening with those two words added grades FK 10.02, over the limit of 10.
  - senses.evidential (same fault, not named by the reviewer). OLD: "So many readers had taken offense at them." NEW: "He says that many readers had taken offense at them." The offense also rests on Rufinus alone.
  - sources: the second telling (sec. 44, lines 50742-50749) added inside the existing Rufinus locus, as the reviewer suggested. No new entry.
- Left for the project lead: Epp. 48-50 (possible widening).

## Round 2 review fixes (applied by the build thread)

- OLD "We argued for that order in public and were blamed for it in our own day.'" NEW "We argued for that order in public. Rufinus says that many took offense at it.'" R2 part 5 finding 2 (non-blocking, outside the diff; hostile teller named): Rufinus, npnf203 lines 50535-50536: "They were read by a great many people, and almost every one was offended by them".

## Round 3 review fixes (applied by the build thread)

- OLD "Rufinus says that many took offense at it." NEW "Rufinus says that many took offense at Jerome's books on it." R3 finding 1 (non-blocking, wording pointer): Rufinus, npnf203 lines 50531-50536, says readers were offended by the books: "They were read by a great many people, and almost every one was offended by them".
