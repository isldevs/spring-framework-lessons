# Reproduction — Multiple implementations

Approved exact topic **Multiple implementations**, publication **2026-11-28**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Preserve this date despite later production. Internal curriculum numbers belong only in folder/production records, not public media or publishing copy. No social upload, scheduling or live-player publication is authorized by a local rebuild.

## Status and evidence

The technical examples, local Kokoro narration, aligned captions and original graphics/audio source are retained. See ../verification-report.md for actual encoded-file results, packaged-copy checks and remaining requirements. **Perceptual narration acceptance remains UNVERIFIED.** No ASR, signal measurement, successful rendering or packaging result supplies an actual listening review. Do not report full production acceptance or publication approval from those objective checks.

## Real Java verification

From the lesson directory run:

```sh
bash source/java/run.sh
```

The actual stack is Spring/spring-test6.2.11, JUnit Jupiter5.12.2/platform1.12.2, Micrometer1.15.4 and ECJ3.40 targeting Java17 on the captured Java21.0.13 runtime. This is not a claim that a full JDK/Maven/Boot toolchain is installed. Eleven pinned JARs have published-checksum, source and license records. Three actual JUnit methods compiled and executed with zero failures/skips. The deliberately failing ambiguous refresh produced an expected Spring WARN on stderr; compiler stderr was empty.

CardPaymentGateway and BankPaymentGateway implement PaymentGateway. Configs.Ambiguous imports OrderService and two eligible implementations without a primary preference. Required constructor injection fails refresh with UnsatisfiedDependencyException/root NoUniqueBeanDefinitionException and two candidates. Configs.Preferred supplies the card bean as @Primary, and OrderService receives that exact CardPaymentGateway instance. Configs.Narrowed imports QualifiedOrderService(@Qualifier("bank") PaymentGateway dependency); the bank instance is selected even while the card definition remains primary.

Bean IDs are cardGateway/bankGateway; semantic qualifier labels are card/bank. Reflection checks the preserved parameter name dependency, which matches neither bean ID. Separate fresh contexts avoid conflating the examples. Tests assert startup state, candidate definitions, selected implementation and exact managed reference. These are single-valued constructor-dependency cases, not a universal name-only/type-only resolution algorithm or full business-behavior test. No real payment or standalone application/main execution is claimed.

Raw commands/stdout/stderr/XML, seven tested-source hashes and dependency records remain in source/evidence/java-*. Four official Spring pages and eight claim excerpts are retained. Exact6.2.11 Primary/Qualifier APIs are version-pinned. Attempted versioned6.2 reference URLs returned404; the recorded official unversioned current references returned200 and are explicitly not represented as pinned6.2 pages.

## Local voice and alignment

Literal final synthesis inputs live in source/script-input.json. Use the retained voice/setup.sh and its environment's Python:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/align.py
```

Observed local ASR word windows and sample-derived utterance edges supply synchronization, not evenly divided estimates. Raw transcript/error score/times remain distinct from display timing. Male style is80%am_puck/20%am_fenrir at normal1.02, with coherent scene utterances, brief joins and a completed-recap reading hold before Thanks. A whole second scene was regenerated to add the parameter-name explanation without slowing speech to fill time.

Actual clean narration is36.963208333s,48kHz monoPCM24,82words and18cues. Its SHA256 is974f35f836809d85eae9b47b51481596304fab3f68bdf67b0ff61a35a84dc86f. Unprompted small.en recognized82/82normalized words with0edits and no display mappings. The whole hook is0–1.884792s. The completed-recap hold is33.622458–35.622458s before Thanks. These recognition/timing facts do not establish pronunciation, smoothness or perceived young/middle-adult male age.

Models, virtual environments, caches, bytecode and symlinks are excluded from repository delivery. Setup scripts, locks, model/style/ASR hashes, phonemes, source segments and licenses preserve reproduction. Actual voice naturalness requires listening acceptance; no such review is claimed.

## Graphics and original audio

The render/audio environment uses Python3.12.14, Pillow13.0.0, NumPy2.3.5 and SciPy1.17.0. Install compatible pinned requirements from source/audio/requirements.txt plus Pillow13.0.0. Production requires FFmpeg/FFprobe with libx264 and native AAC encoding.

From the lesson directory:

```sh
python source/audio/mix.py
python source/animation/render.py
python source/animation/render.py --render-silent
```

The first command writes mix.wav from unchanged narration plus original deterministic NumPy music/effects, with two-pass loudness normalization. It also writes actual signal/loudness/provenance evidence under source/evidence/audio-*. The measured final mix WAV is48kHz stereoPCM16,36.966666667s,−14.07LUFS integrated and−1.30dBTP. Those WAV metrics must not be relabeled as measurements of encoded AAC; inspect the final encoded-audio evidence separately.

The default render command creates the cover, style records, source scene/crop previews and a measured layout preflight. --render-silent streams native1080×1920 RGB frames to FFmpeg at60FPS, without large intermediate image sequences. The target is2218frames/36.966667s, H.264/libx264 fast/CRF19/yuv420p, Rec.709 SDR and fast-start MP4. These are reproduction settings; final FFprobe results and actual command evidence determine export verification.

Source frame0 equals the separate cover composition before lossy compression. Every headline word is visible: Two Beans. / One Dependency. / Which Wins?, with only Which Wins? highlighted blue. A separate exact-hook caption occupies the reserved caption band. The headline remains stable0–1s while the technical background moves, then transitions1–2s into the interface/candidate explanation. Inter is retained unmodified under source/animation/assets with its OFL/provenance; DejaVu's code-font permission notice is retained there too.

The renderer uses Inter900 headline sizes104/100/104px and Inter700/52px captions. Captions measure actual glyph bounds with Pillow textbbox, then alpha-composite white text on82%black rounded panels, padding26/14, radius12, dynamic width≤840, center540/1380 and at most two lines. Critical bounds stay withinX90..990/Y250..1520; the dedicated caption band is kept separate from diagrams/code. Layout checks fail on violations.

Mux the generated streams with the retained input-hash guards:

```sh
python source/mux.py
```

source/mux.py verifies the exact frozen WAV, records its actual FFmpeg command/stdout/stderr and output hash, and checks that all mux inputs remain unchanged. It copies the H.264 stream and encodes stereo48kHzAAC at192kbps, with the frame-aligned duration and fast-start flag.

The actual final AAC required an additional0.3dB of headroom after an initial encoded true peak of−0.97dBTP. source/mux.py retains that correction; final encoded measurements are−14.41LUFS/−1.37dBTP. Original narration and mix.wav remain unchanged.

Additional local headless play/seek/download QA uses Chromium156.0.8078.79,Playwright1.62.1 and Node24.22.1. With the local packages available, run `python source/mobile-preview/build.py qa/mobile-player` then `node source/qa/browser-player.mjs`. source/qa/package.json pins the optional Playwright dependency; licenses and actual results are retained. This test uses an ephemeral localhost-only server and closes it afterward. It does not deploy a player, listen to speech or establish physical-phone approval.

For the complete technical rebuild from the lesson directory:

```sh
bash source/rebuild.sh
```

That script reruns the Java tests, regenerates the original audio mix, renders the native frames, muxes the MP4 and runs source/qa/verify.py. Frozen narration and timestamps are retained unless explicit voice regeneration is intended. Check source/evidence for actual final commands/results; a script's presence is not proof of an executed check.

Inspect decoded opening, transitions, captions, recap and ending and complete the truthful verification report before delivery. After reports and source are frozen, generate the two platform packages and byte-verified archives/manifests:

```sh
python source/deliver.py --packages
python source/deliver.py --finalize
```

An optional local phone player can be prepared from the final media with `python source/mobile-preview/build.py qa/mobile-player`. This copies the unchanged video/cover/SRT and does not deploy it. It must remain unpublished until separate publication approval. No command above uploads, pushes, schedules or publishes to YouTube/Facebook. Never invent auditory or phone-playback approval.

## Phone publishing text and manual controls

The exact five fields in source/publishing-fields.json are also plain UTF-8 files under source/publishing/: youtube-title.txt, youtube-description.txt, youtube-tags.txt, youtube-pinned-comment.txt and facebook-caption.txt. They match youtube-metadata.md/facebook-metadata.md and disclose AI narration. The required final chat handoff must paste all five fields directly, in addition to file links.

Before publication, confirm actual voice listening acceptance, final video QA, native AI disclosure/account controls, manual thumbnail/cover selection and owner approval. Select the recognizable opening frame where supported, inspect actual feed/profile crops and review platform-policy-review.md plus current app notices. No automatic thumbnail selection, eligibility or monetization approval is guaranteed.
