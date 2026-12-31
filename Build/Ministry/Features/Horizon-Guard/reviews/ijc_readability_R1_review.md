# ijc: readability pass (regate), review round 1

- World: ijc
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the 22 fields listed for ijc in the readability pass, `git diff HEAD -- records/ijc`, and the "Readability pass (regate)" log in `Build/Ministry/Features/Horizon-Guard/sweep/ijc.md`.
- Verdict: **REVISE** (two blocking findings; three optional notes)

## Checks run

1. `python -m engine.m10.cli regate ijc --base origin/main` prints `regate ijc: PASS`. Its one note (`ijc.voice.craft` flavor_notes[three-strands]) is a field unchanged from the base.
2. `scan.py ijc` prints total 0.
3. Each of the 22 fields was read against its HEAD text.

## Judgment by field

| record id | field | judgment |
|---|---|---|
| ijc.contested.damasine-decretals | claim | Kept. "authentic" becomes "real". "Decretals" is named first, so "rulings of this kind" keeps the term. |
| ijc.contested.office-holder-scope | claim | Kept. |
| ijc.contested.primacy-reception | claim | Kept. |
| ijc.dw.marriage-ranked | positions[0], [2] | Kept. "licit" becomes "lawful", and "conceding" becomes "must grant". |
| ijc.dw.record-under-question | positions[1] | Kept. All four named gaps stay. |
| ijc.dw.women-authority-cost | positions[0], [2] | Kept. Fines, prison, the palace turned against Ambrose, and the split between Ambrose's letter and Augustine stay. "Authority attested, voice not" stays. |
| ijc.force.chalcedon-failed-consensus | description | Kept. Egypt at the council itself, and "we cannot say", stay. |
| ijc.force.imperial-policy-oscillation | description | Kept. Dates, councils and the confirm/exile/restore cycle stay. |
| ijc.force.leo-rejects-canon-28 | description | Kept. "over the legates' objection" becomes "object, and are overruled". Same fact. |
| ijc.force.transmission-archival | description | Kept. See note 3. |
| ijc.force.western-fragmentation | description | **Blocking**, see finding 2. |
| ijc.gravity.church-state-alliance | description | Kept. See note 4. |
| ijc.gravity.orthodoxy-enforcement | description | **Blocking**, see finding 1. |
| ijc.gravity.sacramental-institutional-tension | description | Kept. "sanctity" becomes "holiness". Damasus managing, not resolving, and "an account that resolves it gets us wrong" stay. |
| ijc.voice.craft | flavor_notes[homoian-recentering].note | Kept. |
| ijc.voice.craft | flavor_notes[office-holder-scope].note | Kept. See note 5. |
| ijc.core.imperial-juridical | horizon | Kept. Every date and actor stays. |
| ijc.core.imperial-juridical | formation_logic | Kept. The three strands, Canon 3's quoted words, Canon 28's "the royal city", and "within the Church, not over it" stay. See note 5. |
| ijc.core.imperial-juridical | thinness | Kept. The four silences stay. |
| ijc.core.imperial-juridical | cautions | Kept. All seven cautions keep their force. |

## Finding 1 (blocking): `ijc.gravity.orthodoxy-enforcement` description

HEAD: "The reversal is evidence for it, not against it". The pass: "The reversal is proof of the mechanism". "Proof" raises the claim's confidence. The record argues from a pattern. It does not prove anything. That is a fidelity fault.

Replace `The reversal is proof of the mechanism, not a case against it.` with:

> The reversal is evidence for the mechanism, not against it.

Whole field after the change: FK 7.0, FRE 60.1. That passes.

## Finding 2 (blocking): `ijc.force.western-fragmentation` description

HEAD: "a direct, visible sign that the political order the alliance was built alongside is not permanent." The pass: "a clear sign that the political order beside the alliance will not last."

- "Will not last" is a forecast. It brings in the West's later fall (after 476), which lies past this world's close at 452. "Is not permanent" says only what the sack showed at the time. That is a horizon fault.
- "the political order beside the alliance" also loses that the alliance was *built* alongside it.

Replace `the political order beside the alliance will not last.` with:

> the political order the alliance was built beside is not permanent.

Whole field after the change: FK 7.8, FRE 60.7. That passes.

## Optional notes

3. `ijc.force.transmission-archival`: "These were Rome's growing chancery..." follows a sentence that ends on "bishops' letters", so "These" first reads as the letters. "Those institutions were Rome's growing chancery..." would be clearer.
4. `ijc.gravity.church-state-alliance`: "durable enough to be worth claiming rank in" became "strong enough". "Durable" was about lasting, and that is the point of the next sentence. "Lasting enough" keeps it.
5. `ijc.voice.craft` office-holder-scope: "an unlettered believer's own experience" became "a believer who could not read". The question was about that believer's own experience. `ijc.core.imperial-juridical` formation_logic: "across all its years" became "through all our years". This puts "our" into a field otherwise written in the third person ("this world"). Neither is blocking.
