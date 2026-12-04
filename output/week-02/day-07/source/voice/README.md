# Local Kokoro narration — Injection unit tests

Actual final clean audio: **36.220208333seconds**,48kHzmonoPCM24,84whitespacewords,seven coherent scene utterances. Voice is **80%am_puck/20%am_fenrir** from the verified Kokorov1.0 voice bank at normal **1.02** inference speed. No pitch shift, slowdown or word-spliced delivery was used. Naturalness, technical pronunciation and perceived age remain **UNVERIFIED**: ASR and signal tests cannot supply actual listening approval.

## Reproduce

From the lesson directory, recreate the local environment and model downloads when needed:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/align.py
```

This run used the existing environment at `/workspace/output/week-01/day-01/source/voice/.venv` and its verified shared model/style/ASR cache, without a duplicate large model download. A task-local models symlink was used temporarily and removed after final checks. The reusable setup script is retained; it was not run to create a duplicate environment for this task. Actual dependency freeze, model/style hashes, pinned ASR revision/files, licenses and command records accompany this source. Do not commit virtual environments, cached speech models or bytecode.

## Fresh inference and revision

Literal speech inputs are in `../script-input.json`. All seven utterances were freshly inferred for this lesson. The first83word draft was36.043625seconds. Its three-word “Supply the double” caption lasted about.56seconds, confirmed by a separate unprompted ASR pass over the exact source scene6 clip. The root authorized adding “its” to “verify its behavior” and regenerating the **whole sixth utterance** at the same speed. The other six fresh source segment files are byte-identical; before/after hashes are recorded. The initial scene6/audio/timing/recognition evidence is explicitly preserved under `trials/initial-83-word-caption/`.

The final recap captions are coherent six-word and three-word phrases, lasting1.52seconds and1.599458seconds. All19final captions contain3–7words, with minimum duration1.02seconds. The full seven-word hook starts at timeline0 and ends2.454708seconds without being artificially accelerated. The completed recap holds **32.879458–34.879458seconds** before Thanks; the separate ending tail is.25seconds.

## Actual independent recognition and alignment

Final unprompted faster-whisper small.en/int8/beam5/noVAD recognized85normalized reference tokens and86observed tokens, with7edits and normalizedWER8.235294%. Those raw results are preserved and are not relabeled as a zero-error transcript. All differences are three explicitly recorded formatting substitutions: `OrderService`→“order service”, `PaymentGateway`→“payment gateway”, and the spoken “twenty-five hundred”→“2,500”. Final captions retain the literal synthesis spelling, mapped to the actual observed word spans without dividing those spans into invented word durations.

The final full-narration ASR word “Supply” has zero duration; this raw observation is retained. Caption timing uses its observed onset and the next actual phrase onset, yielding a readable1.52second cue. Raw early Thanks recognition is clamped to the exact source utterance start. The auxiliary initial scene6 recognition is retained only under the trial directory; it is not silently reused as final timing. `align-scene6.py` can separately inspect a current saved scene6 source clip. Word windows and exact sample edges drive `../timing.json`, not uniformly divided estimates. Animation anchors are editorial cues, not measured Java/Spring runtime or performance.

## Quality and rights

Current sourceWAV SHA-256: `32f7fe3466bd6dfd9a5680b654987ea8fe5d0ceb89e0a66da26fecd87f332b4d`. Peak−1.514415dBFS,zero clipped samples,above−60dB onset.015416667seconds. The zero first waveform sample is an endpoint/microfade detail and does not prove audible leading silence. FFmpeg silence intervals, pYIN range and scene-boundary evidence are objective signal checks; they do not establish humanlike delivery or pronunciation.

Retained rights evidence identifies Kokoro model/style Apache2.0, kokoro-onnxMIT and Whisper/faster-whisperMIT. Voice labels identify male American English styles, not an auditorily verified age or personality. No paid API, substitute TTS or third-party person imitation was used. Full production acceptance remains INCOMPLETE until actual auditory quality is reviewed, even when the parent generates the actual MP4 and packages.
