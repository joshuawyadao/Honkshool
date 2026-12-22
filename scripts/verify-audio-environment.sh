#!/bin/sh
# Exercise the preparation lock without downloading voices or generating audio.
set -eu
cd "$(dirname "$0")/.."
python3.11 -I -c '
import platform, sys
if (sys.platform, platform.machine(), sys.version_info[:2]) != ("darwin", "arm64", (3, 11)):
    sys.exit("The narration lock requires native macOS arm64 and Python 3.11.")
'

work=$(mktemp -d "${TMPDIR:-/tmp}/honkshool-audio.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
python3.11 -I -m venv "$work/env"
python="$work/env/bin/python"
"$python" -I -m pip --isolated --disable-pip-version-check install --no-input \
  --require-hashes -r tools/audio/requirements-macos-arm64-py311.txt
"$python" -I -m pip --isolated check

HOME="$work" HF_HOME="$work/hf" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 \
  "$python" -I -c '
from importlib.metadata import version
from kokoro import KModel, KPipeline
from phonemizer.backend.espeak.wrapper import EspeakWrapper
import espeakng_loader
print("Offline imports succeeded with Transformers", version("transformers"))
'
