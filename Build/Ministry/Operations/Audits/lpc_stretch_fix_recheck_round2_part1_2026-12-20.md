# lpc stretch fix, recheck round 2, part 1 (11 records)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: PASS WITH NON-BLOCKING. 0 blocking, 1 non-blocking. All 4 round 1 blocking findings are fixed in every field where the fault stood. All 6 round 1 non-blocking findings and all 5 faulty or unanchored rulings acted on are fixed or anchored.

Scope: branch `claude/records-stretch-fix-2`, diff `70f8654a..421dbfb5`, the 11 records of round 1 part 1. Seven of them changed in this pass: answerability-as-ground, apostolic-succession-of-bishops, confessor-claim-vs-regulated-peace, collegial-communion-preserved, grace-and-human-incapacity, pastoral-office-flock-keeping, sacramental-ordination-validity. The other four (almsgiving-quenches-sin, baptism-as-new-birth, blamed-for-the-worlds-troubles, communion-over-separation) had no round 1 finding and no change. "anf05" is `cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml`; "npnf104" is `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`; "possidius" is `cic/texts/possidius_vita-augustini_weiskotten1919.txt`.

## Round 1 findings and rulings

| Round 1 item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | answerability-as-ground, positions[0] and text | Yes, both fields | anf05 56852-56885 |
| Finding 2 (blocking) | answerability-as-ground, tensions | Yes | tensions now "The font we have answered twice"; no field links font to answerability (positions, text, means, not_for, retrieval read) |
| Finding 3 (blocking) | pastoral-office-flock-keeping, description | Yes | anf05 41164-41168; npnf104 19387-19395 |
| Finding 4 (blocking) | collegial-communion-preserved, description (both ranking sentences) | Yes, both | whole description read; no ranking word left |
| Finding 5 (non-blocking) | sacramental-ordination-validity, not_for | Yes, with one new point (finding 1 below) | anf05 40038-40053; npnf104 10826-10834 |
| Finding 6 (non-blocking) | collegial-communion-preserved, description | Yes | npnf104 19387-19395 |
| Finding 7 (non-blocking) | apostolic-succession-of-bishops, text | Yes (also dropped "different"; meaning kept) | anf05 31252-31260 (round 1 quote) |
| Finding 8 (non-blocking) | answerability-as-ground, text and positions | Yes | first use in each field now "Cyprian" |
| Finding 9 (non-blocking) | grace-and-human-incapacity, description | Yes | no causal word left |
| Finding 10 (non-blocking) | collegial-communion-preserved, description | Yes | "The forces linked to this concern tested it." |
| Ruling 1 (stretch) | collegial-communion-preserved | Yes (same as finding 4) | as finding 4 |
| Ruling 4 (add locus) | pastoral-office-flock-keeping, sources | Yes | possidius 3922, 3981-3984, 4079-4084, 4134 |
| Ruling 6 (fair, unanchored) | sacramental-ordination-validity, sources | Yes, locus added; sentence kept as fair | anf05 38353-38366 |
| Ruling 8 (stretch) | sacramental-ordination-validity, description | Yes, sentence deleted | diff |
| Ruling 9 (retrieval line) | confessor-claim-vs-regulated-peace, retrieval | Yes | anf05 44123-44131 (round 1 quote) |

Rulings 7 and 10 and the three "For the project lead" items were left for the lead, as the brief allows. They are not re-raised here.

## Findings

### 1. NON-BLOCKING. lpc.gravity.sacramental-ordination-validity, use_note.not_for. "The other side" can be read as the Donatists.
- Record (new): not_for "a claim that Cyprian or Augustine put the other side outside communion".
- Source, npnf104 10826-10827 (On Baptism I.1.2, this record's own locus): "So those, too, who in the sacrilege of schism depart from the communion of the Church, certainly retain the grace of baptism". npnf104 11299-11300 (II.3.4, also a locus here): "Ye mad Donatists, whom we desire earnestly to return to the peace and unity of the holy Church".
- Why it matters: the record's means is "The two bishops split". Read as "the other bishop's side", the guard is true. But the Donatists held Cyprian's side of the font question, and Augustine treats them as outside the Church's communion. A voice could take the guard to mean Augustine kept the rebaptizing side in communion. The wording says "put", and Augustine says they departed, so the line is not false. It could be plainer.
- Minimal fix: "a claim that Cyprian or Augustine put the other bishop outside communion".

## Checks on new and changed sentences

- answerability, positions[0]: "So on the baptism question he rejected no colleague from communion for thinking differently." Stands on anf05 56862-56871: "that heretics who come to the Church must be baptized ... It remains, that upon this same matter each of us should bring forward what we think, judging no man, nor rejecting any one from the right of communion, if he should think differently from us." The referent of "he" is Cyprian ("our bishop said" just before). Scope now matches "this same matter".
- answerability, text: "At the council on baptizing those who came from heresy, our bishop told his colleagues to judge no one on that question. He would reject no one from communion for thinking differently. Each bishop, he said, waits for the judgment of Christ." The council's subject is anf05 56855-56857, "about baptizing heretics". "judge no one" is 56870 "judging no man". "wait for the judgment" is 56881-56882 "let us all wait for the judgment of our Lord Jesus Christ". The second sentence follows "on that question" and reads as scoped.
- answerability, tensions: "We do not claim this duty settles every hard case. The font we have answered twice, in opposite ways, a century and a half apart." No link from font to answerability is left. The record now agrees with itself: positions, means and retrieval name only the road back and disagreement.
- answerability, "Cyprian said shepherds must gather and heal the lapsed" and "Cyprian tied it to this very duty": Ep LXVI is Cyprian's letter (round 1 checked anf05 37346-37359). Attribution right.
- apostolic succession, text: "Our bishops' office was traced back to the apostles. It was done in two ways, by two hands." Nothing added. The later sentences name the two men.
- confessor, retrieve_when: "participant asks how this world weighed a confessor's plea against the bishop's process". A question, not a claim. It fits De Lapsis 18 as round 1 quoted it.
- collegial, "The same letter also defends the laws used against them." npnf104 19387-19389: "the laws by which they had proposed to crush an innocent victim were turned against the Donatists; save that ... the laws which seemed to be opposed to them are in reality their truest friends". Fair. "them" points to the Donatists of the sentence before.
- collegial, "That last question tests it too." No ranking. Agrees with the twin record ("Collegial communion is tested here.").
- collegial, "The Donatist schism tested it where communion had already broken." npnf104 11300-11301: "why do ye claim the authority of Cyprian for your schism"; 10826-10827, "who in the sacrilege of schism depart from the communion of the Church". Fair.
- collegial, "The forces linked to this concern tested it." No universal left.
- grace, "The anti-Pelagian writings were written on it." No cause given. Agrees with the manifestation "thirteen works prompted by a live controversy".
- pastoral, "In Cyprian's day the law gave our office no protection ... No outside power upheld the office then." anf05 41166-41168: "Valerian had sent a rescript to the Senate, to the effect that bishops and presbyters and deacons should immediately be punished". The time limit now keeps the sentence clear of Letter 185 (npnf104 19389, "the laws which seemed to be opposed to them are in reality their truest friends").
- pastoral, new locus `lpc.source.possidius-vita-augustini-weiskotten1919`, "SS28 ... lines 3981-3984 ... and lines 4079-4084". The source record exists (`records/lpc/source/lpc.source.possidius-vita-augustini-weiskotten1919.md`, edition "vendored as cic/texts/possidius_vita-augustini_weiskotten1919.txt"). Chapter XXVIII runs from line 3922 to 4133 (XXIX at 4134), so both ranges are in SS28. Line 3981: "Vandals and Alans, with some of the Gothic tribe interspersed,"; 3984: "Spain across the sea and poured into Africa and overran it." Line 4079: "enemy also came to besiege the city of the Hippo-Regians"; 4082-4084: "For almost fourteen months they shut / up and besieged the city ... We ourselves with other of our fellow-bishops / from the neighboring regions took refuge in this city". The locus text says "with Possidius and other bishops inside", which fits "We ourselves". The style matches lpc.story.the-psalms-on-the-wall.
- sacramental, new locus Ep LXXI SS2, anf05 38353-38366: "if, again, any presbyters or deacons, who either have been before ordained in the Catholic Church, and have subsequently stood forth as traitors and rebels against the Church, or who have been promoted among the heretics by a profane ordination ... that these also be received when they return, on this condition, that they communicate as laymen". The locus summary is true to it. Lines exist and are the right division (section 2 begins at 38353).
- sacramental, deleted "Unlike conciliar authority, it is not thin." The paragraph reads cleanly without it.
- sacramental, not_for (new): true to Cyprian's side (anf05 56869-56871, "nor rejecting any one from the right of communion") and to Augustine on Cyprian (npnf104 11599-11601, round 1). Firmilian's report on Stephen (anf05 40038-40053) is not denied, since Stephen is not named. See finding 1 for the one weak reading.

Whole-record reads after the fixes: the seven changed records each read as one voice with no field now at odds with another. In answerability, "Cyprian" at first use and "our bishop" after, then "Our later bishop" for Augustine, is clear. No confidence mark changed in any of the seven (diff has no `+` or `-` line on a confidence key). Front matter parses with a YAML loader for every changed lpc record, and the body after the closing `---` is empty.

## What was searched

- `git diff --word-diff 70f8654a 421dbfb5` for each of the seven changed records; full reads of answerability, sacramental, collegial, pastoral, grace and the apostolic succession text.
- The "Round 1 review fixes" sections of the seven notes files in `Build/Ministry/Operations/Audits/records_stretch_fix_2026-12-20/`.
- anf05 56852-56885 (256 preface), 38353-38366 (Ep LXXI 2), 40038-40053 (Ep LXXIV 25), 41164-41170 (Ep LXXXI).
- npnf104 19387-19395 (Letter 185, 7), 11299-11302 (On Baptism II.3.4), 10826-10834 (On Baptism I.1.2).
- possidius chapter headings (`grep -n "^CHAPTER"`), lines 3920-3924, 3978-3986, 4077-4086.
- The Possidius source record, and the existing Possidius locus style in lpc.story.the-psalms-on-the-wall.
- YAML parse of every lpc record changed in this pass.

Not checked: lpc records outside the 11 of part 1 (they belong to other review parts), and the syr and alx records.

## Disposition

Written by the build thread after the recheck, 2026-12-20. No blocking finding. The one non-blocking finding is wording only and was applied as the reviewer worded it ("the other bishop"), with no further review round. The eleven records stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
