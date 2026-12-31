# Reference Analysis: "AI Agent 有限公司" (5 AI agents as 5 employees)

- File: assets/references/ref-01.mp4 (uploaded 2026-12-14, from SnapInsta)
- Source / creator: Instagram @cindywanggo ("Cindy Go Lab"), identified from Jasmine's screenshot `assets/screenshots/cindywanggo_reels-grid_2026-12-14.png`
- URL (if any): one of the two Reels Jasmine sent (DgbYcZOI2P8 or Dg4885HR6hm); not confirmed which
- Platform: Instagram Reels
- Length: 79.15 s, 720x1280, 30 fps
- Date analyzed: 2026-12-14
- Why this reference was chosen: Jasmine's own pick, to learn her editing style
- Working files: `ref-01/transcript/` (Local Whisper Base: names are misheard, timings are good),
  `ref-01/sheets/` (frame every 0.5 s, 5 contact sheets)

Method: frame every 0.5 s (158 frames) read by eye; frame differences at 10 fps per screen
region; FFmpeg scene score per frame; EBU R128 loudness; 50 ms RMS windows; Local Whisper timings.

## 1. Summary
An explainer: the speaker frames 5 AI agents as 5 "employees" of one company. Almost the whole
video is a full-screen motion-graphics board with the speaker in a small circle. Every
sentence is mirrored by a graphic that builds while she says it.

## 2. Hook (0-3 s)
- Visual: face card in bottom 45 %; big "AI Agent" title on top; 5 ID-badge cards deal in one by one.
- Spoken line (exact words): 大家都愛講 AI Agent，但你真的搞懂它是什麼嗎？
- On-screen text: small grey line above the title rewrites with the voice: 大家都在講的 → 但你真的搞懂了嗎？
- Why it stops the scroll: a question in the first 1.4 s, plus 5 recognisable logos appearing by 1.5 s.

## 3. Structure and script
| Time | Section | What happens |
|------|---------|--------------|
| 0.0-3.3 | Hook | Title + 5 badges; question |
| 3.3-14.8 | Definition | Robot mascot, chips pop in ("回客戶信", "做報表"); "一般 AI vs AI Agent" 5-step flow fills icon by icon |
| 14.8-20.6 | Setup | Layout switch to circle PiP; "AI Agent 有限公司" + 5 empty badge slots fill one by one |
| 20.6-63.2 | 5 agents, 7.5-11.1 s each | Per agent: wipe in, badge + "它就像你的 [role]" label + task panel whose chips turn green with each verb |
| 63.2-73.3 | Recap | All 5 badges in a row; each lights up with "X 找 Y" |
| 73.3-78.0 | CTA | Comparison table builds; comment box types "挑員工"; "私訊你：完整比較表 ✓" |
| 78.0-79.2 | Stinger | Different full-face shot, 3D "Easy" sticker, big white outlined text 快試試吧！ |

## 4. Pacing and editing
- **FFmpeg scene detection:** the highest scene score is 0.196 (at 78.0 s). At the usual
  thresholds of 0.3 and 0.4 it finds **0 cuts**. Hard cuts are not how this video moves.
- **Big screen changes** (full-frame difference): 11, at 3.4, 7.0, 14.8, 20.6, 28.1, 35.9, 44.3,
  55.4, 63.2, 73.3, 78.0 s. That is **1.4 per 10 s**; "shots" between them: shortest 1.2 s,
  median 7.5 s, longest 11.1 s.
- **Graphic changes** (new element or state in the top area): 62 in 79 s, **7.8 per 10 s**,
  median gap 0.9 s, longest gap without a big change 5.9 s (8.9-14.8 s, where icons still fill in subtly).
- **Talking head:** pauses are cut very tight. Gaps between spoken phrases: median 0.12 s,
  longest 0.20 s, none over 0.3 s. Jump cuts are hidden under the same framing: a few visible
  ones (about 3.1, 5.2, 11.7 s). No zooms or punch-ins anywhere; the face framing never changes size.
- **Transitions:** 6 section wipes (20.6, 28.1, 35.9, 44.3, 55.4, 63.2 s): a coloured
  pastel panel (mint, peach, blue) slides diagonally across, **0.3-0.5 s** each. The face circle stays on top.
  One layout morph at 14.8 s (0.5 s): face card shrinks into the circle.

## 5. Captions and on-screen text
- **Script:** Traditional Chinese line, plus a smaller English line under every caption (51 of 51).
- **Chinese line:** bold, upright, rounded sans; white on a dark charcoal pill (#333333,
  rounded ends). Glyph height about 32 px of 1280 (2.5 % of frame height; ~48 px at 1080x1920).
  Pill height about 55 px (4.3 %).
- **English line:** white, about 18 px of 1280 (~26 px at 1080x1920), dark outline, no pill, 6 px below the pill.
- **Position:** centred. Face-card layout: pill centre at 85 % of height. Circle layout: 77 %.
- **Length:** 52 captions; Chinese characters (+ English words) per caption: min 4, **median 9**, max 14 (middle half 7-11).
- **Timing:** each caption on screen min 0.9 s, **median 1.5 s**, max 3.1 s (middle half 1.2-1.8 s).
  One caption per spoken phrase, changing exactly on the phrase. No word-by-word pop.
- **Case:** English is sentence case; product names in their own case (OpenAI, Gmail).
- **Highlight:** key words in lime green (about #9BF634) on 37 of 51 captions (73 %): usually 1 term
  of 2-6 characters (a role, a product, a verb); in 6 short captions the whole line is green.
  No size change, no animation on the highlight.

## 6. Visuals
- **Layouts (share of 79 s):**
  - Graphic top + face card bottom: 0-14.8 s (**19 %**). Card x 82-638 of 720 (77 % width),
    y 708-1280 (bottom 45 %), rounded corners, thin white border.
  - Full-screen graphics + face circle (PiP): 15.0-78.0 s (**80 %**). Circle ~185 px of 720
    (26 % of width), right side, at 58-72 % of height, white ring ~6 px.
  - Full face, no graphics: 78.0-79.2 s (**1.5 %**, stinger only).
  - Split screen: not used. Full-screen graphic with no face: not used.
- **Face presence:** the face is on screen in every sampled frame. The longest stretch without
  it is **0.4 s** (layout morph at 14.8-15.1 s); wipes pass behind the circle.
- **Graphic kinds:** ID-badge cards with company logos (5); flat white cards with soft shadow;
  pill labels ("它就像你的 + role" with the role underlined in lime); icon chips that turn lime
  in sync with each verb; real app logos (Gmail, Docs, Drive, Instagram, Threads); a robot mascot;
  rendered 3D character art; a progress-bar task list; a mini bar chart; a comparison table;
  a comment box with typing. Placed in the top 7-63 % of the frame, left-aligned grid, 32-40 px margins.
- **Motion:** elements fade + slide up / scale from ~90 %, **stagger 0.2-0.3 s**; badges "deal"
  in left to right; checkmarks tick; text types in. Exits: everything leaves at once with the wipe.
  No bouncing, no spinning, no camera moves on graphics.
- **Colour:** background warm off-white **#F3F1ED** with faint mint/lilac glows; accent lime
  **#9BF634**; text near-black; caption pill **#333333**; pastels per section (mint, peach, blue).
- **Face footage:** warm, soft daylight, natural grade; speaker centred, chest up.

## 7. Audio
- **Loudness:** integrated **-14.1 LUFS**, loudness range 2.1 LU (very even).
- **Voice:** 50 ms RMS median -18 dBFS during speech.
- **Bed:** the level between words never drops below -32 dBFS (quietest 5 %: -25 dBFS), so there is
  a continuous quiet bed about **7-10 dB under the voice**. I can't tell by measurement whether it is
  music or room tone: please confirm by ear.
- **Sound effects:** small level bumps (+4 to +6 dB) at the wipes (20.6, 28.2, 63.3 s), likely soft
  whooshes, but they overlap speech so I can't confirm. Not observed elsewhere.
- **Speaking speed:** 431 Chinese characters + 27 English words in 79 s = **5.8 per second**
  (6.0 per second of actual speech). Fast and even.

## 8. Call to action and ending
- 73.3-78.0 s: "我幫你整理成一張 AI Agent 比較表了 / 底下留言「挑員工」/ 我把完整的表傳給你":
  comment-keyword CTA for a DM lead magnet, shown as a table + comment box typing the keyword.
- 78.0-79.2 s: 1.2 s stinger "快試試吧！" in a different full-face shot.

## 9. What to adopt / adapt / avoid
| Element | Adopt / Adapt / Avoid | Notes |
|---------|-----------------------|-------|
| One caption per phrase, ~9 chars, 1.5 s, lime keyword | Adopt? | Very consistent across all 52 |
| Bilingual caption (EN line under ZH) | Ask | Doubles work; clear international reach |
| Circle PiP + full-screen graphics for 80 % | Ask | Very high graphics workload per video |
| Mock UI panels (browser window, task app, comment box) | Ask | Jasmine's rule bans "fake app screens" |
| Serif type on title and badge names | Ask | Upright, not italic; Jasmine bans italic serif |
| 3D "Easy" sticker stinger | Ask | Possibly "over-animated" by Jasmine's rule |

## 10. Suggestions for Jasmine (not approved)
- See the draft `brand-sheet.md` (2026-12-14), open questions at the end.
