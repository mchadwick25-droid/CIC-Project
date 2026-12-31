Simulated review — informational only, not an Article 31 substitute.

Reviewer model: Opus 5.5
Drafter model: Sonnet 5.5
Reviewer agent: passage-finding record reviewer, round 2 recheck
Drafter agent: passage-finding record reviser (Sonnet)
Round: 2
Truncation check, method 1: Each of the 15 files the revision touched (13 quote records, 2 source records) had its last two lines printed with an end marker after them. Every file showed its closing frontmatter `---` followed by its one-line body, ending on the expected final words (for example "...lines 8142-8147." for since-therefore, "...then nature is evil." for if-from-an-angel, "...(Doc_02 SS1)." for on-christian-doctrine).
Truncation check, method 2: Line counts from `wc -l` (it-is-true 55, since-therefore 53, what-you-call-sunday 52, the-authority 56, it-was-not-i 51, if-from-an-angel 52, that-man 49, all-sins 51, who-should-despair 51, but-since-no-one 53, one-principal-reason 54, a-pious-man 51, as-the-eternal-life 49; source on-christian-doctrine 33, on-marriage-and-concupiscence 27), each matching round 1's count plus the lines the diff adds. Each file's frontmatter was also parsed whole with a YAML parser, and every one loaded without error.


VERDICT: CLEARED REVIEW

All nine round 1 findings are resolved. The revision brings in no new substantial error. This was a targeted recheck of the changed lines against round 1's findings and the cited `cic/texts` lines. It was not a fresh full review.

## Status of round 1 findings

### 1. Reply to Faustus loci without the book: resolved

- **1a** `it-is-true-that-christians-pay-religious-honor`: the locus and body now read "Book XX, section 21". This matches round 1's text.
- **1b** `since-therefore-a-righteous-man-serving-it`: the locus and body now read "Book XXII, section 75". This matches.
- **1c** `what-you-call-sunday-we-call-the-lords-day`: the locus and body now read "Book XVIII, section 5". This matches.

### 2. On Christian Doctrine locus and years: resolved

`the-authority-of-the-old-testament`: the locus and body now read "Book II, chapter 8, 'The Canonical Books', section 13", and `years` is `{from: 397, to: 397}`. Each matches round 1's text.

The reviser also changed `sources[0].source_id` from `lpc.source.augustine-on-christian-doctrine-npnf102` to `lpc.source.augustine-on-christian-doctrine`. Round 1 did not ask for this, but it is a correct fix. No record with the old id exists in `records/lpc/source/`, so the reference was dangling. The new id is an existing record for this same NPNF vol. II work.

The reviser added `shelf_row: npnf102_augustine-city-of-god-christian-doctrine--on-christian-doctrine` to that source record. The row id exists in `cic/corpus-map/latin-pastoral-congregational-christianity.yaml`.

### 3. On Marriage and Concupiscence loci and the false body note: resolved

- **3a** `it-was-not-i-who-devised-the-original-sin`: the locus now reads "Book II, chapter 25 [XII.]", and the body reads "Book II, chapter 25". This matches.
- **3b** `if-from-an-angel-what-was-the-angel`: the locus and body now read "Book II, chapter 48". The false claim that this is "the last part of the chapter's answer" is gone. The body now reads "The passage answers an opponent who argued...", which is round 1's text.

### 4. Letter CIV years: resolved

`that-man-therefore-obtains-heaven`: `years` is now `{from: 409, to: 409}`. This matches the letter's heading "(a.d. 409.)" at line 41849.

### 5. Sermon XXI, the unforgivable sin: resolved

`all-sins-then-are-forgiven-to-them`: `means`, `not_for[1]` and both `claim_guards` entries match round 1's text word for word.

**Index check.** The reviser replaced the second `not_for` item, which is zero-indexed `[1]`. Round 1 meant that item. Its evidence was that `not_for[1]` "refers to 'this one' without ever saying what it is". The only `not_for` item that says "this one" is the old second item: "a claim about which acts, apart from this one, the church counted as unforgivable". The first and third items are unchanged, as round 1 intended.

**Nothing needed was lost.** The removed line warned against using the passage for other acts the church held unforgivable. The passage itself says the opposite: "where there is not this sin ... all other sins are forgiven" (line 12755). The new `not_for[1]` blocks treating any single act as the unforgivable sin. The unchanged `not_for[2]` still blocks claims about how the church treated a person. The removed line protected nothing that these do not now cover.

**Source check.** The new wording is true to the sermon:
- "the lasting hardness of a heart that will not repent" renders "the persevering hardness of an impenitent heart" (line 12742).
- "impenitence held to the end of life" matches "perseveres in hardened impenitence even to the end of this life" (section 22, line 12746).
- "cannot be found in anyone while he still lives" matches "cannot be taken hold of in any one ... as long as he is still in this life" (line 12742).

### 6. Sermon XXVII, the forgiven killing of Christ: resolved

`who-should-despair-of-the-forgiveness-of-his-sins`: `means` and both `claim_guards` entries match round 1's text. Against lines 13577-13578, the hearers are those who heard Peter after the Holy Spirit came, "understanding as they did that they were guilty of the Blood of Christ", and they were told "Repent, and be baptized". So "the people of Jerusalem who heard Peter preach, repented and were baptized" is accurate.

The new first guard now blocks the anti-Jewish reading. The existing `not_for` line on daily life is kept.

### 7. On the Gift of Perseverance: resolved

`but-since-no-one-has-perseverance-to-the-end`: `means` and both `claim_guards` entries match round 1's text. The new wording is true to the source:
- Lines 21811-21812 say perseverance is given only "when the end itself has come".
- Line 21812 says other endowments "may be kept and lost".
- Line 21813 says "nor others which he could lose before the end".

### 8. Reply to Faustus XXII.75, soldiers: resolved

`since-therefore-a-righteous-man-serving-it`: `means` and both `claim_guards` entries match round 1's text. The old two-sentence guard is merged into one, as round 1 gave it.

The reference to Moses matches section 74 (line 8128): "the account of the wars of Moses will not excite surprise or abhorrence, for in wars carried on by divine command, he showed not ferocity but obedience".

### 9. City of God I.9, the self-contradicting trigger: resolved

`one-principal-reason-why-the-good-are-chastised`: `retrieve_when[2]` now reads "Why did good people suffer along with the wicked when disaster struck your city?", which is round 1's text. The unanswered-prayer trigger is gone. The record's `not_for` and guard now agree with its triggers.

## New substantial findings

None.

## Checks on the lines the revision touched

- **YAML.** All 15 touched files parse. Each new list item is a proper string under its list, and the `claim_guards` lists now have two entries where round 1 asked for two.
- **Fidelity.** Every new or changed line agrees with the cited `cic/texts` lines, as given above. No `text` field changed.
- **Round 1 non-blocking notes.** Notes 1, 2, 3, 7 and 8 were applied as suggested:
  - the Petilian guard
  - the forty-four-books guard
  - the Nectarius guard premise
  - `formation_confidence: Documented` on the Marriage and Concupiscence source
  - the new `not_for` line on endless punishment

  Notes 4, 5 and 6 were not applied. They were non-blocking.
- **Sentence length (non-blocking).** Some new sentences in metadata fields run past 25 words:
  - the `means` lines for findings 5, 7 and 8 (about 27, 31 and 40 words)
  - the first perseverance guard (29 words)
  - the Sermon XXVII daily-life guard (33 words)

  Each is round 1's own prescribed text, copied exactly. Each sits in `use_note` or `claim_guards` guidance, which the voice reads but does not speak, so this is not a defect in participant-facing text. The finding 8 `means` could split after "unjust" if a later pass touches it.
