# Video Factory: Production Workflow and Reference Analysis Rules

These rules apply to all work inside `video-factory/`. The root `CLAUDE.md` still applies
in full, including its **Local Whisper only** transcription policy: all transcription runs
through `tools/local-whisper`, never an online or paid service, and with no fallback.

## Folder map

| Folder | Contents | Rules |
|--------|----------|-------|
| `sources/` | Jasmine's original talking-head videos | Read only. Never edit, re-encode, rename or delete an original. |
| `assets/references/` | Reference Reels and inspiration videos (other creators) | Read only. For analysis only; never cut into Jasmine's videos. |
| `assets/screenshots/` | Visual references and screenshots | Read only unless asked. |
| `assets/logos/` | Jasmine's branding assets | Read only unless asked. |
| `edit/` | One subfolder per video project, plus its final outputs | All working files and renders go here. |
| `reference-analysis/` | One analysis report per reference video | One Markdown file per reference. |
| `brand-sheet.md` | Jasmine's approved editing style | Source of truth. Edit only with Jasmine's approval. |

**Keep originals and references separate.** Jasmine's own footage lives only in `sources/`;
other creators' videos live only in `assets/references/`. Never move, copy or mix files
between the two, and never use reference footage in an edit.

Videos and audio files are ignored by Git (`video-factory/.gitignore`); they stay on the
local machine. Markdown, logos, screenshots and project files are committed.

## Brand sheet rules

- `brand-sheet.md` is the only source of Jasmine's editing preferences.
- Never invent preferences. If a field is `TBD`, ask Jasmine, or state the assumption
  clearly in the edit plan and mark it as unapproved.
- Ideas from reference analysis are suggestions. They go into `brand-sheet.md` only after
  Jasmine approves them; record the date in its change log.

## Skills to use (Jasmine asked, 2026-12-20)

Use them without being asked, but only the one that fits the task at hand: not every skill
in every chat, and none for a quick question or a simple answer. The environment's setup
script installs them globally.

- **Planning content** (posts, Reels, carousels, captions, Stories, DMs, profile, insights):
  the Instagram skills `ig-plan`, `ig-reel`, `ig-caption`, `ig-carousel`, `ig-story`,
  `ig-dm`, `ig-reply`, `ig-comment`, `ig-profile`, `ig-audit`, `ig-viral`, `ig-repurpose`,
  and `ig-human` before showing a draft. They are written for English; adapt them to her
  Chinese. Her own rules still win: the 8-step copy structure in `content-plan.md`,
  no prices, a score of 8.5-9/10 before showing a draft.
- **Editing video:** the `effects` skill, inside the production workflow above and
  `brand-sheet.md`. Skip effects that break her rules: fake phone or app screens
  (`messages`, `apple-toggles`, `comment-box`, `tap`, `glass-widgets`, `reel-frame`) and
  italic serif text (`cover-star`, `huge-strike`, serif `backdrop-word`). Never run its
  `scripts/words.py`; take word timings from `tools/local-whisper` JSON.

## Copy style (Jasmine asked, 2026-12-26)

- Before writing any script, carousel or caption, read `copy-style.md` and write the first draft
  in her style (rules in its section 1).
- Every time Jasmine changes a line, record it yourself in `copy-style.md` section 2 (my draft →
  her change → why) and commit it in the same turn. Do not wait to be asked. If a new pattern
  shows, add it to the rules.

## Editing style (Jasmine asked, 2026-12-26)

- **First read the rules file for the video's kind** (Jasmine asked, 2026-12-29; finalised): `剪辑规则.md` for her IP videos (her face or voice: Day N, challenge, dad, AI tool, AI 30 秒变身); `AIGC剪辑规则.md` for fully AI-generated videos (e.g. the AIGC cat account; its details still to come from her). In `剪辑规则.md`: every editing detail she has corrected, by series, in one checklist. Follow it item by item. Never add an effect or element she did not ask for; ask first. Every new piece of editing feedback goes into its section and its log table in the same turn.

- Before editing any video, find its series and start from that series' approved format and
  template build, not from scratch. Copy the template's latest approved settings (speed, pause
  cuts, caption style, sfx and levels, music, transitions, cover):
  | Series | Format | Template build |
  |---|---|---|
  | 茉莉AI创业 Day N (voice-over) | brand-sheet F9, F11 cover | `edit/2026-12-22_day-7-reply-at-night/` latest version |
  | Day N talking head / challenge | brand-sheet F10, F11 cover | `edit/2026-12-19_website-challenge/` v12 |
  | Dad / family story | 剪辑规则.md section 4, brand-sheet Part G | `edit/2026-12-27_dad-three-sayings/` FINAL (v8, approved 2026-12-29) |
  | AI tool sharing (rare) | brand-sheet Part E | `edit/2026-12-14_claude-skills-website/` v12 |
- Read the "Edit feedback log" at the end of `brand-sheet.md` and apply every point to the first cut.
- Every time Jasmine gives editing feedback, record it yourself in the same turn, without being
  asked: the version note in that video's `plan.md`, and a row in the brand-sheet feedback log
  (series, what she said, what changed). She approved this logging on 2026-12-26; changing a
  formula rule itself still needs her OK.

## Production workflow

Nothing in this workflow requires a video to exist before folders or plans are created.

### Before editing: ask first

When Jasmine provides a talking-head video, ask these two questions before doing anything else:

1. **Language:** Chinese, English or mixed? (If she is not sure, auto-detect.)
2. **Target length** of the final video, e.g. 30-60 s for Reels/Shorts? (If she does not say,
   suggest a length based on the strongest highlights, and confirm it.)

Record both answers at the top of the project's `plan.md`.

### Steps

1. **Intake.** Jasmine places the original video in `sources/`.
   Name: `YYYY-MM-DD_short-topic.ext` (lowercase, hyphens, no spaces).
2. **Create the project.** Make `edit/YYYY-MM-DD_short-topic/` with:
   ```
   edit/YYYY-MM-DD_short-topic/
   ├── plan.md          edit plan: goal, platform, hook, structure, references used
   ├── transcript/      Local Whisper output (txt, json, srt)
   ├── working/         intermediate files, project files
   │   └── captions/    caption files built from Local Whisper word timings
   └── output/          final renders
   ```
   Do not copy the source video into the project; refer to it by its path in `sources/`.
3. **Transcribe** with Local Whisper only:
   `tools/local-whisper video-factory/sources/<file> --out-dir video-factory/edit/<project>/transcript`
   Add `--language zh|en` from Jasmine's answer (omit it to auto-detect). The default
   `--model auto` uses Turbo only if it is already downloaded, otherwise Base. Do not
   download Turbo (or any model) without Jasmine's approval. If it fails, report the
   error and stop.
4. **Plan** in `plan.md`, using `brand-sheet.md` and any relevant reports in
   `reference-analysis/`:
   - **Hooks and highlights:** the 3-5 strongest opening lines and key moments, with
     timecodes from the transcript.
   - **Rough cut list:** every cut as `in -> out` with a reason (long pause, repeated take,
     false start, filler). Use the JSON word timings for exact times.
   - **Captions:** style taken from `brand-sheet.md`.
   - **9:16 output plan:** crop and framing, caption position, resolution (1080x1920 unless
     `brand-sheet.md` says otherwise).
   - **Open questions:** any `TBD` or unapproved choices.
5. **Approval.** Show Jasmine the plan and wait for her approval before editing and rendering.
6. **Edit** in `working/`. Build captions from Local Whisper's JSON `words` (or the `.srt`)
   into `working/captions/`.
7. **Render** to `output/` with the tools already installed (FFmpeg, HyperFrames or Remotion).
   Do not install new dependencies for a single video.
   Name: `YYYY-MM-DD_short-topic_<platform>_v<N>.mp4`. Never overwrite an earlier version;
   increase `v<N>`.
8. **Review.** Report what was made, where, and any deviations from `brand-sheet.md`.

## Reference video analysis

1. Jasmine places the reference video in `assets/references/`.
   Name: `<creator-or-source>_<short-topic>.ext`.
2. Transcribe with `tools/local-whisper` if speech matters to the analysis.
3. Write one report per reference: `reference-analysis/<same-name-as-video>.md`,
   using the template below. Do not overwrite an existing report; add a dated section.
4. Separate what is observed from what is interpreted. Do not guess what cannot be
   seen or heard; write `Not observed`.
5. "Suggestions for Jasmine" are proposals only; they never change `brand-sheet.md`
   without approval.

### Report template

```markdown
# Reference Analysis: <title>

- File: assets/references/<file>
- Source / creator: 
- URL (if any): 
- Platform: 
- Length: 
- Date analyzed: 
- Why this reference was chosen: 

## 1. Summary
One or two sentences on what the video is and why it works.

## 2. Hook (0-3 s)
- Visual: 
- Spoken line (exact words): 
- On-screen text: 
- Why it stops the scroll: 

## 3. Structure and script
| Time | Section | What happens |
|------|---------|--------------|
|      |         |              |

## 4. Pacing and editing
- Average shot length / cut frequency: 
- Pauses removed? Jump cuts, zooms, punch-ins: 
- Transitions: 

## 5. Captions and on-screen text
- Style, font, size, color, position: 
- Emphasis / highlight method: 

## 6. Visuals
- Framing and camera: 
- B-roll, screenshots, graphics: 
- Color grade / lighting: 

## 7. Audio
- Music (mood, volume): 
- Sound effects: 
- Voice delivery: 

## 8. Call to action and ending
- 

## 9. What to adopt / adapt / avoid
| Element | Adopt / Adapt / Avoid | Notes |
|---------|-----------------------|-------|
|         |                       |       |

## 10. Suggestions for Jasmine (not approved)
- 
```

## Safety rules

- Never delete, overwrite or re-encode anything in `sources/` or `assets/references/`.
- Never overwrite an existing report, plan or render; create a new version instead.
- Do not download models, music or footage without asking Jasmine first.
