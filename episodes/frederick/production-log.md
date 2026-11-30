# Frederick — production log, scene-to-asset inventory and credit report

Film: **The Chronicles of Ravenscroft — Frederick: The Man Before the Monster (Conversations with Lord Greggor)**, 1920×1080, 24 fps, H.264/AAC, 16:23.2.

## Production log
- **30 Nov:** brief, storyboard, script PDF and two Suno tracks received.
  - Script parsed into 63 turns. The duplicate "And the children?" exchange was removed (answer A kept), leaving 61 lines.
  - Speaker labels were normalised. Only punctuation was changed; no words were changed.
- **Voices** (ElevenLabs, second account, Eleven v4, one take each):
  - Lord Greggor = Mateo (y1ORRnLsPhYkUEggxyAY).
  - Lady Zelda = Best Lady Zelda Voice (rgKV3eVRorUoocUYMdpB).
  - "Veyliana" was tested twice; the plain spelling was approved.
- **Dialogue assembly** (assemble.py): every line loudness-matched at −18 LUFS, 0.45 s between turns, 3 s act breaks, 14 s opening title. Speech 15:03; film 16:23, approved by the producer.
- **Images:**
  - 23 storyboard panels: the producer's full-size files where supplied.
  - Panels 6–16 remade from the producer's Frederick and witch/vampire references (panel 14 remade without banners).
  - 12 extra shots made to avoid repeats (approved).
  - Wolf/lion banners, wall hangings and label text kept out of frame by cropping, as instructed.
  - Images not used:
    - the crying-children ruins image (brief §9);
    - the blonde-wife cottage variant (family continuity);
    - the camp image with large wolf banners.
- **Video clips:**
  - f5 starts 3 s in (after the banner);
  - freddie-end is the imprisonment;
  - end.mp4 runs with the closing credits.
  - All clips are muted (music on top was the producer's choice).
- **Sound:**
  - Producer's decision (1 Dec): no music in the delivered mix. She will add her Suno music herself.
  - Delivered soundtrack = dialogue + soft ambience (countryside, wind, distant fire, encampment, supernatural shimmer).
  - Also delivered: a dialogue-only stem (public/frederick/dialogue-only.mp3).
- **Edit:** Remotion project (src/Frederick.tsx, timeline in src/frederick-shots.json from shotplan.py).
  - Stills use slow push-ins and pans, 1 s dissolves, and dips to black at act ends.
  - Grades: warm for family memories, cold for war, blue for the supernatural.
  - No lip sync and no on-screen speaker names.
- **Titles:** opening title, closing statements and credits exactly as in the brief (Cinzel / Cormorant Garamond, SIL OFL).

## Credits / paid resources (ElevenLabs, second account)
| Item | Credits |
|---|---|
| Mateo test lines (2) | 290 |
| Dialogue, 60 lines (line 61 = approved test) | 14,358 |
| Ambience loops (5 × 10 s) | 500 |
| Image remakes (test + 10 + panel 14 redo) | 3,981 |
| 12 new shots | 3,981 |
| **Total** | **23,110** |

No other paid services were used. Editing, titles, captions and rendering were done locally at no cost.

## Scene-to-asset inventory (67 shots)
| # | Time | Type | Asset (public/frederick/…) | Move |
|---|---|---|---|---|
| 1 | 0:00.0–0:13.8 | still | img/p10-army-of-sorrow.png | zoom 1.0→1.12 |
| 2 | 0:13.8–0:32.4 | still | img/p01-frederick-master.png | zoom 1.95→2.15 |
| 3 | 0:32.4–0:52.7 | still | img/p02-family-portrait.png | zoom 1.3→1.36 |
| 4 | 0:52.7–1:09.8 | still | img/p04-peaceful-existence.png | zoom 1.0→1.08 |
| 5 | 1:09.8–1:21.1 | still | img/p12-frederick-the-great.png | zoom 1.05→1.15 |
| 6 | 1:21.1–1:33.0 | still | img/p08-surviving-warriors.png | zoom 1.0→1.1 |
| 7 | 1:33.0–1:38.5 | still | img/n01-supper.png | zoom 1.0→1.08 |
| 8 | 1:38.5–1:54.2 | still | img/p03-devoted-father.png | zoom 1.0→1.1 |
| 9 | 1:54.2–2:11.0 | still | img/n03-shoulders.png | zoom 1.0→1.1 |
| 10 | 2:11.0–2:21.9 | still | img/n02-wooden-sword.png | zoom 1.0→1.08 |
| 11 | 2:21.9–2:33.2 | still | img/p04-peaceful-existence.png | zoom 1.45→1.55 |
| 12 | 2:33.2–2:47.8 | still | img/p02-family-portrait.png | zoom 1.4→1.3 |
| 13 | 2:47.8–3:08.2 | still | img/p22-greatest-prison.png | zoom 1.0→1.1 |
| 14 | 3:08.2–3:14.5 | still | img/n04-farewell.png | zoom 1.0→1.08 |
| 15 | 3:14.5–3:34.1 | still | img/n05-march.png | zoom 1.0→1.1 |
| 16 | 3:34.1–3:40.8 | still | img/p10-army-of-sorrow.png | zoom 1.05→1.15 |
| 17 | 3:40.8–3:56.6 | still | img/p06-kingdom-falls.png | zoom 1.0→1.15 |
| 18 | 3:56.6–4:02.6 | still | img/n06-ruined-village.png | zoom 1.0→1.1 |
| 19 | 4:02.6–4:10.8 | still | img/p07-everything-lost.png | zoom 1.0→1.1 |
| 20 | 4:10.8–4:27.3 | still | img/n12-empty-cottage.png | zoom 1.0→1.1 |
| 21 | 4:27.3–4:34.2 | still | img/p09-aftermath.png | zoom 1.0→1.1 |
| 22 | 4:34.2–4:41.5 | still | img/n07-graves.png | zoom 1.0→1.1 |
| 23 | 4:41.5–4:53.0 | video clip | video/f5.mp4 (from 3 s) |  |
| 24 | 4:53.0–5:14.9 | still | img/p08-surviving-warriors.png | zoom 1.1→1.22 |
| 25 | 5:14.9–5:30.6 | still | img/p06-kingdom-falls.png | zoom 1.15→1.05 |
| 26 | 5:30.6–5:42.9 | still | img/p09-aftermath.png | zoom 1.12→1.02 |
| 27 | 5:42.9–5:51.6 | still | img/n01-supper.png | zoom 1.15→1.22 |
| 28 | 5:51.6–6:03.7 | still | img/n06-ruined-village.png | zoom 1.15→1.05 |
| 29 | 6:03.7–6:26.5 | still | img/p10-army-of-sorrow.png | zoom 1.15→1.15 pan |
| 30 | 6:26.5–6:53.9 | still | img/n05-march.png | zoom 1.15→1.25 |
| 31 | 6:53.9–7:16.9 | still | img/p11-transformation.png | zoom 1.0→1.1 |
| 32 | 7:16.9–7:28.0 | still | img/n08-war-council.png | zoom 1.0→1.1 |
| 33 | 7:28.0–7:33.2 | still | img/x-tyrant-castle-gate.png | zoom 2.1→2.25 |
| 34 | 7:33.2–7:57.3 | still | img/p12-frederick-the-great.png | zoom 1.0→1.1 |
| 35 | 7:57.3–8:10.8 | still | img/p14-surrounding-kingdoms.png | zoom 1.0→1.08 |
| 36 | 8:10.8–8:23.8 | still | img/x-tyrant-burning-closeup.png | zoom 1.55→1.65 |
| 37 | 8:23.8–8:40.0 | still | img/n07-graves.png | zoom 1.2→1.3 |
| 38 | 8:40.0–8:50.9 | still | img/n03-shoulders.png | zoom 1.2→1.3 |
| 39 | 8:50.9–9:20.1 | still | img/p13-man-he-once-was.png | zoom 1.15→1.25 |
| 40 | 9:20.1–9:33.9 | still | img/p14-surrounding-kingdoms.png | zoom 1.15→1.25 |
| 41 | 9:33.9–9:53.2 | still | img/n10-crypt.png | zoom 1.0→1.1 |
| 42 | 9:53.2–10:07.2 | still | img/p15-supernatural-alliance.png | zoom 1.0→1.1 |
| 43 | 10:07.2–10:23.9 | still | img/p17-dangerous-bargain.png | zoom 1.3→1.38 |
| 44 | 10:23.9–10:32.0 | still | img/ref/reynard.png | zoom 1.0→1.08 |
| 45 | 10:32.0–10:48.9 | still | img/p17-dangerous-bargain.png | zoom 1.5→1.4 |
| 46 | 10:48.9–10:58.5 | still | img/n09-witch-hands.png | zoom 1.2→1.3 |
| 47 | 10:58.5–11:04.9 | still | img/p16-the-vessel.png | zoom 2.0→2.2 |
| 48 | 11:04.9–11:38.7 | still | img/p15-supernatural-alliance.png | zoom 1.15→1.05 |
| 49 | 11:38.7–11:51.8 | still | img/n10-crypt.png | zoom 1.15→1.25 |
| 50 | 11:51.8–12:00.1 | still | img/p18-final-confrontation.png | zoom 1.05→1.15 |
| 51 | 12:00.1–12:25.2 | still | img/n09-witch-hands.png | zoom 1.35→1.45 |
| 52 | 12:25.2–12:49.3 | still | img/p20-spirit-returns.png | zoom 1.0→1.1 |
| 53 | 12:49.3–13:04.6 | video clip | video/freddie-end.mp4 |  |
| 54 | 13:04.6–13:19.8 | still | img/n11-spirit-manor.png | zoom 1.0→1.12 |
| 55 | 13:19.8–13:31.1 | still | img/p23-frederick-the-man.png | zoom 1.2→1.3 |
| 56 | 13:31.1–13:44.4 | still | img/ref/reynard.png | zoom 1.08→1.0 |
| 57 | 13:44.4–13:58.0 | still | img/p21-connection-to-reynard.png | zoom 1.22→1.3 |
| 58 | 13:58.0–14:09.8 | still | img/n11-spirit-manor.png | zoom 1.3→1.4 |
| 59 | 14:09.8–14:40.0 | still | img/p04-peaceful-existence.png | zoom 1.0→1.1 |
| 60 | 14:40.0–14:49.8 | still | img/p22-greatest-prison.png | zoom 1.15→1.25 |
| 61 | 14:49.8–15:04.1 | still | img/p02-family-portrait.png | zoom 1.3→1.38 |
| 62 | 15:04.1–15:22.2 | still | img/p20-spirit-returns.png | zoom 1.25→1.35 |
| 63 | 15:22.2–15:48.2 | still | img/p23-frederick-the-man.png | zoom 1.32→1.45 |
| 64 | 15:48.2–15:54.2 | title card | Chronicles of Ravenscroft logo (code) |  |
| 65 | 15:54.2–16:05.2 | title card | Closing statements (code) |  |
| 66 | 16:05.2–16:15.2 | video clip | video/end.mp4 |  |
| 67 | 16:15.2–16:23.2 | title card | Credits + Kick link (code) |  |
