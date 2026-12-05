#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
bash source/java/run.sh
# Install/recreate local licensed Kokoro/Whisper models with source/voice/setup.sh
# only when regeneration is intended. The frozen narration/timestamps are retained.
python source/audio/mix.py
python source/animation/render.py --render-silent
python source/mux.py
python source/write-narration-script.py
python source/qa/verify.py
# Inspect actual decoded QA, then update the truthful verification report/status.
# After report/source freeze, run:
# python source/deliver.py --packages
# python source/deliver.py --finalize
# No command here publishes, deploys, uploads, or supplies auditory acceptance.
