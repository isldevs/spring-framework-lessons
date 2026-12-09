#!/usr/bin/env python3
"""Extract actual native mechanism and opening-transition frames for bounded visual review."""
from pathlib import Path
import hashlib,json,subprocess
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[2];Q=R/'qa'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
t=json.loads((R/'source/timing.json').read_text());a=t['scene_cues_absolute'];master=sha(R/'video.mp4')
# These are narration-based edit sample positions, not Spring runtime timings.
samples=[
 ('constructor',a['construction']['constructor']+.35),
 ('setter',a['construction']['supplies']+.45),
 ('callback',a['callback']['configuration']+.25),
 ('invalid',a['outcomes']['fails']+.7),
 ('valid',min(a['outcomes']['continue']+.35,t['scenes'][3]['end']-.1)),
 ('junit-proof',min(a['proof']['outcomes']+.35,a['proof']['construct']-.1)),
 ('recap',t['recap_hold_start']+.7),
]
records=[]
def extract(at,purpose,path):
 cmd=['ffmpeg','-v','error','-ss',str(at),'-i',str(R/'video.mp4'),'-frames:v','1','-update','1','-y',str(path)]
 p=subprocess.run(cmd,capture_output=True);assert p.returncode==0 and not p.stderr,(purpose,p.stderr)
 records.append({'purpose':purpose,'seconds':at,'command':cmd,'exit_code':p.returncode,'stderr':p.stderr.decode(),'path':str(path.relative_to(R)),'sha256':sha(path)})
for name,at in samples:extract(at,name,Q/f'native-{name}.png')
contact=Image.new('RGB',(1080,2*516),'#090F20');d=ImageDraw.Draw(contact)
for i,(name,at) in enumerate(samples):
 x=i%4*270;y=i//4*516;contact.paste(Image.open(Q/f'native-{name}.png').convert('RGB').resize((270,480)),(x,y+36));d.text((x+10,y+10),f'{name}: {at:.3f}s',fill='white')
contact.save(Q/'native-mechanism-contact.png')
opening=Image.new('RGB',(1080,676),'#090F20');d=ImageDraw.Draw(opening)
for i,at in enumerate([1.25,1.5,1.75]):
 path=Q/f'opening-transition-{at}.png';extract(at,'encoded opening transition',path);opening.paste(Image.open(path).convert('RGB').resize((360,640)),(i*360,36));d.text((i*360+12,12),f'{at}s',fill='white')
opening.save(Q/'final-opening-transition-contact.png')
cuts=Image.new('RGB',(864,3*414),'#090F20')
for i in range(6):cuts.paste(Image.open(Q/f'final-cut-{i+1}.png').convert('RGB'),(i%2*432,i//2*414))
cuts.save(Q/'final-transition-contact.png')
assert sha(R/'video.mp4')==master
(Q/'native-frame-extractions.json').write_text(json.dumps({'master_sha256':master,'scope':'Actual encoded snapshots at recorded narration-based edit positions; not a full watch, runtime benchmark or auditory acceptance.','records':records},indent=2)+'\n')
print(json.dumps({'native_samples':len(samples),'opening_transition_samples':3,'master_sha256':master},indent=2))
