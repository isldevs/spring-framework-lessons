#!/usr/bin/env python3
"""Mux the actual H.264 render and original soundtrack; retain exact evidence."""
from pathlib import Path
import hashlib,json,math,subprocess
R=Path(__file__).resolve().parents[1];E=R/'source/evidence'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
timing=json.loads((R/'source/timing.json').read_text())
assert sha(R/'narration.wav')==timing['narration_sha256']
duration=math.ceil(timing['duration']*60)/60
inputs={n:sha(R/n) for n in ['video-silent.mp4','mix.wav','narration.wav']}
cmd=['ffmpeg','-y','-v','error','-i',str(R/'video-silent.mp4'),'-i',str(R/'mix.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-af','volume=-0.3dB','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t',str(duration),'-movflags','+faststart',str(R/'video.mp4')]
p=subprocess.run(cmd,capture_output=True)
(E/'final-mux.stdout.txt').write_bytes(p.stdout);(E/'final-mux.stderr.txt').write_bytes(p.stderr)
record={'command':cmd,'exit_code':p.returncode,'input_sha256':inputs,'duration_setting':duration,'aac_headroom_correction_db':-0.3,'correction_reason':'First encoded AAC measured -0.97dBTP versus <=-1 target; original source WAV remains unchanged. Recheck actual final encoded stream.'}
assert p.returncode==0 and not p.stderr,record
for n,digest in inputs.items():assert sha(R/n)==digest,n
record['video_sha256']=sha(R/'video.mp4');record['bytes']=(R/'video.mp4').stat().st_size
(E/'final-mux.command.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
