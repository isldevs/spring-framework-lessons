#!/usr/bin/env python3
"""Extract actual encoded opening-transition frames for bounded visual review."""
from pathlib import Path
import json,hashlib,subprocess
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[2];Q=R/'qa';records=[]
contact=Image.new('RGB',(1080,676),'#090F20');d=ImageDraw.Draw(contact)
for i,t in enumerate([1.25,1.5,1.75]):
 out=Q/f'opening-transition-{t}.png';cmd=['ffmpeg','-v','error','-ss',str(t),'-i',str(R/'video.mp4'),'-frames:v','1','-update','1','-y',str(out)]
 p=subprocess.run(cmd,capture_output=True);assert p.returncode==0 and not p.stderr
 records.append({'seconds':t,'command':cmd,'exit_code':p.returncode,'stderr':p.stderr.decode(),'path':str(out.relative_to(R)),'sha256':hashlib.sha256(out.read_bytes()).hexdigest()})
 contact.paste(Image.open(out).convert('RGB').resize((360,640)),(i*360,36));d.text((i*360+12,12),str(t)+'s',fill='white')
contact.save(Q/'root-opening-transition.png')
(Q/'opening-transition-extractions.json').write_text(json.dumps({'master_sha256':hashlib.sha256((R/'video.mp4').read_bytes()).hexdigest(),'frames':records},indent=2)+'\n')
