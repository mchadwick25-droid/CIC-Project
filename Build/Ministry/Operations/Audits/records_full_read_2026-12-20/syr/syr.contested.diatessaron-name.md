# syr.contested.diatessaron-name — full read, 2026-12-20

Sentences read: 8 | supported+fair: 4 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 3 | changed: 4 | held: 3

Vendored files searched: addai_doctrine-of-addai.txt, npnf201 (Eusebius), npnf203 (Theodoret, Jerome), npnf213 (Ephrem, Aphrahat), ephraim_prose-refutations_mitchell1912-1921.txt, anf08, anf09 (Arabic Diatessaron and Hogg's introduction), aphrahat_demonstrations-2-7_hallock1932.txt, palladius_paradise-v1-syriac_budge1907.txt, chronicle-of-edessa_cowper.txt, barhebraeus vol. 3, synodicon-orientale (terms: Diatessaron, mixed, Mhallete, Mepharr, Distinct Gospel, Evangelion). No vendored file gives the Syriac name da-Mhallete.

## Changes
1. `held_against[0]`. OLD: "Ephrem's own commentary never uses 'Mixed'/Diatessaron-type terminology at all - he says simply 'the Gospel'". NEW: Ephrem's commentary on the harmony is not among this world's vendored texts, so its wording cannot be checked here; the one text of this world's own that names the harmony, the Doctrine of Addai, calls it the Diatessaron in Phillips's English (his St. Petersburg manuscript confirming that reading against Cureton's unclear Ditornon), and does not call it the Mixed. Class: rests on unvendored text (the Armenian commentary is not vendored; npnf213 line 12594 and npnf201 lines 26449-26452 only report it). Passage: cic/texts/addai_doctrine-of-addai.txt, line 65: "came to the prayer of the service, and to the reading of the Old and New Testament, of the Diatessaron"; note 62, lines 219-221: "In the text of Cureton is Ditornon ... The reading of the St. Petersburgh MS., as we see, confirms Dr. Cureton's supposition."
2. `held_against[1]`. OLD: "Theodoret's famous confiscation account (420s-430s) is in Greek and never uses the Syriac phrase - it attests suppression, not the name". NEW: Theodoret's account, as Hogg and McGiffert report it, tells of more than two hundred copies held in respect in the churches, which he replaced with the four Gospels; as reported it attests suppression, not the name; Rabbula's canon, a few years earlier, orders the Distinct Gospel read in all the churches, and "mixed gospel" there is Hogg's own gloss. Class: stretch ("famous") and rests on unvendored text (Haer. Fab. I.20 is not vendored, so "never uses the Syriac phrase" cannot be tested). Passages: cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 1914-1923 ("A few years earlier Rabbula, Bishop of Edessa (d. 435), had said: ... 'Let the presbyters and deacons give heed that in all the churches there be provided and read a copy of the Distinct Gospel,' i.e., not the harmonized or mixed gospel ... Theodoret (loc. cit.) found more than two hundred copies of the work 'held in respect in the churches'"); npnf201, McGiffert on HE IV.29, lines 26439-26442 ("he found a great many copies of it in circulation in his diocese ... he replaced it by the four Gospels").
3. `use_note.means`. OLD: "... contested, since Ephrem says only 'the Gospel'." NEW: "... contested, since the one text of ours that names the harmony, our story of Addai, calls it the Diatessaron." Repeat of change 1. Limit tested by the search above.
4. `sources`: loci added for syr.source.diatessaron-arabic-harmony (lines 1910-1923), new entries syr.source.doctrine-of-addai (line 65; lines 219-221) and syr.source.eusebius-historia-ecclesiastica (lines 26437-26443).
5. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- `claim`: the contested claim itself.
- `concedes`: normative use inside the window: Doctrine of Addai line 65 (the people heard the reading of the Diatessaron day by day); npnf213 Gwynn's introduction, lines 13666-13668 ("he seems sometimes to follow the Diatessaron, which ... was in the hands of his contemporary Ephraim"). The term record does call the name the tradition's later designation (records/syr/term/syr.term.ewangeliyon-da-mhallete.md, plain_meaning: "No writing of ours from our years calls it the Gospel of the Mixed").
- `use_note.not_for`: guard lines; none forces a false statement.

## Held claims
- "Ephrem's own commentary never uses 'Mixed'/Diatessaron-type terminology at all - he says simply 'the Gospel'". Needs a vendored text of Ephrem's Commentary on the Diatessaron.
- That Theodoret's account "is in Greek and never uses the Syriac phrase". Needs a vendored Haereticarum Fabularum Compendium.
- "per Crawford's peer-reviewed work, the name's earliest secure Syriac witness may be an anonymous gloss in the Syriac translation of Eusebius's Ecclesiastical History, roughly contemporary with Theodoret - the dating is unresolved in either direction". Crawford has no source record and no vendored text; the Syriac Eusebius is not vendored.
Files searched before holding: as listed at the top.

## Confidence
None changed.

## Removed body (verbatim)
```
canon_cells is deliberately empty: this is a naming-dating contest
about this world's own vocabulary, not something lived by participants
directly - the F2-I cell is served by the term and gravity records
themselves.
```

## Not settled
- Dates: `held_against[1]` "(420s-430s)" for Theodoret's account rests on the standard chronology (Hogg gives Rabbula d. 435 and Theodoret "a few years" later); left as it is.
- The etic fields remain above grade 10, as before.

## Round 1 review fixes

Finding 5 (non-blocking), `held_against[0]` and `use_note.means`: applied, with the limit sharpened.
- held_against[0] OLD: "The one text of this world's own that names the harmony, the Doctrine of Addai, calls it the Diatessaron in Phillips's English, ...; it does not call it the Mixed"
- NEW: "The one text of this world's own that gives the harmony a name of its own, the Doctrine of Addai, calls it the Diatessaron in Phillips's English, ...; it does not call it the Mixed. Aphrahat, quoting its opening words, calls it only the Gospel of our Saviour, as Parisot reads him"
- means OLD: "... since the one text of ours that names the harmony, our story of Addai, calls it the Diatessaron."
- means NEW: "... since our story of Addai, the one text of ours that gives the harmony a name of its own, calls it the Diatessaron."
- Why the limit wording changed: once Aphrahat's "Gospel of our Saviour" stands in held_against, "the one text that names the harmony" would read as false; "a name of its own" keeps the limit true (reviewer's search for Diatessaron, mixed, Mhallete, Mepharr, Distinct Gospel across syr files found no other title).
- Passages: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, Dem. I.10, lines 24764-24766 ("as is written in the beginning of the Gospel of our Saviour:—In the beginning was the Word"); cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt, Parisot's preface, lines 2262-2265 ("Sicut scriptum est in capite Evangelii Vivificatoris nostri : In principio erat Verbum » ; his revera Diatessaron orditur").
- Added two `sources` entries with these loci (syr.source.aphrahat-select-demonstrations; syr.source.aphrahat-demonstrations-parisot), license public-domain.
- Parisot's "mixtum, ut vocant Syri" (line 2258) not added: listed for the project lead by the reviewer.
