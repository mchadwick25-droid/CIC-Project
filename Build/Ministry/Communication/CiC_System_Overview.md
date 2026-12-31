# Church in Conversation: system overview

*For an engineer or reviewer seeing the system for the first time. December 2026. Owner: Faithways Studio.*

## What it is

Two products share one repository, one source library and one set of quality rules.

- **Church in Conversation.** A person talks with a Representative of a historical Christian tradition, such as the house churches before Nicaea or Luther's Wittenberg. The Representative speaks only from that tradition's own sources. Eleven traditions are open to the public. A Table mode puts two or three traditions in one conversation, with a Facilitator who speaks from outside every tradition.
- **The Church Family Tree** (churchfamilytree.com). A free, narrated map of the whole Christian family across ten eras and eight rivers: 350 traditions, 259 people, 12 councils and 567 stories, joined by 736 sourced links. It is launched and costs almost nothing to run. The next section describes it in detail.

## How it is built

| Part | What it does | Where |
|---|---|---|
| Library | 3,382 public-domain and openly licensed source texts, each with a checked rights line, and a map of which traditions use each work. One work can serve several traditions, each for its own passages | `cic/` |
| Records | Each tradition's knowledge, written as small records. Each record names the source records it rests on, and each source record names its Library file | `records/` |
| Packages | Each tradition compiled from its records into a versioned, hash-pinned package | `packages/`, `engine/m2` |
| Engine | The conversation engine (Python): retrieval, the Representative's answer, checks on each answer, the Facilitator, safety | `engine/` |
| App and sites | The conversation app (React), the public site and the Family Tree (static, Cloudflare) | `cic-poc/`, `cic-website/`, `cft-website/` |

The engine runs on Render in Docker and calls models through AWS Bedrock (a direct route to the Anthropic API exists for testing only). The two sites are static files on Cloudflare, behind a small Worker that serves audio in ranges so it plays on iPhones. The root `README.md` maps every folder.

## The Church Family Tree in detail

Everything on the tree comes from one data file, the census (`cic-website/data/world-census.json`, release 63). It holds 628 entries. Each release has a number and a date, and an ID once published is never changed or reused, so a citation can name the exact version it used. Pages, the map and the search index are generated from this one file, and CI fails if a generated page differs from what the file says.

**Eras and rivers.** The map runs across ten eras, from the Early Church (70–312) to the Global Church (1906 to about 2010). It is drawn as rivers. The First Churches run as one stream before the lanes divide. Then eight rivers: Syriac East & Asia, Caucasus, Greek East & Orthodoxy, Africa, Latin West & Catholicism, Protestant & Evangelical, Global Revival & Pentecostal, and the Non-Nicene traditions. 17 traditions sit on a bridge between two rivers, such as Greek East and Latin West. Six rivers have their own card so far (The First Churches, Syriac East, Greek East, Africa, Latin West and Non-Nicene), each with a short description, a dated timeline, what it led to, what is uncertain, and its sources. One of the ten eras has a full written brief so far.

**Traditions.** 350 traditions, each with its dates, places, a written brief and the sources it draws on. 285 carry the "living" mark, and each mark states the evidence it rests on and how strong it is. 11 are open for conversation in Church in Conversation. 20 traditions have the newer card, with a dated timeline and a list of open questions.

**People.** 259 people. 244 are told within a tradition, and 15 stand outside any tradition, placed on their river instead (for example Boethius in the Latin West). 248 have a person card: what they are known for, their key works, what traces to them, what is uncertain, and their own words in the Library. A person is listed only on words of their own, never on speech others report for them. 170 traditions show no people yet, and each says why in one plain sentence.

**Councils.** 12 councils, from the councils on the lapsed in the 250s to the Council of Dvin. Each says who called it, what brought them together, who attended, what it decided and what followed. It names every tradition it touched and how (gathered, condemned, refused or affected), and splits its sources into the council's own acts, those who were there, and what was written later. Seven movements that crossed church lines, mostly modern, are listed alongside them.

**Stories.** 567 stories in two kinds. 506 documented stories sit inside 264 traditions, each with its date, its tier and how it was checked. 61 map stories stand on the rivers between traditions, 45 rated Documented and 16 Widely Accepted.

**Connections.** 736 links, each with a type and a note: influenced (207), argued against (174), continued as (122), gave rise to (101), in contact with (97), broke with (32) and member of (3).

**Audio.** About 1,130 recordings: 433 briefs (334 traditions, 85 people, 7 movements, 5 councils, 2 others), 516 documented stories, 62 map stories, and 121 pieces from the Church in Conversation traditions. A small set of approved voices is used, one for traditions and councils and others for people and stories. Their settings are fixed in one settings file and printed by every paid run before it starts. Each recording stores a fingerprint of the text it was made from. If the text changes, its player is hidden until it is recorded again, so a listener never hears words that differ from the page. Before a recording is accepted, a free check confirms the audio script says the approved words.

**How it is written and checked.** New narratives are researched from the sources themselves, planned, written, and read by an independent reviewer, and each has a Reference Brief that gives its evidence and open questions. The texts written before late December 2026 came from an earlier system, now retired, and are being replaced; every quotation in them stands word for word in a Library file. A free check holds each narrated text to the reading limit.

**Gaps, stated plainly.**
- All 628 entries are marked "AI-checked". None is yet marked scholar-reviewed.
- 620 older narrated texts are above the reading limit. The check lists them, and they are being rewritten era by era. A rewritten text stays unheard until it is recorded again; 40 era 4 texts are in that state now.
- Nine of the ten eras have no written brief yet. Three rivers (Caucasus, Protestant & Evangelical, Global Revival & Pentecostal) have no card yet. 330 traditions do not yet have the newer card.
- 170 traditions have no people listed yet.
- The tree's known gaps are logged one by one, numbered and never renumbered, in `Build/Ministry/Features/Church-Family-Tree/Open-Gaps.md`.

## Church in Conversation in detail

**The open traditions.** Eleven traditions are open to the public. Each has one Representative, a named voice speaking for the tradition as a whole, not a historical person:

| Tradition | Period | Representative |
|---|---|---|
| Household churches after the apostles | 70–200 | Chloe |
| Alexandria | c. 150–400 | Theon |
| Syriac Christianity of Edessa and Nisibis | c. 201–410 | Mar Yausep |
| The imperial church of Rome, Milan and Constantinople | c. 312–451 | Marius |
| Donatist church of Roman North Africa | c. 311–439 | Fidelis |
| Egyptian desert monasticism | c. 320–430 | Papnoute |
| Cappadocia and Pontus | c. 325–394 | Chilo |
| Roman Gaul's monk-bishops | c. 360–450 | Renatus |
| The Bethlehem circle around Jerome | c. 382–420 | Albina |
| Lutheran Wittenberg | 1517–1580 | Nikolaus |
| Reformed Zurich and Geneva | 1519–1650 | Theophilus |

A twelfth, the ordinary church of North Africa (Datus), is built and not yet open. Nine more traditions are registered and not yet built.

**What a tradition is made of.** Each tradition is about 110 to 400 small records, about 2,600 in all. They come in kinds: the sources it draws on (731), quotations checked word for word (461), its own terms (380), what it taught on a question (208), the forces that shaped it (194), stories (138), figures (125), its central concerns (105), worked examples of how it answers (105), contested claims with their confidence level (73), and honest limits, where its sources run out (70). Each tradition also has one core record (its horizon, what it is thin on, its cautions) and one voice record. Every record names the source records it rests on, each source record names its Library file, and every quotation gives its file and lines.

**The Library behind it.** 3,382 source texts, almost all public domain, with a few under open licences. A corpus map of about 3,370 entries says which traditions use each work, at which place in the text and in what role. One work can serve several traditions: the volume of Augustine's Confessions and letters is mapped to seven, each for its own passages. A tradition may quote only works mapped to it.

**From records to a conversation.** Records compile into a package for each tradition, pinned by a hash, so a conversation always runs on a known version. A new package must pass an admission battery of sealed probes before it can be opened. On each turn the engine:
1. classifies the message, including for distress (the safety protocol);
2. finds the records that bear on the question;
3. drafts the answer in the Representative's voice from those records only;
4. checks each sentence against its records, and cuts any that state more than they hold;
5. holds the answer to the tradition's time horizon and to the reading level;
6. shows the answer. Its terms, names, stories and quotations carry marks that open their sources, and the other records it drew on are listed at the end.

**The Table.** A participant can bring two or three traditions into one conversation. A Facilitator, who speaks from outside every tradition, frames the question and keeps each voice its own.

**Access.** The app is at app.churchinconversation.com. Visitors get a free allowance of conversation tokens that refills every 30 days. Buying more is switched off for now.

**Gaps, stated plainly.**
- In the last controlled test, 14 of 84 answers in the production setup had a serious error. The fixes since then target the causes, and a re-run is the next measure.
- The voices have been tested on single questions, not yet under sustained pushback across many turns.
- No session on real phones with a screen reader has been recorded yet.
- The pilot was small, and real-use evidence is thin.
- Some older record text, mostly tradition introductions and doorways, is above the reading limit and is being rewritten.

## How quality is enforced

The rules are code, not policy documents.

- **Every claim cites a source.** A gate refuses a record that names a source record or related record that does not exist, and a tradition may cite only works mapped to it in the Library.
- **Quotes are checked word for word** against the vendored edition before a record passes.
- **Absence claims are checked.** A tradition may not say "nothing of ours survives" when the Library holds the text (two gates, added December 2026).
- **Time horizon.** A Representative may not speak about events after its tradition's period.
- **Reading level.** Participant-facing text is held to about grade 8 to 10, and a gate fails new text above the limit.
- **Each answer is checked live.** Sentences that state more than their sources hold are cut before the participant sees them.
- **Confidence levels.** Contested claims carry one of five levels, from Documented to Inferential-Thin.
- **Known exceptions are counted.** Every defect not being fixed right now is a named waiver with a count and an owner, and a stale waiver fails the build.

One command, `Build/tools/check_all.sh`, runs every free check CI runs. On 16 December 2026 it passed 44 of 44 on `main`.

## How changes move

Work happens on branches, and CI runs on every pull request into `main`. `main` serves the public site. Production (`live`) changes only when the project lead promotes it, following a written runbook. CI builds the server image on every pull request into `live`, so a broken image is caught before release. A staging service exists and is resumed before each new conversation release.

## How it is watched

- A scheduled check every 15 minutes calls the production engine by its Render address and by its public domain, and confirms both serve the same version.
- `/health/deep` reports admission faults and degraded answers in the last hour, and a failed check emails the owner.
- Spending has an AWS budget block as a backstop.
- The safety protocol classifies distress on every turn and appends fixed crisis resources by code, never by the model.

## How it was reviewed

There have been two full-system reviews (October and December 2026), each from five angles: engineering, scholarship, participant experience, sale readiness, and the Family Tree. Every finding was either fixed, ruled on by the project lead, or logged as an open gap. Each tradition keeps an append-only gap register, and every decision is logged with its date and reason.

## What is open, stated plainly

- **Answer accuracy.** In the last controlled test, 14 of 84 answers in the production setup had a serious error. The fixes since then (the horizon guard, and the absence rule and its corrections) target the causes. A measured re-run is the next step, and the conversation product is held back from wide release until it shows the rate falling.
- **Real use.** The conversation product has had a small pilot. Usage evidence is thin.
- **People.** One person holds the project's knowledge. A plan for a trusted second person is open.
- **Legal.** The ownership transfer to Faithways Studio and the terms of service (age, tokens) are on the list for a lawyer.
- **Coupling.** The Family Tree reads its data from the conversation site and sends feedback to the conversation server. These are deliberate choices for now and can be separated.
- **Size.** The repository is about 5.5 GB, mostly source texts and audio history. A plan exists to move the Library to its own repository.
- **Text below the target.** Some older narrated texts and tradition introductions are above the reading limit. They are listed by a check, and rewriting them is under way era by era (see the Family Tree's gaps above).

## Where to start reading

1. `README.md`: the map of the repository.
2. `CLAUDE.md`: the working rules, which are the project's principles in brief.
3. `Build/Ministry/Operations/Audits/2026-12-16_full-system-review_*.md`: the latest review.
4. `Build/Ministry/Operations/Standing/CiC_Promotion_Runbook.md`: how a release happens.
5. `engine/m1/gates.py`: the quality gates themselves.
