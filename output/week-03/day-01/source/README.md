# Reproduce Bean initialization

Approved topic **Bean initialization**, theme **Bean Lifecycle**, publication **2026-11-30**, proposed **19:00 Asia/Phnom_Penh** (12:00UTC). Keep the locked topic, date and sequence unchanged. Internal folder numbering does not belong in public media or publishing copy. No command here authorizes social upload, scheduling or live-player publication.

## Curriculum preservation

The requested78_WEEK_OVERVIEW.md was not found in the selected workspace, available local Git history or complete current remote master tree. Connected GitHub file retrieval returned404; the recursive remote tree was not truncated. No curriculum document was created, replaced, renamed or edited. The explicit locked production prompt supplies this lesson’s topic/date. See source/evidence/curriculum-local-check.json and curriculum-remote-check.json. The unavailable overview could not be independently compared; that document-verification limitation must not be represented as a full curriculum audit.

## Real Java lifecycle verification

From the lesson directory:

```sh
bash source/java/run.sh
```

Actual pinned stack: Spring/spring-test6.2.11, JUnit Jupiter5.12.2/platform1.12.2, Micrometer1.15.4 and ECJ3.40 targetingJava17 on the capturedJava21.0.13runtime. This does not claim a full JDK/javac/Maven/SpringBoot toolchain. Exact dependency versions/checksums, licenses, commands, raw stdout/stderr, exit codes, XML reports and tested-source hashes are retained under source/java and source/evidence/java-*.

LifecycleBean receives Trace as constructor-supplied instrumentation. Its Repository is deliberately setter-injected through @Autowired setRepository. The constructor records repository absent/initializedfalse; Spring populates the setter; the observing BeanPostProcessor records before-init; InitializingBean.afterPropertiesSet validates Repository and sets initializedtrue; the observer records after-init; application use then returns ready:repository. The observer is registered by a static, dependency-free @Bean method, avoiding premature ordinary-bean construction from the processor declaration.

The canonical actual target sequence is:

```text
instantiated > populated > before-init > initialized > after-init > used
```

Three JUnit tests genuinely passed: the lifecycle/state/order test, a separate lazy-target control and a constructor-injection control. The standalone LifecycleDemo also ran successfully. Current tested-source hashes and actual outputs must remain tied to these results.

The before hook sees Repository present but initializedfalse. The initialization callback and after hook see initializedtrue. The demo processor returns the original target, and lookup identity is asserted. The lazy target has0events after refresh and5after lookup; construction is deferred in that control. The constructor-injected control confirms Repository is already available inside its constructor.

These are focused target observations, not an exhaustive global framework trace. Constructor injection occurs during construction; the after-construction population shown belongs to this Repository’s setter path. Not every bean is eagerly initialized, not every post-processor creates a proxy, and @PostConstruct is not the callback used here. This example specifically observes InitializingBean.afterPropertiesSet. No startup-performance benchmark or complete framework/business coverage is claimed.

Official Spring documentation and relevant version-pinned6.2.11 framework-source inspection are retained by the Java stage. The introductory official reference is https://docs.spring.io/spring-framework/reference/core/beans.html . Framework creation/population/initialization method excerpts support the simplified teaching path without treating edit timings as runtime measurements.

## Local Kokoro narration and alignment

Literal final synthesis inputs are source/script-input.json. Use the retained setup and local environment when regeneration is intended:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/align.py
```

Generate coherent scene-level speech at conversational pacing. Do not slow it merely to fill time or splice isolated words. Actual sample lengths, observed local ASR word windows and sample-derived edges supply captions/animation cues; do not divide timing evenly. Raw ASR scores/timestamps and any literal-script display mappings remain separately documented. Model/style/ASR hashes, pinned revisions, inference/alignment locks and retained license evidence preserve reproduction without committing large binaries/caches.

Actual auditory quality requires listening review. If unavailable, naturalness, terminology pronunciation, rhythm and perceived young-to-middle adult age require manual approval. Automatic ASR/G2P/pitch/signal checks, successful rendering and browser playback cannot establish listening acceptance. The newest lesson brief permits this explicit pending-review status; it does not authorize a fabricated auditory approval or substitute robotic TTS.

## Visual and original-audio production

The free/open-source production environment uses Python, Pillow, NumPy/SciPy, local Kokoro/Whisper and FFmpeg/FFprobe. Exact versions and commands accompany generated source. Once the source files are present, the normal build is:

```sh
python source/audio/mix.py
python source/animation/render.py --render-silent
python source/mux.py
python source/qa/verify.py
```

The renderer produces native1080×1920 frames and a complete cover composition from sourceframe0. Inter ExtraBold/Black white typography reads How Spring / Brings Beans / To Life, with only To Life on roundedblue#0866FF. Meaningful technical motion begins immediately, headline stays stable through the first second, then the same technical element transitions into the explanation. The spoken hook differs from the headline, so it occupies a separate subtitle band.

Caption style is InterBold700–800 at48–56px, white,82%black rounded panels,26/14padding,12radius,dynamic width≤840,max2lines,center540/1380. Pillow textbbox measures actual glyph bounds before RGBA compositing. Critical content remains within90..990/250..1520; code/diagrams must stay clear of the dedicated caption region. Actual thumbnail-style.json/subtitle-style.json and layout checks retain the values used.

Animate the recorded object/reference/state changes, not generic decoration: an existing but not yet initialized target; Repository supplied by setter; before hook; afterPropertiesSet’s state transition; after hook; application lookup/use. Keep constructor-DI and lazy-creation boundaries visible. The completed progressive recap holds for2seconds before the separately narrated Thanks card.

Background music/effects are original deterministic NumPy synthesis beneath the unchanged narration. Capture actual final mix and encoded-AAC loudness/true-peak separately. A WAV metric does not prove encoded AAC. No commercial song sample, proprietary stock recording or paid voice API is authorized.

Final FFprobe, full decode, timestamps, cover similarity, caption synchronization, layout bounds and opening/crop/transition/recap/ending evidence are recorded after rendering. Sourceframe0 can equal cover exactly before encoding; decoded first-frame comparison must allow normal lossy differences and must not be called pixel-identical. Actual export/audio/browser checks and any unverified review are listed in ../verification-report.md.

Optional local mobile-player generation is separate from deployment. A local headless play/seek/download test, if performed, is not physical-phone or auditory acceptance. Never claim a live player URL without an actual deployment and manual authorization.

## Publishing fields and frozen packages

The exact five phone-copy fields are source/publishing-fields.json and source/publishing/: youtube-title.txt, youtube-description.txt, youtube-tags.txt, youtube-pinned-comment.txt and facebook-caption.txt. They match the metadata files and disclose AI narration. The final chat handoff must paste all five fields directly in separate copyable blocks as well as download links.

After all media, reports, sources and actual review records are frozen:

```sh
python source/deliver.py --packages
python source/deliver.py --finalize
```

Packaging must verify each platform copy against the master, probe/decode it, refresh SHA256 manifests and verify ZIP membership/CRC/each-member hashes. Do not alter signed files after package freeze without rebuilding manifests/ZIPs. The complete production ZIP and separate YouTube/Facebook upload ZIPs live beside the lesson folder. Owner publication approval, pending voice listening quality, native disclosure/account controls and manual cover/crop review remain separate requirements. No monetization or automatic cover selection is guaranteed.


## Final media and narrative export

The actual MP4 is 38.25 seconds, 1080×1920 at 60 FPS (2295 frames), H.264/AAC stereo at 48 kHz, Rec.709 SDR, with fast-start. Master SHA-256: 5784e7250d5a0d83e2e7a99e41f1078f5940a7c78b067b86e6be3ddbca34c9c2. Actual encoded audio is −14.36 LUFS / −1.85 dBTP; cover-versus-decoded-first-frame SSIM is 0.996362.

The final clean Kokoro narration is 38.24075 seconds and 81 whitespace words. Whole scene 6 was regenerated to narrow the closing phrase to “initialization path”; no slowdown or individual-word splice was used. Eighteen captions use observed ASR windows and sample-derived edges. The complete recap holds 34.9–36.9 seconds before Thanks. Run `python source/write-narration-script.py` to refresh the public narration script from the current hash-guarded timing and literal input; the rebuild script includes this step.

After actual encoded QA and an explicit hash-bound visual-review record, `python source/report.py` writes the measured report and status. Optional local player QA: `python source/mobile-preview/build.py qa/mobile-player`, then `node source/qa/browser-player.mjs` with the pinned Playwright package available. This starts a localhost-only test on a checked-free port, verifies play/seek/download, then closes it. It does not deploy a site or establish physical-phone or auditory approval.

Voice naturalness, terminology pronunciation and perceived age still require manual listening approval, as permitted by the current brief. No social upload, scheduling or publication occurs. The named 78_WEEK_OVERVIEW.md was unavailable in the searched sources; no curriculum document was created or modified, and the supplied locked topic/date were preserved.
