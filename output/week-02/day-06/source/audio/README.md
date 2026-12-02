# Reproduce the original audio mix

The original score and sound effects are synthesized with Python and NumPy. There are no third-party samples, recorded music, paid APIs or stock sounds.

Run from any working directory:

```sh
python output/week-02/day-06/source/audio/mix.py
```

Requirements: the exact NumPy/SciPy versions in `requirements.txt`, Python 3, and FFmpeg with the `loudnorm` filter. The unchanged clean `narration.wav` and `source/timing.json` are required. The script verifies the known narration SHA-256 before and after mixing.

The script sends a continuous float32 stereo premix through stdin for two-pass loudness normalization, then writes `mix.wav` (48 kHz stereo PCM16). It does not create a large intermediate PCM file. The target duration is the next 60 FPS frame boundary after the clean narration. The music ducks smoothly beneath speech and has gentle opening/closing fades. Subtle events follow observed word anchors from the finalized narration, rather than evenly divided timings.

Measured results and executed command logs are under `source/evidence/audio-*`; exact sound-event timestamps are in `sound-events.json`. The final AAC stream must be measured again after muxing because lossy encoding can change peaks. Do not reuse WAV measurements as encoded-MP4 results.

Signal and loudness checks do not establish human-perceived naturalness, pronunciation, age or subjective mix quality. No auditory review is claimed by this source.

The production code and synthesized score/effects were generated for iSLDevs; no third-party audio samples or compositions are incorporated. This README does not create or alter repository licensing. Third-party software licenses are retained in `licenses/`; consult those notices separately from rights in the generated media.
