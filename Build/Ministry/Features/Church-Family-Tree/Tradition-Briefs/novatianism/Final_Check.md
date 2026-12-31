# Final check: Novatianism (the church of Novatian and its Cathari communities)

**FIX, 12 changes, made.** The validator, on a scratch copy of the census with the card swapped in, now ends "0 errors, 4 warnings". The four warnings belong to other entries.

## What was checked

1. Each field against its evidence; the card's own text against bar 1 to 9.
2. The card against the census's existing entry, for changes `Card_Edits.md` does not list. The kept uncertain items and the short description change only as E1 and E3 say.
3. The plan's "To the card" list and the handover's "Sent to the card" list: each item is on the timeline or the open questions, except the canon of Constantinople (R155), now added.
4. Each quote: the rendering is word for word the brief's, and the printed wording stands at its file and lines (Hartel 4222-4223; Fausset 11708-11709; Hussey I 9868-9872 and 9912-9913; Hussey II 8685-8686), with the printed English at ANF 5 31758-31761, 63407-63409 and NPNF 2.2 3694-3697, 3720-3721, 16100-16102.
5. Second readings, against the renderings in `Source-Check.md`.
6. Timeline lines and headlines at their source lines: every headline; the lines for Novatian's making, the envoys, the baptism letters, Acesius in Socrates and Sozomen, Macedonius and Mantinium, Cyzicus, Julian, Sozomen II.32, Siricius, the Chronographer of 354, Theodosius and Leontius of Rome, John in Asia, Innocent, the laws of 413 and 428, Sozomen on village bishops, Chrysanthus's dates, and Leo.
7. Census rules of `steps/card.md`: one modern work, with one line on what it covers; the tree's name stated in the short description; quotation marks only around a source's words; American spelling; no audit file named.

The short description says rightly that the name is outsiders'. Eusebius, Nicaea canon 8 and Ambrose say they called themselves Cathari, the pure (npnf201 38265-38270; npnf214 3769; npnf210 33464-33465), and Augustine says they "are also called Novatians" after Novatus (augustine pl42 1725-1729). Katharoi is the census's own spelling of the entry name.

Own-reckoning phrases beside a year in the `when` fields ("about 384, in the sixth year of Theodosius") follow the tree's other cards and are not findings.

## Second readings (step 5)

| Quote | Verdict | Why |
|---|---|---|
| "Let them knock at the doors…" | minor | the checker keeps "sane", by all means |
| "He keeps the church unspoiled…" | minor | "guards", and "virginity" where the brief has purity |
| Acesius, "The council has laid down nothing new…" | minor | the checker keeps "for" and "from long ago and from the beginning" |
| "Set up a ladder, Acesius…" | same | |
| "A disagreement over the feast…" | minor | "separating from the church" where the brief has split the church |

None changes meaning. The Greek of Hussey's Socrates is an OCR scan with stray marks, but every word of each quotation stands legible in it, so the printed wording stays.

## Changes

All are in `novatianism.card.json` unless named otherwise.

1. **Step 5.** `quotationOriginals`: each of the five entries gets its `secondReading`, as in the table above.
2. **Bar 30, a quote's text.** The Acesius entry joins the brief's two spans with a comma and a capital.
   - Old: "The council has laid down nothing new, my emperor, This is how I received it"
   - New: "The council has laid down nothing new, my emperor. This is how I received it"
3. **Bar 30, headline.** No line in the period names Firmilian, and his letter (ANF 5 39424-40102) does not speak of Novatian. The lines are Cyprian's Letters 72 and 75.
   - Old: "Cyprian and Firmilian argue over their baptism"
   - New: "Cyprian argues against their baptism"
4. **Bar 4, date.** Basil's Letter 199 is dated only by its editor.
   - Old: "when": "375, by the editor's date"
   - New: "when": "the 370s"
5. **Bar 4, date.** Both Gregory of Nazianzus lines (Oration 39) are dated only by the editor's note; the line itself has him preaching at Constantinople.
   - Old: "when": "381, by the editor's note" (twice)
   - New: "when": "around 379 to 381, while Gregory was at Constantinople" (twice)
6. **Bar 4, date.** Jerome's Letter 42 has its year and its place only from the editor's heading (npnf206 8397).
   - Old: "when": "385, by the editor's heading"
   - New: "when": "late 4th century"
7. **Bar 30, headline and witness.** The last period names Socrates as its one witness and heads it with his day, but it also holds Sozomen, Augustine, Theodoret and Leo.
   - Old: "headline": "Socrates writes of Novatian churches in his own day", "witness": "Socrates of Constantinople"
   - New: "headline": "Writers of the fifth century tell of Novatian churches in their own day, and Leo of Rome receives a Novatian bishop and his people", and no `witness`
8. **Bar 30, plan item left off.** The plan and the handover send R155, the Constantinople canon, to the card; `briefSources` lists it, but no line gave it. Added before the Leo line:
   - New: "when": "5th century, date unknown"; "text": "A canon printed as the seventh of the council of Constantinople says that Arians, Macedonians, Sabbatians, Novatians, who call themselves Cathari or Aristori, Quartodecimans and Apollinarians are received when they give a written renunciation and anathematize every heresy. They are then sealed, anointed with holy oil on the forehead, eyes, nostrils, mouth and ears."; "reference": "Canons of Constantinople, canon 7, cic/texts/npnf214_seven-ecumenical-councils.xml lines 14977-14988"; "note": "Printed among the canons of the council of 381, but missing from the old Latin versions of the canons. Its date is not known; it sits here as the notes of the printed volume place it (lines 14946-14947, 14965-14971)."
9. **Bar 7, moved.** Leo says Donatus was converted "with his people" (npnf212 2684-2687); the line moved the phrase onto his presiding.
   - Old: "who has been converted from the Novatians, is to preside over the Lord's flock with his people, on condition"
   - New: "who has been converted from the Novatians with his people, is to preside over the Lord's flock, on condition"
10. **Bar 22, false belief.** The open question on Novatian's writings lists On the Jewish Meats and "a letter to his people" as if two works; they are one.
    - Old: "On the Trinity, On the Jewish Meats, a letter to his people, and the letter of the Roman clergy to Cyprian, whose writer Cyprian names as Novatian, are held whole."
    - New: "Three are held whole: On the Trinity; On the Jewish Meats, a letter to his people; and the letter of the Roman clergy to Cyprian, whose writer Cyprian names as Novatian."
11. **Bar 2, softened.** The open question on their faith leaves out Sozomen's word that Acesius agreed with the synod (npnf202 28067-28069), which the card's own timeline gives.
    - Old: "said the council of Nicaea set down nothing new on the faith. No held source says he signed the creed."
    - New: "said the council of Nicaea set down nothing new on the faith, and Sozomen adds that he said he agreed with the synod. No held source says he signed the creed."
12. **Bar 30, evidence not held, in `Card_Edits.md`.** E7 listed "accepted its creed" as not found, and E9 proposed dropping it from `why` and `floorNote`. Both now give the evidence below; E9 also gives the ruling on `end`.

## For Mark: entry fields

- **`why` and `floorNote`, "accepted its creed".** Held, as agreement, not as a signature. Socrates says the emperor asked Acesius whether he would agree to the creed, and he answered that the council had set down nothing new (I.10, npnf202 3692-3697). Sozomen says he answered that "he accorded in opinion with the Synod" (I.22, 28065-28070). No held source says he signed. Ruling: keep the clause, worded as the sources give it: `why` "...a Novatianist bishop, Acesius, was called to the Council of Nicaea in 325 and said he agreed with its creed"; `floorNote` "...and the Novatianist bishop called to Nicaea, Acesius, said he agreed with the council's creed".
- **`dates` and `end`.** `dates` ("c. 251 to after 438") holds: Socrates dates Paul's death by Theodosius's sixteenth consulate (VII.46, npnf202 21469-21471, 21490-21492), and Leo's letter on Donatus falls later. `end` (400) is contradicted by both. Ruling: `end` 438.
- E9's other notes stand for Mark as the card hand gave them: `why`'s "however much God might" tells Socrates's account where Eusebius differs.

## After the batch review

**PASS.**

Scope: the three changes under "After the batch review" in `Card_Edits.md`, the twelve earlier FIX items it confirms, and each card field that restates the mended brief.

1. **Nothing unlisted changed.** Since the card check (commit 0f3d12bf4), the card differs in three lines only: `shortDescription`, the witness of the period "Under Constantius", and the open question on the office of penitence. All three are listed.
2. **`shortDescription`, "Novatian, an elder,".** Held: Socrates calls him "a presbyter of the Roman Church" (R1, npnf202 14061-14082), Eusebius "a presbyter of the church at Rome" (R4), Jerome "presbyter of Rome" (R76). It matches the brief's 1.1.3, "Their elder Novatian". Putting the word after the name keeps it from reading as a byname. The rest of the field is unchanged.
3. **Witness, "the aged Novatian elder Auxanon".** Held: Socrates names "the aged Auxanon, the presbyter in the Novatian church" (npnf202 9025-9026) and "a very aged presbyter of the Novatian church" (R84, 3855-3857). It matches the brief's 1.8.1, "the aged elder Auxanon".
4. **Open question, "How the elder of penitence began."** Held: Socrates says that when the Novatians separated, "the bishops added to the ecclesiastical canon a presbyter of penitence" (npnf202 15894-15909), and names no city. It matches the brief's mended 2.5.1, "added an elder of penitence". The timeline line on the office (V.19, 15886-15914) already covers the widened rows; its "presbyter of penitence" reports Socrates in his printed term.
5. **The earlier twelve FIX items.** All stand on the card as `Final_Check.md` gave them; none changed since.
6. **Fields that restate the brief.** The brief's other mends do not reach the card. Its glosses on communion, on the twice married and on "the church they had left" are not restated there. The card's lines on the twice married (Nicaea canon 8; Epiphanius; Socrates V.22) give their sources' words. Marcian's timeline line ("then a presbyter of the Novatian church", R102) reports Socrates and agrees with the mended 3.1.4, "one of their elders". The open question naming Marcian among "their bishops" holds, since Marcian later became their bishop.
7. **Quotes.** All five `modern` renderings appear word for word in the mended brief. The Acesius entry joins the brief's two spans with a full stop. No quotation's file or lines changed, so the printed wordings and `secondReading` verdicts stand.
8. **Census rules and bar.** No British spelling or audit file name in the changed text. The new wording is plain.
