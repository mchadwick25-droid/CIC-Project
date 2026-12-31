# Conversation Chooser — the card hand on the landing page

**Charter (Mark, 2026-10-19):** research and design a new way to choose a conversation on the landing page, modelled on the Google Arts and Culture front page: cards of portraits and names that sit like a hand of cards, scrolled and selected. Each world is a card. The front shows the picture and the intro line. The card turns for the next level. From a card, start an interview with one Representative or seat it at a table. Two or three seated cards open the multi-voice table. Cards are colour-coded by era.

**Status:** design converged 2026-10-19 (Mark: "Converged, write the build plan"). Nothing built. `Build-Plan.md` is for the build thread.

## What is in this folder

| File | What it is |
|---|---|
| `Decision-Log.md` | Dated decisions, in Mark's words where he gave them, with the reasoning. |
| `Build-Plan.md` | Deliverable 4: the files that change, in order, with checks. |
| `Research/Research-Plan.md` | Deliverable 1: questions first, criteria, systems, how each was opened. |
| `Research/Comparison-Grid.md` | Deliverable 2: fourteen systems, labelled by how they were seen, with evidence against and the gaps. |
| `Research/harness/open.mjs` | The browser harness that opened sites: desktop and phone shots, reduced motion, keyboard tab order, horizontal scrollers. |
| `Prototype/chooser-directions.template.html` | Deliverable 3, the three-direction prototype, as a template. `Prototype/README.md` says how to rebuild it with the portrait thumbnails. |

Artifacts shown to Mark (private pages): research plan `https://claude.ai/artifact/HzrgjJunooHwsMXaqWwVX2`; comparison grid `https://claude.ai/artifact/PLbWFDty3LibDKNv6TQZ27`; prototype `https://claude.ai/artifact/Npf19NpmiF9hKsPKcsj5ah`.

## What binds this feature

- CLAUDE.md, "Trust and source fidelity" and "Accessible and rigorous": every word on a card traces to the world's records and is written for the participant. The eleven intro lines are drafts under their own review; Donatism's card is provisional.
- CLAUDE.md, "Safety": every path lands on the existing talk page, so the room's welcome, disclosure and the Facilitator's safety handling are unchanged.
- Pilot feedback Theme D (`Build/Ministry/Operations/Pilot-Feedback/Pilot_Feedback_Decisions.md`): a clean landing page, a rotating few, not everything on the first page.
- Website V2 briefs 05 and 06 (`Build/Ministry/Features/Website-V2/Research/`): one action per face; a contained row, never a takeover.
