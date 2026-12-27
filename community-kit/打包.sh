#!/usr/bin/env bash
# Build one zip per skill (for claude.ai upload) and one zip of the whole kit.
# Usage: ./打包.sh OUT_DIR
set -euo pipefail
out="${1:?usage: ./打包.sh OUT_DIR}"
mkdir -p "$out"
here="$(cd "$(dirname "$0")" && pwd)"
cd "$here/skills"
for d in */; do
  d="${d%/}"
  rm -f "$out/$d.zip"
  zip -qr "$out/$d.zip" "$d"
done
cd "$here/.."
rm -f "$out/Jasmine-AI-工具包.zip"
zip -qr "$out/Jasmine-AI-工具包.zip" community-kit -x 'community-kit/打包.sh'
ls -la "$out"
