# Census entry edits: The Second-Century Greek Apologists

These are the entry fields of `greek-apologists-second-century` in `cic-website/data/world-census.json`, from `Final_Check.md` (FIX 15 to 21) and Mark's rulings. The census was not edited. Each old value was found exactly once in the entry's field, except where noted.

field | old value | new value
---|---|---
`start` (Mark's ruling) | `124` | `125`
`people` Quadratus `year` (Mark's ruling) | `124` | `125`
`sourcing` (FIX 15) | `Justin Martyr's two Apologies and the Dialogue, Athenagoras' Plea, Theophilus of Antioch to Autolycus, Tatian's Address and the Epistle to Diognetus all survive whole;` | `Justin Martyr's two Apologies and the Dialogue, Athenagoras' Plea, Theophilus to Autolycus, Tatian's Address and the Epistle to Diognetus all survive, the Dialogue and the Epistle with gaps in their manuscripts;`
`relationsSummary` (FIX 16) | `Theophilus was bishop of Antioch` | `Theophilus was, by Eusebius's word, bishop of Antioch`
`documentedStories[0].when` (FIX 17) | `c. 165` | `under Marcus Aurelius, by Eusebius’s word`
`documentedStories[0].text` (FIX 18, 1 of 5) | `The record of Justin’s trial is short, and its shape is that of a Roman court transcript.` | `The record of Justin’s trial is short, and is set down as the prefect’s questions and the answers given.`
`documentedStories[0].text` (FIX 18, 2 of 5) | `The urban prefect Rusticus — a Stoic, and one of Marcus Aurelius’ teachers — asked` | `The urban prefect Rusticus asked`
`documentedStories[0].text` (FIX 18, 3 of 5) | `‘the true doctrines of the Christians’` | `‘the true doctrines, those namely of the Christians’`
`documentedStories[0].text` (FIX 18, 4 of 5) | `‘above the baths of one Martinus’` | `‘above one Martinus, at the Timiotinian Bath’`
`documentedStories[0].text` (FIX 18, 5 of 5) | `‘in accordance with the laws’` | `‘according to the laws’`
`documentedStories[0].caveat` (FIX 19) | `The Acts survive in three recensions; the shortest is usually judged closest to a court record, though it has been shaped for reading in church. The year is inferred from Rusticus’ term of office.` | `The record names no writer and no year. Eusebius sets Justin’s death in the reign of Marcus Aurelius and puts it down to a plot by Crescens, which the record does not name.`
`documentedStories[1].when` (FIX 20) | `c. 150–160` | `under Antoninus Pius, by Lucius’s words to Urbicus`
`documentedStories[1].text` (FIX 21, 1 of 2) | `Justin opens his Second Apology with a case from his own city` | `Justin opens his Second Apology with a case at Rome`
`documentedStories[1].text` (FIX 21, 2 of 2) | `she decided she could no longer live with him and — against her friends’ advice to wait — sent him a formal notice of divorce.` | `she wished to leave him, but stayed on her friends’ advice. When he went to Alexandria and was reported to be behaving worse than ever, she sent him a formal notice of divorce.`

Notes:
- FIX 15 replaces the whole old clause, so it also carries E9's change ("Theophilus of Antioch to Autolycus" becomes "Theophilus to Autolycus").
- FIX 16 supersedes E9's first `relationsSummary` wording; E9's second change ("an educated public that despised it" becomes "neighbors who hated the name") still applies as E9 gives it.
- `start` 124 occurs at the entry's own `start` (census line 39062); Quadratus's `year` 124 is at census line 39160.
- The other entry fields under E9 (`longDescription`, `briefParts`, `why`, `teaser`, `voices`, `legacy`) pass as E9 words them; `dates` "c. 125 to c. 180" and `region` pass unchanged.

## Not applied

- The Thundering Legion's home (For Mark 2; `Card_Edits.md` E8): by Mark's ruling it is not added anywhere and stays on the waiting list.
- `end` 200: the checker gives no words on it; left as it is.
- Notes 1 to 3 in `Final_Check.md` (period 7 date, the Serennius Granianus line as "Eusebius, following Justin", `shortDescription`): marked never blocking and not worded as fixes; not applied.
