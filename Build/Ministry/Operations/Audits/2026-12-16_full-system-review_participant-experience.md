# Full-system review, 2026-12-16: participant experience and accessibility

One of five parallel reviews Mark asked for on 2026-12-16. This one takes the view of the person using the product: the public site (`cic-website/`) and the conversation app (`cic-poc/frontend/`). It starts from the close-out sheet (`2026-12-15_october-review-close-out.md`) and does not repeat what that sheet records.

**Status line.** This review has no blocking finding. Its High findings are one reviewer's claims. Each needs independent re-confirmation before it is treated as settled (CLAUDE.md, "Governance vocabulary and closure").

## 1. Scope and method

**Commits.** `main` = `45252e700` (merge of PR #1997). Line numbers cite that commit; another session has since edited the working copy of `cic-website/index.html`. `live` = `03937ba75`. Between them, none of the files this review cites differs except the data files. `world-census.json` is 12.7 MB on `main` and 8.8 MB on `live`. The app source (`cic-poc/frontend/`) is identical on both. So every finding below holds on `live` too, unless it says otherwise.

**What I rendered.**
- The site, served from the repo by a small local server that gzips text, as Cloudflare would. Brotli would be about 12% smaller.
- The Family Tree site (`cft-website/`) the same way, for the pages where the two sites link.
- The app, built in a scratch copy with the production flags (`VITE_DEEPER_ENABLED=on`, per `render.yaml:219-220`), served with `vite preview` on port 5173. `talk.html` frames it from there.
- Headless Chromium through Playwright, at phone 390×844, tablet 820×1180 and desktop 1440×900.

**The mock.** Every `/api` call was answered inside the browser. No engine, model or paid service was called. The world list is the real one: I generated it offline with `engine.api.wiring.list_worlds(require_admitted=True)` after `python -m engine.m2.cli restore`. It lists 11 worlds. The door turn uses the real `DOOR` text (`engine/m4/facilitator_turns.py:85-91`). The limit turn uses the real cap text (`:379`) and the real `no_code` note (`engine/deeper/ops/go-deeper.yaml:67`). The voice reply is my own placeholder, marked "MOCK REPLY".

**Pages and states.**
- Site, all three widths: `index`, `traditions/alexandria-catechetical`, `table`, `go-deeper`, `go-deeper-return`, `privacy`, `terms`, `about`, `support`, `whats-next`, `pilot`, `pilot-feedback`, `story`, `license`.
- Family Tree, all three widths: `index`, `tree/alexandria-catechetical`.
- App, all three widths, inside `talk.html`: door turn, one reply, limit reached, Table of three, a 503 and a network failure at session start, a 502 and a network failure on a message, a 503 on the world list. Also the app opened directly at its own address, as a pilot invitee arrives.

**Checks run.**
- axe-core 4.14.1, tags wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa and best-practice, on the page and inside the app frame.
- My own DOM measures: sideways overflow, visible text under 14 px, targets under 24 px, `main` and `h1` count, live regions.
- Bytes transferred per page (Playwright `request.sizes()`).
- Time to first card on the landing page, under three profiles at phone width:
  - "Slow 4G": 1.6 Mbit/s down, 150 ms round trip, CPU slowed 4×.
  - "Good 4G": 9 Mbit/s, 40 ms, CPU 4×.
  - Unthrottled.
- Focus after sending, traced every 500 ms.
- A Tab walk on the landing page, and reduced motion.
- Readability with the repo's own scorer (`engine.m1.gates.fk_grade`, `fre_score`), on `<main>` paragraph and list text of 15 pages, the 11 card intros and 7 app strings.
- `npm ci`, `npm run build` (succeeds), `npx vitest run`: 376 of 376 pass, in 46 files. `npm run lint` still fails: there is no ESLint config.

**Not checked, and why.**
- Real phones, real Safari, real screen readers. I have only headless Chromium. October's R4 still stands.
- Real conversations and the engine's real reply timing. CLAUDE.md's metered-spend rule rules them out. Times below exclude the engine's own cold start.
- The safety turn's on-screen treatment. Safety is settled (CLAUDE.md).
- Whether `VITE_ACCOUNTS_ENABLED` is set on Render. Only the dashboard shows it (see M4).
- axe "needs review" items (text over images). Not checked by hand.

Screenshots and scripts are in the session scratchpad, not the repo.

## 2. Done, with evidence

- **Focus now returns to the message box after a reply.** The trace shows the box disabled for about 4 seconds while the reply is revealed. Then focus lands back in it, both framed and direct (`ChatInput.tsx:60-68`). The box has its name, "Ask Theon" (`ChatInput.tsx:104`). This confirms the close-out's partial fix of October R3.
- **Most of the site passes axe cleanly.** Eleven of the fourteen site pages show 0 violations at all three widths. The narration "Play" name mismatch (October R13, 27 nodes) is gone from every CiC page.
- **No site page scrolls sideways** at 390, 820 or 1440 px.
- **The landing chooser still works by keyboard and honors reduced motion.**
  - Tab order: skip link, header links, search, then each card's Talk, Table and face, then the arrows.
  - Every stop shows a focus ring.
  - With reduced motion, the hand becomes the list (`chooser is-list`) and no animation runs.
- **The conversation page itself is light and fast.** `talk.html` with the app transfers 272 KB. The door turn appears in 2.1 s on Slow 4G and 1.2 s on Good 4G. The app hosts its own fonts (`@fontsource`), so a conversation calls no third party.
- **Errors inside a conversation are kind, and they are announced.** Examples: "The voice couldn't be reached just now. Give it a moment, then send again." and "That message didn't go through - check your connection and try again." Both render in `role="alert"`, and focus stays in the message box.
- **The plain-language pages hold the target.** Privacy scores FK 5.4 / reading ease 77.7. Terms: 6.7 / 68.7. Go Deeper: 5.8 / 70.7. License: 6.0 / 72.0. Pilot: 3.5 / 85.3. The Alexandria tradition page: 7.2 / 66.0. The door turn: 4.5 / 73.8.
- **The front-end test suite grew** from 326 to 376 tests, all passing.

## 3. Changed since the close-out sheet

| ID (close-out) | Status there | Status now | Evidence |
|---|---|---|---|
| Participant R1, remainder | Privacy still says "You can buy more tokens" | **Wider than recorded.** Four surfaces promise buying. See H1. | `privacy.html:88`, `index.html:258`, `go-deeper.html:77`, `deeperCopy.ts:3` |
| Participant R3 | Partly fixed | Partly fixed, confirmed. Refocus works. axe still reports `landmark-one-main` and `page-has-heading-one` on the door, reply, limit, error and Table states at all three widths. The only landmark is `role="log"`. | axe runs above |
| Participant R4 | Open | Open. No device or screen-reader session is recorded. | — |
| Participant R5 | Open, worse | **Open, measured.** Details below. | `chooser.js:537-541`, `_headers:13-14`, `index.html:150` |

**R5 in numbers.** These figures were measured at phone width, with gzip.
- The landing page transfers **6.9 MB**: 3.38 MB of census JSON and 3.47 MB of full-size PNG portraits. Donatism's alone is 909 KB.
- **Cards appear after 27.8 s on Slow 4G**, and the first portrait after 36.9 s. On Good 4G it is 7.5 s and 9.3 s. Even with an instant network, a 4× slower CPU takes 6.1 s, because the phone must unpack and parse 12.7 MB.
- Until then, the visitor sees a heading, a search box and **760 px of empty dark space**. There is no loading text, because `[data-chooser]:not([data-ready])` only reserves `min-height:90vh` (`index.html:150`).
- The chooser uses about 1% of the file. It reads `eras` and the 11 built movements (`chooser.js:30-70`). That subset is 96 KB, or 31 KB gzipped. The other 99% is cards, stories, timelines and edges for the Family Tree.
- `_headers:13-14` sets `Cache-Control: no-store` on `/data/*`. So a returning visitor downloads the 3.4 MB again on every visit.
- Card faces still use the full PNG (`chooser.js:180`). Only the tray uses the 3 KB thumbnail (`:441`).
- `live` is the same pattern: its census is 2.38 MB gzipped.

**October's medium and low items.** The close-out swept only blocking and high items. Here is where October's medium and low participant items stand:

| Oct ID | Now | Evidence |
|---|---|---|
| R6 tokens not questions | Open | The ribbon says "500 tokens left". The panel still gives "20 to 25 for each question" (`deeperCopy.ts:4`). The actions are still small underlined links. |
| R7 text under 14 px | Open, worse | 64 of 104 `font-size` rules in `app.css` are under 14 px (October: 55 of 93). Rendered sizes: speaker labels 11.5 px, the AI line 13 px, the portrait era band 6.5 px. Site navigation: 13.6 px. |
| R8 failure drops to an old chooser | Open; raised to High | See H2. |
| R9 feedback button has no name | Open | axe `button-name` (critical) on `#feedback-toggle` at phone and tablet (`index.html:225`). |
| R10 pages above the reading target | Open; What's Next worse | About 9.5 / 48.7. Support 9.0 / 51.2. What's Next 13.5 / 39.2 (October 11.8 / 43). Six of 11 card intros are under reading ease 60; Albina's is still 11.7 / 32.5. |
| R11 AI notice far from choosing | Ruled; unchanged | `index.html:306` sits 8,972 px down on a phone, below the giving section at 7,035 px. The close-out lists this as question 6. |
| R12 "world" in app strings | Open | `Conversation.tsx:184`, `TableRoom.tsx:230`, `Launch.tsx:108`. Raw "No active session" at `useConversation.ts:135`. |
| R13 Play name mismatch | Fixed | No axe hit on any CiC page. |
| R14 heading skip | Open | `h4` with no `h3` on the tradition page's story entries. |
| R15 two bars in `talk.html` on phone | Open | "Build a Table" is still cut off at the right edge. See L2. |
| R16 atlas on phone | Moved | The atlas now lives on the Family Tree site. That is outside this lens. |
| R17 monthly-bound line | Unchanged | This line carries the redirect. It is safety-adjacent, so it is noted only. |

## 4. New risks, ranked

### Blocking

None.

### High

**H1. The site and app promise buying, but nothing is for sale. The out-of-tokens moment leads nowhere.**
- **Evidence.**
  - Ruling 80 suspended buying. The buy page's slots are empty and the page says "Codes are not on sale yet." (`go-deeper.html:109`).
  - Yet the same page opens with "Pick a pack, pay on Stripe, and come straight back." (`:77`). Its next section is headed "Pay, and carry on" (`:116`). Its fine print says "By paying you confirm…" (`:106`).
  - The landing page says "Free to start. Add more any time." (`index.html:258`).
  - The app's panel says "Add more any time. Your conversation stays open." (`deeperCopy.ts:3`).
  - Privacy says "You can buy more tokens." (`privacy.html:88`). The close-out recorded only this one.
  - In the mocked limit state, the panel offers "Get more conversations". It calls `getCodeUrl()` (`lib/deeper.ts:263`), which goes to `go-deeper.html` or to the site drawer that frames the same panel. The way out is a code that cannot be bought, or a gift.
  - `live` is the same.
- **Failure scenario.** A pilot user spends the 550 free tokens in one evening. They tap "Get more conversations". They read "Pick a pack, pay on Stripe," then "Codes are not on sale yet." Nothing tells them the free tokens return in 30 days. They decide the site is broken, or that it is quietly asking for money.
- **Smallest fix.** One wording pass across the four surfaces, while ruling 80 stands:
  - Drop "Add more any time" and "Pick a pack".
  - In the limit panel, say plainly when the free tokens come back.
  - Keep "I have a code" for pilot codes.
  - The wording is Mark's call (Q1).

**H2. Any start failure, and every pilot invitation, lands on the app's older Launch screen, which is not ready for participants.**
- **Evidence.**
  - When a session cannot start, `App.tsx:235` sets the screen to `launch`, even inside `talk.html`. A 503 or a network failure in the mock showed that screen at all three widths.
  - The whole page scrolls sideways. The document is 1,715 to 2,365 px wide (`scrollTo(800,0)` works at 390 px).
  - The 503 message promises "try again in a moment". Its comment says it is marked recoverable so that a retry is offered (`api.ts:59-64`). But Launch shows no retry button, only the alert.
  - When the world list fails, the pairing rows fall back to raw keys, "alx · desert" and "pahc · ijc" (`Launch.tsx:120`). The only text is "Could not load the traditions." (`useWorlds.ts:55`). There is no retry.
  - The screen's subtitle is a design note, not participant copy: "The mark is a table; the opening is the way in — and it never closes." (`ArrivingLockup.tsx:55`).
  - It also differs from the landing cards it replaces:
    - "Begin the Interview" where the cards say "Talk";
    - round portraits, not cards;
    - "gives back more than one world at a time".
  - **New since October:** pilot invitees are sent straight here. `pilot.js:16` and `:31` build `https://app.churchinconversation.com/#cic-pilot=…`. `go-deeper-config.js:7` has `pilot: true`. Opened directly at 390 px, this screen is 2,755 px wide.
  - October rated the fallback Medium (R8). It is now the first screen of the pilot path, so this review raises it to High.
- **Failure scenario.**
  - A pastor taps a pilot link on a phone. They meet a screen unlike the site they were shown. It slides sideways under their thumb, and its first line explains a logo.
  - Separately, a cold start on Render gives a 503. The person tapped "Talk" on Chloe, and now sees a red box over a second chooser with no "Try again".
- **Smallest fix.**
  - When framed, show the error in the conversation shell with "Try again" and "Back to the cards". Never fall back to Launch.
  - Send pilot joins to `talk.html` or the landing page, not the bare app.
  - Fix the Launch row overflow, and replace the lockup line, for anyone who still reaches it.

### Medium

**M1. Family Tree and Conversation do not hand off to each other, and they name and date the same tradition differently.**
- **Evidence.**
  - The landing page's fallback says the Tree lets you "start a conversation from there" (`index.html:254`). The atlas section says some traditions are "fully built, with a voice you can talk to" (`index.html:274`).
  - But no `cft-website` page links to `talk.html` or names a Representative. The Tree's Alexandria page links to Church in Conversation only from its footer, to the home page.
  - The same Alexandria card shows "c. 180 to 4th c." in its band and "(c. 150–400 CE)" in its intro, one line apart. The house-church card does the same: "late 1st to late 2nd c." against "70–200 CE".
  - The Tree calls it "Alexandrian Catechetical / Christian-Platonist Tradition". The app calls it "Alexandrian Christianity". The site's ijc band says 451, while the app's window now ends at 452.
  - Date styles mix "c. 311-439 CE" with "c. 320–430 CE".
- **Failure scenario.** A reader explores Alexandria on the Tree and wants to ask Theon a question. There is no button. On the home page they meet two different date ranges on one card.
- **Smallest fix.**
  - Add a "Talk with Theon" link on each built tradition's Tree page.
  - Drive the card band and the intro's dates from one field.
  - The Family Tree reviewer should confirm this from their side.

**M2. The privacy page leaves out Google Fonts, which every site page loads.**
- **Evidence.**
  - Pages link `fonts.googleapis.com` (for example `privacy.html:18-20`). So each visit sends the visitor's address to Google.
  - The privacy page names Render and Cloudflare (`privacy.html:184`) but not Google.
  - The app already self-hosts the same fonts. `talk.html` loads none, so its bars fall back to a system font (L2).
  - `live` is the same.
- **Failure scenario.** A careful reader, or a regulator in a country that has ruled on Google Fonts, finds an unlisted third party on the page that promises to list them.
- **Smallest fix.** Self-host the two families on the site, as the app does. This also removes a render-blocking third-party request.

**M3. "What's Next" is public, out of date and hard to read.**
- **Evidence.**
  - It says Donatism is "in development" and that seven traditions are live (`whats-next.html:79-85`).
  - It says the Reformation traditions are not chosen yet (`:90`). In fact eleven are live, including Donatism, Wittenberg, and Zurich and Geneva.
  - It keeps the jargon October flagged: "single-mode Representative" (`:74`).
  - It scores FK 13.5 / reading ease 39.2.
  - No page links to it and the sitemap omits it, but it has no `noindex`, so search can still surface it.
  - `live` is the same.
- **Failure scenario.** A funder searches the project and reads that two live traditions are "in development".
- **Smallest fix.** Retire the page to `Archive/` with a redirect, or rewrite it to the target. That is Mark's call as content owner.

**M4. Possible mismatch: the site describes accounts the app may not offer.**
- **Evidence.**
  - `go-deeper-config.js:6` has `accounts: true`. That reveals the privacy page's sign-in sections, including "You can also sign in with Google or Apple" (`privacy.html:121`), through `privacy-go-deeper.js:22-26`.
  - The handoff `2026-10-27_accounts-and-coupons-to-live.md:50` says three switches must be set together. One is `VITE_ACCOUNTS_ENABLED=on` in the Docker build.
  - `render.yaml` does not set it, and `engine/Dockerfile:52` defaults it to empty.
  - Not verified: the dashboard may set it.
- **Smallest fix.** Mark checks one value on Render. If it is unset, put `accounts` back to `false` on the site, or add the key to `render.yaml`.

**M5. Nothing automated guards the participant surfaces.**
- **Evidence.**
  - CI runs the app's vitest suite (`.github/workflows/ci.yml:1231-1250`).
  - Nothing runs axe, a page-weight budget or a reading-level check on `cic-website/` or the app's screens. Lint cannot run.
  - So the census grew from 3.4 MB to 12.7 MB, and small-text rules from 55 to 64, with every check green.
- **Failure scenario.** The next census release adds another 3 MB. No one notices until a pilot user says the page is blank.
- **Smallest fix.** One CI job with three checks:
  - fail if the landing page's first-load data exceeds a set budget;
  - run axe on the landing page and the framed app's door state;
  - add an ESLint config so `npm run lint` runs.

### Low

- **L1. The 503 message is hard to read and blames the records.** "This Christian tradition's records are briefly unavailable" scores 11.7 / 32.5 (`api.ts:64`). The usual cause is a server cold start, not the records. A suggestion: "We couldn't open the conversation just now. Try again in a moment."
- **L2. `talk.html`'s two bars use a fallback font and cut off a link.** The page names Alegreya Sans but never loads it, so the bars render in a system font unlike every other page. On a phone, "Build a Table" is cut off. This is October R15, still open.
- **L3. The Table screen keeps both site bars after the first question.** The interview screen hides them once a conversation starts (`App.tsx:269-273`). The Table does not, so on a phone about 150 px stays above the seats.
- **L4. After an instant reply, the message box stays disabled for about 4 seconds** while the sentences are revealed. A fast typist sends nothing during that time. This may be intended. Worth a look on a real phone.

## 5. The robustness question

**Would an outside product designer see this as robust, clean and well-made, and what would change their mind?**

**Short answer.** The conversation room would impress them. The doors into it would not yet. Three things stand between the two: a landing page that is blank for half a minute on a phone, copy that promises purchases that do not exist, and failure and pilot paths that drop people onto an older, unfinished screen.

**Their first hour.**
1. **On a laptop, the first minute is strong.** The hand of cards is distinctive and calm. It is keyboard-complete and motion-safe. Each card names a person, a place and dates, in the tradition's own flavor. A designer would see craft and a point of view.
2. **On a phone, the first minute is weak.** On ordinary mobile data the heading and search box sit above 760 px of nothing for 8 to 28 seconds. The page pulls 6.9 MB to show eleven cards. A designer would open the network tab within a minute and find 3.4 MB of Family Tree data feeding a chooser that uses 31 KB. That one discovery colors everything after it.
3. **Inside a conversation, the room is quiet and serious.** The door turn is short and plain (FK 4.5). Errors are kind and announced to screen readers. The page is 272 KB. This is the best-made surface in the product.
4. **Then they test the edges, because designers do.** They run out of tokens and are told to "pick a pack" on a page that says nothing is for sale. They throttle the network or kill the server and land on a second chooser that slides sideways and explains its logo. They follow the pilot link and land on that same screen. Each of these says "unfinished", even though the core is finished.
5. **They look for evidence of discipline.** They find 376 front-end tests and a design record tied to Mark's words. That impresses. They find no accessibility or weight check in CI, no lint, and no real-device test since October. That undercuts it. Measured regressions (page weight, small text) went through green builds.

**What impresses.**
- The card chooser and the conversation room: a clear identity, not a template.
- Accessibility designed in from Mark's own needs: the keyboard, the list view, reduced motion, named controls.
- Plain-language legal and buying pages at grade 5 to 7.
- Kind error and waiting copy that never blames the person.

**What undermines confidence.**
- The landing page's weight and blank wait on a phone.
- Copy that contradicts the product's own state (buying, What's Next, dates).
- A second, older chooser that participants still reach.
- No automated guard on the participant surfaces.

**Ranked fixes that would make strength visible.**
1. Give the chooser its own small data file: the 11 built worlds plus the eras, about 31 KB. Load the full census only for search. Stop `no-store` on that file. Use card-sized WebP portraits (R5).
2. Put one plain line about the 30-day refill wherever buying is promised, and remove the buying promises while ruling 80 stands (H1).
3. Never show Launch to a participant. Give framed failures a retry in the conversation shell, and route pilot joins through the site (H2).
4. Add one CI job: a weight budget, axe on two screens, and lint (M5).
5. Run the 30-minute device session on an iPhone and an iPad with VoiceOver (R4). It is the only thing that can prove the accessibility work.
6. Add `<main>` and a hidden `<h1>` to the conversation and Table screens (R3). This is a two-line change that clears the only axe findings inside the room.
7. Tidy what an outsider reads: retire or rewrite What's Next, give each card one date range, self-host the site fonts, and lift the 13 px labels to 14 px (M1 to M3, R7).

## 6. Best parts

1. **The conversation room.** It is fast (272 KB, 2.1 s to the door turn on slow data), quiet, plainly worded, and now keeps keyboard focus.
2. **The card chooser on a large screen.** It is distinctive, keyboard-complete and motion-safe.
3. **Error copy that respects the person,** announced to assistive technology.
4. **Plain-language privacy, terms and buying pages,** at grade 5 to 7.
5. **A growing test suite** (376 tests) that checks focus, dialogs and resending after a dropped stream.

## 7. Questions for Mark

1. While buying is suspended, may the limit panel and the site say "Your free tokens come back 30 days after your first question", and drop "Add more any time" and "Pick a pack"?
2. Should pilot links open the site's cards (or `talk.html`) instead of the app's own Launch screen?
3. May the landing chooser load a small file of the 11 built voices, and leave the full census to search?
4. Is `VITE_ACCOUNTS_ENABLED` set on Render? If not, should the site's `accounts` flag go back to `false`?
5. Retire What's Next, or have it rewritten to the reading target?
