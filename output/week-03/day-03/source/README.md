# Reproduce @PostConstruct

Approved topic **@PostConstruct**, theme **Bean Lifecycle**, publication **2026-12-02**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Preserve this locked topic/date/sequence. Internal folder numbering does not belong in public video, audio or metadata. No command here authorizes social upload, scheduling or live-player deployment.

## Curriculum preservation

The requested78_WEEK_OVERVIEW.md was absent from the selected workspace including hidden/ignored paths, available local Git history and the complete current remote master tree. Connected GitHub retrieval returned404. The searched tree was0fee0145d6d09b6336297569d0695356b59a5975, with7040entries and truncated=false. Broad matches were prior search evidence and Spring documentation. No curriculum file was created, edited, renamed or replaced. The explicit locked prompt supplies this lesson's topic/date. See evidence/curriculum-local-check.json and curriculum-remote-check.json. This is not a complete78-week curriculum audit.

## Real Java callback example

From the lesson directory:

```sh
bash source/java/run.sh
```

The project pins Spring/spring-test6.2.11, Jakarta Annotation API2.1.1, JUnit Jupiter5.12.2/platform1.12.2, Micrometer1.15.4 and ECJ3.40 targetingJava17. Actual runtime/compiler versions, commands, dependency checksums and licenses accompany the Java stage. A Java21runtime must not be relabeled a full JDK/javac/Maven/Boot installation. JUnit XML, raw stdout/stderr, captured exceptions and executed source hashes are retained under source/java and source/evidence/java-*.

PaymentClient is a Spring-managed component. Its constructor receives Trace as application-owned instrumentation; its illustrated Settings dependency is absent initially. Spring calls the @Autowired setSettings setter, then the Jakarta @PostConstruct validate callback reads the injected endpoint and checks https plus a host. It records validated=true before normal use. validated and Trace events are demo application state, not universal Spring status flags. The reserved https://payments.example.test endpoint is parsed and validated; no payment or network request occurs.

The focused sequence is:

```text
constructed > injected > post-construct > validated > used
```

Three actual JUnit tests passed with no failures/skips. They assert order/state/dependency identity and callback count, invalid configuration failing initialization with its actual nested cause, and plain new leaving setter injection/callback unapplied. Repeated lookup returns the same initialized singleton without repeating the callback. An unrelated @Lazy bean remains uncreated during target initialization/use and is created only after explicit lookup. This demonstrates that this bean's PostConstruct is not a global application-readiness signal. The standalone PostConstructDemo returned ready:payments.example.test. Exact actual proof is evidence/java-junit.stdout.txt and java-application.stdout.txt, summarized in java-verification-result.json.

Constructor injection supplies arguments during construction; the animation deliberately shows setter injection. Plain Java construction does not automatically execute Spring annotation processing. The example's Spring post-processor invokes the Jakarta callback during the normal initialization path, not after every application bean or after every possible processor/proxy stage. Do not assume transaction proxy advice is active during the callback. No universal absence of advice, complete-lifecycle coverage, benchmark or full-business-correctness claim is made. Official documentation and relevant exact-version framework-source inspection are retained by the Java stage.

## Local Kokoro narration and alignment

Literal synthesis inputs are source/script-input.json. Regenerate only when intended:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/align.py
```

Follow [voice/README.md](voice/README.md) for the complete environment verification, silence scan and final provenance steps required after regeneration. Generate whole coherent utterances at normal pacing, not isolated-word splices or slowdown to fill runtime. Use final actual ASR windows and sample-derived edges, never uniformly divided estimates. Preserve raw scores/timestamps and any documented technical-term display mappings. Locks/model/style/ASR hashes and license evidence preserve reproducibility without committing binary models, caches or environments.

Actual listening approval is separate. If unavailable, naturalness, terminology pronunciation, rhythm, joins and younger-to-middle-adult perceived age require manual approval. ASR/G2P/pitch/signal analysis, rendering and browser playback do not establish these qualities. The current brief explicitly permits pending manual approval; no auditory acceptance or inferior substitute TTS is invented.

## Visual and original audio production

Install the production Python lock in an environment separate from the voice lock, with the recorded FFmpeg/FFprobe build on PATH:

```sh
python -m pip install -r source/requirements-production.txt
python source/audio/mix.py
python source/animation/render.py --render-silent
python source/mux.py
python source/write-narration-script.py
python source/qa/verify.py
```

Render native1080×1920frames. Sourceframe0 and cover use the complete When Does / @PostConstruct / Actually Run? headline, only @PostConstruct on blue. Meaningful technical background motion starts immediately while the headline remains stable0–1s, then the same technical element transitions1–2s. The spoken hook has its own subtitle band. Exact FPS, font sizes and timing are reported from the finished revision.

Captions use InterBold700–800,48–56px,white,82%black rounded panels,r12,padding26/14,dynamic actual glyph width≤840,max2lines,center540/1380. Pillow textbbox measures the bounds and RGBA alpha_composite produces the panel. Important content stays in90..990/250..1520 above the dedicated caption region. Actual thumbnail-style.json/subtitle-style.json/layout evidence retain the parameters used.

Animate construction, injected settings, annotated callback, endpoint validation/failure and ordinary use. Preserve the setter-injection scope, per-bean readiness boundary and transaction-advice caution. Finish a progressively revealed concrete initialization overview, hold it complete for at least2seconds, then show separately narrated Thanks in the same MP4.

Original NumPy music/effects sit beneath unchanged narration. Measure mix WAV and encoded AAC separately; one does not prove the other. No sampled commercial song or proprietary stock asset. Final FFprobe, full decode, frame/audio timestamps, alignment, safe-area/layout, opening/crops/transitions/recap/ending and audio metrics are in ../verification-report.md. Decoded first-frame similarity allows lossy differences and must not be described as pixel-identical.

## Publishing and frozen packages

source/publishing-fields.json and source/publishing/ contain the exact five phone-copy fields: youtube-title.txt, youtube-description.txt, youtube-tags.txt, youtube-pinned-comment.txt and facebook-caption.txt. They match both platform metadata files and disclose AI narration. The final chat handoff must paste all five in separate copyable blocks as well as supplying downloads.

Six official YouTube/Meta policy pages were fetched on2026-12-09, allHTTP200. Bounded excerpts, response hashes and applicability checks are in source/evidence/policy-*. Full articles are not redistributed. Confirm actual native disclosure/account controls, cover/crops, current originality/reused-content notices and license conditions before publication. No monetization or automatic thumbnail-selection guarantee.

After actual media, reports, sources and review records are frozen:

```sh
python source/deliver.py --packages
python source/deliver.py --finalize
```

The finalizer must independently probe/decode packaged copies, verify master equality, refresh SHA-256 manifests and check ZIP membership/CRC/every-member SHA. Rebuild manifests/ZIPs after any signed file changes. Complete production and separate platform-upload ZIPs live alongside the lesson folder. Actual outcomes belong to the final report/status and delivery audit.

An optional local mobile-player build is not a deployment. A headless play/seek/download check does not establish physical-phone or auditory acceptance. Do not claim a live URL without actual deployment and manual authorization. Repository file/source delivery retains standing authorization; social publication remains manual.
