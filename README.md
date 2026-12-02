# iSLDevs Spring Framework lessons

Generated educational videos, reproducible Java examples, animation sources and platform upload packages for iSLDevs.

## Multiple implementations — voice review pending

Approved topic **Multiple implementations**, publication **2026-11-28**, proposed **19:00 Asia/Phnom_Penh**. Three actual Spring6.2.11 context tests passed: ambiguous candidates fail, Primary selects CardPaymentGateway, and an explicit bank qualifier selects BankPaymentGateway even though card remains primary. Parameter-name fallback is deliberately excluded.

**Production INCOMPLETE pending actual listening acceptance.** The real36.963208s local male Kokoro candidate is ready for review; no final MP4, cover or platform upload packages have been produced. Animation/export are held until voice-quality review is cleared. No social upload or live-player deployment occurred.

- [Phone-playable narration preview](output/week-02/day-06/narration-preview.m4a) · [Clean WAV](output/week-02/day-06/narration.wav)
- [Narration script](output/week-02/day-06/narration-script.md) · [Aligned SRT](output/week-02/day-06/subtitles.srt)
- [Actual report](output/week-02/day-06/verification-report.md) · [Java project](output/week-02/day-06/source/java/README.md)
- [Draft YouTube text](output/week-02/day-06/youtube-metadata.md) · [Draft Facebook text](output/week-02/day-06/facebook-metadata.md)
- [Review evidence/source bundle](output/week-02/day-06-review.zip) · [File checksums](output/week-02/day-06/checksums.sha256)

## Field vs constructor injection — v2 preflight

**INCOMPLETE: stopped at Stage0 under the new gate rules.** Cached licensed voice/model/font checks and tool inventory are recorded, but naturalness cannot receive a supported auditory review. Java21 runtime exists without javac; Maven/Gradle are absent and were not installed after the essential review gate failed. No new Boot tests, narration, Hidden Dependency cover or v2 export are claimed.

- [Actual v2 report](output/field-vs-constructor-injection/verification-report.md) · [Stage status](output/field-vs-constructor-injection/production-status.json)
- [Preflight inventory](output/field-vs-constructor-injection/source/preflight/inventory.json) · [Voice capability](output/field-vs-constructor-injection/source/preflight/voice-capability.json)
- [Preflight evidence ZIP](output/field-vs-constructor-injection-preflight.zip) · [Checksums](output/field-vs-constructor-injection/checksums.sha256)

The earlier candidate below is preserved separately and does not meet the new v2 specification.

## Field vs constructor

Approved exact topic **Field vs constructor**, publication **2026-11-27**, proposed **19:00 Asia/Phnom_Penh**. Actual narrated candidate **36.416667s**, native1080×1920,60FPS,H.264/AAC48kHz,Rec.709SDR,2185frames. Four actual JUnit tests pass: two in the Spring-capable runtime verify both managed implementations and the direct-new field control; two isolated tests run with no Spring JARs and verify the recording fake and explicit null guard. Constructor arguments expose dependencies; Objects.requireNonNull supplies this example's null rejection.

- [MP4](output/week-02/day-05/video.mp4) · [Complete ZIP](output/week-02/day-05-production.zip)
- [Cover](output/week-02/day-05/cover.png) · [Actual first frame](output/week-02/day-05/first-frame.png) · [SRT](output/week-02/day-05/subtitles.srt)
- [Narration](output/week-02/day-05/narration.wav) · [Script](output/week-02/day-05/narration-script.md) · [Storyboard](output/week-02/day-05/storyboard.md)
- [YouTube metadata](output/week-02/day-05/youtube-metadata.md) · [Facebook metadata](output/week-02/day-05/facebook-metadata.md)
- [YouTube package](output/week-02/day-05-youtube-shorts-upload.zip) · [Facebook package](output/week-02/day-05-facebook-reels-upload.zip)
- [Rights](output/week-02/day-05/asset-rights.md) · [Originality](output/week-02/day-05/originality-review.md) · [Policy review](output/week-02/day-05/platform-policy-review.md)
- [QA report](output/week-02/day-05/verification-report.md) · [SHA256](output/week-02/day-05/checksums.sha256) · [Sources](output/week-02/day-05/source/README.md)

Full decode and encoded/style checks passed. The exact initial source composition equals cover.png; actual encoded frame0/source SSIM0.998956. The complete recap holds two seconds before Thanks. **Strict production remains incomplete for perceptual listening acceptance.** Browser/physical-phone playback is untested; the player is prepared locally and unpublished pending manual approval. No social upload, scheduling or live-player deployment occurred.

## Circular dependencies

Approved topic **Circular dependencies**, publication **2026-11-26**, proposed **19:00 Asia/Phnom_Penh**. Actual narrated candidate **37.700000s**,native1080×1920,60FPS,H.264/AAC48kHz,Rec.709SDR,2262frames. Two real Spring6.2.11/JUnit tests pass: mutual constructor dependencies fail with nested BeanCurrentlyInCreationException even when circular references are enabled; independent A/B plus Orchestrator start and return A then B with exact managed references. Other circular references differ. **Production remains incomplete for actual listening acceptance**; no browser/phone playback approval. No social publication or new live-player deployment.

- [MP4](output/week-02/day-04/video.mp4) · [Complete ZIP](output/week-02/day-04-production.zip)
- [Cover](output/week-02/day-04/cover.png) · [Actual first frame](output/week-02/day-04/first-frame.png) · [SRT](output/week-02/day-04/subtitles.srt)
- [Narration](output/week-02/day-04/narration.wav) · [Script](output/week-02/day-04/narration-script.md) · [Storyboard](output/week-02/day-04/storyboard.md)
- [YouTube metadata](output/week-02/day-04/youtube-metadata.md) · [Facebook metadata](output/week-02/day-04/facebook-metadata.md)
- [YouTube package](output/week-02/day-04-youtube-shorts-upload.zip) · [Facebook package](output/week-02/day-04-facebook-reels-upload.zip)
- [QA](output/week-02/day-04/verification-report.md) · [SHA256](output/week-02/day-04/checksums.sha256) · [Sources](output/week-02/day-04/source/README.md)

## Optional dependencies

Approved topic **Optional dependencies**, publication **2026-11-25**, proposed **19:00 Asia/Phnom_Penh**. Actual **36.183333s**,1080×1920,60FPS,H.264/AAC48kHz,Rec.709SDR. Four real Spring6.2.11/JUnit tests pass: required absent fails; Optional absent starts empty; Optional present starts with the same managed reference; ambiguity still fails. Full decode/black/cover/source/frame timestamp checks passed. Complete recap holds two seconds before Thanks. **Production remains incomplete for auditory voice acceptance**; no listening/browser/physical-phone approval is claimed. No social publication or new live-player deployment.

- [MP4](output/week-02/day-03/video.mp4) · [Complete ZIP](output/week-02/day-03-production.zip)
- [Cover](output/week-02/day-03/cover.png) · [SRT](output/week-02/day-03/subtitles.srt) · [Narration](output/week-02/day-03/narration.wav)
- [Script](output/week-02/day-03/narration-script.md) · [Storyboard](output/week-02/day-03/storyboard.md)
- [YouTube metadata](output/week-02/day-03/youtube-metadata.md) · [Facebook metadata](output/week-02/day-03/facebook-metadata.md)
- [YouTube package](output/week-02/day-03-youtube-shorts-upload.zip) · [Facebook package](output/week-02/day-03-facebook-reels-upload.zip)
- [QA](output/week-02/day-03/verification-report.md) · [SHA256](output/week-02/day-03/checksums.sha256) · [Sources](output/week-02/day-03/source/README.md)

## Dependency resolution

Approved topic **Dependency resolution**, publication **2026-11-24**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Actual narrated candidate **37.033333 seconds**, native **1080×1920**, **60 FPS**, **H.264/AAC 48 kHz**, **Rec.709 SDR**,2222frames. No approved curriculum date or sequence was changed.

The Inter Black900/104px cover reads How Spring / Finds Your / Dependencies with only Dependencies highlighted in rounded#0866FFblue. Source frame0 equals cover.png; the full headline stays stable0–1s with immediate speech and type-request motion. The constructor card moves into the explanation1–2s. Actual encoded frame0/source SSIM0.998942; no lossy pixel-identity claim. Eighteen measured52pxInterBold captions use white text and rounded82%black panels.

- [Rendered MP4](output/week-02/day-02/video.mp4) · [Complete ZIP](output/week-02/day-02-production.zip)
- [Cover](output/week-02/day-02/cover.png) · [Actual first frame](output/week-02/day-02/first-frame.png) · [Opening/crop QA](output/week-02/day-02/qa/)
- [Thumbnail settings](output/week-02/day-02/thumbnail-style.json) · [Caption settings](output/week-02/day-02/subtitle-style.json) · [SRT](output/week-02/day-02/subtitles.srt)
- [Narration](output/week-02/day-02/narration.wav) · [Script](output/week-02/day-02/narration-script.md) · [Storyboard](output/week-02/day-02/storyboard.md)
- [YouTube metadata](output/week-02/day-02/youtube-metadata.md) · [Facebook metadata](output/week-02/day-02/facebook-metadata.md)
- [YouTube package](output/week-02/day-02-youtube-shorts-upload.zip) · [Facebook package](output/week-02/day-02-facebook-reels-upload.zip)
- [Rights](output/week-02/day-02/asset-rights.md) · [Originality](output/week-02/day-02/originality-review.md) · [Policy/manual review](output/week-02/day-02/platform-policy-review.md)
- [Verification](output/week-02/day-02/verification-report.md) · [Checksums](output/week-02/day-02/checksums.sha256) · [Sources](output/week-02/day-02/source/README.md)
- [Prepared unpublished player files](output/week-02/day-02/qa/mobile-player/dist/)

**3/3 real Spring/JUnit tests passed**: two compatible registered gateway types filter to one eligible constructor candidate; an unrelated same-named logger is excluded; missing and disabled-only candidate contexts fail as asserted. Two expected refresh warnings are retained. Exact Spring6.2.11 sources confirm this simplified example without claiming a universal type-first/name-only algorithm. Master and both packages passed technical probe/decode/hash checks. The complete flow holds two seconds before Thanks. **Production remains incomplete for perceptual voice acceptance**; no listening, browser or physical-phone approval is claimed. The mobile player is prepared locally, unpublished pending manual approval. No social upload, scheduling or cover selection occurred.

## Constructor injection

Approved topic **Constructor injection**, publication **2026-11-23**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). The actual narrated candidate is **36.266667 seconds**, native **1080×1920**, **60 FPS**, **H.264/AAC 48 kHz**, **Rec.709 SDR**,2176frames.

The new cover uses Inter Black900 at104/96/104px with white multiline text and a rounded#0866FFkeyword highlight. Source frame0 exactly matches cover.png. The headline stays stable0–1s while the dependency reference moves;1–2s carries the constructor code into the explanation. Actual encoded first-frame/source SSIM is0.998835, with no lossy pixel-identity claim. Captions use measured52pxInterBold700, white on82%black rounded panels with26/14pxpadding and variable text width.

- [Rendered MP4](output/week-02/day-01/video.mp4) · [Complete ZIP](output/week-02/day-01-production.zip)
- [Cover](output/week-02/day-01/cover.png) · [Actual first frame](output/week-02/day-01/first-frame.png) · [Opening/crop QA](output/week-02/day-01/qa/)
- [Thumbnail settings](output/week-02/day-01/thumbnail-style.json) · [Caption settings](output/week-02/day-01/subtitle-style.json) · [SRT](output/week-02/day-01/subtitles.srt)
- [Narration](output/week-02/day-01/narration.wav) · [Script](output/week-02/day-01/narration-script.md) · [Storyboard](output/week-02/day-01/storyboard.md)
- [YouTube metadata](output/week-02/day-01/youtube-metadata.md) · [Facebook metadata](output/week-02/day-01/facebook-metadata.md)
- [YouTube package](output/week-02/day-01-youtube-shorts-upload.zip) · [Facebook package](output/week-02/day-01-facebook-reels-upload.zip)
- [Rights](output/week-02/day-01/asset-rights.md) · [Originality](output/week-02/day-01/originality-review.md) · [Policy/manual review](output/week-02/day-01/platform-policy-review.md)
- [Verification](output/week-02/day-01/verification-report.md) · [Checksums](output/week-02/day-01/checksums.sha256) · [Sources](output/week-02/day-01/source/README.md)
- [Prepared unpublished player files](output/week-02/day-01/qa/mobile-player/dist/)

**2/2 real JUnit tests passed**, confirming implicit single-constructor injection, one gateway candidate, injected identity, demo execution and caller-provided arguments for new objects. All encoded/style/package checks passed. **Production remains incomplete for auditory voice acceptance.** No listening, browser or physical-phone approval is claimed. The new player is prepared locally; manual approval is required before deployment. No social upload, scheduling, thumbnail selection or publication occurred. Repository delivery retains its separate standing authorization.

## Context smoke test

[Preview, play and download on your phone](https://isldevs-context-smoke-test-player.sivlayyi-bs.chatgpt.site). This owner-private player may require the owner's ChatGPT sign-in. Deployment succeeded; browser/physical-phone playback was not tested here.

Approved topic **Context smoke test**, publication **2026-11-22**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Actual **37.000000 seconds**, native **1080×1920**, **60 FPS**, **H.264/AAC 48 kHz**, **Rec.709 SDR**,2220frames. Seven scenes show Spring's JUnit configuration loading, managed Repo/OrderService creation and constructor wiring, required lookup, exact-reference assertion and actual test result. The complete diagram holds two seconds before Thanks; order behavior remains outside this smoke test's coverage.

- [MP4](output/week-01/day-07/video.mp4) · [Complete ZIP](output/week-01/day-07-production.zip)
- [Cover](output/week-01/day-07/cover.png) · [SRT](output/week-01/day-07/subtitles.srt) · [Narration](output/week-01/day-07/narration.wav)
- [Narration script](output/week-01/day-07/narration-script.md) · [Timed storyboard](output/week-01/day-07/storyboard.md)
- [YouTube metadata, hashtags and tags](output/week-01/day-07/youtube-metadata.md) · [Facebook metadata and hashtags](output/week-01/day-07/facebook-metadata.md)
- [YouTube upload package](output/week-01/day-07-youtube-shorts-upload.zip) · [Facebook upload package](output/week-01/day-07-facebook-reels-upload.zip)
- [Asset rights](output/week-01/day-07/asset-rights.md) · [Originality review](output/week-01/day-07/originality-review.md)
- [QA report](output/week-01/day-07/verification-report.md) · [SHA-256](output/week-01/day-07/checksums.sha256) · [Reproducible sources](output/week-01/day-07/source/README.md)

**1/1 actual JUnit/Spring TestContext smoke test passed** using `@SpringJUnitConfig` and `assertSame`; no standalone app execution or business-behavior coverage is claimed. Master and both platform copies passed technical checks. **Strict approval remains incomplete for auditory narration acceptance.** Raw ASR differences and caption-only mapping provenance remain explicit. No YouTube/Facebook upload, scheduling or publication occurred.

## Multiple contexts

[Play the video, then download on your phone](https://isldevs-multiple-contexts-player.sivlayyi-bs.chatgpt.site). Owner-private player; sign in with the owner's ChatGPT account if prompted. Player deployment succeeded; browser/physical-phone playback was not tested here.

Approved topic **Multiple contexts**, publication **2026-11-21**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Actual **38.116667 seconds**, **1080×1920**, **60 FPS**, **H.264/AAC**, **48 kHz**, **Rec.709 SDR**, 2287 frames. Seven scenes show separate A/B registries, a fresh parent-child link before child refresh, local-first named lookup and parent fallback, followed by no reverse visibility. The shared instance stays in the parent; the complete recap holds for two seconds before Thanks.

- [MP4](output/week-01/day-06/video.mp4) · [Complete ZIP](output/week-01/day-06-production.zip)
- [Cover](output/week-01/day-06/cover.png) · [SRT](output/week-01/day-06/subtitles.srt) · [Narration](output/week-01/day-06/narration.wav)
- [Narration script](output/week-01/day-06/narration-script.md) · [Timed storyboard](output/week-01/day-06/storyboard.md)
- [YouTube metadata, hashtags and tags](output/week-01/day-06/youtube-metadata.md) · [Facebook metadata and hashtags](output/week-01/day-06/facebook-metadata.md)
- [YouTube upload package](output/week-01/day-06-youtube-shorts-upload.zip) · [Facebook upload package](output/week-01/day-06-facebook-reels-upload.zip)
- [Asset rights](output/week-01/day-06/asset-rights.md) · [Originality review](output/week-01/day-06/originality-review.md)
- [QA report](output/week-01/day-06/verification-report.md) · [SHA-256](output/week-01/day-06/checksums.sha256) · [Reproducible sources](output/week-01/day-06/source/README.md)

Four actual Spring6.2.11 JUnit tests passed. Master and both platform copies passed probe/decode/hash checks. Final raw ASR has2substitutions/91words, explicitly documented rather than reported as zero-error. **Overall strict approval remains incomplete because auditory voice acceptance is unavailable.** No social upload, scheduling or publication occurred.

## Bean naming

Phone preview: [Play the video, then download the MP4](https://isldevs-bean-naming-player.sivlayyi-bs.chatgpt.site). This owner-private player requires the owner's ChatGPT account. [Player source and rebuild instructions](tools/mobile-video-preview/README.md).

Approved topic **Bean naming**, publication date **2026-11-20**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Rendered **39.30 seconds**, native **1080×1920**, **60 FPS**, **H.264/AAC**, **48 kHz**, **Rec.709 SDR**. The immediate animated/spoken hook compares two named Client instances with their shared type. Named lookup, a required-type check, single-candidate type success and two-candidate ambiguity remain distinct. The complete recap holds for two seconds before Thanks; the cover is separate.

- [MP4](output/week-01/day-05/video.mp4) · [Complete ZIP](output/week-01/day-05-production.zip)
- [Cover](output/week-01/day-05/cover.png) · [Subtitles](output/week-01/day-05/subtitles.srt) · [Narration audio](output/week-01/day-05/narration.wav)
- [Narration script](output/week-01/day-05/narration-script.md) · [Timed storyboard](output/week-01/day-05/storyboard.md) · [Recap](output/week-01/day-05/recap.png)
- [YouTube metadata, hashtags and tags](output/week-01/day-05/youtube-metadata.md) · [Facebook metadata and hashtags](output/week-01/day-05/facebook-metadata.md)
- [YouTube upload package](output/week-01/day-05-youtube-shorts-upload.zip) · [Facebook upload package](output/week-01/day-05-facebook-reels-upload.zip)
- [Asset rights](output/week-01/day-05/asset-rights.md) · [Originality review](output/week-01/day-05/originality-review.md)
- [QA report](output/week-01/day-05/verification-report.md) · [SHA-256](output/week-01/day-05/checksums.sha256) · [Actual Java and tests](output/week-01/day-05/source/java/README.md)

Four actual Spring6.2.11 JUnit tests passed, including a separate qualifier-injection case. Master and both platform copies passed technical validation. **Overall strict approval remains incomplete because auditory voice acceptance is unavailable in this runtime.** Licensed local male Kokoro narration, raw ASR and review limitations are delivered. Nothing was uploaded, scheduled or published to either social platform.

## Bean registration

Approved topic **Bean registration**, publication date **2026-11-18**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Rendered **39.23 seconds**, native **1080×1920**, **60 FPS**, **H.264/AAC**, **48 kHz**, **Rec.709 SDR**. The corrected version uses normal1.02 narration, brief scene joins and earlier visual results after the user rejected the old slow0.80 delivery. An immediate spoken/animated missing-bean hook leads through registered @Bean factory configuration, configured @Component scanning and an excluded package. The complete two-path recap holds for two seconds before Thanks; the cover is a separate PNG.

- [Finished MP4](output/week-01/day-03/video.mp4) · [Complete ZIP](output/week-01/day-03-production.zip)
- [Cover](output/week-01/day-03/cover.png) · [Subtitles](output/week-01/day-03/subtitles.srt) · [Narration audio](output/week-01/day-03/narration.wav)
- [Narration script](output/week-01/day-03/narration-script.md) · [Timed storyboard](output/week-01/day-03/storyboard.md) · [Recap](output/week-01/day-03/recap.png)
- [YouTube metadata, hashtags and tags](output/week-01/day-03/youtube-metadata.md) · [Facebook metadata and hashtags](output/week-01/day-03/facebook-metadata.md)
- [YouTube upload package](output/week-01/day-03-youtube-shorts-upload.zip) · [Facebook upload package](output/week-01/day-03-facebook-reels-upload.zip)
- [Asset rights](output/week-01/day-03/asset-rights.md) · [Originality review](output/week-01/day-03/originality-review.md)
- [QA report](output/week-01/day-03/verification-report.md) · [SHA-256](output/week-01/day-03/checksums.sha256) · [Actual Java and tests](output/week-01/day-03/source/java/README.md)

The unchanged Java sources match the retained actual3/3Spring6.2.11-tested version. The corrected master and both platform copies passed fresh probe/decode/hash checks. **Overall strict completion remains incomplete because auditory voice acceptance is unavailable in this runtime.** Licensed local male Kokoro narration and objective QA are delivered; no listening approval is claimed. Nothing was uploaded, scheduled or published to either social platform.

## ApplicationContext

Approved curriculum topic **ApplicationContext**, publication date **2026-11-17**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Rendered **35.82 seconds**, native **1080×1920**, **60 FPS**, **H.264/AAC**, **48 kHz**, **Rec.709 SDR**. The video begins with an immediate spoken and animated definition-versus-object hook; its cover is a separate PNG. It follows register → refresh → bean definitions and singleton creation → getBean → event → close, then holds the complete recap for two seconds before Thanks.

- [Finished MP4](output/week-01/day-02/video.mp4) · [Complete ZIP](output/week-01/day-02-production.zip)
- [Cover](output/week-01/day-02/cover.png) · [Subtitles](output/week-01/day-02/subtitles.srt) · [Narration audio](output/week-01/day-02/narration.wav)
- [Narration script](output/week-01/day-02/narration-script.md) · [Timed storyboard](output/week-01/day-02/storyboard.md) · [Recap](output/week-01/day-02/recap.png)
- [YouTube metadata, hashtags and tags](output/week-01/day-02/youtube-metadata.md) · [Facebook metadata and hashtags](output/week-01/day-02/facebook-metadata.md)
- [YouTube upload package](output/week-01/day-02-youtube-shorts-upload.zip) · [Facebook upload package](output/week-01/day-02-facebook-reels-upload.zip)
- [Asset rights](output/week-01/day-02/asset-rights.md) · [Originality review](output/week-01/day-02/originality-review.md)
- [QA report](output/week-01/day-02/verification-report.md) · [SHA-256](output/week-01/day-02/checksums.sha256) · [Actual Java and tests](output/week-01/day-02/source/java/README.md)

Actual Spring 6.2.11 compilation, standalone execution and both JUnit tests passed, including a separate lazy-definition test. Master and both platform copies passed technical checks. **Overall strict completion remains incomplete because auditory voice acceptance is unavailable in this runtime.** Local licensed male Kokoro narration and objective evidence are delivered; no listening review is claimed. Nothing was uploaded, scheduled or published to either platform.

## Earlier constructor-injection revision

The superseded constructor-injection media/source remain in [Git history at d05b1a3](https://github.com/isldevs/spring-framework-lessons/tree/d05b1a388b573666af199cbd9985b94ab7feb604/output/week-01/day-03). The approved current topic for that slot is Bean registration, assigned to2026-11-18 with proposed19:00Asia/Phnom_Penh publication time.

## Earlier dependency-injection revision

The superseded Day 2 dependency-injection media/source remain available in [Git history at d3040a5](https://github.com/isldevs/spring-framework-lessons/tree/d3040a5d98ec5566a47c8337087d16cea9a30d73/output/week-01/day-02). The approved current topic for that slot is ApplicationContext, assigned to the original November 17 publication date.

## What Is Spring IoC?

The rendered video is **43.42 seconds**, native **1080×1920**, **60 FPS**, **H.264/AAC**, **48 kHz**, **Rec.709 SDR**. The exact cover is embedded in the same MP4 from **00:00–00:01**, starting on the first frame without a fade, so it can be selected as a thumbnail. The revised ending shows the missing Config step: the application starts Spring with `Config.class`, Spring calls its `@Bean` factory methods to create Repo and wire Service, then the application requests the ready service. The completed diagram is held for two seconds before a brief “Thanks for watching” card.

- [Finished MP4](output/week-01/day-01/video.mp4) · [Complete production ZIP](output/week-01/day-01-production.zip)
- [Cover](output/week-01/day-01/cover.png) · [Closing recap](output/week-01/day-01/recap.png) · [Thanks card](output/week-01/day-01/thanks.png) · [Subtitles](output/week-01/day-01/subtitles.srt) · [Narration audio](output/week-01/day-01/narration.wav)
- [Narration script](output/week-01/day-01/narration-script.md) · [Timed storyboard](output/week-01/day-01/storyboard.md)
- [YouTube metadata and tags](output/week-01/day-01/youtube-metadata.md) · [Facebook metadata](output/week-01/day-01/facebook-metadata.md)
- [YouTube Shorts upload ZIP](output/week-01/youtube-shorts-upload.zip) · [Facebook Reels upload ZIP](output/week-01/facebook-reels-upload.zip)
- [Asset rights](output/week-01/day-01/asset-rights.md) · [Originality review](output/week-01/day-01/originality-review.md)
- [Verification report](output/week-01/day-01/verification-report.md) · [SHA-256 checksums](output/week-01/day-01/checksums.sha256)
- [Reproduction instructions and source](output/week-01/day-01/source/README.md) · [How Config works: actual Java trace](output/week-01/day-01/source/java/config-flow-notes.md)

Technical checks passed for the final master and both platform copies, including full decoding, stream properties, captions, cover and SHA-256 checks. **Perceptual voice acceptance remains incomplete:** this runtime could not perform a listening review of perceived age and human naturalness. The revised local Kokoro narration targets a younger-to-middle adult male explanatory style. See the verification report for the exact review scope and evidence. No platform publication has been performed.

## Continuing production

After each lesson is generated or regenerated, verify the actual outputs, retain the reproducible source and evidence, then commit and push the update here. [AGENTS.md](AGENTS.md) records this standing workflow. Future lessons should show a concrete cause-and-effect recap, including the configuration/startup step where relevant, hold the completed overview for at least two seconds, then show a brief “Thanks for watching” card. The user permits up to 45 seconds when the explanation needs it. Platform publication remains a separate user-authorized action.

## Saved production preferences

[Production memory](MEMORY.md) consolidates the agreed video style, male voice target, embedded opening cover, explicit technical recap, two-second reading hold, Thanks ending, verification requirements, full download handoff, phone-copyable publishing text and GitHub push workflow. [AGENTS.md](AGENTS.md) requires reading it before future generations and revisions. New explicit user instructions take precedence.
