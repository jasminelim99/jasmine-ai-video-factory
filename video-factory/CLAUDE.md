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

## Production workflow

Nothing in this workflow requires a video to exist before folders or plans are created.

1. **Intake.** Jasmine places the original video in `sources/`.
   Name: `YYYY-MM-DD_short-topic.ext` (lowercase, hyphens, no spaces).
2. **Create the project.** Make `edit/YYYY-MM-DD_short-topic/` with:
   ```
   edit/YYYY-MM-DD_short-topic/
   ├── plan.md          edit plan: goal, platform, hook, structure, references used
   ├── transcript/      Local Whisper output (txt, json, srt)
   ├── working/         intermediate files, project files, captions
   └── output/          final renders
   ```
   Do not copy the source video into the project; refer to it by its path in `sources/`.
3. **Transcribe** with Local Whisper only:
   `tools/local-whisper video-factory/sources/<file> --out-dir video-factory/edit/<project>/transcript`
   If it fails, report the error and stop.
4. **Plan.** Write `plan.md` from `brand-sheet.md` and any relevant reports in
   `reference-analysis/`. List any `TBD` or unapproved choices and get Jasmine's go-ahead.
5. **Edit** in `working/`. Captions come from Local Whisper's `words` / `.srt`.
6. **Render** to `output/`. Name: `YYYY-MM-DD_short-topic_<platform>_v<N>.mp4`.
   Never overwrite an earlier version; increase `v<N>`.
7. **Review.** Report what was made, where, and any deviations from `brand-sheet.md`.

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
- Spoken line: 
- On-screen text: 
- Why it stops the scroll: 

## 3. Structure and script
| Time | Section | What happens |
|------|---------|--------------|
|      |         |              |

## 4. Pacing and editing
- Average shot length / cut frequency: 
- Jump cuts, zooms, punch-ins: 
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
