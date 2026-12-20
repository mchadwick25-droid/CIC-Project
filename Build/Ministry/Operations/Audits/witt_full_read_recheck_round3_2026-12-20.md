# Wittenberg full read: round 3 recheck of the round 2 fixes

Reviewer: independent Opus review, round 3 (last targeted recheck)

Scope: `git diff 1655a9e9 89eb0796 -- records/witt` (22 files), branch claude/records-full-read-witt, HEAD 89eb0796. Read-only. Every source line below was opened in `cic/texts/` and is cited by its real file line number.

VERDICT: REVISE (2 blocking, 3 non-blocking). Of 22 round 2 findings, 19 are fixed, 2 are partly fixed, 1 is declined. Of the three round 2 blocking findings, one is fixed cleanly (internal-radical-force), one is fixed but the new wording brings a new false limit (indulgence), and one is fixed in the three named fields but the same fault stands in `use_note.means` (pope-and-antichrist).

## Round 2 findings and what the diff did

| Part | Record | Fixed? | Checked against |
|---|---|---|---|
| 2 F1 | witt.dw.the-poor-man-at-the-door, `sources` LC locus | yes | LC 1946 "When the poor man comes to you"; no door in 1946-1959 |
| 3 F1 (blocking) | witt.force.internal-radical-force, description | yes; true to the passage (see finding 5 on one pronoun) | Currie 7202-7206 "You have gone about the business in a way of which I cannot approve ... What you have done is wrong, no matter how many Carlstadts approve of it." |
| 4 F1 | witt.force.papal-force-ongoing, description | yes | LC 4327 "the old way under the Pope" |
| 4 F2 | witt.force.popular-insurrectionary-force, description | yes | LC 3191-3194 "checked or quelled the counsels, purposes, murder, and riot of our enemies ... the prayer of a few godly men intervened like a wall of iron on our side" |
| 5 F1 | witt.term.conscience, `senses.evidential` | yes | Apology file: "terrified" 29 times by my count; 698, 1654, 2852, 3105, 3197 of the conscience |
| 5 F2 | witt.term.congregation, `sources` LC locus | yes | LC 3769-3770; LC 227 "SHORT PREFACE", 231-234, 251 |
| 7 F1 (blocking) | witt.term.indulgence, `senses.evidential` | partly: the false link is gone, but the new sentence is a false limit (finding 1) | Apology 6365-6376; v1 1170-1172, 1194-1196, 1227-1235 |
| 7 F2 | witt.term.martyr, `senses.evidential` | yes | Currie 9359-9361 "Our Henry von Zutphen ... was hanged and burned" |
| 8 F1 (blocking) | witt.term.pope-and-antichrist, evidential, informational, world_word | partly: the three named fields are fixed; `use_note.means` keeps the same fault (finding 2) | AC 631-635 |
| 8 F2 | witt.term.obedience, `world_word` | yes | v3 13506-13510 "But if you command me to believe, and to put away books, I will not obey"; AC 426-428 |
| 10 F1 | witt.term.to-have-a-god-is-to-trust, `sources` | yes | AC 494 "Article XX: Of Good Works"; AC 603-607 |
| 10 F2 | witt.term.vows, `senses.evidential` | yes | v3 20869-20891 (writing to the Knights, opens "GRACE and peace in Christ"), 20904-20908 "Although I have in other books written ... such a vow is nothing at all and is not to be kept"; record's own source entry for it |
| 11 F1 | witt.gravity.embattled-christendom, description | yes | TT 3143-3149 "When my wife, said Luther, was sick ... At that time my wife said unto me" |
| 12 F1 | witt.gravity.two-governments, description | yes | v2 14759-14766 |
| 13 F1 | household-catechism-reception and theses-door-posting, long spans in loci | declined; I agree it is harmless (see note below) | engine/m1/tests/test_embedded_quotations.py |
| 13 F2 | witt.contested.theses-door-posting, `held_against[1]` | yes | v1 1895-1896 "It was made public at our University and for our / University only" |
| 13 F3 | witt.contested.household-catechism-reception, `held_against[3]` | yes | Currie 13716-13718 "I feel quite touched when I see young boys and girls praying" |
| 18 F1 | witt.demo.true-priests-by-no-ordination, `sources` | yes | Hymns 1744-1745 "the Sophists of Louvain in the year MDXXII [July 1, 1523]" |
| 18 F2 | witt.demo.record-thinnest, `sources` | partly: the optional locus was changed, the one the finding named was not (finding 4) | Currie 12766 "I consider God has blinded them" |
| 18 F3 | witt.demo.the-way-in, exchange | yes | Currie 10904 "The church visitation has begun", 10941 "the report of the visitation"; TT 2394-2395 |
| 18 F4 | witt.demo.women-own-words, exchange | partly: "Katharina's" added, "mostly" not added. Harmless: the sentence is about household cares, and the saying just quoted is not one | Currie 26716-26718 |
| 18 F5 | witt.demo.record-thinnest, 1555 | with the project lead; not a finding | none |
| 19 F1 | witt.core.witt, thinness | yes in substance ("a few lines"); the optional "all in our founder's telling" was not added. Harmless: the core is true as written | TT 2831-2839, 3146-3148; Currie 26716-26717 |

Two notes from round 2 that were not findings were also acted on. Part 14 suggested the claim guard in witt.story.household-and-kate-on-prayer drop "one"; it now reads "We hold this question, one line a letter quotes, and a few things his letters tell." That is true and agrees with the record's other fields. Part 19's note on the year 1523 in witt.voice.craft is a date matter with the project lead.

Part 13 F1, declined: I agree it is harmless. The test file `engine/m1/tests/test_embedded_quotations.py` says in `test_a_citation_apparatus_field_is_never_scanned`: "sources[].locus is never compiled into what the voice sees or says - a long quoted-looking span there is not this check's concern". The spans are exact: Currie 13716-13717 "so well instructed in / Scripture and Catechism that I feel quite touched"; Currie 3683-3684 "I did not wish / to have them widely circulated"; Currie 3688-3689 "now they are / being spread abroad and translated everywhere".

## Findings

### 1. BLOCKING. witt.term.indulgence, `senses.evidential`: new false limit

Record (new words): "Our founding argument is in the Ninety-Five Theses. Later, our Apology tells the word's own history in its own voice. It does not repeat the Theses' argument."

Passages:
- Theses, `cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt`, 1170-1172: "5. The pope does not intend to remit, and cannot remit any penalties other than those which he has imposed either by his own authority or by that of the Canons." 1194-1196: "11. This changing of the canonical penalty to the penalty of purgatory is quite evidently one of the tares". 1234-1235: "22. Whereas he remits to souls in purgatory no penalty which, according to the canons, they would have had to pay in this life."
- Apology, `cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt`, 6365-6376: "Indulgences were formerly remission of these public observances, so that men should not be excessively burdened. But if, by human authority, satisfactions and punishments can be remitted, this compensation, therefore, is not necessary by divine Law ... And yet the name indulgences remained. ... so indulgences were incorrectly understood to free souls from purgatory." Then 6376-6377: "the keys have not the power of binding and loosing except upon earth".
- The record's own `senses.informational`: "Our Theses said these pardons concern only 'the penalties of sacramental satisfaction, and these are appointed by man.'"

Why: round 2 was right that the Apology never names the Theses (my search of the Apology file for "theses" and "1517" finds nothing). But the fix replaced that with a claim the texts contradict. The Apology makes the Theses' own point: indulgences remit penalties set by human authority, and reading them as freeing souls from purgatory is a mistake. "It does not repeat the Theses' argument" tells the hearer the Apology argues something else. That is a false limit.

Minimal fix: "Our founding argument is in the Ninety-Five Theses. Later, our Apology tells the word's own history in its own voice. It does not name the Theses."

### 2. BLOCKING (outside the diff). witt.term.pope-and-antichrist, `use_note.means`: round 2 blocking finding not fully fixed

Record: "The pope meant one adversary named two ways: 'Antichrist' in sharp preaching, and in the formal confession before the Emperor the Church of Rome, spoken of courteously with no claimed difference from that Church as its own writers showed it."

Passage: `cic/texts/melanchthon_augsburg-confession_anon-pg275.txt`, 631-634: "This is about the Sum of our Doctrine, in which, as can be seen, there is nothing that varies from the Scriptures, or from the Church Catholic, or from the Church of Rome as known from its writers. This being the case, they judge harshly who insist that our teachers be regarded as heretics." A search of the same file for "Antichrist" finds nothing.

Why: round 2 part 8 found that the record told the confession as naming the adversary "the Church of Rome". The diff fixed `senses.evidential`, `senses.informational` and `world_word`. This field still says the adversary is "named two ways", the second name being "the Church of Rome" in the confession. In the passage, the Church of Rome is the church whose teaching the confession claims to agree with. It is not a second name for the adversary. The field now also disagrees with the fixed evidential line ("Our confession (1530) does not use that name"). (`divergence_note` carries the same framing; it is with the project lead and is not part of this finding.)

Minimal fix: "The pope meant one adversary spoken of two ways. In sharp preaching we called him 'Antichrist.' In the formal confession before the Emperor we spoke courteously, and claimed no difference in teaching from the Church of Rome as its own writers showed it."

### 3. NON-BLOCKING. witt.term.pope-and-antichrist, `world_word` and `senses.informational`: "no difference" without "in teaching"

Record (new words): `world_word` "in the confession, no claimed difference from the Church of Rome"; `senses.informational` "Before the Emperor our confession claims no difference from ''the Church of Rome as known from its writers''".

Passage: AC 631: "This is about the Sum of our Doctrine, in which ... there is nothing that varies from ... the Church of Rome". AC 635: "There is, however, disagreement on certain Abuses".

Why: the confession's claim is about its doctrine, and the very next sentence names a disagreement. "No claimed difference" with no scope can be heard as no difference of any kind. The evidential line already scopes it rightly ("our teaching does not differ").

Minimal fix: `world_word`: "the pope -- 'Antichrist' in polemic; in the confession, no claimed difference in teaching from the Church of Rome". `senses.informational`: "Before the Emperor our confession claims no difference in teaching from ''the Church of Rome as known from its writers''".

### 4. NON-BLOCKING. witt.demo.record-thinnest, `sources` (witt.source.luther-letters-currie locus): round 2 part 18 F2 partly fixed

Record (line 37, unchanged): "'we object to be brethren' yet wish to live at peace, 'I consider God has blinded them' (lines 12739-12765)".

Passage: `cic/texts/luther_letters-of-martin-luther_currie1908.txt`, 12756: "although we object to be brethren, we wish to live at"; 12766: "I consider God has blinded them, that they cannot". Line 12765 is blank.

Why: round 2 asked for this locus to change and said the reformed-rival locus "may stay, or take the same change". The diff changed only the reformed-rival locus (now "Currie, lines 12739-12766", which is right). The quoted words in this locus still sit one line past its range.

Minimal fix: change "(lines 12739-12765)" to "(lines 12739-12766)" in the Currie locus.

### 5. NON-BLOCKING. witt.force.internal-radical-force, `description`: "they" has no people to point to

Record (new words): "changes ran ahead in Wittenberg. They touched the mass, communion in both kinds, images, and monks and nuns leaving. Our founder wrote that the way they went about it was wrong, "no matter how many Carlstadts approve of it.""

Passage: Currie 7147-7148: "LXXI / To THE WITTENBERGERS"; 7151: "He disapproves of their wav of reforming abuses."; 7202-7206: "You have gone about the business in a way of which I cannot approve ... What you have done is wrong, no matter how many Carlstadts approve of it."

Why: the fix is true to the letter. The quoted span (7 words) matches Currie 7206 exactly. But the only plural before "they" is "changes", and changes do not "go about" anything. The letter is to the Wittenbergers, and naming them makes the sentence clear and closer to the source.

Minimal fix: "Our founder wrote to the Wittenbergers that the way they went about it was wrong, "no matter how many Carlstadts approve of it.""

Note, not a finding: the paragraph opens "In 1522", and Currie dates this letter "Perhaps December 1521" (7153). The new sentence states no date. Dates are with the project lead.

## Every changed line, checked

- household-catechism-reception `held_against[3]`: "touched to see them pray". Currie 13717-13718 "touched when 1 / see young boys and girls praying". Exact quoted span "so well instructed in Scripture and Catechism" (13716-13717). Right letter: Currie 13680-13684 per round 2; the date "20 May 1530" was not changed.
- theses-door-posting: "(v1 1895-1896)". Right lines (above). The record's `sources` locus "v1 1892-1896" also covers them.
- record-thinnest reformed-rival locus: "(Currie, lines 12739-12766)". 12745 "October 4, 1529" through 12766. Right.
- the-way-in: new sentence true (Currie 10904, 10941; TT 2394-2395 heading "ACCORDING AS LUTHER USED TO TEACH AND INSTRUCT HIS FAMILY AT HOME"). "Those who gathered our founder's table talk" matches TT 132-138 (Aurifaber and Lauterbach collected it). No new limit beyond the old one: we hold no protocols, and we do not claim no report exists.
- true-priests locus: "(lines 1744-1745)". Right.
- women-own-words: "Katharina's household cares, but in his words, not hers". True; reads clearly after the Katharina saying it follows.
- poor-man locus: matches LC 1946.
- internal-radical-force: see finding 5.
- papal-force-ongoing: grammar only; LC 4327 exact.
- popular-insurrectionary-force: quote "the prayer of a few godly men intervened like a wall of iron on our side" exact at LC 3193-3194. "checked our enemies" fits 3191-3192. The doubled quote round 2 flagged is gone; the first paragraph keeps the one quotation.
- embattled-christendom: "a story Luther tells of Kate ... She once asked". Both quotes exact (TT 3148, 3149). The verb "answers" is present tense after "once asked"; this reads as a story being told, so I leave it.
- two-governments: true to v2 14759-14766; "the aid of the authorities" exact (14765). It now says which change. No new causal link: the sentence sits beside the catechism sentence and does not claim one caused the other.
- household-and-kate claim guard: see note above the findings.
- congregation locus: "by which we are first received into the Christian Church" exact at LC 3769-3770. "Short Preface" is the heading at LC 227. LC 231-234 "what every Christian must needs know, so that he who does not know this could not be numbered with the Christians nor be admitted to any Sacrament" and LC 251 "the three parts" support the record's `personal` line "One who does not know the three parts is not counted among Christians or let come to the Sacrament." Line 229 is blank; harmless.
- conscience evidential: no count, no rank. True.
- indulgence evidential: finding 1.
- martyr evidential: true (Currie 9359-9361). Translator talk removed.
- obedience `world_word`: true to v3 13506-13510 and AC 426-428; agrees with the record's `plain_meaning` ("We never obey when we are told to sin, and no ruler may command what we believe").
- pope-and-antichrist: evidential true (no "Antichrist" in the AC file; AC 631-633). Informational and world_word: finding 3. use_note.means: finding 2. `personal` "We name one adversary two ways" and `translational` "one adversary named in two pitches" can stand once `use_note.means` is fixed, since "Antichrist" and the courteous confession are the two ways.
- to-have-a-god new source entry: AC Article XX begins at AC 494; "expect anything from God" exact across AC 605-606. Entry has exactly `source_id`, `locus`, `license`; no repeated `source_id` in the record.
- vows evidential: true. The writing opens as a letter ("GRACE and peace in Christ", v3 20885) and says it writes "in other books" (20904). The record's own sources include it.
- core thinness: "a few lines of any woman's own words, Katharina von Bora's among them". Agrees with the core's own thin_topics note ("a few women's own words, Katharina's question about prayer among them") and with women-own-words ("a few short sayings").

No changed line adds a ranking, a universal, a staged scheme or a causal link. No changed spoken line adds "modern", a scholar's name or a year.

## What was searched

- Round 2 files: all 18 `witt_full_read_recheck_round2_part*_2026-12-20.md`, findings sections and notes.
- The full diff `git diff 1655a9e9 89eb0796 -- records/witt`, and each changed record read around the change (whole for pope-and-antichrist and congregation).
- Source lines opened with real line numbers (awk NR): Currie 3680-3691, 7147-7210, 9356-9361, 10898-10945, 12735-12770, 13714-13720, 26712-26718; v1 1170-1240, 1890-1897; v2 14755-14768; v3 13504-13511, 20860-20909; LC 227-253, 1944-1960, 3189-3197, 3767-3771, 4325-4328; AC 420-429, 494, 596-608, 627-635; Apology 6355-6380; TT 132-141, 2390-2397, 2829-2841, 3142-3152; Hymns 1740-1746.
- Greps: "Antichrist", "Pope", "Pontiff" in the AC file; "terrified" count, "theses", "1517" in the Apology file; "Teutonic" in v3; "12765", "12766" in record-thinnest; "1892", "1895" in theses-door-posting; long-quote test in `engine/m1/tests/test_embedded_quotations.py`.
- No network, no model calls, no engine run, no git writes. Only this file was written.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 3 is the last round the build cycle allows; no fourth round was run. It found 19 of the 22 round 2 findings fixed, and raised 2 blocking and 3 non-blocking findings. All five were applied as the reviewer worded them, or more narrowly (commit c0403cf9): `witt.term.indulgence` `senses.evidential` now says only "It does not name the Theses."; `witt.term.pope-and-antichrist` `use_note.means`, `world_word` and `senses.informational` now say the confession claims no difference in teaching from the Church of Rome; the Currie locus in `witt.demo.record-thinnest` and the pronoun in `witt.force.internal-radical-force` are corrected.

Because the two blocking corrections came in the last round, no independent recheck has seen them. `witt.term.indulgence` and `witt.term.pope-and-antichrist` therefore do not stand at Cleared review; they wait on the project lead's eye and are named in OG-113 and in the pull request. The other records of this pass stand at Cleared review.

After this round the build thread checked the pass against this world's earlier decisions and found that the first pass had reversed OG-112 (2026-12-17): it had begun to tell the Peace of 1555 and to quote the peasants' Twelve Articles in voiced fields. Those sentences in `witt.core.witt`, `witt.voice.craft`, `witt.demo.record-thinnest`, `witt.force.imperial-frame` and `witt.gravity.the-word` were put back to the wording they had before the pass (commit 3cdfe873). That restoration had no review round of its own; the wording restored is the wording reviewed on 2026-12-17. Whether the voice should tell either stays with the project lead (OG-110, item 1; OG-113). The two date notes in this file are carried in OG-113.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
