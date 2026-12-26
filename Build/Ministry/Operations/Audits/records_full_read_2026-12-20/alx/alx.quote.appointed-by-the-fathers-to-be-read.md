# alx.quote.appointed-by-the-fathers-to-be-read

Sentences read: 23 | supported+fair: 20 | stretch: 1 | unsupported: 0 | contradicted: 2 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

## 1. Changes
- `modern_lens_note`. OLD: "Esther sits in the middle category here, which surprises most modern readers. This is a bishop drawing a line in 367, not a description of what Alexandria had always held." NEW: "Esther sits in the middle category here, which may surprise a reader today. Athanasius says the canon was handed down and the middle books were appointed by the Fathers. He gives no time for that. The line as written here is his own, drawn in 367." Classes: STRETCH (frequency: "most modern readers", no passage) and CONTRADICTED (the letter itself presents the list as received, not new). Passage: cic/texts/npnf204_athanasius-select-works-letters.xml, lines 68763-68773, Festal Letter XXXIX sec. 3: "to set before you the books included in the Canon, and handed down, and accredited as Divine"; and lines 68817-68820, sec. 7: "appointed by the Fathers to be read by those who newly join us". Locus added to `sources` (sec. 3).
- `reading_card.reads_differently_today`. OLD: "Three kinds of book: canon, books for newcomers, and rejected books, with Esther in the middle. It is a line drawn in 367, not ancient Alexandrian practice." NEW: "Canon, books for newcomers, and rejected books, with Esther in the middle. He says the Fathers set the middle books; this list is his, of 367." Class: CONTRADICTED (same passages as above). Card source line extended with the sec. 3 and sec. 7 lines. Shortened to keep the card under its 120-word ceiling.
- `reading_card.open`. OLD: "Only an extract survives here." NEW: "This is only an extract." Wording rule (record-talk "survives"); the claim stands (the edition gives "From Letter XXXIX" fragments, lines 68714-68716). First sentence kept.
- `use_note.status`: reviewed to provisional (spoken fields changed).

## 2. Checked and left as it is
- `text` matches cic/texts/npnf204_athanasius-select-works-letters.xml lines 68817-68823 (sec. 7) character for character; quote-verbatim gate names no finding.
- `modern_rendering`: faithful; "teaching of godliness" for "word of godliness" is a fair rendering.
- Three categories (canon, read, apocryphal): sec. 7, lines 68817-68829 ("included in the Canon, the latter being [merely] read ... apocryphal writings ... an invention of heretics").
- `reading_card.source_says`: sec. 5-7, lines 68800-68829.
- `reading_card.historians_conclude`: the edition's heading "(For 367.)", lines 68714-68716; "He gives no time or place for that appointment" is true of sec. 7.
- `reading_card.open` first sentence ("He writes because some read apocryphal books, so practice varied"): fair; sec. 3 lines 68764-68767 says some "have taken in hand ... to reduce into order for themselves the books termed apocryphal, and to mix them up with the divinely inspired Scripture"; sec. 2 lines 68745-68755.
- `reading_card.setting` and `whose_view` ("to Egypt's churches", "for all Egypt"): fair; Festal Index heading, lines 64063-64069, letters sent "to the several cities and all the provinces subject to him".
- `use_note.not_for` line 1 kept: it names a claim (that Alexandria had always held the list) the letter shows as the bishop's claim, not proof of all practice.

## 3. Held claims
None.

## 4. Confidence
None changed.

## 5. Removed body (verbatim)
```
Opened for F4-E, served by alx.dw.apostolic alone, which cites Letter 39 for "the
received scriptures".

The same passage is already opened in another world as pahc.quote.appointed-to-be-read, with a
harder bound - for pahc the letter is 167 years past its closing edge. For alx it is late but
in-tradition, and the divergence notes differ accordingly rather than being copied.
```

## 6. Not settled
Dates: `modern_lens_note`, `reading_card.reads_differently_today`, `use_note.means` and `use_note.years` say 367; this rests on the edition's heading "(For 367.)" (lines 68714-68716), a modern editor's dating. Left as it is per addendum item 1.

## Round 1 review fixes

Review: alx_full_read_review_round1_part17_2026-12-20.md.

### Finding 6 (non-blocking, over-shrink): applied as worded
- modern_lens_note. Old ending: "The line as written here is his own, drawn in 367." New ending: "The line as written here is his own, drawn in 367. Later tellers say Clement wrote short accounts of Barnabas and the Apocalypse of Peter too. Neither book is on this list." ("Short accounts" follows Eusebius's "abridged accounts" in place of the reviewer's "notes".)
- sources: added alx.source.eusebius-historia-ecclesiastica, VI.14.1, npnf201 lines 34274-34282.
- Passages: cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, HE VI.14.1, lines 34274-34282: "he has given in the Hypotyposes abridged accounts of all canonical Scripture, not omitting the disputed books,—I refer to Jude and the other Catholic epistles, and Barnabas and the so-called Apocalypse of Peter." Athanasius, Letter XXXIX sec. 2-7, npnf204 lines 68745-68830: searched for "Barnabas", "Peter", "Apocal"; the only hit is "of Peter, two" (the epistles), so neither book is on either list.
- The removed 367-contrast sentence is not put back as it stood; the new sentences carry the supported contrast without saying what Alexandria "had always held".
