# Local @PostConstruct narration

Seven original coherent utterances were freshly synthesized for the locked December2,2026 lesson. Kokorov1.0ONNX, male80%am_puck/20%am_fenrir, inference1.02. No older-lesson audio, pitchshift, artificialslowdown or isolated-word splicing. Regenerated whole scenes:[3, 4, 5]. Ordinary joins0.08s; completed-overview readinghold2s precedes Thanks.

Actual WAV **39.040416667s**,48kHzmonoPCM24,1873940samples,SHA `c4fcd7e44e8b838b10d025da326118481b08743277dc596fb19c9999587eace8`. Absolute0.001threshold onset0.015062500s;0clips. This threshold is not a digital-silence or perceived-age measurement. Pitchmedian111.31909403295714Hz; pitch does not establish naturalness or age.

Independent unprompted small.en: 76reference/79recognized normalizedtokens,6edits,7.894737%rawWER. 3inspected display mappings in alignment-mappings.json retain actual observed windows. Raw transcript/times/score unchanged. 15captions contain3–7words, min1.090750s. Exact script tokens/SRT verified. No evenly divided estimated timing. Any raw zero-duration words or outro timestamp drift remains in alignment-provenance.json.

Hook caption starts at0. Cover/sourceframe0 must use the first caption text: **Your constructor and PostConstruct**. Complete recap cue35.170000s; fullhold35.699667–37.699667s, then Thanks. These are speech/edit windows, not Spring performance timings.

## Revisions and orthographic boundary review

Initial43.410291667s candidate exceeded the preferred duration. Whole utterances3/4 were shortened, producing39.105208333s. Its0.91225s four-word caption motivated a whole utterance5 revision. The39.257041667s version was not accepted because raw ASR recognized Other beings instead of the intended Other beans; that semantic substitution was never silently mapped. The final whole-application sentence avoids that ambiguity. These are observed ASR/readability reasons, not claimed auditory judgments. Retained historical inputs/commands/ASR/hash records are clearly under superseded-*; their original in-progress wording remains historical rather than a current status.

Only whole scenes3/4/5 differ from the initial fresh same-lesson recordings; the other four initial segments remain unchanged. Since the rejected beings candidate only05.wav changed. The final04.wav hash is identical to the intermediate that correctly recognized Invalid. Final spacing-only maps join PostConstruct twice and in+valid into invalid once; joining observed letters exactly reconstructs the intended token. Raw timestamps/transcript/WER remain untouched. The invalid cue is15.70s and the genuine subsequent Valid configuration cue is19.02s, never the valid fragment inside the raw In valid split. Superseded-trial-review.json retains checked hashes and boundaries.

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

**Manual listening approval pending. Actual naturalness, terminology pronunciation, rhythm and perceived younger-to-middle-adult age are unverified; no auditory approval is claimed. Root audio-input probe record: [omitted 1 audio items ...]** Automated ASR/G2P/pitch/waveform analysis, rendering and browser playback cannot establish auditory naturalness. No social publication authorization is inferred.
