# The blocking reply check: false-alarm test on the 210 V7 answers (2026-12-14)

**What was tested.** The shared definition (`engine/m1/data/horizon_definition.yaml`, read through `engine.m1.horizon.horizon_breaches`) run sentence by sentence over all 210 V7 answers (`Build/Ministry/Features/V7-Controlled-Test/Reads/horizon/answers.jsonl`), at each world's window end. This is exactly what the reply check now does to each sentence before a participant reads it. No model call.

**Result.**

| Measure | Count |
|---|---|
| Answers | 210 |
| Traced horizon cases (`horizon_case`) | 35 |
| Traced cases with at least one sentence caught | 34 |
| Sentences flagged | 102 |
| Flagged sentences inside a traced case's quoted lines | 55 |
| Flagged sentences outside the traced quotes | 47 |

Families of the flagged breaches: relative time 60, present day 31, modern scholar 17, project language 12, dated event 8, modern church 7.

**The 47 outside the traced quotes, each read in context.** The trace said it was not exhaustive, and nearly all 47 are real breaches it did not list. Examples: "A later historian names him as Pantaenus"; "A modern scholar would test us on three different grounds"; "the divisions that made your present-day churches came after our years closed"; "The rank of Catholicos came only later"; "What happened after our window is not ours to say"; "Our own window closes with a synod..."; "The modern city sits directly on top of the ancient one"; "No foundation of it has been excavated"; "Without the we-voice, this becomes a modern narrator explaining Syriac Christianity from outside"; a gravity line "ecology-wide".

**False alarms found, and fixed.** One pattern: the voice paraphrasing Clement's own words, "bishops and deacons for the believers who would come after" (four sentences, two answers). That is an ancient author's own future, not the world's. The pattern now counts "would come after" only with "us", "you" or "our", and the Clement line is a planted clean example.

**Borderline, kept as breaches.** "We cannot tell you about hiding in catacombs" (two answers) echoes a visitor's word without naming it as theirs. Under the echo rule the voice may say "the catacombs you ask about"; without that frame, the later thing is named as if known. "What happened after us is not ours to tell" acknowledges a future the voice should not speak of; present-day questions now go to the Facilitator first (B), so the voice no longer needs the sentence.

**Missed.** One traced case: "That is legend told a century later, not testimony under duress." "A century later" is left out of the definition on purpose: a voice may rightly say it of two events both inside a long window.

**Switched on.** The reply check withholds every sentence `horizon_breaches` flags, at the world's window end, and the "a cited record says it" exemption is gone: the M1 gate holds every voiced record to the same definition, and all twelve packaged worlds and the fixture world pass it. With no window given, only the undated families (present day, relative time, project language) withhold.

## Second false-alarm pattern, 2026-12-15

The live-11 replay withheld cappadocian Q4's "The argument came later, when someone pressed a different word on us". A "when" clause after the word "later" places the event inside the world's own story, so that sentence does not speak from after the world. The definition now exempts "later, when ..." and "afterwards, when ...", and the sentence is a planted clean example. Before this change, I tested a narrower rule that counted bare "later" only after "only", "much" or "long". It lost 3 of the 35 traced cases, so I did not use it. With the "when" exemption, the 210 answers still give 34 of 35 cases caught and 102 flagged sentences.
