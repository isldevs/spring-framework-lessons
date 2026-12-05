# Lesson generation workflow

Before every new video or revision, read [MEMORY.md](MEMORY.md) for the consolidated production decisions and apply them alongside this file. New explicit user instructions override saved defaults.

The user has authorized this repository as the destination for generated iSLDevs Spring lessons: https://github.com/isldevs/spring-framework-lessons.git.

- After every new lesson generation or regeneration, finish the actual deliverables, run the applicable verification, then commit and push the results to this repository on the current branch. This standing instruction does not require another routine push confirmation.
- Inspect the repository state first. Preserve unrelated work and existing lessons. Use a normal push; do not force-push or rewrite history. If the remote changed, integrate its changes before pushing. Report the resulting commit link.
- Store lesson deliverables and reproducible sources under `output/week-XX/day-XX/`. Keep associated platform upload ZIPs and the complete production ZIP alongside the lesson directory in `output/week-XX/`.
- Use a short progressive mechanism recap in the closing sequence. Reveal its parts with the narration, then hold the completed overview for at least two seconds so the audience can read it. Keep technically important boundaries and qualifications visible.
- Make recap flows concrete: show who starts the action, which configuration or input is read, which framework methods run, and which result returns. For Spring IoC, explicitly connect application startup with `Config.class`, invocation of its `@Bean` factory methods, dependency wiring, and later bean lookup; a generic definitions box alone was unclear to the user.
- Follow the completed recap reading hold with a brief “Thanks for watching” end card. Keep the recap hold before that card, rather than treating the final two seconds of the file as the diagram hold.
- The user permits videos up to 45 seconds when the explanation needs more time. Prioritize clear pacing and readable diagrams over forcing a lesson into 35–40 seconds; aim comfortably below the ceiling for encoding headroom. Do not remove useful recap reading time merely to meet a shorter target.
- Preserve the exact approved curriculum topic and publication date. Approved Week 01 slots include ApplicationContext on 2026-11-17, Bean registration on 2026-11-18, Missing bean on 2026-11-19, Bean naming on 2026-11-20, Multiple contexts on 2026-11-21 and Context smoke test on 2026-11-22, all proposed 19:00 Asia/Phnom_Penh. Keep week/day/episode numbering out of public media. Do not substitute another Spring topic for an approved slot.
- Follow the newest opening instruction. Week02's current briefs require the complete cover composition in source frame0, stable Inter headline through0–1s while technical background motion and the spoken hook start immediately, then a purposeful1–2s transition. It supersedes Week01's separate-cover/no-opening-composition rule. No silent title card, black fade, greeting or logo intro.
- Current thumbnail style: Inter ExtraBold/Black800–900,white#FFFFFF,blue#0866FFroundedkeywordhighlight,radius20,padding18horizontal/8vertical. Preserve all headline words fromframe0 and retain measured thumbnail-style.json plus actualfirst-frame.png and crop/opening QA.
- Current burned-caption style: InterBold700–800,48–56px(default52),white,RGBAblack82%,rounded12,padding26horizontal/14vertical,measuredactualglyphbounds/dynamicwidth≤840,center540/1380,1–2lines. The whole caption stays within90..990/250..1520. Keep3–7wordcoherentphrases aligned to finalspeech; no even-time estimates/karaoke. Save subtitle-style.json. Opening caption must be separate when cover headline differs from spoken hook.
- Approved Week02 topics remain Constructor injection on2026-11-23 and Dependency resolution on2026-11-24, proposed19:00Asia/Phnom_Penh. Preserve the Dependency Injection theme and sequence. The latest brief requires manual publication approval. Prepare any new phone-player page completely but leave it unpublished until approval; social upload/thumbnail selection remain manual. Standing repository file/source delivery authorization remains in force.
- Retain the finished MP4, separate branded cover, synchronized subtitles and narration, scripts, storyboard, platform metadata, rights/originality notes, QA evidence and SHA-256 manifests. Preserve the runnable Java example and animation/audio source.
- Exclude virtual environments, Python bytecode, model caches, downloaded binary speech models and large transient caches. Keep the model hashes, license evidence, dependency locks, download scripts and reproduction instructions needed to recreate those dependencies.
- Verify actual encoded files and packaged copies. Never fabricate Java output, test results or listening reviews. Keep any unmet quality requirement clearly documented; automated transcript or pitch checks do not establish human voice naturalness.
- The user rejected narration generated at0.80 as slow and delayed. Keep speech near normal conversational model pacing (about1.00–1.05); never slow it merely to fill the duration target. Add useful explanation when more runtime is needed, keep ordinary scene joins brief, and reveal visual results on the relevant spoken words rather than waiting for an utterance to finish.
- Push to GitHub only. Do not upload, schedule or publish videos to YouTube or Facebook unless the user explicitly authorizes that separate action.

## Required handoff after every video generation or update

This is the user's mandatory delivery format. A link-only or shortened handoff is insufficient.

1. Start with the actual video title, duration, resolution, FPS, video/audio codecs, audio sample rate, color space, and verification status. Report measured values and clearly identify any incomplete requirement. Never claim an unperformed check.
2. Provide direct clickable download links for every item below:
   - Finished MP4 and complete ZIP.
   - Cover and synchronized SRT subtitles.
   - Narration audio and narration script.
   - Timed storyboard.
   - YouTube metadata, hashtags, and tags.
   - Facebook metadata and hashtags.
   - Asset-rights record and originality review.
   - QA report and SHA-256 checksums.
   - YouTube Shorts and Facebook Reels upload packages.
3. In the same final response, paste all publishing text directly in chat, each field in its own copyable text block, because the user uploads from a phone:
   - YouTube title.
   - YouTube description with hashtags.
   - YouTube comma-separated tags.
   - YouTube pinned comment.
   - Facebook Reels caption with hashtags.
4. Do not substitute metadata download links for the inline copyable publishing text. Include both.
5. Push generated files and reproducible sources to https://github.com/isldevs/spring-framework-lessons.git, following the safe normal-push workflow above. Include the resulting GitHub commit link in the handoff.
6. Keep status truthful: completed rendering/packaging or automated checks do not establish perceptual listening acceptance. Disclose outstanding requirements without inventing results.

Approved additional Week02 slot: **Optional dependencies**, Wednesday **2026-11-25**, proposed19:00Asia/Phnom_Penh. Deliver under output/week-02/day-03. Demonstrate required-absent failure, Optional absent/present outcomes, ambiguity caveat and never optionalize critical security to hide failure. Preserve newest style/hand-off/manual-publication rules.

Approved additional Week02 slot: **Circular dependencies**, Thursday **2026-11-26**, proposed19:00Asia/Phnom_Penh,output/week-02/day-04. Reproduce constructor-cycle failure/nested cause and verify acyclic orchestration; distinguish other references and never imply @Lazy/allow-cycles is a universal production fix.

Approved additional Week02 slot: **Field vs constructor**, Friday **2026-11-27**, proposed19:00Asia/Phnom_Penh,output/week-02/day-05. Verify both implementations work when Spring-managed, plain new leaves the annotated field unset, and a separate constructor unit test runs without Spring classes. Constructor parameters make dependencies explicit; only the explicit Objects.requireNonNull guard rejects null in this example.


## Current v2 production rules (supersede older conflicting defaults)

The new iSLDevs v2 brief keeps the approved Field vs constructor injection topic and November27 proposed19:00Asia/Phnom_Penh schedule. Its run directory is output/field-vs-constructor-injection/. Work in gated stages and print a short checkpoint after each; never continue past a failed essential gate. Preflight checks a full JDK21 (not only a Java21 runtime), Maven/Gradle, production/voice/alignment/font dependencies, licenses and network/cache availability. Technical core must use the latest stable Spring Boot3.5.x patch actually available from Maven Central, pinned exact versions/JUnit5/Mockito, both managed implementations, actual direct-new field NPE, a genuine missing-constructor-argument compile failure and an isolated test without Spring. No design before technical gate passes.

The new headline is Field vs Constructor / Injection / Hidden Dependency, with only Hidden Dependency highlighted blue; avoid vague Which Is Better framing. Opening hook remains This service hides a required dependency, in its own caption region. Default30FPS with static-layer caching;60FPS only when rendering time is acceptable and justified. New audio target about−14LUFS/truepeak≤−1dBTP/music≥18dB beneath narration peaks. Record actual metrics, not intended settings. Natural Kokoro review remains essential: if unavailable or naturalness cannot be verified, stop and mark INCOMPLETE rather than rendering later stages. A zero initial waveform sample alone is not proof of audible leading silence; onset thresholds must be described accurately. No old candidate may be relabeled as passing the stricter v2 gates. Keep prior media intact and label any legacy links clearly. No automatic social or live-preview publication. Standing repository source/report delivery authorization remains in force.

Approved additional Week02 slot: **Multiple implementations**, Saturday **2026-11-28**, proposed19:00Asia/Phnom_Penh,output/week-02/day-06. Follow its latest full brief: compatible pinned Java/Spring examples, requested Two Beans./One Dependency./Which Wins? cover and60FPS preference. The earlier Field-vs-constructor v2-specific directory, headline and Boot toolchain do not replace these explicit lesson requirements. Verify ambiguity, Primary preference among eligible candidates and Qualifier narrowing in separate fresh contexts; Primary cannot override explicit qualifier constraints. Keep parameter names from accidentally selecting a bean. After the audio-only checkpoint, the user explicitly requested the complete MP4 again. Finish the reversible media, QA and delivery work instead of treating voice review as permission to render. Actual auditory acceptance remains UNVERIFIED until an actual review; ASR, elapsed time, generic Continue and rendering never establish it. If this essential quality requirement is unverified, clearly retain strict production INCOMPLETE while delivering the actual media and evidence. Repository delivery remains authorized; no social/live-player publication.

Approved additional Week02 slot: **Injection unit tests**, Sunday **2026-11-29**, proposed19:00Asia/Phnom_Penh,output/week-02/day-07. Preserve the requested Test Spring / Services Without / Starting Spring cover, only the last phrase blue, and exact spoken hook. Verify a constructor-supplied handwritten fake or mock in real isolated JUnit with no Spring runtime JARs, asserting calculation/result and relevant interactions. Keep any separate managed-context test distinct from the isolated proof. Isolated tests do not verify container wiring or proxy behavior; no performance benchmark is implied. Apply the full download/phone-copy/source-push handoff and truthful auditory-quality limitation without substituting an approval question for authorized reversible media production.

Approved Week03 Bean Lifecycle slot: **Bean initialization**, Monday **2026-11-30**, proposed19:00Asia/Phnom_Penh,output/week-03/day-01. Preserve How Spring / Brings Beans / To Life (only last phrase blue) and hook Creating a bean is only the beginning. Show the verified setter path: construct, populate repository, before-init processing, InitializingBean.afterPropertiesSet, after-init processing, normal use. Constructor DI occurs during construction; lazy beans need not initialize at refresh. The initialized field is the demo application's state, not a universal Spring internal flag. The observer returns the original target here; do not invent a proxy or imply every lifecycle/Aware/destruction step is shown. The current brief explicitly allows manual voice-quality approval to remain pending when actual listening is unavailable: finish authorized media/QA/delivery and report that pending approval without claiming auditory acceptance. Preserve 78_WEEK_OVERVIEW.md if present; if unavailable, record its absence, do not invent or alter a curriculum document, and follow the explicit locked topic/date. Standing full handoff, repository push and manual social publication rules apply.
