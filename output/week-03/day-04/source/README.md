# Reproduce Initialization failure

Approved topic **Initialization failure**, theme **Bean Lifecycle**, publication **2026-12-03**, proposed **19:00 Asia/Phnom_Penh (12:00 UTC)**, unchanged. Internal curriculum numbering must stay outside public video, audio and publishing text. No command here authorizes social upload, scheduling or live-player deployment.

## Curriculum preservation

The requested78_WEEK_OVERVIEW.md was absent from the selected workspace including hidden/ignored paths, available Git history and the complete remote master tree at81b884e752821174f7cdee820e5de8577b397f18:7621entries,truncated=false. Connected retrieval returned404. No curriculum document was created, edited, renamed or replaced. The supplied locked prompt governs this topic/date. See evidence/curriculum-local-check.json and curriculum-remote-check.json; this is not a complete78-week curriculum audit.

## Actual Java initialization cases

From the lesson directory:

```sh
bash source/java/run.sh
```

Pinned Spring/spring-test6.2.11, JUnit Jupiter5.12.2/platform1.12.2, Micrometer1.15.4 and ECJ3.40.0 targetJava17 on the captured OpenJDK21.0.13runtime. This lesson uses **InitializingBean.afterPropertiesSet()**, not the Jakarta annotation callback. No Jakarta API dependency, fullJDK/javac/Maven/Boot build is claimed. Eleven published JAR checksums,27license records,8executed Java source hashes, actual commands/stdout/stderr/JUnitXML and exact documentation/framework evidence are retained by the Java stage.

ConfigValidator receives Settings and Trace through its constructor. Trace is application instrumentation. afterPropertiesSet parses Settings.endpoint(), requires https and a host, then sets the demo initialized flag. The flag is application state, not a universal Spring internal bit. URI validation uses the reserved api.example.test host; no network request, payment or servlet server is started.

Contexts.unrefreshed registers Trace through a supplier, HealthyBean and the selected DemoConfigs class. Three real JUnit context tests passed,0failures/skips, and standalone InitializationFailureDemo exited0. Main/test compilation and JUnit also exited0. Both JUnit and demo use logging.properties atSEVERE to suppress expected refresh warnings; the actual caught eager/lazy exceptions and root causes remain in full raw stack traces. Empty stderr does not mean Spring never logs warnings.

- **EagerInvalid:** configValidator is a non-lazy singleton. refresh() attempts creation, afterPropertiesSet throws IllegalStateException with endpoint must use https and include a host, Spring reports BeanCreationException and refresh fails. Context is inactive. Actual trace: constructed→initializing→rejected.
- **Valid:** a separate fresh context uses https://api.example.test, refresh succeeds and context is active. getBean(ConfigValidator.class).use() returns ready:api.example.test. One callback and repeated lookup identity are asserted. Trace: constructed→initializing→initialized→used. The failed context is not refreshed again.
- **LazyInvalid:** refresh succeeds without creating the lazy target (0events/0callbacks). Later getBean triggers actual BeanCreationException with the same original IllegalStateException. This context stays active; the same HealthyBean remains retrievable and ping() returns healthy. The failed target is absent from the singleton cache.

The actual tests are eagerInitializationFailureAbortsContextRefresh, correctedConfigurationInitializesInAFreshContext and lazyLookupFailureDoesNotDeactivateAlreadyRunningContext. Real proof is source/evidence/java-junit.stdout.txt and java-application.stdout.txt, summarized in java-verification-result.json; full stacks are java-eager-refresh-stacktrace.txt and java-lazy-lookup-stacktrace.txt.

The scope is eager creation during context refresh versus deferred lookup. A lazy bean can still be created early if an eager dependent requires it; the lazy test intentionally has no such dependent. Do not assume every runtime creation failure shuts down an active application, or that application code always recovers. Framework refresh cleanup does not guarantee rollback of external side effects or destruction of every partially initialized failed object. No benchmark, JVM termination, transaction/proxy behavior or complete business-correctness claim is made.

Six fresh official documentation pages/eight bounded claims and two exact6.2.11source artifacts/four extracted files/twelve line-indexed excerpts support the relevant normal path. Source inspection and official URLs are retained under source/evidence/java-doc-* and java-framework-source-*. Introductory reference: https://docs.spring.io/spring-framework/reference/core/beans.html .

## Local Kokoro narration and alignment

Literal inputs are source/script-input.json. Regenerate only when intended:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/align.py
```

Follow [voice/README.md](voice/README.md) for complete environment verification, silence scan and final provenance steps after regeneration. Generate coherent whole utterances near normal model speed. Do not slow speech to fill runtime or splice isolated words. Use actual final ASR windows plus source-sample edges; retain raw recognition, scores and any documented observed-span spelling/spacing mappings. Do not silently map semantic substitutions. Model/style/ASR hashes, locks and notices preserve reproduction without committing model binaries, caches or environments.

Actual listening approval is separate. When unavailable, naturalness, Java/Spring pronunciation, rhythm, joins and younger-to-middle-adult perceived age require explicitly pending manual approval. ASR/G2P/pitch/signal checks, rendering and browser playback do not establish these qualities. The latest brief permits pending listening approval; no auditory acceptance or inferior TTS substitute is invented.

## Visual and original audio production

Install the production lock in a separate environment from the voice lock, with recorded FFmpeg/FFprobe on PATH:

```sh
python -m pip install -r source/requirements-production.txt
python source/audio/mix.py
python source/animation/render.py --render-silent
python source/mux.py
python source/write-narration-script.py
python source/qa/verify.py
```

Render native1080×1920frames. Cover/sourceframe0 uses the complete One Failed Bean / Can Stop / Spring Startup headline, only Spring Startup on blue. Narration and meaningful technical motion begin immediately; headline remains stable0–1s, then the same technical element transitions1–2s. Reserve a distinct exact-hook caption region. Actual FPS/font/timing/SSIM and bounds are reported from the final revision.

Captions use InterBold700–800,48–56px,white,82%black,r12,padding26/14,dynamic actual glyph width≤840,max2lines,center540/1380. Pillow textbbox and RGBA alpha compositing implement the actual panels. Critical content stays90..990/250..1520 above the caption band. thumbnail-style.json, subtitle-style.json and layout evidence retain actual parameters.

Animate required configuration entering the eager singleton's callback, rejection/original cause, BeanCreationException and failed refresh. Correct the input and replay success in a separate new context. Preserve the lazy/active-context boundary. Progressively reveal the concrete configuration→bean creation→callback→exception/refresh outcome→corrected lookup/use recap, hold it complete for at least2seconds, then separately spoken Thanks in the same MP4.

Original Python/NumPy music/effects remain beneath unchanged narration. Measure the mix WAV and actual encodedAAC independently. No sampled commercial song or proprietary stock recording. Final FFprobe/full decode/frame+audio timestamps/first-frame similarity/alignment/layout/opening/crops/transitions/recap/ending and audio metrics belong to ../verification-report.md. Decoded-frame comparison allows H264loss; do not claim decoded pixel identity.

## Publishing and frozen packages

source/publishing-fields.json and source/publishing/ contain the exact five phone-copy fields: youtube-title.txt, youtube-description.txt, youtube-tags.txt, youtube-pinned-comment.txt and facebook-caption.txt. They match both metadata files and disclose AI narration. The final chat must paste all five in separate copyable blocks as well as supplying download links.

Six official YouTube/Meta policy pages were freshly fetched on2026-12-11, allHTTP200, with ≤25word excerpts/response hashes/applicability checks in source/evidence/policy-*. No full policy article is redistributed. Confirm native AI disclosure/account controls, manual cover/crops, originality/reused-content eligibility and retained license conditions before publication. No monetization or automatic thumbnail-selection guarantee.

After actual media/report/source/review freeze:

```sh
python source/deliver.py --packages
python source/deliver.py --finalize
```

The finalizer must independently probe/decode packaged copies, verify master equality, refresh SHA-256 manifests and check ZIP membership/CRC/every-memberSHA. Refresh packages/manifests after signed-file changes. Complete production and separate platform upload ZIPs live alongside the lesson folder; actual outcomes are in the delivery audit.

An optional local phone-player build is not a deployment. Headless play/seek/download is functional evidence, not physical-phone or auditory approval. No live URL is claimed without an actual authorized deployment. Repository file/source delivery retains standing authorization; social publication remains manual.
