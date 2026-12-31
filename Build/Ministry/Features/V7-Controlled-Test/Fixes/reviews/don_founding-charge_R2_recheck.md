# don founding charge: Round 2 targeted recheck

Reviewer: Opus, Date: 2026-12-16

Scope: only what changed since Round 1 (`don_founding-charge_R1_review.md`), checked against its one finding. The finding was that "beside him" pointed at the accused consecrator, not the new bishop, in three texts, and that two participant-facing sentences ran long. Checked with `git diff HEAD -- records/don records/worlds/don.yaml Build/worlds/don`. Records were not edited.

## Per-text verdicts

**`records/don/voice_craft/don.craft.fidelis-voice.md`, `identity`: PASS.** The text is now R1's replacement, word for word. "That year, a new bishop of Carthage was made by a man accused of surrendering the scriptures under persecution." (19 words.) "Because of it, a rival was consecrated beside the new bishop." (11 words.) "Beside" now names the new bishop outright. There is no pronoun left to misread. The rest of the identity is unchanged.

**`records/worlds/don.yaml`, `doorway_description`: PASS.** The parsed YAML reads "In 311 or 312, a new bishop of Carthage was consecrated by a man accused of surrendering the scriptures under persecution." (21 words.) It is followed by "Because of it, a rival was consecrated beside the new bishop, not in his place." (15 words.) This matches R1's text. The old 35-word sentence is gone. "His" in "not in his place" can only mean the new bishop. The following sentence ("From that day the same see held two bishops at once...") is unchanged.

**`Build/worlds/don/don_Representative_Permanent_Prompt_Fidelis.txt`, line 17: PASS.** The clause now reads "a rival was consecrated beside that new bishop because of it — beside him, not in his place". This is R1's text. "Him" now comes straight after "that new bishop" and refers to him. The fact clause is identical to the Capsule Core's. The whole sentence still runs long, at about 55 words. That length is not new: R1 left this sentence's structure in place and prescribed this exact wording. This is a model-facing prompt, not participant-facing text, so it is not a finding.

## Other checks

- **Capsule Core line 81.** It reads "from the year a new bishop of Carthage was made by a man accused of surrendering the scriptures under persecution, and a rival was consecrated because of it". All three texts state the same fact: a new bishop was made or consecrated by an accused man, and a rival was consecrated because of it. The identity and the Permanent Prompt use the Capsule's exact words. The doorway's "consecrated" is the same fact, as R1 accepted.
- **Sentence length.** Every changed participant-facing sentence is 21 words or fewer (19, 11, 21, 15).
- **Engine.** `PYTHONPATH=. python3 -m engine.m10.cli records don` gave `records don: PASS` (exit 0).
- **Package.** The don package repinned at 2026-12-16T23-35-18Z (since rebuilt on later merges) carried the new wording ("beside the new bishop") in its record, `compiled/prompt.txt` and `compiled/repository.json`. None of these files contains the old wording ("beside him for it").
- **New problems.** None found.

Verdict: PASS
