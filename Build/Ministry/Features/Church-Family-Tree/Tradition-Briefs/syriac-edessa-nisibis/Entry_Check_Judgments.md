# Entry check: Mark's four lines

Fresh check of the four lines Mark worded on the census entry (`git diff -- records/worlds/syr.yaml cic-website/data/world-census.json`), run as `Engine/steps/card-check.md` runs, against `Engine/Bar.md` bars 1 to 9 and 30 and the pages in `Engine/standard/`. Each line was tested against its rows in `Research.md`, the Do not say list and Not for the brief, the Dates table, the card and the brief, and against the sources at the lines cited. Mark's choices are not reopened. Only what his evidence does not hold is fixed.

## Verdict: FIX

Two changes. Lines 3 and 4 pass.

## 1. Topic "Hymns and music"

"Sozomen says Ephrem wrote hymns of the church's teaching to answer Bardaisan's songs."

Source: R225, `npnf202_socrates-sozomen-ecclesiastical-histories.xml` 32094-32101, with 32085-32094 before it. Sozomen's songs are Harmonius's, not Bardaisan's. He says Harmonius, Bardaisan's son, "introduced some of these sentiments into the lyrical songs which he composed", and that Ephrem then "applied himself to the understanding of the metres of Harmonius, and composed similar poems in accordance with the doctrines of the Church". Theodoret agrees (R125). The brief says the same: "Sozomen ... says Bardaisan's son Harmonius put Greek ideas ... into songs" (brief line 13). Ephrem himself says Bardaisan made hymns, but the line gives it to Sozomen. As worded, it moves the songs onto the wrong writer (bar 7) and puts on Sozomen what he does not say (bar 1).

The rest holds. "Hymns of the church's teaching" is "poems in accordance with the doctrines of the Church". "To answer" is Sozomen's own reason: he was "apprehensive, lest they should imbibe the same opinions". Because it is told as Sozomen's account, it is not in the narrator's voice (bar 6). Sozomen is a witness of the period, named for what he tells (bar 5). No Do not say row is touched. That includes the choirs row, since the line says nothing of choirs or who sang.

**FIX 1.** `records/worlds/syr.yaml`, `card.topics`, "Hymns and music" (then `engine.m6.cli sync`, and `atlas-sync` for `cft-website/index.html`; the census `topics` note changes to the same text).
- Old: `Sozomen says Ephrem wrote hymns of the church's teaching to answer Bardaisan's songs.`
- New: `Sozomen says Ephrem wrote hymns of the church's teaching to answer the songs of Bardaisan's son Harmonius.`
- Why: bars 1 and 7. The name is spelled as the census and the brief spell it. Naming him keeps bar 18's rule: a person the record names is not given by role alone.

## 2. Topic "The Bible and how to read it"

"In Ephrem's hymns the hidden and the seen go together, as Christ and the holy oil do."

Sources: R88, `npnf213_gregory-great-ephraim-syrus-aphrahat.xml` 20319-20321: "Christ and chrism are conjoined; the secret with the visible is mingled: the chrism anoints visibly,—Christ seals secretly". R89, 20342-20343: "The chrism of Christ separates, the sons of the mystery from strangers". The image holds. "The hidden and the seen go together" is "the secret with the visible is mingled". "As Christ and the holy oil do" is "Christ and chrism are conjoined". "Holy oil" is the plain word that Words to explain gives for chrism.

"Ephrem's hymns" does not hold. Both rows come from S5, the Hymns for the Feast of the Epiphany. `Research.md` lists S5 as "printed under Ephrem's name", with authorship "own (as attributed)", and Not for the brief bars "That the Epiphany hymns are Ephrem's own: the held edition prints them so; no old source held decides it." The brief (line 33) and the card's timeline line (card.json 819) both say "printed under Ephrem's name". Calling them Ephrem's hymns makes an identification that only the modern edition makes (bar 3).

R89 is cited but nothing in the line uses it. That is an accurate citation that could be dropped (a note, not blocking).

**FIX 2.** `records/worlds/syr.yaml`, `card.topics`, "The Bible and how to read it" (then sync and `atlas-sync`; the census `topics` note changes to the same text).
- Old: `In Ephrem's hymns the hidden and the seen go together, as Christ and the holy oil do.`
- New: `In hymns printed under Ephrem's name, the hidden and the seen go together, as Christ and the holy oil do.`
- Why: bar 3; Not for the brief; S5's own entry in the source list.

## 3. Ihidaye alias: PASS

"The Single Ones; Aphrahat's name for those under a vow, printed in English as solitaries."

Sources, checked at the lines:
- R217. Gwynn prints "solitaries, monks, virgins, saints" (`npnf213…xml` 25962-25963). Parisot prints "monachos, foederis filios, caelibes ac sanctos" (`aphrahat…parisot1894.txt` 18149-18151). Gwynn's "solitaries" stands where Parisot has his first term, and Gwynn's "monks" stands for the sons of the covenant.
- R218. Gwynn has "my beloved solitaries, who do not take wives" (25844-25845) and "a monk or a saint, who loves the solitary life" (25835-25836). Parisot has "voto ligatus ... solitariam vitam amplexus" and "voto et ipsam obstrictam" (17563-17566). These hold "under a vow".
- R221. Hallock prints "those who themselves choose to become solitaries, sons of a covenant, and religious" (`aphrahat_demonstrations-2-7_hallock1932.txt` 62).

So the held English of Aphrahat prints "solitaries", in Gwynn and in Hallock. Words to explain gives the same reading: "those under a vow to stay single and holy, whom he also calls solitaries". "Aphrahat's name for", not "the name", leaves room for the other names he sets beside it.

The line no longer says "monks". It no longer says "not monks" either, so it settles neither way the question the Do not say row leaves open (R217, R218, R220). The Syriac word is not readable in the held scans. "The Single Ones" and the tie to the English "solitaries" are a gloss of what the word means, which `standard/rigor.md` lets a modern work give. The line makes no claim about how the vowed people lived and names no city.

## 4. The tile's opening: PASS

"Edessa and Nisibis were two frontier cities between the Roman and Persian empires. Syriac-speaking Christians had a church in Edessa by about 201, when the city's chronicle tells of a flood, and the tradition runs to about 410. In Nisibis, Ephrem taught in hymns."

- **Flood and church.** R28 (`chronicle-of-edessa_cowper.txt` 53) has "they destroyed the temple of the church of the Christians". R228 (`chronica-minora…guidi1903.txt` 635-636) has the waters burst "in templum ... aedis sacrae Christianorum". Both need a church standing at Edessa when the flood came, so "had a church in Edessa by" holds. The line does not say what the water did to it, so the Do not say row on the flood ("told as certain in every detail", R28, R228) is kept. It makes no "oldest church" claim (Not for the brief).
- **Date.** R229 (Cowper 255) gives "An. 513, by the reckoning of the Ionians (Greeks), in the month Tishrin the latter", and the Dates table gives "about 201, worked out" (R28). It is told as "about", with no Greek-era year spoken beside it (bar 4).
- **"The city's chronicle".** This is the Chronicle of Edessa. Guidi's introduction (554-555) says its Edessa entries were drawn from the city's archive.
- **End date.** The Dates table gives "about 410, worked out" for the synod of Isaac (R134, `synodicon-orientale…chabot1902.txt` 16155, "En la 11° année du règne de Yezdegerd"). The census span c. 201 to c. 410 is held ("Census leads the sources do not hold").
- **Ephrem in Nisibis.** "Ephrem taught in hymns" holds, as the earlier check found. Removing the refrain clause removes a claim that went to Mark, and adds nothing.

No modern work, later writer, quote or Do not say wording appears. The founding-story row ("From about 201 they held that Christ sent them Addai") is not touched, because the line gives only the church and the flood.

Notes, not blocking:
1. "When the city's chronicle tells of a flood" could be heard as the chronicle being written about 201. Its entries were compiled later from the archive. "When, the city's chronicle says, a flood came" would make it plain that the date is the flood's.
2. "The tradition runs to about 410" is the entry's span. The record carries on after it (Rabbula, about 412, is in the Dates table). A listener could take 410 as the tradition's end.

## Bar 30 and the census rules

Only the four lines changed in `records/worlds/syr.yaml` and `cic-website/data/world-census.json`, and the census topics and alias equal the registry's. `cft-website/index.html` already carries the same four texts, so FIX 1 and FIX 2 also need `atlas-sync`. No audit file is named, and no quotation marks are set around anything but a source's own words. The spelling is American.
