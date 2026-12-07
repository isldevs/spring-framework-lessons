# Local BeanPostProcessor narration

Seven original coherent utterances were freshly synthesized for the locked December1,2026 lesson. Local Kokoro v1.0 ONNX uses the male style blend 80% `am_puck` /20% `am_fenrir`, inference speed1.02. No older-lesson audio was copied. No pitch shift, artificial slowdown, word splicing or regeneration was needed. Ordinary joins are0.08s. The completed diagram has a separate2.0s reading hold before the spoken Thanks.

Actual clean WAV: **39.226458333s**,48kHz mono PCM24,1882870samples, SHA-256 `600864ec2b79895eec780549ffc67b6dc6b8523a29280b003b42e0344cbb185a`. Its absolute0.001threshold onset is0.015854167s, not a claimed digital-silence duration. There are0clipped samples. No intentional opening delay was added. Fresh measured pYIN median is114.581Hz,10th–90th90.419–174.175Hz; these metrics do not establish perceived age or naturalness.

Independent unprompted small.en produced82reference and87observed normalized tokens,7edits,rawWER8.536585%. Every difference is spacing in BeanPostProcessor→Bean Post Processor or BeanFactoryPostProcessor→Bean Factory Post Processor. The raw transcript, score and word times remain untouched. `alignment-mappings.json` documents these two display mappings; each compound uses the union of its actual recognized windows. There are19captions of3–6whitespace words, minimum duration1.090750s. No evenly divided estimates are used. Canonical caption text matches the literal script. A raw zero-duration Bean token at2.62s inside the compound remains documented; it does not produce a zero-duration caption.

The hook splits into “Spring can change your bean” at0–1.16s and “before you use it.” at1.16–2.306542s. Cover/sourceframe0 must use only the first cue in the dedicated caption region. The complete recap cue is35.29s, reading hold35.885708–37.885708s, followed by Thanks at37.885708s. The recognizer’s approximate Thanks onset37.58s is preserved raw; display is clamped to the actual source-segment edge.

## Reproduction

From the lesson root on a clean environment:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/verify-environment.py
source/voice/.venv/bin/python source/voice/align.py
ffmpeg -hide_banner -nostats -i narration.wav -af silencedetect=noise=-45dB:d=0.15 -f null - >source/voice/silence-scan.txt 2>&1
source/voice/.venv/bin/python source/voice/finalize-voice.py
```

The production commands and exits are retained. `models.sha256` pins the model and style bank; `asr-model.json` pins the independent model revision and4snapshot hashes. `requirements-lock.txt` and the actual current freeze match. Nine retained voice/model/license files, both Kokoro files and all four ASR files were freshly hash checked in `current-environment-check.json`. The production reused an existing local environment/cache without downloading duplicate models. Virtual environments, caches, temporary symlinks and models are excluded; setup/locks/hashes/licenses remain reproducible.

Kokoro model/styles are Apache2.0 per retained distribution/modelcard; kokoro-onnx, Whisper and faster-whisper are MIT. Supporting package versions are in the freeze. Pronunciation phonemes for the technical terms and each whole utterance are in `pronunciation-g2p.json`.

**Manual listening approval remains pending.** The actual fresh hook was forwarded through the root audio tool; its response said audio input was unsupported. No auditory rhythm, pronunciation, join quality, humanlike performance or perceived-age acceptance is claimed. ASR and waveform/pitch measurements cannot establish those qualities. This is the current user-permitted pending review, not an asserted approval or a social publication authorization.
