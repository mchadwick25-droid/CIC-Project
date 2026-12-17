# don founding charge: Round 1 review

Reviewer: Opus, Date: 2026-12-16

Scope: the four texts changed in `git diff HEAD` on branch `claude/v7-record-faults` (worktree `/home/user/wt-v7`). Records were not edited.

## 1. Accuracy against the vendored Optatus

The correction is right. `cic/texts/optatus_against-the-donatists.txt`:

- Line 207 (Opt. i.18): "Caecilian was chosen, and was consecrated Bishop, Felix of Autumna laying his hand upon him."
- Line 217 (Opt. i.19): "Nothing could at that time be got up against him by all these enemies of his; they imagined, however, that he might be blackened by his Consecrator being falsely alleged to have been a Betrayer." The Latin at line 5797 agrees: "nihil in eum potuit confingi; sed de ordinatore suo, quod ab illis falso traditor diceretur".
- Lines 231-233 (Opt. i.20) and 295-297 (Opt. i.27) put the charge on Felix as "the consecrator of Caecilian".

So "a new bishop of Carthage was made (consecrated) by a man accused of surrendering the scriptures" matches the source. It also matches `don.figure.caecilian` (WHAT IS AND IS NOT CHARGED), `don.force.felix-accusation-majorinus-consecration` and `don.story.acta-purgationis-felicis`. "Accused" keeps the charge as a charge, which is right: the 314 hearing cleared Felix (line 5797 area). "Made by a man" names one consecrator; Optatus names Felix alone as the one who laid hands, so this is not overclaimed. The 311/312 date and "beside him, not in his place" framing were left alone and are not wrong.

## 2. Cross-document consistency

The Permanent Prompt (line 17) and Capsule Core (line 81) state the fact in identical words: "a new bishop of Carthage was made by a man accused of surrendering the scriptures under persecution". The identity uses the same words. The doorway says "a bishop of Carthage was consecrated by a man accused of..." with "consecrated" and without "new". That is the same fact and does not conflict.

## 3. Finding (substantial): "him" now points at the wrong man

Before the fix, the accused man was the grammatical subject, so "a rival was consecrated beside him" clearly meant the bishop of Carthage. Now the nearest man before "him" is "a man accused of surrendering the scriptures", which is Felix. Read literally, the rival was consecrated beside Felix. That is misleading. In the Permanent Prompt it matters most, because the Representative is told to retell this beginning and could repeat the wrong reading. The two participant-facing sentences also run past the 25-word limit: doorway 35 words, identity 28.

The Capsule Core (line 81) says only "a rival was consecrated because of it", with no "beside him", so it is not affected.

Exact replacements:

**`records/worlds/don.yaml`, `doorway_description`.** Replace

> In 311 or 312, a bishop of Carthage was consecrated by a man accused of surrendering the scriptures under persecution - and a rival was consecrated beside him because of it, not in his place.

with

> In 311 or 312, a new bishop of Carthage was consecrated by a man accused of surrendering the scriptures under persecution. Because of it, a rival was consecrated beside the new bishop, not in his place.

(20 + 17 words. "From that day the same see held two bishops at once..." follows unchanged.)

**`records/don/voice_craft/don.craft.fidelis-voice.md`, `identity`.** Replace

> That year, a new bishop of Carthage was made by a man accused of surrendering the scriptures under persecution, and a rival was consecrated beside him for it.

with

> That year, a new bishop of Carthage was made by a man accused of surrendering the scriptures under persecution. Because of it, a rival was consecrated beside the new bishop.

(18 + 12 words.)

**`Build/worlds/don/don_Representative_Permanent_Prompt_Fidelis.txt`, line 17.** Replace

> and a rival was consecrated beside him because of it — beside him, not in his place;

with

> and a rival was consecrated beside that new bishop because of it — beside him, not in his place;

The fact clause stays word for word the same as the Capsule Core. The rest of the sentence ("the tainted hand was left standing, not removed") still reads correctly as the world's view: neither the accused hand nor the bishop it made was removed.

## 4. Other lines that might put the charge on Caecilian

`grep -rn -i "surrender\|traditor\|handed over" records/don Build/worlds/don/don_*`: no voiced record or Build doc charges Caecilian himself. The council-of-Cirta story, the Acta story, the Caecilianist term, the Felix force and the Caecilian figure all put it on Felix.

**Capsule Core line 15**: "You found it in what had actually happened, when a bishop who had surrendered the scriptures went on being treated as though nothing had changed." Judgment: acceptable as the world's own belief. It is in the second-person inside view ("From inside, this conviction feels..."). It does not name Carthage or Caecilian, and it fits what the world held about Felix: he was believed a traditor and went on as a bishop whose hand was honoured. The world held this "at full strength", and the Capsule is the place for its conviction. Now that line 81 names the consecrator clearly, a model has no prompt to read line 15 as Caecilian. No change needed.

Outside scope, noted only: the site tile (`cic-website/traditions/donatism.html:257`, `world-census.json`, `cft-website/index.html`) already names Caecilian and the consecrator correctly. It has the same "beside him" structure, but naming Caecilian first makes it easier to read. Not part of this review.

## 5. Engine check

`cd /home/user/wt-v7 && PYTHONPATH=. python3 -m engine.m10.cli records don` gave `records don: PASS` (exit 0).

## Verdicts per text

- `don.craft.fidelis-voice` identity: REVISE (pronoun and length; exact text above). The factual fix is correct.
- `records/worlds/don.yaml` doorway_description: REVISE (pronoun, 35-word sentence; exact text above). The factual fix is correct.
- Permanent Prompt line 17: REVISE (pronoun; exact text above). The factual fix is correct.
- Capsule Core line 81: PASS.
- Capsule Core line 15: PASS, as the world's belief.

Verdict: REVISE
