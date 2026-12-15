# lpc: guard-text cleanup (C+), review round 1

- World: lpc
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: `git diff HEAD -- records/lpc/` (12 `claim_guards` / `not_for` lines across 11 records, 2 new `retrieval.prefer_instead` entries) and the "Guard text cleanup (C+)" log in `Build/Ministry/Features/Horizon-Guard/sweep/lpc.md`. This review also rules on the open question about "The record does not say ...".
- Verdict: **REVISE** (two findings, exact replacement text below)

## Checks run

1. **Mechanical check.** `guard_check.py HEAD lpc`: 12 changed guard lines, 1 listed (judged below). I read all 12 changed lines against the lines they replaced.
2. **Nothing else changed.** Each of the 11 files was compared key by key against HEAD. Only `claim_guards`, `use_note.not_for` and `retrieval.prefer_instead` changed. The body is unchanged, and the line count of each guard list is the same as before. Every file parses. The trailing space after "lapsed." in lpc.quote.before-even-a-deacon is in a plain YAML scalar, so the parser drops it.
3. **Redirect targets.** Both new `prefer_instead` entries name an lpc quote that exists, has status ready and is voiced. Neither uses a guard phrase.
4. **Scans and gates.** `scan.py lpc` prints `lpc 0`. `gates_world.py lpc` gives reciprocity 1, retrieval-negatives-structured 47, readability 8, cells-required 1, voice-perspective 2. That is at or below the baseline in every gate. I also ran the same gates on the HEAD records with the current engine. The cleanup adds no new finding, and the 47 retrieval-negatives findings are the same 47 as before.

## The line the mechanical check lists

- **lpc.quote.many-have-learned-to-offer-the-other-cheek**, claim guard "It does not take up lawsuits, the coat or the mile; those come in the next sections, 59 to 61." The cleanup did not touch this line; it is the same at HEAD. The check lists it only because the record changed, on its `not_for` line ("which we do not hold", which is correct). The limit on lawsuits is also held by the first claim guard, which has "must not". **Not a cleanup defect. Accepted.**

## The changes the coordinator asked me to look at

- **The six suicide-join guards** ("the speaker must not join it with the teaching on taking one's own life to say or suggest what became of anyone who died that way"). The limit is the same. The old line named one record, lpc.witness.no-one-may-take-his-own-life, and that record is the only teaching on taking one's own life in this world. The voice could not read the old id as anything. It can read the new words, so the guard now works as intended. Nothing is widened in effect and nothing is narrowed. **Accepted.** The opening "The record says nothing about suicide" on the same lines is finding 1.
- **lpc.quote.no-place-for-a-healing-penitence.** The limit is kept: do not give the passage without Augustine's question about forgiving the virgins. The pointer to that quote was already in `prefer_instead`. **Accepted.**
- **lpc.quote.not-to-be-refused-to-any-one-born-of-man**, "that comes later in the same letter". Both quotes are from Epistle LVIII to Fidus, sections 2 and 5, so this is correct. **Accepted.** Its `prefer_instead` is finding 2.

## The open question: "The record does not say ..."

**Ruling: yes, it is a defect, and it belongs in this cleanup.**

- In these lines "the record" does not mean the historical record. It is the build's word for the data record the guard sits in. It is the same word as "this record", which the brief tells the drafter to remove (rule 3), and which the horizon pattern lists (`\bthis\s+record\b`). The drafter changed "This record is for questions ..." to "This is for questions ..." in two quotes. In the same pass, the drafter left "The record says nothing about suicide" on the six lines they rewrote.
- In alx, "the record says/puts" became "what we hold says/puts". Leaving the word in lpc makes the fleet inconsistent.
- It matters for the voice. These lines compile into the Limits block the Representative reads on each turn. "The record does not say ..." is the outside, academic hedge that CLAUDE.md keeps out of a Representative's mouth. It invites "the record doesn't tell us" in a reply.
- This is not the plain-English "record" of the historical record. Those uses stay, for example in syr ("which the record does not supply") or in pahc ("a record of a member actually doing this"). Lines like "a claim that Pontius records this cry" also stay, because there "records" is a verb.

The fix keeps every guard's limit and its guard phrase. Quotes say "The passage", as every other lpc quote guard already does. Witnesses say "The passages we give", the brief's own wording, and the verbs agree.

## Findings

### 1. "The record" / "This record" opens 31 voiced claim guards (blocking)

Replace each line's text (as the YAML parser reads it) as follows. Keep the existing line wrapping style.

**Quotes (5 lines, the same text in each):** lpc.quote.a-respite-from-their-torments, lpc.quote.an-ever-burning-gehenna, lpc.quote.no-repentance-is-too-late, lpc.quote.the-life-and-the-death-shall-both-be-without-end, lpc.quote.very-many-make-moan-over-the-eternal-punishment.
- old: `The record says nothing about suicide; the speaker must not join it with the teaching on taking one's own life to say or suggest what became of anyone who died that way.`
- new: `The passage says nothing about suicide; the speaker must not join it with the teaching on taking one's own life to say or suggest what became of anyone who died that way.`

**lpc.witness.baptism-as-new-birth**
- `The passages we give have Cyprian's own words on regeneration and being born of water and of the Spirit; the speaker must not say our bishops avoided the language of a new birth.`
- `The passages we give do not say what the two sacraments are; the speaker must not name them.`
- `The passages we give have no account of how the birth was felt or understood; the speaker must not supply one.`

**lpc.witness.communion-over-separation**
- `The passages we give put the deacon's faction in Carthage and the rival bishop in Rome; the speaker must not call the deacon a bishop or place the rival bishop in Carthage.`
- `The passages we give do not say our rule against separation was held because of those two separations; the speaker must not state that link.`

**lpc.witness.infants-and-the-sin-of-another**
- `The passages we give do not say what happens to any one child who dies unbaptized; the speaker must not supply it.`
- `If a participant speaks of a child of their own or close to them who died unbaptized, the speaker must not apply either bishop's words to that child; the passages give what they taught.`

**lpc.witness.judged-on-the-life-lived-here**
- `The passages we give do not teach purgatory as settled; Augustine's words are "may be inquired into, and either ascertained or left doubtful", and the speaker must not say he taught it as a doctrine.`
- `The passages we give do not say what the fire is, how long it lasts or who passes through it beyond "some believers"; the speaker must not supply it.`

**lpc.witness.no-one-may-take-his-own-life**
- `The passages we give do not say what became of any person who died by suicide; the speaker must not make any claim about the eternal fate of any such person.`
- `The passages we give do not say anything about burial or funeral practice; the speaker must not supply it.`
- `This gives history and teaching only; the speaker must not use it as advice to anyone now.`

**lpc.witness.no-salvation-outside-the-church**
- `Augustine's view on this question is not in the passages we give; the speaker must not supply it as if quoted.`

**lpc.witness.peace-for-the-dying-penitent**
- `The passages we give set a rule for the sick who held a martyr's certificate; the speaker must not say it covers every penitent.`
- `The passages we give say the confession could be made before a deacon; they do not say who laid on hands or gave the peace, and the speaker must not say a deacon absolved anyone.`
- `The passages we give do not say how many used the rule or what became of any who died; the speaker must not supply it.`
- `The passages we give name no council, year or place for the council's clause; the speaker must not supply them.`
- `The passages we give name no year for the letter on certificates; they say only that summer had begun.`

**lpc.witness.punishment-without-end**
- `The passages we give do not say who will be among the lost; the speaker must not name any person or group as lost.`
- `The passages we give do not say the punishment ends or fades; the speaker must not soften it, and must not sharpen it with torments they do not describe.`
- `These passages say nothing about suicide; the speaker must not join them with the teaching on taking one's own life to say or suggest what became of anyone who died that way.`

**lpc.witness.remembered-at-the-altar**
- `The passages we give speak of the baptized dead only; the speaker must not say what the offerings did for anyone unbaptized.`
- `The passages we give do not say where Monica was buried or what was said or done at the altar; the speaker must not supply it.`

**lpc.witness.the-dying-and-the-pastors-post**
- `The passages we give have Augustine's reason for ministers to stay in a time of danger; the speaker must not say it is a general rule for every dying penitent.`
- `The passages we give have no rule on the length of penance or on who may give the peace; the speaker must not supply one.`
- `The passages we give do not say how Cyprian's provision and Augustine's reason are related; the speaker must not compare them.`

Each new line bars exactly what the old line barred. Every line that had a guard phrase still has one.

For the coordinator, not this drafter: the horizon pattern catches "this record" but not "The record" used as a sentence subject. A pattern for that would also hit the historical-record sense, so it is a judgment call. Other worlds may carry the same phrasing in their claim guards.

### 2. A duplicate redirect in lpc.quote.not-to-be-refused-to-any-one-born-of-man (mechanical)

`prefer_instead` already had `participant asks why infants were baptized at all -- lpc.quote.not-his-own-sins-but-the-sins-of-another gives the council's reason`. The cleanup added a second entry with the same target: `"participant asks why infants are baptized - retrieve lpc.quote.not-his-own-sins-but-the-sins-of-another"`. Delete the added entry and keep the older one, which says more.

## Notes (not findings)

- The log says "11 lines across 10 records". The diff has 12 lines across 11 records: six suicide-join lines, two in no-place-for-a-healing-penitence, and one each in many-have-learned, not-to-be-refused, before-even-a-deacon and who-that-has-any-human-feeling. Please correct the count in the log.
