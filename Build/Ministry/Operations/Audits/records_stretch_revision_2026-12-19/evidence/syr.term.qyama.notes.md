# Notes: syr.term.qyama

## What changed (summary)
- The record now speaks from Aphrahat's own words (Dem. VI, VII, VIII.23, X.9, XXII.25), Parisot's Latin of Dem. VI.8, Ephrem's Nisibene Hymns VI.26 and XXI.5, and one later account (Sozomen HE II.13), voiced as "our later tellers".
- Removed as plain fact: "stayed in town", "among their own kin", "served the congregation", "did not leave for the desert", "for good / lifelong", "daughters of the covenant" as the in-window name, "older than and different from desert monasticism", "earliest firmly dated", and the women's-choir line.
- Kept and made precise: the vow (Dem. VI.4, English and Latin), men who take no wives and virgins who do not marry, woman with woman and man with man, the warning not to turn back, fasting, watching, psalms and prayer, Aphrahat's own phrase "sons of a covenant" (Hallock VII.25; Parisot VI.8 Latin "foederis filios"), the date from Aphrahat's own colophon (XXII.25), the church setting (preachers of the Church before baptism, VII.20; Ephrem's "wall to the consecrated virgins", Nisibene XXI.5).
- `false_friend[0]` changed from "monk or nun (desert withdrawal, cloister, formal rule)" to "monk or nun (read as desert withdrawal or a cloister)": Aphrahat's Dem. VI.8 is itself a set of rules of conduct, so "formal rule" was not a safe false friend.
- `use_note.not_for`: one item added ("a claim, as settled fact, about where the covenant lived: in town, with kin, or in the desert"), forced by removing the town/desert claim.
- `world_word` kept as is (label field, not a spoken field). Note: "bnat qyama" is not attested in any in-window text with a syr source record (see Held claims).
- `retrieval`, `relations`, `claim_guards`: unchanged. The claim_guard sentence fails the readability formula (FK 12.3, FRE 46.1, 22 words); it was left untouched per the brief's rule on `claim_guards`. Flag for the lead if the CI gate reads `claim_guards`.
- `use_note.years` kept {337, 410}. 337 rests on XXII.25. The 410 end is the window's end; the latest passage the draft voices is Sozomen's later account of Sapor's persecution and Ephrem's Nisibene XXI (bishop Abraham, after Valgesh). Nothing removed or added moves the span, but nothing in the draft is dated after the 360s.
- `use_note.status`: reviewed -> provisional.
- Body emptied.

## Removed body commentary (verbatim)
```
A Tier 1, CT-tagged entry, grounding the C2 Primary gravity. The CT
contest (historical scope: internal structure thin/contested) is
carried in the evidential sense and in syr.contested.qyama-structure.
The Ephrem-choir-leadership claim is excluded from the evidentiary
basis (later hagiography, outside the window), enforced here by the
do_not_retrieve_when rule. What IS in-window: that choirs of the bnat
qyama performed the madrashe.
```
Note on that body: its last sentence ("What IS in-window: that choirs of the bnat qyama performed the madrashe") is not borne out by any vendored in-window text (see Held claims, item 1).

## Held claims
1. Daughters of the covenant as the choirs that sang Ephrem's madrashe. No in-window vendored text says it. What exists: (a) the sixth-century Syriac Life and Jacob of Serug's memra (syr.source.ephrem-vita-tradition, unvendored, outside window); (b) Gwynn's NPNF introduction, 1898, etic, citing "his biographer": `npnf213...xml` lines 11252-11254, "partly by the help of a choir formed among the nuns whom he employed to sing them, morning and evening, in the churches"; (c) Braun's footnote quoting the Life, etic: `synodicon-orientale_das-buch-der-synhados-deu_braun1900.txt` lines 16678-16680; (d) the Synod of George, May 676, canon on the "Bundestöchter" (they are to "am Begräbnisstage Madraschen singen"), same file lines 16655-16666, far outside the window. Needed: a vendored edition of Jacob of Serug's memra on Ephrem or the Syriac Life (to voice as "later tellers say"), and a source record for it.
2. "Daughters of the covenant" (bnat qyama) as a name used in our years. Aphrahat's vendored texts name the women "virgins" (NPNF 25845-25846, 25931-25932, 25948) and "virgins" in VII.20 (Hallock line 57). Only Labourt (1904, etic, no syr source record) reports Persian martyr Acts naming "des fils du pacte et des filles du pacte" (`labourt...1904.txt` lines 2394-2399, citing Acta Sciahdustis, M.O. p. 89). Needed: a vendored edition of the Persian martyr Acts (Assemani/Bedjan) with a source record.
3. "Stayed in town, among their own kin, and served the congregation." Not in Aphrahat. Partial later support only: Sozomen HE II.12 (Tarbula, a holy virgin, living with her servant and her widowed sister, `npnf202...xml` lines 29078-29081, one Persian case) and HE II.13 (monks and holy virgins "who served the churches", lines 29143-29145; the draft voices this one as a later account). A firmer in-window witness exists but has no syr source record: the Synod of Isaac, 410 (see New source record needed). Modern statements of the town/kin picture (Harvey, Griffith) are unvendored.
4. "Did not leave for the desert." No vendored passage. Needed: an in-window text that says where the covenant lived.
5. "Lifelong / for good." No passage names a lifetime term. Kept instead: the warning not to turn back (NPNF 25841-25843; Hallock line 57).
6. "Older than and different from desert monasticism." No in-window comparison. Two etic vendored works disagree (Parisot's preface, `aphrahat_demonstrationes...parisot1894.txt` lines 924-926, says Antony's disciples brought monasticism to Persia early in the fourth century; Labourt, lines 2455-2456, says the institution grew without outside influence).
7. "Formal internal structure thinly and contestedly documented." Rests on Malki and Griffith (unvendored). Left to syr.contested.qyama-structure; the guard remains in `use_note.not_for`.

## False limits corrected
- None of the current limit sentences is contradicted outright. Two were unsupported and are removed: "they did not leave for the desert" (no passage either way) and the implied "not flight" contrast in `senses.personal`, which sits against Dem. VI.1, NPNF 25730-25731: "Whosoever adopts the likeness of angels, let him be a stranger to men."
- New limit in the draft, tested: "He names no monastery for them and sends them to no desert." Searched NPNF Aphrahat (lines 24546-28600) for monaster/desert/wilderness/cloister/convent: hits are only Nebuchadnezzar, Israel, Christ's temptation, Elijah and John (VI.13), and the shepherd; HAL for monastery/desert/wilderness/anchorite: only "an example of anchorites" (VII.19, line 56, a figure of Gideon's test) and Israel in the desert (line 89); PAR Latin for monasteri/coenobi/eremo/deserto/solitudin in the Demonstrations: only Israel, Elijah, John and Joseph. True of all vendored Aphrahat.

## Confidence
- citation_specificity: B -> A. Every locus now names a division and file lines, and each passage was read this session.
- verification_state: verified-via-authority -> verified-direct. Every remaining claim was checked against vendored text in this pass; the unvendored authorities are dropped.
- formation_confidence: Widely Accepted -> Documented. What the draft says stands on the community's own writings (Aphrahat, Ephrem); the one later element is voiced as "our later tellers". divergence_note stays null.
- evidentiary_weight: load-bearing (unchanged).

## Sources dropped
- syr.source.harvey-voiced-silence (unvendored): dropped.
- syr.source.griffith-qyama-studies (unvendored): dropped.
- syr.source.malki-qyama (unvendored): dropped.
Three unvendored sources removed from `sources` (waiver count).
Sources added (all existing syr source records): syr.source.aphrahat-demonstrations-hallock, syr.source.aphrahat-demonstrations-parisot, syr.source.ephrem-nisibene-hymns, syr.source.sozomen-historia-ecclesiastica.

## New source record needed (not used in the draft; offered for the lead)
- File: `cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt`
  - Edition line (header): "Synodicon orientale ou Recueil de synodes nestoriens, publié, traduit et annoté par J. B. Chabot, d'après le ms. syriaque 332 de la Bibliothèque nationale et le ms. K. VI, 4 du Musée Borgia, à Rome (Notices et extraits des manuscrits de la Bibliothèque nationale et autres bibliothèques, tome trente-septième)", Paris 1902.
  - Rights line (header): "Public Domain (pd-us-by-date: published 1902); the item record carries no rights field".
  - Passage: Synod of Isaac (Seleucia-Ctesiphon, 410), canon III, lines 17004-17009: "désormais, tout évêque, prètre, diacre, sous-diacre ou clerc 5) qui habitera avec des femmes, et non pas seul, chastement et saintement, comme il convient au ministère de l'Église, les hommes avec les hommes séparément, ne sera pas admis au ministère de l'Eglise." Chabot's note 5 at line 17049: "Litt. : «le fils de l'alliance »". My English: "from now on, every bishop, priest, deacon, subdeacon or son of the covenant who lives with women, and not alone, chastely and holily, as befits the ministry of the Church, men with men apart, shall not be admitted to the ministry of the Church." Also canon VIII, line 17088 with note 7 at 17109 ("Aux : fils de l'alliance").
  - Second witness: `synodicon-orientale_das-buch-der-synhados-deu_braun1900.txt` lines 878-884: "dass nunmehr kein Bischof, Priester, Diakon, Hypodiakon oder Bundessohn, der mit Weibern zusammenwohnt und nicht keusch und allein, wie es dem Kirchendienst geziemt — Männer mit Männern allein — zum Kirchendienst aufgenommen werde." Header rights: "Public Domain (pd-us-by-date: published 1900)".
  - Why it matters: it is the one in-window text (410, the window's last year; the Persian church, Aphrahat's side) that counts the son of the covenant within "the ministry of the Church" next to the clergy, with Aphrahat's own rule of men living with men. If a record is made, the record could add: "At the synod of 410 our bishops counted the son of the covenant in the ministry of the church. He was to live chastely and alone, men with men." Not used in the draft because no syr source record exists for it.

## Sibling records repeating a changed claim (not edited)
- records/syr/voice_craft/syr.voice.craft.md line 85: "the qyama, a lifelong promise kept among our kin in the town rather than in the desert."
- records/syr/voice_craft/syr.voice.craft.md line 97: "a lifelong vow of celibacy and watchfulness, kept among our own kin, in town, inside ordinary life. Our discipline is refusal within the world, not flight from i[t]"
- records/syr/force/syr.force.qyama-commitment.md line 25: "Its first datable witness is Demonstration 6, from 337. That text treats the order as already set up." (fine) and line 28: "vowed celibacy entered for life, lived among kin, serving the congregation"
- records/syr/demonstration/syr.demo.woman-authority.md lines 27-28 (locus): "the daughters of the covenant, the choirs that performed the madrashe; the vow itself a celibate life for good"; lines 47-49: "the same lifelong vow as the men, living not in a desert but in their own town, among their own kin. It is told, though none of our own writings says so, that their choirs sang our hymns in the churches"; "meant giving up marriage for good".
- records/syr/story/syr.story.qyama-morning.md line 55: "Among them, later accounts say, stands the choir of the daughters of the covenant."; line 59: "the covenanters keep their fast and go back to their own households and their work in town. There is no cloister."
- records/syr/story/syr.story.choirs-tradition.md line 46: "Later accounts say the daughters of the covenant sang the madrashe, our teaching hymns, in the churches." and line 57 (use_note.means).
- records/syr/term/syr.term.madrasha.md line 48: "performed by choirs (later accounts name the daughters of the covenant)".
- records/syr/honest_limit/syr.limit.f5-women-own-words.md line 22 (locus): "Ephrem's madrashe, which later accounts say women's choirs sang".
- records/syr/source/syr.source.aphrahat-select-demonstrations.md line 39 (body): "Dem VI is the earliest firmly dated source for the bnay/bnat qyama".
- records/syr/contested_claim/syr.contested.qyama-structure.md line 40: "The order itself is not in doubt: vowed, celibate, town-resident, liturgically serving men ..."
- records/syr/world_core/syr.core.syriac.md line 32 (formation_logic): "It is told, though none of our own writings says so, ..." (choirs).

## Open questions for the project lead
1. The Synod of 410 (Chabot/Braun) is the only in-window text that places the son of the covenant inside the church's ministry. Make a syr source record for it so the congregation link can be voiced? (Edge of the window; Persian side.)
2. The women's choirs: the only vendored witnesses are etic (Gwynn 1898, Braun's footnote) or far later (Synod of George, 676). Should sibling records that voice "later accounts say the daughters of the covenant sang the madrashe" keep that line on the strength of the unvendored Life and Jacob of Serug, or hold it until one of those is vendored?
