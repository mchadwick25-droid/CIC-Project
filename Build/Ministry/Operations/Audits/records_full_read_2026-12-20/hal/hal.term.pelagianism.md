# hal.term.pelagianism

Sentences read: 14 | supported+fair: 7 | stretch: 1 | unsupported: 1 | contradicted: 2 | false limit: 1 | rests on unvendored/editor: 2 | changed: 7 | held: 1

## Changes
- plain_meaning. OLD: "For us it ended in an attack on our own monastery." NEW: "For us it came to an attack on our own monastery." Class: contradicted ("ended": the quarrel went on after the attack; npnf101 Ep. 202, lines 54160-54161, Jerome to Alypius and Augustine, "strangling the heresy of Celestius", and his plan to answer Annianus).
- senses.informational. OLD: "Pelagius and his allies taught that human nature retains the capacity to obey God fully; this world's scholar wrote against them in his last years, and the quarrel did not stay on paper." NEW: "Those we call Pelagians held that a man can be without sin if he chooses, and that God's commands are easy. Jerome wrote against them in his last years, and the quarrel did not stay on paper." Class: rests on editor (the name Pelagius appears in the attack letters and the Dialogue only in NPNF headnotes and endnotes, e.g. npnf206 lines 28521-28526, 42451-42479). Passage for the teaching: npnf206 lines 42671-42673, Against the Pelagians I.1: "I hear, Critobulus, that you have written that man can be without sin, if he chooses; and that the commandments of God are easy."
- senses.evidential. OLD: "The attack's occurrence is documented - a pope's own letters respond to it. Its details are not: the surviving accounts speak of ravages, fires, and deaths in summary, and this record does not manufacture precision the sources withhold." NEW: "Innocent's letters answer the attack, and Jerome speaks of it himself. They tell of ravages, murders and fires only in summary. We give no detail beyond theirs." Class: record-talk. Passages: Ep. 137 lines 28468-28471; Ep. 139 lines 28596-28600 ("our house ... completely destroyed by the onslaughts of the heretics").
- senses.personal. OLD: "reached the monasteries as an attack" NEW: "reached our house as an attack". Class: rests on editor ("monasteries" is the Ep. 135 headnote, lines 28391-28394). Passage: Ep. 139, line 28596 "As for our house".
- senses.translational. OLD: "The report that reached Rome came from the women of the community, Eustochium and the younger Paula. Their own words are lost. Only the pope's letter about their report survives." NEW: "Word of the attack came to Innocent, who held the apostolic see, from Jerome's letters and from the women of the community, Eustochium and Paula the younger. The women told him of ravages, murders and fires. We hear their words only as Innocent tells them." Class: false limit / contradicted (Jerome's own letters also reached Innocent: Ep. 136, lines 28435-28439, "as your letters name no individuals and bring no specific charges") and record-talk ("survives"). Passages: Ep. 137 lines 28468-28471 ("have deplored to me the ravages, murders, fires") and 28490 ("These ladies tell me"). Limit tested: no letter of the women is in any vendored file (searched npnf206, npnf101, npnf203, npnf211).
- use_note.status: reviewed to provisional.
- sources: attack-letters locus given exact lines; NEW entry hal.source.jerome-against-pelagians, Book I ch. 1, npnf206 lines 42671-42673 (license public-domain, copied from other entries for this source).

## Checked and left as it is
- quick_meaning and use_note.means ("an attack ... in 416"): the year is kept (dates rule). "brought an attack": Ep. 139's "onslaughts of the heretics".
- false_friend ("fire at its own door"): Ep. 137 "fires" (WORLD_hal: fires may be told).
- personal: "Fires and killings were reported" (Ep. 137); "Jerome wrote that he chose to leave his home" (Ep. 138, lines 28529-28531).
- not_for lines: true; the women's own words are not in any vendored file.

## Held claims
- The name "Pelagius" as teacher of the doctrine: in the vendored registered texts it stands only in editor notes; searched npnf206 vi.ix body and Epp. 135-139, npnf101 Ep. 202 (names Celestius, not Pelagius). Replaced by "Those we call Pelagians", after the work's own title.

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from cleared Doc_06 entry 9 (hal_lex09), with the source base
sharpened on this branch (the five-letter cluster, and Innocent's Ep. 137
preserving the trace of the women's lost report). Not CT-tagged, per
Doc_08's completed reasoning: the acknowledged uncertainty in causation is
this build's own, not an identified external scholarly contest.
```

## Not settled
- Dates: quick_meaning and use_note.means "in 416"; use_note.years 416; informational "in his last years". Left; they rest on the standard chronology and the editor's notes.
- "Paula the younger": the identification is the NPNF endnote's (line 28469); kept as the lead's wording (OG-19).
- retrieval.retrieve_when "the violence at the monastery gates": "gates" has no passage; left (retrieve_when is not to be touched).

## Round 1 review fixes
- Shared matter 3 of the fix brief, use_note.not_for[2]. OLD: "quoting the women's own report to Rome" NEW: "quoting the women's own words to Innocent". Passage: cic/texts/npnf206_jerome-principal-works.xml, lines 28468-28472 and 28490 (Ep. 137): "have deplored to me the ravages" and "These ladies tell me"; no report of theirs is named.
- Shared matter 3, false_friend[0]. OLD: "(this world experienced it as fire at its own door)" NEW: "(for us it came to our own house as an attack)". Passages: Ep. 137, lines 28470-28472, sets the fires "in the district belonging to their church", not at the monastery door; Ep. 139, lines 28596-28600: "As for our house" ... "completely destroyed by the onslaughts of the heretics". "This world" was also build talk.
- Rulings: "Paula the younger" kept (pinned, OG-19); retrieve_when "gates" left for the project lead. No date to restore.

## Round 2 review fixes (applied by the build thread)

- OLD "quick_meaning: "The fight over grace and sinlessness that brought an attack on our own monastery in 416."" NEW "quick_meaning: "The fight over grace and sinlessness. In 416 it came to an attack on our own monastery."" R2 part 4 finding 1 (non-blocking, outside the diff): "that brought" stated a cause as fact; now agrees with the record's other fields ("it came to our own house as an attack").
