# Plan: Claude + Skills website Before / After

- Language: Chinese (Simplified captions) - to confirm
- Target length: ~25 s - to confirm
- Status: waiting for the talking-head video

## Material
- Before: `working/before/` (4 iPad screenshots, green editorial site)
- After (clean, recorded by Claude from https://jasmine-ai-solutions.vercel.app/ on 2026-12-14, 1280x800 viewport at 1.5x):
  - `working/after/after_clean-scroll_desktop.mp4`: full homepage scroll, 20.4 s, 1920x1200, 30 fps (use this)
  - `working/after/after-01_home.png`, `after-02_website-development.png`, `after-03_ai-solutions.png`,
    `after-04_about.png`: stills matching the 4 Before pages, for side-by-side
- After (Jasmine's iPad recording, backup): `working/after/after_screen-recording.mp4` (16.7 s, needs iPad UI cropped)
- Talking head: not received yet. Face shown as a small circle the whole video (Jasmine's request;
  differs from brand sheet B5, which opens with the face card)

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

## Script (from Jasmine, 2026-12-14)
今天用 Claude 设计网站的时候，我发现一个很有趣的东西！
Before 加入 Skills，做出来的网站是这样的。
After 加入 Skills 之后，效果竟然变成这样！
同样是 Claude，加入不同的 Skills，真的会带来不一样的效果。
这是我今天学习 AI 的一个新发现！
如果你也想了解更多 AI 工具和实际应用，记得关注我，我们一起学习 AI！
