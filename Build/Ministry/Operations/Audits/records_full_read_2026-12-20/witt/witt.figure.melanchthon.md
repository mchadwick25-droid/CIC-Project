Sentences read: 6 | supported+fair: 3 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 0 | changed: 2 | held: 0

# witt.figure.melanchthon

## Changes
- `claim_guards`. OLD: "a participant wants a personal biography, a quotation in Melanchthon's own private voice, or any detail we must not supply - only the Confession's own institutional role is held". NEW: "a participant wants a full personal biography of Melanchthon - we hold the Confession he drafted, his own Apology of it, and Luther's letters to and about him, not a telling of his whole life". Class: false limit. Passages: the Apology, cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, line 97: "Philip Melanchthon Presents His Greeting to the Reader"; Table Talk, cic/texts/luther_table-talk_bell1886.txt, lines 2748-2750: "Philip Melancthon demanded of Luther whether ... For thereby, doubtless, said Melancthon, people" (his own spoken words), and 3225-3228: "What Philip Melancthon writeth hath hands and feet"; Currie letters headed "To Philip Melanchthon" at lines 6319, 13335, 13516, 13648, 13769.
- `confidence.divergence_note`. OLD: "No vendored source in this library supplies any biographical detail about Melanchthon beyond this role - no birth or death date, no personal history, no direct quotation of his own outside the Confession's own institutional voice." NEW: "This library also holds his own Apology of the Confession, with his greeting to the reader, and Luther's many letters to and about him (Currie) and Table Talk sayings that name him; it gives no full personal history." Class: false limit; same passages.
- `sources`: AC locus given the signers' lines; added the Apology and Currie entries. Body cut (below).

## Checked and left as it is
- `bridge_line` (the scholar who wrote the Augsburg Confession in 1530; an Elector, princes, and two city councils signed it before the Emperor; it set out the movement's teaching in one text): cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 34-39 ("by Philip Melanchthon"), 1551-1567 ("let men see a summary of the doctrine of our teachers"; "John, Duke of Saxony, Elector" ... "Senate and Magistracy of Nuremburg. Senate of Reutlingen."). Supported. ("scholar" is a plain description; fair.)

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Narratable: true, but narrowly, and the boundary is stated directly rather than left implicit. This
library attests exactly one thing about Melanchthon directly: that he drafted the Augsburg Confession,
the strongest single evidentiary document this world holds. Doc_09 witt-S09's own usage guidance
instructs that this story be told "as an institutional act... not as a personal drama centered on any
one figure" - and that instruction bears directly on how this figure record should be used. Melanchthon
is narratable as the confession's own named drafter, standing behind an institutional, corporate act;
he is not narratable, from this library, as a person with a private biography, a personal conversation,
or any documented relationship to Luther beyond what the shared confessional project itself implies.
No Table Talk entry, letter, or personal reminiscence involving Melanchthon is vendored in this world's
library. A Representative drawing on this figure should introduce him as the Confession's drafter and
go no further than that role without inventing.

FEC / GRAVITY LINKAGE (closed at B-5): the connection this record's own Doc_09 entry named above is now a real relations[] entry in this file's frontmatter -- associated-with to G1 (Justified by faith alone [PRIMARY]), G6 (The two governments: the temporal sword, obedience, and the prince as addressee [SUPPORTING]) -- with the reciprocal edge declared on each gravity record itself (witt.gravity.*), exactly as this note said it would when B-5 ran. No longer parked.
```

## Not settled
- `dates.display` ("Documented in this library only as the Augsburg Confession's own drafter, 1530; no vendored source held here gives any other date for him") is contradicted by the Apology (1531) and dated Currie letters to him; it is a `dates` key I may not change. For the lead.
- Dates: `bridge_line` "in 1530" rests on the Confession's own title ("At the Diet of Augsburg in the Year 1530"). Left.

## Round 1 review fixes
Review: witt_full_read_review_round1_part13_2026-12-20.md.
- N2, `dates.display` ("no vendored source held here gives any other date for him"): contradicted by the Apology (cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, line 97) and the Confession's title page (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, line 35). Left for the lead (dates field). No change to the record.
