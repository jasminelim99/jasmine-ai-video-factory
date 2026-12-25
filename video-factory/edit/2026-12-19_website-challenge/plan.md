# 2026-12-19 Website challenge launch Reel (talking head)

- Language: Chinese (Mandarin with some English). Format: Day N (brand-sheet F9), talking head this time.
- Target length: about 30-35 s at 1.2x (my suggestion; not yet confirmed).
- Jasmine changed the offer while filming: **3 owners (not 5)**, picked by lucky draw on **27 Dec**. Entry: follow her, tag one friend in the comments, say what business they run, repost to their Story. content-plan.md still says 5; update once she confirms.

## Takes (sources/, filmed 2026-12-19; Local Whisper base, zh, in transcript/)
| Section | Takes | Pick | Why |
|---|---|---|---|
| Hook: 今天我要做一个挑战，就是免费帮三位老板做网站，喜欢才付钱。如果今天你的生意没有网站的话，那这个影片就是给你的。 | IMG_9419, IMG_9421 | IMG_9421 | 9419 breaks after "三位老板" (0.3 s) and starts "做网站" in the next breath; 9421 says "三位老板做网站" in one phrase |
| Intro: 茉莉AI创业的第五天，我最近在用AI帮小生意做网站。不限任何的行业，就只要是想让生意可以被看见。 | IMG_9424 | IMG_9424 | only take. **She says "第五天" but Day 5 is the cake-website Reel**; ask her |
| Offer: 免费帮你做一个首页。你喜欢才付钱，不喜欢没有关系。砂拉越或者是西马都可以。 | IMG_9425 | IMG_9425 | only take |
| Condition + how to join | IMG_9430, IMG_9431 | 9431 for the condition (0-5 s), 9430 from "如果有想要参加这个challenge的老板们" (7.1 s) to the end | 9431's condition line is cleaner ("这次的小小条件…录下来…分享在IG"); 9430's join part is cleaner ("想要参加" vs 9431's "想要follow去参加") and ends with "公布在IG" |
| Bye: 拜拜，我们下集见 | IMG_9432 | IMG_9432 | only take |

## Jasmine's answers (2026-12-19)
- 3 owners is final (her video says 3). It is **Day 6** (Day 5 was the cake website); content-plan.md updated.

## Edit (F9 Day N format, talking head)
- Cuts: `working/build_cuts.py` → `working/audio/cuts_v1.json`. Pauses found by `working/pauses.py` (20 ms RMS, p10+8 dB, ≥0.15 s) are cut to about 0.10 s.
- "的第五天" is cut out of IMG_9424 (0.745-1.80 s), so she says "茉莉AI创业，我最近在用AI…"; the typed title shows "茉莉AI创业 DAY 6". Checked with Local Whisper: no "第五天" left.
- Take loudness matched to about -26 LUFS before the cut (the hook take is closer to the phone and 4 dB louder).
- `working/build_base.py`: trims video and voice together (jump cuts), concat, then 1.2x (setpts + atempo). The base video stays in the scratchpad (rebuildable).
- `working/build_mix.sh`: voice chain highpass 80 → afftdn → loudnorm -14; her Day 5 music (assets/music, 35.6 s) played twice with a 1 s crossfade to cover 39.7 s, at 0.55, 1.3 s fade-out; SFX: 06 typing (title), 07 啵 ("喜欢才付钱" line), 10 mouse click (website), 13 list clicks (4 site cards, 4 join steps), 08 叮 ("抽出 3 位老板").
- Picture (`working/render/index.html`):
  - 0-5.2 s: her face, title "茉莉AI创业 DAY 6" types in; "免费帮 3 位老板做网站" zooms in at 0.72 s; "喜欢才付钱" pops at 4.12 s with 啵.
  - "我最近在用AI帮小生意做网站": Melle Pâtisserie scroll (Day 5 capture) with her live face in the circle.
  - "不限任何的行业…": the four real site previews from jasmine-ai-solutions.vercel.app (wedding, CoolAir, beauty, Melle; `working/site/`), each with an industry label.
  - Gentle 1.08 punch-in on alternate sections to soften the jump cuts.
  - Join steps build as a checklist at the top (Follow 我 / Tag 三位朋友 / 留言你做什么生意 / Repost 到你的 Story) and stay to the end.
  - End card from "我就是会抽出": "12月27日" then "抽出 3 位老板" with 叮.
- Jasmine confirmed (2026-12-19): it is "tag 三位朋友" (three friends). the wedding/beauty screen recordings she offered could replace the still previews.

## Render log
- v1 (2026-12-19): 39.7 s, -14.9 LUFS, peak -1.9 dBFS.
- v2 (2026-12-19): Jasmine's notes on v1: captions should come in short separate chunks like her Day 1/Day 3, not a whole line; add an attention hit at the start "跟着我之前教你的方式".
  - Captions re-cut to 2-6 character chunks on the Local Whisper word timings (her Day 3 style, F4).
  - 0.35 s lead-in: her first frame snaps from 1.18x to 1x zoom with h04 "噔" (-10 dB) and h02 heartbeat (-12 dB, fades out from 1.4 s), as in Part G; the title types in after it. `build_mix.sh` takes the lead as a 3rd argument.
  - 40.1 s, -14.8 LUFS, peak -1.8 dBFS.
  - She said she may re-record "茉莉AI创业的第六天"; until then the cut version stays.
- 2026-12-19: Jasmine asked for happier music and sent a screen recording of someone else's Reel for its music only ("其他东西你不要加先"). The person in it talks over the music from 3.8 s to the end (Local Whisper), so only 0-3.7 s is music alone; the track cannot be cleanly taken out without a separation model (not installed; not downloaded). Asked her for the song name / original file, or to add it from the IG music library when posting.
- v3_no-music (2026-12-19): v2 with "Tag 三位朋友" (caption and checklist), no music, SFX kept. 40.1 s, -16.1 LUFS. `build_mix.sh` reads MUSVOL (default 0.55).
- v4_no-music (2026-12-19), Jasmine's notes on v3:
  - Opening sound: no "咚咚" (h04 + heartbeat). She wants the heavier "叮" from her multi-effect clip: h01 (tonal, about 453 Hz, long ring) at -4 dB, trimmed to 2.4 s with a 1 s fade. h02 heartbeat removed.
  - No "茉莉AI创业" caption in the middle (the title already says it), unless she re-records that line.
  - "免费帮 3 位老板做网站" now appears at 2.12 s, when she says "免费", not before.
  - Face circle over the website zoomed out (head and shoulders, not just the face).
  - Still no music: she will find the track in 剪映 and send it.
  - 40.1 s, -16.1 LUFS. v1-v3 renders and mixes were deleted (recipes above); they can be rebuilt.
- v5 (2026-12-19): v4 picture with the happy music Jasmine sent (assets/music/2026-12-19_day-6-bgm-happy_from-jasmine.m4a, from her 剪映 clip, 60.2 s, instrumental; gitignored). Played once from 0 s, no loop.
  - Her ask: voice louder, music softer, but blended, not choppy. Static levels (no ducking), as in F6: voice +1.8 dB after loudnorm (-13.9 LUFS); music about 10 dB under (about -24 LUFS). The track's first 16 s are about 6 dB softer, so they get 3 dB more (0.36 → 0.255 over 16-17 s). 0.3 s fade-in, 1.3 s fade-out.
  - `build_mix.sh` now reads MUSIC, MUSEXPR and VOICEGAIN. 40.1 s, -14.0 LUFS, peak -1.8 dBFS.
- v6 (2026-12-19): Jasmine: the face-only stretch at "砂拉越或者是西马…录下来" is dull; add pictures. Audio is mix_v5.
  - "砂拉越或者是西马都可以": split screen, top IMG_4252 (dad walking the street at dusk, read as Sarawak) labelled "砂拉越", bottom IMG_8669 (mall LED selfie, read as KL) slides in at "西马"; caption sits on the seam. Locations are my reading; ask her.
  - "我可以把做网站的过程录下来，然后分享在IG": her Day 5 iPad screen recordings on a card (typing to Claude, then opening the Melle site), face circle on.
  - 40.1 s.
- v7 (2026-12-19): Jasmine found the two clips for "砂拉越或者是西马" odd and asked whether to use flags. Flags don't fit (西马 has no flag of its own), so it is now a Malaysia map (Natural Earth 1:50m countries, public domain; `working/site/malaysia_map.svg`): Malaysia in red, neighbours light grey, edges faded. Pin "砂拉越" pops at "砂拉越", pin "西马" at "西马"; caption at the top, face circle on. Audio mix_v5. 40.1 s.
- v8 (2026-12-19): Jasmine: at "做网站的过程录下来" show her Jasmine AI Solutions site, not the cake site. After the iPad typing clip, the card now scrolls jasmine-ai-solutions.vercel.app (captured with Playwright at 1280x893, 60 frames, scratchpad). Audio mix_v5. 40.1 s.
- v9 (2026-12-19): Jasmine asked to cut the spoken "茉莉AI创业" before "我最近在用AI帮小生意做网站". cuts_v2.json starts IMG_9424 at 1.80 s; voice_raw_v2.wav; mix_v9 (SKIPMS=621: SFX after 8.6 s move 0.621 s earlier). The renderer keeps the old timeline and skips old 8.600-9.221 s, so captions and pictures stay in sync. 39.4 s, -14.1 LUFS, peak -1.9 dBFS.
- 2026-12-19: Jasmine approved v9 overall ("整体是 OK 的"; my score 8.5). IG caption in `ig-caption.md`. Cover v1: frame from IMG_9421 at 11.6 s (sharpest smiling frame), title "茉莉AI创业 DAY 6 / 免费帮 3 位老板 / 做网站 / 喜欢才付钱" inside the 3:4 grid area (y 240-1680), dark band behind. It is a video frame; offered to remake it from a selfie if it looks soft.
- 2026-12-19: at Jasmine's request only v9 (reels) and cover_v1 are kept. Renders v4-v8, mix_v4/v5 and voice_raw_v1 were deleted (recipes above; v1-v3 were deleted earlier).
- Cover v2 (2026-12-19): Jasmine found cover v1 "太长"; title shortened to "茉莉AI创业 DAY 6 / 免费帮 3 位老板 / 做网站" ("喜欢才付钱" dropped), band made smaller.
- Cover v3 (2026-12-19): Jasmine wanted a nicer photo with her eyes on the camera. Frame from IMG_9421 at 0.67 s (smiling at the camera, fist up for "挑战"), same short title as v2.
- 2026-12-19: Jasmine chose cover v3; v1 and v2 deleted. Final: reels_v9 + cover_v3.
- v10 (2026-12-19): Jasmine felt the "过程录下来分享在IG" shot was a bit fast. Typing clip now plays 30 frames (about real speed) instead of 62; the Jasmine AI Solutions site holds on the top for 0.35 s, then eases down only to the services block (about 600 px) instead of 1400 px. Audio mix_v9. 39.4 s.
- 2026-12-19: Jasmine OK with v10; v9 deleted. Final: reels_v10 + cover_v3. Formula saved as brand-sheet F10.
- v11 (2026-12-19): Jasmine: the opening 叮 is too soft, only its tail is heard. h01 now +11 dB (was -4), starts 60 ms in so players do not clip the strike, trimmed to 1.8 s with the fade from 0.9 s; the strike is as loud as her voice (about -13 dB RMS). `build_mix.sh` reads DINGDB. Picture = v10. mix_v11, -14.0 LUFS.
- v12 (2026-12-19): Jasmine: the 叮 is still not loud enough, "可以开到 80-100 volume". h01 is now compressed (threshold -30 dB, ratio 6) and raised +26 dB, so the strike and ring are as loud as her voice (about -12 dB RMS, peak -3 dBFS before she speaks); fade from 0.55 s over 0.8 s so it clears her first words. mix_v12, picture v10.
- 2026-12-19: Jasmine approved v12 ("这个可以"); v10, v11, mix_v9 and mix_v11 deleted. Final: reels_v12 + cover_v3.
