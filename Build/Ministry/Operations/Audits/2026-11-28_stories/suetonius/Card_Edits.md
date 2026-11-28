# Card edits: Suetonius

Card file: `suetonius.card.json`. Checked with `tools/validate-census.mjs` on a scratch census copy outside the repository, with the entry's `longDescription` set to the final brief. The only card errors left are the ones the role leaves to release: `secondReading` on the three quotations of six words or more, and the three lines of `tools/quote_renderings.json` that release replaces.

## New

1. `quotationOriginals[0]`, Claudius 25.4. Old `modern`: "He drove out of Rome the Jewish people who kept rioting at the urging of Chrestus." New: the brief's "He drove from Rome the Jewish people, who were constantly making disturbances at the urging of Chrestus." Latin SL 25843-25844 and Rolfe SL 25907-25909 re-read; `secondReading` removed (release sets it).
2. `quotationOriginals[1]`, Nero 16.2. Old `modern`: "...a kind of people holding a new and harmful superstition." New: the brief's "...a kind of people given to a new and wicked cult." Latin SL 28458-28460 and Rolfe SL 28523-28525 re-read. `uncertain` now says the English cult for superstitio and wicked for maleficae; the Nero-as-subject note kept. `secondReading` ("same") removed, since the rendering changed.
3. `quotationOriginals[2]`, Nero 19.3, new: the brief's four sentences. Latin SL 28653-28656; Rolfe SL 28700-28704 (his stray full stop after "deserving of" is the print's own). No `secondReading`.
4. `quotationOriginals`: five entries dropped, since the brief no longer quotes them: Tertullian "Chrestians" (3 words) and "Christian", Lactantius "Chrestus" and "the anointed one", and Tertullian's long sentence (To the Nations 1.3).
5. `briefSources`: Tertullian, Apology 3 (the brief's "the name they hated", TA 1714-1716), Jerome, Lives of Illustrious Men preface (the brief's Jerome, JE 38773-38785), and Ruinart, Acta martyrum (the brief's Ruinart) added; Lactantius removed (not in the brief); Tertullian "To the Nations 1.3, On the Shows 5 and On the Soul 44" cut to "To the Nations 1.3".
6. `briefReferences`: Claudius reference now covers the Druids (SL 25849-25852) and drops the German envoys; Nero reference adds the stage actors and notes the brief's "cook-shops" for Rolfe's taverns; Otho/Domitian reference replaced by Nero 57.2; Tertullian reference gains Apology 3 and loses On the Shows and On the Soul; Lactantius reference removed; Jerome and Ruinart references added.
7. `timeline`: new line, Claudius abolishes the religion of the Druids (SL 25849-25852); new line, the stage actors and their fan clubs banished (SL 28462-28463); the Jerome line's `when` now "In the fourteenth year of the emperor Theodosius, about 392", with a note on how the year is counted (the brief's date; the 379 start is Widely Accepted, not in a held file).

## Clearly wrong or contradicted by the brief

1. `knownFor`. Old: `A Roman biographer of the emperors, who notes that Claudius expelled Jewish people stirred up by "Chrestus" and that Nero punished the Christians.` New: `A Roman biographer of the emperors, who notes in one line that Claudius drove the Jewish people from Rome for rioting at the urging of Chrestus, and in another that punishments were laid on the Christians under Nero. He does not say who Chrestus was.` Why: quotation marks around a word with no entry; "stirred up" is not in the Latin (SL 25843-25844); Part 1 asks that Chrestus be explained.
2. `uncertain`, "Superstition." Old: "Suetonius calls the Christians' faith a new and harmful superstition, his word for a religion he despised. In his life of Claudius, the Druids' rite in Gaul is a religion." New: the item retitled "The word cult", giving the Latin superstitio, Rolfe's superstition, the brief's cult and why, and that he gives no reason beyond "new and wicked"; the Druids sentence kept. Why: "a religion he despised" is a view no held line gives (SL 28458-28460); the brief says cult.
3. `timeline`, Nero 16.2 line. Old: "...a kind of people holding a new and harmful superstition, his word for a religion he despised." New: "...a kind of people given to a new and wicked cult." Same reason as 2.

## The standard

1. Fields put in the layout's order: otherNames, label, shortDescription, knownFor, datesNote, placeNote, role, briefSources, timeline, keyWorks, legacy, uncertain, sources, briefReferences, quotationOriginals. No words changed by the move.
2. No `briefLength`; no `secondReading` on quotations of six words or more; no quotation marks in card prose except where a source's own words stand (Rolfe's and Thomson-Forester's words in the `uncertain` of quotations 1 and 2).
3. `modernWorks`: the entry's list already holds Rolfe, Thomson-Forester, Oehler, Mommsen and Schanz, the modern works the outline used; none sits under the card's `sources`. No change.

## Entry fields

1. `teaser`. Old: `A Roman biographer of the emperors, who notes that Claudius expelled Jewish people stirred up by "Chrestus" and that Nero punished the Christians.` New: `A Roman biographer of the emperors whose two one-line notes, on the Jewish people driven from Rome under Claudius and on punishments laid on the Christians under Nero, were each one item in a list of an emperor's acts.` Why: the quoted word has no entry; "stirred up" is not held; the new sentence says only what the card's `knownFor` and the brief say.
2. `longDescription`: replace with the final brief (release does this).
3. `modernWorks`, `why`, `relationsSummary`: no change (the entry has no `why` or `relationsSummary`).

## Not found, left in place

1. Legacy: "He never cites the line on the Christians" (Tertullian). The sheet holds two citations (T2) and no search of the rest of his works.
2. `uncertain`, "Driven out, or barred from meeting": Dio's Greek is held only in a badly damaged print (Mirbt line 2512 does not read clearly); the card already says so.
3. Legacy and timeline: "About 725" for Bede's chronicle rests on Mommsen's introduction (BC 18684, 18965), not on a line of Bede's.
4. Timeline, Lactantius "Date unknown" and the Hadrian note: unchanged and not re-read.

Held and re-read: knownFor's Latin (SL 25843-25844), Nero 16.2 and 19.3 (SL 28458-28460, 28653-28656), Druids (SL 25849-25852), actors (SL 28462-28463), Acts 18:2 and Apology 3 ("the name you hate", TA 1714-1716), Jerome preface (JE 38773-38785), Spartianus (SHK 6074-6076), "names the Christians only once" (SL index line 48361, no other Latin hit), "On Illustrious Men ... fragments" (SL 354).

## Recall and fix (Mark, 2026-11-28, "recall and fix")

A named change order for this story alone. The brief no longer tells the monk's argument or "where one of his lines stood" (`suetonius.brief.v3.txt` is the brief before the cuts). Card change: the `briefReferences` entry that began "Ruinart, Acta martyrum, preface: the answer to Henry Dodwell's dissertation on the fewness of martyrs, printed at Oxford in 1684; Suetonius names no fire beside the Christians; the written order against the Christians that Ruinart judges Nero must have issued." is removed. `modernWorks` is left as it is. Not changed, since the ruling named only this entry: the `timeline` group on Ruinart, the Ruinart lines in `legacy.remembered`, `briefSources`, and the `sources.about` entry still carry the monk's argument.

### Recall and fix, second step (Mark, 2026-11-28: "apply, and clear the card's Ruinart items too")

Brief: the last paragraph's "The next item in Suetonius's list follows at once:" became "The next item in Suetonius's list, after the Christians' punishment, follows at once:", word for word from `Final_Check_Recall.md`. Card, Ruinart's argument cleared: `briefSources` entry "Acta martyrum, preface, 1859 reprint" (Ruinart); the `timeline` group "A monk reads both lines against a scholar" (four lines); the third item of `legacy.remembered` ("Thierry Ruinart, a monk of Saint-Germain-des-Prés who died in 1709, used both lines ..."); and the `sources.about` entry for Ruinart. Nothing else on the card names him.
