#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
bash source/java/run.sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/align.py
python3 -m venv source/animation/.venv
source/animation/.venv/bin/pip install -r source/animation/requirements.txt
source/animation/.venv/bin/python source/animation/audio_mix.py
source/animation/.venv/bin/python source/animation/render.py --render
source/animation/.venv/bin/python source/animation/validate.py
source/animation/.venv/bin/python source/animation/report.py
# Inspect real encoded evidence; complete actual review records and freeze sources/reports.
# Then run source/animation/.venv/bin/python source/animation/deliver.py
# Never claim listening acceptance. No push/upload/scheduling/publication is performed.
