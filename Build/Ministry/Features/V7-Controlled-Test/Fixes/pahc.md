# pahc record fixes for OG-52 (2026-12-16)

Scope: the faults logged in `Build/worlds/pahc/Open_Gaps_Tracking.md`, "OG-52. Record faults found in the V9 reading, 2026-12-14". Only logged faults were fixed. No depth or source-accuracy rewrite was made for the Rigor-Comparison score drops. No `modern_rendering` was written or changed. No `use_note.means` of an analytic contested_claim was changed. Edited files are all under `records/pahc/`.

Source files (all under `cic/texts/`):
- A = `anf01_apostolic-fathers-justin-irenaeus.xml`
- B = `anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml`
- D = `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml`
- E = `npnf201_eusebius-church-history-life-of-constantine.xml`
- C5 = `anf05_hippolytus-cyprian-caius-novatian.xml`

## Faults fixed

| fault (as logged) | record id | field | before (short) | after (short) | source passage opened |
|---|---|---|---|---|---|
| 1 Clement 1: "unrequested letter" | pahc.story.first-clement-corinthian-dispute | modern_contrast | "an unrequested letter correcting another church's leadership choices" | "a letter correcting..."; adds that whether Corinth asked is debated ("the points respecting which you consulted us" / "the matters in dispute among you") | A, 1 Clement ch. 1 ("the points respecting which you consulted us"); the second reading is the third reader's note, not in the Library |
| same | same | divergence_note | no note on the reading | adds "Contested whether Corinth had asked ... debated, not settled either way" | A, ch. 1 |
| same | same | telling | "The church at Rome answered with a long letter" | "wrote a long letter"; adds that the first lines speak of "the points respecting which you consulted us" and "We have not settled whether Corinth had asked for it" | A, ch. 1 |
| 1 Clement 1: "from outside" | pahc.witness.our-own-failures | positions[1] | "sent to correct another church's decision from outside" | "sent to correct another church's decision ... may have asked ... debated" | A, ch. 1 |
| same | same | divergence_note | none on the reading | adds the debated reading | A, ch. 1 |
| Didache 15:1 names bishops and deacons "together with" the prophets | pahc.term.prophetes | plain_meaning | "the settled offices of overseer and elder are taking the prophet's place" | "One manual tells communities to appoint bishops and deacons, who also render the prophets' service, and to honor them together with the prophets" | D, Didache ch. 15, vv. 1-2 (viii.iii.xv-p2) |
| same | same | quick_meaning | "Settled offices are slowly taking the prophet's place" | "One manual honors bishops and deacons together with the prophets" | D, ch. 15 |
| same | same | use_note.means | "settled offices are in places taking the prophet's role" | "one manual has bishops and deacons render the prophets' service and honors them together with the prophets" | D, ch. 15 |
| "common yet harmless" given as Pliny's judgment in text, informants' claim in positions | pahc.witness.outsider-view | text | "He described it as common yet harmless" | informants said the meal was "common yet harmless"; Pliny's own aside is that this is "not the characteristic of a nefarious superstition" | E, HE 3.33 (McGiffert's note, Pliny Ep. 10.96, "they affirmed ... a meal, common yet harmless (which is not the characteristic of a nefarious superstition)") |
| same | same | positions[2] | "a meal they themselves called, in his own recorded phrase, 'common yet harmless.'" | "a meal, 'common yet harmless.' He added that this is not the mark of a wicked superstition." Sentences shortened | E, HE 3.33 note |
| same (worship details came from the informants, not the torture) | same | tensions[0] | "part of what he learned came from two enslaved women he tortured" | informants were people who said they had left; "the letter does not say the worship details came from them" | E, HE 3.33 note: the tortured women come after the meal, and he "found nothing except a superstition depraved and immoderate" |
| ministrae: "cannot say" vs title vs not community's | pahc.witness.outsider-view | text | "Whether we used that word ourselves, we cannot say" | "Whether we had a name of our own for them, we cannot say" | E, HE 3.33 note: "two female slaves who were called deaconesses (ministræ)" |
| no grave can be shown (Vatican) | pahc.witness.outsider-view | text, positions[0], sources | "No grave or building from our own time can be shown to be ours" | "can be shown with certainty to be ours"; adds Gaius: "I can show the trophies of the apostles" at the Vatican and the Ostian Way; whether graves "we cannot say" | E, HE 2.25.6-7 (Caius under Zephyrinus); C5, Caius fragment I |
| "went looking for us" | pahc.limit.material-remains | statement | "a Roman governor went looking for us. He found two of our women" | "had people brought before him as Christians. Some who had left us told him how we met. He also had two of our women tortured" | E, HE 3.33 note: "those who have been brought before me as Christians"; Trajan: "They are not to be searched for" |
| worship account placed after the torture | same | statement | torture sentence first, then "What he wrote down afterward" | informants' account first; torture second; "What he wrote down" | E, HE 3.33 note (meal described before the torture) |
| "the only outside description" | same | sources[0].locus; new source row | "this world's only outside, non-Christian description of its worship" | "an outside, non-Christian description"; adds the Lucian source row | `lucian_works-vol4-peregrine_fowler1905.txt` line 1049 (Christians "worship a man", sacred writings read in prison, goods in common) |
| no grave / burial claim | same | statement, use_note.means | "No building tied to us survives. No burial or inscription does either." | "can be shown with certainty to be ours" plus the Gaius sentence | E, HE 2.25.6-7 |
| 1 Clement 42 does not say writings and testimony stand level | pahc.witness.scripture-and-testimony | positions[0], text, use_note.means, sources loci | "read alongside living apostolic testimony ... Neither one stood below the other" | The apostles preached and appointed successors (Clement 42, 44); the memoirs were read, then the president instructed (Justin FA 67); "Which of these weighed more, no text of ours says" | A, 1 Clement ch. 42 and 44; A, Justin First Apology ch. 67 |
| "no voice explained" how Jesus and the Father are both God (Justin FA 46, 65) | pahc.witness.jesus-as-god | positions[1], text, divergence_note, sources | "None of this world's own six primary voices explains how..."; "No one whose writing survives explained" | Ignatius gives no account; Justin gives one: Christ first-born of God and the Word, second place, the Spirit third; "no settled account" | A, Justin FA ch. 13, 46, 65 |
| widens Ignatius's "our God" to the whole world | same | text | "We can tell you plainly that we called him God" | the phrase is Ignatius's; "We worshipped Jesus as the Son of the true God" (Justin FA 13) | A, Ephesians salutation; A, FA ch. 13 |
| same fault copied in the demonstration | pahc.demo.center-jesus-as-god | exchange[1].text | "none of us whose writing survives ever wrote out. We did call him God." | "Ignatius never wrote out"; Justin's account added | same as the two rows above |
| ministrae: title two women carried | pahc.limit.womens-own-words | statement, sources.locus | "Two women among us carried the name ministrae - a title of service, of office" | "A Roman governor's letter names two women of ours ministrae. That is his Latin word for them. Whether we gave them a title of our own, we cannot say." Also "our record" became "our letters" and "our record cannot say" became "no letter of ours tells" | E, HE 3.33 note "who were called deaconesses (ministræ)" |
| ministrae: not the community's own | pahc.term.ministrae | world_word, divergence_note, senses.informational | "Pliny's word, not the community's own"; "The word is his" | "Pliny's Latin word; whether the community had a title of its own for them is not known" | E, HE 3.33 note |
| rival eucharist (gravity) | pahc.gravity.boundary-drawing | manifestations[2] | "refusing a rival teacher's separate eucharist while holding to the one eucharist under the community's own bishop (Smyrnaeans 8)" | "keeping the one eucharist under the community's own bishop (Philadelphians 4; Smyrnaeans 8). Ignatius does not say the teachers he opposes held a eucharist of their own; he says they stay away from it (Smyrnaeans 7)" | A, Ignatius Smyrnaeans 7 ("They abstain from the Eucharist and from prayer"), Smyrnaeans 8, Philadelphians 4 (v.vi.iv) |
| rival eucharist (story) | pahc.story.one-eucharist-under-bishop | absent_detail, narrative_tier_justification, modern_contrast | "refusing a rival's table"; "refusing any other"; "a real, live rival threat" | "refusing a gathering held apart from the bishop"; "pressed in his own letters at a time of real disagreement" | A, Smyrnaeans 7-8 |
| `pahc.force.boundary-drawing` | pahc.force.boundary-drawing | none | already says "He does not say they held a rival eucharist" | no edit; the two other records now agree with it | A, Smyrnaeans 7 |
| presbyterion named for the elders-only council | pahc.witness.what-we-never-settled | text | "a council of elders - the presbyterion - led" | "the elders - the presbyteroi - led together as a council" | A, Ignatius Ephesians 4 (presbytery "subject to the bishop and the presbytery", "fitted ... to the bishop"); A, 1 Clement 44, 47 (presbyters) |
| states the single-bishop pattern plainly where the authority and episkopos records say Contested | same | confidence.formation_confidence, divergence_note, text | Widely Accepted; "one bishop ... was the whole shape of how we held together" | Contested; "there seems to have been one bishop"; "Ignatius pressed for that shape. How many towns held it, we cannot say" | `pahc.gravity.authority-consolidation` and `pahc.term.episkopos` (both Contested); A, Ignatius Ephesians 4 |
| Papias claims contact (no one claims an eyewitness) | pahc.witness.how-we-know | divergence_note, tensions[0], text, use_note.not_for[0], sources | "none claims to"; "None of this world's own primary voices claims direct personal contact with an eyewitness"; "Contested/Inferential-Thin" | "none claims to have seen Jesus"; Papias asked those who followed the elders and named Aristion and the presbyter John as "the disciples of the Lord"; Eusebius says Papias was "a hearer of Aristion and the presbyter John"; rated Contested | E, HE 3.39.3-7 |

## To check against the source: fixed (the source confirmed a fault)

| fault (as logged) | record id | field | before (short) | after (short) | source passage opened |
|---|---|---|---|---|---|
| enslaved left no words (Hermas, Vision 1.1) | pahc.witness.what-we-never-settled | positions[1], text, divergence_note | "left no words of their own at all" | "left almost no words of their own"; Hermas says the man who raised him sold him to Rhode in Rome; another copy says the man sold a young woman | B, The Pastor of Hermas, Vision First ch. I ("sold me to one Rhode in Rome"; editor's note on the Vatican reading) |
| "two things" (Marcion, Easter date) | pahc.witness.god-and-argument | positions[1], text, tensions[0], use_note.means, sources | "What this world actually argued about ... was two things" | "most" of the arguing was leadership and Christ's real suffering; also Marcion ("another god greater than the Creator") and the Easter date (Polycarp and Anicetus kept the peace) | A, Justin FA ch. 26 and 58 (Marcion); E, HE 5.24.16-17 (Polycarp and Anicetus) |
| "says only" (Didache 14.2, 15.3) | pahc.witness.prayer-and-struggle | text | "Our manual says only that no one should speak to a person who wronged another" | "Our manual tells us to reprove one another in peace, and that no one should speak to a person who wronged another until that person repents" | D, Didache ch. 14 v. 2 and ch. 15 v. 3 |
| generalizing one community's manual (apostolic-practice) | pahc.witness.apostolic-practice | positions[0], text, use_note.means | "This world claimed apostolic origin openly"; "We said it plainly, and often" | "Two of this world's texts claim apostolic origin"; "We cannot say that every community among us spoke this way" | A, 1 Clement ch. 42, 44; D, Didache title |
| generalizing one practice (marriage-and-wealth) | pahc.witness.marriage-and-wealth | positions, text, use_note.means | "Marriage, among us, was not simply a private matter"; "with the rich and the poor among us" | "In Ignatius's teaching, marriage ..."; "with the rich and the poor, the servants of God"; means scoped to Ignatius and Hermas | A, Ignatius to Polycarp ch. 5; B, Hermas Similitude Second |
| quote not verbatim in marriage-and-wealth (found while re-verifying) | same | positions[1] | the rich man's wealth 'nourishes' the poor man's prayer | 'assists him in his necessities' and 'rich in intercession' | B, Similitude Second ("refreshes the poor, and assists him in his necessities"; "rich in intercession and confession") |
| editor's bracketed "[truly]" given as Ignatius's words | pahc.witness.who-was-jesus | positions[0], text | "he truly ate and drank"; "truly died" | "he ate and drank"; "and died" ("truly" kept on born, persecuted, crucified, raised) | A, Trallians 9: "who was truly born, and did eat and drink ... He was truly crucified, and [truly] died" (the second "truly" is bracketed by the editor) |
| same, copied in the demonstration | pahc.demo.center-who-was-jesus | exchange[1].text | "He truly ate and drank ... and truly died" | "He ate and drank ... and died" | A, Trallians 9 |
| quote not verbatim (found while re-verifying) | pahc.witness.who-was-jesus, pahc.demo.center-who-was-jesus | sources.locus; who-was-jesus positions[1] | 'made known to us through Jesus Thy Servant' | 'which Thou madest known to us through Jesus Thy Servant' | D, Didache ch. 9 v. 2 |
| Justin 67 "explained" for "exhorts" | pahc.witness.reading-scripture | positions[0], positions[1] (tensions), text, use_note.means | "then explained by whoever presided" | the one presiding "instructed" the people and "urged them to follow the good things read" | A, Justin FA ch. 67 ("the president verbally instructs, and exhorts to the imitation of these good things") |
| ministrae quote spelling (found while re-verifying) | pahc.term.ministrae | sources.locus, senses.informational | "(ministrae)" inside a quotation | "(ministræ)", as the vendored note prints it | E, HE 3.33 note |

## Checked, no fault

- `pahc.witness.outside-our-community`, "born before Christ or not": Justin FA 46 reads "He is the Word of whom every race of men were partakers; and those who lived reasonably are Christians ... as, among the Greeks, Socrates and Heraclitus ... and among the barbarians, Abraham, and Ananias, and Azarias, and Mishael, and Elias" (A, FA ch. 46). The record's reach to those before Christ is in the source. No edit.
- Same record, Justin's "barbarians": the record's "the barbarians' own righteous figures" matches Justin's own list above. No edit.
- Same record, "Didache 6:1 placed after baptism": no current record or voiced text puts 6:1 after baptism. The records that cite it (`pahc.force.two-ways-catechetical-inheritance`, `pahc.story.two-ways-catechumen`, `pahc.term.two-ways`) put the Two Ways teaching before baptism, as Didache 7 does (D, chs. 6-7). The fault is not in a record. No edit.
- "The catacomb line": the horizon sweep (OG-57) already removed the catacomb wording from voiced text. The remaining claim in `pahc.limit.material-remains` `why_sources_cannot_answer`, that the Roman catacombs fall at or after c. 200, agrees with Hippolytus, Refutation IX.7, which has Zephyrinus (bishop 199-217) set Callistus "over the cemetery" (C5, Hippolytus, Refutation Book IX (`anf05` line 13805); E, the editor note on Callistus at `npnf201` line 35522). Dura-Europos and the Abercius stone are not in the Library, so those two items in that sentence are not re-verified here. No edit.
- `pahc.force.boundary-drawing`: already says Ignatius "does not say they held a rival eucharist" (A, Smyrnaeans 7). It was the other two records that were wrong. No edit.

## Not fixable from the Library

- The Didache date "credited to Niederwimmer" (`pahc.source.didache` work line; `pahc.contested.didache-dating` claim and divergence_note): the Library has no copy of Niederwimmer's commentary (searched `cic/texts/` for the name; no hit). The attribution cannot be confirmed or corrected from a vendored passage. Not edited. Needs the commentary vendored, or a person to check it.
- "No grave can be shown" against the Vatican aedicula (c. 160-170): the aedicula is excavation evidence, not in the Library. The records now name Gaius's claim (E, HE 2.25.6-7), which is in the Library, and say whether those places hold graves "we cannot say". The aedicula itself is not named in any record. Whether to add it needs a vendored or cited excavation report.
- The alternative Greek reading of 1 Clement 1, "the matters in dispute among you": it is the third reader's note and is not in the vendored English. The records mark the reading as debated, as the log asks, and name the alternative only in non-spoken fields (`divergence_note`, `modern_contrast`) and in one `positions` line. The spoken text quotes only the vendored wording.

## Needs Opus rendering

None. No quote record was touched, and no `modern_rendering` needs to change. The quotes of the Pliny, Didache and Hermas passages in the records I edited sit inside `positions`, `text` and `locus` fields, not in `modern_rendering` fields.

## Noticed, not changed (outside the logged faults)

- `pahc.witness.what-we-never-settled` still says a council of elders was led "and no one felt anything was missing" (text and positions[0]). That is the unsupported claim logged for `monepiscopacy-consolidation` in OG-51. I left it, since OG-51 has its own owner and entry.
- `pahc.limit.enslaved-voices` says no text in the world was written by an enslaved person. Hermas's own Vision First ch. I (B) has the narrator say he was sold. `pahc.story.hermas-visions` already says "who says he was once sold as a slave". The limit record may need the same softening. Not logged in OG-52, not edited.
- `pahc.force.apostolic-testimony-inheritance` says scripture "was read next to the living testimony of the apostles". It is an etic force record and shares the claim I removed from `pahc.witness.scripture-and-testimony`. Not logged, not edited.
- Gaius's date: Eusebius places him under Zephyrinus (199-217), so he sits at the edge of this world's c. 200 close. The text says "as our years were closing". A reviewer may want to decide whether that is inside the window.
- Several edited records keep trailing process notes under the YAML (for example "Re-derived from the approved Doc_09 ..."). I did not remove them. The CLAUDE.md rule on commentary in live files applies to the pull request that carries this change.

## Quotes re-verified

Checked as exact text, ignoring whitespace and the vendored edition's footnotes between words. Result in each row: matches.

| record | quoted text | vendored locus |
|---|---|---|
| story.first-clement-corinthian-dispute; witness.our-own-failures | "the points respecting which you consulted us" | A, 1 Clement ch. 1 |
| story.first-clement-corinthian-dispute | "blamelessly and with honour" (in the body note) | A, 1 Clement ch. 44 |
| term.prophetes | "for they also render to you the service of prophets and teachers" (a footnote sits between "service" and "of") | D, Didache 15:1 |
| term.prophetes | "not every one that speaketh in the Spirit" | D, Didache ch. 11 |
| witness.outsider-view | "common yet harmless" (inside McGiffert's note) | E, HE 3.33 |
| witness.outsider-view; limit.material-remains | "I can show the trophies of the apostles" | E, HE 2.25.7; C5, Caius fragment I |
| term.ministrae | "who were called deaconesses (ministræ)" | E, HE 3.33 note |
| witness.jesus-as-god | "by the will of the Father, and Jesus Christ, our God" | A, Ephesians salutation |
| witness.scripture-and-testimony | "every race of men" | A, FA ch. 46 |
| witness.who-was-jesus | "which Thou madest known to us through Jesus Thy Servant" | D, Didache 9:2 |
| witness.who-was-jesus | "Jesus Christ our Lord gave His blood for us" | A, 1 Clement ch. 49 |
| witness.who-was-jesus | "who was truly born, and did eat and drink"; "He was truly raised from the dead" | A, Trallians 9 |
| witness.marriage-and-wealth | "with the approval of the bishop, that their marriage may be according to God, and not after their own lust" | A, Polycarp ch. 5 |
| witness.marriage-and-wealth | "assists him in his necessities"; "rich in intercession" | B, Similitude Second |
| witness.how-we-know; witness.reading-scripture | "the memoirs of the apostles or the writings of the prophets are read"; "as long as time permits" | A, FA ch. 67 |
| witness.how-we-know | "the living and abiding voice"; "the disciples of the Lord"; "Aristion and the presbyter John" | E, HE 3.39.4 |
| gravity.boundary-drawing | "Stop your ears"; "He was truly persecuted under Pontius Pilate"; "They abstain from the Eucharist and from prayer, because they confess not the Eucharist to be the flesh of our Saviour Jesus Christ" | A, Trallians 9; Smyrnaeans 7 |
| story.one-eucharist-under-bishop | "Take ye heed, then, to have but one Eucharist"; "For there is one flesh of our Lord Jesus Christ, and one cup to [show forth] the unity of His blood; one altar; as there is one bishop, along with the presbytery and deacons"; "Let that be deemed a proper Eucharist, which is administered either by the bishop, or by one to whom he has entrusted it"; "even as, wherever Jesus Christ is, there is the Catholic Church" | A, Philadelphians 4; Smyrnaeans 8 (the "[show forth]" gloss has an editor's footnote in the source) |
| witness.apostolic-practice | "The Teaching of the Twelve Apostles" | D, title |
| witness.prayer-and-struggle (check only, unquoted in the record) | "let no one that is at variance with his fellow come together with you, until they be reconciled"; "let no one speak, nor let him hear aught from you until he repent" | D, Didache 14:2; 15:3 |

Failed first, then fixed: the Didache 9:2 wording ("made known" for "madest known"), the Hermas "nourishes" quote, and "(ministrae)" for "(ministræ)". Each is in the tables above.

## Gate results

- `python -m engine.m10.cli records pahc`: PASS.
- `python -m engine.m10.cli regate pahc --base origin/main`: PASS after fixes. The first run found 14 readability findings on lines I had edited (FK above 10 or FRE below 60 in apostolic-practice, marriage-and-wealth, our-own-failures, outsider-view, reading-scripture, who-was-jesus). I shortened those sentences and the finding count went to 0. The remaining notes are "not a regression, already failed at the base" lines on records I did not change.
- Not run: package rebuild. The records change, so `packages/pahc` needs the usual rebuild before it serves.

## Round 2

Scope: the nine findings of `reviews/pahc_V7fix_R1_review.md`. Only `records/pahc/` was edited. No `modern_rendering` or quote text was changed. Source files as in round 1 (A = anf01, B = anf02, E = npnf201), plus `lucian_works-vol4-peregrine_fowler1905.txt`.

| finding | record, field | what was done | passage opened |
|---|---|---|---|
| F1 | pahc.demo.center-how-we-know, exchange[1].text, confidence.divergence_note, body note | Removed "None of us claims to have known an eyewitness ourselves". Now uses the fixed witness's words: Papias asked those who had followed the elders what the apostles had said, and named Aristion and the presbyter John as disciples of the Lord. The divergence_note now matches how-we-know (single level Contested; Papias; Eusebius reads him as a hearer). The body line that said the world's primary voices never claim contact was deleted. | E, HE 3.39.4 |
| F2 | pahc.demo.honest-limit-material-remains, exchange[1].text, sources[0].locus | "No building tied to us survives. No burial or inscription does either." became "No building, burial or inscription can be shown with certainty to be ours." "His letter is the only outside description of our worship that survives." became the limit's sentence "What he wrote down comes closer to an outside view of a meeting than anything we wrote ourselves." Locus now "an outside, non-Christian description". Pliny lines untouched. | E, HE 3.33 note; Lucian line 1049 |
| F3 | pahc.craft.chloe-voice, flavor_notes[table].note | "refusing a rival's table set up instead of one's own" replaced with keeping to the bishop's one table and not meeting apart from him. Reworded a second time to pass the readability gate. | A, Smyrnaeans 8 ("not lawful without the bishop either to baptize or to celebrate a love-feast"), Philadelphians 4 |
| F4 | pahc.limit.enslaved-voices, statement, sources[0].locus, use_note.means | "a single word any of them chose to write" and "the only place an enslaved member ... comes individually into view" removed. Statement now says "Of their own words we have almost none", gives Hermas (sold to Rhode in Rome; another copy says a young woman), and "no text of ours tells in their own voice". use_note.means says "almost nothing", to agree. | B, Pastor of Hermas, Vision First ch. I and the editor's note on the Vatican reading |
| F5 | pahc.witness.outsider-view (text, positions[0], sources); pahc.limit.material-remains (statement, sources) | Both Gaius sentences and the Gaius clause in positions[0] removed. The Gaius source rows removed from both records, since nothing now rests on them. "can be shown with certainty to be ours" kept. | E, HE 2.25.6-7 (Zephyrinus, 198/199-217), checked for the dating |
| F6 | pahc.story.first-clement-corinthian-dispute (divergence_note, modern_contrast); pahc.witness.our-own-failures (divergence_note, positions[1]) | The alternative Greek reading and "the third reader's note" removed everywhere. The records now cite only the vendored "the points respecting which you consulted us" (ch. 1, with the editor's note that the Corinthians asked) set beside ch. 47 "this rumour has reached not only us". Confidence ratings unchanged. In our-own-failures positions[1], "That wording is debated" became "The letter does not settle whether Corinth asked", and "The letter that survives" became "The letter we have". | A, 1 Clement ch. 1 (line 528) and ch. 47 (line 2055); anf09 line 15790 shows the same ch. 1 wording |
| F7 | pahc.story.first-clement-corinthian-dispute, telling | "We have not settled whether Corinth had asked for it" replaced with the later line: "Later it says of the quarrel, 'this rumour has reached not only us'." "Only Rome's letter survives" became "has come down to us". | A, 1 Clement ch. 1 and 47 |
| F8 | pahc.witness.how-we-know, text | "and it is said he heard them himself" dropped. The sentence ends at Papias's own claim. Eusebius's reading stays in tensions, divergence_note and sources. | E, HE 3.39.4, 3.39.7 |
| F9 | pahc.quote.two-female-slaves-who-were-called-deaconesses, modern_lens_note | "earliest outside evidence that women held a titled office" and "The office is attested by the interrogation" replaced: outside evidence that women held a recognized service, which Pliny names with a Latin word; whether it was an office is not settled. The body line "only outside description" became "an outside description". | E, HE 3.33 note (npnf201 line 19504) |

Reviewer's note on body text: the "only outside description" and "rival's eucharist/table" leftovers were removed from the bodies of the records edited this round (a grep of every edited record for "only outside", "rival's euch", "rival's table", "third reader" and "Gaius" now finds nothing).

### Quotes re-verified
Every quoted string in a field I edited was checked verbatim against the vendored file (whitespace and footnotes between words ignored): "the points respecting which you consulted us" (A, ch. 1, line 528); "this rumour has reached not only us" (A, ch. 47, line 2055). The Pliny quote record's `text` was not changed. No other quotation marks were added.

### Gate results
- `python -m engine.m10.cli records pahc`: PASS.
- `python -m engine.m10.cli regate pahc --base origin/main`: PASS. One readability finding (chloe-voice table note, FRE 58.5) appeared on my first wording and was fixed by rewording. The other lines are "already failed at the base" notes on records or lines I did not edit.

### For the owner
- 1 Clement 1, the Greek reading: not settled from the Library; a public-domain Greek edition would settle it.
- Didache date credited to Niederwimmer and the Vatican aedicula: unchanged from round 1.

### Needs Opus rendering
None.

### Noticed, not changed
- `pahc.limit.enslaved-voices` `why_sources_cannot_answer` still says the base has "no text authored by an enslaved person" and that Pliny's women are "the single individualized case". It is etic and unvoiced, but it disagrees with the Hermas wording now in the statement.
- `pahc.force.boundary-drawing` body still says "refusing a rival's eucharist". I did not edit that record this round.
- `pahc.figure.pliny` and `pahc.source.pliny-letters` bodies still say Pliny is the "only" outside description. I did not edit those records.
- Unvoiced Anthology-style `Smyrnaeans 8` quote with the editor's "[administered]" in `pahc.story.one-eucharist-under-bishop` text, and the "(ministrae)" edition spelling in `pahc.source.pliny-letters`: register for the next sweep, as the reviewer says.
- Record-talk ("survives", "attested") elsewhere in pahc left for the later sweep.
- `packages/pahc` needs a rebuild.

## Round 3

| Finding | What I did | Passage |
|---|---|---|
| R2-1 pahc.limit.enslaved-voices, why_sources_cannot_answer | Rewrote so it agrees with the statement: no text by anyone writing as an enslaved person; Pliny's two women are the only enslaved members described from outside; Hermas says he was once sold, with the Vatican reading as caveat. | B, Hermas Vision First ch. I (lines 647-650) |
| R2-2 pahc.limit.enslaved-voices, sources | Pliny row locus restored to Pliny-only content. Added a row for pahc.source.shepherd-hermas, locus "Vision First ch. I" with the Vatican note. | B lines 647-650 |
| R2-3 pahc.quote.two-female-slaves-who-were-called-deaconesses, body | Removed the commentary paragraph containing "for the an outside description". Quote text and modern_rendering untouched. | none |

Quotes re-verified: "sold me to one Rhode in Rome" appears only as the paraphrase "sold him to Rhode in Rome" (unchanged statement); the Vatican wording "sold a certain young woman" checked at B line 650. Gates: records pahc PASS; regate pahc --base origin/main PASS.

## Fit-to-gate pass (cosmetic)

Wording and length only; no claim, name, date, number, rating, source, quote or limit changed.

| record id | field | words before | words after | what was cut |
|---|---|---|---|---|
| pahc.witness.god-and-argument | use_note.means | 48 | 48 | full stop replaced by a semicolon (two sentences to one) |

## Changes outside the wording pass

- The live11 replay tests count one more cut each, from pahc Q1. The record `pahc.witness.jesus-as-god` now gives Justin's account, so the absence rule withholds the recorded sentence saying no one wrote that account out. The details are in `alx.md` under the same heading.
