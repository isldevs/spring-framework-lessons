# Reproduce local Bean initialization narration

This folder contains original narration and objective speech-alignment evidence for the Bean initialization lesson dated November 30, 2026. The seven utterances use local Kokoro v1.0 ONNX, an 80% `am_puck` / 20% `am_fenrir` male style blend, and inference speed 1.02. All seven were freshly synthesized for this lesson. Whole utterance 6 was subsequently regenerated to say “Follow the initialization path.” The other six source WAVs retain their original hashes. No older-lesson scene audio was copied.

From the lesson directory, on a clean environment:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/align.py
```

These commands synthesize the current complete script from scratch. The retained final production command in `generation.command.json` instead used `--regenerate-scene 6` and retained this lesson’s other six source segments. `regeneration-check.json` records their before/after hashes.

The production run reused an existing local environment and shared cache. Exact commands, working directories, exit records, installed freeze, version metadata and model/style-bank/ASR hashes are retained. `models.sha256` pins Kokoro and its style bank; `asr-model.json` pins the independent `small.en` snapshot, which `qa.py` verifies before recognition. `setup.sh` downloads public licensed model/style files and checks their hashes. No paid API is used. Environments, models, caches, bytecode and temporary symlinks are excluded from repository artifacts; download scripts and locks remain.

Literal synthesis inputs are in `../script-input.json`. `generate.py` creates source segments, clean `narration.wav` and sample-derived utterance boundaries. `align.py` compares unprompted recognition with those inputs and fails on unexpected lexical differences. Current recognition has 83 reference and 83 observed normalized tokens with zero edits and no display mappings. Normalization lowercases, strips apostrophes and separates punctuation/hyphens. The raw ASR remains intact. Eighteen captions contain 3–7 words each, using observed word windows and source sample edges. The current raw ASR has no zero-duration words. Its approximate “Thanks” onset is 36.64 s; the closing caption begins at the exact source segment start, 36.9 s.

The final WAV is 38.24075 s, 48 kHz mono PCM24, SHA-256 `f988ee2eb478ed78e8eed6186edb9ce9f4ba18186f2900a53750d25612d40f3c`. The minimum caption duration is 1.09075 s; the full hook spans 0–1.989625 s. The complete overview cue is 34.47 s, with a full reading hold from 34.9–36.9 s before “Thanks.” This intentional two-second hold adds reading time without slowing speech.

`current-verification.json` binds the final waveform, raw ASR, summary, literal script, caption timing, SRT, metrics and segment hashes. `current-environment-check.json` records successful model/style, four ASR-cache, nine license and current dependency-lock checks. The actual environment freeze matches both retained freeze files byte for byte. See `voice-provenance.json` and `voice-qa.md` for the final source record.

Kokoro model/style Apache 2.0 distribution and model-card evidence, plus kokoro-onnx MIT, Whisper MIT and faster-whisper MIT notices, are retained under `licenses/` and pinned in `licenses.sha256`. Local phonemization supports Kokoro inference. The model/style names do not establish perceived age or naturalness.

**Manual listening approval remains pending** for humanlike rhythm, joins and technical terminology. Recognition, waveform and pitch measurements do not establish auditory quality. Do not report voice approval or publication approval from this source stage alone.
