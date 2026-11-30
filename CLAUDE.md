# The Crosse Chronicles — YouTube video workspace

Project rules for The Crosse Chronicles ONLY. Bunker Annie, The Still Case, True Oracle and Halloween Night Vibe are separate projects — never mix styles, characters or assets.

## NEVER
- Never spend ElevenLabs credits or start a full render without the user's approval of the plan and a cost estimate. Do not exceed an approved estimate without asking.
- Never rewrite or paraphrase the user's script without approval.

## Voices (ElevenLabs, user's SECOND account; model eleven_v4; 1 take each)
- Lady Zelda: "Best Lady Zelda Voice", voice_id rgKV3eVRorUoocUYMdpB.
- Lord Greggor: "Mateo" (deep baritone, library voice), voice_id y1ORRnLsPhYkUEggxyAY (confirmed by the user 30 Nov 2026), recorded with Eleven v4 ("level 4") like Lady Zelda; confirm with a short test line before the full script.
- Music: the user's own Suno tracks (to be supplied).

## Status
- 30 Nov 2026: repo created; waiting for the user's production notes, images, two-voice script and Suno music.

## Episode 1 — "Frederick: The Man Before the Monster" (The Chronicles of Ravenscroft · Conversations with Lord Greggor)
- Brief: episodes/frederick/production-instructions.md (24 fps, 12–15 min, two off-screen storytellers, no lip sync, 60–90 s opening preview before the full render).
- Storyboard (reference only, 1278×688 — too small to use on screen): episodes/frederick/reference/storyboard.webp, 23 panels + title card in 3 acts.
- Music (user's Suno tracks): public/frederick/music/elegy-for-a-fading-crown.mp3 (3:58) first; throne-of-ash.mp3 (4:17) from where Frederick becomes a tyrant.
- 30 Nov 2026: waiting for the script, the individual high-resolution images (incl. Lord Reynard reference), any video clips and SFX.
- 30 Nov 2026: all 61 dialogue lines recorded (flow jExjxqdR1nzGhRLHCWeV, jobs in episodes/frederick/jobs.txt; audio/NN-speaker.mp3), ≈14,650 credits incl. 2 Mateo tests (plain "Veyliana" approved). Speech = 15:03; user approved a ~16 min film. Images pasted in chat do NOT reach disk — user must attach files. Panels 6–16 are low-res storyboard crops → remake proposed (~4,000 credits, test panel 9 first) — awaiting approval.
- Video clips (user, 30 Nov): public/frederick/video/f5.mp4 (10 s, 1280×716, Frederick walking from the burning village; banner sigil resembles a famous TV-series wolf sigil — flagged), freddie-end.mp4 (10 s, 1280×720, witch + vampire drawing Frederick's spirit into the bottle = panel 19), end.mp4 (10 s, 864×496 with audio, library scene with the Ravenscroft cast: red-haired woman, witches, werewolf — goes at the END, user 30 Nov).
- DONE 30 Nov/1 Dec 2026: rendered out/frederick/frederick-master.mp4 (16:23, 1080p24, −15.9 LUFS, NO music — user adds her own; dialogue + ambience) + episodes/frederick/review/frederick-review-720p.mp4 (gitignored). Edit: src/Frederick.tsx + src/frederick-shots.json (episodes/frederick/shotplan.py, 67 shots, 37 images, max 3 uses each; banners/label text framed out). Captions episodes/frederick/frederick-captions.srt; dialogue stem public/frederick/dialogue-only.mp3; production-log.md (inventory + credits). ElevenLabs total ≈23,110 (voice 14,648, ambience 500, images 7,962). To put music back: set MUSIC = True in mix.py and re-render.
