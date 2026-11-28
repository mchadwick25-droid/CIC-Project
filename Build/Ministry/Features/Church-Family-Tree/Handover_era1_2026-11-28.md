# Church Family Tree, era 1: manager handover, 2026-11-28

From "CFT project manager: era 1 (2)" (session_01JMNsSEFT3XBAJcDh8uPC1s) to "era 1 (3)". The kit is now the one on `main` after PR #1857 (Decision-Log "2026-11-28 — Brief kit change order: the editor's review, two equal gates, length by the record, fewer hands (Mark)").

## Merged today

- #1854: kit date rule (worked-out dates).
- #1855 (211c0146): card sweep: Origen and 19 changes on 15 cards. Open-Gaps 452: the 18 cards dated by a named editor.
- #1856 (05e5fe51): Tertullian; House Church Corinth fix; timeline period layout CSS; Suetonius `regions` ["Mediterranean"]. Open-Gaps 453–456. Mark has not yet confirmed the site by eye.

## Open items

1. **Bardaisan of Edessa.** Branch `claude/cft-story-bardaisan` @79dcc0e0, folder `Build/Ministry/Operations/Audits/2026-11-28_stories/bardaisan-of-edessa/`. All steps done, 773 words. Approved by Mark and held to merge in one PR with Justin ("wait to ship with justin"). Release work (census, card, rebuild, Decision-Log entries for the rulings below, cost) is not done. Story cost about $23.3 over three sessions. Mark's page (shows the brief before the ending change): https://claude.ai/artifact/3ncJ78kw3KPSFPZkoZUAVM
2. **Justin Martyr.** Branch `claude/cft-story-justin` @c7f76ef6, folder `Build/Ministry/Operations/Audits/2026-11-28_stories/justin-martyr/`. Step 1 only (Source_Sheet, Outline, Excerpts, README, one word count), done on the old kit. Waiting on Mark: the heart and length. The thread offered (a) about 4:20, up to 675 words; (b) about 5:15, up to 800, this story only; (c) about 4:00, 600 words. Its count: about 650 words planned against about 846 by an independent count. Thread session_01JMNsSB5TSsR79v5JAoQnSx, stopped, not archived.
3. **Clement rework.** Branch `claude/cft-rework-clement` @cc243108, unmerged, set aside under Mark's ruling that C-or-better stories wait until every D and F is done.
4. **Owed to Mark:** approval and a capped run to re-record the House Church brief; the kit shape for traditions known only through opponents or their own writings (his 25 Nov ask); a possible change order on the 18 cards in Open-Gaps 452; a check of the site after #1856.

## Rulings for one story alone

- Bardaisan (2026-11-28): length "Allow about 5:15 (Recommended)", up to about 790 words, this story only. Grade C: "Sign off and fix the blind faults only". Blind fault 1, the reception previewed then told: "Keep the sentence (Recommended)", fault recorded as ruled by Mark. Blind fault 3, names: "Keep Philip". Fault 2, the ending, fixed: closes on Jerome's question about the Syriac; Opus check PASS (`Ending_Check.md`).
- Tertullian (2026-11-28): about 5:15, up to about 800 words, this story only (released).
- Ebionites: stays live under Mark's 25 Nov "leave it".
- The nine at C or better (Clement, Tatian, Pamphilus, Tacitus, Valentinus, Hippolytus, Anatolius, Origen, Lactantius) wait until the D and F list is done.

## Next stories, era 1 order

1. Justin Martyr (started, see above).
2. Suetonius (whole-text D).
3. Methodius (whole-text D; live text stays until rebuilt).
4. Antiochene church, third century (whole-text D).
5. Valentinian/Gnostic, Anatolian, Palestinian (old short texts, D). First check whether the sources hold more than the live text uses; if not, tell Mark the text is limited by the record.
6. The thin traditions: Danubian Latin, Modalist Monarchianism, Bardaisanite (Open-Gaps 417, 437), with their cards.
7. The era 1 brief, revised to option b.
8. Then the nine at C or better, then the tools cleanup in Open-Gaps.

## Cards not yet in the new layout

Irenaeus, Hermas, Pliny, Marcion, Bardaisan (in its release), Justin, Polycrates, Dionysius, Novatian, Antiochene, Palestinian, Roman, Danubian, Modalist, Bardaisanite. The Councils of 251 card is in the new layout: council cards sit under `council`, not `card`, in the census.

## Notes

- Every story thread this week passed its 150,000-token handover line and some their cost caps; set caps and the line as hard limits.
- `cft-website/privacy.html` belongs to Mark's privacy thread (session_01JMNsSDibuFQwZAcm3EqDeL); leave it.
- The container proxy cannot fetch churchfamilytree.com; Mark checks pages by eye.
