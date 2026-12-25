# Plan: Claude + Skills website Before / After

- Language: Chinese (Simplified captions) - to confirm
- Target length: ~25 s - to confirm
- Status: waiting for Jasmine's voice recording (audio only)
- Review: Jasmine asked for a rendered draft (v1) to review instead of a written plan first

## Material
- Before: `working/before/` (4 iPad screenshots, green editorial site)
- After (clean, recorded by Claude from https://jasmine-ai-solutions.vercel.app/ on 2026-12-14, 1280x800 viewport at 1.5x):
  - `working/after/after_clean-scroll_desktop.mp4`: full homepage scroll, 20.4 s, 1920x1200, 30 fps (use this)
  - `working/after/after-01_home.png`, `after-02_website-development.png`, `after-03_ai-solutions.png`,
    `after-04_about.png`: stills matching the 4 Before pages, for side-by-side
- After (Jasmine's iPad recording, backup): `working/after/after_screen-recording.mp4` (16.7 s, needs iPad UI cropped)
- Voice: audio only (phone recording), not received yet
- No person on screen in this video (Jasmine, 2026-12-14). Differs from brand sheet B5 (face 100 %)
- Before/After: home pair (main, ~4 s), AI Solutions pair (main, ~3 s), Website and About pairs (~1 s each)
- 7 skill names pop in one by one (0.2-0.3 s apart) on "After 加入 Skills"
- Captions: 江城圆体 700W, Chinese only, #333333 pill, lime key term

## Skills used for the After site
From `jasminelim99/jasmine-ai-solutions`, branch `claude/jasmine-ai-website-design-h1ulpb`, `.claude/skills/`:

| Skill | Source | What it does |
|-------|--------|--------------|
| design-taste-frontend | leonxlnx/taste-skill (v2.5.1) | "Anti-slop" company websites: one system, real photos, quiet motion |
| gpt-taste | Leonxlnx/taste-skill-classics | Layout variety, AIDA page structure, GSAP scroll motion (runs only when called by name) |
| impeccable | pbakaus/impeccable | Design, critique, audit and polish of interfaces |
| frontend-design | not in skills-lock.json | Distinctive visual direction and typography, avoids template defaults |
| landing-page-design | not in skills-lock.json | Hero, CTA and conversion layout rules |
| responsive-design | not in skills-lock.json | Container queries, fluid type, mobile-first layouts |
| ui-ux-pro-max | not in skills-lock.json | UI/UX rules: accessibility, colour, typography, components |

Checked: the branch's `index.html` contains "Running a Business Shouldn't Be This Complicated."
and its CSS uses purple #3B2785, matching the After recording.

## Script (approved by Jasmine, 2026-12-14; hook option A)
我只给 Claude 装了 7 个 Skills，
网站就从这样……变成这样。
没装 Skills 之前，是这个网站。
装了之后，配色、字体、排版全部换了，
连 AI 方案这一页，都变成真实的客户流程。
同样是 Claude，Skills 不同，结果就不同。
这 7 个 Skills 我整理好了，
留言「SKILLS」，我把清单传给你。
关注我，一起学 AI！

Notes: open on the After at 0 s; "从这样……变成这样" = Before → After flip. CTA means Jasmine DMs the
7-skill list to commenters. Do not call the After "better looking".

## Original script (superseded)
今天用 Claude 设计网站的时候，我发现一个很有趣的东西！
Before 加入 Skills，做出来的网站是这样的。
After 加入 Skills 之后，效果竟然变成这样！
同样是 Claude，加入不同的 Skills，真的会带来不一样的效果。
这是我今天学习 AI 的一个新发现！
如果你也想了解更多 AI 工具和实际应用，记得关注我，我们一起学习 AI！

## Render log

- **2026-12-14 reels_v1** (internal check only): blank card for ~0.2 s at 4.0 s. Fixed in v2.
- **2026-12-14 reels_v2**: first draft for review. 1080x1920, 30 fps, 22.56 s, -14.4 LUFS.
  - **Audio:** 4 pauses shortened to about 0.15 s, plus the lead-in trimmed (see `working/render/cuts.json`). Light denoise (`afftdn`), then `loudnorm` to -14 LUFS.
  - **Captions:** `working/render/timeline.json`. Timings are from Local Whisper (Base) word timings; the text follows the approved script. Base heard "靠/Sqs/扬" for "Claude/Skills/了".
  - **Visuals:** `working/render/index.html`, captured frame by frame by `capture.js` with Playwright. The After scroll is a real recording of the live site.
  - **Cover:** `cover_v1.png` had the keyword clipped at the edges; `cover_v2.png` is the one to review.
- **Deviations from the brand sheet:** no person on screen (B5); no music bed, because there is no licensed source yet (B7); the cover uses the Before/After cards in place of a person cut-out, and the kicker "Jasmine AI Solutions" is unapproved (Part C).
- **2026-12-14 reels_v3** (internal check only): music added, but the mix came out at -12.9 LUFS, above the -14 target. Fixed in v4.
- **2026-12-14 reels_v4**: v2 picture plus a music bed, mixed to -14.0 LUFS.
  - **Music source:** a video Jasmine uploaded on 2026-12-14. Only its music-only stretch was used (7.8–21.7 s, located with Local Whisper), saved as `working/music/bgm_extract_7.8-21.7s.m4a` (gitignored).
  - **Music bed:** looped once with a 0.6 s crossfade, faded out over the last 1.2 s, set at -23.5 LUFS (about 9.5 dB under the voice).
  - **Licence:** the song's licence is not cleared. Posting with the IG music library is the safer route.
- **2026-12-14 reels_v5**: v4 with `cover_v2.png` as the very first frame (1/30 s), so phones and IG show the cover as the default thumbnail. The audio is unchanged. Jasmine approved the v4 video.
- **2026-12-14 cover_v3 → v5:** Jasmine asked for her photo on the cover (brand sheet Part D).
  - **Source photo:** `founder-original.jpg` from her website repo (`jasmine-ai-solutions`, `assets/images/`). Cropped to head and shoulders.
  - **Cutout:** made without any model download. `working/render/founder-cutout.py` fits the backdrop colour, flood-fills the background from the edges, removes two enclosed backdrop pockets beside the neck, then feathers the edge. Output: `working/render/founder-cutout.png`.
  - **v3:** her head covered "IL" in the keyword. **v4:** moved her down, but the clip left hard edges above the title card. **v5:** soft fade above the title card; this is the one to review.
  - **Layout change:** the "7" icon slot now holds the Before/After pair in front of her chest.
- **2026-12-14 reels_v6:** v4 with `cover_v5.png` as the first frame.
- **2026-12-14 reels_v7 + cover_v6:** Jasmine did not want the closed-eye cartoon on the After home page.
  - **Cause:** the hero image on the live site is a looping animation (`assets/video/jasmine-mascot.mp4`), and the stills and scroll had caught closed-eye frames.
  - **New still:** re-shot the live home page with the animation paused at 3.5 s (eyes open, looking at camera) as `working/after/after-01_home_eyes-open.png`. The old still is kept.
  - **New scroll:** re-recorded with the same pause. Frames are in the scratchpad (`rec2/frames`): 1280x800 at 1.5x, 612 frames, 1.2 s hold, then an 18 s easeInOutCubic scroll over 9813 px.
  - **Video v7:** same edit and music as v6, with the eyes-open still and scroll, and `cover_v6.png` as the first frame.
- **2026-12-14 reels_v8:** the end card now has a username button (@jasminelim_99) in place of the grey "Claude · Skills · 网站" line. Everything else is the same as v7.

## Final (approved by Jasmine, 2026-12-14)
- **Video:** `output/2026-12-14_claude-skills-website_reels_v8.mp4`
- **Cover:** `output/2026-12-14_claude-skills-website_cover_v6.png` (for "Edit cover" in IG)
- **2026-12-14 lead-magnet PDF:** `output/jasminelim99_7-claude-skills_website-prompt_v2.pdf`, A4, 2 pages, for Jasmine's DM sequence tool.
  - **Content:** the same text as `cta-dm.md`.
  - **Source:** `working/pdf/skills-guide.html`, exported with `make-pdf.js`.
  - **Fonts:** 江城圆体 700W/400W, embedded. The 400W file comes from the npm package extracted in the scratchpad, so re-extract it in a new session.
  - **v1 (no suffix):** the "安装指令" heading was orphaned at the bottom of page 1 and the PDF ran to 3 pages; v2 fixes both.
- **2026-12-14 lead-magnet PDF v3:** step 1 now says "先订阅 Claude Pro" instead of "需要 Claude 付费方案" (Jasmine asked). `cta-dm.md` is updated to match.
- **2026-12-14 reels_v9:** zooms synced to the words in "它的配色、字体、排版全部都换了" (Jasmine asked).
  - **配色:** the card grows to 1000x960 and zooms to the purple nav button and lavender arch.
  - **字体:** zooms to the headline.
  - **排版:** zooms back out to the full page; then the real scroll plays for "全部都换了".
  - **Keyword pills:** the word being spoken is lime and earlier ones turn white; the pills are smaller and moved up to clear the caption.
  - Everything else is the same as v8.
- **2026-12-14 reels_v10:** v9, plus a second detail zoom for "真实的客户流程".
  - From "的" onward, the After AI-page card grows from its pair slot into a 1000x560 frame, and the Before card fades out.
  - The frame then pans along the 4-step example flow and ends on "Appointment confirmed" (crop width 1200 px, pan x0 60→680).
- **2026-12-14 reels_v11:** slower pacing; Jasmine found the before/after and 13–16 s parts too fast.
  - **2.5–7 s:** a single Before card for "网站就从这样". At "变成这样" the Before moves to the top slot and the After wipes in below it. At "没装Skills之前" the Before grows back. At "是这个网站" it zooms slowly into the old serif headline and green buttons, and the After zoom card wipes over it. This cuts the flips from 6 to 3; the old website and About pages were dropped here.
  - **13–16 s:** one About pair (Before at "同样是Claude", After at "Skills不同") in place of the website pair followed by the About pair. Then the home pair for "结果就不同", as before.
  - **Rule change:** this overrides the brand sheet's "new thing every 0.6–0.9 s" for screenshot comparisons, because Jasmine wants time to read them.
- **2026-12-14 reels_v12:** calmer opening (2–7 s); Jasmine said 13–16 s is now fine but the start was still a bit fast.
  - **What changed:** once the Before/After pair appears at "变成这样", the cards no longer move. At "没装Skills之前" the After dims to 35 %, and at "是这个网站" the Before zooms in place on its headline. Previously the Before grew back to a single card only 0.6 s after the pair appeared.
  - **Transition:** the next scene's After card wipes over both cards while they fade out.

## Final, updated (Jasmine approved the pacing, 2026-12-14)
- **Video:** `output/2026-12-14_claude-skills-website_reels_v12.mp4`. It replaces v8 as the version to post.
- **Cover:** `output/2026-12-14_claude-skills-website_cover_v6.png`.
