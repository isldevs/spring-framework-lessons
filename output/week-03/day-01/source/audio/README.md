# Reproduce the original lifecycle soundtrack

This lesson uses a fresh original F-major-seventh ambient voicing with gentle two-partial lifecycle cues. Python and NumPy synthesize every waveform; there are no sampled songs, stock sounds or paid APIs. A normal uninitialized bean state is not represented by an error buzzer.

Run from any working directory:

```sh
python output/week-03/day-01/source/audio/mix.py
```

Install the exact NumPy/SciPy versions recorded in requirements.txt and use FFmpeg with loudnorm. The code requires the final clean narration.wav, source/timing.json and events-config.json. Narration and timing hashes are checked before/after generation; configured sound times must match actual observed word anchors.

A continuous float32 stereo premix is streamed to two-pass FFmpeg normalization. Only the final 48kHz stereo PCM16 mix.wav is written, rounded up to the next60FPS frame boundary. Smooth music fades and a smoothed speech-envelope duck preserve narration dominance. Source music/narration separation, PCM clipping and edit-boundary sample steps are measured.

The normalization target is about−14LUFS with −1.8dBTP true-peak headroom; the WAV must measure≤−1.7dBTP, leaving room for AAC encoding. The actual final AAC must be measured separately after muxing; WAV values are never encoded-stream measurements.

Actual commands, source hashes, signal metrics and loudness passes are retained in source/evidence/audio-* and this folder. Software notices and hashes are in licenses/ and license-record.json. Signal and ASR metrics do not establish auditory naturalness, pronunciation, perceived age or subjective mix quality; listening approval remains manual.
