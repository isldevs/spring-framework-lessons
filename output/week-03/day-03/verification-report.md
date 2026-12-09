# Verification report — @PostConstruct

**Actual narrated MP4 generated; Java, objective media and bounded visual checks passed. Manual voice-quality approval remains pending.** The latest brief explicitly permits reporting unavailable listening. No auditory naturalness, terminology-pronunciation, rhythm or younger-to-middle-adult perceived-age approval is claimed. No social upload, scheduling or live-player deployment occurred.

Locked topic **@PostConstruct**, theme **Bean Lifecycle**, publication **2026-12-02**, proposed **19:00 Asia/Phnom_Penh (12:00 UTC)**. These remain unchanged despite production on2026-12-09. 78_WEEK_OVERVIEW.md was absent from hidden/ignored workspace paths, available Git history and complete7040-entry remote master tree at0fee0145d6d09b6336297569d0695356b59a5975 (truncated=false); connected retrieval404. No curriculum document was invented or modified. The supplied locked topic/date govern this lesson. Evidence: source/evidence/curriculum-local-check.json and curriculum-remote-check.json.

## Real Java/Spring verification

**3 JUnit tests passed,0failures/skips**: two context cases plus a plain-construction control. Standalone PostConstructDemo passed. Main/test compilation, JUnit and demo all exited0. Actual stderr is empty under the recorded logging configuration. JUnit sets JUL toSEVERE to suppress the expected refresh warning for its deliberate invalid context; the actual thrown exception and nested cause are retained in full, not hidden or fabricated. No claim that Spring never logs warnings is made.

Pinned Spring/spring-test6.2.11, Jakarta AnnotationsAPI**2.1.1**, JUnit Jupiter5.12.2/platform1.12.2, Micrometer1.15.4, ECJ3.40.0. Java17-target compilation executes on captured OpenJDK21.0.13 runtime. No fullJDK/javac/Maven/Boot build is claimed. All8executed Java source hashes remain checked;12published dependency checksums freshly verified and29license records retained. Frozen script-input status describes preparation, while genuine execution records establish the later pass.

AppConfig imports the @Component PaymentClient and supplies Settings plus Trace. AnnotationConfigApplicationContext registers AppConfig, refreshes, retrieves/uses PaymentClient and closes. The target's illustrated business dependency uses @Autowired setSettings. Trace is constructor-supplied instrumentation: **this example does not imply all dependency injection happens after construction**.

PaymentClient has **jakarta.annotation.PostConstruct** on its no-argument void validate method. Spring's annotation processor invokes it after setter population. The method reads the injected endpoint, parses a URI, requires https and a host, then sets the application's validated flag. This flag belongs to this demo, not a universal Spring internal state. No endpoint connection or real payment occurs.

| Observed stage | Settings present | Demo validated flag |
| --- | --- | --- |
| constructed | false | false |
| injected | true | false |
| post-construct | true | false |
| validated | true | true |
| used | true | true |

Actual JUnit proof:

```text
lifecycle order: constructed > injected > post-construct > validated > used
constructor dependency present: false
callback dependency present: true
configuration validated: true
callback calls: 1
use result: ready:payments.example.test
unrelated lazy creations during target callback: 0
unrelated lazy creations after lookup: 1
invalid exception: BeanCreationException
invalid nested cause: IllegalStateException
invalid cause message: endpoint must use https and include a host
invalid context active: false
plain new dependency present: false
plain new callback calls: 0
plain new validated: false
```

Actual standalone output:

```text
events before lookup: 4
same bean on repeated lookup: true
callback calls: 1
dependency available in callback: true
configuration validated: true
unrelated lazy creations before use: 0
use result: ready:payments.example.test
trace: constructed > injected > post-construct > validated > used
constructed | dependency=false | validated=false
injected | dependency=true | validated=false
post-construct | dependency=true | validated=false
validated | dependency=true | validated=true
used | dependency=true | validated=true
unrelated lazy creations after lookup: 1
```

The valid callback runs once for this target singleton; repeated lookup returns the same ready reference without repeating it. Invalid http configuration genuinely produces **org.springframework.beans.factory.BeanCreationException**, root cause **java.lang.IllegalStateException**, message **endpoint must use https and include a host**; the failed context is inactive. The actual stack is source/evidence/java-invalid-context-stacktrace.txt, SHA`5614613189d08ee417cb8265962f4fc4b2d737c04852db2e26529936f770caa6`.

The unrelated @Lazy bean has0creations during this target callback and1after its own lookup, demonstrating that **@PostConstruct is per-bean initialization, not an all-application-beans-ready event**. The plain-new control leaves Settings absent and callback count0; an annotation alone does not trigger Spring processing on arbitrary Java objects. These controls run in the same test process/classpath; no separate Spring-free-classpath test is claimed.

Do not assume transactional proxy advice is active inside this callback. That boundary is supported by official documentation and normal-path source inspection, not by a transaction test. Proxy behavior, every Aware callback, every lifecycle stage, destruction and a full business/security configuration audit are outside this example. Constructor DI happens during construction; only the illustrated Settings dependency uses setter injection.

Official evidence: **6freshHTTP200pages**, **8bounded claims**, **2exact6.2.11source artifacts**, **4extracted files** and **12line-indexed excerpts**. Exact CommonAnnotationBeanPostProcessor / InitDestroyAnnotationBeanPostProcessor recognition/invocation, normal population→initializeBean path and default annotation infrastructure registration are inspected. @PostConstruct executes in the before-initialization processor phase in this normal path, not after every processor. Unversioned current-reference pages are distinguished from exact6.2.11Javadoc/source and Jakarta2.1API. Published source-JAR hashes and exact excerpts are retained in source/evidence/java-doc-* and java-framework-source-*.

## Actual encoded export

- File output/week-03/day-03/video.mp4: **2,244,727bytes**, **39.050000s**, **1080×1920**, **60FPS**, **2343frames**.
- H.264/libx264, **yuv420p**, limited-rangeRec.709SDR. Actual FFprobe matrix/primaries/transfer are bt709. Source RGB explicitly converts to BT709limited; no HDR claim.
- AAC-LC, **48000Hz stereo**, configured192kbps. Video39.050000s/audio39.050000s. Fast-start moov precedes mdat.
- Full decode exit0/empty errors; all2343video timestamps and1832AAC packet timestamps continuous.0black intervals.
- Actual encoded AAC: **-14.34LUFS**, **-1.80dBTP**, LRA3.70. These are input measurements of the real final stream, not hypothetical loudnorm output values.
- Master SHA-256: `fa3b40351287f99eefce8013c1e591530c8d8b96e25a00edc34d8fc12490113a`.

60FPS was practical with cached static Pillow layers and direct streaming rather than a large frame-image sequence. Mux uses−0.2dB AAC headroom without changing the clean source narration. Exact commands, frozen inputs, decoder/FFprobe/PTS/loudness results and hashes are retained.

## Fresh narration, alignment and listening limitation

Local Kokorov1.0 ONNX, male **80%am_puck/20%am_fenrir**, inference speed **1.02**. Seven coherent fresh utterances, ordinary joins0.08s. Whole utterances3/4 were shortened after an actual43.410292s trial to remove redundant wording while retaining the mechanism. Whole utterance5 was then regenerated to improve caption readability after the39.105208s candidate had a0.91225s four-word cue. A39.257042s candidate was also superseded because raw ASR recognized Other beings instead of Other beans; that semantic substitution was not silently mapped. The final whole-application qualification avoids that ambiguity. The other four fresh segment recordings remain unchanged; superseded trial logs/hashes are labeled. No old-lesson audio, isolated-word splice, pitch shift, artificial slowdown or duration-filling padding is used.

Final narration **39.040416667s**, **76whitespace words**,48kHzmonoPCM24; SHA`c4fcd7e44e8b838b10d025da326118481b08743277dc596fb19c9999587eace8`. Public narration-script.md is exported from the final hash-guarded WAV/timing, not an earlier trial. Source peak-1.514415dBFS,0clipped samples,−60dB threshold onset0.015062500s. Speech is placed at timeline0 without an intentional introduction gap. Waveform onset thresholds are not claimed as digital-silence duration; a zero first sample alone does not establish audible delay.

Raw unprompted local small.en ASR: **76reference/79recognized normalized tokens**, **6edits**, **7.8947%rawWER**. **3documented mappings** preserve original observed word windows, raw transcript and score. Repeated compounds use their actual observed-token indices rather than a uniqueness assumption. Exact spelling/case for technical captions comes from the verified literal synthesis script, with mappings disclosed. No perfect independent transcription is claimed when rawWER is nonzero.

Final **15caption cues**,3–7words each, minimum **1.090750s**, match the literal final script and have no overlaps. Alignment uses actual recognized word windows and exact sample-derived utterance boundaries; no evenly divided estimated timing. The hook is in its separate caption region from timeline0; the complete cover headline is not substituted for different spoken words. Source/timing.json and source/voice retain ASR/alignment edits, source-edge clamping and raw evidence.

The actual fresh hook was forwarded through the available audio interface; the model view returned **[omitted 1 audio items ...]**. This did not expose listenable audio to this review; actual listening was unavailable. **Voice naturalness, pronunciation, rhythm, perceived age and subjective mix quality require manual approval.** ASR, G2P, pitch, waveform/silence checks and successful playback are not listening acceptance. The latest brief permits this clearly pending review; no inferior TTS was substituted.

## Thumbnail, animation, captions and mobile review

Cover uses Inter900 white#FFFFFF on navy#090F20. Complete headline **When Does / @PostConstruct / Actually Run?**, with only **@PostConstruct** on blue#0866FF,radius20,padding18/8. Actual measured sizes, axis settings, positions and font hashes are in thumbnail-style.json. All words are visible from sourceframe0, with an independent exact-hook cue below. Sourceframe0 exactly equals cover before lossy encoding.

61headline samples remain stable0–1s; meaningful technical motion begins1/60s with54unique sampled states. The1–2s transition connects the same bean to the explanation with no black or silent title-card introduction. Actual decoded first-frame.png has **SSIM0.994931** against cover (threshold.95); normal H264 differences are allowed and decoded pixel identity is not claimed. Actual opening samples, feed/profile crops, mobile preview and cover comparison are retained.

Seven scenes carry PaymentClient through construction with Settings absent, setter injection, Jakarta callback configuration validation, genuine invalid/valid outcomes, per-bean/transaction qualifications, actual JUnit proof and a progressive concrete recap before Thanks. The simplified drawing shows this example's normal path, not all Spring internals. Narrative edit timings are aligned to speech, not Java runtime/performance measurements.

Caption style: Inter700/52px, white, blackRGBA209≈82%,r12,padding26/14,dynamic textbbox-measured width≤840,max2lines,center540/1380. Pillow RGBA alpha compositing implements the actual panels. Critical content lies within90..990/250..1520 above a dedicated caption band. Renderer preflight:397states/136unique textbounds; independent check:217states/115textbounds/24shapes/197captionlayouts,0unsafe/overlap violations. These sampled programmatic checks do not establish every-frame human inspection.

Completed recap holds **35.699667–37.699667s**, then spoken Thanks.120decoded holdframes checked at110×196 have maxmeanRGBdifference0.141512. Storyboard and render source record the concrete configuration/constructor/setter/callback/lookup-use path.

Root inspected21hash-bound images: cover and decoded opening/transition/scene samples, native constructor/injection/callback/outcome/proof/recap frames, ending, small-feed/profile crops and actual mobile browser screenshot. No every-frame manual watch, subjective listening or physical-phone acceptance is invented.

## Original soundtrack and functional playback

Original **E-major-add9** sine-partial bed and gentle initialization cues were generated with Python/NumPy, no sampled song or stock asset. Mix.wav measured-14.08LUFS/-1.79dBTP,0clipping. Musicpeak45.08dB below narrationpeak; minimum active100msRMS separation32.11dB. Smooth attacks/decays, ducking, fades and boundary PCM measurements support signal continuity, not auditory approval. Actual AAC metrics are independent and listed above.

Headless Chromium156.0.8078.79/Playwright1.62.1 at390×844 loaded metadata, played to1.073856s, sought2.2s and downloaded bytes matching the master SHA. It reported69decoded/0dropped frames in this short functional probe, not a smoothness benchmark, physical-phone or listening test.0pageerrors. Local QA server closed; phone-player page prepared locally, not deployed.

## Licenses, reproduction and manual publication

Production Python3.12.14PSF, Pillow13.0.0MIT-CMU, NumPy2.3.5/SciPy1.17.0BSD, FFmpeg/FFprobe7.1.5 GPL-enabled/libx264GPL/nativeAAC. Installed production licenses and hashes are retained. Voiceenv versions are distinct: NumPy2.5.4/SciPy1.18.1, kokoro-onnxMIT, KokoroApache2.0 model/styles, Whisper/faster-whisperMIT; exact locks, model/style/snapshot hashes and licenses retained. InterSILOFL1.1/DejaVu notices, Spring/MicrometerApache2.0, JakartaEPL-2.0 OR GPL-2.0 WITH Classpath-exception-2.0, JUnit/dependency notices, ECJEPL2.0 and OpenJDKlicense records preserved. Optional local browserQA uses NodeMIT/PlaywrightApache2.0/ChromiumBSD and third-party notices. No paid API, proprietary stock, copied creator portrait or sampled commercial music.

Six freshDec9official YouTube/Meta policy checks with bounded excerpts/hashes support the originality/disclosure/cover record. Owner must confirm voice listening approval, current native AI disclosure/account controls, opening-frame cover selection/crop, originality/reused-content eligibility and license conditions before manual publication. No automatic thumbnail selection or monetization approval is promised.

source/README.md and source/rebuild.sh retain exact Java tests, production generation code and final voice/alignment provenance. Venvs, models, node_modules, bytecode caches and symlinks are excluded. No old lessons/models were removed. source/report.py checks actual media/source/voice/image hashes before writing this report/status. source/deliver.py independently probes and fully decodes both platform copies, checks SHA equality, manifests and ZIPmembership/CRC/every-memberSHA. Actual packaging results are source/evidence/platform-copy-checks.json and ../day-03-delivery-audit.json. checksums.sha256 covers all delivered regular files except itself; archive hashes are separate. The handoff includes all five publishing fields directly in chat plus downloads. No social upload/scheduling/publication or live preview deployment.
