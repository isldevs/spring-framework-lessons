# Reproduce the original audio mix

The fresh E-minor-add9 score and soft two-partial sound cues are synthesized in Python/NumPy. No third-party samples, recorded music, paid API or stock sounds are used. This composition differs from the previous lesson’s Dadd9 bed.

From any working directory:

```sh
python output/week-02/day-07/source/audio/mix.py
```

Use the exact NumPy/SciPy versions in requirements.txt, Python3 and FFmpeg with loudnorm. The unchanged clean narration.wav and final source/timing.json are required. The script verifies the frozen narration SHA before/after mixing and verifies every event timestamp against its actual aligned timing path in events-config.json.

A continuous float32 stereo premix is streamed over stdin to two-pass loudness normalization; only the final48kHz stereoPCM16 mix.wav is written. Duration rounds up to the next60FPS frame boundary. Music ducks gently under speech with smooth opening/closing fades and is at least18dB beneath narration peaks; source-component comparisons and finalPCM steps are measured.

The normalization true-peak target is−1.8dBTP and the WAV gate is≤−1.7dBTP to reserve AAC headroom. The actual final encoded AAC still requires independent measurement after muxing; WAV values must not be relabeled as encoded-MP4 results. Measurements/commands are saved under source/evidence/audio-*, with event times and three loudness-pass JSON records here.

Signal, transcript and loudness checks do not establish naturalness, terminology pronunciation, perceived age or subjective mix quality. No actual listening acceptance is claimed.

Software notices and current hashes are retained in licenses/ and license-record.json. Original waveform/source rights remain separate from third-party software licenses; this README does not change repository terms.


## Actual final produced WAV

- Duration36.233333333s;1,739,200samples;48kHz stereoPCM16.
- Integrated loudness-14.04LUFS;true peak-1.79dBTP;LRA3.6LU;0clipped samples.
- Premix music peak45.327360dB below clean narration peak;minimum active100ms RMS separation32.907753dB. These are component measurements before common mastering, not a separated AAC-component measurement.
- Scene-boundary sample steps0.0000305–0.0001221;continuous music maximum adjacent step0.0001456. Signal checks do not prove auditory smoothness.
- Final mix SHA256 `e5b6c97cad90104aad5e44c46da64b559e8eb6a47b3de11913afd090bede71a1`.
- Final narration SHA256 `32f7fe3466bd6dfd9a5680b654987ea8fe5d0ceb89e0a66da26fecd87f332b4d`.

Scene6 was regenerated as a coherent utterance with the word “its” added for readable caption segmentation. The audio mix was regenerated afterward from the new authoritative narration and observed cue timestamps. Compact earlier-revision metrics/commands remain under trials/before-scene6-caption-refinement and are explicitly superseded; their values are not final measurements.

The encoded AAC must still be measured by final export QA.
