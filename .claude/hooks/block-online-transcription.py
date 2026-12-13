#!/usr/bin/env python3
"""PreToolUse guard: this project transcribes with Local Whisper only.

Blocks (exit 2) any attempt to use the openai-whisper-api skill, or a shell
command that targets an online/paid speech-to-text API. Everything else passes.
"""
import json
import re
import sys

BLOCKED_SKILLS = {"openai-whisper-api"}

BLOCKED_COMMAND_PATTERNS = [
    r"openai-whisper-api",                       # the API skill and its transcribe.sh
    r"api\.openai\.com/v1/audio",                # OpenAI transcription / translation endpoints
    r"/audio/(transcriptions|translations)",     # any OpenAI-compatible STT endpoint
    r"audio\.(transcriptions|translations)\.create",  # OpenAI SDK calls
    r"api\.groq\.com/openai/v1/audio",
    r"api\.deepgram\.com",
    r"api\.assemblyai\.com",
    r"api\.rev\.ai",
    r"speech\.googleapis\.com",
    r"api\.elevenlabs\.io/v1/speech-to-text",
    r"api\.gladia\.io",
    r"api\.speechmatics\.com",
]

MESSAGE = ("Blocked by project policy: transcription in this project runs with Local Whisper only "
           "(tools/local-whisper). Online or paid transcription services, including the OpenAI "
           "Whisper API, must not be used. If Local Whisper fails, report the error to the user and stop.")


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    tool = data.get("tool_name", "")
    inp = data.get("tool_input") or {}
    if tool == "Skill":
        name = str(inp.get("skill", "")).split(":")[-1].strip()
        if name in BLOCKED_SKILLS:
            print(MESSAGE, file=sys.stderr)
            return 2
    elif tool == "Bash":
        cmd = str(inp.get("command", ""))
        for pat in BLOCKED_COMMAND_PATTERNS:
            if re.search(pat, cmd, re.IGNORECASE):
                print(MESSAGE, file=sys.stderr)
                return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
