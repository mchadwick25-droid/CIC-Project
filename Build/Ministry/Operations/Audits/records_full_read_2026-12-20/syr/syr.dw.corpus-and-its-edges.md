# syr.dw.corpus-and-its-edges

Sentences read: 25 | supported+fair: 15 | stretch: 4 | unsupported: 1 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 2 | changed: 9 | held: 1

## Changes
1. text. OLD: "A short city chronicle, drawn from real archives, records..." NEW: "A short city chronicle, drawn from our city's archives, records..." Class: STRETCH (the authenticity judgment "real" is a later editor's; the chronicle itself only says the account was laid up in the archives). Decides: cic/texts/chronicle-of-edessa_cowper.txt, line 59 (flood entry, year 513): "Mar Yahab Bar Shemesh, and Kajuma Bar Magartat, the scribes of Edessa, recorded this event ... and Bar Din and Bulid, who are prefects over the archives of Edessa, received and deposited it".
2. text. OLD: "That line is the oldest dated word about us". NEW: "That line is the oldest dated word about a church of ours in Edessa". Class: STRETCH (ranking). The same chronicle carries earlier dated entries touching the church: line 47 ("In the year 449 Marcion forsook the Catholic Church") and line 49 (Bardesanes born, year 465). The flood entry (line 53, "they destroyed the temple of the church of the Christians") is the oldest dated entry about a church in Edessa.
3. text. OLD: "The beloved story of the king who wrote to Jesus is a legend. It was written down long after the king's day to give our church an apostolic beginning." NEW: "The beloved story of the king who wrote to Jesus runs on past the king's death. It reaches Palut, who received the hand from Serapion, bishop of Antioch. So it was written down after the king's day." Class: RESTS ON UNVENDORED/EDITOR (the lateness judgment and its purpose are later scholars'; Cowper's preface, an editor, gives a similar judgment). The milder form stands on the story's own text: cic/texts/addai_doctrine-of-addai.txt, line 87 ("And years after the death of Abgar the king ...") and line 89 ("Palut himself went to Antioch, and received the hand of the priesthood from Serapion, Bishop of Antioch"). "We tell it as our legend, not as our history" kept.
4. text. OLD: "The enslaved are missing." NEW: "The enslaved left no words of their own." Class: FALSE LIMIT as worded (slaves are spoken of, e.g. npnf213 line 28174 in Demonstration XXII, "The slave who is freed from his master"); what is true is that none of their own words is kept.
5. text. OLD: "The last decades before the synod are nearly blank." NEW: "For the last decades before the synod, our city chronicle gives mostly short lines on bishops, buildings and deaths." Class: FALSE LIMIT. Decides: chronicle-of-edessa_cowper.txt, lines 103-141, entries for years 684-721 (Ephraim's death, the Arian persecution and return, Barses, Eulogius, Cyrus, Silvanus, Pakida, Thomas's coffin brought in, Absamya's poems on the Huns, Diogenes).
6. text. OLD: "The Jewish answers to our teachers were not kept at all." NEW: "The Jewish answers to our teachers we hold only as our teachers tell them." Class: FALSE LIMIT. Decides: Aphrahat, Demonstration XXI.1-3, npnf213 lines 27419-27470: "a man, who is called wise amongst the Jews, questioned me, saying ..." with his question and his later "defence" given in the sage's report.
7. positions[1]. OLD: "'the earliest community fact is archival: a church building standing by the year of the great flood'". NEW: "'the oldest dated line about a church of ours in Edessa is archival: a church building destroyed in the great flood'". Class: STRETCH (same as 2).
8. use_note.means. OLD: "We say our core texts are securely dated and the flood line of 201 is our oldest dated word, though we cannot be sure it stood in the first writing, while the Abgar story is legend and many voices are missing." NEW: "We say our main texts are dated, the flood of 201 gives our first dated church, the Abgar tale is legend, and many of us left no words." Class: STRETCH (same as 2); also brought under the readability gate (old FK 16.2, new 9.8). The year 201 is kept.
9. sources: chronicle and Aphrahat loci given exact lines; syr.source.doctrine-of-addai added with lines 87-89.
use_note.status reviewed to provisional.

## Checked and left as it is
- "the sage's letters date themselves to the year": XXII, npnf213 lines 28557-28567 (written in the 648th and 655th years of the kingdom of Alexander).
- "Ordinary believers left no writings of their own", "The women of the covenant had not one line of their own kept": no vendored file of this world carries a work in their own name (searched the files named by records/syr/source/*.md).
- "Some of our arguments we hold only from our side": Ephrem's Prose Refutations give Mani, Marcion and Bardaisan in Ephrem's report only.

## Held claims
- "to give our church an apostolic beginning" (the purpose of the Abgar story). Searched addai_doctrine-of-addai.txt, chronicle-of-edessa_cowper.txt, npnf201 Eusebius, npnf213, npnf202, npnf203. No ancient vendored text states this purpose; it would need a later scholar's work, which in this world has only unvendored source records.

## Confidence
None.

## Removed body (verbatim)
```
Grounded in the transmission forces and syr.contested.edessa-origins. The flood entry reads 'they destroyed the temple of the church of the Christians', year 513 of the Greeks. The record carries 201 CE; the vendored edition's own footnote computes 202, an era-convention difference.
```

## Not settled
- Dates: use_note.means "the flood of 201" rests on the standard conversion of year 513 of the Greeks; the removed body notes the vendored edition computes 202. Left as is.
- "though we cannot be sure it stood in the first writing" (text) rests on later scholars' doubt about the church line in the flood entry; I found no vendored passage that raises it. Left as is (it lowers the claim).
- tensions line uses "the record" in a way that may read as record-talk; unchanged and not flagged by the gate.

## Round 1 review fixes

- Finding 1 (blocking, sources): applied as worded. The duplicate `license: public-domain` under the Addai entry was moved up under the Aphrahat entry's locus. Each source entry now has exactly source_id, locus, license (checked with a duplicate-key YAML load).
- Finding 6 (non-blocking): applied as worded. `text` OLD "That line is the oldest dated word about a church of ours in Edessa" NEW "That line is the oldest dated word about a church building of ours in Edessa". `positions[1]` OLD "'the oldest dated line about a church of ours in Edessa is archival: a church building destroyed in the great flood'" NEW "'the oldest dated line about a church building of ours in Edessa is archival: the great flood destroyed it'". `use_note.means` OLD "gives our first dated church" NEW "gives our first dated church building" (same fault, same fix; the year 201 is untouched). Passage: cic/texts/npnf201 (Eusebius, Church History I.13), line 9772, "These things were done in the three hundred and fortieth year." (a dated word about the church of Edessa, so "a church of ours" was too wide); cic/texts/chronicle-of-edessa_cowper.txt, line 53, "they destroyed the temple of the church of the Christians" (entry 8, year 513).
- Finding 7 (non-blocking, over-shrink): applied as worded. Added to `text` after the date sentence: "It tells that our church began from an apostle." Passage: cic/texts/addai_doctrine-of-addai.txt, line 29, "Judas Thomas sent to Abgar, Addai the Apostle, who was one of the seventy-two Apostles"; line 89, Palut "received the hand of the priesthood from Serapion ... from the succession of the hand of the priesthood of Simon Cephas". Addai locus extended to lines 29 and 87-89.
- Dates to restore: restored. `text` OLD (pass) "So it was written down after the king's day." NEW "So it was written down long after the king's day." The pass's "So" is kept. The span "long after" rests on later scholars as well as on the story's own reach (line 87, "years after the death of Abgar the king"); whether a vague span falls under the dates rule is the lead's question.
- Ruling on "though we cannot be sure it stood in the first writing": stands as a hedge (no change).
- Ruling on `tensions` "the record itself": not spoken; no change.
- Gate readability (m1_world): `positions[3]` OLD "'the silences are structural and named: laity, women''s own words, the enslaved, opponents'' own voices'" NEW "'our gaps are plain and named: common believers, the women''s own words, the enslaved, our rivals'' own voices'". Same claims, plainer words (FK 9.1, FRE 61.7).
- Left for the lead: "the flood of 201" in `means`; "long after"; "our city chronicle" (chronicler later than the window).
