# Video Factory: production workflow

These instructions add to the root `CLAUDE.md`, whose transcription policy still applies in full:
transcribe with `tools/local-whisper` only, offline, never an online or paid service, no fallback.

## Folders

| Folder | Contents | In Git? |
|---|---|---|
| `01-originals/` | Your own raw talking-head recordings, one subfolder per video (e.g. `2026-12-14-topic/`) | Media no, notes yes |
| `02-references/` | Other creators' videos whose style you want to study, plus their analysis notes | Media no, notes yes |
| `03-transcripts/` | local-whisper output for originals: TXT, timestamped TXT, JSON (word timings), SRT | Yes |
| `04-edit-plans/` | Hooks, highlights and the rough-cut list for each video | Yes |
| `05-captions/` | Caption files built from local-whisper's word timings | Yes |
| `06-exports/` | Finished 9:16 videos | No |

Originals and references never share a folder. Video and audio files are ignored by
`video-factory/.gitignore`, so they stay on the machine and never go to GitHub.

## Before starting a video

When the user uploads a talking-head video, ask these two questions before doing anything else:

1. **Language:** Chinese, English or mixed? (If they are not sure, auto-detect.)
2. **Target length** of the final clip, e.g. 30–60 s for Reels/Shorts? (If they do not say,
   suggest one from the strongest highlights.)

Then read `brand-sheet.md`. Use only what the user has written there. Do not invent editing
preferences, caption styles or brand colours; if something the edit needs is blank, ask.

## Workflow

1. **Save the upload** to `01-originals/<date>-<topic>/`.
2. **Transcribe** with Base, offline:
   `tools/local-whisper 01-originals/<…>/<file> --model base --language <zh|en|auto> --out-dir 03-transcripts/<date>-<topic>`
   Do not download Turbo unless the user approves it.
3. **Hooks and highlights:** in `04-edit-plans/<date>-<topic>.md`, list the 3–5 strongest
   opening lines and key moments, with timecodes from the transcript.
4. **Rough edit plan** (same file): every cut as `in → out` with a reason: long pause, repeated
   take, false start or filler. Use the JSON word timings for exact times.
5. **Captions:** build dynamic captions from the JSON `words` (or the SRT) into
   `05-captions/<date>-<topic>.*`.
6. **9:16 output plan:** crop and framing, caption position and target resolution (1080×1920).
7. **Show the user steps 3–6 and wait for approval** before rendering.
8. **Render** to `06-exports/<date>-<topic>.mp4` with the tools already installed (FFmpeg,
   HyperFrames or Remotion). Do not install new dependencies for a single video.

## Reference video analysis template

Copy this into `02-references/<name>.md` for each reference video. Fill it from what the video
actually shows; leave a field blank rather than guess.

```markdown
# Reference: <creator / title>

- Source (link or file in 02-references/):
- Platform and length:
- Why it was chosen:

## Hook (first 3 seconds)
- Exact words:
- What is on screen:
- Why it works:

## Structure
| Time | Section | What happens |
|---|---|---|
| | | |

## Editing
- Pacing / cut frequency:
- Pauses removed? Jump cuts?
- Zooms, B-roll, sound effects, music:

## Captions
- Style (word-by-word, phrase):
- Font, size, colours, highlight:
- Position:

## Ending / call to action
-

## What to adopt
- (only items the user agrees with go into brand-sheet.md)
```
