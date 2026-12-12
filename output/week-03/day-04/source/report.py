#!/usr/bin/env python3
"""Build the report only after real media/source QA and bounded visual inspection."""
from pathlib import Path
import hashlib,json,datetime
R=Path(__file__).resolve().parents[1]
def read(n):return json.loads((R/n).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
q=read('qa/qa-summary.json');browser=read('qa/browser-player-check.json');j=read('source/evidence/java-verification-result.json');t=read('source/timing.json')
asr=read('source/voice/asr-summary.json');voice=read('source/voice/voice-provenance.json');sig=read('source/voice/qa-metrics.json');mix=read('source/evidence/audio-mix-metrics.json')
pre=read('source/evidence/layout-preflight.json');review=read('qa/visual-review.json');env=read('source/evidence/production-preflight.json');venv=read('source/voice/current-environment-check.json')
framework=read('source/evidence/java-framework-source-provenance.json');official=read('source/evidence/java-doc-official-documentation.json');maps=read('source/voice/alignment-mappings.json');docclaims=read('source/evidence/java-doc-claims.json');snippets=read('source/evidence/java-framework-source-claims.json');script=read('source/script-input.json')
master=sha(R/'video.mp4');wav=sha(R/'narration.wav')
assert master==q['video_sha256']==browser['download']['sha256']==review['master_sha256']
assert wav==t['narration_sha256']==voice['narration_sha256']==asr['narration_sha256']
for name,digest in q['validated_file_sha256'].items():assert sha(R/name)==digest,name
for item in review['reviewed_images']:assert sha(R/item['path'])==item['sha256']
assert (j['tests_found'],j['tests_failed'],j['tests_skipped'],j['application_exit'])==(3,0,0,0)
assert j['initialization_callback']=='org.springframework.beans.factory.InitializingBean.afterPropertiesSet'
assert all(j['verified_semantics'].values())
assert script['phrases']==[p['text'] for p in t['phrases']]
v=q['video_stream'];a=q['audio_stream'];words=sum(len(p['text'].split()) for p in t['phrases']);minimum=min(c['end']-c['start'] for c in t['captions']);artifacts=framework['artifacts'];source_count=sum(len(x['sources']) for x in artifacts)
proof='\n'.join(j['proof_lines']);demo='\n'.join(j['application_output_lines']);storage=read('source/evidence/workspace-storage.json')
status={'topic':'Initialization failure','theme':'Bean Lifecycle','approved_publication_date':'2026-12-03','proposed_publish_time':'19:00 Asia/Phnom_Penh','overall_status':'MEDIA GENERATED AND VERIFIED; MANUAL VOICE APPROVAL PENDING','technical_verification':'PASS:3JUnit context tests and standalone InitializationFailureDemo','objective_media_qa':'PASS:actual encoded measurements and hash-bound visual review','perceptual_voice_acceptance':'Manual approval pending; actual listening unavailable as permitted by section5. No naturalness/pronunciation/perceived-age approval claimed.','video_sha256':master,'duration':q['duration'],'frames':q['frames'],'dimensions':[1080,1920],'fps':60,'video_codec':'h264','pixel_format':v['pix_fmt'],'color':'Rec.709 SDR;bt709 primaries/transfer/matrix,limited range','audio_codec':'aac','audio_sample_rate':48000,'audio_channels':2,'social_upload_schedule_publish':'NOT PERFORMED','live_preview_page':'Prepared locally, NOT DEPLOYED','curriculum_document':'78_WEEK_OVERVIEW.md absent from searched workspace/history/complete remote tree. No curriculum created or altered; supplied locked topic/date preserved.'}
report=f'''# Verification report — Initialization failure

**Actual narrated MP4 generated. Java, objective media and bounded visual checks passed. Manual voice-quality approval remains pending.** The latest brief permits reporting unavailable listening. No auditory naturalness, pronunciation, rhythm, subjective mix quality or younger-to-middle-adult perceived-age approval is claimed. No social upload, scheduling or live-player deployment occurred.

Locked topic: **Initialization failure**, theme **Bean Lifecycle**, publication **2026-12-03**, proposed **19:00 Asia/Phnom_Penh (12:00 UTC)**. These remain unchanged. Production began on2026-12-11 and the final report was generated on{datetime.datetime.now(datetime.timezone.utc).date().isoformat()}. The requested 78_WEEK_OVERVIEW.md was absent from hidden/ignored workspace paths, available Git history and the complete 7621-entry remote master tree at 81b884e752821174f7cdee820e5de8577b397f18 (truncated=false); connected retrieval returned404. No curriculum document was invented or altered. The supplied locked prompt governs this lesson. Search evidence is under source/evidence/curriculum-*.

## Actual Java/Spring verification

**3 JUnit context tests passed, 0 failures/skips.** Main/test compilation, JUnit and standalone InitializationFailureDemo all exited0. Their actual stderr is empty under the recorded JUL SEVERE policy in both JUnit and demo, which suppresses expected invalid-refresh warnings. Actual caught eager/lazy exceptions and root causes are retained as full stack traces; this does not claim Spring never logs warnings.

Pinned Spring/spring-test6.2.11, JUnit Jupiter5.12.2/platform1.12.2, Micrometer1.15.4 and ECJ3.40.0. Java17-target compilation runs on captured OpenJDK21.0.13 runtime. No fullJDK/javac/Maven/Boot build is claimed. All {len(j['source_sha256'])} executed Java source hashes remain checked;11 published dependency checksums and27 license records are retained. No Jakarta annotation API is required: this lesson uses **InitializingBean.afterPropertiesSet**, not @PostConstruct.

ConfigValidator receives final Settings plus Trace through its constructor. The callback parses Settings.endpoint, rejects a non-https or missing-host URI with IllegalStateException, and marks its own initialized field true only on success. That field is application state, not a universal Spring status flag. Trace is observation instrumentation supplied separately. The reserved api.example.test URI is validation data; no network request or payment occurs.

| Case | Observed trigger/outcome | Context after outcome |
| --- | --- | --- |
| Eager invalid singleton, explicitly non-lazy | refresh creates the singleton; callback rejects http configuration; BeanCreationException wraps IllegalStateException | inactive; refresh failed |
| Corrected configuration, separate fresh context | refresh initializes the singleton; use returns ready:api.example.test | active |
| Lazy invalid singleton | refresh succeeds with0target callback calls; later getBean triggers initialization and throws | remains active; same HealthyBean still returns healthy |

Actual JUnit proof:

```text
{proof}
```

Actual standalone output:

```text
{demo}
```

Failure trace: constructed → initializing → rejected. Successful trace: constructed → initializing → initialized → used. Repeated lookup in the corrected context returns the same initialized singleton without repeating the callback. The failed lazy singleton is not retained as a valid cached instance. Both actual error stacks, SHA-256 values, exception classes and root message are in source/evidence/java-verification-result.json and java-eager-refresh-stacktrace.txt / java-lazy-lookup-stacktrace.txt.

**Scope matters:** eager initialization failure can abort context refresh. A lazy dependency can fail on later lookup while an already-running context remains active, as this control proves. It does not follow that every runtime creation failure shuts down an application, nor that application code will always recover. An eager dependent could force a nominally lazy dependency earlier; the lazy control has no such dependent. Corrected configuration is tested in a new context; the video does not resume the cancelled context or claim that the JVM/OS process must terminate.

Official evidence: {len(official)} fresh HTTP200 pages, {len(docclaims['claims'])} bounded claims, {len(artifacts)} exact6.2.11 source artifacts, {source_count} extracted source files and {len(snippets['snippets'])} line-indexed excerpts. Source inspection covers non-lazy singleton creation before finishRefresh, initializeBean callback invocation/wrapping, refresh failure cleanup/cancelRefresh and deferred singleton lookup. Normal cleanup of already-created singletons is supported by source inspection, not a universal rollback claim for external side effects or destruction of a partially initialized target. Current unversioned reference pages are distinguished from exact6.2.11 Javadoc/source. Published checksums and exact source hashes are retained under source/evidence/java-doc-* and java-framework-source-*.

## Actual encoded export

- output/week-03/day-04/video.mp4: **{q['video_bytes']:,} bytes**, **{q['duration']:.6f}s**, **1080×1920**, **60FPS**, **{q['frames']} frames**.
- H.264/libx264, **{v['pix_fmt']}**, limited-range Rec.709SDR. Actual FFprobe primaries/transfer/matrix are bt709; source RGB explicitly converts to BT709 limited range. No HDR claim.
- AAC-LC, **48000Hz stereo**, configured192kbps. Actual video duration{v['duration']}s/audio{a['duration']}s. Fast-start moov precedes mdat.
- Full decode exit0 with empty errors. All{q['frame_timestamps_checked']} video and{q['audio_packet_timestamps_checked']} AAC packet timestamps continuous;0 black intervals.
- Final encoded audio: **{q['loudness']['input_i']}LUFS**, **{q['loudness']['input_tp']}dBTP**, LRA{q['loudness']['input_lra']}. These are measurements of the real AAC input stream, not hypothetical loudnorm output settings.
- Master SHA-256: `{master}`.

60FPS was feasible with cached static Pillow layers and direct frame streaming, without a large image sequence. Mux uses−0.2dB AAC headroom while retaining the clean narration. Exact commands, frozen hashes, FFprobe/decode/timestamp/loudness evidence are preserved.

## Narration, alignment and unavailable listening

Local Kokorov1.0 ONNX, male **80%am_puck/20%am_fenrir**, inference speed **1.02**. Seven coherent fresh utterances, ordinary joins0.08s and a separate completed-overview2s reading hold before Thanks. Current generation/regeneration history is retained under source/voice; no old-lesson audio, isolated-word splice, pitch shift, artificial slowdown or padding to fill runtime is used.

Final clean narration: **{t['duration']:.9f}s**, **{words} whitespace words**,48kHz mono PCM24; SHA`{wav}`. narration-script.md is exported from the final hash-guarded timing/WAV, not a superseded trial. Source peak{sig['peak_dbfs']:.6f}dBFS,0 clipped samples;−60dB threshold onset{sig['speech_above_minus60db_onset_s']:.9f}s. Speech is placed at timeline0 without an intentional intro gap. A zero first sample alone is not evidence of audible silence.

Raw unprompted local small.en ASR: **{asr['reference_words']} reference / {asr['asr_words']} recognized normalized tokens**, **{asr['edit_distance']} edits**, **{asr['normalized_word_error_rate']*100:.4f}% rawWER**. {len(maps)} documented display mappings retain actual observed spans, raw transcript, score and word timestamps. Indexed mappings handle repeated orthographic word-boundary differences; unexplained semantic substitutions are not silently accepted. Exact technical display spelling comes from the literal synthesis script with mappings disclosed. No perfect independent transcription is claimed when rawWER is nonzero.

Final {len(t['captions'])} caption cues contain3–7words, minimum **{minimum:.6f}s**, exact final-script tokens and no overlaps. Actual observed word windows plus exact sample-derived utterance edges supply the timing; no evenly divided estimates. The hook caption appears in its own region from0; the different thumbnail headline is not used as an inaccurate subtitle. Alignment/source-edge/ASR notes are retained in source/timing.json and source/voice.

The actual fresh hook was submitted through the audio interface; its omitted-audio result is retained in source/evidence/audio-review-capability.json. A later Video Understanding transport test returned visible red1/blue2 mock frames but explicitly omitted audio because the active model does not support audio input; this separate capability test did not assess the voice and is recorded in source/evidence/video-review-capability.json. Actual final-video metadata from that connector is retained in source/evidence/video-metadata-crosscheck.json; its truncated sparse-frame response is not counted as visual acceptance. No listenable audio was available to this review. **Manual approval is still required for naturalness, Java/Spring pronunciation, rhythm, perceived age and subjective mix quality.** ASR, G2P, pitch, waveform/silence analysis and successful rendering/playback do not establish auditory acceptance. The latest brief allows this explicitly pending review; no inferior TTS was substituted.

## Thumbnail, animation, captions and review

Cover headline: **One Failed Bean / Can Stop / Spring Startup**, with only **Spring Startup** highlighted blue. Inter900, white#FFFFFF/navy#090F20, blue#0866FF rounded radius20/padding18/8. Exact measured sizes/positions/axes/font hashes are in thumbnail-style.json. All words are visible from sourceframe0 with the first actual hook phrase separately below. Sourceframe0 exactly equals cover before encoding.

{q['source_layout']['opening_headline_stable_samples']} headline samples remain stable0–1s; meaningful technical motion begins1/60s with{q['source_layout']['opening_technical_unique_states']} unique sampled states. The1–2s transition connects the same initialization/failure mechanism to the explanation, without black frames or a silent static title-card hold. Actual decoded first-frame.png has **SSIM{q['cover_first_frame_ssim']:.6f}** against cover (threshold.95). Normal H264 differences are allowed; decoded pixel identity is not claimed. Actual opening, transition, feed/profile crop and mobile preview samples are preserved.

Seven scenes reveal eager singleton configuration checking, the original callback exception, the Spring wrapper, refresh abort/inactive context, the lazy later-failure boundary, corrected configuration in a separate fresh context, actual tests and a progressive recap before Thanks. Cause/effect and reference/active state changes follow final speech, not Java runtime/performance timings. The drawing is a simplified verified path, not every internal framework event.

Captions use Inter700/52px, white, blackRGBA209≈82%,r12,padding26/14, dynamic textbbox-measured width≤840, maximum2lines, centered540/1380. Pillow RGBA alpha compositing implements the actual panels. Important content remains inside90..990/250..1520 above the separate caption region. Renderer preflight:{pre['samples']} states/{pre['unique_text_bounds']} unique textbounds. Independent final check:{q['source_layout']['sampled_source_states']} states/{q['source_layout']['unique_text_bounds']} textbounds/{q['source_layout']['unique_shape_bounds']} shapes/{q['source_layout']['caption_layout_samples']} captionlayouts,0 unsafe/overlap violations. These are sampled checks, not every-frame human inspection.

Completed overview holds **{t['recap_hold_start']:.6f}–{t['recap_hold_end']:.6f}s**, then spoken Thanks. All120 decoded holdframes checked at110×196 have maxmeanRGBdifference{q['recap_hold']['max_mean_rgb_difference']:.6f}. Storyboard/render source record the concrete config/refresh/callback/root-cause/corrected-new-context flow.

Root inspected{len(review['reviewed_images'])} hash-bound images covering source cover, actual decoded opening/transitions/scenes/native mechanisms/outcomes/recap/ending, feed/profile crops and mobile browser screenshot. No every-frame manual watch, physical-phone test or listening acceptance is invented.

## Original soundtrack and functional playback

Original **B-minor-add9** sine-partial bed and gentle initialization cues were generated with Python/NumPy, without sampled music or stock audio. mix.wav measured{mix['final_integrated_lufs']:.2f}LUFS/{mix['final_true_peak_dbtp']:.2f}dBTP with0 clipping. Musicpeak{mix['music_peak_below_narration_peak_db']:.2f}dB below narrationpeak; minimum active100ms RMS separation{mix['active_100ms_narration_vs_music_rms_min_db']:.2f}dB. Smoothed ducking/fades/attack/decay and edit-boundary PCM measurements support signal continuity, not auditory approval. Actual AAC measurements are separate above.

Headless Chromium{browser['chromium'].split()[1]}/Playwright{browser['playwrightVersion']} at390×844 loaded metadata, played to{browser['playing']['currentTime']:.6f}s, sought2.2s and downloaded bytes matching the master SHA. It reported{browser['playing']['decodedFrames']} decoded/{browser['playing']['droppedFrames']} dropped frames in this short functional probe, not a smoothness benchmark, physical-phone or listening test.0 pageerrors. The local QA server closed; phone-player page is prepared locally, not deployed.

## Licenses, storage, reproduction and delivery

Production Python3.12.14PSF, Pillow{env['production_packages']['Pillow']}MIT-CMU, NumPy{env['production_packages']['numpy']}/SciPy{env['production_packages']['scipy']}BSD, FFmpeg/FFprobe7.1.5 GPL-enabled/libx264GPL/nativeAAC. Installed production license files and hashes are preserved. Voiceenv versions differ: NumPy{venv['versions']['numpy']}/SciPy{venv['versions']['scipy']}; kokoro-onnxMIT, KokoroApache2.0 model/styles, Whisper/faster-whisperMIT. Exact locks, model/style/snapshot hashes and license records are retained. InterSILOFL1.1/DejaVu notices, Spring/MicrometerApache2.0, JUnit/dependency notices, ECJEPL2.0 and OpenJDK licenses are preserved. Optional browser QA uses NodeMIT/PlaywrightApache2.0/ChromiumBSD and third-party notices. No paid API, proprietary stock, copied creator portrait or commercial-song sample.

Preflight consolidated{storage['files_relinked']} identical immutable version-named committed Java JAR copies through hardlinks, preserving every path and byte. Observed free-space increase:{storage['observed_free_bytes_increase']:,}bytes. Dirty/uncommitted files and unrelated work were excluded; no old lesson or model cache was removed. New dependency setup retains ordinary reproducible artifact downloads/hashes. See source/evidence/workspace-storage.json.

Six fresh Dec11 official YouTube/Meta policy checks with bounded excerpts/hashes support the originality/disclosure/cover record. Before manual publication, owner confirms voice listening approval, current native AI disclosure/account controls, opening-frame cover selection/crop, originality/reused-content eligibility and applicable licenses. No automatic cover selection or monetization approval is promised.

source/README.md and source/rebuild.sh retain the Java project/tests, generation code and final narration/alignment provenance. Venvs/models/node_modules/bytecode caches/symlinks are excluded. source/report.py checks actual media/source/voice/image hashes before writing this report/status. source/deliver.py independently probes and fully decodes both platform copies, checks byte equality, SHA manifests and ZIPmembership/CRC/every-memberSHA. Actual packaging results: source/evidence/platform-copy-checks.json and ../day-04-delivery-audit.json. checksums.sha256 covers all regular delivered files except itself; archive hashes are separate. Final handoff includes all five publishing fields directly in chat plus downloads. No social upload/scheduling/publication or live-preview deployment.
'''
(R/'verification-report.md').write_text(report)
(R/'production-status.json').write_text(json.dumps(status,indent=2)+'\n')
print(json.dumps({'status':status['overall_status'],'master_sha256':master},indent=2))
