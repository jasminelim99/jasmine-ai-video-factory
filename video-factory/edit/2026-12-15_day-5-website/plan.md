# Plan: 茉莉AI创业 Day 5 (cake shop website)

- Language: Chinese (as in her Day N series). Target length: about 25 s (script.md).
- Style: brand-sheet Part F (Day N); captions F4; SFX F8 from assets/sfx/day-n.
- Script: script.md (A version + "送指令" CTA).

## Footage received 2026-12-15 (stored in sources/, b-roll, no usable speech; original audio muted)
| File | Content | Planned use |
|---|---|---|
| 2026-07-30_broll-property-showroom-wave_IMG_6017.mov (4.9 s) | selfie at a property showroom model, waving | line 4 "以前…" with 咔嚓, in white frame |
| 2025-11-19_broll-mall-led-selfie-smile_IMG_8669.mov (6.8 s) | mall LED wall selfie, smiling | line 2 / line 5 behind her voice |
| 2025-01-09_broll-walking-selfie-outfit_IMG_8710.mov (5.2 s) | walking selfie, outfit | line 3 title "Day 5" |
| 2025-01-13_broll-mirror-selfie-peace_IMG_8873.mov (10.2 s) | mirror selfie, peace sign | spare; save for future |
| 2024-12-19_broll-wine-toast_IMG_7714.mov (12.2 s) | wine toast | line 9 ending (CTA) |
| 2026-12-15_screenrec-ipad-open-melle-site-scroll.mov (9.5 s, 1920x1342, 120 fps) | iPad Safari: types the site address, opens it, scrolls home to footer | line 1 (finished site on a real device); not an AI-typing clip |
| 2026-12-15_screenrec-ipad-typing-to-claude.mp4 (12.9 s, silent) | iPad Claude app: dictates and sends "帮我做一个 AI 的网站" | line 6, cropped tight to the input box so the sidebar (other chat titles) is not shown |

Site screens: working/site/ (captured from melle-patisserie.vercel.app).

## Still needed
- Her voice for the script: either the 3 talking selfies (lines 2, 5, 9) or one voice-over recording of the whole script, laid over the b-roll above.
- [X 小时] = 两个小时 (Jasmine, 2026-12-15).
- OK for line 8 (cart instead of WhatsApp).

## Render log
- v1 (2026-12-15): 30.9 s, no music, -14.4 LUFS.
  - Voice pauses trimmed (working/audio/cuts.json); 0.7 s gap after the hook for 哔 + title.
  - Captions: Noto Sans SC Black (思源黑体), white with black outline, chunked to her speech. Chosen as the closest free match to her 剪映 font; the exact 剪映 font name is unknown.
  - Title: "茉莉AI创业 DAY 5" plus subtitle "2小时做好一个蛋糕网站", mid-frame like her Day 3. The subtitle wording is mine, not approved.
  - Face PiP (circle, bottom right) over all website screens, from IMG_8669. It is b-roll, so her lips do not match the voice.
  - SFX: 15 哔, 03 咔嚓, 07 啵, 06 打字, 10 鼠标, 08 叮.
  - The site shows no "提早几天预订" info, so that line shows the size options on the product page.
- v2 (2026-12-15): 30.4 s, no music, -14.3 LUFS. Jasmine asked to follow her original Day N flow.
  - Opening: IMG_8669 selfie full-screen with "茉莉AI创业 DAY 5" and hook "以前要几千块的网站 / 我2小时用AI做好" (hook #1 of her two picks, chosen by Claude). Speech captions hidden while the title is up.
  - No 0.7 s gap, 哔, polaroid or 咔嚓. "以前…" is a plain colour clip (IMG_6017) with captions. "但是这边…" uses IMG_8873.
  - SFX: 05 vlog opening, 07 啵, 06 打字, 10 鼠标, 08 叮.
  - Cover: output/2026-12-15_day-5-website_cover_v1.png (first frame).
- v3 (2026-12-15): 24.4 s, no music, -14.3 LUFS. Jasmine asked to cut the pauses and speed the voice to 1.2x.
  - Every pause of 0.15 s or more is cut down to 0.10 s (working/audio/cuts_v3.json); then the voice runs at atempo 1.2, which keeps her pitch.
  - Visuals and captions follow the new time map (renderer O() divides by the tempo); zoom moves shortened to fit.
- v4 (2026-12-15): v3 picture with her music. 24.4 s, -14.5 LUFS.
  - Music: assets/music/2026-12-15_day-5-bgm_from-jasmine.mov (instrumental, 35.6 s, sent by Jasmine), from 0 s, 1.3 s fade-out.
  - Her mix rule: voice 100, music 20-30 (剪映 volume). Music set to 25% amplitude (-12 dB) against the voice.
  - SFX 5 dB louder than v3 (she found them too quiet).
- v5 (2026-12-15): v4 remixed to match her Day 3 balance (she found v4's music too far under the voice, not blended).
  - Measured with the same method on both: Day 3 voice is about 10.0 dB above the music; v4 was 15.5 dB; v5 is 10.2 dB (music at 55% amplitude, about -5 dB). -14.9 LUFS.
- v6 (2026-12-15): 24.4 s, -14.9 LUFS, v5 audio balance. Font kept (Jasmine: 字体 OK).
  - Opening shows the cake site while she says "做这个蛋糕网站我只花了两个小时" (she asked: the picture there should be the website; the cover stays her selfie, cover_v1).
  - Title "茉莉AI创业 DAY 5" types in letter by letter (0.05 s each, typing SFX); the hook line zooms in gently (0.82→1, 0.28 s) at 0.72 s.
  - Jasmine approved v6 on 2026-12-15 ("这个版本我看了是 OK 的").
- v7 (2026-12-15): v6 plus an end card for the last 2.2 s, from "我把指令发给你" to the end (Jasmine picked this from my upgrade list).
  - Card text: "留言「网站」" (150 px) and "→ 我送你指令" (88 px), white with black outline, placed low over her body so it does not cover her face.
  - Each line zooms in gently (0.82→1); the second line starts 0.15 s after the first. The speech caption is hidden while the card shows.
  - A 叮 (08_ding-keypoint, +6 dB) plays at 22.14 s, mixed onto mix_v6 (alimiter level=0, so it does not auto-raise the mix). -14.8 LUFS overall.
- v8 (2026-12-15): new CTA. Jasmine dropped "留言送指令" because yesterday's video was also "留言送清单". The CTA is now a sales lead: whoever DMs "蛋糕" gets a sales reply, not a freebie.
  - Her new recording: sources/2026-12-15_day-5-voiceover-cta-dm-cake.m4a (4.7 s). Local Whisper heard "如果你想要有这样子的一个网站，留言办告"; she was asked to say "DM 我「蛋糕」", and the card follows that until she confirms.
  - Cuts: working/audio/cuts_v4.json. Same v3 cuts up to 26.85 s, then the new line in place of "所以留言网站，我把指令发给你". 1.2x speed, same voice chain → voice_final_v4.wav.
  - End card: "想要这样的网站？" from "这样子的一个网站", then "DM 我「蛋糕」" pops in with a 叮 (+6 dB). mix_v8: same recipe as v6, -14.7 LUFS. 24.7 s.
- v9 (2026-12-15): Jasmine asked to keep the new CTA voice line and cut its pauses too. The lead-in silence (0.45 s) is removed, and the 0.17 s pause after "网站" is cut to about 0.08 s (cuts_v5.json, voice_final_v5.wav, mix_v9.wav). No pause of 0.12 s or more is left after 19 s. 24.4 s, -14.7 LUFS.
- v10 (2026-12-15): Jasmine confirmed the last line says "留言蛋糕", so the caption and end card change from "DM 我「蛋糕」" to "留言「蛋糕」". The audio is still mix_v9. 24.4 s.
- 2026-12-15: at Jasmine's request, only v10 is kept. Renders v1-v9 and the old intermediate audio (mix_v1-v8, voice_final to voice_final_v4, voice_raw, voice_cut) were deleted; this log keeps their recipes.
