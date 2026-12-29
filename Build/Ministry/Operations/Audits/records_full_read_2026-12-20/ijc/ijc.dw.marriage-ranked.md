Sentences read: 23 | supported+fair: 18 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 0 | changed: 6 | held: 0

# ijc.dw.marriage-ranked

## Changes
1. `text`. OLD: "The treatise's whole argument is that continence ranks above marriage, and it states this as settled teaching, not contested doctrine." NEW: "The treatise argues that continence ranks above marriage, and it states this as settled teaching, not contested doctrine." Class: stretch (universal "whole argument"; the treatise also teaches the duties of widows, prayer and almsgiving). Concerning Widows XII.69 (cic/texts/npnf210_ambrose-select-works-letters.xml, line 39913): "It is then lawful to marry, but it is more seemly to abstain".
2. `text`. OLD: "What we did not leave you is any household's own account of an ordinary marriage from the inside. What we left is where our teachers ranked marriage, and why." NEW: "Augustine does tell of one household from the inside. His mother bore a hot-tempered husband with patience, and there was no strife between them. Our treatises tell where our teachers ranked marriage, and why." Class: FALSE LIMIT (and archivist wording "did not leave you", "what we left"). Augustine, Confessions IX.9.19 (cic/texts/npnf101_augustine-confessions-letters.xml, lines 13969-14009): "as he was earnest in friendship, so was he violent in anger; but she had learned that an angry husband should not be resisted ... it had never been reported ... that Patricius had beaten his wife, or that there had been any domestic strife between them, even for a day".
3. `use_note.not_for[2]`. OLD: "a claim that we have any ordinary household's own account of marriage". NEW: "a claim that these treatises are any household's own account of marriage". Class: the guard forced the same false limit. Same passage.
4. `tensions[1]`. OLD: "money and dowry, the cell's other named concern, are not addressed here - this record answers only the marriage half of F5-T's question" (the YAML also showed doubled apostrophes). NEW: "Dowry is not taken up in this teaching. Money comes in where Ambrose says a widow need not marry again to meet her needs. Here we speak mainly of where marriage ranks." Class: FALSE LIMIT (in part) and build talk ("the cell", "this record", "F5-T"). Concerning Widows XI.67 (lines 39892-39900): "widows who have been in the habit of giving neither are in want of their necessary expenses, nor of help, who in very great dangers have often guarded the resources of their husbands ... when there is no special cause for marrying, the desire of so doing should not exist." Searched the treatise (lines 38761-40354) for "dowry": no hit.
5. `use_note.not_for[3]`. OLD: "a claim about dowry or money, which this treatise does not address". NEW: "a claim about dowry, which this treatise does not address". Class: guard forcing a false statement (money is addressed, XI.67).
6. `tensions[0]`: only the doubled apostrophe in "virginity''s" (a plain YAML scalar showed it literally) corrected to "virginity's"; words otherwise unchanged.
7. `use_note.status` reviewed to provisional. `sources`: Concerning Widows locus given exact lines and XI.67-XII.69 added; added `ijc.source.augustine-confessions` (IX.9.19; `kind: vendored`; license `public-domain` copied from existing entries).

## Checked and left as it is
- Paul's words and Ambrose arguing from them: Concerning Widows I.2 (lines 38843-38853), "The wife is bound as long as her husband liveth ... let her marry whom she will, only in the Lord. But she will be happier if she so abide".
- "A widow who remarried did nothing wrong.": XI.68 (lines 39901-39906), "For I do not forbid second marriages, only I do not advise them".
- The paths: Letter LXIII.40 (lines 45069-45079), verbatim in substance, "This way is taken by most."
- `positions` 0-2, `tensions[0]`, `use_note.means`, `not_for[0-1]`: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Marriage is not wholly absent from this world's record (file lines
38845-38850). ijc.limit.marriage-money covers what remains absent: any
account of marriage or money from an ordinary household's own
perspective, rather than a teacher's ranking of the institution.
```

## Not settled
- `ijc.limit.marriage-money` (not my record) is named in the removed body as covering "any account of marriage or money from an ordinary household's own perspective". Confessions IX.9 may contradict that limit too; whoever holds it should check.
- Dates: `use_note.years` 377-396; left as it is.

## Round 1 review fixes

Review: `Build/Ministry/Operations/Audits/ijc_full_read_review_round1_part1_2026-12-20.md`.

- Finding 4 (blocking), applied as worded.
  - `text`, old: "Augustine does tell of one household from the inside. His mother bore a hot-tempered husband with patience, and there was no strife between them." New: "We tell little of an ordinary marriage from inside the household." The following sentence "Our treatises tell where our teachers ranked marriage, and why." is kept.
  - Removed `sources` entry: `ijc.source.augustine-confessions`, locus "Confessions IX.9.19 (his mother bore a husband violent in anger, and there was never domestic strife between them; npnf101 lines 13969-14009)", license public-domain. Why: source record line 17, "Book 9 ch. 7 and Book 8 ONLY". The limit stays softened ("We tell little of") because IX.9.19 contradicts the old "What we did not leave you is any household's own account" (rule a).
  - `not_for[2]` left as rewritten, as the reviewer says.
- R13 (`ijc.limit.marriage-money`, same fault elsewhere): not my record; not touched.
- R14 (dates, years 377-396): for the lead; left.
- Scope check: Concerning Widows I.2 and XI.67-XII.69 in scope; Ambrose Ep. LXIII.40 is in the epistles record's list ("Ep. 63 ... section 40"). Checked the three paths against npnf210 lines 45069-45077: "high and steep ... rocky and rough ... smooth and even it reaches the camp of the saints by a longer circuit. This way is taken by most." Left.
- Dates restored: none listed.

### Possible widening for the project lead
- `cic/texts/npnf101_augustine-confessions-letters.xml` lines 13969-14009 (Confessions IX.9.19): Monica's married life with a husband quick to anger, told from inside the household.
