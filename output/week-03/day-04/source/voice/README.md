# Local Initialization failure narration

Seven original coherent utterances were freshly synthesized for the locked December3,2026 lesson. Kokorov1.0ONNX, male80%am_puck/20%am_fenrir, inference1.02. No older-lesson audio, pitchshift, artificialslowdown or isolated-word splicing. Regenerated whole scenes:[3]. Ordinary joins0.08s; completed-overview readinghold2s precedes Thanks.

Actual WAV **35.406541667s**,48kHzmonoPCM24,1699514samples,SHA `8ad803f3f3264af7b622613c1c7828d787c8aa7ec32c58b40c50210cd6b83308`. Absolute0.001threshold onset0.015062500s;0clips. This threshold is not a digital-silence or perceived-age measurement. Pitchmedian115.91235947098146Hz; pitch does not establish naturalness or age.

Independent unprompted small.en: 77reference/78recognized normalizedtokens,2edits,2.597403%rawWER. 1inspected display mappings in alignment-mappings.json retain actual observed windows. Raw transcript/times/score unchanged. 16captions contain3–7words, min1.090750s. Exact script tokens/SRT verified. No evenly divided estimated timing. Any raw zero-duration words or outro timestamp drift remains in alignment-provenance.json.

Hook caption starts at0. Cover/sourceframe0 must use the first caption text: **One initialization exception**. Complete recap cue31.550000s; fullhold32.065792–34.065792s, then Thanks. These are speech/edit windows, not Spring performance timings.

## Revisions and orthographic boundary review

Actual superseded trial records, if any, are listed in superseded-trial-review.json. Regenerated whole scene numbers are [3]. No semantic ASR substitution is silently mapped; only inspected identical-letter word-boundary changes use the union of the actual observed word windows. Their raw/reference indices and unchanged raw score remain documented. Current signal, alignment, script and provenance all bind to the final WAV.

## Reproduce from lesson root

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/verify-environment.py
source/voice/.venv/bin/python source/voice/align.py
ffmpeg -hide_banner -nostats -i narration.wav -af silencedetect=noise=-45dB:d=0.15 -f null - >source/voice/silence-scan.txt 2>&1
source/voice/.venv/bin/python source/voice/finalize-voice.py
```

Production commands/exits retained. models.sha256 pins Kokoro/style bank; asr-model.json pins revision/four snapshot hashes. Both model files,4ASRfiles,9licensefiles and actualpipfreeze were freshly verified. Existing cached environment reused; modelbinary/cache/venv/symlink excluded. Model/stylesApache2.0; kokoro-onnx/Whisper/faster-whisperMIT; package locks/cards/notices preserved. Technical G2P phonemes are in pronunciation-g2p.json.

**Manual listening approval pending. Actual naturalness, terminology pronunciation, rhythm and perceived younger-to-middle-adult age are unverified; no auditory approval is claimed. Actual root audio-input model view: [omitted 1 audio items ...]. No unsupported-error cause or auditory acceptance is inferred; see audio-input-probe.json.** Automated ASR/G2P/pitch/waveform analysis, rendering and browser playback cannot establish auditory naturalness. No social publication authorization is inferred.
