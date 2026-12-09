#!/usr/bin/env python3
"""Write the current lesson report only from executed, hash-bound evidence."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1]
def read(n):return json.loads((R/n).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
q=read('qa/qa-summary.json');browser=read('qa/browser-player-check.json');j=read('source/evidence/java-verification-result.json');t=read('source/timing.json')
asr=read('source/voice/asr-summary.json');voice=read('source/voice/voice-provenance.json');sig=read('source/voice/qa-metrics.json');mix=read('source/evidence/audio-mix-metrics.json')
pre=read('source/evidence/layout-preflight.json');review=read('qa/visual-review.json');env=read('source/evidence/production-preflight.json');venv=read('source/voice/current-environment-check.json')
framework=read('source/evidence/java-framework-source-provenance.json');official=read('source/evidence/java-doc-official-documentation.json');maps=read('source/voice/alignment-mappings.json')
docclaims=read('source/evidence/java-doc-claims.json');snippets=read('source/evidence/java-framework-source-claims.json');script=read('source/script-input.json')
master=sha(R/'video.mp4');wav=sha(R/'narration.wav')
assert master==q['video_sha256']==browser['download']['sha256']==review['master_sha256']
assert wav==t['narration_sha256']==voice['narration_sha256']==asr['narration_sha256']
for name,digest in q['validated_file_sha256'].items():assert sha(R/name)==digest,name
for item in review['reviewed_images']:assert sha(R/item['path'])==item['sha256']
assert (j['tests_found'],j['tests_failed'],j['tests_skipped'],j['application_exit'])==(3,0,0,0)
assert j['annotation_namespace']=='jakarta.annotation.PostConstruct' and all(j['verified_semantics'].values())
assert script['phrases']==[p['text'] for p in t['phrases']]
v=q['video_stream'];a=q['audio_stream'];words=sum(len(p['text'].split()) for p in t['phrases']);minimum=min(c['end']-c['start'] for c in t['captions']);artifacts=framework['artifacts'];source_count=sum(len(x['sources']) for x in artifacts)
proof='\n'.join(j['proof_lines']);demo='\n'.join(j['application_output_lines']);invalid=j['invalid_configuration']
rows='\n'.join(f"| {s['stage']} | {str(s['dependency_present']).lower()} | {str(s['validated']).lower()} |" for s in j['states'])
status={'topic':'@PostConstruct','theme':'Bean Lifecycle','approved_publication_date':'2026-12-02','proposed_publish_time':'19:00 Asia/Phnom_Penh','overall_status':'MEDIA GENERATED AND VERIFIED; MANUAL VOICE APPROVAL PENDING','technical_verification':'PASS:3JUnit tests (2contextcases plus plainnewcontrol),standalonePostConstructDemo','objective_media_qa':'PASS:actualencodedmeasurementsandhash-boundvisualreview','perceptual_voice_acceptance':'Manual approval pending; actual listening unavailable as permitted by section5. No naturalness/pronunciation/perceived-age approval claimed.','video_sha256':master,'duration':q['duration'],'frames':q['frames'],'dimensions':[1080,1920],'fps':60,'video_codec':'h264','pixel_format':v['pix_fmt'],'color':'Rec.709 SDR;bt709 primaries/transfer/matrix,limited range','audio_codec':'aac','audio_sample_rate':48000,'audio_channels':2,'social_upload_schedule_publish':'NOT PERFORMED','live_preview_page':'Prepared locally,NOT DEPLOYED','curriculum_document':'78_WEEK_OVERVIEW.md absent from searched workspace/history/complete remote tree. No curriculum created or altered; supplied locked topic/date preserved.'}
report=f'''# Verification report — @PostConstruct

**Actual narrated MP4 generated; Java, objective media and bounded visual checks passed. Manual voice-quality approval remains pending.** The latest brief explicitly permits reporting unavailable listening. No auditory naturalness, terminology-pronunciation, rhythm or younger-to-middle-adult perceived-age approval is claimed. No social upload, scheduling or live-player deployment occurred.

Locked topic **@PostConstruct**, theme **Bean Lifecycle**, publication **2026-12-02**, proposed **19:00 Asia/Phnom_Penh (12:00 UTC)**. These remain unchanged despite production on2026-12-09. 78_WEEK_OVERVIEW.md was absent from hidden/ignored workspace paths, available Git history and complete7040-entry remote master tree at0fee0145d6d09b6336297569d0695356b59a5975 (truncated=false); connected retrieval404. No curriculum document was invented or modified. The supplied locked topic/date govern this lesson. Evidence: source/evidence/curriculum-local-check.json and curriculum-remote-check.json.

## Real Java/Spring verification

**3 JUnit tests passed,0failures/skips**: two context cases plus a plain-construction control. Standalone PostConstructDemo passed. Main/test compilation, JUnit and demo all exited0. Actual stderr is empty under the recorded logging configuration. JUnit sets JUL toSEVERE to suppress the expected refresh warning for its deliberate invalid context; the actual thrown exception and nested cause are retained in full, not hidden or fabricated. No claim that Spring never logs warnings is made.

Pinned Spring/spring-test6.2.11, Jakarta AnnotationsAPI**2.1.1**, JUnit Jupiter5.12.2/platform1.12.2, Micrometer1.15.4, ECJ3.40.0. Java17-target compilation executes on captured OpenJDK21.0.13 runtime. No fullJDK/javac/Maven/Boot build is claimed. All{len(j['source_sha256'])}executed Java source hashes remain checked;12published dependency checksums freshly verified and29license records retained. Frozen script-input status describes preparation, while genuine execution records establish the later pass.

AppConfig imports the @Component PaymentClient and supplies Settings plus Trace. AnnotationConfigApplicationContext registers AppConfig, refreshes, retrieves/uses PaymentClient and closes. The target's illustrated business dependency uses @Autowired setSettings. Trace is constructor-supplied instrumentation: **this example does not imply all dependency injection happens after construction**.

PaymentClient has **jakarta.annotation.PostConstruct** on its no-argument void validate method. Spring's annotation processor invokes it after setter population. The method reads the injected endpoint, parses a URI, requires https and a host, then sets the application's validated flag. This flag belongs to this demo, not a universal Spring internal state. No endpoint connection or real payment occurs.

| Observed stage | Settings present | Demo validated flag |
| --- | --- | --- |
{rows}

Actual JUnit proof:

```text
{proof}
```

Actual standalone output:

```text
{demo}
```

The valid callback runs once for this target singleton; repeated lookup returns the same ready reference without repeating it. Invalid http configuration genuinely produces **{invalid['exception']}**, root cause **{invalid['root_cause']}**, message **{invalid['root_message']}**; the failed context is inactive. The actual stack is source/evidence/{invalid['stacktrace_file']}, SHA`{invalid['stacktrace_sha256']}`.

The unrelated @Lazy bean has0creations during this target callback and1after its own lookup, demonstrating that **@PostConstruct is per-bean initialization, not an all-application-beans-ready event**. The plain-new control leaves Settings absent and callback count0; an annotation alone does not trigger Spring processing on arbitrary Java objects. These controls run in the same test process/classpath; no separate Spring-free-classpath test is claimed.

Do not assume transactional proxy advice is active inside this callback. That boundary is supported by official documentation and normal-path source inspection, not by a transaction test. Proxy behavior, every Aware callback, every lifecycle stage, destruction and a full business/security configuration audit are outside this example. Constructor DI happens during construction; only the illustrated Settings dependency uses setter injection.

Official evidence: **{len(official)}freshHTTP200pages**, **{len(docclaims['claims'])}bounded claims**, **{len(artifacts)}exact6.2.11source artifacts**, **{source_count}extracted files** and **{len(snippets['snippets'])}line-indexed excerpts**. Exact CommonAnnotationBeanPostProcessor / InitDestroyAnnotationBeanPostProcessor recognition/invocation, normal population→initializeBean path and default annotation infrastructure registration are inspected. @PostConstruct executes in the before-initialization processor phase in this normal path, not after every processor. Unversioned current-reference pages are distinguished from exact6.2.11Javadoc/source and Jakarta2.1API. Published source-JAR hashes and exact excerpts are retained in source/evidence/java-doc-* and java-framework-source-*.

## Actual encoded export

- File output/week-03/day-03/video.mp4: **{q['video_bytes']:,}bytes**, **{q['duration']:.6f}s**, **1080×1920**, **60FPS**, **{q['frames']}frames**.
- H.264/libx264, **{v['pix_fmt']}**, limited-rangeRec.709SDR. Actual FFprobe matrix/primaries/transfer are bt709. Source RGB explicitly converts to BT709limited; no HDR claim.
- AAC-LC, **48000Hz stereo**, configured192kbps. Video{v['duration']}s/audio{a['duration']}s. Fast-start moov precedes mdat.
- Full decode exit0/empty errors; all{q['frame_timestamps_checked']}video timestamps and{q['audio_packet_timestamps_checked']}AAC packet timestamps continuous.0black intervals.
- Actual encoded AAC: **{q['loudness']['input_i']}LUFS**, **{q['loudness']['input_tp']}dBTP**, LRA{q['loudness']['input_lra']}. These are input measurements of the real final stream, not hypothetical loudnorm output values.
- Master SHA-256: `{master}`.

60FPS was practical with cached static Pillow layers and direct streaming rather than a large frame-image sequence. Mux uses−0.2dB AAC headroom without changing the clean source narration. Exact commands, frozen inputs, decoder/FFprobe/PTS/loudness results and hashes are retained.

## Fresh narration, alignment and listening limitation

Local Kokorov1.0 ONNX, male **80%am_puck/20%am_fenrir**, inference speed **1.02**. Seven coherent fresh utterances, ordinary joins0.08s. Whole utterances3/4 were shortened after an actual43.410292s trial to remove redundant wording while retaining the mechanism. Whole utterance5 was then regenerated to improve caption readability after the39.105208s candidate had a0.91225s four-word cue. A39.257042s candidate was also superseded because raw ASR recognized Other beings instead of Other beans; that semantic substitution was not silently mapped. The final whole-application qualification avoids that ambiguity. The other four fresh segment recordings remain unchanged; superseded trial logs/hashes are labeled. No old-lesson audio, isolated-word splice, pitch shift, artificial slowdown or duration-filling padding is used.

Final narration **{t['duration']:.9f}s**, **{words}whitespace words**,48kHzmonoPCM24; SHA`{wav}`. Public narration-script.md is exported from the final hash-guarded WAV/timing, not an earlier trial. Source peak{sig['peak_dbfs']:.6f}dBFS,0clipped samples,−60dB threshold onset{sig['speech_above_minus60db_onset_s']:.9f}s. Speech is placed at timeline0 without an intentional introduction gap. Waveform onset thresholds are not claimed as digital-silence duration; a zero first sample alone does not establish audible delay.

Raw unprompted local small.en ASR: **{asr['reference_words']}reference/{asr['asr_words']}recognized normalized tokens**, **{asr['edit_distance']}edits**, **{asr['normalized_word_error_rate']*100:.4f}%rawWER**. **{len(maps)}documented mappings** preserve original observed word windows, raw transcript and score. Repeated compounds use their actual observed-token indices rather than a uniqueness assumption. Exact spelling/case for technical captions comes from the verified literal synthesis script, with mappings disclosed. No perfect independent transcription is claimed when rawWER is nonzero.

Final **{len(t['captions'])}caption cues**,3–7words each, minimum **{minimum:.6f}s**, match the literal final script and have no overlaps. Alignment uses actual recognized word windows and exact sample-derived utterance boundaries; no evenly divided estimated timing. The hook is in its separate caption region from timeline0; the complete cover headline is not substituted for different spoken words. Source/timing.json and source/voice retain ASR/alignment edits, source-edge clamping and raw evidence.

The actual fresh hook was forwarded through the available audio interface; the model view returned **[omitted 1 audio items ...]**. This did not expose listenable audio to this review; actual listening was unavailable. **Voice naturalness, pronunciation, rhythm, perceived age and subjective mix quality require manual approval.** ASR, G2P, pitch, waveform/silence checks and successful playback are not listening acceptance. The latest brief permits this clearly pending review; no inferior TTS was substituted.

## Thumbnail, animation, captions and mobile review

Cover uses Inter900 white#FFFFFF on navy#090F20. Complete headline **When Does / @PostConstruct / Actually Run?**, with only **@PostConstruct** on blue#0866FF,radius20,padding18/8. Actual measured sizes, axis settings, positions and font hashes are in thumbnail-style.json. All words are visible from sourceframe0, with an independent exact-hook cue below. Sourceframe0 exactly equals cover before lossy encoding.

{q['source_layout']['opening_headline_stable_samples']}headline samples remain stable0–1s; meaningful technical motion begins1/60s with{q['source_layout']['opening_technical_unique_states']}unique sampled states. The1–2s transition connects the same bean to the explanation with no black or silent title-card introduction. Actual decoded first-frame.png has **SSIM{q['cover_first_frame_ssim']:.6f}** against cover (threshold.95); normal H264 differences are allowed and decoded pixel identity is not claimed. Actual opening samples, feed/profile crops, mobile preview and cover comparison are retained.

Seven scenes carry PaymentClient through construction with Settings absent, setter injection, Jakarta callback configuration validation, genuine invalid/valid outcomes, per-bean/transaction qualifications, actual JUnit proof and a progressive concrete recap before Thanks. The simplified drawing shows this example's normal path, not all Spring internals. Narrative edit timings are aligned to speech, not Java runtime/performance measurements.

Caption style: Inter700/52px, white, blackRGBA209≈82%,r12,padding26/14,dynamic textbbox-measured width≤840,max2lines,center540/1380. Pillow RGBA alpha compositing implements the actual panels. Critical content lies within90..990/250..1520 above a dedicated caption band. Renderer preflight:{pre['samples']}states/{pre['unique_text_bounds']}unique textbounds; independent check:{q['source_layout']['sampled_source_states']}states/{q['source_layout']['unique_text_bounds']}textbounds/{q['source_layout']['unique_shape_bounds']}shapes/{q['source_layout']['caption_layout_samples']}captionlayouts,0unsafe/overlap violations. These sampled programmatic checks do not establish every-frame human inspection.

Completed recap holds **{t['recap_hold_start']:.6f}–{t['recap_hold_end']:.6f}s**, then spoken Thanks.120decoded holdframes checked at110×196 have maxmeanRGBdifference{q['recap_hold']['max_mean_rgb_difference']:.6f}. Storyboard and render source record the concrete configuration/constructor/setter/callback/lookup-use path.

Root inspected{len(review['reviewed_images'])}hash-bound images: cover and decoded opening/transition/scene samples, native constructor/injection/callback/outcome/proof/recap frames, ending, small-feed/profile crops and actual mobile browser screenshot. No every-frame manual watch, subjective listening or physical-phone acceptance is invented.

## Original soundtrack and functional playback

Original **E-major-add9** sine-partial bed and gentle initialization cues were generated with Python/NumPy, no sampled song or stock asset. Mix.wav measured{mix['final_integrated_lufs']:.2f}LUFS/{mix['final_true_peak_dbtp']:.2f}dBTP,0clipping. Musicpeak{mix['music_peak_below_narration_peak_db']:.2f}dB below narrationpeak; minimum active100msRMS separation{mix['active_100ms_narration_vs_music_rms_min_db']:.2f}dB. Smooth attacks/decays, ducking, fades and boundary PCM measurements support signal continuity, not auditory approval. Actual AAC metrics are independent and listed above.

Headless Chromium{browser['chromium'].split()[1]}/Playwright{browser['playwrightVersion']} at390×844 loaded metadata, played to{browser['playing']['currentTime']:.6f}s, sought2.2s and downloaded bytes matching the master SHA. It reported{browser['playing']['decodedFrames']}decoded/{browser['playing']['droppedFrames']}dropped frames in this short functional probe, not a smoothness benchmark, physical-phone or listening test.0pageerrors. Local QA server closed; phone-player page prepared locally, not deployed.

## Licenses, reproduction and manual publication

Production Python3.12.14PSF, Pillow{env['production_packages']['Pillow']}MIT-CMU, NumPy{env['production_packages']['numpy']}/SciPy{env['production_packages']['scipy']}BSD, FFmpeg/FFprobe7.1.5 GPL-enabled/libx264GPL/nativeAAC. Installed production licenses and hashes are retained. Voiceenv versions are distinct: NumPy{venv['versions']['numpy']}/SciPy{venv['versions']['scipy']}, kokoro-onnxMIT, KokoroApache2.0 model/styles, Whisper/faster-whisperMIT; exact locks, model/style/snapshot hashes and licenses retained. InterSILOFL1.1/DejaVu notices, Spring/MicrometerApache2.0, JakartaEPL-2.0 OR GPL-2.0 WITH Classpath-exception-2.0, JUnit/dependency notices, ECJEPL2.0 and OpenJDKlicense records preserved. Optional local browserQA uses NodeMIT/PlaywrightApache2.0/ChromiumBSD and third-party notices. No paid API, proprietary stock, copied creator portrait or sampled commercial music.

Six freshDec9official YouTube/Meta policy checks with bounded excerpts/hashes support the originality/disclosure/cover record. Owner must confirm voice listening approval, current native AI disclosure/account controls, opening-frame cover selection/crop, originality/reused-content eligibility and license conditions before manual publication. No automatic thumbnail selection or monetization approval is promised.

source/README.md and source/rebuild.sh retain exact Java tests, production generation code and final voice/alignment provenance. Venvs, models, node_modules, bytecode caches and symlinks are excluded. No old lessons/models were removed. source/report.py checks actual media/source/voice/image hashes before writing this report/status. source/deliver.py independently probes and fully decodes both platform copies, checks SHA equality, manifests and ZIPmembership/CRC/every-memberSHA. Actual packaging results are source/evidence/platform-copy-checks.json and ../day-03-delivery-audit.json. checksums.sha256 covers all delivered regular files except itself; archive hashes are separate. The handoff includes all five publishing fields directly in chat plus downloads. No social upload/scheduling/publication or live preview deployment.
'''
(R/'verification-report.md').write_text(report)
(R/'production-status.json').write_text(json.dumps(status,indent=2)+'\n')
print(json.dumps({'status':status['overall_status'],'master_sha256':master},indent=2))
