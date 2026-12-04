"""Independent scene6 ASR word-window refinement; not uniform estimated timing."""
from pathlib import Path
import hashlib,json,os,re
os.environ['HF_HUB_OFFLINE']='1'
os.environ['HF_HUB_DISABLE_XET']='1'
import numpy as np,soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
from huggingface_hub import snapshot_download
R=Path(__file__).resolve().parent
pin=json.loads((R/'asr-model.json').read_text())
snapshot=snapshot_download(pin['repo_id'],revision=pin['revision'],cache_dir=str(R/'models/asr'),allow_patterns=list(pin['files']))
model=WhisperModel(snapshot,device='cpu',compute_type='int8',cpu_threads=4)
clip=R/'segments/06.wav';audio,sr=sf.read(clip);timing=json.loads((R.parent/'timing.json').read_text());phrase=timing['phrases'][5]
assert abs(len(audio)/sr-(phrase['end']-phrase['start']))<1e-6
segments,info=model.transcribe(resample_poly(audio,16000,sr).astype(np.float32),language='en',beam_size=5,word_timestamps=True,vad_filter=False)
out=[{'start':s.start,'end':s.end,'text':s.text,'avg_logprob':s.avg_logprob,'words':[{'word':w.word,'start':w.start,'end':w.end,'probability':w.probability} for w in s.words]} for s in segments]
data={'method':'Independent unprompted small.en ASR on exact saved scene6 audio; raw full-narration ASR and WER remain unchanged.','scene':6,'sample_rate':sr,'clip_samples':len(audio),'clip_sha256':hashlib.sha256(clip.read_bytes()).hexdigest(),'narration_sha256':hashlib.sha256((R.parent.parent/'narration.wav').read_bytes()).hexdigest(),'absolute_offset':phrase['start'],'segments':out,'language':info.language}
(R/'asr-scene6.json').write_text(json.dumps(data,indent=2)+'\n');print(json.dumps(data,indent=2))
