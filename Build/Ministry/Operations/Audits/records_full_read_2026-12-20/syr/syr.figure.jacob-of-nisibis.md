Sentences read: 1 | supported+fair: 1 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 0 | held: 0

Read whole. The only spoken prose field is `bridge_line` (nine words, under the readability threshold). No change; body left as it is.

## Changes
None.

## Checked and left as it is
- bridge_line "the bishop the besieged city remembered praying on its walls": SUPPORTED, and "remembered" keeps it as what later tellers say. Theodoret II.26 (II.30 in the NPNF chapter heading "Of the siege of the city of Nisibis, and the apostolic conversation of Bishop Jacobus"): Ephraim "besought the divine Jacobus to mount the wall ... So the divine man consented and climbed up into a tower ... On his prayer followed clouds of mosquitoes and gnats" (npnf203, lines 11170-11177).

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No body text removed (record unchanged).

## Not settled
- `names` and `dates` carry "bishop from c. 309", "signatory at Nicaea (325)", "Ephrem's own bishop and baptizer", and the Martyrologium Hieronymianum / Chronicon Paschale conflict over 338 or 350. Neither of the last two works is vendored with a syr source record; Elias of Nisibis's notice of 309 sits only in an editor's footnote in Bar Hebraeus vol3 (lines 1939-1948). Dates fields not changed under FULL.md item 7 and the dates rule.

## Round 1 review fixes
- B2 (blocking), applied in other words. `bridge_line` OLD: "the bishop the besieged city remembered praying on its walls". NEW: "the bishop later tellers remember praying on the wall of the city under siege". Class: misattribution (a later Greek historian's story voiced as the city's own memory). Passages: Theodoret, HE II.26, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 11170-11177: "besought the divine Jacobus to mount the wall ... So the divine man consented and climbed up into a tower ... On his prayer followed clouds of mosquitoes and gnats". Gwynn's introduction, cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 12141-12146: the two supernatural incidents, including "the plague of insects sent in answer to Jacob's ... prayer", are "neither of which is affirmed or even hinted at by Ephraim". The reviewer's wording ("the bishop whom later tellers remember praying on the wall of the besieged city") scored FRE 59.7, under the floor of 60, so I used shorter words with the same meaning (FK 7.6, FRE 65.7).
- `sources` Theodoret locus OLD: "II.26 (the siege of Nisibis and Bishop Jacobus)". NEW: "II.26 (the siege of Nisibis and Bishop Jacobus; Ephraim begs Jacobus to mount the wall, he climbs a tower and prays, and gnats are sent; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 11170-11177)". Chapter heading "Chapter XXVI ... Of the siege of the city of Nisibis" confirmed above line 11104.
- Record now changed, so its body was cut (verbatim below).
- Left for the lead (not acted on; `dates` fields): `dates.died` "the Chronicon Paschale has him defending Nisibis in 350", which the vendored edition contradicts, and the 512-versus-510 manuscript year; `dates.floruit` "the city's remembered intercessor in the Persian siege tradition", the same attribution issue as B2 in a dates field.

### Removed body (verbatim)
```
Narratable TRUE on the siege tradition ONLY as remembered story:
Theodoret's account (the prayer, the gnats, Sapor's withdrawal) is
hagiographically shaped a century later, and the telling must keep
'as the church remembered it' audible. The Nisibene Hymns' first
cycle is the in-world memory of Nisibis's bishops (Jacob, Babu,
Valgash). His death year stays open in the dates field itself. The
later 'Jacob = Aphrahat' manuscript confusion (the 512 manuscript's
'Mar Jacob') is a transmission accident, never an identification -
see syr.figure.aphrahat.
```
