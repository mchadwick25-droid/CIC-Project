# Notes: syr.gravity.covenant-life

## What changed (summary)
- `description` rewritten to match the revised syr.term.qyama: the covenant is "a vowed way of life within our church" (no "core" ranking); men who take no wives and virgins who do not marry (Dem. VI.4); "sons of a covenant" (Hallock VII.25); fasting, watching, psalms and prayer (VI.2); Aphrahat's "the Only Begotten ... shall cause all the solitaries to rejoice" (VI.6) and Ephrem's pearl, "solitary one" and "type exact of the Only-Begotten" (Pearl II.1), set side by side without claiming one shared word; the limit narrowed to what can be checked ("That hymn speaks of Christ, not of the vowed"); Ephrem's "a wall to the consecrated virgins" (Nisibene XXI.5).
- Removed: "ascetic core" (ranking), "lifelong", "service", "stay inside the town congregation", "bnat qyama", "ihidaye, 'single ones'" as a name for the women, "The same word is also a name of Christ", "We rest this on ..." (process talk), "Both of them give it in the ihidaya material" (no such locatable text), the choirs manifestation.
- `manifestations`: four items, all checked: Aphrahat's book on the solitaries; the preachers of the church before baptism (VII.20); the virgins' answer "To a royal husband am I betrothed" (VI.7); Ephrem's plea to the bishop (Nisibene XXI.5).
- `name` kept ("Covenanted Ascetic Life (qyama / ihidaya) [PRIMARY - C2]"); it is a label field. `classification: primary` kept.
- `relations`: unchanged. `use_note.not_for`: unchanged. `use_note.years` kept {337, 373}; 337 rests on Dem. XXII.25 (Aphrahat's own colophon). `use_note.status`: reviewed -> provisional.
- `sources`: Aphrahat loci made precise; Hallock locus moved from "VII.20 (ihidaya)" (wrong: VII.20 has no such wording) to VII.20 (preachers, baptism) and VII.25 (sons of a covenant); Pearl Hymn II kept with lines; syr.source.ephrem-nisibene-hymns added (Hymn XXI.5). No source dropped.
- Body emptied.
- Consistency with the syr.term.qyama draft: same claims, same quotations (VI.4, VI.7, Nisibene XXI.5), same phrase "sons of a covenant", same "vowed way of life in/within our church". Neither draft voices town, kin, desert, lifelong, choirs or a shared Syriac word.

## Removed body commentary (verbatim)
```
Classification (Doc_04 C2): Primary, on the evidentiary basis set out
above, which excludes the 6th-century Ephrem-choir claim. Cross-check:
every remaining stream is independently Documented; Author Gravity is
LOW. Forces-connection (Doc_04): HELD - no evidence located of this
gravity shifting under external pressure in-window, and none
manufactured. Interaction: reshapes the authority ambiguity (the
covenant's charismatic standing is one of the two legitimation
pathways in C4) - carried as the association with
syr.gravity.authority-ambiguity; the C2xC6 cell stays 'no
demonstrated relationship' (the persecution record centers on the
episcopal hierarchy; qyama members are not attested as a targeted
group - absence reported, not assumed).
```
Two notes on that body for the build log: (a) "the covenant's charismatic standing is one of the two legitimation pathways in C4" is an analytic reading; Dem. VI instructs the vowed and never sets them beside bishops as a basis for authority (NPNF 25962-25964). (b) "qyama members are not attested as a targeted group": true of the edict as Sozomen reports it (priests and teachers, `npnf202...xml` lines 29099-29103), but Sozomen does list "monks, holy virgins, and others who served the churches" among the martyrs (lines 29143-29145) and tells of Tarbula, "a holy virgin" (29078-29081). "Not targeted" holds; "not touched" would not.

## Held claims
1. "The same word [ihidaya] is also a name of Christ, the Only-Begotten." No vendored text shows the Syriac. The English (NPNF VI.6; Pearl II.1) and the Latin (Parisot VI.6, "Solitarios ... Unigenitus") use two different words. Searched all of `cic/texts` for ihidaya and variants: only Labourt 1904 (etic, no syr source record), which glosses ihidaye as "solitaires" and says nothing of Christ. Needed: a vendored Syriac text readable at Dem. VI.6 or Pearl II (Parisot's Syriac OCR is noise), or a vendored lexicon/grammar entry, or an in-copyright authority (e.g. syr.source.brock-luminous-eye, unvendored) voiced only as a contested/etic note.
2. "Lifelong celibacy and service", "stay inside the town congregation". As in syr.term.qyama Held claims 3-5.
3. "bnat qyama" and "ihidaye, 'single ones'" as names for the women. As in syr.term.qyama Held claim 2; Aphrahat's vendored texts call the women "virgins".
4. Choirs of the daughters of the covenant performing the madrashe. As in syr.term.qyama Held claim 1 (only etic or far-later vendored witnesses; the in-window claim rests on the unvendored Life and Jacob of Serug).

## False limits corrected
- None contradicted. The limit "neither Aphrahat nor Ephrem says in his writings that the vowed share Christ's singleness" is true of the vendored selections searched, but it claims all their writings, which cannot be read here. Replaced with a checkable limit about the one hymn cited: "That hymn speaks of Christ, not of the vowed" (Pearl Hymn II, NPNF 21861-21914, read whole). Related passages a reader may raise: NPNF 26005-26007, VI.8 ("it befits the disciples of Christ to be like unto Christ their Master") and NPNF 26353, VI.19 ("in them Christ dwells"): these liken the vowed to Christ as disciples, not as sharing his singleness.

## Confidence
- citation_specificity: A -> A (now earned: every locus has a division and file lines, read this session; before, the loci were vague).
- verification_state: verified-direct -> verified-direct (every remaining claim checked against vendored text in this pass; quoted spans of 3+ words checked against the files with markup stripped and whitespace collapsed).
- formation_confidence: Documented -> Documented (all claims rest on Aphrahat and Ephrem in-window; divergence_note stays null).
- evidentiary_weight: load-bearing (unchanged).

## New source record needed
- None used. The Synod of Isaac (410) passage that counts the son of the covenant in "the ministry of the Church" is offered in syr.term.qyama/notes.md (Chabot 1902 lines 17004-17009, note at 17049; Braun 1900 lines 878-884) and would support a congregation link here too if a source record is made.

## Sibling records repeating a changed claim (not edited)
- records/syr/term/syr.term.ihidaya.md line 52 (plain_meaning): "One word names the vowed celibate ... It is also the Syriac title of Christ as the Only-Begotten. The two senses share one root"; lines 58-60 (senses.informational): "one root, yhd, 'one', heard in both"; line 68-69 (quick_meaning): "our word for the vowed celibate - and, at the same time, our title for Christ the Only-Begotten"; line 72 (use_note.means): "names both the vowed celibate and Christ as the Only-Begotten, two senses sharing the root yhd".
- records/syr/force/syr.force.qyama-commitment.md line 28: "vowed celibacy entered for life, lived among kin, serving the congregation".
- records/syr/voice_craft/syr.voice.craft.md lines 85 and 97 (lifelong vow, kin, town, not desert).
- records/syr/demonstration/syr.demo.woman-authority.md lines 27-28, 47-49 (choirs; lifelong; town and kin; not desert).
- records/syr/story/syr.story.qyama-morning.md lines 55, 59 (choir of the daughters; households and work in town).
- records/syr/term/syr.term.madrasha.md line 48 (choirs, daughters of the covenant).
- records/syr/contested_claim/syr.contested.qyama-structure.md line 40 ("town-resident, liturgically serving").

## Open questions for the project lead
1. syr.term.ihidaya states flatly that one Syriac word names both the vowed and Christ. Nothing vendored shows it. Hold it there too, or vendor a source that shows the Syriac?
2. The removed body called this gravity one of "two legitimation pathways" beside the bishops (C4). No vendored text says so. Should the relation to syr.gravity.authority-ambiguity stay as a builder's association only (as now), with no spoken sentence?
