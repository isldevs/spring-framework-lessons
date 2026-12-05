# Verification report — Bean initialization

**Actual narrated MP4 and supporting deliverables generated; technical and objective media checks passed. Manual voice-quality approval remains pending.** Section5 explicitly permits reporting manual approval when actual listening is unavailable. No auditory naturalness, terminology pronunciation, humanlike rhythm or perceived-age approval is claimed. No technical/media failure remains recorded for this revision. No social upload, scheduling or live-player publication occurred.

Locked topic/date are unchanged: **Bean initialization**, Bean Lifecycle, **2026-11-30**, proposed **19:00 Asia/Phnom_Penh** (12:00UTC). Production occurred on2026-12-05; no automatic rescheduling was performed. 78_WEEK_OVERVIEW.md was absent from the searched workspace including hidden/ignored paths, available local Git history and complete remote master tree6018entries/truncated=false; connected GitHub retrieval returned404. No curriculum document was created or altered. The supplied locked prompt determines this slot. Evidence: source/evidence/curriculum-local-check.json and curriculum-remote-check.json.

## Actual Java and framework verification

**3 JUnit context tests passed,0failures/skips**, plus actual standalone LifecycleDemo execution. Main/test compilation, JUnit and demo all exited0 with empty stderr. Ten current Java source hashes still match the actual execution. Pinned Spring/spring-test6.2.11,JUnit Jupiter5.12.2/platform1.12.2,Micrometer1.15.4,ECJ3.40 targetingJava17 on actualOpenJDK21.0.13runtime. A full JDK/javac/Maven/Boot build is not claimed. Eleven fresh dependency checksum checks and27license/notice records are retained.

The application creates a no-argument AnnotationConfigApplicationContext, registers LifecycleConfig, calls refresh(), then retrieves/uses LifecycleBean and closes the context. The target is a default non-lazy singleton. The observed filtered target order is instantiation → repository setter population → observer before-init → InitializingBean.afterPropertiesSet → observer after-init → use.

| Recorded stage | Repository present | Demo initialized field |
| --- | --- | --- |
| instantiated | false | false |
| populated | true | false |
| before-init | true | false |
| initialized | true | true |
| after-init | true | true |
| used | true | true |

LifecycleBean receives Trace as constructor-supplied instrumentation; only its illustrated Repository dependency is absent initially. @Autowired setRepository supplies that reference. afterPropertiesSet checks the repository and sets initialized=true. **initialized is the application's private demo field, not a universal Spring status flag.** The observer logs this target and returns the same object. Identity assertions confirm that normal lookup returns that original target; the demo does not create a proxy or show universal wrapping behavior.

Actual JUnit proof output:

```text
lifecycle order: instantiated > populated > before-init > initialized > after-init > used
constructor repository absent: true
before init repository present: true
before init initialized: false
after init initialized: true
lookup returns original: true
normal use result: ready:repository
lazy lifecycle events after refresh: 0
lazy lifecycle events after lookup: 5
constructor dependency available inside constructor: true
```

Actual standalone output:

```text
events before lookup: 5
lookup returns original: true
use result: ready:repository
instantiated | dependency=false | initialized=false
populated | dependency=true | initialized=false
before-init | dependency=true | initialized=false
initialized | dependency=true | initialized=true
after-init | dependency=true | initialized=true
used | dependency=true | initialized=true
```

Five target events already exist before eager-bean lookup; lookup does not repeat initialization, and use adds the sixth event. Separate controls verify zero target events after refresh for @Lazy and five after its lookup, and repository availability inside constructor injection. These observations do not imply every bean initializes eagerly, every dependency is injected after construction, or all container beans are absent in the lazy test.

Six official Spring pages/eight bounded claims and exact6.2.11framework-source evidence are retained. Source-JAR hashes, four source-file hashes and11line excerpts cover createBeanInstance/populateBean/initializeBean, before/after processor chains and init-method invocation. The source inspection supports the illustrated normal path; it is not a complete trace of all Aware callbacks, instantiation-aware processing, proxy behavior, scopes or destruction. The callback here is InitializingBean.afterPropertiesSet, not @PostConstruct. Official URLs, retrieval/version distinctions and excerpts are under source/evidence/java-doc-* and java-framework-source-*. No fabricated output or performance benchmark is used.

## Actual encoded export

- File output/week-03/day-01/video.mp4: **2,070,692bytes**, **38.250000s**, native **1080×1920**, **60FPS**, **2295frames**.
- H.264/libx264, **yuv420p**, limited range. FFprobe confirms bt709 primaries/transfer/matrix: Rec.709 SDR. RGB source is explicitly converted to limited-rangeBT709; no HDR claim.
- AAC-LC,48kHz,stereo, configured192kbps. Actual audio duration38.250000s/video duration38.250000s. Fast-start moov precedes mdat.
- Full decode exit0/empty errors; all2295video and1794AAC packet timestamps continuous; zero black intervals.
- Final encoded audio **-14.36LUFS**, **-1.85dBTP**, LRA3.70. These are measured AAC input values, not loudnorm's hypothetical output settings or source-WAV values.
- Master SHA-256: `5784e7250d5a0d83e2e7a99e41f1078f5940a7c78b067b86e6be3ddbca34c9c2`.

60FPS was retained because direct streamed Pillow rendering completed without large frame sequences. Exact commands, actual FFprobe/decoder/timestamp/loudness output and input hashes are retained. Mux adds a deliberate−0.2dB safety gain for AAC headroom without changing clean narration.wav.

## Narration, captions and listening limitation

Local licensed Kokorov1.0 ONNX; male80%am_puck/20%am_fenrir at normal1.02. Seven coherent fresh utterances,0.08sordinaryjoins,2scompleted-overview reading hold before Thanks. Clean narration is **38.24075000s**,48kHzmonoPCM24,81whitespacewords; SHA `f988ee2eb478ed78e8eed6186edb9ce9f4ba18186f2900a53750d25612d40f3c`.

Only whole scene6 was regenerated to change Follow the whole lifecycle to Follow the initialization path. This narrows the spoken scope to the lesson rather than implying destruction or every lifecycle callback. Other six fresh source-segment hashes were unchanged. No isolated-word splice, pitch change, artificial slowdown or padding to fill runtime was used. Superseded trial records are labeled separately. Current voice metadata, model/style/ASR/environment/license checks and source-WAV-bound silence evidence were refreshed after that revision.

Raw unprompted local small.en ASR has **83reference/83recognized normalized tokens,0edits,0.0000%WER**, with no display mappings. The81whitespacewords become83normalized tokens due to hyphens. Final18captions contain3–7words, minimum1.09075s, match synthesis-script tokens and use observed word windows plus exact sample-derived utterance edges. Raw Thanks was recognized early and clamped to its exact inserted source-segment start36.9s; the raw ASR is preserved. No evenly divided estimates or karaoke effects were used.

Source peak-1.514415dBFS,0clippedsamples,above−60dB onset0.014979s. A zero first sample alone is not evidence of audible leading silence. Hook caption/speech begins at timeline0; the full hook lasts1.989625s. ASR, waveform, pitch and silence checks do not prove humanlike naturalness or perceived age.

Actual audio-input capability probe returned **audio content omitted because you do not support audio input** for the concrete hook segment. Consequently voice smoothness, pronunciation, rhythm and younger/middle-adult perceived age require manual listening approval. This explicit pending approval satisfies the current brief's unavailable-listening reporting instruction; it is not presented as a successful auditory review. Publication remains manual.

## Thumbnail, animation and mobile readability

Seven purposeful scenes retain the same object across repository population, before-init observation, callback state change, after-init observation and normal use. A separate constructor/lazy scene explains timing qualifications. Actual tests precede a progressive initialization overview and separate Thanks card.

Cover uses unmodified Inter900 at104px on all three lines: How Spring / Brings Beans / To Life. White#FFFFFF,navy#090F20,only To Life highlighted#0866FF,radius20,padding18/8. Every headline word is visible from sourceframe0. Sourceframe0 exactly equals cover.png before lossy encoding.61headline samples remain stable0–1s; meaningful technical motion begins1/60s, then the same object panel transitions1–2s. Separate exact-hook caption avoids headline overlap.

Actual decoded first-frame.png compared with cover.png has **SSIM0.996362**, exceeding.95. This allows normal lossy differences and is not a pixel-identical decoded-frame claim. Actual0.5/1/2s samples,200pxfeed/square/portrait crop previews and side-by-side are retained.

Captions use Inter700/52px,white,RGBAblack209≈82%,rounded12,padding26/14,dynamic measured width≤840,max2lines,center540/1380. Pillow textbbox and alpha_composite implement the actual style. Critical content stays within90..990/250..1520; diagrams are separated from the caption band. Final renderer preflight checked429states/200unique textbounds with0violations. Independent final source check sampled221states/128textbounds/23shapes/202captionlayouts with0unsafe/overlap violations. These are sampled checks, not every-frame human inspection.

Recap shows application register LifecycleConfig/refresh → construct → populate repository → process before init → init callback → process after init → ready lookup/use. Completed view holds **34.900–36.900s**, then Thanks.120decoded holdframes have max meanRGB variation0.003448at110×196sampling. Narrative edit times are based on observed speech, not Spring runtime performance.

The root inspected actual decoded opening, seven scenes, all six transition pairs, callback/boundary scenes at native size, recap, last frame, cover comparison, feed/profile crops and mobile browser screenshot. Hash-bound review files identify the exact revision. No every-frame manual watch or physical-phone acceptance is invented.

## Original soundtrack and actual playback

Original F-major-seventh sine-partial bed and gentle lifecycle cues were generated with Python/NumPy without stock music or commercial-song samples. Final mix.wav is38.250000s,48kHzstereoPCM16,measured-14.12LUFS/-1.79dBTP/0clipping. Music peak is45.25dB below narrationpeak; minimum active100msRMS separation32.31dB. Exact phrase/edit/hold boundary PCM and continuous-bed checks are retained. They support signal continuity, not listening approval. Final AAC measurements are independent, listed above.

Actual headless Chromium156.0.8078.79/Playwright1.62.1 at390×844 loaded metadata, played to1.067169s, sought2.2s and downloaded an MP4 whose SHA matches the master. It reported70decoded/1droppedframes in this short functional probe; this is not a smooth-playback benchmark, physical-phone test or auditory review. Pageerrors0. The localhost-only QA server was closed; local player is prepared but not deployed.

## Licenses, reproduction and delivery

Actual versions/licenses are retained: Python3.12.14PSF,Pillow13.0.0MIT-CMU,NumPy2.3.5/SciPy1.17.0BSD,FFmpeg/FFprobe7.1.5GPL-enabled/libx264GPL/nativeAAC. InterSILOFL1.1/DejaVu notices and pinned font hashes; kokoro-onnxMIT/KokoroApache2.0 model/styles; Whisper/faster-whisperMIT; Spring/MicrometerApache2.0,JUnitEPL/dependency notices,ECJEPL2.0 and actualOpenJDKnotice. Optional local browser QA uses PlaywrightApache2.0,ChromiumBSD/third-party notices and NodeMIT. No paid API, proprietary stock image, copied creator portrait or sampled song was used.

Asset-rights/originality/platform-policy records retain provenance and six freshDec5official policy fetches with bounded excerpts/hashes. Owner must confirm voice listening approval, current native AI disclosure/account controls, opening-frame cover selection/crops, originality/reused-content eligibility and license conditions before manual publication. No automatic thumbnail selection or monetization approval is promised.

Sources preserve Java, thumbnail/animation/caption/audio generation, actual test results, versions/model hashes and setup commands; model binaries,venvs,caches,bytecode and symlinks are excluded. source/report.py requires actual QA, browser download, voice metadata and hash-bound root review to agree. source/deliver.py independently probes/decodes packaged copies, verifies master equality/manifests andZIPmembership/CRC/every-memberSHA after final freeze. Results: source/evidence/platform-copy-checks.json and ../day-01-delivery-audit.json. checksums.sha256 excludes itself to avoid self-reference; archive hashes are separate. The final phone handoff includes all five publishing fields directly in chat as well as files.
