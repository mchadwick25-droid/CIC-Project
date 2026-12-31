# Horizon guard review: witt, round 3 (targeted recheck, at the review cap)

- World: witt (Lutheran Wittenberg and its congregations, 1517-1580)
- Round: 3
- Reviewer: Opus
- Date: 2026-12-14
- Verdict: **PASS** (0 blocking, 0 minor; one item for the coordinator)

Checks run: `scan.py witt` prints `witt 0`. `gates_world.py witt` against `baseline/witt.txt`: readability 98 to 91, cells-required 50 to 46, horizon 19 to 0. With scores masked, no finding key is new against the baseline, and no gate is above it. None of the fields touched in round 3 appears in the readability gate. Round 3 touched no `quote.text`, `story.text`, `modern_rendering` or `living_traditions`, added no notes and deleted no record.

## The R2 findings

| R2 # | record id.field | status |
|---|---|---|
| 1 | `witt.force.transmission-within-the-worlds-life.description` | Applied word for word. |
| 2 | `witt.limit.record-thinnest.statement` | Applied word for word. |
| 3 | `witt.demo.record-thinnest.exchange` | Applied word for word. |
| 4 | `witt.core.witt.thinness`; `.thin_topics[Marburg].note` | Applied word for word in both. |
| 5 | `witt.core.witt.thinness` (visitation) | Applied word for word. The drafter split the old run-on into "The Saxon visitation itself was made and written down." It is true to the record: the visitation began in 1527 and its reports were made (see `witt.limit.record-thinnest`). Nothing new is claimed. |
| 6 | `witt.voice.craft.guard` (Marburg) | Applied word for word. |
| 7 | `witt.voice.craft.guard` (pastor) | Applied word for word. |
| 8 | `witt.voice.craft.flavor_notes` (honest-limits) | Applied word for word. |
| 9 | `witt.limit.no-outsider-witness.statement`; `.use_note.means` | Applied word for word in both. |
| 10 | `witt.demo.the-way-in.exchange`; `witt.demo.women-own-words.exchange` | Applied word for word in both. |
| 11 | `witt.dw.a-confession-answered-not-a-vote.use_note.not_for` | Applied word for word. |

## The coordinator's two items

**Item 1, `witt.dw.one-holy-church-forever.tensions` (not voiced).** Now "has not come down to you". Sound. The rest of the line is unchanged and true to what we hold.

**Item 2, "No woman's own word is among what we hold" in four places** (`witt.limit.record-thinnest.statement`, `witt.demo.record-thinnest.exchange`, `witt.core.witt.thinness`, `witt.voice.craft.guard`). Sound. The new wording limits the claim to the texts held. It no longer says that no woman of ours ever wrote, which Elisabeth Cruciger's hymn would make false. Each place keeps the one question at the founder's table, so nothing is strengthened.

Spot-check of `cic/texts` for her hymn "Herr Christ, der einig Gotts Sohn": it is not held.
- `luther_hymns_bacon-allen.txt`, the world's vendored hymn-book text, holds Luther's own hymns only. It has no "Herr Christ, der einig" and no Cruciger in any spelling.
- Across all of `cic/texts` (plain, long-s and byte-level searches), the incipit appears only as a tune line ("Mel. Herr Christ, der einig GOttes ...") in `freylinghausen_geistreiches-gesangbuch-deu_halle1730.txt`. That is a Halle hymn-book of 1730, outside the window and not a witt source, and it gives the tune name, not her text.
- Hits on "Cruciger" elsewhere (for example `luther_works-v6-selected_various1932.txt` line 17341, the de Wette letters) name Caspar Cruciger, not Elisabeth, or have nothing to do with this world.

So "is among what we hold" is accurate, and no replacement text is needed.

Nothing in round 3 introduced anything wrong, unsupported, misleading or breaching.

## For the coordinator (outside this round's fields)

1. `witt.core.witt.cautions`: "We have no woman''s word of our own, and that makes it tempting to borrow hers." This is the same "nothing of ours" frame that item 2 fixed in four places. Cautions are read word for word by the voice. Elisabeth Cruciger's hymn makes "no woman's word of our own" untrue in the world's own mouth. Replacement text (YAML single-quoted, so the apostrophes stay doubled): "We hold no woman''s own word, and that makes it tempting to borrow hers."

## Sampled beyond the recheck

I grepped every voiced field of `records/witt` for "come down", "survive", "reached us/you", "own word", "woman among us" and "of our own". The only remaining instance of the pattern is the caution above. The "survives" lines still left fall outside the sweep's reach. They sit in `story.text`, which the sweep may not edit, in story `modern_contrast` and figure/story `use_note` fields, or in `witt.force.transmission-at-the-windows-edge`, which is `voice: analytic`. All of them were there before round 2, and none is in this round's fields.
