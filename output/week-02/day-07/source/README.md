# Reproduce Injection unit tests

Approved topic **Injection unit tests**, publication date **2026-11-29**, proposed **19:00 Asia/Phnom_Penh** (12:00UTC). Keep curriculum dates and sequence unchanged. Internal folder numbering does not belong in public media or publishing copy. No rebuild command authorizes social upload, scheduling or live-player publication.

## Status and evidence

This directory retains the real Java example/tests, local narration inputs/provenance and reproducible production sources. The authoritative actual rendered-file, packaged-copy, audio and visual checks are in ../verification-report.md. **Perceptual narration acceptance remains UNVERIFIED** unless an actual listening review is explicitly recorded. ASR, signal measurements, successful encoding and browser playback cannot establish naturalness, technical-term pronunciation or perceived age. Do not infer publication approval from an MP4 or prepared package.

## Real isolated Java tests

From the lesson directory:

```sh
bash source/java/run.sh
```

The actual pinned stack is JUnit Jupiter5.12.2/platform1.12.2; Spring/spring-test6.2.11 and Micrometer1.15.4 are used only by the separate managed example. ECJ3.40 compiles a Java17 target on the captured Java21.0.13 runtime. This is not a claim that a full JDK/javac/Maven/Boot toolchain is installed. Dependency hashes/licenses, actual commands, raw stdout/stderr, exit codes, XML reports and tested-source hashes are retained under source/java and source/evidence/java-*.

OrderService and PaymentGateway are plain Java core types. `new OrderService(fake).placeOrder(1250,2)` multiplies unitCents by quantity, calls the supplied gateway and prefixes its receipt with `order:`. A RecordingGateway increments calls, records lastCents and returns `fake-paid:` plus the amount.

Two isolated JUnit methods run with only build/core, build/test-isolated and the standalone JUnit1.12.2 JAR on the runtime classpath. No Spring JAR is included; both tests assert that loading org.springframework.context.ApplicationContext fails with ClassNotFoundException.

The positive test asserts `order:fake-paid:2500`, one gateway call,2500cents and the exact supplied fake reference. The negative test asserts an IllegalArgumentException for quantity0 and zero gateway calls. Both actually passed. The constructor's Objects.requireNonNull guard is an explicit implementation choice, not an automatic constructor-injection guarantee.

A **separate** managed-context JUnit method loads OrderConfig, retrieves the same service/gateway references and verifies `order:demo-paid:2500`. It demonstrates that the same plain class can be a Spring-managed bean. It is not part of the isolated run or proof that the isolated unit tests verify container wiring/proxies. Total actual verification is2isolated tests plus1separate managed test,0failures/skips. No real payment, performance benchmark or comprehensive business coverage is claimed.

Official Spring unit-testing guidance and actual retrieval evidence are retained by the Java stage. The public reference is https://docs.spring.io/spring-framework/reference/testing/unit.html . Isolated tests verify the exercised calculation/delegation; use appropriate integration tests for container configuration and proxy behavior.

## Narration and alignment

Literal final synthesis inputs are in source/script-input.json. Use the retained local environment/setup scripts when regeneration is intended:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/align.py
```

Normal conversational inference must not be slowed to fill runtime. Preserve coherent scene-level speech and brief joins. The final narration's actual sample length, observed ASR word windows and sample-derived scene edges supply captions and animation cues; never divide timing evenly. Actual timing/voice hashes, model/style licenses and inference/alignment locks belong to source/voice and source/timing.json. Do not relabel current objective results as a listening review.

Models, virtual environments, caches, bytecode and symlinks are excluded from delivery. Download/setup scripts, pinned revisions, hashes, license evidence and source segments preserve reproduction without redistributing large caches. The native-language model/voice must be commercially compatible; no paid API or substitute robotic TTS is authorized.

## Visual and audio production

The production pipeline uses Python/Pillow/NumPy, local Kokoro/Whisper and FFmpeg/FFprobe. Source directories retain exact versions and commands. Once generated source files are present, the build sequence is:

```sh
python source/audio/mix.py
python source/animation/render.py --render-silent
python source/mux.py
python source/qa/verify.py
```

The renderer produces native1080×1920 frames, a complete cover composition at sourceframe0, meaningful first-second background motion and a purposeful1–2second transition. Inter ExtraBold/Black headline style is white with only Starting Spring on rounded blue#0866FF. The opening spoken hook occupies a separate caption band because it differs from the cover wording.

Caption styling uses InterBold700–800 at48–56px, measured glyph bounds, white text,82%black rounded panels,26/14padding,12radius,dynamicwidth≤840,max2lines and center540/1380. Important content stays within90..990/250..1520 and the dedicated caption region stays separate from code/diagrams. Actual thumbnail-style.json/subtitle-style.json and layout checks document the generated settings. Retain the completed progressive recap for2seconds before the separately narrated Thanks card.

Background music and effects are original deterministic NumPy synthesis beneath the unchanged narration. Inspect actual mix and encoded-AAC loudness/true-peak separately; a WAV measurement does not prove AAC output metrics. No sampled commercial song or proprietary stock asset is used.

The actual final FFprobe, full-decode, timestamp, caption, cover-SSIM, opening/crop/transition/recap/ending and audio checks are recorded after rendering. Sourceframe0 may equal cover exactly before lossy encoding; decoded first-frame similarity must use a measured tolerance and must not be called pixel-identical. A local mobile-player build, if prepared, is separate from deployment; no native account/physical-phone approval follows from automated browser tests.

## Publishing text and package freeze

The exact five phone-copy fields are in source/publishing-fields.json and source/publishing/: youtube-title.txt, youtube-description.txt, youtube-tags.txt, youtube-pinned-comment.txt and facebook-caption.txt. They match the two metadata files and disclose AI narration. The final chat handoff must paste all five fields directly in separate copyable blocks, in addition to file links.

After all media, source, reports and actual review records are frozen, run the retained packaging script:

```sh
python source/deliver.py --packages
python source/deliver.py --finalize
```

It must verify each platform copy against the actual master, probe/decode it, refresh SHA256 manifests and verify ZIP membership/CRCs/each-member hashes. Do not alter a signed source/report after package freeze without rebuilding checksums and ZIPs. The full production ZIP and separate YouTube/Facebook upload ZIPs live beside the lesson folder. Owner approval, actual voice listening acceptance, native disclosure/account controls and manual thumbnail/crop review remain separate publication requirements. No monetization or automatic cover selection is guaranteed.


## Current frozen media revision

Actual MP4:36.233333s,1080×1920,60FPS,2174frames,H.264/AAC48kHzstereo,Rec.709SDR,fast-start. MasterSHA256ea0b08d0e7dd183d111911d258d6d47c6a98d1d43b053bca3241d24b31d3908e. ActualencodedAAC−14.28LUFS/−1.68dBTP;coverSSIM0.994523. FreshcleanKokoro84words/36.220208s/80Puck20Fenrir1.02;onlywholeutterance6regeneratedtokeepcaptionsreadable.19observed-timecues,minimum1.02s,full2srecapholdbeforeThanks. RawASR85ref86hyp7edits8.2353%WERwithdocumentedcompound/numberdisplaymaps,notzeroerrororlisteningapproval.

Run `python source/report.py` only after actualQA and a hash-bound visual-review record are present. It refuses to report a different master as reviewed. Optional `python source/mobile-preview/build.py qa/mobile-player` and `node source/qa/browser-player.mjs` recreate a localhost-only390×844Chromiumfunctionalplay/seek/downloadtest (notauditory/physicalphoneacceptance). source/qa/package.json pinsPlaywright1.62.1;existinglocalChromium156/Node24wereused. Nativecontrols/playsinline/downloadssourceisreadybutnotdeployed.

StrictproductionacceptanceremainsINCOMPLETEforauditorynaturalness/terminology/perceivedage. See verification-report.md ratherthaninferringcompleteacceptancefromrenderingorautomaticchecks. No socialupload/scheduling/publicationisperformed.
