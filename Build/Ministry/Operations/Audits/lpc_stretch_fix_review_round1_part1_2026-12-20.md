# lpc stretch fix, review round 1, part 1 (11 records)

Reviewer: independent Opus review, round 1

VERDICT: REVISE. 4 blocking, 6 non-blocking. 8 of 11 records have no blocking finding; 3 need a change before they pass (answerability-as-ground, pastoral-office-flock-keeping, collegial-communion-preserved).

Scope: branch `claude/records-stretch-fix-2`, diff `64292916..a6d875b8`. Every changed sentence was read against the passage the fixer's notes give, in `cic/texts/`. All quotes below were copied from the file at the line named. "anf05" is `cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml`; "npnf104" is `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`; "npnf101", "npnf105" and "npnf106" are the matching NPNF files.

## Records

| Record | Sentences changed | Checked against | Result |
|---|---|---|---|
| lpc.witness.almsgiving-quenches-sin | 1 (positions) | anf05 47355-47358, 47661-47675 | Pass |
| lpc.witness.answerability-as-ground | about 15 (text, positions, means, not_for, retrieval) | anf05 37255-37362 (Ep LXVI), 43722-43727 (De Lapsis 4), 56852-56885 (256 preface); npnf104 12157-12158, 12997-12998 | REVISE (findings 1, 2) |
| lpc.witness.apostolic-succession-of-bishops | 9 (text, positions, tensions) | anf05 31252-31262, 37552-37560; npnf104 16912; npnf101 29636-29711 | Pass (non-blocking 7) |
| lpc.witness.baptism-as-new-birth | 4 (tensions, not_for, claim_guard, sources) | anf05 38296-38330, 38612-38622, 38918-38927 | Pass |
| lpc.witness.blamed-for-the-worlds-troubles | 5 (tensions, not_for, sources) | anf05 29518-29527, 41160-41186; limit searched (see below) | Pass |
| lpc.witness.communion-over-separation | 7 (text, positions, tensions, not_for) | anf05 32346, 32462-32486, 32650-32690, 42284-42291, 56855-56885 | Pass |
| lpc.witness.confessor-claim-vs-regulated-peace | 8 (text, positions, tensions, means, not_for) | anf05 44118-44135; Latin cyprian_de-lapsis 730-740 | Pass (ruling 9, lead item) |
| lpc.gravity.pastoral-office-flock-keeping | 9 (description) + 9 new loci | anf05 27818, 37340-37362, 41160-41171, 43722-43727, 56852-56885; npnf101 25856, 55367, 56040-56128; npnf106 20796; npnf104 19387-19395, 19531 | REVISE (finding 3) |
| lpc.gravity.collegial-communion-preserved | 5 (description) + 7 loci | npnf104 11277-11278, 11300-11301, 11599-11601, 12993-12999, 19387-19395; npnf105 18494-18503; anf05 56855-56885 | REVISE (finding 4) |
| lpc.gravity.sacramental-ordination-validity | 5 (description) + 7 loci | anf05 39079-39108, 38353-38366, 40010-40047; npnf104 10826-10834, 11300-11301, 11599-11601 | Pass with non-blocking (finding 5; rulings 6, 7, 8) |
| lpc.gravity.grace-and-human-incapacity | 5 (description, manifestation) + 6 loci | npnf105 2146-22741 (work divisions), 5093-5100, 16660-16680, 18089, 20912; anf05 53422-53426; Latin testimonia 3300 | Pass (non-blocking 9) |

Front matter, all 11: no confidence mark changed (no `+`/`-` line on citation_specificity, verification_state, evidentiary_weight, formation_confidence or divergence_note in any diff); `use_note.status` is `provisional` in all 11; the body after the closing `---` is empty in all 11; `use_note.means` is one sentence in all 11; `not_for` has 1 to 4 lines in all 11. A grep of the spoken fields (text, positions, tensions, description, manifestations, claim_guards, name) for "source", "record", "surviv", "reach us", "evidence", "attested", "documented", "preserved" finds only the record name "Collegial Communion Preserved Despite Disagreement", which is not "preserved" of a text. The blamed record correctly changed "not preserved in a stranger's own words" to "not kept".

Completeness against the earlier read (lpc_part1.md, lpc_part2.md): every line it graded faulty in these 11 records is now changed, with the passage in the notes. None is left unfixed. Findings 1, 2 and 3 are faults in the new wording or in lines the earlier read did not grade.

## Findings

### 1. BLOCKING. lpc.witness.answerability-as-ground, positions[0] and text. A ruling scoped to one question is spoken as a general rule.
- Record, positions[0]: "Each bishop, our bishop said, has his own right of judgment and waits for the judgment of Christ. So we reject no colleague from communion for thinking differently."
- Record, text: "And our bishop told his colleagues in council to judge no one, and reject no one from communion, for thinking differently."
- Source, anf05 56868-56871 (256 preface): "It remains, that upon this same matter each of us should bring forward what we think, judging no man, nor rejecting any one from the right of communion, if he should think differently from us." The ruling is scoped to "this same matter", the baptism of heretics (56862-56864, "that heretics who come to the Church must be baptized").
- Why it fails: "So we reject no colleague from communion for thinking differently" is a universal. The same record's own source, Ep LXVI, asks Stephen to have a colleague excommunicated: anf05 37258-37261, "Marcianus, who abides at Arles, has associated himself with Novatian ... holding that most extreme depravity of heretical presumption, that the comforts and aids of divine love ... are closed to the servants of God who repent"; 37304-37305, "by which, Marcian being excommunicated, another may be substituted in his place." Marcian's case joins doctrine to schism, so it does not by itself contradict the sentence, but it shows the universal is not safe. The earlier read flagged this exact widening in lpc.term.communion (lpc_part2.md: "The ruling is scoped to 'this same matter'"). The text version drops the council's subject, so it carries the same widening.
- Fix, positions[0]: "Each bishop, our bishop said, has his own right of judgment and waits for the judgment of Christ. So on the baptism question he rejected no colleague from communion for thinking differently."
- Fix, text: "At the council on baptizing those who came from heresy, our bishop told his colleagues to judge no one on that question. He would reject no one from communion for thinking differently. Each bishop, he said, waits for the judgment of Christ."

### 2. BLOCKING. lpc.witness.answerability-as-ground, tensions. A link the fixer held as unsupported is still spoken.
- Record, tensions: "The very font we take this answerability to serve, we have answered twice, in opposite ways, a century and a half apart."
- The fixer's own notes, Held claims: "That answerability is the root of the font question (baptism) and of catechesis: no passage found that ties either to the bishop's duty to answer." The fixer also dropped the font from positions, means and retrieval for this reason ("The font is dropped from the scheme: no passage ties the font to answerability").
- Why it fails: "the very font we take this answerability to serve" states the dropped link. The record now contradicts itself: positions name only the road back and disagreement, while tensions say answerability serves the font. I searched Ep LXVI (anf05 37255-37362) and De Lapsis 4 (43712-43730), the record's answerability loci; neither mentions baptism.
- Fix: "We do not claim this duty settles every hard case. The font we have answered twice, in opposite ways, a century and a half apart."

### 3. BLOCKING. lpc.gravity.pastoral-office-flock-keeping, description. A phase-one fact is spoken as true of the whole record span, and the second phase contradicts it.
- Record: "The law gave our office no protection. Valerian's order said that bishops, presbyters and deacons should be punished at once. No outside power upheld the office. A personal bond held it together." The record's years are 246 to 430, and the same paragraph goes on to the Vandal siege of Hippo.
- Source for the first phase, anf05 41166-41169 (Ep LXXXI): "Valerian had sent a rescript to the Senate, to the effect that bishops and presbyters and deacons should immediately be punished". Supported for Cyprian's day.
- Source for the second phase, npnf104 19531 (Letter 185, The Correction of the Donatists, section 20): "But so soon as the fulfillment began of what is written in a later psalm, 'All kings shall fall down before Him; all nations shall serve Him,' what sober-minded man could say to the kings, 'Let not any thought trouble you within your kingdom as to who restrains or attacks the Church of your Lord'". Also npnf104 19389-19390 (section 7): "the laws which seemed to be opposed to them are in reality their truest friends". In Augustine's phase the emperors' laws did uphold the church against the Donatists. This record set itself cites Letter 185 (collegial-communion-preserved, sources).
- Why it fails: "The law gave our office no protection" and "No outside power upheld the office" are spoken without a time limit, and a vendored text contradicts them for 391-430. This is the old "unlicensed religion" sentence made wider, not narrower.
- Fix: "In Cyprian's day the law gave our office no protection. Valerian's order said that bishops, presbyters and deacons should be punished at once. No outside power upheld the office then. A personal bond held it together."

### 4. BLOCKING. lpc.gravity.collegial-communion-preserved, description. Ranking words left that this same pass removed from the twin record.
- Record: "That last question is where it is tested hardest." (the last question is sacramental validity) and "The Donatist schism tested it at its hardest edge."
- Twin record, lpc.gravity.sacramental-ordination-validity, after this pass: "Collegial communion is tested here." The fixer removed "tested hardest here" there as "stretch (ranking ...)" (notes, change 2).
- Why it fails: no passage ranks where collegial communion is tested most. The two records in this set now disagree: one ranks, the other was cleaned of the same ranking. The fixers listed this as not settled; see ruling 1.
- Fix: "That last question tests it too." and "The Donatist schism tested it where communion had already broken."

### 5. NON-BLOCKING. lpc.gravity.sacramental-ordination-validity, use_note.not_for. A guard can be read as denying a break the sources report.
- Record (unchanged in this pass): not_for "a claim that the disagreement broke communion".
- Source, anf05 40038-40047 (Ep LXXIV, Firmilian to Cyprian, section 25), on Stephen: "breaking peace with each one of them in various kinds of discord ... at another time with you who are in the south, from whom he received bishops as messengers ... so that not only peace and communion, but also a shelter and entertainment, were denied to them when they came". This record now says "It is the question Stephen and Cyprian disputed."
- Why it matters: read as the Cyprian-Augustine split (the record's means), the guard is true. Read as the 256 dispute, it would steer the voice to deny what Firmilian reports. lpc.witness.communion-over-separation already guards the other way ("a claim that Carthage and Rome stayed in communion through the 256 dispute"). This line predates the pass and the earlier read did not grade it.
- Fix: "a claim that Cyprian or Augustine put the other side outside communion".

### 6. NON-BLOCKING. lpc.gravity.collegial-communion-preserved, description, Letter 185 locus. The new locus quotes the gentle half of the passage only.
- Record: "Letter 185 takes the same tone with the Donatist split: a pastor's tone, meant to correct." New locus: "the father and the physician who correct 'acting in love' and the brother who will not desert his brother".
- Source, npnf104 19389-19393 (section 7): "the laws by which they had proposed to crush an innocent victim were turned against the Donatists ... the laws which seemed to be opposed to them are in reality their truest friends ... both are acting in love." The "correction" in this passage is imperial law.
- Why it matters: nothing spoken is false, but a voice drawing on this record could present Letter 185 as an example of keeping communion, when it defends coercion of a body outside communion. The fixer saw this ("The same letter also defends the laws used against the Donatists; the record does not deny this").
- Fix: add after the sentence: "The same letter also defends the laws used against them."

### 7. NON-BLOCKING. lpc.witness.apostolic-succession-of-bishops, text. The opening says more than the next sentences allow.
- Record (unchanged): "Our bishops' office was traced back to the apostles by name. It was done in two ways, by two different hands." The new tensions say Cyprian "does not give a list of names" and "states a principle."
- Source, anf05 31252-31260 (Ep XXVI): Cyprian names Peter only, then "Thence, through the changes of times and successions, the ordering of bishops and the plan of the Church flow onwards".
- Fix: "Our bishops' office was traced back to the apostles. It was done in two ways, by two different hands."

### 8. NON-BLOCKING. lpc.witness.answerability-as-ground, text and positions. "Our bishop" is unclear in a record that also speaks of "Our later bishop".
- The new sentences ("Our bishop tied it to this very duty", "Our bishop also said ...") mean Cyprian; the tension then says "Our later bishop" for Augustine. Fix: name Cyprian at the first new use ("Cyprian tied it to this very duty.").

### 9. NON-BLOCKING. lpc.gravity.grace-and-human-incapacity, description. A causal line of the kind removed from the pastoral record is still here.
- Record (unchanged): "It explains why the anti-Pelagian writings exist and why they are so large."
- The same pass removed "It explains why Augustine's sermons are so many" from lpc.gravity.pastoral-office-flock-keeping as "stretch (causal)". The first half here is fair (the record's own manifestation: "thirteen works prompted by a live controversy"); "why they are so large" sets a cause no passage states.
- Fix: "The anti-Pelagian writings were written on it."

### 10. NON-BLOCKING. lpc.gravity.collegial-communion-preserved, description. A universal the earlier read did not grade.
- Record (unchanged): "Every force linked to this concern tested it rather than created it." No locus states this of every linked force. Fix: "The forces linked to this concern tested it."

## Checks that passed (selected)

- almsgiving: "warned against money kept for its own sake" stands on anf05 47670-47674, "the deep and profound darkness of avarice has blinded your carnal heart. You are the captive and slave of your money ... You keep your money, which, when kept, does not keep you." Fair.
- answerability: "A shepherd must gather and heal the lost sheep, or the Lord will require the flock at his hands" stands on anf05 37346-37359 (Ezek. 34 quoted, then "what else ought we to do ... than to exhibit full diligence in gathering together and restoring the sheep of Christ, and to apply the medicine of paternal affection to cure the wounds of the lapsed"). "the shepherd is wounded most of all" stands on anf05 43727, "the shepherd that is chiefly wounded in the wound of his flock". The new 256 locus quotes match 56869-56882 character for character.
- apostolic succession: "named two chairs" now matches npnf104 16912. Both Cyprian quotes match anf05 31259-31260 and 37557-37558.
- baptism: the new tension stands on anf05 38310-38316, "it is a small matter to 'lay hands on them that they may receive the Holy Ghost,' unless they receive also the baptism of the Church ... if they be born of each sacrament". The ANF editor's footnote naming "confirmation" (38317-38325) is not voiced. The new claim_guard ("tie the two sacraments to baptism and the laying on of hands") also stands on the same letter to Jubaianus, anf05 38617-38621, "by our prayers and by the imposition of hands obtain the Holy Spirit".
- blamed: "our hiding places and our dangers" renders anf05 29525-29526, "quickly helped in our concealments and our dangers"; the peace clause is 29525, "Let us ask that peace may be soon restored". Xistus: anf05 41184-41186, "Xistus was martyred in the cemetery on the eighth day of the Ides of August, and with him four deacons." The record avoids "bishop of Rome". Limit "Our bishop does not say that we hid in catacombs" tested (see What was searched): true.
- communion-over-separation: "the council on baptizing those who came from heresy" matches anf05 56860-56864. "He called the rival bishop at Rome a head set up outside the Church" and "he worked to bring the divided body at Rome back into unity" stand on anf05 32672-32682 (Ep XLI). "Our bishop wrote against both" stands on Ep XXXIX (title at 32346, "Concerning Five Schismatic Presbyters of the Faction of Felicissimus"; 32480-32481, "Whosoever gathereth elsewhere, scattereth") and Ep XLI.
- confessor: all three new rule sentences stand on anf05 44123-44131 and the Latin at cyprian_de-lapsis 733-738 ("si iusta, si licita, si non contra ipsum Dominum a Dei sacerdote facienda"). "does not set God's priest against the Lord" is a fair rendering of "if it can be done without opposing the Lord Himself by God's priest".
- pastoral: Sermon 87 section 15, npnf106 20796, "ye belong to my cure, that I may render a good account of you. Now my whole account, what it is ye know." Letter 228, npnf101 56060-56063 and 56097-56099, quotes match. Pontius, anf05 27818, "by the judgment of God and the favour of the". Letter 31, npnf101 25856, "importunity of the". Letter 213, npnf101 55367, "the aged Valerius, of blessed memory, was still living, I was".
- collegial: the four On Baptism loci match (11278, 11300-11301, 11601, 12997-12998). Second Letter to Valentinus, npnf105 18502, "a brief constitution, which we drew up against the error itself at a later plenary Council of all Africa".
- sacramental: Ep LXXIII, anf05 39082-39083 and 39098-39099, "what Stephen our brother replied to my letters" and "He forbade one coming from any heresy to be baptized in the Church". On Baptism I.1.2, npnf104 10831, "are certainly not ordained again".
- grace: npnf105 16676-16678, "The Manicheans say that the good God is not the Creator of all natures; the Pelagians that God is not the Purifier ... The catholic Church condemns both"; 16670-16671, "that they impeach catholics under the name of Manicheans". Cyprian's heading at anf05 53424-53425 and the Latin "In nullo gloriandum, quando nostrum nihil sit" at testimonia line 3300. The corpus range starts at the Merits div1 (2146) and ends before the Index (22741).
- Rewrap claims (collegial, grace, pastoral, sacramental): `git diff -w --word-diff` shows no word change outside the changes the notes list.

## Rulings on the fixers' unsettled items

1. collegial-communion-preserved, "tested it at its hardest edge" and "where it is tested hardest": STRETCH (ranking). No passage ranks the test. Rewording in finding 4.
2. collegial-communion-preserved, rewrap: checked; only the listed words changed.
3. grace-and-human-incapacity, rewrap: checked; only the listed words changed.
4. pastoral-office-flock-keeping, "The Vandal invasion and the siege of Hippo": SUPPORTED by a vendored text the record does not cite. Possidius, Life of Augustine, `cic/texts/possidius_vita-augustini_weiskotten1919.txt` lines 3981-3984, "Vandals and Alans, with some of the Gothic tribe interspersed ... poured into Africa and overran it", and 4079-4083, "this same enemy also came to besiege the city of the Hippo-Regians ... For almost fourteen months they shut up and besieged the city". Possidius also gives the letter to Honoratus (4202-4210), the same Letter 228 the record cites. Possidius was Augustine's colleague and lived through the siege (4083-4084, "We ourselves with other of our fellow-bishops ... took refuge in this city"), so he may be voiced as one of us. No rewording needed; add the Possidius locus.
5. pastoral-office-flock-keeping, rewrap: checked.
6. sacramental-ordination-validity, "Cyprian reasons about both questions in the same way": FAIR in substance but unanchored. anf05 38353-38364 (Ep LXXI section 2): "We add, however, and connect with what we have said ... that if, again, any presbyters or deacons, who either have been before ordained in the Catholic Church, and have subsequently stood forth as traitors and rebels against the Church, or who have been promoted among the heretics by a profane ordination ... that these also be received when they return, on this condition, that they communicate as laymen". Cyprian himself joins the failed cleric and the heretic-ordained cleric under one rule. Suggested wording: "Cyprian joined the two in one letter. Clergy who had rebelled, and clergy ordained among heretics, were both to come back as laymen." Add the locus.
7. sacramental-ordination-validity, closing paragraph ("That last link runs one way only ... runs toward grace and human incapacity instead"): UNSUPPORTED by any passage. It describes how the project's concerns relate, not anything a source says. It is not false history, but it is not the community's witness either. See For the project lead.
8. sacramental-ordination-validity, "Unlike conciliar authority, it is not thin": STRETCH (comparison with another concern; no passage). Minimal fix: delete the sentence; "Two separate bishops argue it at length, more than a century apart" already carries the point. Severity: non-blocking, since it is a claim about the project's concerns, but it should go.
9. confessor-claim-vs-regulated-peace, retrieval.retrieve_when "what this world never fully settled about who may grant peace": not a spoken sentence. FAIR only through the tension's first sentence; the text now says "Our bishop said which comes first". Suggested: "participant asks how this world weighed a confessor's plea against the bishop's process".
10. answerability-as-ground, divergence_note and confessor-claim-vs-regulated-peace, divergence_note: not spoken; see For the project lead.
11. baptism-as-new-birth, ANF footnote at 38316: confirmed not voiced. almsgiving, apostolic-succession, blamed, communion-over-separation: "None"; nothing found to add beyond findings 7 and 8.

## For the project lead

- answerability-as-ground: the divergence_note still calls the whole "unity/convergence reading" the build's synthesis. The spoken fields now rest on Ep LXVI and the 256 preface. The fixers did not edit it under the rule that confidence notes change only to lower marks. Decide whether a note that is now more cautious than the record may be aligned.
- confessor-claim-vs-regulated-peace: the divergence_note still says "That the two were never fully reconciled into one settled rule is World Capsule Core's own synthesis". De Lapsis 18 (anf05 44123-44131) states the rule, and the spoken fields now say so. Same question as above; here the note states a claim the record now corrects.
- Gravity descriptions carry paragraphs on how one concern leans on, reinforces or reshapes another (for example the sacramental record's closing paragraph, and "It reinforces penitential discipline ..." in the pastoral record). No source can settle these. Decide whether such inter-concern talk belongs in a field the voice speaks.

## What was searched

- Catacombs (blamed record limit): `grep -i catacomb` over anf05 and npnf101-108: two hits, anf05 13807 and 16564, both editor notes. `grep -i "cemeter|cœmeter"` over anf05: 13805-13806 (Hippolytus volume, Callistus), 37215 (editor note), 41185 (Xistus). Latin Cyprian (cyprian_epistulae and opera-omnia-critical) for `coemeteri|cimiteri|crypt|catacumb`: one hit, cyprian_epistulae 17322, "Xistum autem in cimiterio". No passage of Cyprian says Christians hid in catacombs. The limit is true.
- Stephen and communion (finding 5): Firmilian's letter, Ep LXXIV, anf05 39424 onward, for "cut", "excommun", "communion"; hits at 40020-40024 and 40038-40047.
- Imperial law in the second phase (finding 3): npnf104 for "kings of the earth", "imperial", "laws"; Letter 185 at 19387-19395 and 19531.
- Vandals and Hippo (ruling 4): possidius_vita for "vandal", "siege", "besieg", "Honoratus".
- Cyprian joining the failed member and rebaptism (ruling 6): anf05 Ep LXXI read 38296-38380.
- Font and answerability (finding 2): Ep LXVI (anf05 37255-37362) and De Lapsis 4 (43712-43730) read whole.
- npnf105 div1 headings to check the thirteen-work range.
- Record-talk words: grep of the spoken fields of all 11 records.

Not checked: the syr and alx sibling records (not in this set); the Latin of Ep LXVI, LXXI and LXXIV (the English was enough to decide each item).

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 421dbfb5); each record's notes file in `records_stretch_fix_2026-12-20/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in the world's Open Gaps entry. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
