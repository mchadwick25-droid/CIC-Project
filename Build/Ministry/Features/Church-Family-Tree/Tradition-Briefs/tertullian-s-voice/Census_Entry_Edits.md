# Census entry edits: Tertullian's Voice

Changes to the entry's own fields in `cic-website/data/world-census.json`, from `Final_Check.md` (FIX 12, 13 and 14) and Mark's rulings on `start` and `activeYear`. None is made in the census here.

| Field | Old value | New value |
|---|---|---|
| `dates` | "From about 197" | "Around the year 200" |
| `start` | 197 | 200 |
| `activeYear` | 197 | 200 |
| `documentedStories[0].when` | "c. 211" | "date unknown" |
| `documentedStories[0].teaser` | "At a military donative one man carries his laurel wreath in his hand instead of on his head, and the Christians of Carthage argue about whether he was a fool." | "At a bounty given out in a camp, one soldier holds his laurel crown in his hand instead of wearing it, says he is a Christian, and is judged headstrong and rash." |
| `documentedStories[0].text` | the whole text, from "Tertullian opens On the Military Crown with the event that prompted it. to before it becomes denial, never closed." | "Tertullian opens The Chaplet with the event that prompted it. A bounty from the emperors was being given out in a camp, and the soldiers came up for it crowned with laurel. One stood with his head uncovered and the crown in his hand. Asked why he was dressed differently, he said he had no liberty to wear the crown with the rest, and when pressed for his reasons he answered: I am a Christian. He was taken before the prefects. He put off his heavy cloak and his boots, gave up his sword, and was put in prison. Adverse judgments were then passed on him, Tertullian reports, as ‘headstrong and rash, and too eager to die’, for bringing trouble on the bearers of the Name over ‘a mere matter of dress’. Whether they came from Christians, he says he does not know, for the heathen's are no different. Tertullian took the soldier's side. The man had been ‘more stedfast than the rest of his brethren, who had imagined that they could serve two masters’, and the critics, he says, had rejected the prophecies of the Holy Spirit. The soldier is unnamed, and what became of him is not told." |
| `documentedStories[0].caveat` | "Tertullian is a contemporary but a partisan; the soldier’s name and the outcome are not given, and the ‘many’ who criticized him are known only through Tertullian’s scorn for them." | "Tertullian writes soon after the event and takes the soldier's side. The soldier's name, the place and the outcome are not given, and those who judged him are known only through Tertullian, who says he does not know whether they were Christians." |
| `documentedStories[0].sources[0].note` | "The soldier, the crown, and the reaction of other Christians." | "The soldier, the crown, and the judgments passed on him." |
| `documentedStories[0].sources[2]` | the Barnes entry | removed |
| `documentedStories[0].modernWorks` | (none) | [{"title": "Tertullian: A Historical and Literary Study, rev. ed.", "author": "Timothy D. Barnes", "year": "1985", "note": "Covers the dating and context of the Chaplet."}], added after `sources` |
| `documentedStories[1].when` | "c. 185 (event); 212 (written)" | "date unknown" |
| `documentedStories[1].tier` | "2" | "1" |
| `documentedStories[1].verification` | "from reference summaries; primary text not yet read" | "checked against the primary text in translation" |
| `documentedStories[1].teaser` | "Tertullian warns a governor with a story from Asia: a whole town’s Christians once presented themselves for execution, and the proconsul did not know what to do with them." | "Tertullian warns a governor at Carthage with a story from Asia: the Christians of a whole province once presented themselves at the governor's judgment-seat, and he had a few executed and told the rest to find precipices or halters." |
| `documentedStories[1].text` | the whole text, from "Writing an open letter to Scapula, the proconsul of Africa, in 212, to was its most eloquent defender." | "Writing an open letter to Scapula, a governor at Carthage, Tertullian told him what a governor in Asia had once faced. When Arrius Antoninus was ‘driving things hard in Asia’, he says, ‘the whole Christians of the province, in one united band, presented themselves before his judgment-seat’. The governor had a few led to execution and said to the rest: ‘O miserable men, if you wish to die, you have precipices or halters.’ Tertullian warned Scapula that if the Christians of Carthage did the same, he would face so many thousands, men and women of every age and rank. He would have to decimate the city, and would see there ‘either kinsmen or friends of those of your own circle’." |
| `documentedStories[1].caveat` | "Reported by Tertullian a generation after the event, at second hand and to make a rhetorical point; the scale (‘all the Christians of the city’) is not verifiable. The governor’s remark is quoted in Latin and may be Tertullian’s polish." | "Tertullian's own report of a past governor in Asia, with no year, told to make his point to Scapula. The size of the crowd is his, and no other held source tells the story." |
| `documentedStories[1].sources[1]` | Martyrdom of Polycarp, ch. 4 | removed |
| `documentedStories[1].sources[2]` | the de Ste. Croix entry | removed |
| `documentedStories[1].modernWorks` | (none) | [{"title": "Christian Persecution, Martyrdom, and Orthodoxy", "author": "G. E. M. de Ste. Croix", "year": "2006", "note": "Covers voluntary martyrdom and the Asian episode."}], added after `sources` |
| `modernWorks` (entry) | seven works | unchanged; the card's copy is removed (FIX 10) |

`documentedStories[0]` keeps `tier` "1" and its `verification`. `documentedStories[1]` keeps its title.

## Not applied

- `end` 220 stays as it is. No held source gives it; Jerome says only that he flourished under Severus and Caracalla and is said to have lived to a decrepit old age. Open.
- The Told elsewhere list (the card's former `connections`): the census has no field for it. It remains in `Card-Handover.md`. Whether a field is added is an open question for Mark.
- `reviewStatus` and `kind`: for Mark, as `Card_Edits.md` asks.
