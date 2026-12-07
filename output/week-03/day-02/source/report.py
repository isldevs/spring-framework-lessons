#!/usr/bin/env python3
"""Report only fresh, hash-bound measurements and explicitly bounded visual review."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1]
def read(n):return json.loads((R/n).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
q=read('qa/qa-summary.json');browser=read('qa/browser-player-check.json');j=read('source/evidence/java-verification-result.json');t=read('source/timing.json')
asr=read('source/voice/asr-summary.json');voice=read('source/voice/voice-provenance.json');sig=read('source/voice/qa-metrics.json');mix=read('source/evidence/audio-mix-metrics.json')
pre=read('source/evidence/layout-preflight.json');review=read('qa/visual-review.json');env=read('source/evidence/production-preflight.json')
framework=read('source/evidence/java-framework-source-provenance.json');official=read('source/evidence/java-doc-official-documentation.json');mappings=read('source/voice/alignment-mappings.json')
master=sha(R/'video.mp4');wav=sha(R/'narration.wav')
assert master==q['video_sha256']==browser['download']['sha256']==review['master_sha256']
assert wav==t['narration_sha256']==voice['narration_sha256']==asr['narration_sha256']
for name,digest in q['validated_file_sha256'].items():assert sha(R/name)==digest,name
for item in review['reviewed_images']:assert sha(R/item['path'])==item['sha256']
assert (j['tests_found'],j['tests_failed'],j['tests_skipped'],j['application_exit'])==(3,0,0,0)
assert all(j['verified_semantics'].values())
v=q['video_stream'];a=q['audio_stream'];words=sum(len(p['text'].split()) for p in t['phrases']);minimum=min(c['end']-c['start'] for c in t['captions'])
status={'topic':'BeanPostProcessor','theme':'Bean Lifecycle','approved_publication_date':'2026-12-01','proposed_publish_time':'19:00 Asia/Phnom_Penh','overall_status':'MEDIA GENERATED AND VERIFIED; MANUAL VOICE APPROVAL PENDING','technical_verification':'PASS:3JUnitcontexttests+standalonePostProcessorDemo','objective_media_qa':'PASS:actualencodedmeasurementsandhash-boundvisualreview','perceptual_voice_acceptance':'Manual approval required; actual listening unavailable as expressly permitted by section5. No naturalness/pronunciation/perceived-age approval claimed.','video_sha256':master,'duration':q['duration'],'frames':q['frames'],'dimensions':[1080,1920],'fps':60,'video_codec':'h264','pixel_format':v['pix_fmt'],'color':'Rec.709 SDR;bt709 primaries/transfer/matrix,limited range','audio_codec':'aac','audio_sample_rate':48000,'audio_channels':2,'social_upload_schedule_publish':'NOT PERFORMED','live_preview_page':'Prepared locally,NOT DEPLOYED','curriculum_document':'78_WEEK_OVERVIEW.md absent from searched workspace/history/complete remote tree; no curriculum file created or modified. Supplied locked topic/date preserved.'}
proof='\n'.join(j['proof_lines']);demo='\n'.join(j['application_output_lines']);artifacts=framework['artifacts'];source_count=sum(len(x['sources']) for x in artifacts)
report=f'''# Verification report — BeanPostProcessor

**Actual narrated MP4 generated. Technical, objective media, packaging and bounded visual review are recorded separately. Manual voice-quality approval remains pending.** The latest brief expressly permits reporting unavailable listening. No claim of auditory naturalness, pronunciation acceptance or perceived age is made. Publication is manual; no social upload, scheduling or live-player deployment occurred.

Locked topic: **BeanPostProcessor**, theme **Bean Lifecycle**. Approved publication **2026-12-01**, proposed **19:00 Asia/Phnom_Penh (12:00 UTC)**, unchanged despite production on2026-12-07. The original78_WEEK_OVERVIEW.md was absent from hidden/ignored workspace paths, available Git history and the complete6530-entry remote master tree at5b2283b61584270edec76e4f59cc91d927e98576 (truncated=false); connected retrieval404. No curriculum file was invented or modified. Evidence: source/evidence/curriculum-local-check.json and curriculum-remote-check.json.

## Real Java/Spring gate

**3 JUnit context tests passed,0failures/skips**, and standalone PostProcessorDemo exited0. Main/test compilation and JUnit also exited0 with empty stderr. All{len(j['source_sha256'])}executed source hashes are retained and checked against current files. The frozen script-input status records its pre-verification preparation condition; these actual execution records establish that condition is satisfied. Pinned Spring/spring-test6.2.11,JUnit Jupiter5.12.2/platform1.12.2,Micrometer1.15.4,ECJ3.40.0. ECJ compiles Java17-target classes on OpenJDK21.0.13 runtime; no fullJDK/javac/Maven or SpringBoot build is claimed. Eleven published dependency checksums were freshly checked;27license records retained.

The application registers AppConfig in an AnnotationConfigApplicationContext, refreshes, retrieves MessageService, invokes message() and closes. A dependency-free static @Bean method registers WrappingPostProcessor early. It filters only the named messageService target. The before-init callback receives the original DefaultMessageService with its demo initialized=false. InitializingBean.afterPropertiesSet sets the application's initialized flag; the after-init callback receives initialized=true and returns a new WrappedMessageService implementing MessageService. The context exposes that replacement, which retains the exact original delegate and adds a prefix to its result. This is a handwritten interface-compatible wrapper, not a JDK/CGLIB/SpringAOP proxy. The demo flag is application state, not a universal Spring internal bit.

Actual test proof:

```text
{proof}
```

Actual standalone output:

```text
{demo}
```

Tests verify relevant order/reference identity, the same original delegate, one wrapper call and one target call, unchanged non-target identity and metadata-only BeanFactoryPostProcessor behavior. The control sees this target definition before its singleton exists and adds a definition attribute without getBean. It does not claim no bean anywhere exists before factory processing.

BeanPostProcessor operates on instances; BeanFactoryPostProcessor operates on bean-factory metadata. A processor can return the same or a replacement object. Not every processor wraps or creates proxies. The depicted path is normal initialization, not every Aware, destruction, instantiation-aware or early-reference path. Advanced proxy creation can occur at other stages. The before/after chain can stop on null, retaining the preceding object; this demo returns non-null. GetBean does not repeat initialization here.

Official evidence: {len(official)}freshHTTP200Spring pages,8bounded claims, {len(artifacts)}pinned6.2.11source artifacts and{source_count}exact sourcefiles with13line-indexed excerpts. Published source-JAR checksums and extracted hashes are verified. Source inspection covers initializeBean, before/after processor chains, exposedObject, factory-vs-instance contracts and early processor registration. Unversioned current-reference pages are identified separately from exact6.2.11Javadoc/source. See source/evidence/java-doc-* and java-framework-source-*.

## Actual encoded MP4

- output/week-03/day-02/video.mp4: **{q['video_bytes']:,}bytes**, **{q['duration']:.6f}seconds**, **1080×1920**, **60FPS**, **{q['frames']}frames**.
- H.264/libx264, **{v['pix_fmt']}**, Rec.709SDR: FFprobe confirms bt709 matrix/transfer/primaries and limited range. Source RGB explicitly converts to limited-rangeBT709.
- AAC-LC, **48000Hz stereo**, configured192kbps. Video duration{v['duration']}s; audio{a['duration']}s. Fast-start moov precedes mdat.
- Full decode exit0/emptyerrors. All{q['frame_timestamps_checked']}video timestamps and{q['audio_packet_timestamps_checked']}AAC packet timestamps continuous;0black intervals.
- Final actual encoded audio: **{q['loudness']['input_i']}LUFS**, **{q['loudness']['input_tp']}dBTP**, LRA{q['loudness']['input_lra']}. Input measurements of the actual AAC stream, not hypothetical normalized output values.
- Master SHA-256: `{master}`.

60FPS was feasible with directly streamed Pillow frames and cached static layers, without a large frame-image sequence. Exact render/mux commands, hashes and FFprobe/decode/timestamp/loudness logs are retained. The mux uses−0.2dB headroom for AAC; clean narration.wav is unchanged.

## Fresh Kokoro narration and captions

Kokorov1.0 ONNX, male **80%am_puck/20%am_fenrir**, normal **1.02** speed. Seven coherent fresh utterances; ordinary joins0.08s. No old scene recording, pitch shift, isolated-word splice, slowdown or duration-filling padding. Clean narration **{t['duration']:.9f}s**,48kHzmonoPCM24, **{words}whitespace words**. WAV SHA-256 `{wav}`. Exact phrases/edit windows are exported from the final timing and hash-bound WAV into narration-script.md.

Local unprompted small.en ASR: **{asr['reference_words']}reference/{asr['asr_words']}recognized normalized tokens**, **{asr['edit_distance']}edits**, **{asr['normalized_word_error_rate']*100:.4f}%rawWER**. {len(mappings)}documented display mappings preserve original observed timestamps, transcript and score. Only documented compound-name/format mappings may change the display transcript; QA checks it against the literal synthesis script. This is not an independently perfect verbatim transcription claim when rawWER is nonzero. All **{len(t['captions'])}caption cues** contain3–7words, minimum **{minimum:.6f}s**, exact script tokens and no overlaps. They use actual observed word windows plus exact sample-derived utterance edges, not uniformly divided estimated times. See raw ASR/alignment provenance and mapping files.

Source peak{sig['peak_dbfs']:.6f}dBFS,0clipped samples; speech exceeds−60dB at{sig['speech_above_minus60db_onset_s']:.9f}s. Speech is placed at timeline0; the model's waveform onset is reported honestly. A zero sample alone does not prove an audible silence. The spoken hook lasts{t['phrases'][0]['end']:.6f}s.

The actual fresh hook WAV was forwarded to the available audio interface; it returned **audio content omitted because you do not support audio input**. Actual listening was unavailable. Naturalness, Java/Spring pronunciation, rhythm, mix perception and younger-to-middle-adult perceived age therefore require **manual approval**. ASR, waveform/silence/pitch checks and successful rendering cannot substitute for listening acceptance. No inferior TTS was substituted.

## Cover, animation and layout

Cover: Inter900, white#FFFFFF/navy#090F20, headline **How Spring / Transforms / Your Beans**, only **Transforms** highlightedblue#0866FF,radius20,padding18/8. Exact sizes/positions/font hashes in thumbnail-style.json. All words are present at sourceframe0. Cover includes the first actual hook phrase in its own subtitle band. Sourceframe0 exactly equals cover before encoding. {q['source_layout']['opening_headline_stable_samples']}headline checks remain stable0–1s; technical motion begins1/60s with{q['source_layout']['opening_technical_unique_states']}unique sampled states. The1–2s transition carries the same bean into explanation, with no black or silent title-card introduction.

Actual decoded cover/frame0 **SSIM{q['cover_first_frame_ssim']:.6f}** (threshold.95). Normal H264 loss is allowed; decoded pixel identity is not claimed. QA includes actual0.5/1/2s opening samples,200pxfeed and likely square/portrait crop previews, side-by-side and mobile preview.

Seven scenes distinguish instance-vs-metadata work, before/init/after processing, a compatible wrapper containing its initialized delegate, the reference received by the caller, the non-universal-proxy qualification, actual results and a progressive recap before Thanks. This is a simplified normal path, not a complete framework execution trace. Callback/state transitions track the finalized speech, not Java runtime timing.

Captions: Inter700/52px, white, blackRGBA209≈82%,r12,padding26/14,dynamic measured width≤840,max2lines,center540/1380. Pillow textbbox and RGBA alpha_composite produce the actual panels. Important content stays in90..990/250..1520 above the separate caption band. Renderer preflight:{pre['samples']}states/{pre['unique_text_bounds']}unique textbounds; independent finalcheck:{q['source_layout']['sampled_source_states']}states/{q['source_layout']['unique_text_bounds']}textbounds/{q['source_layout']['unique_shape_bounds']}shapes/{q['source_layout']['caption_layout_samples']}captionlayouts,0unsafe/overlapviolations. These are programmatic sampled bounds, not every-frame human inspection.

Completed overview holds **{t['recap_hold_start']:.6f}–{t['recap_hold_end']:.6f}s**, then Thanks. All120decoded holdframes were checked at110×196; maxmeanRGBdifference{q['recap_hold']['max_mean_rgb_difference']:.6f}. Exact recap components/word anchors are recorded in storyboard/render source.

The root visually inspected the actual decoded opening, seven scene stills, six transition pairs, native technical samples, completed recap, ending, cover comparison, feed/profile crops and mobile browser screenshot. qa/visual-review.json binds those images to this master. No full every-frame manual watch, auditory review or physical-phone test is claimed.

## Original audio and functional playback

Original Python/NumPy **D-minor-add9** sine-partial ambient bed and gentle processing cues, no sampled music/assets. Mix.wav measured{mix['final_integrated_lufs']:.2f}LUFS/{mix['final_true_peak_dbtp']:.2f}dBTP with0clipping; musicpeak{mix['music_peak_below_narration_peak_db']:.2f}dB below narrationpeak and minimum active100msRMS separation{mix['active_100ms_narration_vs_music_rms_min_db']:.2f}dB. Smooth envelope/duck/fades and boundary PCM measurements support signal continuity, not listening approval. Actual AAC metrics are separately listed above.

Headless Chromium{browser['chromium'].split()[1]}/Playwright{browser['playwrightVersion']} at390×844 loaded metadata, played to{browser['playing']['currentTime']:.6f}s, sought2.2s, then downloaded bytes matching the master SHA. It reported{browser['playing']['decodedFrames']}decoded/{browser['playing']['droppedFrames']}dropped frames in this short functional probe; this is not a smoothness benchmark, physical-phone test or auditory review. No pageerrors. Local QA server closed; phone-player page is prepared locally, not deployed.

## Licenses and manual publication

Production versions: Python3.12.14, Pillow{env['production_packages']['Pillow']}, NumPy{env['production_packages']['numpy']}, SciPy{env['production_packages']['scipy']}, FFmpeg/FFprobe7.1.5 GPL-enabled/libx264GPL/nativeAAC. PythonPSF, PillowMIT-CMU, NumPy/SciPyBSD, InterSILOFL1.1/DejaVu notices retained. Voicevenv versions separately frozen in source/voice (NumPy2.5.4/SciPy1.18.1, distinct from production2.3.5/1.17.0): kokoro-onnxMIT, KokoroApache2.0 model/styles, Whisper/faster-whisperMIT. Spring/MicrometerApache2.0, JUnitEPL/dependency notices, ECJEPL2.0 and OpenJDKGPL/classpath notices retained. Optional browserQA uses NodeMIT/PlaywrightApache2.0/ChromiumBSD plus third-party notices. Software/font/model/style hashes and installed license files are preserved. No paid API, proprietary stock, copied creator portrait or sampled commercial music.

Six freshDec7official YouTube/Meta policy fetches with bounded excerpts and hashes support the policy record. Owner must confirm voice listening approval, current native AI disclosure/account controls, opening-frame thumbnail/cover choice and crop, originality/reused-content eligibility and applicable license conditions before publication. No monetization or automatic cover-selection guarantee.

## Reproduction and delivery

source/README.md and source/rebuild.sh retain pinned Java examples/tests, thumbnail/animation/caption/audio code, final voice/model/ASR provenance and exact commands. Venvs, models, node_modules, bytecode caches and symlinks are excluded. No models or old lessons were removed to produce this lesson.

source/report.py checks actual media/Java/voice/source/image hashes before writing this report. source/deliver.py independently FFprobes and fully decodes both platform copies, checks byte equality, SHA manifests, ZIPmembership/CRC/every-memberSHA. See source/evidence/platform-copy-checks.json and ../day-02-delivery-audit.json for the actual packaging outcome. checksums.sha256 covers all regular delivered files except itself, avoiding self-reference; three archive hashes live separately. The handoff includes five publishing fields directly in chat as well as download files. Social upload/scheduling/publication and live preview remain unperformed.
'''
(R/'verification-report.md').write_text(report)
(R/'production-status.json').write_text(json.dumps(status,indent=2)+'\n')
print(json.dumps({'report':'verification-report.md','status':status['overall_status'],'master_sha256':master},indent=2))
