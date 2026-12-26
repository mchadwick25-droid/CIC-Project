# hal full-read fix pass: independent review, round 1, part 9

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`.
Set: changed records `hal.figure.pammachius`, `hal.figure.paula-younger`, `hal.story.attack-416`,
`hal.story.ciceronian-dream`, `hal.story.day-at-monastery`, `hal.story.desert-romances`; unchanged
records `hal.figure.paula`, `hal.figure.rufinus`.

VERDICT: REVISE (1 blocking, 4 non-blocking; 0 dates to restore)

The one blocking finding is a locus line range that stops one line short of the words it cites. Every
changed spoken sentence in the set stands on its passage. No telling was restyled. No new sentence
or `sources` entry rests on an unregistered passage.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| hal.figure.pammachius | 2 (bridge_line) + 3 loci + 1 new entry | Blocking finding 1 (locus range); non-blocking finding 2 |
| hal.figure.paula-younger | 1 (bridge_line) + 1 locus | Pass |
| hal.story.attack-416 | 12 (telling 6, text 5, tellable_as, absent_detail, modern_contrast, means, not_for, tier note) + locus | Pass; non-blocking finding 3 |
| hal.story.ciceronian-dream | 7 (telling 1, text 1, absent_detail 2, modern_contrast, tier note) + 2 new entries | Pass; non-blocking finding 4 |
| hal.story.day-at-monastery | 11 (text 2, tellable_as, claim_guards, absent_detail 2, modern_contrast, means, not_for, tier note) + 2 loci | Pass; non-blocking finding 5 |
| hal.story.desert-romances | 2 (modern_contrast, tier note) + 1 locus | Pass |

## Findings

1. BLOCKING. `hal.figure.pammachius`, new `sources` entry for `hal.source.rufinus-apology`, locus
   "Book I.1 and Book II.44 (a member of the Senate who counted his rank as nothing worth) (...,
   lines 46470-46472, 50761-50763)". The second range stops one line short. npnf203 line 50763 ends
   "for he has counted his rank as"; the words "nothing worth" stand on line 50764. Why: the cited
   words do not stand inside the range. Fix: change "50761-50763" to "50761-50764". (Lines
   46470-46472 are right: "a distinguished member of the Senate, Pammachius" ends on 46472.)

2. NON-BLOCKING. `hal.figure.pammachius`, `bridge_line`, "the senator who set his rank aside to serve
   Christ". "Set his rank aside" rests only on Rufinus, Apology II.44 (npnf203 lines 50761-50764):
   "he has counted his rank as nothing worth, and has made himself equal to the humble". Rufinus is
   praising Pammachius here, not attacking, so the sentence is true to the passage. But the brief
   asks that Rufinus's Apology be voiced as his word, and Jerome's own registered word is at hand:
   Ep. 77 sec. 10 (npnf206 lines 17692-17695): "she has gone before her husband that he remaining
   behind may be Christ's servant. Although he was his wife's heir, others, I mean the poor, are now
   in possession of his inheritance." Fix: "the senator who gave his inheritance to the poor to serve
   Christ." ("senator" stands on Rufinus I.1, line 46472, and on Rufinus II.42, line 50528, "a man of
   high rank"; it was in the record before this pass.)

3. NON-BLOCKING. `hal.story.attack-416`, `absent_detail`, "the attackers'' identity and number (the
   community declined to name them - the pope''s letter praises the restraint)". This clause was not
   changed, but the changed `modern_contrast` now says "Jerome laid the violence to heretics", and
   Jerome does name the attackers as a party: Ep. 139 (npnf206 lines 28596-28600): "completely
   destroyed by the onslaughts of the heretics". What went unnamed is a person: Ep. 137 (lines
   28472-28474): "they have left untold the name and motive of his human agent"; Ep. 136 (lines
   28437-28438): "your letters name no individuals". The record now says both things. Fix: "the
   attackers'' number and the name of the man behind them (the community declined to name him - the
   pope''s letter praises the restraint)". Same field set, same faction point: `modern_contrast`
   ends "rather than filling the gap with a faction label" right after giving Jerome's label
   "heretics"; it could read "rather than filling the gap with a name".

4. NON-BLOCKING. `hal.story.ciceronian-dream`, `modern_contrast` (changed field), parenthesis kept
   from before: "(his own pages never stopped quoting the classics he swore off)". This voices
   Rufinus's charge as flat fact. Rufinus, Apology II.7 (npnf203 lines 49126-49130): "tell me
   whether there is a single page of it in which he does not again declare himself a Ciceronian".
   Jerome owns less: Apology I.30 (lines 52449-52452): "I have sometimes made mention of the learning
   which I then condemned." The `text` and `telling` rightly give it as Rufinus's word, and the
   changed `absent_detail` says "went on naming the classics after his oath". Fix: "(his own pages
   went on naming the classics he swore off, as Rufinus charged and Jerome owned)".

5. NON-BLOCKING. `hal.story.day-at-monastery`, `absent_detail` "for the women the letter names only
   the hours of the psalter", and `modern_contrast` "the letter names the women''s hours of the
   psalter but no psalms and no fuller schedule". "Only" says a little too little. Ep. 108 sec. 20
   (npnf206 lines 21703-21708, 21715-21716) also gives the Alleluia that called them to the Collect, "no one was
   permitted to remain behind", and "On the Lord's day only they proceeded to the church beside which
   they lived". Nothing spoken is false (the `text` and the guard are right), so this is not
   blocking. Fix for `absent_detail`: "for the women the letter names the hours of the psalter and
   the Lord's-day walk to church, and no more."

No other faults found. Checks that passed, record by record:

- `hal.figure.paula-younger`: "told the pope of the attack" matches Ep. 137 (lines 28468-28472,
  "have deplored to me"; 28490-28491, "These ladies tell me"). Locus 28468-28497 begins at
  Innocent's first sentence inside Ep. 137 (div starts 28454) and holds the cited words. The removed
  body was a build note.
- `hal.story.attack-416`: every telling change answers a real fault and keeps the old wording
  elsewhere. "the monasteries" as target rests on the Ep. 135 headnote (28391-28394); the letters
  have "the district belonging to their church" (28470-28471) and "our house" (28596). "buildings
  burned" is headnote only; "fires" stays (28470). "wrote to Innocent ... their letter" against
  "deplored to me", "tell me". "wrote it back" was wrong (Ep. 137 goes to John). "never said who
  struck" was a false limit against Ep. 139's "heretics". Loci 28417-28451 (Ep. 136, div 28409),
  28468-28497 (Ep. 137), 28515-28546 (Ep. 138, div 28503), 28596-28601 (Ep. 139) all begin inside
  their own letter and hold the cited words. "He had chosen to leave his pleasant home ... rather
  than give up the faith": Ep. 138 (28529-28531, "have chosen to leave my pleasant home"). `use_note.means` is one sentence; `not_for` has
  three lines; status provisional; body empty.
- `hal.story.ciceronian-dream`: "His enemy Rufinus" is right. Jerome treats the earlier questioner
  "Sallustianus Calpurnius" as the same man (Apology I.30, lines 52453-52455), and no other enemy of
  the dream stands in a registered text. Rufinus takes the oath as sworn and charges perjury (II.6,
  lines 49076-49079; II.8, 49170-49176), so the old "mocked him with exactly that question" was
  contradicted and rightly cut. Jerome's "a mere dream" is Apology I.31 (line 52537). New loci:
  49076-49143 begins at "6. For I will now return" and ends at the close of sec. 7 (div ends 49144);
  52447-52462 and 52535-52557 hold the cited words. Ep. 22 locus 6460-6511 begins at "30. Many years
  ago" and ends at "the books of men". Both new entries copy `public-domain`, which every other hal
  entry for those two sources carries. Status provisional; body empty.
- `hal.story.day-at-monastery`: the hours are restored as the letter gives them (21710-21712).
  "wool-work" to "garments" (21717-21718), "copying" to "writing" (Sulpitius line 2961), "old man"
  and "at its center" cut (Sulpitius I.8-9, lines 2881-2962, give neither). "in a letter and a
  visitor's account" is right. Record-talk "survived", "attested", "uncorroborated", "no text of
  ours" all gone from the changed fields. Status provisional; body empty.
- `hal.story.desert-romances`: the romance-genre claim is gone, as OG-19 asked. "he says he heard
  Malchus's tale from the old man himself and set it forth as a history of chastity for the chaste"
  stands on Life of Malchus sec. 2 (31145-31157) and the close (31394-31396). Locus ranges begin at
  sec. 1 (31111), sec. 2 (31137) and the close (31394), all inside the work (div 31100). Status left
  `reviewed`: `modern_contrast` and `narrative_tier_justification` are not in
  `engine/m1/spoken_fields.py`'s story list, so this is right.
- `hal.figure.pammachius`: "fiercest" removed (no ranking in Ep. 57 or the Apology); "monk" removed
  (stands only in unregistered Ep. 66, npnf206 line 15337; no registered passage in npnf203 vi.xi,
  vi.xii, or npnf206 Epp. 57, 77, 108 calls him a monk). Loci for Ep. 57 (13190-13200,
  13770-13780), Ep. 77 (17691-17718) and Jerome's Apology (51135-51144, 51282-51286) hold their
  words. Body empty.

Front matter for all six: no confidence mark raised; no record-talk word in an emic spoken field; no
"modern", scholar's name or post-420 year in a spoken field. The figure records carry no `use_note`
at all (none of the 11 hal figures does), so the provisional rule cannot apply to them.

## Dates to restore

None. No AD year or span in this set was removed or changed. "In 416", `use_note.years` 416, 384,
386-420 and 390-391, and every `names` and `dates` year stand as before.

## Rulings on the fixers' unsettled items

- attack-416, `absent_detail` "the community declined to name them": fair for a person, too wide
  for a party now that the record gives Jerome's "heretics". See finding 3.
- attack-416, De Gestis Pelagii ch. 66 as a possible new source: policy; under "For the project lead".
- attack-416 and day-at-monastery, the template phrase "This world''s own record frames it
  differently" in `modern_contrast`: not a spoken field by the registry; policy, listed for the lead.
- ciceronian-dream, Ep. 22's "no sleep nor idle dream" (npnf206 6505-6506) against Apology I.31's
  "a mere dream" (npnf203 52537): supported. The record's "dream" and "cannot be established" fit both.
- ciceronian-dream, Ep. 70 on the same critic: policy (unregistered); listed for the lead.
- desert-romances, `text` "Whether every adventure happened is another matter" and `absent_detail`
  "never as biography": fair. It is the voice's own stance, not a claim that the events did not
  happen, and `modern_contrast` now gives Jerome's own "history of chastity for the chaste".
- desert-romances, `use_note.status` left `reviewed`: correct by the spoken-field registry.
- paula-younger, `dates.floruit` "reported the attack": fair (Ep. 137 "deplored to me"); code-like
  field, left.
- paula-younger, identity of Ep. 137's "Paula" with the child of Ep. 107: fair. The elder Paula's
  death is told in Ep. 108 sec. 35, and Ep. 107 sec. 13 makes Eustochium the child's aunt; the NPNF
  endnote (28468) was not needed.
- pammachius, `dates.floruit` "took the monk's profession": unsupported in registered texts (only
  unregistered Ep. 66, line 15337); code-like field, for the lead.
- pammachius, Rufinus II.44 telling that he withdrew the books against Jovinian (npnf203
  50741-50748): supported and inside registered vi.xi. The removed body was a build note, so no
  spoken claim was lost; listed for the lead as available.

## Second read of unchanged records

Both unchanged records were read sentence by sentence (the brief says to read every one in this part).

- `hal.figure.paula`, `bridge_line`. "the widow who built and led the women's community at
  Bethlehem": Ep. 108 sec. 14 (21406-21411, "till she could build the requisite cells and monastic
  buildings") and sec. 20 (21691-21765, the order of her monastery). Supported. "By Jerome's account,
  she paid for it.": sec. 14 (she built), sec. 31 (22142-22149, "gave away so much of her wealth that
  she reduced herself to the last degree of poverty"). Supported, and marked as Jerome's. "She was
  the mother of Blaesilla and Eustochium": sec. 4 (20917-20925). Supported. No fault.
- `hal.figure.rufinus`, `bridge_line`. "the old friend who became a bitter foe": Rufinus, Apology I.1
  (46470, "our friend and good brother") and the whole exchange. Fair, and "old", not "oldest".
  "He too translated Origen" and "His preface praised Jerome as an earlier translator, without
  naming him": Rufinus's prologue (anf04 22279-22300) and his own Apology I.3 (npnf203 46540-46541, "I praised his eloquence
  and his industry in the work of translating from the Greek"; the chapter title at 46529 is the
  editor's and was not used). Supported. The prologue has its own source record
  (`hal.source.rufinus-prologue-de-principiis`) that this record does not list; the Apology entry
  already carries the claim, so no finding. "set off a break that neither man ever mended": no
  reconciliation stands in a registered text; the exchange closes on Jerome's Apology III.44
  (56440-56446). Fair. No fault.

## Matters several records tell (as they touch this set)

- 3, the attack. The registered passages bear out: Innocent's "ravages, murders, fires and outrages"
  in "the district belonging to their church" (Ep. 137, 28469-28471); Jerome's "our house ...
  completely destroyed by the onslaughts of the heretics" (Ep. 139, 28596-28600); in Ep. 138 the
  leaders are "Catiline" and "Lentulus" (28521-28528), not named. npnf101 Ep. 202 (54159-54166)
  says the party of Celestius "hated us"; it names no attack, so it does not tie the attack to the
  Pelagians. The fixer who held the Pelagian link as the editor's is right. "Monastery" is an
  ancient word for the Bethlehem houses (Ep. 108 sec. 20, 21691, 21696; Life of Malchus, 31122), but
  for the house that was struck the letters say "our house". `attack-416` and `paula-younger` both
  now say the women told Innocent. Consistent.
- 6, Paula. `hal.figure.paula` `dates.floruit` "Bethlehem 386-404" is eighteen years against Ep. 108
  sec. 35's "twenty years at Bethlehem" (22233-22239). Code-like field; for the lead.
- 7, Bethlehem's people. `day-at-monastery` speaks only of "the unnamed members"; Ep. 138 names the
  deacon Alentius (28543). Consistent.
- 9, Rufinus. `figure.rufinus` says "old friend". `dates.floruit` keeps "close friend from their
  student days"; code-like field, for the lead.
- 10, the dream. `ciceronian-dream` now has one enemy, the oath treated as sworn, and Jerome's "a
  mere dream" in the loci. Consistent with Rufinus II.6-8 and Jerome's Apology I.30-31.
- 11, the women's words. `attack-416` "I cannot give you their own words"; `paula-younger` "told".
  Consistent.
- 13, names. "senator" for Pammachius stands on Rufinus I.1 (46472). "Pammachius the monk" is gone
  from the spoken field.

## For the project lead

- Possible widenings: Augustine, De Gestis Pelagii ch. 66 (npnf105 10582-10590) for the Pelagian
  link, the burning and one death at Bethlehem; Ep. 66 (npnf206 15337) for "the monk Pammachius";
  Ep. 70 for the critic of Jerome's classical quotations; Palladius ch. 46 (palladius file line 501)
  for Rufinus on the Mount of Olives.
- Code-like fields now out of step with corrected spoken fields: `hal.figure.pammachius`
  `dates.floruit` ("monk's profession"; "most consequential defenses", a ranking);
  `hal.figure.paula` `dates.floruit` ("Bethlehem 386-404" against "twenty years");
  `hal.figure.rufinus` `dates.floruit` ("from their student days"; Mount of Olives);
  `hal.figure.paula-younger` `dates.born` (403 is the Ep. 107 headnote).
- `modern_contrast` template "This world''s own record frames it differently" (every story).
- The two unchanged figures (`paula`, `rufinus`) still carry build-note bodies; the empty-body rule
  covers only changed records.

## For the build thread: same fault elsewhere

- The `modern_contrast` template phrase "This world''s own record frames it differently" stands in
  every hal story, per the attack-416 and day-at-monastery notes.

## What was searched

- `git diff 3a71d46a bbdb13a8` for all six changed records; both unchanged records read whole.
- npnf206 (`cic/texts/npnf206_jerome-principal-works.xml`): Ep. 22 sec. 30 (6458-6512); Ep. 57
  (13155-13780); Ep. 77 sec. 10 (17685-17720); Ep. 108 secs. 4, 14, 20, 31, 35 and a search of the
  whole letter (20791-22241) for "monaster", "debt", "money", "build"; Epp. 135-139 with div starts
  (28387-28605); Life of Hilarion headnote and sec. 1 (30083-30110); Life of Malchus whole
  (31100-31402).
- npnf203 (`cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`): div starts vi.x, vi.xi,
  vi.xii, vi.xiii; Rufinus's Apology I.1 (46462-46474), II.6-8 (49060-49180), II.42-44
  (50520-50765); Jerome's Apology heading and summary (50868-50960), I.3 (51130-51146), I.6
  (51278-51288), I.30-31 (52440-52560); every "Pammachius" in vi.xi and vi.xii.
- npnf101 Ep. 202 (54130-54200); npnf101 after line 30000 for "burn", "monaster".
- npnf211 Sulpitius Dialogue I.8-9 (2875-2980).
- Source records: `hal.source.rufinus-apology`, `jerome-apology-rufinus`, `jerome-ep57`,
  `jerome-ep77`, `attack-letters-416`, `sulpitius-dialogues`, `augustine-letters`,
  `jerome-augustine-letters`, `augustine-city-of-god`, `rufinus-prologue-de-principiis`.
- License values of every hal entry for `hal.source.rufinus-apology`.
- `engine/m1/spoken_fields.py` for the story and figure spoken fields.
- Record-talk, "modern", and "scholars" in the spoken fields of all six changed records.
- Current hal records for "burn", "monasteries", "wrote to Innocent", "their letter" (consistency).

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
