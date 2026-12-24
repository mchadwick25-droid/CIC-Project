# hal.story.ciceronian-dream

Sentences read: 40 | supported+fair: 33 | stretch: 4 | unsupported: 1 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 1 | changed: 7 | held: 1

Fields read: `tellable_as`, `text`, `telling`, `absent_detail`, `modern_contrast`, `use_note`, `narrative_tier_justification`. Passages: Ep. 22 sec. 30 (cic/texts/npnf206_jerome-principal-works.xml, lines 6460-6511); Rufinus, Apology Book II.6-7 (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 49076-49143); Jerome, Apology Book I secs. 30-31 (same file, lines 52447-52462, 52535-52557).

## Telling changed
1. OLD: "His enemies, Rufinus among them, later mocked him over the dream and the oath. They pointed out that his pages never stopped quoting the classics." NEW: "His enemy Rufinus later mocked him over the dream and the oath. He pointed out that his pages never stopped quoting the classics." Stretch (plural for one case). Rufinus, Apology II.7 (lines 49126-49130): "tell me whether there is a single page of it in which he does not again declare himself a Ciceronian, or in which he does not speak of 'our Tully,' 'our Flaccus,' 'our Maro.'" Jerome's Apology I.30 (lines 52447-52456) answers one accuser, and names the earlier questioner "Sallustianus Calpurnius" as the same man. No second enemy is found in this world's registered texts.

## Changes (other fields)
2. `text`: "His enemies later pointed out that his pages never did stop quoting the classics." -> "His enemy Rufinus later pointed out that his pages never did stop quoting the classics." Same finding.
3. `absent_detail`: "Rufinus later mocked him with exactly that question, and with the oath''s apparent breach." -> "Rufinus later mocked him over the oath''s apparent breach." Contradicted: Rufinus does not ask whether the dream happened; he takes the oath as sworn and charges perjury (Apology II.6, lines 49076-49081: "I will shew that perjury is looked upon by him as lawful"; II.8, lines 49170-49176). It is Jerome who later calls it "a mere dream" (Apology I.31, lines 52537-52538).
4. `absent_detail`: "we loved the polish of pagan letters and the plainness of scripture with the same trained ear, and we never made the two loves easy together." -> "Jerome loved the polish of pagan letters, found the plain style of the prophets hard, and went on naming the classics after his oath." Stretch (Jerome's case made a universal "we ... never") and contradicted in part (the passage says the prophets' style "seemed rude and repellent", lines 6470-6471, not that he loved its plainness). Jerome owns the rest: Apology I.30 (lines 52449-52452): "I have sometimes made mention of the learning which I then condemned."
5. `modern_contrast`: "a recognized rhetorical device of the age for dramatizing ... that this world never resolved" -> "a story told to teach, dramatizing ... that Jerome himself never resolved". The genre claim ("recognized rhetorical device of the age") rests on no vendored passage (held); "this world never resolved" is a stretch from one man to the community. Ep. 22 is an exhortation (sec. 30 is told inside counsel to Eustochium); Jerome's continued quoting: Apology I.30 as above.
6. `narrative_tier_justification`: "embedded in an exhortatory letter - a recognized rhetorical and spiritual device of the age; the tension it dramatizes is widely accepted as a real, lived formation tension" -> "told in an exhortatory letter, to teach; the tension it dramatizes is real in Jerome''s own later writing". Same held genre claim; "widely accepted" is a scholars' consensus claim with no passage. Tier 3 kept.
7. `sources`: Ep. 22 locus given exact lines. Two new entries: hal.source.rufinus-apology (Apology II.6-7, lines 49076-49143) and hal.source.jerome-apology-rufinus (Apology I.30-31, lines 52447-52462, 52535-52557). Both kind vendored, divisions vi.xi and vi.xii inside their registered scope. License value copied from existing entries for each source (hal.figure.rufinus). `use_note.status`: reviewed -> provisional.

## Checked and left as it is
Every other sentence of `text` and `telling` checked against Ep. 22 sec. 30 (lines 6460-6511): the road to Jerusalem and the library (6463-6466); fasting then Cicero (6466-6467); tears then Plautus (6467-6469); prophets "rude and repellent" (6470-6471); fever, funeral preparations (6474-6480); judgment seat, "I am a Christian", "Thou liest, thou art a follower of Cicero and not of Christ" (6480-6487); scourged, "fire of conscience" (6489-6492); the oath "if ever again I possess worldly books ... I have denied Thee" (6500-6502); eyes "drenched with tears" (6503-6504); "read the books of God with a zeal greater than I had previously given to the books of men" (6510-6511). "in a letter meant to teach" and "told the story against himself": fair. `tellable_as`, `use_note.means`, `use_note.not_for`: sound.

## Held claims
- "a recognized rhetorical (and spiritual) device of the age" and "widely accepted" (modern_contrast; narrative_tier_justification). Searched: npnf206 Ep. 22 and headnotes, npnf203 both Apologies, De viris. No ancient or registered passage calls the dream a device of the age. Would need a source record for a scholar's study of the genre.

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from cleared Doc_09a S8. The rough-style confession is Ep. 22
sec. 30's own content ('the style seemed rude and repellent' in the
Fremantle rendering - collate at first verbatim use); the enemies' jibe is
the Apology exchange's attested content. Serves F2-P (confused or bored by
the Bible - this world's own scholar knew exactly that experience) and
F1-P.

C-P: "I want to believe in Jesus, but I can't" - the one story this world tells against itself about divided devotion before Christ, in its own teller's words.
```

## Not settled
- Dates: `use_note.years` 384 (OG-24: 384 or 374; the passage gives no year). Left.
- Ep. 70 (to Magnus) answers the same critic on quoting the classics; it is vendored in npnf206 but has no hal source record. Not used.
- Jerome's Ep. 22 says "that this was no sleep nor idle dream" (lines 6505-6506), while his Apology I.31 calls it "a mere dream". The record's "dream" wording and "cannot be established" are consistent with both; noted only.

## Round 1 review fixes
Passages are in cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml.
1. Finding 4 (part 9, non-blocking), applied as worded. `modern_contrast`: "(his own pages never stopped quoting the classics he swore off)" -> "(his own pages went on naming the classics he swore off, as Rufinus charged and Jerome owned)". Rufinus, Apology II.7 (lines 49126-49130): "tell me whether there is a single page of it in which he does not again declare himself a Ciceronian". Jerome, Apology I.30 (lines 52447-52452): "I have sometimes made mention of the learning which I then condemned".
2. Same fault in another field, and shared matter 10. `text`: "His enemy Rufinus later pointed out that his pages never did stop quoting the classics." -> "His enemy Rufinus later charged that his pages never did stop quoting the classics." "Pointed out" gave the charge as fact. Same passages.

Left for the project lead: the recorded `telling` closes "He pointed out that his pages never stopped quoting the classics." No blocking finding names it, so it was not changed; "He charged that ..." would match `text`. Also Ep. 70 (unregistered) on the same critic, and `use_note.years` 384 (OG-24).
