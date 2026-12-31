# Final check: Irenaeus of Lyon

Review 3 of 3, for the card brought into the new layout. The brief is settled and was not judged; its text is the reference for the card. Not opened: `Review.md`, `Revision.md`, `Outline_Check.md`, `Timeline_Check.md`.

**Verdict: FIX.** Four exact changes to the card and two to the entry fields listed in `Card_Edits.md`, all below. Each one can be settled by an exact change. None needs Mark.

## 1. Blind renderings

These were rendered from `Second_Reading_Requests.md` before the brief, the key or the card was read. Each is from the printed English the request names. No original language was named.

**irenaeus-of-lyon-01** (ANF 30994-30998). It is as if a skilled artist had made a beautiful image of a king out of precious jewels. Then someone took that likeness of the man completely apart, rearranged the gems and fitted them together into the shape of a dog or a fox, and a poorly made one at that.

**irenaeus-of-lyon-02** (ANF 31419-31425). As I have already said, the Church received this preaching and this faith. Though it is scattered across the whole world, it guards it carefully, as if it lived in one house. It believes these teachings as if it had one soul and one heart. It proclaims them, teaches them and hands them on in full agreement, as if it had only one mouth.

**irenaeus-of-lyon-03** (ANF 39849-39851). Eleutherius now holds the office of bishop, the twelfth in line from the apostles.

**irenaeus-of-lyon-04** (EUS 30807-30815). I remember what happened then more clearly than recent events. What we learn as children grows along with the mind and becomes part of it. So I can describe the very place where the blessed Polycarp sat when he taught, how he came and went, the way he lived, what he looked like, the talks he gave to the people, and the accounts he gave of his time with John and the others who had seen the Lord.

The scan was clean at every passage. At EUS 30812 a page-break tag splits "man-ner", and it reads as "manner".

## 2. The quotes

Every wording in `Second_Reading_Key.md` appears word for word in the brief and equals its card entry's `modern`. The Polycarp quote is two spans in the brief. It has one entry whose `modern` gives both spans in order, as the validator allows. Each `printed` wording was re-read and is verbatim at its file and lines: ANF 30994-30998, ANF 31419-31425 ("[of doctrine]" included), ANF 39849-39851, EUS 30807-30815, HIPP 10028 and TERT 43167.

| id | verdict | reason |
|---|---|---|
| irenaeus-of-lyon-01 | MINOR | "Choice small stones" and "carefully" follow the Greek kept by Epiphanius (HOLL 31908-31911: ἐπιμελῶς, ψηφῖδες ἐπίσημοι), where the print has "precious jewels". The picture and the act are the same. |
| irenaeus-of-lyon-02 | SAME | Every clause is kept. The Greek leaves the object of "guards" unstated (HOLL 32716-32717), so "them" for "it" changes nothing. |
| irenaeus-of-lyon-03 | SAME | The words are verbatim from the print. |
| irenaeus-of-lyon-04 | SAME | Every clause in the two spans is kept. The middle is left out where the brief tells it in the narrator's words. |
| "the blessed elder" (checked at card) | SAME | The print has "the blessed presbyter Irenæus" (HIPP 10028). The card's `uncertain` notes that "presbyter" is rendered "elder". |
| "a very exact inquirer" (checked at card) | SAME | The print has "Irenæus, that very exact inquirer into all doctrines" (TERT 43167). |

**Counts:** SAME 5, MINOR 1, MEANING 0.

Card changes from this table: set `secondReading` at release to "minor" for quotationOriginals[0], and to "same" for [1], [2] and [3]. The "checked at card" values for [4] and [5] stand. No `original` needs correcting. The Greek of [0] and [1] is held only as faulty OCR (χ printed for κ throughout), so under `roles/card.md` the English print rightly stands alone.

## 3. What changed (the brief)

The brief is unchanged, so there were no changed sentences to mark. I heard the brief once as the listener, against the card (bar 27). Every claim in the brief has a matching line or reference on the card, and the card contradicts none of them. The card's new `shortDescription` drops the brief's credit "Irenaeus says" (finding C1 below), and the proposed entry `why` drops it too (E1).

## 4. The card

These were checked with `Card_Edits.md` and `Card.existing.json`. Every field not listed in `Card_Edits.md` is word for word: `otherNames`, `knownFor`, `placeNote`, `role`, `keyWorks`, `briefReferences` and `legacy.remembered`. Each listed edit matches its description. All 56 timeline lines and 8 headlines were read against their cited lines. All but the two below hold.

Census rules: the keys are allowed and in the layout's order. There is one `quotationOriginals` entry per quoted span. Every cited file is in `sources`, no audit is named, and the spelling is American. The `briefSources` files all exist. This is an existing entry, so no `atlasId` is involved.

### Findings (BLOCKING)

**C1. `shortDescription`: bar 6 and bar 9.** "who claimed a secret teaching deeper than the apostles'" is an opponent's report in the card's own voice. Only Irenaeus makes this claim. The brief credits it ("his followers claimed, Irenaeus says"), and the outline's Do not say list bars its narrator-voice form.
- Old: `the followers of Valentinus, who claimed a secret teaching deeper than the apostles'.`
- New: `the followers of Valentinus, who claimed, he says, a secret teaching deeper than the apostles'.`

**C2. `uncertain[4]` ("Rome's bishops"): bar 27, with bar 3.** The new clause gives Peter Lampe's argument, with its date, on the card. Lampe is not held. A judgment or date that only a modern work makes stays off the card, and a modern work appears only in `modernWorks`. The outline sends Lampe to the card by name, and the change below keeps the name.
- Old: `Whether Rome then had a single bishop at its head, historians still argue, and Peter Lampe argues that it had none until near the end of the second century.`
- New: `Whether Rome then had a single bishop at its head, historians still argue, Peter Lampe among them.`

**C3. `timeline`, period "177", line 1, `note`: bar 27.** "sets the persecution beside the seventh year of Marcus Aurelius" is contradicted by the line's own source. The editor says the notice "is associated with the seventh year", then says that in the Armenian it "is not placed opposite the seventh year ... but is placed after it" (EUS-ed 26708-26717). The card's own `datesNote` says "places it after 167".
- Old: `Eusebius's Chronicle sets the persecution beside the seventh year of Marcus Aurelius, which led some to date it earlier.`
- New: `Eusebius's Chronicle associates the persecution with the seventh year of Marcus Aurelius, which led some to date it earlier.`

**C4. `timeline`, period "How he died is not known", line 2: bar 27, with bar 3.** No held old source supports the line. The claim that Jerome's commentary on Isaiah first calls him a martyr rests only on an editor's note (EUS-ed 24501-24505), and that commentary is not held. The rest of the line holds: Jerome's Lives of Illustrious Men 35 does not call him a martyr (NPNF3 40168-40199).
- `text` old: `Jerome, in a later commentary on Isaiah, is the first to call him a martyr; his Lives of Illustrious Men does not.`
- `text` new: `Jerome's Lives of Illustrious Men tells of his life and does not call him a martyr.`
- `reference` old: `Notes to Church History V.5; cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 24501-24505`
- `reference` new: `Lives of Illustrious Men 35; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml lines 40168-40199`
- `note` old: `The commentary on Isaiah is not held.`
- `note` new: `An editor's note says Jerome first calls him a martyr in a later commentary on Isaiah, which is not held.`

### Entry fields (in `Card_Edits.md`, for release)

**E1. `why` (proposed): bar 6 and bar 9, for the same reason as C1.**
- Old (proposed): `who claimed a secret teaching deeper than the apostles'.`
- New: `who claimed, he says, a secret teaching deeper than the apostles'.`

**E2. `modernWorks`: bar 27.** After C2, Lampe is named on the card, but he is not in `modernWorks`. Add a third entry: title `From Paul to Valentinus: Christians at Rome in the First Two Centuries`, author `Peter Lampe`, note `Covers the Christians of Rome in the first two centuries and how their church was led.` Release confirms the year and publisher, since neither is held.

The other entry-field proposals hold. `dates` "c. 177 to the late second century" and the `teaser` both hold. The 190 rightly goes.

### Notes (optional, not findings)

1. `Card_Edits.md` lists "toward the close of the second century" in `datesNote` as not found. It is held by plain counting: Eusebius puts Victor's succession "in the tenth year of the reign of Commodus" (EUS 31003). Nothing on the card needs to change.
2. The proposed `teaser` drops the "CE" that the Polycarp teaser carries ("Smyrna, c. 110 to 155 CE"). Release can match the era's form.
3. The card spells the river "Rhône" in the new timeline and "Rhone" in its older fields. Release can make them one spelling, though it need not.
