# Plan: 茉莉AI创业 Day 7 (客人半夜询问)

- Language: Chinese. Target length: about 20-24 s (F9: pauses cut to 0.10 s, voice 1.2x; raw voice 32.1 s).
- Format: brand-sheet F9 (Day N voice-over), captions F4, SFX F8, audio F6. Jasmine chose voice-over instead of talking head (2026-12-22) and asked Claude to match the footage.
- Script: content-plan.md, two-week #1, v5. Source: sources/2026-12-22_day-7-voiceover.m4a (one clean take).
- Transcript: transcript/ (Local Whisper base, zh). Captions follow what she said, with Whisper's homophone errors fixed by hand (评问→询问, 闪减→三间, 随隧→谁最, 跟隧与→跟谁 deal, 露掉→漏掉, 对去→Day 3, 会客人→「回客人」).
  - She says 「让AI先回复」 and 「半夜也会回复客人」 (slightly longer than the script); captions follow her.
  - To confirm: 金句 heard by Whisper as 「客人在比较」; script says 「比价」.

## Picture plan (proposed, waiting for Jasmine)
| Voice | Time (raw) | Picture |
|---|---|---|
| 客人半夜询问，你早上才 reply，他还在吗？ | 0-3.4 | Night selfie (2024-03-20_broll-night-selfie-pool) full screen; title 「茉莉AI创业 DAY 7」 types in; hook text big; opening hit SFX |
| 三个方法，教你睡觉也不会漏掉客人 | 3.7-6.2 | Walking selfie (2025-01-09 IMG_8710) |
| 在这个时代，客人会同时问三间，谁最快 reply，他就跟谁 deal | 6.4-10.8 | Property booth with clients (2026-07-17 IMG_7553), faces kept small/blurred as in the dad Reel |
| 有时候客人不是不跟你买，而是你 reply 太慢了 | 11.2-14.3 | Working alone in the sales gallery (2024-05-29) |
| 你在睡觉，客人在比价 | 15.0-17.0 | Mirror selfie (2025-01-13 IMG_8873); 金句 as a big card, 啵 |
| 第一，先写下客人最常问的问题 | 17.3-20.1 | iPad typing screen recording (2026-12-15), cropped to the input box; 打字 SFX |
| 第二，让 AI 先回复 | 20.5-22.5 | Her real AI flow image from jasmine-ai-solutions.vercel.app (ai-flow-canvas.jpg), slow zoom; face circle PiP |
| 第三，重要的才交给你 | 23.0-25.0 | Showroom wave (2026-07-30 IMG_6017) |
| 我 Day 3 做的 AI 流程就是这样，半夜也会回复客人 | 25.0-29.0 | AI flow image, zoom to another part; face circle PiP; 叮 |
| 留言「回客人」，我免费帮你看 | 29.3-31.4 | Wine toast (2024-12-19 IMG_7714); end card 「留言「回客人」」 low, over her body |

- Face PiP: circle from b-roll (lips do not match the voice, as in Day 5).
- No WhatsApp notification footage (none filmed); no fake phone screens.
- Music: her Day 5 track from assets/music at 0.55 (F6), unless she wants another.
- Cover: her selfie with the title (F9).

## Log
- v1 (2026-12-22): Jasmine confirmed 「比价」. She did not pick the music, so I used the happier Day 6 track (assets/music/2026-12-19_day-6-bgm-happy_from-jasmine.m4a) at 0.36, static; swap it if she prefers Day 5.
  - Voice: pauses >= 0.15 s cut to about 0.10 s (`working/pauses.py`, `build_cuts.py` -> `audio/cuts_v1.json`), then 1.2x: 23.4 s voice, 24.2 s video.
  - Picture as planned above. Walking selfie IMG_8710 starts at 2.9 s (her face, not her outfit). Face circle from IMG_8669 over the iPad and AI-flow shots. 「3 个方法」 list builds at 第一/第二/第三. Gold line and CTA as big cards.
  - Audio `working/build_mix.sh` (Day 6 v12 recipe): opening hit h01 compressed +26 dB, typing + click at 第一, clicks at 第二/第三, 啵 on both halves of the gold line, 叮 at Day 3 proof and the CTA. -14.0 LUFS, peak -1.8 dBFS.
  - Output: `output/2026-12-22_day-7-reply-at-night_reels_v1.mp4`.
- v2 (2026-12-22): Jasmine: no music for now, follow her latest editing method (brand-sheet F9/F10, Day 6 v12); the pool selfie does not fit "客人半夜询问"; use her two new clips for the Day 3 flow.
  - New sources (copied from her uploads): `sources/2026-11-27_broll-ipad-whatsapp-autoreply-bed_IMG_8995.mov` (phone filming the iPad on her bed, WhatsApp chats) and `sources/2026-12-13_screen-whatsapp-beauty-booking-flow.mov` (screen recording: Jasmine Beauty Center auto-reply, booking form, confirmation).
  - Opening: the iPad-on-bed clip (0-3.2 s) with face circle, instead of the pool selfie.
  - 证据 (我 Day 3 做的 AI 流程): her booking-flow recording on a tall card, the auto-reply menu (2.3-4.1 s), then the WhatsApp "appointment confirmed" message (25.6-27.1 s); replaces the AI-flow image.
  - F10 fixes: typing sound under the title, 啵 when 「他还在吗？」 pops, hook line shows when she starts speaking, captions keep running under the 3-methods list (y 1310 under the screen card), all captions 2-6 characters, static alternating 1.0/1.08 punch-in (no drift).
  - No music (`NOMUSIC=1 build_mix.sh`). -14.3 LUFS, peak -1.8 dBFS. 24.2 s. Output `output/2026-12-22_day-7-reply-at-night_reels_v2_no-music.mp4`.
- v3 (2026-12-22): Jasmine chose option C for the opening (working alone in the sales gallery, 0.3 s in, 1.08) over the iPad-on-bed clip, from an options sheet (A customer message, B party selfie, C working alone, D mall lights). To avoid using that clip twice, 反转 (有时候客人不是不跟你买) now shows `sources/2026-11-21_photo-property-booth-clients-thinking.jpg`. Audio = mix_v2 (no music). Output `output/2026-12-22_day-7-reply-at-night_reels_v3_no-music.mp4`.
- v4a / v4b (2026-12-22): Jasmine likes v3 and asked for a music suggestion. v3 picture with her two series tracks so she can choose by ear: v4a Day 5 track (`MUSIC=... MUSVOL=0.55`, as Day 5 v5; -13.5 LUFS), v4b Day 6 happy track (0.36 static, as Day 6; -14.0 LUFS). `build_mix.sh` now reads MUSIC.
- 2026-12-22: Jasmine chose v4b (Day 6 track: "有紧迫感，会更加适合那个主题"; the Day 5 track felt too vlog). Final: `output/2026-12-22_day-7-reply-at-night_reels_v4b_Day6开心音乐.mp4`.
- Cover v1 (2026-12-22): IMG_8669 frame at 5.8 s (white shirt, smiling at the camera), "茉莉AI创业 DAY 7" small + "客人半夜询问 / 他还在吗？" big on a soft dark shade, Day 6 cover style (F10). `output/2026-12-22_day-7-reply-at-night_cover_v1.png`.
- Cover v2 (2026-12-22): Jasmine preferred photo C (working alone in the sales gallery) for the cover, as it fits the topic. Frame at 2.2 s of the sales-gallery clip (largest, sharpest), same text and style as v1. Note: F10 prefers her looking at the camera; she chose this on purpose. `output/2026-12-22_day-7-reply-at-night_cover_v2.png`.
- Cover v3 (2026-12-22): Jasmine: "茉莉AI创业" bigger, the main line smaller. Series title 78 → 104 px, main line 138 → 112 px, 25 px more gap. `output/2026-12-22_day-7-reply-at-night_cover_v3.png`.
- Cover v4 (2026-12-22): Jasmine showed her Day 3 cover as the style to follow: big "茉莉AI创业 DAY 7" (110 px) in the middle, one small line under it ("客人半夜询问，他还在吗？", 58 px), thinner outline, no dark band. Same sales-gallery frame. `output/2026-12-22_day-7-reply-at-night_cover_v4.png`.
- Cover v5 (2026-12-22): Jasmine: the two lines were too close. Hook line moved from y 1215 to 1255. She approved this format for future covers ("如果改天你做封面，你就跟着这个 format"); saved as brand-sheet F11.
