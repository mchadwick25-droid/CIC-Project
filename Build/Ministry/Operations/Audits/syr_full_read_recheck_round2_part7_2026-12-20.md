# Syriac world full-read fixes: independent review, round 2 (targeted recheck), part 7 (story records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo state read: branch `claude/records-full-read-syr`, HEAD `e6f81dc3`. Round 1 state `db7a083a`. Base of the pass `aeb86dcd`.

Records: syr.story.abgar-addai-legend, syr.story.choirs-tradition, syr.story.ephrem-famine-death, syr.story.jacob-deliverance, syr.story.qyama-morning.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 9 of 9 round 1 findings fixed; 0 dates listed to restore, 2 date spans put back by the fixer and confirmed)

## Round 1 findings, rulings and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 (non-blocking) | choirs-tradition, narrative_tier_justification | yes | Diff db7a083a..e6f81dc3. New first sentence names Sozomen and Theodoret and puts the choir claim on Jacob's later homily. Unvoiced field. |
| F2 (non-blocking) | choirs-tradition, text, telling, absent_detail, use_note.means, modern_contrast | yes, in other words | syr.source.ephrem-vita-tradition (work, attribution_status, body). All five fields now say a later teller makes the choir claim. See finding 1 below on "only". |
| F3 (non-blocking) | choirs-tradition, text | yes | npnf203 lines 15062-15064: "gave the hearers at once great delight and a healing medicine". |
| F4 (non-blocking) | choirs-tradition, modern_contrast | yes, reviewer's words plus a Jacob line | Reads in order now; "it" problem gone. |
| F5 (non-blocking) | jacob-deliverance, telling | yes | npnf213 line 16765 ("strainest out gnats, and swallowest the just"); no "plague" of gnats in lines 13699-17504 (only "plague" hit is "when the plagues were stayed", not insects). |
| F6 (non-blocking, notes) | jacob-deliverance notes | yes | `git show aeb86dcd:records/syr/story/syr.story.jacob-deliverance.md` body ("Re-derived from syrstory006 (Tier 3) ...") matches the notes block word for word. |
| F7 (BLOCKING) | qyama-morning, sources locus | yes | npnf213 line 20028 (cycle heading "Fifteen Hymns For the Feast of the Epiphany"), line 20043 (Hymn I starts), line 20130 ("The heavens are opened, the waters break forth, the dove is in glory"), line 20142 ("To Thee be praise Who in this feast makest all to exult!"). Hymn X dropped. The quoted span 'in this feast' matches line 20142. |
| F8 (non-blocking) | qyama-morning, absent_detail, prefer_instead, narrative_tier_justification | yes, in all three fields | Diff. No "Edessa after the move", "does not travel" or "specific to pre-363 Nisibis" remains. The scene's own Nisibis setting (text, telling, use_note) is untouched and was not part of the finding. |
| F9 (non-blocking) | ephrem-famine-death, sources locus and notes | yes | palladius_paradise-v1-syriac_budge1907.txt line 1293 (the beds and daily service); line 1294 blank; line 1295 ("after a period of one month he brought his life to a close"). Notes now cite line 1295. |
| Ruling: choirs "a thinner answer" | choirs-tradition | yes | Same fix as F2. |
| Dates to restore | (none listed in round 1) | n/a | See "Dates" below. |

## Findings

### 1. syr.story.choirs-tradition, `absent_detail`, `modern_contrast`, `use_note.means`. NON-BLOCKING.
Words:
- absent_detail: "the claim that Ephrem himself founded and led choirs of women, which only Jacob of Serug's still later memory makes."
- modern_contrast: "Only a still later memory, Jacob of Serug's homily, says he founded the women's choirs."
- use_note.means: "and only a still later one says he led the women's choirs."

Source read: records/syr/source/syr.source.ephrem-vita-tradition.md. Its `author` is "Jacob of Serug (c. 451-521) and the anonymous Syriac Vita Ephraemi tradition (6th century)". Its `work` is "Jacob of Serug's metrical homily (memra) on Ephrem, and the Syriac Vita Ephraemi - the sixth-century reception layer (the choir-founding tradition; the Basil-meeting legend)". So the world's own source record puts the choir-founding tradition in a dossier of two later works, not in Jacob alone. Before the pass the record said "only the later memory says", which named no single teller. The new "only Jacob" is a narrower limit than the source record gives. No vendored text contradicts it, and the spoken fields (`text`, `telling`) do not say "only", so nothing spoken is wrong. It is an unsupported specific in three unspoken guide fields.
Fix:
- absent_detail: "... which only later memory makes, as in Jacob of Serug's homily."
- modern_contrast: "Only still later memory, such as Jacob of Serug's homily, says he founded the women's choirs."
- use_note.means: "... and only still later memory says he led the women's choirs."

## Judgment asked in the task: the Jacob of Serug lines against syr.source.ephrem-vita-tradition

The source record licenses the material "only for told-as-later-memory story records, never as in-window fact". Every spoken sentence that voices Jacob stays inside that:
- text: "A later teller, Jacob of Serug, does say it. He spoke a century and more after Ephrem died. That is later memory, not fact from our own time."
- telling: "Jacob of Serug does say it. He told it in a verse homily around the year 500, more than a century after Ephrem died. That is later memory, not fact from our own time."

Each names the teller, places him after Ephrem, and ends by marking the claim as later memory and not fact. No spoken sentence states the choir claim in the narrator's own voice. "verse homily" matches the source record's "metrical homily (memra)". `tellable_as` ("told as later memory and not as fact from our own time") agrees. The `not_for` lines still bar the in-window use.

What I could not check: the content of the claim. The source record's own words give only "the choir-founding tradition" and (body) "it knows the indigenous choirs". The spoken "it" covers "gathered the daughters of the covenant into choirs, or that he founded and led them". "daughters of the covenant" and "led" are not in the source record's words; they come back from the pre-pass record (aeb86dcd text: "Ephrem gathered the daughters of the covenant"; "Whether Ephrem himself founded and led their choirs, only the later memory says"). The memra is not vendored, so no passage can be opened for them. This belongs with the project lead's open question below, not as a finding.

## Dates

Round 1 listed no dates to restore. The fixer put back two spans from the base; both stand as at `aeb86dcd`:
- text: base "A century and more after Ephrem died"; now "He spoke a century and more after Ephrem died."
- telling: base "Jacob of Serug told it in a verse homily around the year 500, more than a century after Ephrem died."; now "He told it in a verse homily around the year 500, more than a century after Ephrem died."

They agree with each other and with the tier justification ("c. 500 - roughly 125 years after Ephrem's death"). No vendored ancient text contradicts them. Not restored: the base use_note.means wording "in a homily about the year 500". It was not listed, and the notes give a readability reason; recorded here only so the lead sees it. Not a finding.

## Other changed sentences checked

- choirs-tradition, text: "The tellers say the same music now gave the hearers both delight and healing." Theodoret IV.26, npnf203 lines 15062-15064, as above. Only Theodoret says it; the plural "tellers" follows the record's composite framing and the round 1 wording. Fair synthesis.
- choirs-tradition, text and telling limit "These tellers do not say ..." still true: Sozomen III.16 (npnf202 lines 32083-32103) gives choirs only to Harmonius; Theodoret IV.26 (npnf203 lines 15050-15066) names no choirs or women.
- jacob-deliverance, `tellable_as`: "the city's remembered rescue: Jacob's prayer on the wall, as the church told it". Same claim as before; agrees with text "The city sang of its rescue afterward."
- qyama-morning, `tellable_as`: "a typical morning as it might have gone, pieced together and not a day we remember". Same claim; agrees with text "No single morning like this was written down."
- qyama-morning, narrative_tier_justification: "the Epiphany hymn cycle, Hymns I-II, whose authorship is disputed". Agrees with the new locus and with syr.source.ephrem-epiphany-hymns `attribution_status` as round 1 quoted it.
- ephrem-famine-death: only the locus changed; checked above.
- abgar-addai-legend: no change this round (not in `git diff --name-only db7a083a e6f81dc3 -- records/syr`). Round 1 passed it.

## Story lengths

None of the five records has a `telling_short` or `telling_medium` field, so the 103 and 184 word caps do not apply. For the record: choirs-tradition `telling` is 146 words (no cap on `telling` in engine/m1/gates.py, which caps only telling_short, telling_medium and telling_long).

## Whole-record read and front matter

All four changed records read whole at HEAD. Each is self-consistent after the fixes. `sources` entries each have exactly `source_id`, `locus`, `license`; no duplicates. No "modern", modern scholar's name or post-window year in `text`, `telling` or `tellable_as`, apart from the restored "around the year 500" (see below). Jacob of Serug is an ancient writer, not a modern scholar. Confidence marks unchanged; `use_note.status` provisional; body empty after the closing `---`.

## For the project lead (not findings)

1. syr.story.choirs-tradition now voices an unvendored, in-copyright source (Jacob of Serug's memra) as later memory, as syr.source.ephrem-vita-tradition licenses. Whether that may be done at all is your question from round 1. If yes, the details "daughters of the covenant" and "led" rest on the pre-pass record and on Amar's edition, which cannot be opened here.
2. The restored "around the year 500" in the choirs `telling` is a year after the 200-410 window in an emic spoken field. The brief treats restored dates as yours to rule on.
3. Round 1 items 2 to 4 (choirs tier and id; the disputed Epiphany cycle for the qyama calendar detail; a source record for the vendored Benedictus Hymns against Heresies) remain open.

## What was searched

- Brief; round 1 review part 7; task assign list.
- `git diff db7a083a e6f81dc3` and `git diff --name-only db7a083a e6f81dc3 -- records/syr` for the five records; `git show aeb86dcd:` for choirs-tradition and jacob-deliverance.
- All five records read whole at HEAD. Notes files in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/syr/, "Round 1 review fixes" sections, for all five.
- records/syr/source/syr.source.ephrem-vita-tradition.md read whole.
- npnf213: lines 20026-20034, 20043, 20120-20162 (Epiphany Hymns I-II); line 16765; grep "plague" over 13699-17504; Gwynn introduction lines 11228-11262 (editor's nuns' choir account, unattributed, not voiced).
- npnf203: lines 15055-15067 (Theodoret IV.26).
- palladius_paradise-v1-syriac_budge1907.txt lines 1293-1295.
- engine/m1/gates.py lines 240-345 (story telling length limits); engine/m1/spoken_fields.py story spoken-field list.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 65028ceb); each record's notes file has a section "Round 2 recheck fixes". Parts 1 and 12 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `syr_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
