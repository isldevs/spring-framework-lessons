from pathlib import Path
from importlib.metadata import metadata,version,distribution
from datetime import datetime,timezone
import sys,sysconfig,subprocess,hashlib,shutil,json,re,xml.etree.ElementTree as ET,urllib.request
R=Path(__file__).resolve().parent;R.mkdir(parents=True,exist_ok=True)
OLD=Path('/workspace/spring-framework-lessons/output/week-02/day-05/source')
VOICE=Path('/workspace/output/week-01/day-01/source/voice');PY=VOICE/'.venv/bin/python'
(R/'licenses').mkdir(exist_ok=True)
record={'captured_utc':datetime.now(timezone.utc).isoformat(),'stage':'0: Preflight','gate':'FAIL','overall_production_status':'INCOMPLETE','essential_unresolved_blocker':'No supported auditory listening/ingestion review capability is available. ASR, G2P and signal analyses cannot verify humanlike naturalness, rhythm, pronunciation or perceived age. User v2 forbids proceeding past this failed essential gate.','other_missing_tools':[{'tool':'Java21 JDK compiler (javac)','state':'absent; only Java21 runtime installed','installable_in_principle':True,'installation_attempted':False},{'tool':'Maven or Gradle','state':'both absent','installable_in_principle':True,'installation_attempted':False}],'workflow_scope':'Inventory and small network metadata only. No Maven/JDK installation, no Stage1 project/tests, no new speech/design/render/export. Previous week02/day05 candidate belongs to earlier specification and is not claimed as v2 compliant.'}
def dump(name,data):(R/name).write_text(json.dumps(data,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def command(name,cmd):
 p=subprocess.run(cmd,capture_output=True,text=True);(R/(name+'.stdout.txt')).write_text(p.stdout);(R/(name+'.stderr.txt')).write_text(p.stderr);dump(name+'.command.json',{'command':cmd,'exit_code':p.returncode});return {'command':cmd,'exit_code':p.returncode,'stdout':p.stdout.strip(),'stderr':p.stderr.strip()}
record['commands']={
 'java_runtime':command('java-version',['java','-version']),
 'java_compiler_lookup':command('javac-lookup',['bash','-lc','command -v javac']),
 'maven_lookup':command('maven-lookup',['bash','-lc','command -v mvn']),
 'gradle_lookup':command('gradle-lookup',['bash','-lc','command -v gradle']),
 'python':command('python-version',[sys.executable,'--version']),
 'ffmpeg':command('ffmpeg-version',['ffmpeg','-version']),
 'ffprobe':command('ffprobe-version',['ffprobe','-version']),
 'ffmpeg_license':command('ffmpeg-license',['ffmpeg','-L']),
 'ffprobe_license':command('ffprobe-license',['ffprobe','-L'])}
record['toolchain']={'java_runtime':'OpenJDK21.0.13+9-1-deb13u2-Debian','java_compiler':None,'maven':None,'gradle':None,'python':sys.version.split()[0],'ffmpeg':'7.1.5-0+deb13u1','ffprobe':'7.1.5-0+deb13u1'}
record['production_python_packages']=[]
for name in ['Pillow','numpy']:
 m=metadata(name);d=distribution(name);entry={'name':name,'version':version(name),'license_expression':m.get('License-Expression'),'license':m.get('License'),'license_classifiers':[x for x in m.get_all('Classifier',[]) if x.startswith('License ::')]};record['production_python_packages'].append(entry)
 (R/'licenses'/(name+'-package-metadata.txt')).write_text(d.read_text('METADATA') or '')
 for rel in d.files or []:
  if 'licenses' in str(rel) and Path(str(rel)).name.lower().startswith(('license','copying')):
   p=Path(d.locate_file(rel))
   if p.is_file() and p.stat().st_size<1024*1024:shutil.copy2(p,R/'licenses'/(name+'-'+p.name))
venv_code="""import json,sys\nfrom importlib.metadata import metadata,version\nitems=[]\nfor name in ['kokoro-onnx','faster-whisper','onnxruntime','soundfile','numpy']:\n m=metadata(name);items.append({'name':name,'version':version(name),'license_expression':m.get('License-Expression'),'license':m.get('License'),'license_classifiers':[x for x in m.get_all('Classifier',[]) if x.startswith('License ::')]})\nprint(json.dumps({'python':sys.version,'packages':items},indent=2))"""
p=subprocess.run([str(PY),'-c',venv_code],capture_output=True,text=True,check=True);(R/'voice-environment.stdout.json').write_text(p.stdout);record['voice_environment']=json.loads(p.stdout)
model_hashes=[]
for line in (OLD/'voice/models.sha256').read_text().splitlines():
 expected,rel=line.split('  ',1);p=VOICE/rel;actual=sha(p);assert actual==expected;model_hashes.append({'path':str(p),'bytes':p.stat().st_size,'sha256':actual,'expected_sha256':expected,'verified':True})
record['kokoro_models']={'model':'kokoro-v1.0.onnx','style_bank':'voices-v1.0.bin','distribution_license':'Apache-2.0 per retained Kokoro model card/LICENSE','hash_checks':model_hashes,'male_english_styles':['am_puck','am_fenrir'],'style_selection':'maleEnglish styles available; no new narration generated; perceived age/naturalness not certified'}
asr=json.loads((OLD/'voice/asr-model.json').read_text());cache=VOICE/'models/asr/models--Systran--faster-whisper-small.en/snapshots'/asr['revision'];checks=[]
for filename,expected in asr['files'].items():
 p=cache/filename;actual=sha(p);assert actual==expected;checks.append({'path':str(p),'bytes':p.stat().st_size,'sha256':actual,'expected_sha256':expected,'verified':True})
record['alignment_model']={'repo_id':asr['repo_id'],'revision':asr['revision'],'hash_checks':checks,'license':'Whisper model MIT; faster-whisper MIT','cached_ready':True,'limitation':'Alignment/recognition does not establish narration naturalness.'}
font=OLD/'assets/Inter-Variable.ttf';record['font']={'family':'InterVariable','path':str(font),'bytes':font.stat().st_size,'sha256':sha(font),'license':'SIL Open Font License1.1','provenance_file':'licenses/inter-provenance.json','commercial_use':'Permitted subject to license terms; unmodified font file'}
for filename in ['Inter-OFL.txt','inter-provenance.json']:shutil.copy2(OLD/'assets'/filename,R/'licenses'/filename)
for filename in ['Kokoro-82M-model-card.md','Kokoro-82M-voices.md','Kokoro-LICENSE.txt','kokoro-onnx-LICENSE.txt']:
 p=OLD/'voice/licenses'/filename
 if p.exists():shutil.copy2(p,R/'licenses'/filename)
for name,p in [('Python-LICENSE.txt',Path(sysconfig.get_path('stdlib'))/'LICENSE.txt'),('OpenJDK-distribution-copyright.txt',Path('/usr/share/doc/openjdk-21-jre-headless/copyright'))]:
 if p.exists():shutil.copy2(p,R/'licenses'/name)
record['software_licenses']={'OpenJDK21runtime':'GPLv2 with Classpath Exception; actual Debian distribution copyright retained','Python3':'PSF License and retained historical Python license terms','Pillow13':'MIT-CMU from installed metadata/license','NumPy2.3.5':'BSD3-Clause plus bundled third-party notices, installed metadata retained','FFmpeg/FFprobe7.1.5':'GPLv2-or-later from actual -L output','kokoro-onnx0.6.1':'MIT from retained license','Kokoro82Mv1.0model+stylebank':'Apache2.0 per retained distribution evidence','faster-whisper1.2.1':'MIT from installed metadata','Whispersmall.enmodel':'MIT','InterVariable':'SIL OFL1.1','Maven3.9.16_metadata_selection_only':'Apache2.0, not installed or used','SpringBoot3.5.16_metadata_selection_only':'Apache2.0, not installed or tested'}
network=[]
for label,url,pattern in [('spring-boot35','https://repo.maven.apache.org/maven2/org/springframework/boot/spring-boot-dependencies/maven-metadata.xml',r'3\.5\.\d+'),('apache-maven39','https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/maven-metadata.xml',r'3\.9\.\d+')]:
 with urllib.request.urlopen(url,timeout=30) as response:
  data=response.read();status=response.status;final=response.url
 (R/(label+'-maven-metadata.xml')).write_bytes(data);xml=ET.fromstring(data);versions=[x.text for x in xml.findall('.//version') if re.fullmatch(pattern,x.text)];selected=max(versions,key=lambda v:tuple(map(int,v.split('.'))));network.append({'name':label,'requested_url':url,'final_url':final,'http_status':status,'response_sha256':hashlib.sha256(data).hexdigest(),'response_bytes':len(data),'candidate_versions':versions,'selected_highest_exact_stable_matching_family':selected,'metadata_last_updated':xml.findtext('.//lastUpdated'),'selection_scope':'Metadata selection only; not installed, compiled or tested.'})
record['network']=network;record['model_host_check']='Both Kokoro and pinned Whisper model files are already cached locally with exact SHA256 verification; new host download not needed or claimed.'
record['selected_boot_patch_metadata_only']=network[0]['selected_highest_exact_stable_matching_family'];record['selected_maven_metadata_only']=network[1]['selected_highest_exact_stable_matching_family']
record['stage0_result']='FAIL: unresolved essential auditory review requirement. JDK compiler and Maven/Gradle are additionally absent; installation was intentionally not attempted after strict failed-gate instruction.'
dump('inventory.json',record)
(R/'README.md').write_text('''# Stage0 preflight — Field vs constructor injection v2\n\n**FAIL / production INCOMPLETE.** The essential naturalness-review requirement cannot be verified with the available audio-ingestion capabilities. ASR, G2P and signal analysis cannot certify smooth humanlike narration. The v2 workflow forbids proceeding past a failed essential gate. No Stage1 project/test, speech generation, new design, rendering, metadata package or publication was performed by this preflight task.\n\nJava21.0.13 is an installed runtime only: javac is absent. Maven and Gradle are absent. Those tools may be installable, but no installation was attempted because the essential failed gate remains. This distinguishes a missing tool from the unresolved perceptual-review blocker.\n\nLive Maven Central metadata selected Spring Boot3.5.16 as the highest exact stable3.5.x patch and Maven3.9.16 as the highest exact stable3.9.x version. These are metadata selections only, not installed/tested versions. Full small metadata responses, hashes, status and version lists are retained in inventory.json and XML files.\n\nInstalled production Python3.12.14/Pillow13.0.0/NumPy2.3.5/FFmpeg7.1.5/FFprobe7.1.5 were queried. The separate voice environment contains kokoro-onnx0.6.1, faster-whisper1.2.1 and the versions listed in voice-environment.stdout.json. Inter font SHA and licenses are retained. Cached Kokoro model/style bank and pinned Whisper files passed actual SHA256 checks. No model host network download is claimed. Male English am_puck/am_fenrir styles are available; availability does not establish perceived age or naturalness.\n\nRaw version/lookup/license command outputs and license evidence remain in this folder. inventory.json records each scope and limitation. Previous week02/day05 media belongs to the earlier brief and is not relabeled as v2 compliant.\n''')
print(json.dumps({'gate':record['gate'],'inventory':str(R/'inventory.json'),'boot_metadata_selection_only':record['selected_boot_patch_metadata_only'],'maven_metadata_selection_only':record['selected_maven_metadata_only'],'files':len([p for p in R.rglob('*') if p.is_file()]),'bytes':sum(p.stat().st_size for p in R.rglob('*') if p.is_file())},indent=2))
