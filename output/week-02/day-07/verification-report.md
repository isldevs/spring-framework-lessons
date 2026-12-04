# Verification report — Injection unit tests

**Actual narrated MP4, cover, captions and reproducible sources are generated. Strict production acceptance is INCOMPLETE because auditory naturalness, terminology pronunciation and perceived-age acceptance remain UNVERIFIED.** Rendering, ASR, browser playback and signal measurements do not supply listening acceptance. No social upload, scheduling or live-player publication occurred.

Approved curriculum is unchanged: Injection unit tests, Dependency Injection, publication **2026-11-29**, proposed **19:00 Asia/Phnom_Penh** (12:00UTC). Production happened on2026-12-04; the approved past date was preserved, not automatically rescheduled. Actual scheduling requires owner confirmation.

## Real Java/JUnit verification

**2 isolated unit tests passed**,0failures/skips, in a Java process whose exact classpath was:

```text
build/core:build/test-isolated:lib/junit-platform-console-standalone-1.12.2.jar
```

It contains core classes, isolated test classes and standalone JUnit, with no Spring JAR. Both unit methods assert Class.forName("org.springframework.context.ApplicationContext") fails. A separate read-only JAR audit finds no org/springframework entries in standalone JUnit. This is genuine isolated execution, not a Spring context test called a unit test.

OrderService is plain Java with a final PaymentGateway supplied through its constructor and an explicit Objects.requireNonNull guard. placeOrder(1250,2) multiplies integer price-in-cents by quantity, calls the supplied fake once with2500 and returns order:fake-paid:2500. The handwritten RecordingGateway records the amount and call count; assertions verify result,2500,1call and exact supplied reference. Quantity0 is rejected before charge and leaves call count0.

**1 separate managed-context test passed** to show the same class can be configured as a Spring bean through @Bean. It ran on a separate Spring-capable classpath. It is not part of the no-Spring runtime proof and is not confused with the isolated tests. Total project tests3,failed0,skipped0. All core/managed/test compilation and JUnit exits0; compiler and both JUnit stderr files are empty. Current five Java source hashes match the actual run.

Actual proof output:

```text
isolated Spring class absent: true
isolated result: order:fake-paid:2500
isolated gateway calls: 1
isolated charged cents: 2500
isolated gateway same reference: true
invalid quantity: IllegalArgumentException
invalid quantity gateway calls: 0
managed context started: true
managed service result: order:demo-paid:2500
managed gateway same reference: true
```

Pinned stack: Spring/spring-test6.2.11,JUnit Jupiter5.12.2/platform1.12.2,Micrometer1.15.4,ECJ3.40 targetingJava17 on actualOpenJDK21.0.13runtime. A full JDK/javac/Maven/SpringBoot build is not claimed. Eleven dependency checksums and27license/notice hashes are retained, including the actual Java runtime notice. Commands/stdout/stderr/XML/results/source hashes live under source/evidence/java-* and source/java/.

Two official Spring documentation pages/four exact claim excerpts were freshly checked. The unit-testing reference is official current/unversioned and supports testing POJOs with new, without a container. The6.2.11@Bean API is version-pinned. Source URLs, response hashes and bounded excerpts are retained. Isolated tests verify the shown calculation, guard and delegation; they do not verify container wiring or proxy behavior. No real payment, performance benchmark, complete business coverage or standalone application execution is claimed.

## Actual export and integrity

- output/week-02/day-07/video.mp4: **2,026,630bytes**, **36.233333seconds**, **1080×1920**, **60FPS**, **2174frames**.
- H.264/libx264, **yuv420p**, limited range. Actual FFprobe reports bt709 primaries, transfer and matrix: Rec.709 SDR. SourceRGB is explicitly converted to limited-rangeBT709; no HDR claim.
- AAC-LC,48kHz,stereo, configured192kbps. Actual audio duration36.233000s; video duration36.233333s. Fast-start moov precedes mdat.
- Full decode exit0/empty errors; all2174video timestamps and1700AAC packet timestamps continuous; zero black intervals.
- Final encoded audio **-14.28LUFS**, **-1.68dBTP**, LRA3.60. These are actual AAC measurements, separate from WAV metrics.
- Master SHA-256: `ea0b08d0e7dd183d111911d258d6d47c6a98d1d43b053bca3241d24b31d3908e`.

60FPS was retained because native streamed Pillow rendering completed successfully without a large frame-image sequence. Commands/probe/raw evidence are retained in source/evidence and qa/final-evidence. Mux uses a deliberate−0.2dB safety gain for AAC headroom; it does not change clean narration.wav.

## Original Kokoro narration and alignment

Local licensed Kokorov1.0 ONNX; male80%am_puck/20%am_fenrir,normal speed1.02,seven coherent utterances,.08sordinaryjoins,2srecap-reading hold before Thanks. Final clean narration **36.220208333s**,48kHzmonoPCM24,**84whitespacewords**; SHA `32f7fe3466bd6dfd9a5680b654987ea8fe5d0ceb89e0a66da26fecd87f332b4d`.

All seven utterances were freshly inferred for this lesson. Only scene6 was subsequently regenerated as a whole, adding "its" to "verify its behavior" so the final instruction could be captioned as coherent6word and3word phrases instead of a0.56s3word cue. No isolated-word splice, pitch shift, artificial slowdown or padding to fill runtime was used. Final19captions each contain3–7words; shortest duration1.02s. The whole hook starts0 and lasts2.454708s at normal pacing; the technical explanation continues through the end of that hook after the1–2s transition.

Unprompted local faster-whisper small.en: **85reference tokens/86recognized tokens/7edits**, raw normalized WER **8.235294%**. The preserved differences are OrderService→order service,PaymentGateway→payment gateway and twenty-five hundred→2,500. Explicit display-span mappings are retained; raw ASR/times/score were not rewritten. The captions keep the exact synthesis-script words while using observed ASR span windows and exact sample-derived scene edges. No uniformly divided timing is used. Independent scene6 ASR and raw zero-duration observations are documented.

Source peak-1.514415dBFS,0clippedsamples,above−60dB onset0.015417s. A zero first waveform sample is not proof of an audible delay. Model/style/ASR hashes, inference logs, source segments, current dependency locks, phonemes and licenses preserve provenance.

**Actual listening acceptance is UNVERIFIED.** Forwarding the concrete hook audio returned "audio content omitted because you do not support audio input". The hook segment remained byte-identical through the scene6 revision; the capability record ties both revisions explicitly. No smoothness, terminology pronunciation, humanlike rhythm or perceived younger/middle-adult age approval is invented. The requested male style labels and automatic metrics do not prove those qualities. This is the remaining essential production limitation.

## Cover, captions and animation

Seven scenes: complete animated cover/pass proof; service/dependency and fake; same fake reference through ordinary Java construction/no context;1250×2 calculation/charge2500/recorded call/fake receipt; result/amount/count assertions and scope; actual isolated-test proof/progressive recap; Thanks.

Cover is unmodified Inter900 at104/100/104px,white#FFFFFF on navy#090F20. Only Starting Spring uses blue#0866FF,radius20,padding18/8. Complete headline is visible from sourceframe0 and remains stable0–1s; meaningful technical motion begins1/60s,then1–2s transition moves the same code panel into the explanation. Separate exact-hook captions avoid headline overlap. Sourceframe0 equals cover.png before compression. Actual decoded first-frame comparison **SSIM0.994523**, above.95; no lossy pixel-identity claim.

Captions use Inter700/52px,white,RGBAblack209≈82%,rounded12,padding26/14,dynamic width≤840,max2lines,center540/1380. Pillow textbbox measures actual glyphs and RGBA alpha_composite renders panels. All critical content is kept within90..990/250..1520 with a separate caption band. Actual styles are in thumbnail-style.json/subtitle-style.json. A two-pixel headline overflow caught during initial design was fixed by using100px for Services Without before final rendering.

Final renderer preflight checked418states/175unique textbounds,0violations. Independent final check sampled217states/135textbounds/21shapes/196captionlayouts,0unsafe bounds or overlaps.61source headline samples are stable0–1s; technical motion has51unique states beginning1/60s. Final19SRT cues match script tokens, align within1.1ms of stored windows and do not overlap.

Recap: JUnit creates RecordingGateway → new OrderService(fake) → placeOrder(1250,2)/charge2500/fake receipt → assert receipt/amount/callcount. Completed overview holds **32.879458–34.879458s**, then Thanks.120actual encoded holdframes have maximum meanRGB variation0.133689at110×196sampling. Word-based edit cues are explanatory timings, not runtime measurements.

## Original audio and actual playback checks

Fresh original E-minor-add9 ambient sine-partial bed and soft two-partial effects were generated with Python/NumPy, without sampled songs or stockaudio. Final mix.wav is36.233333s,48kHzstereoPCM16,measured-14.04LUFS/-1.79dBTP/0clippedsamples. Music globalpeak is45.33dB below narrationpeak; minimum active100msRMS separation32.91dB. Source sample-step/boundary evidence supports signal continuity, not subjective listening quality. The superseded pre-scene6 mix is explicitly identified in trial records.

Actual headless Chromium156.0.8078.79 with Playwright1.62.1 at390×844 loaded metadata, played to1.062572s, sought2.2s and downloaded a byte-identical master MP4. It reported69decoded/1droppedframes during its short probe. This is functional play/seek/download verification, not a smooth-playback benchmark, auditory review or physical-phone test. Pageerrors0. The temporary localhost-only server was closed; local player is prepared, not deployed.

The root assistant inspected actual encoded opening, seven scene samples, all six transition pairs, recap, last frame, cover comparison and mobile browser screenshot. See qa/visual-review.md/json for exact hash-bound evidence. This is bounded still-frame inspection, not an every-frame human watch or listening approval.

## Rights, reproduction and manual publication

Actual production versions: Python3.12.14PSF,Pillow13.0.0MIT-CMU,NumPy2.3.5/SciPy1.17.0BSD,FFmpeg/FFprobe7.1.5GPL-enabled build/libx264GPL/nativeAAC. InterSILOFL1.1 and DejaVu license/provenance/hashes retained. kokoro-onnxMIT/KokoroApache2.0 model/styles and Whisper/faster-whisperMIT evidence retained. Spring/MicrometerApache2.0,JUnitEPL/dependency notices,ECJEPL2.0 and actualOpenJDKcopyright accompany pinned dependencies. Optional local browser QA uses PlaywrightApache2.0,ChromiumBSD/third-party notices and NodeMIT. No paidAPI or proprietary stock asset was used.

See asset-rights.md, originality-review.md and platform-policy-review.md. Six official policy sources were freshly checked onDec4 with bounded excerpts/hashes. Owner must confirm native disclosure/account/cover controls, actual voice listening acceptance, originality/reused-content and commercial-license conditions before manual publication. Recommend selecting the opening frame where supported; no automatic cover selection or monetization approval is guaranteed. No social upload/scheduling or live-player deployment occurred.

source/rebuild.sh preserves the Java/audio/render/mux/QA pipeline. Voice setup/regeneration, pinned requirements, model hashes and download instructions are retained; model binaries/environments/caches are excluded. source/report.py refuses a report unless actual QA, browser download and root visual-review hashes match the master.

Both platform packages contain this master/cover/subtitles and separate publishing text. source/deliver.py verifies independent package probes/full decode/master equality,manifests,ZIPmembership/CRC/each-memberSHA and required nonempty files after final freeze. Results are in source/evidence/platform-copy-checks.json and ../day-07-delivery-audit.json. checksums.sha256 covers delivered regular files except itself; archive hashes are separate to avoid self-reference. Keep all five phone-copy fields in the final chat handoff as well as download links.
