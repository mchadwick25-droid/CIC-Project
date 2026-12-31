# V7 record-fault fixes, pahc: round 3 recheck

Reviewer: Opus. Date: 2026-12-16. Scope: R2 findings and round-3 changes. This is the last round under the cap, so a finding must be wrong, unsupported or misleading.

Verdict: PASS

Round 3 changed two records, as the round-3 log says: `pahc.limit.enslaved-voices` and `pahc.quote.two-female-slaves-who-were-called-deaconesses`. `python -m engine.m10.cli records pahc`: PASS. `python -m engine.m10.cli regate pahc --base origin/main`: PASS. Every remaining note is "already failed at the base and unchanged", and none is on either round-3 record. Source: B = `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml`.

## R2 findings

1. `pahc.limit.enslaved-voices` `why_sources_cannot_answer`: **resolved.** The field now says the base has "no text by anyone writing as an enslaved person". It calls Pliny's two ministrae "the only enslaved members described from outside", not "the single individualized case". It adds Hermas's claim to have been sold, with the Vatican reading as a caveat (B lines 649-650). The field now agrees with the statement and the locus. "Survives" is gone, and "comes to us" replaces it.
2. `pahc.limit.enslaved-voices` `sources`: **resolved.** The Pliny locus holds only Pliny content and keeps R1's "come individually into view here, through an interrogator's pen". A new row cites `pahc.source.shepherd-hermas` at "Vision First ch. I", with the Vatican note, licensed public-domain. That source record exists, is vendored as B, and is already cited by nine other pahc records. The link to a project record inside the locus is gone.
3. `pahc.quote.two-female-slaves-who-were-called-deaconesses` body: **resolved.** The paragraph with "for the an outside description" was removed in full. The quote `text`, `modern_rendering` and front matter are unchanged in round 3. `grep "for the an"` over `records/pahc/` finds nothing.

## Round-3 changes: findings

None.

Checked, no finding:
- The statement's Hermas sentence ("the man who raised him sold him to Rhode in Rome ... another copy of his text says the man sold a young woman") matches B line 649 ("He who had brought me up, sold me to one Rhode in Rome") and the editor's note at line 650 ("sold a certain young woman at Rome"). The statement was not changed in round 3.
- "Almost none" and "almost everything", in both the statement and use_note.means, agree with the new `why_sources_cannot_answer`.
- `formation_confidence` stays Documented. The Hermas variant is presented as uncertain in the text itself, so the record does not present a disputed reading as settled.
- The round-3 fields are unvoiced (`why_sources_cannot_answer`, `sources`, the body). So the world-years and record-talk checks do not apply to them.

Observations, not findings (none is a round-3 change, and none is in a voiced field):
- `why_sources_cannot_answer` still gives the corpus as "letters, a manual, church orders, and an apology". It does not name the genre of the Shepherd, though the same field now names Hermas. This text is from before round 3, and it does not misstate a fact the record relies on.
- The remaining body of the quote record still speaks of "the office and the torture", while `modern_lens_note` now says whether it was an office "is not settled". This is body commentary from before round 3, and it falls under the live-commentary rule for the next edit of this file.
- Carried forward from R2 finding 6: `Build/worlds/pahc/Open_Gaps_Tracking.md` OG-52 still says to "mark the reading as debated" on the third reader's word. The records no longer rely on that claim. The tracker needs an appended entry when this fix round closes. This is a tracker task, not a record fault.

## Quotes re-verified

These match the vendored file exactly, ignoring whitespace and in-line notes.
- Hermas, Vision First ch. I, "He who had brought me up, sold me to one Rhode in Rome": B line 649. It is used only as a paraphrase in the statement, and the paraphrase is accurate.
- Vatican reading, "sold a certain young woman at Rome": B line 650. It is quoted in the new Hermas locus as "sold a certain young woman", a verbatim excerpt.
- Pliny, "two female slaves who were called deaconesses (ministræ)": `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml` line 19504. The quote record's `text` was not changed in round 3.
