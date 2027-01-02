# Brief Videos — Decision Log

## 2026-12-08: what the videos are (converged with Mark)

- **Purpose:** a channel of its own, to make the briefs more accessible.
- **Format:** a hybrid of slideshow and animated maps. Each episode is one brief, 7 to 15 minutes long, with the brief's parts as YouTube chapters.
- **Pictures:** real objects only, each captioned with what it is and when it was made.
  - Later art of people and events stays in, labeled "Later imagining".
  - A text card stands in where no fitting picture exists.
  - Every picture is credited, and free licences are preferred.
  - The Didache gets a plain title card.
  - Faces are used for Justin, Pothinus and Polycarp's death, each labeled.
- **Pace:** two or three camera moves per picture.
- **Production:** rendered by code from a reviewed picture script, using the newest chaptered briefs on the site, with the recorded narration.
- **Pilot:** Scattered Households (`post-apostolic-house-church`).

## 2026-12-09: the 90-second test

- Some picture changes came slightly early. Every change is now aligned to a spoken word, using local word timings.
- Mark asked for an emperor bust at the opening and a letter picture where letters are mentioned. Both were added, and Mark said "Works great, can we continue".

## 2026-12-10: the six-seat review and Mark's rulings

All six seats (scholar, pastor, teacher, reassessing, seeker, AI skeptic) were reviewing the full first cut, and all gave the same verdict: "helped: partly · would share: maybe". Reports: `Reviews/2026-12-10_six-seat/`.

- **Captions, Mark chose A.** This is a change order on the earlier "very subtle" choice.
  - The caption is a readable line on a soft dark band.
  - Older art carries a separate "Later imagining" tag.
- **Letters, Mark chose A.** Both Paul papyri are dropped.
  - At 0:33, the First Clement page, captioned as a second-century church letter in a 5th-century copy.
  - At 0:50, a map of the letters the episode names: Rome to Corinth, Smyrna to Philippi, Smyrna to Philomelium, and Lyon to Asia.
- **The review's fixes were made inside the agreed plan:**
  - The Polycarp mosaic is labeled a later imagining.
  - The undated, late slave collar and the Bertrand painting are dropped. A card, "Justin's companions at his trial", leads into the names Euelpistus and Charito.
  - The copying diagram is two separate strands. The second is "What the note at its end says", and Socrates is described only as "a copyist".
  - The Alexamenos graffito comes in at "mocked the wool workers", with its contrast raised. A Celsus card comes before it, and the fuller's wall is dropped.
  - The Priscilla meal scene is captioned "often called 'Breaking the bread'" and is used twice only. A Didache 14 card replaces the third use.
  - Captions are corrected for Tavias, Pliny, Trajan, the catacomb copies and the Dionysiou fresco.
  - Justin's portrait appears twice instead of five times. The Ignatius miniature and the reused slaves relief are replaced with cards.
  - The night amphitheater is brightened.
  - The description has hand-written credits, a content note on torture and execution, and the list of ancient sources.
- **Approved to proceed (Mark, "1"):** version 2 of the pilot, its renderer and its description go into the repository.

## 2026-12-10: whose name is on the channel (Mark chose B)

- The YouTube channel is **Faithways Studio**. The briefs are one playlist on it, named for the Church Family Tree.
- The options were: A, a channel named "Church Family Tree" with the studio in the credits; B, a studio channel with the tree as a playlist; C, a series name of its own. I leaned toward A, for one public name across YouTube and the site. Mark chose B, which leaves room for whatever else the studio makes.
- Still open: how people find the videos, and how they watch them on churchfamilytree.com.

## 2026-12-14: how the video plays on churchfamilytree.com (Mark chose A)

- Mark's words, given in the project manager thread: "YouTube player option A, the one that loads when clicked".
- The options were: A, a YouTube player that loads only when clicked; B, the site plays the video itself from Cloudflare storage; C, a "Watch on YouTube" link only. I leaned toward A. Cloudflare build charges had just gone over budget (2026-12-10), which ruled out adding a hosting cost for B.
- Built:
  - The tree page shows a still from the video, with a play button, above the audio brief. It loads nothing from YouTube until the button is pressed; then YouTube's privacy-enhanced player (`youtube-nocookie.com`) plays the video on the page and pauses the audio.
  - The privacy page's "Other services" section says so.
  - `cft-website/video/manifest.json` holds each video's YouTube id, its still, its length, and the text hash and file size of the recording it was made from. The video shows only once it has a YouTube id, and only while the page plays that same recording: if the brief is recorded again, the video drops off until it is remade.
- Still open: how people find the videos from elsewhere (the home page, and each video's description and end card pointing back to its tree page), and the video's licence line.

## 2026-12-15: the "teachen" slip, fixed in the video's sound (Mark chose B, then take 1)

- The recording of 2026-12-07 says "a Christian teachen named Justin" at 0:05. Mark first heard this on 2026-12-06; the pronunciation library that followed fixes names, not slips in an ordinary phrase.
- The options were: A, record the whole brief again; B, record only the opening sentence and splice it into the video's sound; C, leave it. I leaned toward A. Mark: "b lets try b and if it doesnt work we will move to a".
- Two takes of the opening sentence were recorded:
  - Voice `onwK4e9ZLuTAKqWW03F9` (Daniel), model `eleven_multilingual_v2`, stability 0.95, similarity 0.68, style 0, speaker boost on, `mp3_44100_64`, with the next sentence sent as `next_text`.
  - Take 1, the same words: 114 characters, 50 credits, request `7TEGT7E8DxB84adNuoaP`.
  - Take 2, with commas around "named Justin": 116 characters, 51 credits, request `sBXpfnpCAi5Pax5SDnkb`.
  - A request for `pcm_44100` was refused first ("only available on the Pro tier"), at no charge.
- Mark heard both in place and said: "Take 1 works".
- Take 1 is `episodes/post-apostolic-house-church/audio/opening-sentence.mp3`. `AUDIO_PATCHES` in `shots.py` puts it in place of the recording's first 8.29 seconds, padded with silence to the same length, so nothing after it moves. It measures −23.5 LUFS, the same as the recording.
- After the splice, the soundtrack matches the recording sample for sample from 8.29 seconds on.

## 2026-12-29: The Potters' Songs, the second episode (`the-potters-songs`, 11:14)

- **Mark's rulings while it was made:**
  - Documentation goes in a reference document linked from the YouTube comments; captions on screen stay short.
  - Use only pictures whose licence we are sure of. The Ephrem mosaic, the Mor Gabriel gold mosaic and the Zabad inscription were left out for this reason.
  - No modern people. A modern photograph of a historical place is fine if nobody is in it. This took out the potters, the riders at the Tigris, a congregation and the 1909 nun.
  - Maps show each place within the wider region. Each map opens wide and then moves in, with today's name under the ancient one.
  - Buildings later than the story are replaced, or their captions say so. No chandeliers or modern lighting.
  - The women's choirs are shown by the three women at the cross in the Rabbula Gospels, captioned as what they are.
- **Approved to proceed (Mark, "Ready to upload"):** version 4. Mark uploads it to the Faithways Studio channel himself.
- **The reference document's home (Mark: "A page on our site").** The options were a page on churchfamilytree.com, a public Google Doc, or the copy on GitHub. It is built at `www.churchfamilytree.com/video/the-potters-songs`. The page goes public when it is merged into `main`, which needs Mark's separate go-ahead.
- Still open: Mark asked whether the narration, video and reference page can replace the tree's current brief for `syriac-orthodox-west-syriac-christianity`.
- **2026-12-30, credit for the songs' English:** the lines quoted from the potter's songs are Peter Meditz's English (1995), from Euringer's German (1913, checked on the volume's title page). The sources page and the description now say so. Passed on by the coordinating thread as Mark's ruling, "Keep and credit Meditz". The narration, recording and film are unchanged.

## 2026-12-30: four films approved, one held

| Film | Tradition | Length | Mark's approval | Sources page |
|---|---|---|---|---|
| *Like a Lyre* | Montanism | 10:18 | "Video is ready" | Live; the film is on YouTube |
| *The Wells* | Pre-Nicene Palestine | 13:19 | "Film is ready" | Live |
| *The Stonemason's Prayer* | Ebionites | 10:32 | "Video is ready" | Live |
| *Let Them Knock* | Third-century Rome | 11:24 | "Video is approved" | Live |

- The approvals were given in the film threads and passed on by them. Mark uploads each film himself.
- **YouTube is organized by the Tree's rivers** (Mark, "Go with rivers"), with one full playlist in date order. The first are Origins, Africa, and the Syriac East and Asia.
- ***What Life Do You Lead?* is held.** Mark: "the apolgists featuring justine retells several stories, we are changing it from a tradition to a story inside scattered church and cut it to 6 minutes", with "one event at the center". The trial of Justin is written as a story on `claude/narrative-justin-trial` and recorded at 5:52 on `claude/recording-justin-trial`. The film's pictures wait on `claude/video-what-life-do-you-lead`.
- ***Find Them a Place*** (Pre-Nicene Antioch, 12:03) was approved on 2026-12-31: "Approve the film", then "lets upload find them a place". Its sources page is in this change.
- *The Wells*, *The Stonemason's Prayer* and *Let Them Knock* went public on YouTube on 2026-12-31.
- ***What Life Do You Lead?*** (the trial of Justin, 6:00), held above, was made from the new story and approved on 2026-12-31: "Approve the video". Its sources page and working files are in this change. The page calls the story's home the Scattered Households, the name on the Tree; the approved Reference Brief says "the Scattered Churches". Mark settled the name in the film thread on 2026-12-31: "Scattered Households".
- *What Life Do You Lead?* went public on YouTube on 2026-12-31 (`J3tZ8phhnAI`).
- ***Many Grains*** (the Latin church of Roman North Africa, 11:52) was approved on 2026-12-31: "Approve the video". ***The Philosopher's Cloak*** (Justin Martyr, 9:28), the first film of a person's profile, was approved the same day: "Approve the film". Their sources pages and working files are in this change.
- ***Out to the Bread*** (the Latin Christians of the middle Danube, 9:35) was approved on 2026-12-31: "Approve the film". Its sources page and working files are in this change.
- *Many Grains* (`ak6_UE8FXRs`), *The Philosopher's Cloak* (`ZvYspdV0THw`) and *Out to the Bread* (`fUMyaXXN8N4`) went public on YouTube on 2026-12-31.
- ***The Church and My Family*** (the Christians of Anatolia, 10:34) was approved on 2026-12-31: "Approve the video". At Mark's request the film leaves out the passage on the women raped in the raids; its reference document says so in one line. The approved text and full recording are unchanged. Whether the passage stays in the Tree's text and audio is not settled. Mark approved the use of twelve pictures from W. M. Calder, *Monumenta Asiae Minoris Antiqua* I (1928): public domain in the United States, possibly protected in Britain until the end of 2030. Its sources page and working files are in this change.
- **The picture library** is on the branch `claude/picture-library`: every picture used in a film, with its credit, source and the films that used it. Mark, 2026-12-31: "i want to prioritise new pictures so we are not just using the same pictures over and over again, but some are needed in multiple videos".
- The steps and scripts from text to film are in `production-tools/`.

## 2026-12-31: sixteen YouTube Shorts

- **What they are:** vertical Shorts of 46 to 59 seconds, each from one story in a film. Mark listed ten. He asked for others that would "get the word out", so six more were added, one from each film his list did not use.
- **How they were approved:** Mark saw a silent preview and the script of each, with the cost, and said "Record all sixteen", up to 10,000 ElevenLabs credits.
- **Two of his titles were changed before he approved them:** "When a Bishop Was Told to Sit on the Floor", because the handbook gives an instruction and no such event is recorded; and "What Did Early Christians Put on Their Gravestones?", because the stones are of the 250s.
- **Checks:** an independent reviewer compared the scripts with the approved narrations and Reference Briefs, and its corrections were made. Every quotation is word for word in the approved narration. The recordings were read back by speech recognition.
- **Recording:** Daniel, with the settings in `Recording_Settings.md`; 5607 credits, including one retake and four short name tests for "Candida". The respelling "Canndidduh" was heard as "Candidoo"; "Candidda" is right.
- **Sound:** raised to about −16 LUFS for phones. Pauses were shortened in three Shorts, and *The Philosopher and the Old Man by the Sea* plays 5% faster, to stay under a minute.
- **Where things are:** scripts, renderer and the recordings with their word timings in `Sandbox/Brief-Videos/shorts/`; the YouTube text comes from `production-tools/shorts_upload.py`. The finished videos are not in the repository. Mark uploads them.
- **Withdrawn the same day, before upload.** Mark: "no i want to review, we do not say what things did not say, this must follow the quality of the long videos in rigor, craft and accessability", and "no ai tells". The sixteen scripts were rewritten in the wording of the approved films. The recordings in `Sandbox/Brief-Videos/shorts/audio/` belong to the withdrawn scripts. The new scripts wait for Mark's review; nothing has been recorded from them.
- **First editorial revision (2026-12-31).** Mark sent a full editorial brief, then a review of the revision that approved eleven Shorts, asked for five adjustments and recommended going on to production. The five were made. Each Short now ends with a silent two-line invitation over its last picture, held for four seconds, in the wording of that review. The recommended release order is kept. Sources are in `Shorts-Source-Notes.md`. The recording waits for Mark's approval of its credits.
- **The voice is Alice (2026-12-31).** Mark: "we use a female voice for stories and people profiles, and daniel for traditions and counsils"; then "yes, record all sixteen in Alice's voice". He heard one, *The Former Robber*, and said "Record the other fifteen". Settings are "A person" in `Recording_Settings.md`. 5552 credits of the 8,000 approved, including three retakes and three short name tests.
- **Names in Alice's voice.** Three of the spellings that suit Daniel, or no respelling, were wrong in hers: Anicetus, Ebionites and Victorinus. The ones that work are in `production-tools/respellings-alice.json`.
- The sound is raised to about −16 LUFS for phones. The words are unhurried: nothing was sped up or cut, so two Shorts run a little past a minute.
- **The Easter Short, corrected.** Mark: "it never is clear what the roman tradition was". It now says that in Rome Easter was always kept on a Sunday, and was recorded again (290 credits, within the 8,000).
- **He Spoke Up, corrected.** Mark: "it is not clear the end of the two or justine, it doesn't have to be graphic, but saying your a christian had consequenses". It now says that the teacher, Lucius and Justin were each put to death (375 credits, within the 8,000).
- **Each Short has its own name (2026-12-31).** Mark: "they all should have unique names to the short, not the longer story version they came from. they lead to the longer story, but need to stand alone". The Short's own title is on screen for its first four seconds; the film is a smaller "Watch next" line at the end. Two titles too close to their films changed: "“Do Not Listen to Me,” She Said" (from *Like a Lyre*) and "He Went Looking for God Among the Philosophers" (from *The Philosopher's Cloak*).
- **The gravestones Short is being rewritten.** Mark: "i am not sure the point of the church and my family".
- **Both rewritten Shorts approved and recorded.** Mark: "yes, record both in Alice's voice". In *He Spoke Up*, Lucius now asks his own question where it belongs. The gravestones Short keeps one thread: families naming their faith and their hope. One take of the gravestones was wasted by sending the old script (285 credits). Total in Alice's voice: about 7,100 of the 8,000.
- **The captives.** Mark: "were the captives released". Cyprian's letter does not say, and neither does the Reference Brief. The Short now says so, and gives the promise in the same letter to help again (*Letter* 62.4). Mark: "yes, add those lines and record it in Alice's voice". 354 credits; about 7,450 of the 8,000 used.
- **"Read the prophets".** Mark heard "red". Speech recognition cannot tell the two apart; the sounds can. Recorded again with "Read" sent as "Reed", in that Short only (331 credits; about 7,800 of the 8,000 used). Every other "read", "bow", "wind" and "tears" was checked by its sounds.
- **The ring Short: new title and thumbnail (2027-01-01).** Mark: "11s thumbnail doesnt work, its about clement and ring doesnt show up. we need a better question and clement"; then "the ring was a family logo can we use that idea in the question. we need something that gets people to click". A longer title about signatures was tried, and Mark found it too long. The title is Mark's own: "What Did a Ring Say About Christianity?" Mark: "I don't want a negative example with the question". The thumbnail and the opening shot show a silver ring of the 3rd century with a fish on its gem (J. Paul Getty Museum, 84.AN.1.65, no copyright; black-and-white photograph, tinted, on a plain background). At "It should not be the face of a god" the Short shows a gold ring carved with Eros (Art Institute of Chicago, 2013.1105, CC0). The recording did not change.
- **Two Shorts on communion (2027-01-01).** Mark asked for a Short about communion carried to the absent, then had the first script separated into two: "Both historical accounts are compelling, but combining them asks the viewer to follow two different central ideas." One stays with Justin (*First Apology* 65–67), the other with Serapion (Eusebius, *Church History* 6.44). Both scripts go to him before recording.
- **The standard for Shorts.** In the same message Mark gave a permanent principle for Shorts. It is in `Shorts-Standard.md`.
- **Three communion Shorts recorded (2027-01-02).** Mark asked for a third, *Who Was Allowed to Take Communion?*, from Justin's *First Apology* 66. He approved all three scripts and up to 2,500 ElevenLabs credits, with the audio, the videos and publication as separate decisions. 1,609 credits used: three first takes (1,167), one retake of *What If You Missed Communion?* so that the opening says "eighteen hundred years" (307), and four short name tests (135). In Alice's voice Serapion needs the spelling "Serraypion". Pauses before the closing lines were lengthened in editing. The release order he proposes: *What If You Missed Communion?*, *Who Was Allowed to Take Communion?*, *Would They Take Him Back?* The scripts are in `Shorts-Communion-Scripts.md`. Mark approved the audio of all three on 2027-01-02: "Approve all three". Then: "Make the three videos". Their pictures are from *A Portion for the Absent* and *Taught by the Logos*. Mark approved the finished videos the same day: "Approve the videos". He uploads them. He then asked for better thumbnails: the white title could not be read at the top, and the question was asked twice. He also asked that they say these are the earliest Christians. The three now open on one large title over dark ground, with "Early Christians", the place and the date under it; the captions begin after it. The thumbnails match. The same day Mark decided that the first tradition on the tree will be named "The Great Church", and that the three Shorts say so in place of "Early Christians". Serapion's Short then became "The Church in Alexandria", because its story belongs to the Alexandria tradition. The tree is renamed in a thread of its own. The earliest use found is by Celsus, about 177 to 180 (Origen, *Against Celsus* 5.59).
