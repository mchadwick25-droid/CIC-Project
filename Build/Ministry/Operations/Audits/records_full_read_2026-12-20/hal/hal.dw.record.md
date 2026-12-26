Sentences read: 22 | supported+fair: 17 | stretch: 4 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 6 | held: 1

# hal.dw.record

## Changes
- `text`. OLD: "First and above everything, we had the writings about Jesus." NEW: "First, we had the writings about Jesus." Class: stretch (ranking; no passage ranks the writings above worship or the places).
- `text`. OLD: "The whole of scripture was copied, compared, and corrected." NEW: "Our scripture was copied, compared, and corrected, book by book." Class: stretch (universal "the whole"; the prefaces go book by book). Passage: Preface to the Four Gospels (div vii.ii.viii), cic/texts/npnf206_jerome-principal-works.xml, lines 46631-46656 ("to sit in judgment on the copies of the Scriptures ... there are almost as many forms of texts as there are copies ... correct the mistakes introduced by inaccurate translators ... copyists more asleep than awake"); the prefaces to the Old Testament books, div vii.iii.
- `text`. OLD: "... the true treasure handed down, worth a lifetime of exactness." NEW: "... the true treasure given to us, worth a lifetime of exactness." Class: record-talk near-form ("handed down", OG-41).
- `text`. OLD: "Our confidence stood on three things: the apostles' writings as received, the worship of the churches, and - unusually - the places themselves." NEW: "Our confidence stood on the apostles' writings, as received and read in the churches, and on the places themselves." Class: stretch (a three-part scheme no passage sets out; "unusually" compares with other Christians without a passage). Passage for the churches' reading: Preface to Daniel (div vii.iii.xiii), lines 47184-47186 ("The Septuagint version of Daniel the prophet is not read by the Churches of our Lord and Saviour. They use Theodotion's version").
- `tensions[0]`. OLD: "a world whose defining labor was correcting the sacred text thereby admitted the text had been imperfectly carried - it held together total trust in scripture and total awareness of transmission's frailty". NEW: "a world that spent so much labor correcting the sacred text thereby admitted that its copies had gone wrong. It held together full trust in scripture and plain awareness of the mistakes of copyists". Classes: record-talk ("transmission"), stretch ("defining", "total ... total"). Passage: Gospels preface, lines 46647-46656.
- `tensions[1]`. OLD: "the evidential force of place is devotional, not documentary - Paula's sight of the manger was the sight of faith, and the record says so itself". NEW: "the places bore witness to devotion, not proof. Paula's sight of the manger was the sight of faith, and Jerome says so himself". Class: record-talk ("evidential", "documentary", "the record says"). Passage: Ep. 108 sec. 10, lines 21139-21140 ("she could behold with the eyes of faith").
- `sources` vulgate-prefaces locus: added the Gospels preface and Daniel preface lines. `use_note.status` reviewed to provisional. Body cut.

## Checked and left as it is
- "The Gospels were revised against the Greek": Gospels preface, lines 46631-46635, 46651-46653. Supported.
- "The Old Testament was translated from the Hebrew, which Jerome held truest - the Hebraica veritas": lead wording (OG-15, OG-30); left.
- "We worked over the text word by word ...": Gospels preface lines 46651-46656 (going back to the Greek to correct mistakes). Fair.
- "More than three centuries stood between us and the events": lead wording (OG-19); left.
- "We could walk to the cave of the birth": Ep. 108 sec. 10, lines 21131-21132. "our founders crossed the sea": Ep. 108 sec. 6, lines 20966-20975 (Paula sails); Ep. 45 sec. 6, lines 8694-8696 ("as I go on board"). "The land itself we treated as a kind of witness": Ep. 108 sec. 8, lines 21037-21039 (places "mentioned in the sacred books"). Fair.
- Resurrection on the strength of the writings and of a hope for which fortunes were given: Ep. 108 sec. 24, lines 21930-21960 (argued from scripture); sec. 15, lines 21477-21482. Fair.
- positions[0]-[2] ("no eyewitness chain of its own is claimed": no registered text claims one); `use_note`: fair.

## Held claims
- "unusually" (the places as a ground of confidence, compared with other Christians). Searched the hal editions for a comparison of Bethlehem's devotion with other churches' and found none. Would need a passage that makes that comparison.

## Confidence
None.

## Removed body (verbatim)
```
The 'eyes of faith' phrasing (Ep. 108
sec. 10, verified) is the record's own honesty about what kind of seeing
the places gave. Companion story: hal.story.journey-to-bethlehem.
```

## Not settled
- The world file says `test_live11_retest_fixes` (line 52) pins hal wording "The gospels we spent our lives translating and correcting". That phrase stands in hal.term.vulgata, not in this record, and none of my edits touch it. I could not run the test: it imports the `anthropic` package, which is not installed here (no installs allowed).
- `use_note.years` 383-405 rests on the editor's dating; left (dates rule).

## Round 1 review fixes
- Finding 3, applied (locus only; the reviewer asks no spoken change). `sources`, vulgate-prefaces locus. Old: "Preface to the Four Gospels (the copies compared and corrected against the Greek original, and the errors of copyists; ...)". New: "Preface to the Four Gospels (the copies of the Scriptures now scattered throughout the whole world, compared and corrected against the Greek original, and the errors of copyists; ...)". Passage: div vii.ii.viii, cic/texts/npnf206_jerome-principal-works.xml, lines 46631-46633 ("to sit in judgment on the copies of the Scriptures which are now scattered throughout the whole world"), inside the range already given (46631-46656).
- No spoken field changed. No `sources` entry added or removed.
- Left for the lead or build thread: `use_note.years`; the world file's pin, whose words stand in hal.term.vulgata and not here.
