#!/usr/bin/env python3
"""Original deterministic ambient score and subtle mechanism cues; no sampled assets.
Produces one final stereo mix from the unchanged clean narration. All audio stages
are measured; objective signal checks do not establish auditory naturalness.
"""
from pathlib import Path
import hashlib,json,subprocess,sys,math
import numpy as np
import scipy
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent
EVIDENCE=ROOT/'source/evidence'; EVIDENCE.mkdir(exist_ok=True)
SR=48000
config=json.loads((OUT/'events-config.json').read_text())
EXPECTED=config['narration_sha256']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(ROOT/'narration.wav')==EXPECTED
TIMING=json.loads((ROOT/'source/timing.json').read_text())
assert TIMING['narration_sha256']==EXPECTED
TIMING_HASH=sha(ROOT/'source/timing.json')
DURATION=math.ceil(TIMING['duration']*60)/60
N=round(DURATION*SR)
sr,raw=wavfile.read(ROOT/'narration.wav');assert sr==SR
speech=raw.astype(np.float64)/np.iinfo(raw.dtype).max
assert speech.ndim==1
speech=np.pad(speech,(0,N-len(speech)))
t=np.arange(N,dtype=np.float64)/SR
music=np.zeros((N,2),dtype=np.float64)
# Original sustained B-minor-add9 voicing with slow independent amplitude motion.
# Sine partials are deliberately soft, with no percussion or recognizable melody.
frequencies=[123.470825,146.832384,184.997211,277.182631]
for k,f in enumerate(frequencies):
    swell=.68+.32*np.sin(2*np.pi*(.017+.006*k)*t+.74*k)**2
    for channel in range(2):
        music[:,channel]+=.00135*swell*np.sin(2*np.pi*f*t+.13*channel*(k+1)+.31*k)
envelope=gaussian_filter1d(maximum_filter1d(np.abs(speech),size=2401),sigma=1800)
duck=1-.55*np.clip(envelope/.10,0,1)
fade=np.minimum(1,t/.65)*np.minimum(1,np.maximum(0,DURATION-t)/.80)
music*= (duck*fade)[:,None]
fx=np.zeros_like(music)
# Exact observed word anchors are configured only after final alignment freezes.
assert config['narration_sha256']==EXPECTED
marks=[]
for entry in config['events']:
    value=TIMING
    for key in entry['timing_path']:value=value[key]
    assert abs(float(value)-entry['time_seconds'])<1e-6
    marks.append((float(value),entry['purpose'],entry['frequency_hz']))
events=[]
for at,purpose,f in marks:
    length=round(.22*SR);u=np.arange(length)/SR
    amp=.0058*(np.sin(2*np.pi*f*u)+.13*np.sin(2*np.pi*2*f*u))*np.exp(-u*24)*(1-np.exp(-u*190))
    j=round(at*SR)
    fx[j:j+length,:]+=amp[:,None]*np.array([[.92,1.0]])
    events.append({'time_seconds':at,'purpose':purpose,'frequency_hz':f,'duration_seconds':.22})
premix=speech[:,None]+music+fx
assert np.max(np.abs(premix))<1.0
# All raw PCM is sent over stdin. There are no temporary background/effect/premix WAVs.
payload=np.asarray(premix,dtype='<f4').tobytes()
base=['ffmpeg','-hide_banner','-nostdin','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0']
records=[]
def run(cmd,input_bytes=None):
    r=subprocess.run(cmd,input=input_bytes,capture_output=True)
    records.append({'command':cmd,'exit_code':r.returncode,'stderr':r.stderr.decode(errors='replace')})
    if r.returncode:raise RuntimeError(records[-1]['stderr'])
    return r

def loudjson(stderr):
    s=stderr.decode(errors='replace');return json.JSONDecoder().raw_decode(s[s.rfind('{'):])[0]
first=run(base+['-af','loudnorm=I=-14:TP=-1.8:LRA=7:print_format=json','-f','null','-'],payload)
m=loudjson(first.stderr)
filter_text=f"loudnorm=I=-14:TP=-1.8:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=json"
second=run(base+['-y','-af',filter_text,'-ar',str(SR),'-c:a','pcm_s16le',str(ROOT/'mix.wav')],payload)
final=run(['ffmpeg','-hide_banner','-nostdin','-i',str(ROOT/'mix.wav'),'-af','loudnorm=I=-14:TP=-1:LRA=7:print_format=json','-f','null','-'])
fm=loudjson(final.stderr)
# Verify continuity and peak directly on the produced PCM mix.
fs,mixraw=wavfile.read(ROOT/'mix.wav');assert fs==SR and mixraw.shape==(N,2)
mix=mixraw.astype(np.float64)/32768
assert np.isfinite(mix).all() and not np.any(np.abs(mixraw.astype(np.int32))>=32767)
# Global source-component peak comparison; a common mastering operation is used.
def db(x):return float(20*np.log10(max(float(x),1e-12)))
peak_speech=float(np.max(np.abs(speech)));peak_music=float(np.max(np.abs(music)))
# 100ms component-RMS comparison only when the clean narration is actually active.
win=4800;separation=[]
for j in range(0,N-win+1,win):
    s=float(np.sqrt(np.mean(speech[j:j+win]**2)));b=float(np.sqrt(np.mean(music[j:j+win]**2)))
    if db(s)>-30:separation.append(db(s)-db(b))
metrics={
 'source_timing_sha256':TIMING_HASH,'source_narration_sha256':EXPECTED,'source_narration_unchanged':sha(ROOT/'narration.wav')==EXPECTED,
 'sample_rate':SR,'channels':2,'duration_seconds':DURATION,'sample_count':N,
 'mix_format':'PCM16 WAV','mix_sha256':sha(ROOT/'mix.wav'),
 'generation':'Python/NumPy original deterministic B-minor-add9 sine partials and gentle two-partial initialization cues; no samples or stock audio; distinct score from prior lesson',
 'music_frequencies_hz':frequencies,'ducking':'55% attenuation at local speech envelope >= 0.10; Gaussian-smoothed envelope',
 'premix_narration_peak_dbfs':db(peak_speech),'premix_music_peak_dbfs':db(peak_music),
 'music_peak_below_narration_peak_db':db(peak_speech)-db(peak_music),
 'active_100ms_narration_vs_music_rms_min_db':min(separation),
 'effects_peak_dbfs':db(np.max(np.abs(fx))),
 'final_pcm_peak_dbfs':db(np.max(np.abs(mix))), 'clipped_samples':0,
 'largest_adjacent_sample_step':float(np.max(np.abs(np.diff(mix,axis=0)))),
 'music_largest_adjacent_sample_step':float(np.max(np.abs(np.diff(music,axis=0)))),
 'scene_boundary_sample_steps':[{'time_seconds':row['start'],'max_absolute_step':float(np.max(np.abs(mix[round(row['start']*SR)]-mix[round(row['start']*SR)-1])))} for row in TIMING['scenes'][1:]],
 'continuity_scope':'One continuous generated bed; smooth per-effect attack/decay; measured signal steps at edit boundaries. No listening review is inferred.',
 'final_integrated_lufs':float(fm['input_i']),'final_true_peak_dbtp':float(fm['input_tp']),
 'final_loudness_range_lu':float(fm['input_lra']),
 'target_integrated_lufs':-14,'target_true_peak_dbtp_max':-1.7,'normalization_true_peak_target_dbtp':-1.8,'encoded_AAC_true_peak_max':-1,
 'loudness_within_half_lu':abs(float(fm['input_i'])+14)<=.5,
 'true_peak_pass':float(fm['input_tp'])<=-1.7,
 'software':{'python':sys.version.split()[0],'numpy':np.__version__,'scipy':scipy.__version__,'ffmpeg':subprocess.check_output(['ffmpeg','-version'],text=True).splitlines()[0]},
 'software_licenses':{'Python':'PSF-2.0','NumPy':'BSD-3-Clause','SciPy':'BSD-3-Clause','FFmpeg_installed_build':'GPL-2.0-or-later build with libx264; inspect ffmpeg -L'},
 'listening_review':'NOT PERFORMED. Signal, loudness and waveform continuity checks do not establish naturalness, pronunciation or subjective mix quality.',
 'encoded_AAC_measurement':'Pending final MP4 mux; repeat measurement on the actual encoded audio stream.'
}
assert metrics['music_peak_below_narration_peak_db']>=18
assert metrics['active_100ms_narration_vs_music_rms_min_db']>=18
assert metrics['true_peak_pass']
assert metrics['loudness_within_half_lu']
assert sha(ROOT/'source/timing.json')==TIMING_HASH
assert sha(ROOT/'narration.wav')==EXPECTED
(EVIDENCE/'audio-mix-metrics.json').write_text(json.dumps(metrics,indent=2)+'\n')
(EVIDENCE/'audio-commands.json').write_text(json.dumps(records,indent=2)+'\n')
(OUT/'sound-events.json').write_text(json.dumps(events,indent=2)+'\n')
(OUT/'requirements.txt').write_text('numpy=='+np.__version__+'\nscipy=='+scipy.__version__+'\n')
(OUT/'loudness-first-pass.json').write_text(json.dumps(m,indent=2)+'\n')
(OUT/'loudness-second-pass.json').write_text(json.dumps(loudjson(second.stderr),indent=2)+'\n')
(OUT/'loudness-final-measurement.json').write_text(json.dumps(fm,indent=2)+'\n')
print(json.dumps(metrics,indent=2))
