# Curation cards: what they may and may not be used for

This note is for anyone building lpc records with help from the curation cards. The ruling is Decision-Log entry 87, of 2026-12-15. The code is `Sandbox/answering-library/curation_cards/`.

## What a card is

A card is a short, project-written note on one passage of a primary source. It holds where the passage sits, who speaks, a few claims about what it says, what it is doing, the misreadings it invites, and the everyday questions a visitor might ask that it bears on. Cards exist for 222 passages that Benson's and Duchesne's chapters on Cyprian cite for salvation, plus the passages next to them.

A card is a finding aid. It is not a reading of the passage.

## What cards may be used for

- **Finding a passage.** Search the card index with a visitor's words ("Can I lose my salvation?") to find primary passages a record might rest on. On the round-2 gate, cards lifted visitor-word search from 0% to 29% in the top 20, and to 48% with the card column weighted 3:1.
- **Pointing at the context.** A card's "read with" line names the neighboring passages to read alongside it.
- **Seeing which scholar points to a passage.** The perspective line names the scholar, date and page. The scholarship is dated, a signpost only, and never quoted.

## What cards may not be used for

- **Not as source.** Never quote a card, and never copy a card's words into a record's `use_note`, `not_for`, `claim_guards`, modern rendering or any other field. Read the passage and write the record from the passage.
- **Not for a voice.** No card line may reach a Representative, a Facilitator, a voice prompt or the reading context.
- **Not for a visitor.** No card line may reach the site or any participant-facing text.
- **Not as a check on a record.** A card's guards are not a record's guards. Where a card and a curated record disagree, the record wins.
- **Not outside lpc.** Cards are approved for lpc only. Other worlds wait on a separate decision.

The second and third rules are held by `tools/check_card_containment.py`, which runs in CI on every push and pull request. It fails if served code names the card code, if a record, world document or fixture holds a 14-word run of a card's text, or if a package lists a card file.

## Why cards are not trusted as readings

Two gate rounds, each checked by an independent Opus reader against the passage, failed the accuracy bar: at least 95% of cards free of serious errors, with tier 1 under 2%.

| | Round 1 | Round 2 |
|---|---|---|
| Cards free of tier 1–2 errors | 70% | 35% |
| Cards with a tier-1 error | 22% | 30% |

Round 1 cards added small characterizations the passage does not give:
- "a fellow bishop", where the text says only "brother";
- "a friend", where Donatus is only "you";
- "breaks off mid-word", over an OCR question mark;
- "an imagined opponent", where Cyprian names real colleagues.

Round 2 cards carried anchors copied from the passage, and a reader checked every item, yet new errors appeared:
- **False absences.** "It does not say X", where the very next passage says X.
- **Wrong speakers.** Cyprian alone named for a letter he sent with many fellow bishops; "Alius" ("another") read as part of a name.
- **A clause read backward.**
- **Broad visitor questions** that invite the generalizations the curated records guard against ("Is there salvation outside the church?" on a passage about heretic martyrs).

So read every passage yourself. A card tells you where to look, never what you will find.
