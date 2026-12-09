"""Read-only audit of this final waveform, ASR and source-derived edit windows.
No voice naturalness, actual pronunciation or perceived-age acceptance is inferred.
"""
from pathlib import Path
import hashlib,json,re,datetime
import numpy as np,soundfile as sf
R=Path(__file__).resolve().parent;O=R.parent.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:json.loads(p.read_text())
norm=lambda s:re.findall(r'[a-z0-9]+',s.lower().replace("'",'').replace('’',''))
d=read(R.parent/'timing.json');script=read(R.parent/'script-input.json');a=read(R/'asr.json');summary=read(R/'asr-summary.json');metrics=read(R/'qa-metrics.json');ap=read(R/'alignment-provenance.json');env=read(R/'current-environment-check.json');maps=read(R/'alignment-mappings.json')
wav=O/'narration.wav';h=sha(wav);info=sf.info(wav);y,sr=sf.read(wav)
assert (info.samplerate,info.channels,info.subtype)==(48000,1,'PCM_24')
assert 35<=info.duration<45
assert h==d['narration_sha256']==summary['narration_sha256']==ap['narration_sha256']
assert script['phrases']==[p['text'] for p in d['phrases']]
assert abs(info.duration-d['duration'])<1e-8
ref=norm(' '.join(script['phrases']));transcript=' '.join(s['text'].strip() for s in a['segments']);hyp=norm(transcript)
prev=list(range(len(hyp)+1))
for i,x in enumerate(ref,1):
 cur=[i]
 for j,z in enumerate(hyp,1):cur.append(min(cur[-1]+1,prev[j]+1,prev[j-1]+(x!=z)))
 prev=cur
assert summary['transcript']==transcript and summary['reference_words']==len(ref) and summary['asr_words']==len(hyp) and summary['edit_distance']==prev[-1]
assert summary['normalized_word_error_rate']==prev[-1]/len(ref)
assert maps==ap['changes'] and ap['raw_asr_score_unchanged']
# Index-aware orthographic-only mapping audit; never accept semantic substitutions.
mapped=list(hyp)
for mapping in sorted(maps,key=lambda x:x['observed_token_start'],reverse=True):
 start,end=mapping['observed_token_start'],mapping['observed_token_end_exclusive'];rs,re_=mapping['reference_token_start'],mapping['reference_token_end_exclusive']
 assert hyp[start:end]==mapping['observed'] and ref[rs:re_]==mapping['expected']
 assert ''.join(mapping['observed'])==''.join(mapping['expected'])
 mapped[start:end]=mapping['expected']
assert mapped==ref
invalid_window,valid_window=ap['outcome_word_windows']
assert invalid_window['token']=='invalid' and valid_window['token']=='valid'
assert valid_window['start']>invalid_window['end']
assert d['scene_cues_absolute']['outcomes']['invalid']==invalid_window['start']
assert d['scene_cues_absolute']['outcomes']['valid']==valid_window['start']
assert norm(' '.join(c['text'] for c in d['captions']))==ref
assert all(3<=len(c['text'].split())<=7 and c['start']<c['end'] for c in d['captions'])
assert all(c['end']<=n['start'] for c,n in zip(d['captions'],d['captions'][1:]))
assert d['captions'][0]['start']==0
assert d['recap_hold_end']-d['recap_hold_start']>=2-1e-6 and d['recap_cues_absolute']['complete']<=d['recap_hold_start']
assert d['captions'][-1]['start']==d['thanks_start']==d['recap_hold_end']
segment_hashes={};t=0
for i,(p,s) in enumerate(zip(d['phrases'],d['scenes']),1):
 f=R/'segments'/f'{i:02}.wav';si=sf.info(f);segment_hashes[f.name]=sha(f)
 assert (si.samplerate,si.channels,si.subtype)==(48000,1,'PCM_24')
 assert abs(p['start']-t)<1e-6 and abs(p['end']-(t+si.duration))<1e-6
 pause=.08 if i<=5 else 2 if i==6 else .25;t+=si.duration+pause
 assert abs(s['end']-t)<1e-6
assert abs(t-info.duration)<1e-8
trial_records={name:read(R/name/'record.json') for name in ['superseded-trial','superseded-intermediate','superseded-scene5-beings']}
initial=trial_records['superseded-trial']['segment_sha256'];intermediate=trial_records['superseded-intermediate']['segment_sha256'];rejected=trial_records['superseded-scene5-beings']['segment_sha256']
assert sorted(n for n,h0 in initial.items() if h0!=segment_hashes[n])==['03.wav','04.wav','05.wav']
assert sorted(n for n,h0 in rejected.items() if h0!=segment_hashes[n])==['05.wav']
assert segment_hashes['04.wav']==intermediate['04.wav']==rejected['04.wav']
trial_review={'records':{name:{'file':name+'/record.json','sha256':sha(R/name/'record.json'),'duration_s':item['duration_s'],'wav_sha256':item['wav_sha256'],'status':item['status']} for name,item in trial_records.items()},'cumulative_whole_scene_changes':[3,4,5],'only_latest_scene_changed':5,'other_four_initial_same_lesson_segments_unchanged':True,'scene4_same_as_previously_correctly_recognized_input':True,'semantic_beings_to_beans_mapping_accepted':False,'scope':'Historical trials are superseded; no duplicate older WAV or old-lesson audio is delivered. ASR ambiguity motivated wording changes, not a claimed auditory review.'}
(R/'superseded-trial-review.json').write_text(json.dumps(trial_review,indent=2)+'\n')

def stamp(v):
 n=round(v*1000);return f'{n//3600000:02}:{n//60000%60:02}:{n//1000%60:02},{n%1000:03}'
srt=''.join(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(d['captions'],1))
assert (O/'subtitles.srt').read_text()==srt
nz=np.where(np.abs(y)>.001)[0];signal={'duration_s':len(y)/sr,'sample_rate':sr,'channels':1,'peak_dbfs':float(20*np.log10(np.max(np.abs(y)))),'rms_dbfs':float(20*np.log10(np.sqrt(np.mean(y*y)))),'clipped_samples':int(np.sum(np.abs(y)>=.9999)),'speech_above_minus60db_onset_s':float(nz[0]/sr),'speech_above_minus60db_end_s':float(nz[-1]/sr),'endpoint_first_sample':float(y[0]),'endpoint_last_sample':float(y[-1])}
for k,v in signal.items():assert metrics[k]==v,(k,metrics[k],v)
assert signal['clipped_samples']==0
log=(R/'silence-scan.txt').read_text();intervals=[];starts=re.findall(r'silence_start: ([0-9.]+)',log);ends=re.findall(r'silence_end: ([0-9.]+) \| silence_duration: ([0-9.]+)',log)
assert len(starts)==len(ends)
for start,(end,duration) in zip(starts,ends):intervals.append({'start':float(start),'end':float(end),'duration':float(duration)})
quiet={'narration_sha256':h,'threshold':'-45dB','minimum_interval_s':.15,'intervals':intervals,'longest_prehold_quiet_interval_s':max([x['duration'] for x in intervals if x['end']<d['recap_hold_start']],default=0),'interpretation':'Threshold quiet intervals include natural phrase/consonant spaces. The completed-diagram2sreadinghold is intentional; threshold onset is not digital-silence duration or listening acceptance.'}
(R/'silence-summary.json').write_text(json.dumps(quiet,indent=2)+'\n')
rawzero=[{'word':w['word'],'start':w['start'],'end':w['end']} for s in a['segments'] for w in s['words'] if w['end']<=w['start']]
assert rawzero==ap['raw_zero_duration_words']
files=['source/script-input.json','source/timing.json','subtitles.srt','source/voice/asr.json','source/voice/asr-summary.json','source/voice/qa-metrics.json','source/voice/alignment-provenance.json','source/voice/alignment-mappings.json','source/voice/generation.command.json','source/voice/generation.log','source/voice/qa.command.json','source/voice/silence-scan.txt','source/voice/silence-scan.command.json','source/voice/silence-summary.json']
listen='Manual listening approval pending. Actual naturalness, terminology pronunciation, rhythm and perceived younger-to-middle-adult age are unverified; no auditory approval is claimed.'
probe=read(R/'audio-input-probe.json') if (R/'audio-input-probe.json').exists() else None
if probe:listen+=' Root audio-input probe record: '+str(probe.get('result',probe))
ver={'scope':'Current read-only source/WAV/ASR audit; no speech/timestamp mutation or subjective listening approval.','narration_sha256':h,'waveform':{'frames':info.frames,'duration_s':info.duration,'sample_rate':sr,'channels':1,'subtype':info.subtype},'script':{'whitespace_words':sum(len(x.split()) for x in script['phrases']),'normalized_words':len(ref),'exact_literal_phrases_match_timing':True},'asr':{'raw_transcript_matches_summary':True,'reference_words':len(ref),'hypothesis_words':len(hyp),'edit_distance':prev[-1],'normalized_wer':prev[-1]/len(ref),'no_display_mappings':not maps,'display_mappings':maps,'raw_score_unchanged':True,'indexed_spacing_maps_reconstruct_script':True,'only_identical_letter_boundary_maps':True,'valid_outcome_follows_actual_invalid_window':True,'outcome_word_windows':ap['outcome_word_windows'],'zero_duration_words':rawzero,'raw_thanks':ap['raw_thanks_word'],'source_thanks_start':d['thanks_start']},'alignment':{'caption_count':len(d['captions']),'caption_whitespace_word_range':[min(len(c['text'].split()) for c in d['captions']),max(len(c['text'].split()) for c in d['captions'])],'minimum_caption_duration_s':min(c['end']-c['start'] for c in d['captions']),'caption_normalized_text_matches_script':True,'captions_monotonic_and_source_edges_match_segment_frames':True,'srt_matches_timing_after_millisecond_rounding':True,'complete_reveal':d['recap_cues_absolute']['complete'],'reading_hold':[d['recap_hold_start'],d['recap_hold_end']]},'segments':{'actual_sha256':segment_hashes,'fresh_whole_utterances':7,'older_lesson_audio_copied':False,'regeneration_needed':bool(d.get('regenerated_scenes')),'regenerated_whole_scenes':d.get('regenerated_scenes',[])},'recomputed_waveform_metrics':signal,'silence_detection':quiet,'evidence_sha256':{f:sha(O/f) for f in files},'manual_listening':listen}
(R/'current-verification.json').write_text(json.dumps(ver,indent=2)+'\n')
prov={'topic':'@PostConstruct','publication_date':'2026-12-02','record_date':datetime.datetime.now(datetime.timezone.utc).date().isoformat(),'model':'Kokoro82Mv1.0ONNX','model_hashes':env['model_and_style_bank'],'voice_blend':{'am_puck':.8,'am_fenrir':.2},'style_vector_hashes':read(R/'voice-style-hashes.json'),'actual_versions':env['versions'],'python':env['python'],'inference_speed':1.02,'utterances':7,'batches_per_utterance':1,'fresh_whole_utterances':7,'regenerated_whole_scenes':d.get('regenerated_scenes',[]),'older_lesson_audio_copied':False,'ordinary_joins_s':.08,'recap_hold_s':2,'closing_tail_s':.25,'sample_rate':48000,'channels':1,'subtype':'PCM_24','duration_s':info.duration,'script_whitespace_words':sum(len(x.split()) for x in script['phrases']),'narration_sha256':h,'sample_frames':info.frames,'asr':'Independent unprompted faster-whisper small.en int8/beam5/noVAD/wordtimestamps','asr_pin_file':'asr-model.json','asr_summary':summary,'model_cache':'Existing verified shared model/style/ASR cache and environment reused through temporary models symlink. No duplicate model downloads; symlink excluded and removed after verification.','license':'Kokoro model/styles Apache2.0 per retained cards/distribution; kokoro-onnx/Whisper/faster-whisperMIT. Current versions, locks, model hashes and notices retained.','perceptual_review':listen,'current_environment_verification':{'file':'current-environment-check.json','sha256':sha(R/'current-environment-check.json'),'model_and_style_bank_checks_passed':True,'asr_cached_snapshot_checks_passed':True,'license_file_checks_passed':True,'actual_environment_freeze_matches_retained_lock':env['dependency_freeze_matches_lock']},'current_source_verification':{'file':'current-verification.json','sha256':sha(R/'current-verification.json'),'checks_passed':True,'waveform_asr_summary_and_alignment_share_current_sha256':True,'caption_text_and_srt_match_current_timing':True,'waveform_metric_fields_recomputed_and_match':True},'caption_alignment':ver['alignment'],'raw_asr_timing_notes':{'zero_duration_words':rawzero,'raw_thanks_onset_s':ap['raw_thanks_word'][0]['start'],'source_thanks_start_s':d['thanks_start'],'caption_edge_rule':'Raw ASR remains untouched. Canonical technical spellings use documented observed windows; caption outer edges follow exact source segment samples.'},'signal_metrics':signal,'silence_detection':quiet,'superseded_trial_review':{'file':'superseded-trial-review.json','sha256':sha(R/'superseded-trial-review.json'),'details':trial_review}}
(R/'voice-provenance.json').write_text(json.dumps(prov,indent=2)+'\n')
prep={'topic':'@PostConstruct','publication_date':'2026-12-02','fresh_generation':'PASS: seven fresh coherent whole utterances at1.02; no older-lesson audio, slowdown, pitchshift or isolated-word splice.','source_narration_sha256':h,'duration_s':info.duration,'asr':f'{len(ref)}reference/{len(hyp)}observed tokens,{prev[-1]}edits,{prev[-1]/len(ref)*100:.6f}%rawWER, unchanged.','alignment':f"PASS:{len(d['captions'])}observed-window3–7wordcues; exactscript/SRT and sampleedges; {len(maps)}documented mappings.",'listening_acceptance':listen,'reading_hold_s':[d['recap_hold_start'],d['recap_hold_end']],'complete_overview_cue_s':d['recap_cues_absolute']['complete'],'objective_source_verification':'PASS:current-verification.json','environment_verification':'PASS:current-environment-check.json'}
(R/'preparation-status.json').write_text(json.dumps(prep,indent=2)+'\n')
text=f'''# Local @PostConstruct narration

Seven original coherent utterances were freshly synthesized for the locked December2,2026 lesson. Kokorov1.0ONNX, male80%am_puck/20%am_fenrir, inference1.02. No older-lesson audio, pitchshift, artificialslowdown or isolated-word splicing. Regenerated whole scenes:{d.get('regenerated_scenes',[])}. Ordinary joins0.08s; completed-overview readinghold2s precedes Thanks.

Actual WAV **{info.duration:.9f}s**,48kHzmonoPCM24,{info.frames}samples,SHA `{h}`. Absolute0.001threshold onset{signal['speech_above_minus60db_onset_s']:.9f}s;0clips. This threshold is not a digital-silence or perceived-age measurement. Pitchmedian{metrics.get('f0_50pct_hz','unavailable')}Hz; pitch does not establish naturalness or age.

Independent unprompted small.en: {len(ref)}reference/{len(hyp)}recognized normalizedtokens,{prev[-1]}edits,{prev[-1]/len(ref)*100:.6f}%rawWER. {len(maps)}inspected display mappings in alignment-mappings.json retain actual observed windows. Raw transcript/times/score unchanged. {len(d['captions'])}captions contain3–7words, min{ver['alignment']['minimum_caption_duration_s']:.6f}s. Exact script tokens/SRT verified. No evenly divided estimated timing. Any raw zero-duration words or outro timestamp drift remains in alignment-provenance.json.

Hook caption starts at0. Cover/sourceframe0 must use the first caption text: **{d['captions'][0]['text']}**. Complete recap cue{d['recap_cues_absolute']['complete']:.6f}s; fullhold{d['recap_hold_start']:.6f}–{d['recap_hold_end']:.6f}s, then Thanks. These are speech/edit windows, not Spring performance timings.

## Revisions and orthographic boundary review

Initial43.410291667s candidate exceeded the preferred duration. Whole utterances3/4 were shortened, producing39.105208333s. Its0.91225s four-word caption motivated a whole utterance5 revision. The39.257041667s version was not accepted because raw ASR recognized Other beings instead of the intended Other beans; that semantic substitution was never silently mapped. The final whole-application sentence avoids that ambiguity. These are observed ASR/readability reasons, not claimed auditory judgments. Retained historical inputs/commands/ASR/hash records are clearly under superseded-*; their original in-progress wording remains historical rather than a current status.

Only whole scenes3/4/5 differ from the initial fresh same-lesson recordings; the other four initial segments remain unchanged. Since the rejected beings candidate only05.wav changed. The final04.wav hash is identical to the intermediate that correctly recognized Invalid. Final spacing-only maps join PostConstruct twice and in+valid into invalid once; joining observed letters exactly reconstructs the intended token. Raw timestamps/transcript/WER remain untouched. The invalid cue is15.70s and the genuine subsequent Valid configuration cue is19.02s, never the valid fragment inside the raw In valid split. Superseded-trial-review.json retains checked hashes and boundaries.

## Reproduce from lesson root

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/verify-environment.py
source/voice/.venv/bin/python source/voice/align.py
ffmpeg -hide_banner -nostats -i narration.wav -af silencedetect=noise=-45dB:d=0.15 -f null - >source/voice/silence-scan.txt 2>&1
source/voice/.venv/bin/python source/voice/finalize-voice.py
```

Production commands/exits retained. models.sha256 pins Kokoro/style bank; asr-model.json pins revision/four snapshot hashes. Both model files,4ASRfiles,9licensefiles and actualpipfreeze were freshly verified. Existing cached environment reused; modelbinary/cache/venv/symlink excluded. Model/stylesApache2.0; kokoro-onnx/Whisper/faster-whisperMIT; package locks/cards/notices preserved. Technical G2P phonemes are in pronunciation-g2p.json.

**{listen}** Automated ASR/G2P/pitch/waveform analysis, rendering and browser playback cannot establish auditory naturalness. No social publication authorization is inferred.
'''
(R/'README.md').write_text(text);(R/'voice-qa.md').write_text(text)
print(json.dumps({'narration_sha256':h,'duration':info.duration,'source_checks':'PASS','captions':len(d['captions']),'raw_wer':prev[-1]/len(ref),'manual_listening':'PENDING'},indent=2))
