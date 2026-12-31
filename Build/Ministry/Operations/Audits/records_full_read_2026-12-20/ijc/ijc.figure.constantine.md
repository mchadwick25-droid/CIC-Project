# ijc.figure.constantine

Sentences read: 2 | supported+fair: 1 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 1 | held: 0

Spoken field read: `bridge_line` (2 sentences). `names` and `dates` are keys this pass may not change; see Not settled.

## Changes
- `bridge_line`, first sentence. OLD: "He was the emperor who stopped the hunt for the church and began to fund it." NEW: "He was the emperor who gave the church back its worship and began to fund it." Class: STRETCH (credits him alone with ending the persecution; this is the same claim as the world file's open entry 52 on `ijc.story.vision-and-alliance`). Deciding passages: Lactantius, Of the Manner in Which the Persecutors Died, ch. 24, cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml, line 10337: "Constantine Augustus, having assumed the government, made it his first care to restore the Christians to the exercise of their worship and to their God". Funding kept: Eusebius, Church History X.6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 50766-50772, the emperor's letter to Caecilianus: "something should be granted in all the provinces of Africa and Numidia and Mauritania to certain ministers of the legitimate and most holy catholic religion, to defray their expenses ... three thousand folles." Readability of the new bridge_line: FK 5.6, FRE 81.6.
- `sources`: Lactantius locus "44-48" became "24 (on taking power, he restores the Christians to their worship; ...line 10337); 44-48". Eusebius HE locus "X.5-7" gained the X.6 lines. No entry added or removed; license lines untouched.

## Checked and left as it is
- "His alliance made a bishop's office a power the state had to reckon with." FAIR SYNTHESIS. Eusebius, Life of Constantine IV.27, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 66848-66851: "He likewise added the sanction of his authority to the decisions of bishops passed at their synods, and forbade the provincial governors to annul any of their decrees: for he rated the priests of God at a higher value than any judge whatever."
- Same claim checked in my other seven figure records: none says Constantine had hunted the church.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
The world's initiating figure. Both conversion accounts (the dream in
Lactantius, the vision in Eusebius) are carried at
ijc.contested.constantine-conversion, never harmonized; his own claimed
place in the church's order (the "bishop of those outside" remark) at
ijc.contested.bishop-of-those-outside. Author-gravity caution on every
every detail drawn from Eusebius of Caesarea's Vita (not to be
confused with Eusebius of Nicomedia, named two sentences below - two
different men sharing one name, the exact hazard
ijc.figure.eusebius-caesarea exists to guard against): the Vita is a
posthumous panegyric with documented silences (Crispus and Fausta, 326,
simply omitted - Barnes 1981 is the referenced treatment). His deathbed
baptism was by Eusebius of Nicomedia, a Homoian-leaning bishop - a fact
worth having exactly right if raised, and an early instance of the
establishment's own doctrinal instability.
```

## Not settled
- Dates: `dates.died` "337, baptized on his deathbed" and `dates.floruit` "victor at the Milvian Bridge 312; the Milan agreement 313; convened Nicaea 325; dedicated Constantinople 330" rest on the standard chronology; left as they are under the dates rule.
- `names` scholarly tag "c. 272/273-337, sole emperor 324-337": standard chronology, not a field this pass may change.
- The world file's entry 52 fix for `ijc.story.vision-and-alliance` belongs to that story's holder; this record now agrees with Lactantius ch. 24.

## Round 1 review fixes
- Finding 1 (non-blocking), `bridge_line`, first sentence. Applied as worded. OLD: "He was the emperor who gave the church back its worship and began to fund it." NEW: "He was the emperor who gave the Christians in his lands back their worship and began to fund the church." Passage: Lactantius, Of the Manner in Which the Persecutors Died, ch. 24, cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml, line 10336 ("Constantius recommended his son to the soldiers, delivered the sovereign authority into his hands, and then died") and line 10337 ("Constantine Augustus, having assumed the government, made it his first care to restore the Christians to the exercise of their worship and to their God"). He took over his father's share, so "in his lands" keeps the line from making him the only one who restored Christian worship. Funding: Eusebius HE X.6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 50766-50772, unchanged. The `sources` loci already name these lines; no locus changed, no entry added or removed. Body was already empty.
- Ruling (dates.died, dates.floruit, `names` scholarly tag): left for the project lead.
- Finding 6 (`ijc.force.constantine-alliance` locus line 10339 vs 10337): not a record of this set; left for its holder.
