#!/usr/bin/env python3
"""Write the evidence-based report for this explicitly reviewed media revision."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
REVIEWED_SHA='f80f15fbce304891695d409d0b81134385dc428dc7eb9a96d4fdbb7a57212032'
q=json.loads((R/'qa/qa-summary.json').read_text());b=json.loads((R/'qa/browser-player-check.json').read_text())
j=json.loads((R/'source/evidence/java-verification-result.json').read_text());t=json.loads((R/'source/timing.json').read_text())
assert sha(R/'video.mp4')==q['video_sha256']==b['download']['sha256']==REVIEWED_SHA
for n,h in q['validated_file_sha256'].items():assert sha(R/n)==h,n
status={'topic':'Multiple implementations','approved_publication_date':'2026-11-28','proposed_publish_time':'19:00 Asia/Phnom_Penh','overall_status':'INCOMPLETE: auditory naturalness/terminology/perceived-age acceptance remains unverified','technical_verification':'PASS: 3 real Spring context tests; current tested sources match','media_export':'PASS: actual narrated MP4 and cover/captions/source delivered','objective_video_audio_qa':'PASS; actual encoded measurements in qa/qa-summary.json','browser_play_seek_download':'PASS: headless Chromium390x844; not physical phone or listening acceptance','perceptual_voice_acceptance':'UNVERIFIED: actual audio input capability unavailable; no user listening acceptance received','video_sha256':REVIEWED_SHA,'duration':q['duration'],'frames':q['frames'],'dimensions':[1080,1920],'fps':60,'video_codec':'h264','pixel_format':'yuv420p','color':'Rec.709 SDR; bt709 primaries/transfer/matrix, limited range','audio_codec':'aac','audio_sample_rate':48000,'audio_channels':2,'social_upload_schedule_publish':'NOT PERFORMED','live_preview_page':'Prepared locally, NOT DEPLOYED','recap_hold_seconds':2.0}
(R/'production-status.json').write_text(json.dumps(status,indent=2)+'\n')
visual='''# Visual review of the actual encoded revision

Reviewed master SHA-256: `'''+REVIEWED_SHA+'''`.

The root assistant inspected actual cover/decoded-frame side-by-side, encoded opening at0/.5/1/2seconds, the seven-scene contact, all six transition pairs, final recap sample and actual last frame using view_image. The root also inspected source cover/feed/crop/contact and full-size ambiguity/qualifier/recap images, plus the actual390px-wide Chromium player screenshot.

Observed: complete readable white/blue cover fromframe0; stable first-second headline with background motion; purposeful transition into the same candidate diagram; clear card/bank distinction, excluded primary card and selected bank; separate reserved caption region; readable recap before Thanks. No clipping or caption/code overlap was visible in these inspected images. Programmatic bounds and caption evidence independently support the sampled review.

Evidence images: final-cover-side-by-side.png, final-opening-contact.png, final-scene-contact.png, final-transition-contact.png, final-last-frame.png, browser-mobile-player.png and source/crop previews in this directory. The seven encoded scene samples are .5,6,12.8,18.8,25.8,34.2,36.5seconds.

This is a bounded still-frame review, not an every-frame human watch or auditory acceptance. Actual headless Chromium playback/seek/download was tested separately; no physical phone test, human voice naturalness/age approval or social publication is claimed. This review record applies only to the stated master hash.
'''
(R/'qa/visual-review.md').write_text(visual)
proof='\n'.join(j['proof_lines'])
report=f'''# Verification report — Multiple implementations

**Actual narrated MP4, supporting deliverables and reproducible sources are generated. Strict production status: INCOMPLETE because auditory naturalness, terminology pronunciation and perceived-age acceptance remain UNVERIFIED.** No social upload, scheduling or live-player publication occurred. Do not treat successful rendering, ASR or browser playback as listening acceptance.

Approved topic/date remain Multiple implementations, **2026-11-28**, proposed **19:00 Asia/Phnom_Penh** (12:00UTC). The approved date is preserved despite production on2026-12-02; scheduling/actual publication requires owner confirmation.

## Actual encoded export

- File: output/week-02/day-06/video.mp4, **{q['video_bytes']:,}bytes**.
- Duration **{q['duration']:.6f}s**, native **1080×1920**, **60FPS**, **{q['frames']}frames**.60FPS was retained because direct streamed Pillow rendering completed successfully without large frame intermediates.
- Video **H.264/libx264, yuv420p, limited range**, Rec.709 SDR: bt709 primaries/transfer/matrix actually reported by FFprobe. SourceRGB is converted explicitly to limited-range BT709. No HDR claim.
- Audio **AAC,48kHz,stereo**; configured192kbps. Fast-start moov precedes mdat.
- Master SHA-256: `{REVIEWED_SHA}`.
- Full decode exit0 with empty error output; all{q['frame_timestamps_checked']}video timestamps and{q['audio_packet_timestamps_checked']}AAC packet timestamps continuous; zero black intervals.
- Final encoded audio **{q['loudness']['input_i']}LUFS integrated**, **{q['loudness']['input_tp']}dBTP**, LRA{q['loudness']['input_lra']}. The first AAC encode measured−0.97dBTP and failed the≤−1target; an explicit−0.3dB pre-encode gain corrected it. The failure and final measurements are both retained.

Raw commands/probe/stdout/stderr are in qa/final-evidence/ and source/evidence/final-mux.command.json. Mux inputs and current tested sources are hash-guarded.

## Real Java/Spring verification

**3/3 JUnit context tests passed,0failures/skips.** Actual stack: Spring/spring-test6.2.11,JUnit Jupiter5.12.2/platform1.12.2,Micrometer1.15.4,ECJ3.40 targetingJava17 on OpenJDK21.0.13runtime. This is not a full JDK/javac/Maven/SpringBoot build claim. Eleven pinned JAR checksums/licenses and seven current tested-source hashes are retained. Main/test compilation and JUnit exited0. Compiler stderr is empty; the deliberately failing context emitted an expected captured refresh warning.

Separate fresh contexts verify ambiguity, @Primary preference for the exact CardPaymentGateway singleton, and @Qualifier("bank") narrowing to the exact BankPaymentGateway singleton while the card bean remains primary. Both beans remain registered. The preserved constructor parameter name dependency matches neither cardGateway nor bankGateway; accidental name fallback does not select a bean.

```text
{proof}
```

Four successful official Spring documentation pages/eight exact claims are retained: two version-pinned6.2.11Primary/Qualifier APIs and two official current reference pages. Versioned reference URLs returned404; fallbacks are recorded as unversioned. @Primary prefers among eligible candidates for single-valued injection; @Qualifier narrows eligibility. Primary cannot bypass an explicit qualifier constraint. This is a simplified controlled example, not a universal framework call-order or name/type-only algorithm. No real payment, standalone application execution or comprehensive business test is claimed.

## Narration and synchronization

Local Kokorov1.0 ONNX,80%am_puck/20%am_fenrir male English styles,normal1.02,seven coherent utterances and.08sordinaryjoins. Clean narration.wav is36.963208333s,48kHzmonoPCM24; SHA `{t['narration_sha256']}`. A whole second scene was regenerated once to add useful parameter-name explanation after an initial33.899667s draft; there was no slowdown, pitch shift or artificial padding to fill runtime.

Unprompted local faster-whisper small.en recognized82reference/82observed normalized words,0edits,0%normalizedWER; raw results and model hashes remain.18coherent3–7word captions use observed ASR windows plus exact sample-derived scene edges. Final SRT matches all script tokens, timing within1.1ms of stored cues and no cue overlaps. No evenly divided estimates or karaoke effects. The hook begins at timeline0, ends1.884792s, with source above−60dB onset.015000s. A zero first sample is not proof of audible leading silence.

**No actual listening approval is claimed.** Forwarding the concrete Kokoro audio through the available audio helper returned "audio content omitted because you do not support audio input". This capability test is retained. ASR, signal checks, rendered video, a generic Continue and headless playback do not prove humanlike delivery, term pronunciation or perceived younger/middle-adult age. This is the remaining essential quality requirement; strict production remains INCOMPLETE until an actual reviewer accepts it.

## Cover, captions and meaningful animation

Seven scenes: complete animated cover; shared interface/constructor request and name control; ambiguous constructor startup failure; separate primary-card example; qualifier-bank narrowing despite primarycard; real three-test proof and progressive recap; Thanks.

Cover uses unmodified Inter900 at104/100/104px,white#FFFFFF and only Which Wins? on#0866FF,20pxradius,18/8padding. All three headline lines are visible fromframe0. Sourceframe0 exactly equals cover.png before compression.61source headline samples remain stable0–1s; technical movement begins1/60s with51unique first-second states. Purposeful1–2s transition keeps the technical candidate panel. Separate exact spoken-hook caption avoids headline overlap.

Actual decoded first-frame.png versus cover **SSIM{q['cover_first_frame_ssim']:.6f}**, exceeding.95; this allows normal lossy differences and is not a pixel-identical decoded-frame claim. Actual0.5/1/2sframes,200pxfeed preview, square/portraitcrop previews and encoded side-by-side are retained.

Captions use Inter700/52px,white, blackRGBA209≈82%,rounded12,padding26horizontal/14vertical,dynamic measured width≤840,max2lines,center540/1380. Pillow textbbox and alpha_composite implement the style. Critical content stays within90..990/250..1520; diagrams end before the dedicated caption band. thumbnail-style.json/subtitle-style.json retain actual settings.

Renderer preflight checked332states/146unique textbounds,0violations. Independent final source check sampled{q['source_layout']['sampled_source_states']}states/{q['source_layout']['unique_text_bounds']}textbounds/{q['source_layout']['unique_shape_bounds']}shapes/{q['source_layout']['caption_layout_samples']}captionlayouts with0unsafe/overlap violations. These are sampled checks, not an every-frame manual review.

The qualifier animation excludes card at21.18s and selects bank at21.43s, preserving cause before result. Edit cues are based on observed words; they are not measured Spring runtime/performance. The completed recap holds33.622458–35.622458s before Thanks;120decoded holdframes have max meanRGB variation{q['recap_hold']['max_mean_rgb_difference']:.6f}at110×196sampling.

## Original audio and playback

Original deterministic NumPy music/SFX remain beneath speech. Unchanged clean narration is mixed into36.966667s/48kHzstereoPCM16 mix.wav, measured−14.07LUFS/−1.30dBTP/0clippedsamples. Music globalpeak is43.65dB below narrationpeak; minimum active100msRMS separation30.40dB. Source boundary sample-step and continuous-bed evidence are retained; these support signal continuity, not auditory smoothness acceptance. The final AAC metrics above are measured separately after encoding.

Actual headless Chromium{b['chromium'].split()[1]} with Playwright{b['playwrightVersion']} loaded the native-control player at390×844, reported1080×1920duration36.966667, advanced playback to{b['playing']['currentTime']:.6f}s, sought2.2s, and downloaded an MP4 whose SHA matches the master. It reported{b['playing']['decodedFrames']}decoded/{b['playing']['droppedFrames']}droppedframes during the short headless probe while parallelQA ran; this is a functional play/seek/download check, not a smooth-playback benchmark or physical-phone approval. Browser page errors0. The localhost-only test server was closed; player source/dist is prepared locally, not deployed.

The root assistant inspected actual encoded opening, seven scenes, six transition pairs, recap, last frame, cover comparison and mobile browser screenshot. See qa/visual-review.md for bounded scope. No every-frame human watch, listening acceptance or physical-phone test is invented.

## Licenses, packages and manual controls

Production tools: actual Python3.12.14(PSF),Pillow13.0.0(MIT-CMU),NumPy2.3.5/SciPy1.17.0(BSD),FFmpeg/FFprobe7.1.5GPL-enabled build/libx264GPL/nativeAAC. InterSILOFL1.1 and DejaVu notices/hashes are retained. Local kokoro-onnxMIT/KokoroApache2.0 model/style evidence and Whisper/faster-whisperMIT records are retained. Spring/MicrometerApache2.0,JUnitEPL/dependency notices,ECJEPL2.0 and Java runtime records accompany the exact JARs. Additional local browser QA uses PlaywrightApache2.0,ChromiumBSD/third-party notices and NodeMIT. No paidAPI,stockportrait/copiedcreatorimage,commercialsong sample or proprietaryproductionsoftware was used.

See asset-rights.md, originality-review.md and platform-policy-review.md with six freshly checked official policy sources. Originality, AI-voice disclosure, native account controls, actual thumbnail/cover crop and commercial-license conditions require owner confirmation at publication. No monetization eligibility or automatic cover selection is guaranteed. The approved proposed date/time is unchanged; no automatic social upload or scheduling occurred.

Both platform packages contain the same master/cover/subtitles and separate copyable publishing text. source/deliver.py verifies independent probes/full decode, master equality, manifests,ZIPmembership/CRC/each-memberSHA and required nonempty files. Packaging results are recorded after this report freezes in source/evidence/platform-copy-checks.json and ../day-06-delivery-audit.json. checksums.sha256 covers all delivered regular files except itself, excluding caches/models/venvs/bytecode/symlinks. Archive checksums are separate to avoid self-reference. Sources/models download instructions preserve reproduction without committing large caches.
'''
(R/'verification-report.md').write_text(report)
print(json.dumps({'report':'verification-report.md','status':status['overall_status'],'master_sha256':REVIEWED_SHA},indent=2))
