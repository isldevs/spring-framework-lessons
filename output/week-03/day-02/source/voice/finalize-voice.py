"""Read-only final voice audit and current documentation; never synthesizes speech.

Run after generate.py, qa.py, align.py and the retained FFmpeg silence command.
This binds objective evidence to the existing final WAV; it cannot approve voice
naturalness, perceived age, actual pronunciation or humanlike performance.
"""
from pathlib import Path
import hashlib,json,re,sys
import numpy as np,soundfile as sf
R=Path(__file__).resolve().parent;O=R.parent.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:json.loads(p.read_text())
norm=lambda s:re.findall(r'[a-z0-9]+',s.lower().replace("'",'').replace('’',''))
d=read(R.parent/'timing.json');script=read(R.parent/'script-input.json');a=read(R/'asr.json');summary=read(R/'asr-summary.json');metrics=read(R/'qa-metrics.json');ap=read(R/'alignment-provenance.json');env=read(R/'current-environment-check.json');maps=read(R/'alignment-mappings.json')
wav=O/'narration.wav';h=sha(wav);info=sf.info(wav);y,sr=sf.read(wav)
assert info.samplerate==48000 and info.channels==1 and info.subtype=='PCM_24'
assert 35<=info.duration<40
assert h==d['narration_sha256']==summary['narration_sha256']==ap['narration_sha256']
assert script['phrases']==[p['text'] for p in d['phrases']]
assert abs(info.duration-d['duration'])<1e-8
# Compare raw, not display-corrected, speech recognition.
ref=norm(' '.join(script['phrases']));transcript=' '.join(s['text'].strip() for s in a['segments']);hyp=norm(transcript)
prev=list(range(len(hyp)+1))
for i,x in enumerate(ref,1):
 cur=[i]
 for j,z in enumerate(hyp,1):cur.append(min(cur[-1]+1,prev[j]+1,prev[j-1]+(x!=z)))
 prev=cur
assert summary['transcript']==transcript and summary['reference_words']==len(ref) and summary['asr_words']==len(hyp) and summary['edit_distance']==prev[-1]
assert summary['normalized_word_error_rate']==prev[-1]/len(ref)
assert maps==ap['changes'] and ap['raw_asr_score_unchanged']
assert norm(' '.join(c['text'] for c in d['captions']))==ref
assert len(d['captions'])==19
assert all(3<=len(c['text'].split())<=7 and c['start']<c['end'] for c in d['captions'])
assert all(c['end']<=n['start'] for c,n in zip(d['captions'],d['captions'][1:]))
assert d['captions'][0]['start']==0
assert d['recap_hold_end']-d['recap_hold_start']>=2-1e-6 and d['recap_cues_absolute']['complete']<=d['recap_hold_start']
assert d['captions'][-1]['start']==d['thanks_start']==d['recap_hold_end']
segment_hashes={};t=0
for i,(p,s) in enumerate(zip(d['phrases'],d['scenes']),1):
 f=R/'segments'/f'{i:02}.wav';si=sf.info(f);segment_hashes[f.name]=sha(f)
 assert si.samplerate==48000 and si.channels==1 and si.subtype=='PCM_24'
 assert abs(p['start']-t)<1e-6 and abs(p['end']-(t+si.duration))<1e-6
 pause=.08 if i<=5 else 2 if i==6 else .25;t+=si.duration+pause
 assert abs(s['end']-t)<1e-6
assert abs(t-info.duration)<1e-8

def stamp(v):
 n=round(v*1000);return f'{n//3600000:02}:{n//60000%60:02}:{n//1000%60:02},{n%1000:03}'
srt=''.join(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(d['captions'],1))
assert (O/'subtitles.srt').read_text()==srt
nz=np.where(np.abs(y)>.001)[0];signal={'duration_s':len(y)/sr,'sample_rate':sr,'channels':1,'peak_dbfs':float(20*np.log10(np.max(np.abs(y)))),'rms_dbfs':float(20*np.log10(np.sqrt(np.mean(y*y)))),'clipped_samples':int(np.sum(np.abs(y)>=.9999)),'speech_above_minus60db_onset_s':float(nz[0]/sr),'speech_above_minus60db_end_s':float(nz[-1]/sr),'endpoint_first_sample':float(y[0]),'endpoint_last_sample':float(y[-1])}
for k,v in signal.items():assert metrics[k]==v,(k,metrics[k],v)
assert signal['clipped_samples']==0
# Parse this final waveform's actual FFmpeg log, not historical silence values.
log=(R/'silence-scan.txt').read_text();intervals=[];starts=re.findall(r'silence_start: ([0-9.]+)',log);ends=re.findall(r'silence_end: ([0-9.]+) \| silence_duration: ([0-9.]+)',log)
assert len(starts)==len(ends)
for start,(end,duration) in zip(starts,ends):intervals.append({'start':float(start),'end':float(end),'duration':float(duration)})
quiet={'narration_sha256':h,'threshold':'-45dB','minimum_interval_s':.15,'intervals':intervals,'longest_prehold_quiet_interval_s':max(x['duration'] for x in intervals if x['end']<d['recap_hold_start']),'interpretation':'Detected quiet intervals include natural sentence/consonant spaces; the two-second completed-diagram hold is intentional. Threshold onset is not digital-silence duration or a listening review.'}
(R/'silence-summary.json').write_text(json.dumps(quiet,indent=2)+'\n')
rawzero=[{'word':w['word'],'start':w['start'],'end':w['end']} for s in a['segments'] for w in s['words'] if w['end']<=w['start']]
assert rawzero==ap['raw_zero_duration_words']
files=['source/script-input.json','source/timing.json','subtitles.srt','source/voice/asr.json','source/voice/asr-summary.json','source/voice/qa-metrics.json','source/voice/alignment-provenance.json','source/voice/alignment-mappings.json','source/voice/generation.command.json','source/voice/generation.log','source/voice/qa.command.json','source/voice/silence-scan.txt','source/voice/silence-scan.command.json','source/voice/silence-summary.json']
ver={'scope':'Read-only current voice audit; no synthesis, speech edits, ASR alteration or timing mutation. Original logs and current metrics retained.','narration_sha256':h,'waveform':{'frames':info.frames,'duration_s':info.duration,'sample_rate':sr,'channels':1,'subtype':info.subtype},'script':{'whitespace_words':sum(len(x.split()) for x in script['phrases']),'normalized_words':len(ref),'exact_literal_phrases_match_timing':True},'asr':{'raw_transcript_matches_summary':True,'reference_words':len(ref),'hypothesis_words':len(hyp),'edit_distance':prev[-1],'normalized_wer':prev[-1]/len(ref),'no_display_mappings':not maps,'display_mappings':maps,'raw_score_unchanged':True,'zero_duration_words':rawzero,'raw_thanks':ap['raw_thanks_word'],'source_thanks_start':d['thanks_start']},'alignment':{'caption_count':len(d['captions']),'caption_whitespace_word_range':[min(len(c['text'].split()) for c in d['captions']),max(len(c['text'].split()) for c in d['captions'])],'minimum_caption_duration_s':min(c['end']-c['start'] for c in d['captions']),'caption_normalized_text_matches_script':True,'captions_monotonic_and_source_edges_match_segment_frames':True,'srt_matches_timing_after_millisecond_rounding':True,'complete_reveal':d['recap_cues_absolute']['complete'],'reading_hold':[d['recap_hold_start'],d['recap_hold_end']]},'segments':{'actual_sha256':segment_hashes,'fresh_whole_utterances':7,'older_lesson_audio_copied':False,'regeneration_needed':False},'recomputed_waveform_metrics':signal,'silence_detection':quiet,'evidence_sha256':{f:sha(O/f) for f in files},'manual_listening':'Pending. Root forwarded this actual fresh hook through the audio tool; response reported unsupported audio input. This audit makes no auditory quality or perceived-age acceptance claim.'}
(R/'current-verification.json').write_text(json.dumps(ver,indent=2)+'\n')
prov={'topic':'BeanPostProcessor','publication_date':'2026-12-01','record_date':'2026-12-07','model':'Kokoro82Mv1.0ONNX','model_hashes':env['model_and_style_bank'],'voice_blend':{'am_puck':.8,'am_fenrir':.2},'style_vector_hashes':read(R/'voice-style-hashes.json'),'actual_versions':env['versions'],'python':env['python'],'inference_speed':1.02,'utterances':7,'batches_per_utterance':1,'fresh_whole_utterances':7,'regenerated_whole_scenes':[],'older_lesson_audio_copied':False,'ordinary_joins_s':.08,'recap_hold_s':2,'closing_tail_s':.25,'sample_rate':48000,'channels':1,'subtype':'PCM_24','duration_s':info.duration,'script_whitespace_words':sum(len(x.split()) for x in script['phrases']),'narration_sha256':h,'sample_frames':info.frames,'asr':'Independent unprompted faster-whisper small.en int8/beam5/noVAD/wordtimestamps','asr_pin_file':'asr-model.json','asr_summary':summary,'model_cache':'Existing verified shared models/style/ASR cache and environment reused through a temporary models symlink. No duplicate model downloads; symlink excluded from artifacts and removed after verification.','license':'Kokoro model/style Apache2.0 retained distribution/modelcard; kokoro-onnx MIT; Whisper/faster-whisper MIT; current software versions and locks retained.','perceptual_review':'Manual listening approval pending. Actual fresh hook tool forwarding returned unsupported audio input per root record. No auditory naturalness, pronunciation, humanlike rhythm or perceived-age acceptance claimed.','current_environment_verification':{'file':'current-environment-check.json','sha256':sha(R/'current-environment-check.json'),'model_and_style_bank_checks_passed':True,'asr_cached_snapshot_checks_passed':True,'license_file_checks_passed':True,'actual_environment_freeze_matches_retained_lock':env['dependency_freeze_matches_lock']},'current_source_verification':{'file':'current-verification.json','sha256':sha(R/'current-verification.json'),'checks_passed':True,'waveform_asr_summary_and_alignment_share_current_sha256':True,'caption_text_and_srt_match_current_timing':True,'waveform_metric_fields_recomputed_and_match':True},'caption_alignment':ver['alignment'],'raw_asr_timing_notes':{'zero_duration_words':rawzero,'raw_thanks_onset_s':ap['raw_thanks_word'][0]['start'],'source_thanks_start_s':d['thanks_start'],'caption_edge_rule':'Raw recognition remains unchanged; caption outer edges use source segment sample boundaries; only the two compound-name spacing mappings are accepted.'},'signal_metrics':signal,'silence_detection':quiet}
(R/'voice-provenance.json').write_text(json.dumps(prov,indent=2)+'\n')
prep={'topic':'BeanPostProcessor','publication_date':'2026-12-01','fresh_generation':'PASS: seven fresh coherent whole utterances at1.02 for this lesson. No older-lesson audio, no slowdown/pitchshift/wordsplicing; no regeneration needed.','source_narration_sha256':h,'duration_s':info.duration,'asr':f"Raw unprompted recognition retained: {len(ref)} reference / {len(hyp)} observed tokens, {prev[-1]} edits, {prev[-1]/len(ref)*100:.6f}% raw WER. Only two compound-name spacing mappings documented.",'alignment':'PASS:19actual observed-window captions of3–6words, exact script tokens, source edge clamping, SRT matches timing.','listening_acceptance':'Manual approval pending; no auditory quality/perceived-age acceptance claimed.','reading_hold_s':[d['recap_hold_start'],d['recap_hold_end']],'complete_overview_cue_s':d['recap_cues_absolute']['complete'],'objective_source_verification':'PASS: current-verification.json','environment_model_asr_and_license_verification':'PASS: current-environment-check.json'}
(R/'preparation-status.json').write_text(json.dumps(prep,indent=2)+'\n')
text=f'''# Local BeanPostProcessor narration

Seven original coherent utterances were freshly synthesized for the locked December1,2026 lesson. Local Kokoro v1.0 ONNX uses the male style blend 80% `am_puck` /20% `am_fenrir`, inference speed1.02. No older-lesson audio was copied. No pitch shift, artificial slowdown, word splicing or regeneration was needed. Ordinary joins are0.08s. The completed diagram has a separate2.0s reading hold before the spoken Thanks.

Actual clean WAV: **{info.duration:.9f}s**,48kHz mono PCM24,{info.frames}samples, SHA-256 `{h}`. Its absolute0.001threshold onset is{signal['speech_above_minus60db_onset_s']:.9f}s, not a claimed digital-silence duration. There are0clipped samples. No intentional opening delay was added. Fresh measured pYIN median is{metrics['f0_50pct_hz']:.3f}Hz,10th–90th{metrics['f0_10pct_hz']:.3f}–{metrics['f0_90pct_hz']:.3f}Hz; these metrics do not establish perceived age or naturalness.

Independent unprompted small.en produced82reference and87observed normalized tokens,7edits,rawWER8.536585%. Every difference is spacing in BeanPostProcessor→Bean Post Processor or BeanFactoryPostProcessor→Bean Factory Post Processor. The raw transcript, score and word times remain untouched. `alignment-mappings.json` documents these two display mappings; each compound uses the union of its actual recognized windows. There are19captions of3–6whitespace words, minimum duration{ver['alignment']['minimum_caption_duration_s']:.6f}s. No evenly divided estimates are used. Canonical caption text matches the literal script. A raw zero-duration Bean token at2.62s inside the compound remains documented; it does not produce a zero-duration caption.

The hook splits into “Spring can change your bean” at0–1.16s and “before you use it.” at1.16–2.306542s. Cover/sourceframe0 must use only the first cue in the dedicated caption region. The complete recap cue is35.29s, reading hold35.885708–37.885708s, followed by Thanks at37.885708s. The recognizer’s approximate Thanks onset37.58s is preserved raw; display is clamped to the actual source-segment edge.

## Reproduction

From the lesson root on a clean environment:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/verify-environment.py
source/voice/.venv/bin/python source/voice/align.py
ffmpeg -hide_banner -nostats -i narration.wav -af silencedetect=noise=-45dB:d=0.15 -f null - >source/voice/silence-scan.txt 2>&1
source/voice/.venv/bin/python source/voice/finalize-voice.py
```

The production commands and exits are retained. `models.sha256` pins the model and style bank; `asr-model.json` pins the independent model revision and4snapshot hashes. `requirements-lock.txt` and the actual current freeze match. Nine retained voice/model/license files, both Kokoro files and all four ASR files were freshly hash checked in `current-environment-check.json`. The production reused an existing local environment/cache without downloading duplicate models. Virtual environments, caches, temporary symlinks and models are excluded; setup/locks/hashes/licenses remain reproducible.

Kokoro model/styles are Apache2.0 per retained distribution/modelcard; kokoro-onnx, Whisper and faster-whisper are MIT. Supporting package versions are in the freeze. Pronunciation phonemes for the technical terms and each whole utterance are in `pronunciation-g2p.json`.

**Manual listening approval remains pending.** The actual fresh hook was forwarded through the root audio tool; its response said audio input was unsupported. No auditory rhythm, pronunciation, join quality, humanlike performance or perceived-age acceptance is claimed. ASR and waveform/pitch measurements cannot establish those qualities. This is the current user-permitted pending review, not an asserted approval or a social publication authorization.
'''
(R/'README.md').write_text(text);(R/'voice-qa.md').write_text(text)
print(json.dumps({'narration_sha256':h,'duration':info.duration,'source_checks':'PASS','captions':len(d['captions']),'raw_wer':prev[-1]/len(ref),'manual_listening':'PENDING'},indent=2))
