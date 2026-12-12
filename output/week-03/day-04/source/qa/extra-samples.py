#!/usr/bin/env python3
"""Extract actual encoded mechanism/opening snapshots for bounded visual review."""
from pathlib import Path
import hashlib,json,subprocess
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[2];Q=R/'qa'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
t=json.loads((R/'source/timing.json').read_text());a=t['scene_cues_absolute'];master=sha(R/'video.mp4')

def cue(group,*names):
    assert group in a,('Actual final cue group missing',group)
    for name in names:
        if name in a[group]:return float(a[group][name])
    raise KeyError(('Actual observed cue missing',group,names))

def within(scene,at):
    s=t['scenes'][scene-1]
    return min(max(at,s['start']+.03),s['end']-.12)

# These are speech/edit positions sampled from the encoded video, never Java
# runtime measurements. Names/aliases refer to the final actual voice cues.
samples=[
 ('eager-callback',within(2,cue('create','check','configuration')+.45)),
 ('root-cause',within(3,cue('failure','throw','throws','exception')+.45)),
 ('wrapper',within(3,cue('failure','wrap','rootcause','root_cause')+.45)),
 ('failed-refresh',within(3,cue('failure','fails','starting','finish','context','refresh')+.4)),
 ('lazy-active',within(4,cue('lazy','active','running')+.35)),
 ('corrected-context',within(5,cue('corrected','initializes','singleton')+.35)),
 ('junit-proof',within(6,min(cue('proof','three','tests')+.45,cue('proof','rootcause','root_cause')-.1))),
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
    x=i%4*270;y=i//4*516;contact.paste(Image.open(Q/f'native-{name}.png').convert('RGB').resize((270,480)),(x,y+36));d.text((x+8,y+10),f'{name}: {at:.3f}s',fill='white')
contact.save(Q/'native-mechanism-contact.png')
opening=Image.new('RGB',(1080,676),'#090F20');d=ImageDraw.Draw(opening)
for i,at in enumerate([1.25,1.5,1.75]):
    p=Q/f'opening-transition-{at}.png';extract(at,'encoded opening transition',p);opening.paste(Image.open(p).convert('RGB').resize((360,640)),(i*360,36));d.text((i*360+12,12),f'{at}s',fill='white')
opening.save(Q/'final-opening-transition-contact.png')
cuts=Image.new('RGB',(864,3*414),'#090F20')
for i in range(6):cuts.paste(Image.open(Q/f'final-cut-{i+1}.png').convert('RGB'),(i%2*432,i//2*414))
cuts.save(Q/'final-transition-contact.png')
assert sha(R/'video.mp4')==master
(Q/'native-frame-extractions.json').write_text(json.dumps({'master_sha256':master,'scope':'Actual encoded snapshots at recorded speech/edit positions; not every-frame manual watch, runtime measurement or auditory approval.','records':records},indent=2)+'\n')
print(json.dumps({'native_samples':len(samples),'opening_transition_samples':3,'master_sha256':master},indent=2))
