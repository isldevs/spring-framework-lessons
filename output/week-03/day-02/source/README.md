# Reproduce BeanPostProcessor

Approved topic **BeanPostProcessor**, theme **Bean Lifecycle**, publication **2026-12-01**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Keep the locked topic, date and sequence unchanged. Internal folder numbering does not belong in public media or publishing copy. No command here authorizes social upload, scheduling or live-player publication.

## Curriculum preservation

The requested78_WEEK_OVERVIEW.md was not found in the selected workspace including hidden/ignored paths, available local Git history or complete current remote master tree. Connected GitHub retrieval returned404. The current remote tree was5b2283b61584270edec76e4f59cc91d927e98576, with6530entries and truncated=false. Broad matches were only previous search evidence and Spring documentation filenames. No curriculum document was created, replaced, renamed or edited. The explicit locked production prompt supplies this lesson's topic/date. See evidence/curriculum-local-check.json and curriculum-remote-check.json. The unavailable overview could not be compared; this is not a complete78-week curriculum audit.

## Java instance-processing example

From the lesson directory:

```sh
bash source/java/run.sh
```

The project pins Spring/spring-test6.2.11, JUnit Jupiter5.12.2/platform1.12.2, Micrometer1.15.4 and ECJ3.40 targetingJava17. Actual runtime/compiler/dependency output and checksums are captured by the Java stage; a Java21runtime must not be relabeled a full JDK/javac/Maven/Boot build. Dependency licenses, source hashes, commands, raw stdout/stderr, exit codes and JUnit XML reports are retained under source/java and source/evidence/java-*.

AppConfig's static, dependency-free wrappingPostProcessor factory registers the custom WrappingPostProcessor early. It filters DefaultMessageService instances. The before hook records the original target and its uninitialized state, then returns that same reference. InitializingBean.afterPropertiesSet completes this target's setup. The after hook observes initialized=true and returns a new WrappedMessageService implementing the same MessageService interface.

The context's getBean(MessageService.class) and named interface lookup expose the wrapper. The wrapper's delegate remains the same original target. Its message operation delegates and prefixes the target's hello with wrapped:. The actual run produced wrapped:hello with one wrapper call and one target call. Repeated lookup must not rerun the initialization callbacks. The target's initialized field and Trace events are application-owned instrumentation, not a universal Spring flag or exhaustive framework trace.

The focused target/caller sequence asserted by the tests is:

```text
constructed > before-init > initialized > after-init > wrapper-created
> caller-received-wrapper > wrapper-call > target-call
```

Two additional controls check an unchanged non-target AuxiliaryBean and DefinitionMarker, a BeanFactoryPostProcessor that modifies the messageService definition's markedByFactoryProcessor metadata before the target singleton exists. It deliberately does not call getBean. This illustrates the instance-versus-metadata boundary without creating the target prematurely.

This is a handwritten delegating wrapper, not a JDK/CGLIB proxy. Not every BeanPostProcessor creates a replacement. The lifecycle drawing is a simplified path for this example; advanced proxy creation can happen at other lifecycle stages. Returning a compatible interface wrapper does not mean a concrete DefaultMessageService lookup should be used. No universal eager-initialization, performance or full-business-coverage claim is made.

Three actual JUnit tests passed with no failures or skips: exposesCompatibleWrapperAfterInitializationAndDelegatesToOriginal, leavesNonTargetBeanUnchanged and factoryProcessorChangesMetadataBeforeTargetSingletonExists. Main/test compilation, JUnit and the standalone PostProcessorDemo all exited0 with empty stderr. The actual trace and results are in evidence/java-junit.stdout.txt, java-application.stdout.txt and java-verification-result.json. The class target is Java17, executed on the captured OpenJDK21.0.13 runtime. Relevant official documentation and version-pinned framework-source inspection are retained by the Java stage. Introductory reference: https://docs.spring.io/spring-framework/reference/core/beans.html .

## Local Kokoro narration and alignment

Literal synthesis inputs are source/script-input.json. When regeneration is intended, use the retained setup and local environment:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/align.py
```

Follow [voice/README.md](voice/README.md) for the complete environment verification, silence scan and finalize-voice provenance steps after regeneration. Generate coherent scene-level speech near normal model pacing. Do not slow it to fill time or splice isolated words. Actual sample lengths, local ASR word windows and sample-derived edges supply captions/animation cues; never divide timing evenly. Preserve raw ASR scores/timestamps and any literal-script mappings separately. Model/style/ASR hashes, pinned revisions, inference/alignment locks and license evidence preserve reproduction without committing large binary models, environments or caches.

Actual auditory review is separate. If unavailable, naturalness, terminology pronunciation, rhythm and perceived young-to-middle adult age require manual listening approval. ASR/G2P/pitch/signal checks, rendering and browser playback do not establish listening acceptance. The newest lesson brief permits this explicitly pending approval; it does not authorize fabricated auditory acceptance or robotic substitute speech.

## Visual and original-audio production

The free/open-source pipeline uses Python/Pillow, NumPy/SciPy, local Kokoro/Whisper and FFmpeg/FFprobe. Exact versions and commands accompany the sources. Install the production Python packages with `python -m pip install -r source/requirements-production.txt` in a separate environment from the voice lock. FFmpeg/FFprobe7.1.5 must be on PATH. The build order is:

```sh
python source/audio/mix.py
python source/animation/render.py --render-silent
python source/mux.py
python source/write-narration-script.py
python source/qa/verify.py
```

Render native1080×1920frames. Sourceframe0 and cover.png use the complete How Spring / Transforms / Your Beans composition, only Transforms highlighted blue. Meaningful technical background motion begins immediately while the headline remains stable for the first second, then the same technical element transitions into the explanation. The distinct spoken hook uses a separate caption band. Actual FPS and timing are reported after rendering.

Caption style is InterBold700–800 at48–56px, white,82%black rounded panels,26/14padding,12radius,dynamic width≤840,max2lines,center540/1380. Pillow textbbox measures glyph bounds before RGBA compositing. Critical content stays within90..990/250..1520, with diagrams/code above the dedicated caption region. thumbnail-style.json, subtitle-style.json and layout evidence retain actual values.

Animate the actual instance/reference/call flow: original target, before hook, initialization callback, after hook returning wrapper, context exposing that wrapper and caller reaching the initialized target through delegation. Keep the before/after reference identity and instance-versus-metadata distinction visible. The complete progressive recap holds for at least2seconds before the separately narrated Thanks card.

Original deterministic NumPy music/effects sit beneath the unchanged narration. Measure the final mix and encodedAAC separately; WAV metrics do not prove encoded audio. No commercial song sample, proprietary stock recording or paid voice/music API is used.

Final FFprobe, full decode, timestamps, cover similarity, alignment, layout and opening/crop/transition/recap/ending checks belong to ../verification-report.md. Sourceframe0 may exactly equal cover before encoding; decoded first-frame comparison must allow lossy differences and must not be called pixel-identical. Record actual limitations rather than inferring perceptual approval from objective checks.

## Publishing copy and frozen packages

source/publishing-fields.json and source/publishing/ retain the exact five phone-copy fields: youtube-title.txt, youtube-description.txt, youtube-tags.txt, youtube-pinned-comment.txt and facebook-caption.txt. They match both platform metadata files and disclose synthetic narration. Final chat delivery must paste all five in separate copyable blocks as well as providing download links.

Six official YouTube/Meta policy pages were freshly fetched on2026-12-07, allHTTP200. Bounded excerpts, response hashes and actual applicability checks are retained under source/evidence/policy-*. Full articles are not redistributed. Confirm actual native disclosure/account controls and cover/crop options before publication; no monetization or automatic thumbnail selection is guaranteed.

After all media, reports, sources and review records are frozen:

```sh
python source/deliver.py --packages
python source/deliver.py --finalize
```

The finalizer must verify platform copies against the master, probe/decode them, refreshSHA256manifests and verify ZIP membership/CRC/every-member hashes. Rebuild manifests/packages after changing any signed file. The production ZIP and separate YouTube/Facebook upload ZIPs live alongside the lesson folder. Exact measured media/runtime results belong to the final report and status.

Optional local mobile-player generation is separate from deployment. A local headless play/seek/download check, if performed, is not physical-phone or auditory acceptance. Never claim a live player URL without actual deployment and manual authorization. Owner publication approval, manual voice listening approval when unavailable, native disclosure/account controls and cover/crop confirmation remain separate requirements. Repository source/file delivery retains standing authorization.
