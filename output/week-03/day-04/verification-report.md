# Verification report — Initialization failure

**Actual narrated MP4 generated. Java, objective media and bounded visual checks passed. Manual voice-quality approval remains pending.** The latest brief permits reporting unavailable listening. No auditory naturalness, pronunciation, rhythm, subjective mix quality or younger-to-middle-adult perceived-age approval is claimed. No social upload, scheduling or live-player deployment occurred.

Locked topic: **Initialization failure**, theme **Bean Lifecycle**, publication **2026-12-03**, proposed **19:00 Asia/Phnom_Penh (12:00 UTC)**. These remain unchanged. Production began on2026-12-11 and the final report was generated on2026-12-12. The requested 78_WEEK_OVERVIEW.md was absent from hidden/ignored workspace paths, available Git history and the complete 7621-entry remote master tree at 81b884e752821174f7cdee820e5de8577b397f18 (truncated=false); connected retrieval returned404. No curriculum document was invented or altered. The supplied locked prompt governs this lesson. Search evidence is under source/evidence/curriculum-*.

## Actual Java/Spring verification

**3 JUnit context tests passed, 0 failures/skips.** Main/test compilation, JUnit and standalone InitializationFailureDemo all exited0. Their actual stderr is empty under the recorded JUL SEVERE policy in both JUnit and demo, which suppresses expected invalid-refresh warnings. Actual caught eager/lazy exceptions and root causes are retained as full stack traces; this does not claim Spring never logs warnings.

Pinned Spring/spring-test6.2.11, JUnit Jupiter5.12.2/platform1.12.2, Micrometer1.15.4 and ECJ3.40.0. Java17-target compilation runs on captured OpenJDK21.0.13 runtime. No fullJDK/javac/Maven/Boot build is claimed. All 8 executed Java source hashes remain checked;11 published dependency checksums and27 license records are retained. No Jakarta annotation API is required: this lesson uses **InitializingBean.afterPropertiesSet**, not @PostConstruct.

ConfigValidator receives final Settings plus Trace through its constructor. The callback parses Settings.endpoint, rejects a non-https or missing-host URI with IllegalStateException, and marks its own initialized field true only on success. That field is application state, not a universal Spring status flag. Trace is observation instrumentation supplied separately. The reserved api.example.test URI is validation data; no network request or payment occurs.

| Case | Observed trigger/outcome | Context after outcome |
| --- | --- | --- |
| Eager invalid singleton, explicitly non-lazy | refresh creates the singleton; callback rejects http configuration; BeanCreationException wraps IllegalStateException | inactive; refresh failed |
| Corrected configuration, separate fresh context | refresh initializes the singleton; use returns ready:api.example.test | active |
| Lazy invalid singleton | refresh succeeds with0target callback calls; later getBean triggers initialization and throws | remains active; same HealthyBean still returns healthy |

Actual JUnit proof:

```text
eager refresh failed: true
eager exception: BeanCreationException
eager root cause: IllegalStateException
eager root message: endpoint must use https and include a host
eager context active: false
eager trace: constructed > initializing > rejected
corrected refresh passed: true
corrected context active: true
corrected result: ready:api.example.test
corrected callback calls: 1
corrected trace: constructed > initializing > initialized > used
lazy refresh passed: true
lazy callback calls after refresh: 0
lazy lookup failed: true
lazy context active after failure: true
healthy bean result after failure: healthy
lazy trace: constructed > initializing > rejected
```

Actual standalone output:

```text
eager refresh: failed
eager exception: BeanCreationException
eager root cause: IllegalStateException
eager root message: endpoint must use https and include a host
eager context active: false
eager trace: constructed > initializing > rejected
corrected refresh: passed
corrected context active: true
corrected result: ready:api.example.test
corrected callback calls: 1
corrected trace: constructed > initializing > initialized > used
lazy refresh: passed
lazy events after refresh: 0
lazy lookup: failed
lazy exception: BeanCreationException
lazy root cause: IllegalStateException
lazy context active after failure: true
healthy bean result after failure: healthy
lazy trace: constructed > initializing > rejected
```

Failure trace: constructed → initializing → rejected. Successful trace: constructed → initializing → initialized → used. Repeated lookup in the corrected context returns the same initialized singleton without repeating the callback. The failed lazy singleton is not retained as a valid cached instance. Both actual error stacks, SHA-256 values, exception classes and root message are in source/evidence/java-verification-result.json and java-eager-refresh-stacktrace.txt / java-lazy-lookup-stacktrace.txt.

**Scope matters:** eager initialization failure can abort context refresh. A lazy dependency can fail on later lookup while an already-running context remains active, as this control proves. It does not follow that every runtime creation failure shuts down an application, nor that application code will always recover. An eager dependent could force a nominally lazy dependency earlier; the lazy control has no such dependent. Corrected configuration is tested in a new context; the video does not resume the cancelled context or claim that the JVM/OS process must terminate.

Official evidence: 6 fresh HTTP200 pages, 8 bounded claims, 2 exact6.2.11 source artifacts, 4 extracted source files and 12 line-indexed excerpts. Source inspection covers non-lazy singleton creation before finishRefresh, initializeBean callback invocation/wrapping, refresh failure cleanup/cancelRefresh and deferred singleton lookup. Normal cleanup of already-created singletons is supported by source inspection, not a universal rollback claim for external side effects or destruction of a partially initialized target. Current unversioned reference pages are distinguished from exact6.2.11 Javadoc/source. Published checksums and exact source hashes are retained under source/evidence/java-doc-* and java-framework-source-*.

## Actual encoded export

- output/week-03/day-04/video.mp4: **2,203,347 bytes**, **35.416667s**, **1080×1920**, **60FPS**, **2125 frames**.
- H.264/libx264, **yuv420p**, limited-range Rec.709SDR. Actual FFprobe primaries/transfer/matrix are bt709; source RGB explicitly converts to BT709 limited range. No HDR claim.
- AAC-LC, **48000Hz stereo**, configured192kbps. Actual video duration35.416667s/audio35.416000s. Fast-start moov precedes mdat.
- Full decode exit0 with empty errors. All2125 video and1662 AAC packet timestamps continuous;0 black intervals.
- Final encoded audio: **-14.29LUFS**, **-1.82dBTP**, LRA3.40. These are measurements of the real AAC input stream, not hypothetical loudnorm output settings.
- Master SHA-256: `6ab235deb18f93cf61767eec7a38f99cb5ad9b345d79d8e23d7c3710bebce24f`.

60FPS was feasible with cached static Pillow layers and direct frame streaming, without a large image sequence. Mux uses−0.2dB AAC headroom while retaining the clean narration. Exact commands, frozen hashes, FFprobe/decode/timestamp/loudness evidence are preserved.

## Narration, alignment and unavailable listening

Local Kokorov1.0 ONNX, male **80%am_puck/20%am_fenrir**, inference speed **1.02**. Seven coherent fresh utterances, ordinary joins0.08s and a separate completed-overview2s reading hold before Thanks. Current generation/regeneration history is retained under source/voice; no old-lesson audio, isolated-word splice, pitch shift, artificial slowdown or padding to fill runtime is used.

Final clean narration: **35.406541667s**, **77 whitespace words**,48kHz mono PCM24; SHA`8ad803f3f3264af7b622613c1c7828d787c8aa7ec32c58b40c50210cd6b83308`. narration-script.md is exported from the final hash-guarded timing/WAV, not a superseded trial. Source peak-1.514415dBFS,0 clipped samples;−60dB threshold onset0.015062500s. Speech is placed at timeline0 without an intentional intro gap. A zero first sample alone is not evidence of audible silence.

Raw unprompted local small.en ASR: **77 reference / 78 recognized normalized tokens**, **2 edits**, **2.5974% rawWER**. 1 documented display mappings retain actual observed spans, raw transcript, score and word timestamps. Indexed mappings handle repeated orthographic word-boundary differences; unexplained semantic substitutions are not silently accepted. Exact technical display spelling comes from the literal synthesis script with mappings disclosed. No perfect independent transcription is claimed when rawWER is nonzero.

Final 16 caption cues contain3–7words, minimum **1.090750s**, exact final-script tokens and no overlaps. Actual observed word windows plus exact sample-derived utterance edges supply the timing; no evenly divided estimates. The hook caption appears in its own region from0; the different thumbnail headline is not used as an inaccurate subtitle. Alignment/source-edge/ASR notes are retained in source/timing.json and source/voice.

The actual fresh hook was submitted through the audio interface; its omitted-audio result is retained in source/evidence/audio-review-capability.json. A later Video Understanding transport test returned visible red1/blue2 mock frames but explicitly omitted audio because the active model does not support audio input; this separate capability test did not assess the voice and is recorded in source/evidence/video-review-capability.json. Actual final-video metadata from that connector is retained in source/evidence/video-metadata-crosscheck.json; its truncated sparse-frame response is not counted as visual acceptance. No listenable audio was available to this review. **Manual approval is still required for naturalness, Java/Spring pronunciation, rhythm, perceived age and subjective mix quality.** ASR, G2P, pitch, waveform/silence analysis and successful rendering/playback do not establish auditory acceptance. The latest brief allows this explicitly pending review; no inferior TTS was substituted.

## Thumbnail, animation, captions and review

Cover headline: **One Failed Bean / Can Stop / Spring Startup**, with only **Spring Startup** highlighted blue. Inter900, white#FFFFFF/navy#090F20, blue#0866FF rounded radius20/padding18/8. Exact measured sizes/positions/axes/font hashes are in thumbnail-style.json. All words are visible from sourceframe0 with the first actual hook phrase separately below. Sourceframe0 exactly equals cover before encoding.

61 headline samples remain stable0–1s; meaningful technical motion begins1/60s with61 unique sampled states. The1–2s transition connects the same initialization/failure mechanism to the explanation, without black frames or a silent static title-card hold. Actual decoded first-frame.png has **SSIM0.994835** against cover (threshold.95). Normal H264 differences are allowed; decoded pixel identity is not claimed. Actual opening, transition, feed/profile crop and mobile preview samples are preserved.

Seven scenes reveal eager singleton configuration checking, the original callback exception, the Spring wrapper, refresh abort/inactive context, the lazy later-failure boundary, corrected configuration in a separate fresh context, actual tests and a progressive recap before Thanks. Cause/effect and reference/active state changes follow final speech, not Java runtime/performance timings. The drawing is a simplified verified path, not every internal framework event.

Captions use Inter700/52px, white, blackRGBA209≈82%,r12,padding26/14, dynamic textbbox-measured width≤840, maximum2lines, centered540/1380. Pillow RGBA alpha compositing implements the actual panels. Important content remains inside90..990/250..1520 above the separate caption region. Renderer preflight:382 states/128 unique textbounds. Independent final check:205 states/108 textbounds/27 shapes/184 captionlayouts,0 unsafe/overlap violations. These are sampled checks, not every-frame human inspection.

Completed overview holds **32.065792–34.065792s**, then spoken Thanks. All120 decoded holdframes checked at110×196 have maxmeanRGBdifference0.170022. Storyboard/render source record the concrete config/refresh/callback/root-cause/corrected-new-context flow.

Root inspected22 hash-bound images covering source cover, actual decoded opening/transitions/scenes/native mechanisms/outcomes/recap/ending, feed/profile crops and mobile browser screenshot. No every-frame manual watch, physical-phone test or listening acceptance is invented.

## Original soundtrack and functional playback

Original **B-minor-add9** sine-partial bed and gentle initialization cues were generated with Python/NumPy, without sampled music or stock audio. mix.wav measured-14.04LUFS/-1.79dBTP with0 clipping. Musicpeak45.47dB below narrationpeak; minimum active100ms RMS separation32.21dB. Smoothed ducking/fades/attack/decay and edit-boundary PCM measurements support signal continuity, not auditory approval. Actual AAC measurements are separate above.

Headless Chromium156.0.8078.79/Playwright1.62.1 at390×844 loaded metadata, played to1.069464s, sought2.2s and downloaded bytes matching the master SHA. It reported70 decoded/0 dropped frames in this short functional probe, not a smoothness benchmark, physical-phone or listening test.0 pageerrors. The local QA server closed; phone-player page is prepared locally, not deployed.

## Licenses, storage, reproduction and delivery

Production Python3.12.14PSF, Pillow13.0.0MIT-CMU, NumPy2.3.5/SciPy1.17.0BSD, FFmpeg/FFprobe7.1.5 GPL-enabled/libx264GPL/nativeAAC. Installed production license files and hashes are preserved. Voiceenv versions differ: NumPy2.5.4/SciPy1.18.1; kokoro-onnxMIT, KokoroApache2.0 model/styles, Whisper/faster-whisperMIT. Exact locks, model/style/snapshot hashes and license records are retained. InterSILOFL1.1/DejaVu notices, Spring/MicrometerApache2.0, JUnit/dependency notices, ECJEPL2.0 and OpenJDK licenses are preserved. Optional browser QA uses NodeMIT/PlaywrightApache2.0/ChromiumBSD and third-party notices. No paid API, proprietary stock, copied creator portrait or commercial-song sample.

Preflight consolidated138 identical immutable version-named committed Java JAR copies through hardlinks, preserving every path and byte. Observed free-space increase:155,762,688bytes. Dirty/uncommitted files and unrelated work were excluded; no old lesson or model cache was removed. New dependency setup retains ordinary reproducible artifact downloads/hashes. See source/evidence/workspace-storage.json.

Six fresh Dec11 official YouTube/Meta policy checks with bounded excerpts/hashes support the originality/disclosure/cover record. Before manual publication, owner confirms voice listening approval, current native AI disclosure/account controls, opening-frame cover selection/crop, originality/reused-content eligibility and applicable licenses. No automatic cover selection or monetization approval is promised.

source/README.md and source/rebuild.sh retain the Java project/tests, generation code and final narration/alignment provenance. Venvs/models/node_modules/bytecode caches/symlinks are excluded. source/report.py checks actual media/source/voice/image hashes before writing this report/status. source/deliver.py independently probes and fully decodes both platform copies, checks byte equality, SHA manifests and ZIPmembership/CRC/every-memberSHA. Actual packaging results: source/evidence/platform-copy-checks.json and ../day-04-delivery-audit.json. checksums.sha256 covers all regular delivered files except itself; archive hashes are separate. Final handoff includes all five publishing fields directly in chat plus downloads. No social upload/scheduling/publication or live-preview deployment.
