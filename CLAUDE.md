# Jasmine AI Video Factory

## Transcription policy: Local Whisper ONLY

All audio and video transcription in this project runs locally with **`tools/local-whisper`**.

- **Never** use the `openai-whisper-api` skill, `api.openai.com`, or any other online or paid
  transcription service (Groq, Deepgram, AssemblyAI, Google Speech, ElevenLabs, etc.).
  The skill is denied in `.claude/settings.json` and a PreToolUse hook blocks these calls.
- **No fallback.** If Local Whisper fails, report the error to the user and stop. Never switch
  to an online service, and never use a paid service silently.
- Do not use other transcription engines (`whisper` CLI directly, `npx hyperframes transcribe`)
  for project work; use `tools/local-whisper` so models, defaults and outputs stay consistent.
  For HyperFrames captions, build caption words from the `words` in local-whisper's JSON.
- **Remotion captions:** never run `remotion whisper transcribe` or add `@remotion/whisper-webgpu`.
  Transcribe with `tools/local-whisper`, then import its `<name>.srt` into Remotion
  (see the remotion-captions skill's "import SRT captions" guide) or map its JSON `words`.
- Do not download a missing Whisper model without asking the user first.

### Usage

```bash
tools/local-whisper INPUT                     # auto model, auto-detect Chinese/English
tools/local-whisper INPUT --language zh       # force Simplified Chinese
tools/local-whisper INPUT --language en
tools/local-whisper INPUT --model turbo       # best accuracy (must be downloaded)
tools/local-whisper INPUT --model base        # faster, less accurate
tools/local-whisper INPUT --out-dir DIR --formats txt,json,srt
```

In cloud sessions the setup script links the global `local-whisper` command (and the
local-whisper skill's script path) to this same file, so both commands behave identically.

- **Models:** `--model auto` (default) uses `turbo` if it is already downloaded, otherwise `base`.
  The setup script pre-loads only `base`, so fresh sessions use Base; Turbo (about 1.5 GB) is
  optional and is not downloaded automatically. Models live in `~/.cache/whisper/`.
  If a chosen model is not downloaded, the tool stops and says so; it only downloads with
  `--allow-download`, which needs the user's approval.
- **Inputs:** OGG, MP3, M4A, WAV and other audio, plus MP4/MOV and other video. FFmpeg extracts
  the audio (16 kHz mono) before transcription.
- **Outputs** (default `./transcripts/<input name>/`): `<name>.txt`, `<name>.timestamped.txt`,
  `<name>.json` (text, phrases, segments, word timings), `<name>.srt`.
- **Network isolation, in this order:** (1) check that the chosen model file exists;
  (2) only if it is missing *and* `--allow-download` was given, download it from Whisper's model
  server (`openaipublic.azureedge.net`) and verify its SHA-256 — if the download or check fails,
  the tool deletes the partial file, reports the error and stops; (3) cut off the process's network
  (proxy variables pointed at a dead port, and every non-local socket connection and DNS lookup
  refused); (4) extract audio, load the model and transcribe fully offline. Transcription never
  has network access, with or without `--allow-download`, so audio cannot leave the machine.
- Chinese output is steered to Simplified characters; still check names and slang by ear.
