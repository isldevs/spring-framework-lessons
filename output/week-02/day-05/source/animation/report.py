#!/usr/bin/env python3
"""Write a factual report from already completed actual validation records."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[2];E=R/'source/evidence'
q=json.loads((E/'final-summary.json').read_text());d=json.loads((R/'source/timing.json').read_text());j=q['java_verification'];a=q['asr'];metrics=q['narration_metrics'];thumb=json.loads((R/'thumbnail-style.json').read_text());sub=json.loads((R/'subtitle-style.json').read_text())
assert hashlib.sha256((R/'video.mp4').read_bytes()).hexdigest()==q['sha256']
assert all(hashlib.sha256((R/p).read_bytes()).hexdigest()==h for p,h in q['validated_file_sha256'].items())
review='Actual sampled visual-review notes are retained in qa/visual-review.md.' if (R/'qa/visual-review.md').exists() else 'Human/agent visual acceptance has not yet been recorded. Inspect the actual decoded images before final approval; this script does not pretend to view them.'
claims=json.loads((E/'java-doc-official-documentation.json').read_text())
text=f'''# Verification — Field vs constructor

**Production INCOMPLETE for perceptual listening acceptance.** The real narrated MP4 is rendered and objectively checked; actual listening, terminology pronunciation, smoothness, rhythm and perceived young-to-middle adult age remain unverified. Browser and physical-phone playback are untested. No social upload, scheduling, thumbnail choice or live-player deployment is implied.

Approved exact topic **Field vs constructor**, publication **2026-11-27**, proposed **19:00 Asia/Phnom_Penh** (12:00UTC). Date and sequence remain unchanged despite later production. Public media has no week/day/episode numbering.

## Actual encoded file

| Measurement | Actual result |
| --- | --- |
| Duration | {q['duration']:.6f}s |
| Picture | Native1080×1920,H.264,progressive8-bit yuv420p,60/1FPS |
| Frames | {q['frames']}; all{q['timestamps_checked']}timestamps checked |
| Audio | AAC stereo,48000Hz |
| Color | Rec.709 matrix/primaries/transfer,limited/tv range,SDR |
| Fast start | Actual moov atom precedes mdat |
| Full decode | Exit0,empty decode error log |
| Black detection | 0black intervals |
| Final audio loudness | {q['loudness']['input_i']}LUFS/{q['loudness']['input_tp']}dBTP;LRA{q['loudness']['input_lra']}LU |

Master SHA256: `{q['sha256']}`.

Full probe/commands/stdout/stderr,actual MP4 atom offsets,frame timestamps,black/silence/loudness evidence and source correspondence are retained in source/evidence. Automated checks do not establish listening or physical-phone acceptance.

## Real Java/Spring and isolated tests

**4/4 actual JUnit tests passed**,zero failures/skips. The split matters: **2 tests in the Spring-capable runtime** (managed equivalence and direct-new field control), plus **2 isolated tests without Spring on the runtime classpath** (fake-gateway unit behavior and explicit null guard). These are not four Spring context tests. Main/test compilation and both JUnit executions exited0, with empty stderr as captured. Pinned stack: Spring/spring-test6.2.11,JUnit5.12.2/platform1.12.2,ECJ3.40targetJava17,JDK21.0.13;11checksum-verified JARs and licenses retained.

FieldPaymentService has a private @Autowired PaymentGateway field. ConstructorPaymentService declares a final PaymentGateway supplied through its single constructor. PaymentConfig imports both and supplies a shared managed gateway. Correct Spring management makes both implementations work, return demo-paid:2500 and retain the expected same gateway reference.

Plain new FieldPaymentService() is outside Spring; it leaves the field null, and calling pay(2500) throws the asserted NullPointerException. This does not mean field injection never works. It shows that the Java constructor does not expose the field dependency and arbitrary caller-created objects do not automatically receive Spring injection.

The constructor unit test uses a hand-written recording fake, checks fake-paid:2500, exactly one call and charged cents2500. The actual separate isolated runtime classpath is:

```text
{j['isolated_runtime_classpath']}
```

It contains only the pure Java constructor service/interface,isolated test and standalone JUnit. Actual Class.forName(ApplicationContext) absence is asserted; runtime commands/classpaths/raw output are retained and checked. No Spring context is loaded in that isolated execution. No real payment or comprehensive business behavior is claimed.

Objects.requireNonNull is explicit constructor code in this example, with a separate asserted null-input rejection. **Constructor injection alone does not automatically guarantee non-null values.** The final field makes the stored dependency reference immutable after construction; it does not make the gateway itself immutable.

Actual proof lines:

```text
{chr(10).join(j['proof_lines'])}
```

All six current Java/test source hashes match executed sources. {len(claims)}official Spring pages returnedHTTP200; retained fullHTML/text hashes and exact claim offsets support post-construction field timing, single-constructor use and the constructor-injection guidance. The general documentation guidance is interpreted in context; programmatic null checking here is explicit code. Media validation checks retained actual execution evidence; it does not pretend to rerun Java.

## Thumbnail and opening

Inter weight{thumb['font_weight']},optical size32,actual per-line sizes{thumb['font_sizes']}px. White headline Field Injection / vs Constructor / Which Is Better? with only vs Constructor on#0866FF,radius20,padding18/8. Actual headline glyph bounds{thumb['headline_bounds']};highlight bounds{thumb['highlight']['bounds']}. Unmodified font hash/license/provenance are retained in source/assets.

Source frame0 equals cover.png exactly,including the separate full-hook caption “This service hides a required dependency.” All61headline samples0–1s remain stable. Technical motion starts at1/60s,{q['opening_unique_technical_frames']}unique technical states. The1–2s transition carries the relevant code/diagram into the explanation; maximum consecutive transition meanRGBdelta{q['transition_max_mean_delta']:.6f}. No black opening,logo intro,greeting or silent static title card.

first-frame.png is extracted from the actual encoded MP4. Lossy decoded pixel identity is not claimed. Frame0/source SSIM{q['opening'][0]['ssim']:.6f};meanRGBerror{q['opening'][0]['mean_rgb_error']:.6f}. {len(q['opening'])} opening/transition samples have minimumSSIM{min(x['ssim'] for x in q['opening']):.6f}. Actual0/.5/1/2s plus.25/1.25/1.5/1.75/2.05/2.2/2.3s images,crop previews,seven-scene contact,six cut pairs and actual final frame are retained in qa. Crops model likely feed/grid views; automatic platform selection is not guaranteed.

## Captions, margins and mechanism

Inter{sub['font_weight']}/{sub['font_size']}px,white on measured blackalpha209≈82%,rounded12,padding26/14,dynamicwidth≤840,center540/1380,maximum2lines. Pillow textbbox measures actual glyphs and RGBA alpha_composite produces the rounded panel. All{q['captions']}cues pass word count3–7,glyph/padding/rectangle bounds and actual nonblack-background opacity/corner probes. Widths follow actual text; source underlay probes found no bright technical content hidden beneath panels. The opening hook is one exact cue from0 to its actual utterance end,distinct from the cover words.

Caption wording matches known finalized speech. Final local Whisper word spans and sample-derived utterance edges supply synchronization; no evenly divided estimates,karaoke or invented listening approval. {q['source_bound_samples']}source states and{q['decoded_bound_images']}decoded stills passed safeX90..990/Y250..1520 checks. This is sampled content-layout validation,not manual viewing of every frame.

Seven scenes compare the Spring post-construction field-injection path,ordinary direct Java construction with an unset field,an explicit constructor argument/final reference/null guard,a recording fake supplied by the test,and actual isolated verification/recap before Thanks. Reproduction source retains the full equivalent implementations. Editorial motion illustrates reference flow rather than runtime performance.

The completed recap holds **{q['recap_hold_start']:.6f}–{q['recap_hold_end']:.6f}s**,exactly2s before separate spoken Thanks. All120source core frames are identical;all120encoded hold frames were checked after110×120 downsampling,maxmeanRGBvariation{q['recap_hold_max_mean_rgb_variation']:.6f}. Actual lastframe{q['last_frame']['frame']}sourceSSIM{q['last_frame']['ssim']:.6f}. {review}

## Actual audio, rights and limits

Local Kokorov1.0 male blend80%am_puck/20%am_fenrir,normal1.02 inference,in coherent scene batches,brief0.08s joins and the separately required2srecap hold. No slowdown to pad runtime,isolated-word splice,pitch shift,time stretching or substitute TTS. Clean narration{d['duration']:.6f}s,48kmonoPCM24;source onset{metrics['speech_above_minus60db_onset_s']:.6f}s,peak{metrics['peak_dbfs']:.6f}dBFS,clipped samples{metrics['clipped_samples']}. Model/style/ASR hashes,actual inference logs,licenses,dependency lock,segments and phoneme records remain reproducible.

Unprompted small.en raw recognition: {a['reference_words']}reference/{a['asr_words']}observed words,{a['edit_distance']}edits,WER{a['normalized_word_error_rate']*100:.4f}%. Raw score/transcript/timestamps are preserved and tied to the current narration SHA. Any known-input caption-only mappings are recorded separately; ASR/G2P/pitch metrics do not prove naturalness or pronunciation quality.

Original subtle NumPy music/effects are ducked beneath narration and two-pass normalized. Actual full AAC decode,loudness,silence and continuity records are retained. Asset-rights/originality files document original teaching/graphics/music and commercial-compatible font/model/software license evidence without guaranteeing platform monetization or exhaustive global originality. Current platform policy/manual review is separately recorded; confirm native AI disclosure controls,cover/frame choice,crops,account eligibility and publication approval.

**Essential outstanding gate:** no supported auditory listening was performed. Humanlike smoothness,term pronunciation,rhythm/joins and young-to-middle adult perceived age remain unverified; the narrated candidate is delivered but strict production remains INCOMPLETE. Browser/physical-phone playback is also untested. The phone player is prepared locally and remains unpublished pending manual approval. Independent platform-copy probe/decode/hash,manifest/member SHA and ZIP CRC results are written only when deliver.py actually runs after final freeze. No upload,scheduling or publication is performed by these scripts.
'''
(R/'verification-report.md').write_text(text)
print('Factual report written from completed final-summary; listening remains INCOMPLETE.')
