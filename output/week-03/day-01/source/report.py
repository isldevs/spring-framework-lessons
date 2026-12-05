#!/usr/bin/env python3
"""Report actual encoded evidence and an explicitly hash-bound visual review."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
q=json.loads((R/'qa/qa-summary.json').read_text());b=json.loads((R/'qa/browser-player-check.json').read_text())
j=json.loads((R/'source/evidence/java-verification-result.json').read_text());t=json.loads((R/'source/timing.json').read_text())
asr=json.loads((R/'source/voice/asr-summary.json').read_text());vp=json.loads((R/'source/voice/voice-provenance.json').read_text())
sig=json.loads((R/'source/voice/qa-metrics.json').read_text());mix=json.loads((R/'source/evidence/audio-mix-metrics.json').read_text())
pre=json.loads((R/'source/evidence/layout-preflight.json').read_text());review=json.loads((R/'qa/visual-review.json').read_text())
digest=sha(R/'video.mp4');wav=sha(R/'narration.wav')
assert digest==q['video_sha256']==b['download']['sha256']==review['master_sha256']
assert wav==t['narration_sha256']==vp['narration_sha256']==asr['narration_sha256']
assert q['audio_stream']['codec_name']=='aac'
for n,h in q['validated_file_sha256'].items():assert sha(R/n)==h,n
for item in review['reviewed_images']:assert sha(R/item['path'])==item['sha256'],item['path']
assert (j['tests_found'],j['tests_failed'],j['tests_skipped'],j['application_exit'])==(3,0,0,0)
status={'topic':'Bean initialization','theme':'Bean Lifecycle','approved_publication_date':'2026-11-30','proposed_publish_time':'19:00 Asia/Phnom_Penh','overall_status':'MEDIA GENERATED AND VERIFIED; MANUAL VOICE APPROVAL PENDING','technical_verification':'PASS:3JUnitcontexttests+standaloneLifecycleDemo','objective_media_qa':'PASS:actualencodedmeasurementsandhash-boundvisualreview','perceptual_voice_acceptance':'Manual approval required; actual listening unavailable as permitted by section5. No naturalness/pronunciation/perceived-age approval claimed.','video_sha256':digest,'duration':q['duration'],'frames':q['frames'],'dimensions':[1080,1920],'fps':60,'video_codec':'h264','pixel_format':'yuv420p','color':'Rec.709 SDR;bt709 primaries/transfer/matrix,limited range','audio_codec':'aac','audio_sample_rate':48000,'audio_channels':2,'social_upload_schedule_publish':'NOT PERFORMED','live_preview_page':'Prepared locally,NOT DEPLOYED','curriculum_document':'78_WEEK_OVERVIEW.md absent in searched workspace/history/remote; no curriculum document created or modified; supplied locked topic/date preserved.'}
(R/'production-status.json').write_text(json.dumps(status,indent=2)+'\n')
proof='\n'.join(j['proof_lines']);demo='\n'.join(j['application_output_lines'])
rows='\n'.join(f"| {s['stage']} | {str(s['dependency_present']).lower()} | {str(s['initialized']).lower()} |" for s in j['states'])
v=q['video_stream'];a=q['audio_stream'];minimum=min(c['end']-c['start'] for c in t['captions'])
report=f'''# Verification report — Bean initialization

**Actual narrated MP4 and supporting deliverables generated; technical and objective media checks passed. Manual voice-quality approval remains pending.** Section5 explicitly permits reporting manual approval when actual listening is unavailable. No auditory naturalness, terminology pronunciation, humanlike rhythm or perceived-age approval is claimed. No technical/media failure remains recorded for this revision. No social upload, scheduling or live-player publication occurred.

Locked topic/date are unchanged: **Bean initialization**, Bean Lifecycle, **2026-11-30**, proposed **19:00 Asia/Phnom_Penh** (12:00UTC). Production occurred on2026-12-05; no automatic rescheduling was performed. 78_WEEK_OVERVIEW.md was absent from the searched workspace including hidden/ignored paths, available local Git history and complete remote master tree6018entries/truncated=false; connected GitHub retrieval returned404. No curriculum document was created or altered. The supplied locked prompt determines this slot. Evidence: source/evidence/curriculum-local-check.json and curriculum-remote-check.json.

## Actual Java and framework verification

**3 JUnit context tests passed,0failures/skips**, plus actual standalone LifecycleDemo execution. Main/test compilation, JUnit and demo all exited0 with empty stderr. Ten current Java source hashes still match the actual execution. Pinned Spring/spring-test6.2.11,JUnit Jupiter5.12.2/platform1.12.2,Micrometer1.15.4,ECJ3.40 targetingJava17 on actualOpenJDK21.0.13runtime. A full JDK/javac/Maven/Boot build is not claimed. Eleven fresh dependency checksum checks and27license/notice records are retained.

The application creates a no-argument AnnotationConfigApplicationContext, registers LifecycleConfig, calls refresh(), then retrieves/uses LifecycleBean and closes the context. The target is a default non-lazy singleton. The observed filtered target order is instantiation → repository setter population → observer before-init → InitializingBean.afterPropertiesSet → observer after-init → use.

| Recorded stage | Repository present | Demo initialized field |
| --- | --- | --- |
{rows}

LifecycleBean receives Trace as constructor-supplied instrumentation; only its illustrated Repository dependency is absent initially. @Autowired setRepository supplies that reference. afterPropertiesSet checks the repository and sets initialized=true. **initialized is the application's private demo field, not a universal Spring status flag.** The observer logs this target and returns the same object. Identity assertions confirm that normal lookup returns that original target; the demo does not create a proxy or show universal wrapping behavior.

Actual JUnit proof output:

```text
{proof}
```

Actual standalone output:

```text
{demo}
```

Five target events already exist before eager-bean lookup; lookup does not repeat initialization, and use adds the sixth event. Separate controls verify zero target events after refresh for @Lazy and five after its lookup, and repository availability inside constructor injection. These observations do not imply every bean initializes eagerly, every dependency is injected after construction, or all container beans are absent in the lazy test.

Six official Spring pages/eight bounded claims and exact6.2.11framework-source evidence are retained. Source-JAR hashes, four source-file hashes and11line excerpts cover createBeanInstance/populateBean/initializeBean, before/after processor chains and init-method invocation. The source inspection supports the illustrated normal path; it is not a complete trace of all Aware callbacks, instantiation-aware processing, proxy behavior, scopes or destruction. The callback here is InitializingBean.afterPropertiesSet, not @PostConstruct. Official URLs, retrieval/version distinctions and excerpts are under source/evidence/java-doc-* and java-framework-source-*. No fabricated output or performance benchmark is used.

## Actual encoded export

- File output/week-03/day-01/video.mp4: **{q['video_bytes']:,}bytes**, **{q['duration']:.6f}s**, native **1080×1920**, **60FPS**, **{q['frames']}frames**.
- H.264/libx264, **{v['pix_fmt']}**, limited range. FFprobe confirms bt709 primaries/transfer/matrix: Rec.709 SDR. RGB source is explicitly converted to limited-rangeBT709; no HDR claim.
- AAC-LC,48kHz,stereo, configured192kbps. Actual audio duration{a['duration']}s/video duration{v['duration']}s. Fast-start moov precedes mdat.
- Full decode exit0/empty errors; all{q['frame_timestamps_checked']}video and{q['audio_packet_timestamps_checked']}AAC packet timestamps continuous; zero black intervals.
- Final encoded audio **{q['loudness']['input_i']}LUFS**, **{q['loudness']['input_tp']}dBTP**, LRA{q['loudness']['input_lra']}. These are measured AAC input values, not loudnorm's hypothetical output settings or source-WAV values.
- Master SHA-256: `{digest}`.

60FPS was retained because direct streamed Pillow rendering completed without large frame sequences. Exact commands, actual FFprobe/decoder/timestamp/loudness output and input hashes are retained. Mux adds a deliberate−0.2dB safety gain for AAC headroom without changing clean narration.wav.

## Narration, captions and listening limitation

Local licensed Kokorov1.0 ONNX; male80%am_puck/20%am_fenrir at normal1.02. Seven coherent fresh utterances,0.08sordinaryjoins,2scompleted-overview reading hold before Thanks. Clean narration is **{t['duration']:.8f}s**,48kHzmonoPCM24,81whitespacewords; SHA `{wav}`.

Only whole scene6 was regenerated to change Follow the whole lifecycle to Follow the initialization path. This narrows the spoken scope to the lesson rather than implying destruction or every lifecycle callback. Other six fresh source-segment hashes were unchanged. No isolated-word splice, pitch change, artificial slowdown or padding to fill runtime was used. Superseded trial records are labeled separately. Current voice metadata, model/style/ASR/environment/license checks and source-WAV-bound silence evidence were refreshed after that revision.

Raw unprompted local small.en ASR has **{asr['reference_words']}reference/{asr['asr_words']}recognized normalized tokens,{asr['edit_distance']}edits,{asr['normalized_word_error_rate']*100:.4f}%WER**, with no display mappings. The81whitespacewords become83normalized tokens due to hyphens. Final{len(t['captions'])}captions contain3–7words, minimum{minimum:.5f}s, match synthesis-script tokens and use observed word windows plus exact sample-derived utterance edges. Raw Thanks was recognized early and clamped to its exact inserted source-segment start36.9s; the raw ASR is preserved. No evenly divided estimates or karaoke effects were used.

Source peak{sig['peak_dbfs']:.6f}dBFS,0clippedsamples,above−60dB onset{sig['speech_above_minus60db_onset_s']:.6f}s. A zero first sample alone is not evidence of audible leading silence. Hook caption/speech begins at timeline0; the full hook lasts1.989625s. ASR, waveform, pitch and silence checks do not prove humanlike naturalness or perceived age.

Actual audio-input capability probe returned **audio content omitted because you do not support audio input** for the concrete hook segment. Consequently voice smoothness, pronunciation, rhythm and younger/middle-adult perceived age require manual listening approval. This explicit pending approval satisfies the current brief's unavailable-listening reporting instruction; it is not presented as a successful auditory review. Publication remains manual.

## Thumbnail, animation and mobile readability

Seven purposeful scenes retain the same object across repository population, before-init observation, callback state change, after-init observation and normal use. A separate constructor/lazy scene explains timing qualifications. Actual tests precede a progressive initialization overview and separate Thanks card.

Cover uses unmodified Inter900 at104px on all three lines: How Spring / Brings Beans / To Life. White#FFFFFF,navy#090F20,only To Life highlighted#0866FF,radius20,padding18/8. Every headline word is visible from sourceframe0. Sourceframe0 exactly equals cover.png before lossy encoding.61headline samples remain stable0–1s; meaningful technical motion begins1/60s, then the same object panel transitions1–2s. Separate exact-hook caption avoids headline overlap.

Actual decoded first-frame.png compared with cover.png has **SSIM{q['cover_first_frame_ssim']:.6f}**, exceeding.95. This allows normal lossy differences and is not a pixel-identical decoded-frame claim. Actual0.5/1/2s samples,200pxfeed/square/portrait crop previews and side-by-side are retained.

Captions use Inter700/52px,white,RGBAblack209≈82%,rounded12,padding26/14,dynamic measured width≤840,max2lines,center540/1380. Pillow textbbox and alpha_composite implement the actual style. Critical content stays within90..990/250..1520; diagrams are separated from the caption band. Final renderer preflight checked{pre['samples']}states/{pre['unique_text_bounds']}unique textbounds with0violations. Independent final source check sampled{q['source_layout']['sampled_source_states']}states/{q['source_layout']['unique_text_bounds']}textbounds/{q['source_layout']['unique_shape_bounds']}shapes/{q['source_layout']['caption_layout_samples']}captionlayouts with0unsafe/overlap violations. These are sampled checks, not every-frame human inspection.

Recap shows application register LifecycleConfig/refresh → construct → populate repository → process before init → init callback → process after init → ready lookup/use. Completed view holds **{t['recap_hold_start']:.3f}–{t['recap_hold_end']:.3f}s**, then Thanks.120decoded holdframes have max meanRGB variation{q['recap_hold']['max_mean_rgb_difference']:.6f}at110×196sampling. Narrative edit times are based on observed speech, not Spring runtime performance.

The root inspected actual decoded opening, seven scenes, all six transition pairs, callback/boundary scenes at native size, recap, last frame, cover comparison, feed/profile crops and mobile browser screenshot. Hash-bound review files identify the exact revision. No every-frame manual watch or physical-phone acceptance is invented.

## Original soundtrack and actual playback

Original F-major-seventh sine-partial bed and gentle lifecycle cues were generated with Python/NumPy without stock music or commercial-song samples. Final mix.wav is{mix['duration_seconds']:.6f}s,48kHzstereoPCM16,measured{mix['final_integrated_lufs']:.2f}LUFS/{mix['final_true_peak_dbtp']:.2f}dBTP/0clipping. Music peak is{mix['music_peak_below_narration_peak_db']:.2f}dB below narrationpeak; minimum active100msRMS separation{mix['active_100ms_narration_vs_music_rms_min_db']:.2f}dB. Exact phrase/edit/hold boundary PCM and continuous-bed checks are retained. They support signal continuity, not listening approval. Final AAC measurements are independent, listed above.

Actual headless Chromium{b['chromium'].split()[1]}/Playwright{b['playwrightVersion']} at390×844 loaded metadata, played to{b['playing']['currentTime']:.6f}s, sought2.2s and downloaded an MP4 whose SHA matches the master. It reported{b['playing']['decodedFrames']}decoded/{b['playing']['droppedFrames']}droppedframes in this short functional probe; this is not a smooth-playback benchmark, physical-phone test or auditory review. Pageerrors0. The localhost-only QA server was closed; local player is prepared but not deployed.

## Licenses, reproduction and delivery

Actual versions/licenses are retained: Python3.12.14PSF,Pillow13.0.0MIT-CMU,NumPy2.3.5/SciPy1.17.0BSD,FFmpeg/FFprobe7.1.5GPL-enabled/libx264GPL/nativeAAC. InterSILOFL1.1/DejaVu notices and pinned font hashes; kokoro-onnxMIT/KokoroApache2.0 model/styles; Whisper/faster-whisperMIT; Spring/MicrometerApache2.0,JUnitEPL/dependency notices,ECJEPL2.0 and actualOpenJDKnotice. Optional local browser QA uses PlaywrightApache2.0,ChromiumBSD/third-party notices and NodeMIT. No paid API, proprietary stock image, copied creator portrait or sampled song was used.

Asset-rights/originality/platform-policy records retain provenance and six freshDec5official policy fetches with bounded excerpts/hashes. Owner must confirm voice listening approval, current native AI disclosure/account controls, opening-frame cover selection/crops, originality/reused-content eligibility and license conditions before manual publication. No automatic thumbnail selection or monetization approval is promised.

Sources preserve Java, thumbnail/animation/caption/audio generation, actual test results, versions/model hashes and setup commands; model binaries,venvs,caches,bytecode and symlinks are excluded. source/report.py requires actual QA, browser download, voice metadata and hash-bound root review to agree. source/deliver.py independently probes/decodes packaged copies, verifies master equality/manifests andZIPmembership/CRC/every-memberSHA after final freeze. Results: source/evidence/platform-copy-checks.json and ../day-01-delivery-audit.json. checksums.sha256 excludes itself to avoid self-reference; archive hashes are separate. The final phone handoff includes all five publishing fields directly in chat as well as files.
'''
(R/'verification-report.md').write_text(report)
print(json.dumps({'report':'verification-report.md','status':status['overall_status'],'master_sha256':digest},indent=2))
