from pathlib import Path
import json,hashlib,subprocess,sys,importlib.metadata as im
r=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
model=[]
for line in (r/'models.sha256').read_text().splitlines():
 h,p=line.split(maxsplit=1);actual=sha(r/p);assert actual==h;(model.append({'path':p,'sha256':actual,'pass':True}))
pin=json.loads((r/'asr-model.json').read_text());base=r/'models/asr/models--Systran--faster-whisper-small.en/snapshots'/pin['revision'];asr=[]
for f,h in pin['files'].items():
 actual=sha(base/f);assert actual==h;asr.append({'path':f,'sha256':actual,'pass':True})
lic=[]
for line in (r/'licenses.sha256').read_text().splitlines():
 h,p=line.split(maxsplit=1);actual=sha(r/p);assert actual==h;lic.append({'path':p,'sha256':actual,'pass':True})
p=subprocess.run([sys.executable,'-m','pip','freeze'],text=True,capture_output=True,check=True);(r/'requirements-current-freeze.txt').write_text(p.stdout)
lock=(r/'requirements-lock.txt').read_text();same=lock==p.stdout
print('freeze matches',same)
res={'scope':'Current local model/style/ASR/cache/license and installed dependency verification; no listening claim.','model_and_style_bank':model,'asr_snapshot':asr,'license_files':lic,'dependency_freeze_matches_lock':same,'actual_environment_freeze_sha256':sha(r/'requirements-current-freeze.txt'),'python':sys.version,'versions':{x:im.version(x) for x in ['kokoro-onnx','onnxruntime','numpy','scipy','soundfile','faster-whisper','librosa','huggingface-hub']}}
(r/'current-environment-check.json').write_text(json.dumps(res,indent=2)+'\n')
