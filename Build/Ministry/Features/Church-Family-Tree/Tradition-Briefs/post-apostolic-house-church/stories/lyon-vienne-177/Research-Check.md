missed_sources: 9
row_faults: 6

# Research check: the witnesses of Vienne and Lyon, about 177

Checked 2026-12-10 by a fresh Opus hand. Read: `steps/research-check.md`, `steps/research.md`, `Focus.md`, `standard/rigor.md`, `Research.md`, the map `cic/corpus-map/post-apostolic-house-church.yaml`, and the Library. `python checks/check_record.py --research <folder>` prints only "the record is in step": it gives no `look` lines. `cic/texts/INDEX.sqlite` is not built, so the sweep searched file by file (grep) by names in Latin, Greek and English: Blandina/Blandin-/Βλανδ-, Pothinus/Photinus/Ποθειν-, Epagathus/Ἐπάγαθ-, Lugdun-, Vienne, "intra Gallias", "in Gallia … martyr", Epipodius, and the chronicles and passion collections (Sulpicius, Prosper, the Chronica minora, Bede, Ruinart, Acta Sanctorum, Gebhardt, Jerome's Chronicle and letters).

## Missed sources

### Held sources the file does not use

1. **Sulpicius Severus, Chronicle II.32** (Gaul, about 403). `sulpicius-severus_libri-qui-supersunt-chronica-vita-martini-lat_halm1866-csel1.txt` 4952-4955:
   > "sub u / Auielio deinde, Antonini filio, persecutio quinta agitata. ac tum / primum intra Gallias martyria nisa , serius trans Alpes Dei reli- / gione suscepta."

   (OCR: "nisa" for *visa*.) It adds a second later witness, a writer of Gaul, earlier than Gregory of Tours. Under Aurelius, son of Antoninus, the fifth persecution was set going, and "then for the first time martyrdoms were seen within Gaul", because the faith of God came late beyond the Alps. It goes under What came of them and Later memory. It also bears on the date: Sulpicius places the persecution under Marcus, as R47 does. Its "first martyrdoms in Gaul" is his own judgment and should be rated as his.

2. **The Passion of Epipodius and Alexander, II** (a Lyon passion, later than the letter; Ruinart prints it from manuscripts and the Bollandists). `ruinart_acta-martyrum-sincera-lat-grc_ratisbon1859.txt` 12923-12934:
   > "II. Isgitur principis Antonini Veri decimo septimo * imperii anno, cum / per provincias Gentilium furor desaeviret, praecipue in Lugdunensi urbe de- / bacchatus est," … "Nam post vastissimam Martyrum stragem, et / saevientiumpassionum crudelitatem, de qua etiam Christi famuli, quos tune / Alexan. Ulustrissimae urbes Vienna et Lugdunum tenebant, ad ecclesias Asiae et / der et Phrygiae scripta miserunt,"

   The file set Ruinart aside as "a Latin translation of Eusebius's extracts" (Sweep, Set aside). That reason fits his copy of the letter at 12130-12570. It does not fit this separate passion. Lyon's own later memory places this persecution in "the seventeenth year of Antoninus Verus", in the same terms as Eusebius. It says the rage was fiercest at Lyon, and it knows that the Christians of Vienne and Lyon wrote to Asia and Phrygia. It adds that many were known "by distinct sufferings and names" and that countless others "died in chains" or were cut down unnamed. It sets Epipodius and Alexander after "the very great slaughter". It is a later writer. Its date wording follows Eusebius, so it is no independent check on the year.

3. **Gregory of Tours, Glory of the Martyrs 49**: a part of a source the file already uses (S7, the same MGH file). `gregory-tours_opera-mgh-srm-1-lat_arndt-krusch1885.txt` 40386-40388:
   > "49. Igitur martyrio consummatus^ gloriosus Photinus* episcopus, qui Lugdu- / nensi'' praefuit urbi«= sacerdos, per^ certaminis nobilis meritum invectus est caelo*. / Cui et merito et sanctitate condignusf HereneusS-* successit episcopus,"

   The file set it aside as "about Irenaeus and Alexander's later shrine, not this happening". Its opening sentence is about this happening: Photinus (Pothinus), "made perfect by martyrdom", was carried to heaven "by the merit of a noble contest", and Irenaeus succeeded him. It is a second Gregory witness for What came of them (beside R55, R56, R58), and it has no row.

4. **Jerome, Letter 70 (to Magnus), 4**: Jerome is already S4/S5, but this is a different work. `npnf206_jerome-principal-works.xml` 16614-16616:
   > "of Irenæus" … "successor to the martyr Pothinus;"

   This is a third Jerome witness, about 397, that Pothinus was remembered as a martyr and Irenaeus as his successor. It goes under What came of them, with R55 and R56.

### Parts of their own source (S1) with no row

S1's parts in the core table were tested against the letter's own sections (Eusebius V.1.3-63, V.2.2-7, V.3.2-3). The following sections fall in no part, or in a part whose rows leave them out.

5. **V.1.6, second half: their own reason for enduring.** `npnf201_eusebius-church-history-life-of-constantine.xml` 26893-26897:
   > "And they joined battle with him, undergoing all kinds of shame and injury; and regarding their great sufferings as little, they hastened to Christ, manifesting truly that ‘the sufferings of this present time are not worthy to be compared with the glory which shall be revealed to us-ward.’"

   R4 stops at 26892, and the core table's part ends there too. This is the subject's own words for why they bore it (Romans 8:18). `Focus.md` asks for their own reasons. The theme "Their faith and reasons" has only two rows.

6. **V.1.16: the torturers wanted the witnesses, too, to speak the slanders.** 27041-27043:
   > "16. Then finally the holy witnesses endured sufferings beyond description, Satan striving earnestly that some of the slanders might be uttered by them also."

   It falls between the core table's parts (one ends at 27036, the next starts at 27054). It gives the purpose of the tortures that R14-R18 describe, so a reason that comes before the act has no row.

7. **V.1.36: the letter's own reading of the many kinds of death.** 27237-27248:
   > "“After these things, finally, their martyrdoms were divided into every form." … "For plaiting a crown of various colors and of all kinds of flowers, they presented it to the Father. It was proper therefore that the noble athletes, having endured a manifold strife, and conquered grandly, should receive the crown, great and incorruptible."

   This is inside the part "The first arena day (27237-27312)", but R27 starts at 27250. It is the letter's own frame for the arena days: many forms of death, given as one crown to the Father.

8. **V.1.57-58: the rage turned on the dead, and why.** 27433-27449:
   > "“But not even thus was their madness and cruelty toward the saints satisfied." … "For, through their lack of manly reason, the fact that they had been conquered did not put them to shame, but rather the more enkindled their wrath as that of a wild beast, and aroused alike the hatred of governor and people to treat us unjustly; that the Scripture might be fulfilled: ‘He that is lawless, let him be lawless still, and he that is righteous, let him be righteous still.’"

   This is inside the part "The bodies kept from burial" (27433-27504), but R39 starts at 27455. It gives the letter's reason for the treatment of the bodies: being beaten made governor and people angrier. It also holds the letter's citation of Revelation as Scripture.

9. **V.2.4: why the living refused the name "witness".** 27555-27561:
   > "4. They showed in their deeds the power of ‘testimony,’ manifesting great boldness toward all the brethren, and they made plain their nobility through patience and fearlessness and courage, but they refused the title of Witnesses as distinguishing them from their brethren, being filled with the fear of God.”"

   R42 ends at 27553 and R43 starts at 27563. This gives the reason (it would set them apart from their brothers) and their boldness toward the brothers. Both are their own words on a theme the brief will carry (R42, the Do not say row on "Martyrs").

### Other findings in the sweep (not counted above)

- **The map has a row for this letter that the Sweep does not report.** `anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac--the-letter-of-the-churches-of-lyons-and-vienne-pseud` (map lines 1886-1897, role `tradition`). The Sweep says the map work "that holds the letter is Eusebius's Church History". ANF 8 was opened and set aside as a second English, which is a fair reason. But the Sweep should say that the map names it. Its set-aside range (73021-73400) also stops short of the div, which runs to 73633: Blandina and Ponticus are at 73464-73480.
- **Jerome's Latin of Lives 35 is held.** `jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt` 53553-53558 ("Irenaeus, Pothini episcopi … a martyribus ejusdem loci … legatus Romam missus, honorificas super nomine suo ad Eleutherum episcopum perfert litteras … jam Pothino prope nonagenario"). S4 lists English only. S4's Sources held row and Not held should name the Latin. R56's rendering could be checked against it: "super nomine suo" bears on the Contested point R56 raises.
- **Later chronicles that retell Eusebius** were found and rightly fall under the file's set-aside line. They are the Syriac chronicle in `chronica-minora-pars-prior-versio-lat_guidi1903.txt` 10722-10737 ("Anno 17 Antonini, Politinos episcopus civitatis Luduna …") and Michael the Syrian (`michael-the-syrian_chronique-tome1-livres-i-vii-fra_chabot1899.txt` 14741-14744). No action is needed.
- **Pothinus's age.** The Dates table calls "over ninety" fixed, but the sources differ: the letter has "more than ninety" (R23), Eusebius V.5.8 "ninety" (R55) and Jerome "nearly ninety" (R56, PL23 "prope nonagenario"). The letter is nearest and may stand. But the table should say the later witnesses differ, rather than call the age fixed with no note.

## Sides missed

- **Their own voice:** held whole, as far as Eusebius kept it (S1, S2).
- **Opponents':** only as the letter reports them (R13, R40, R41, the governor and the emperor's rescript). The file says so under Not held. Nothing more is held. Missed item 8 adds the letter's own report of why the governor and people were angry; it has no row.
- **Outsiders':** none held. The file says so.
- **Later writers':** Eusebius, Jerome and Gregory are in the file. Missed: Sulpicius Severus (item 1), the Lyon Passion of Epipodius and Alexander (item 2), Gregory's Glory of the Martyrs 49 (item 3) and Jerome's Letter 70 (item 4). Two of these are writers of Gaul who carry the memory on before and beside Gregory.

## Rows tested

`check_record.py` gave no `look` lines. Twelve rows were chosen across all eight sources and opened at their file and lines: R3, R8, R17, R20, R24, R33, R41, R46 (S2), R53 (S3), R56 (S4), R59 (S6), R62 (S8). Every quoted fragment in all 62 rows was also matched against its cited lines. Every fragment is in its range. R60 and R61 drop the MGH apparatus marks (', ^, *), which the project's letter-only match ignores, so these are not faults.

| Row | Copied exactly | Confidence | Rendering keeps every clause | Fault |
|---|---|---|---|---|
| R3 | yes | right | yes, for the lines quoted | none |
| R8 | yes | right | **no**: drops "but having the Advocate in himself, the Spirit more abundantly than Zacharias" (26971-26972 and the text after the note, inside the cited range and between quoted fragments). That clause is the letter's own reading of his title "Advocate" | fault |
| R17 | yes | right | **no**: drops the torturers' aim, "While the wicked men hoped, by the continuance and severity of his tortures to wring something from him which he ought not to say, he girded himself against them with such firmness" (27096-27099). That is the reason the letter gives before his refusal (`Focus.md`: a reason is never cut before the act it explains) | fault |
| R20 | yes | right (a wonder in their voice) | **no**: drops the second aim, "or at least by his death under his sufferings others would be made afraid", and "contrary to all human expectation" (27128-27130). The second clause is the letter's own framing of the wonder | fault |
| R24 | yes | right | **no**: drops the crowd's own reason, "all of them thinking that they would be guilty of great wickedness and impiety if any possible abuse were omitted. For thus they thought to avenge their own deities" (27190-27192). It also drops "he bore noble witness" and "accompanied by the civil magistrates" (27181-27183) | fault |
| R33 | yes | right | yes | none |
| R41 | yes | right | yes. The cut of "as if able to conquer God, and prevent their new birth" and "through trust in which they bring to us this foreign and new religion…" is marked with "…", and the reason is kept in short | none (a mender may restore the pagans' fuller reason) |
| R46 | yes | right | yes | none |
| R53 | yes | right | **no**: drops "Alcibiades and Theodotus" and Eusebius's clause "for the many other miracles that, through the gift of God, were still wrought in the different churches caused their prophesying to be readily credited by many" (27655-27673, inside the cited range). That clause is Eusebius's reason the prophecy was believed | fault |
| R56 | yes | right; the Contested point is stated | yes | none |
| R59 | yes | right; the Contested point is stated | yes | none |
| R62 | yes | right; the Contested point is stated | yes | none |

A fault found outside the twelve:

| Row | Fault |
|---|---|
| R44 | Its cited lines (27593-27610) open with the letter's reason for the mercy: "For, through the genuineness of their love, their greatest contest with him was that the Beast, being choked, might cast out alive those whom he supposed he had swallowed" (27593-27596). The rendering starts at "They did not boast over the fallen" and drops it. It is their own reason for helping the fallen |

Faults: R8, R17, R20, R24, R44, R53 = 6.

## Contested rows

| Row | Says how the sources differ | Note |
|---|---|---|
| R56 | yes: Jerome has letters "under his own name"; Eusebius has a letter of the witnesses commending him | Jerome's Latin is held (above) and should be cited for the point |
| R57 | yes, through the Dates table: the Chronicle sets it at Marcus's years 7-8, the History at year 17 | sound |
| R59 | yes: Gregory puts the forty-eight after Irenaeus; the letter tells Vettius in this persecution; Glory of the Martyrs counts Photinus among the forty-eight | sound |
| R60 | yes: a list from four centuries later; the extracts name ten, Attalus among them; Eusebius gives no number | sound (the count of ten names in the extracts checks out: Vettius, Sanctus, Maturus, Attalus, Blandina, Biblias, Pothinus, Alexander, Ponticus, Alcibiades) |
| R61 | yes: a wonder in Gregory's voice, against the letter's ashes "so that no trace" was left | sound |
| R62 | yes: the like answer, about blood, is given to Biblias in the letter; this extract gives one about meat to Blandina, in Oecumenius's condensing | sound |

No Contested row lacks its difference.
