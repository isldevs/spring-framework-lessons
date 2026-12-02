# Verification checkpoint — Multiple implementations

**Production INCOMPLETE: actual narration listening acceptance is pending.** The minimal Spring project and clean Kokoro candidate are real. No final MP4, cover, first-frame PNG, animation, mixed soundtrack or platform upload packages have been produced. No final video duration/FPS/color/SSIM/loudness is claimed. Source narration and an AAC/M4A listening preview are available for review. No social upload, scheduling or live preview deployment occurred.

Approved topic Multiple implementations, publication **2026-11-28**, proposed **19:00 Asia/Phnom_Penh** (12:00UTC), unchanged despite later work. Directory output/week-02/day-06/. The latest lesson brief specifies compatible pinned Java/Spring examples; the earlier Field-vs-constructor v2-specific run remains separate and is not presented as this lesson's verification.

## Actual technical results

**3/3 JUnit context tests passed**,0failures/skips. Spring/spring-test6.2.11,JUnit5.12.2/platform1.12.2,ECJ3.40 targetingJava17,actualOpenJDK21.0.13runtime. Eleven dependency checksums/licenses retained. Compiler/JUnit commands and exits, XML reports and raw output are saved. Compilation stderr is empty; the negative ambiguity case emits an expected captured Spring refresh warning. Seven current Java/test source hashes match the actual run.

Configs.Ambiguous has two PaymentGateway implementations and a required single constructor dependency. With no applicable preference/qualifier/name match, refresh fails with UnsatisfiedDependencyException and nested NoUniqueBeanDefinitionException. Configs.Preferred prefers the exact managed CardPaymentGateway. A separate Configs.Narrowed narrows with @Qualifier("bank") and receives the exact managed BankPaymentGateway even though card remains @Primary. Both candidates remain registered; narrowing is not deletion. Reflection confirms parameter name dependency matches neither cardGateway nor bankGateway, avoiding accidental injection-point name fallback. The qualifier value bank is explicit metadata and differs from the bankGateway bean ID.

Actual proof lines:

```text
ambiguous candidates: 2
ambiguous startup: failed
ambiguous exception: UnsatisfiedDependencyException
ambiguous root: NoUniqueBeanDefinitionException
primary startup: started
primary selected: CardPaymentGateway
primary same reference: true
qualified startup: started
qualified selected: BankPaymentGateway
card remains primary: true
qualified same reference: true
injection parameter: dependency
bean ids: cardGateway, bankGateway
```

Four successful official documentation pages/eight exact claims are retained: two version-pinned6.2.11Primary/Qualifier APIs and two official current reference pages. Versioned reference URLs returned404; successful unversioned fallbacks are recorded and are not called version-pinned. @Primary is preference among eligible candidates for single-valued injection; @Qualifier narrows candidates. Primary does not override explicit qualifier constraints. No real payments, standalone application run or comprehensive business correctness is claimed.

## Actual voice candidate

LocalKokorov1.0,80%am_puck/20%am_fenrir,normal1.02,seven coherent utterances,.08sordinaryjoins,2srecap-reading hold before Thanks. One whole second scene was regenerated to add the useful parameter-name control explanation after an initial33.899667s draft; no slowdown or padding to reach runtime. SourceWAV is48kHzmonoPCM24,36.963208s. Exact sourceSHA256: `974f35f836809d85eae9b47b51481596304fab3f68bdf67b0ff61a35a84dc86f`.

Raw unprompted small.en recognition: 82reference/82observed words,0edits,normalizedWER0.0000%. Raw transcript/timestamps are preserved and tied to the current WAV. Source peak-1.514414dBFS,clipped samples0,above−60dB onset0.015000s. A threshold onset is not proof of leading digital silence. Model/style/ASR hashes, licenses, exact inference logs and segments are retained. ASR, G2P, pitch and signal checks cannot establish humanlike naturalness, terminology pronunciation or perceived age.

narration-preview.m4a is a clean AAC48kHz listening copy of this exact WAV, made with FFmpeg; its actual probe, command, hashes and full decode are retained in source/evidence/narration-preview.json. It is not the finished video or final soundtrack. No listening or phone/browser playback acceptance has been performed by the assistant. A user listening-review request for the exact phone preview was sent; no response has yet been received. Separate subtitles.srt now contains18coherent3–7word cues from actual observed ASR word windows and sample-derived utterance edges, with no caption text mappings or evenly divided estimates. The subtitles have not been burned into a video.

## Remaining quality gate and next work

Section5 of the user's brief requires natural Kokoro speech and says to report a blocker when naturalness cannot be verified. No supported auditory-perception tool is available to this assistant. An actual reviewer must listen to the concrete candidate and accept smoothness/pronunciation/pace, or identify segments needing regeneration. The candidate is provided for that review; acceptance is not inferred from ASR or elapsed time. Animation/export and remaining full-production checks are held pending this gate.

The requested cover headline Two Beans. / One Dependency. / Which Wins? (onlylastphraseblue), exactcoveropening, Inter captions, 5–7scenes, originalNumPybed/effects, H264/AACvertical export, mobile readability, first-frameSSIM, encodedaudio continuity, finalFFprobe and platformcopy/ZIP verification remain unperformed. A 35–40second narration does not by itself establish a finished video. Draft publishing text is preparatory and must not be treated as publication approval.

No paidAPI, substituteTTS or stock portrait/music was used. Actual Java dependency and Kokoro/model/style license evidence is retained; original narration and code/provenance records identify this work. All missing media requirements are explicit rather than represented by fabricated output.
