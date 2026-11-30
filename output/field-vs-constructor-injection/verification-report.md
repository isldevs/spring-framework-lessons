# Field vs constructor injection — v2 verification report

**INCOMPLETE — stopped at Stage 0.** No new v2 MP4, thumbnail, narration, subtitles or publishing packages were produced. Stages1–6 were not run. New v2 duration, FPS, codecs, SSIM and loudness are therefore **not measured**. The earlier video remains intact and is not relabeled as v2 compliant.

Approved publication datetime is preserved as **2026-11-27 19:00 Asia/Phnom_Penh (proposed)**. Output directory: `output/field-vs-constructor-injection/`. Variables are recorded in `source/run-variables.json`. No social upload, scheduling or live-preview deployment occurred. Repository evidence/source delivery follows the separate standing authorization.

## Stage 0 checkpoint

Passed: installed production/voice-library inventory, FFmpeg/FFprobe license/version checks, Inter font/hash/license checks, cached Kokoro/voice-bank and pinned Whisper hashes, and Maven Central network metadata retrieval.

Failed: there is no supported auditory listening/ingestion review capability with which to verify natural narration. Speech recognition, G2P, pitch and waveform analysis support technical assessment but do not establish naturalness, rhythm, joins or perceived age. The cached licensed male voice is available; its quality has not been given an actual listening review. The v2 operating rules prohibit continuing past this failed essential gate.

Additional missing setup: this environment has Java21 runtime but no `javac`, and neither Maven nor Gradle. A full JDK/compiler and a build tool may be installable, but installation was not attempted after the essential review gate failed. These are missing installed tools, not claims that installation is impossible. No Boot/JUnit/Mockito project was created or tested for v2. Earlier ECJ/Java17-target tests do not satisfy the new full-JDK21/Boot requirements.

The filesystem initially had zero available space. Exactly one stale304,087,040-byte `.incomplete` Whisper download was removed after verifying the complete cached model SHA-256. No prior lesson deliverables, complete speech models, environments, Git history or sources were deleted. Disk recovery recorded237,993,984bytes available immediately afterward. `source/preflight/disk-recovery.json` retains the actual paths and measurements.

Next: remain stopped until actual narration-naturalness review can be supplied; then complete full JDK21/build-tool setup and rerun preflight before the technical core. No design work is authorized past the failed gate in this run.

## Actual versions and licenses

| Component | Actual inventory | License/evidence |
| --- | --- | --- |
| Java | OpenJDK21.0.13 runtime only; compiler absent | GPLv2 with Classpath Exception; actual Debian distribution copyright retained |
| Maven / Gradle | Both absent; no version installed | Maven project Apache2.0; not installed or used |
| Python | 3.12.14 | PSF license and historical terms retained |
| Pillow | 13.0.0 | MIT-CMU; installed metadata/license retained |
| Production NumPy | 2.3.5 | BSD3-Clause plus bundled third-party notices retained |
| FFmpeg / FFprobe | 7.1.5-0+deb13u1 | Actual `-L` reports GPLv2-or-later; stdout/stderr retained |
| Kokoro inference | kokoro-onnx0.6.1 | MIT; retained license |
| Kokoro model / style bank | kokoro-v1.0.onnx / voices-v1.0.bin | Apache2.0 per retained distribution/model-card evidence |
| Male English styles | am_puck and am_fenrir available | Same retained model/style-bank evidence; style labels do not prove age/naturalness |
| Alignment | faster-whisper1.2.1; pinned cached small.en | MIT software/model; cached file hashes verified |
| Voice runtime | ONNX Runtime1.31.1; SoundFile0.14.0; NumPy2.5.4 | MIT; BSD3-Clause; combined permissive NumPy notices in installed metadata |
| Inter Variable | 876,576bytes; unmodified cached asset | SIL OFL1.1; hash and provenance retained |

Installed version/package metadata, raw command outputs and license text are under `source/preflight/` and `source/licenses/`. All these checks are inventory checks, not narrated-video approval.

Inter SHA-256: `29160a80ff49ddcab2c97711247e08b1fab27a484a329ce8b813d820dc559031`.

## Live dependency metadata — not execution

Maven Central returned HTTP200 for Spring Boot dependency metadata. The highest exact stable3.5.x entry available at capture was **3.5.16**. Maven metadata's highest stable3.9.x entry was **3.9.16**. XML responses, fetch-time hashes, URLs, version lists and selection scopes are retained; their saved hashes were rechecked.

These are **metadata selections only**. No Maven distribution/JDK was installed, no Boot3.5.16 application was compiled, no Mockito/JUnit v2 test ran and no constructor compile-failure test was performed. JUnit5 and Mockito version pinning belongs to Stage1, which was not reached.

## Voice and start-of-audio scope

Cached Kokoro model/style-bank and pinned Whisper files passed actual SHA-256 checks. The previous-spec WAV was inspected read-only: its first sample is zero, its first exact nonzero sample is1, and its above−60dB onset is15.125ms. That threshold is **not proof of15.125ms of digital silence**, and a single zero initial sample does not establish audible leading silence. No trimming, new inference, realignment or v2 narration approval occurred. This observation does not resolve the naturalness-review blocker.

## Unreached gates and preserved prior candidate

Stage1 technical core, Stage2 new speech/alignment, Stage3 new Hidden Dependency cover, Stage4 animation/audio, Stage5 export and Stage6 publishing metadata are blocked. No new quality score or successful check is fabricated. The new−14LUFS/≤−1dBTP/music-margin targets, sample-zero opening, updated headline,30FPS default decision and all later export/layout gates remain unverified for v2.

The previous-spec candidate at `output/week-02/day-05/` was delivered in commit20bd7df66562bd6b5e2bd8f9585039c9ae337815. It used Spring Framework6.2.11 rather than the new Boot toolchain, the old cover and earlier audio target. Its actual old tests/media checks remain valid for their documented scope, but do not constitute v2 approval. All prior assets and unrelated working files remain preserved.

`checksums.sha256` covers the saved v2 preflight/report files, excluding the manifest itself. A separately named preflight-evidence ZIP is an evidence bundle, not a complete video-production ZIP.
