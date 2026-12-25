# W1d summary: ijc, hal and pahc

Proposed work for Mark's review. Nothing here is approved. This is the version after review 4. I examined all 122 claim records that W1c had screened in these worlds but not checked. Two rest on modern scholars the Library does not hold, so they stay untested.

## How many records have a fault?

**After review: about two in five have some fault, and about one in five a serious one.** This is a full count of the 122, not a sample.

| World | Records | Any fault | Serious, reviewed | Serious, as I first graded |
|---|---|---|---|---|
| ijc | 32 | 14 (44%) | 5 (16%) | 10 (31%) |
| hal | 53 | 19 (36%) | 12 (23%) | 16 (30%) |
| pahc | 37 | 18 (49%) | 10 (27%) | 15 (41%) |
| **All** | **122** | **51 (42%)** | **27 (22%)** | **41 (34%)** |

- **I graded too strictly.** The reviewer read all 41 serious findings and found no false alarm, but lowered 14 to minor and two from blocking to major. Most were true statements that left something out. `findings.jsonl` keeps both grades.
- **Root faults:** 16 of the 27 serious faults are new. The other 11 repeat a known one.
- **"Any fault" is a floor.** The reviewer checked 12 of the records I passed and found one minor fault that I had missed (`hal.term.xenodochium`). It is not in the table.

## Main pattern

It is the one W1c found. Quotations hold. The speaker's "we have nothing on this" often does not, and the answer is usually in a source the world already lists.

## Most serious

1. `hal.force.pagan-backlash` blames pagans for the attacks on ascetic women. In the passage it cites, Jerome says that the attackers were Christians (001, the one blocking fault).
2. `pahc.demo.center-coming-to-belief` tells a visitor who cannot believe that only Justin wrote of his own path. Theophilus of Antioch wrote, "I myself also used to disbelieve" (037).
3. `pahc.witness.how-we-know` and `pahc.demo.center-how-we-know` answer "had anyone known an eyewitness?" with Papias alone. They leave out Polycarp, who had talked with many who had seen Christ (003, 004).
4. `pahc.gravity.state-pressure` says that only Pliny's case is directly told. Justin tells of three Christians condemned at Rome (035).
5. `hal.force.marcella-household` says that no outside teacher shaped Marcella's way of life. The cited section names Athanasius and others (007).
6. `hal.term.propositum` and `hal.term.monasterium` have guards that forbid what Jerome's letters say (002, 012).

## Candidates

**50 are in `candidates/`:** 34 for my findings, 13 for W1c-112 to 124, and three new source records. The gates show no new kind of fault. No guard is dropped, three are reworded because the source proves them wrong, and seven records gain one.

**Six files are on hold in `on-hold/`,** with reasons in its README:
- `hal.dw.sin-grace` (006), with its source record: it turned Jerome's rebuke into a welcome.
- Three on Damasus (024 to 026): they removed true history. The findings stand only as wrong citations.
- `pahc.demo.becoming-one-of-us` (038): it does not fit a frightened visitor.

**Do not use two more until the Damasus wording is settled:** `ijc.contested.damasine-decretals` (W1c-112) and `ijc.term.primatus` (W1c-115). They raise the same question, and the reviewer did not check them. W1c's own draft of `ijc.gravity.primacy-claiming` does too.

**No draft:** `pahc.force.martyrdom-meaning` (040). Its frame depends on the claim that is wrong.

## For Mark

- **The three world cores** (018, 027, 041) stand behind every answer. My drafts change only sentences already shown to be false.
- **Damasus:** mending the citation needs a map row that gives the Book of the Popes, for his years, to ijc.
- **Theophilus and Tatian** would be new pahc sources, one chapter each. Both are on its corpus map.
- **The Homoians** (019, 020): the Library holds more of their own writing, in Latin, mapped to other traditions. The drafts say that it exists and do not voice it.

## Limits

- Three candidates (021, 029, 041) were changed at the reviewer's request. Nobody has read them since.
- The reviewer checked five of my ten minor findings: four hold, and one could not be settled.
- For the records with no fault found, I checked the main claims, not every sentence.
- 027 and 028 rest on W1c's reading. The Homoian texts were read only in part, in machine scans.
