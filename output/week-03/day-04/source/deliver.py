#!/usr/bin/env python3
"""Package this frozen lesson and verify every delivered byte; never publish."""
from pathlib import Path
import argparse,hashlib,json,shutil,subprocess,zipfile

R=Path(__file__).resolve().parents[1]
E=R/'source/evidence'
EXCLUDED={'.venv','venv','models','__pycache__','node_modules'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,d):p.write_text(json.dumps(d,indent=2)+'\n')
def files(base):
    return sorted(p for p in base.rglob('*') if p.is_file() and not p.is_symlink() and not EXCLUDED.intersection(p.relative_to(base).parts) and p.suffix not in {'.pyc','.pyo'})
def manifest(base):
    target=base/'checksums.sha256'
    target.write_text(''.join(sha(p)+'  '+p.relative_to(base).as_posix()+'\n' for p in files(base) if p!=target))
    return verify_manifest(base)
def verify_manifest(base):
    count=0
    for line in (base/'checksums.sha256').read_text().splitlines():
        digest,name=line.split('  ',1);assert sha(base/name)==digest,name;count+=1
    return count
def archive(path,base,prefix):
    members=files(base)
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in members:z.write(p,(Path(prefix)/p.relative_to(base)).as_posix())
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        assert set(z.namelist())=={(Path(prefix)/p.relative_to(base)).as_posix() for p in members}
        for p in members:assert hashlib.sha256(z.read((Path(prefix)/p.relative_to(base)).as_posix())).hexdigest()==sha(p)
    return {'name':path.name,'bytes':path.stat().st_size,'sha256':sha(path),'crc_members_and_hashes_verified':True}
def run(cmd,base,stem):
    result=subprocess.run(cmd,capture_output=True)
    (base/(stem+'.stdout.txt')).write_bytes(result.stdout)
    (base/(stem+'.stderr.txt')).write_bytes(result.stderr)
    write(base/(stem+'.command.json'),{'command':cmd,'exit_code':result.returncode})
    assert result.returncode==0 and not result.stderr,(stem,result.stderr)
    return result
def freeze():
    status=json.loads((R/'production-status.json').read_text())
    assert status['video_sha256']==sha(R/'video.mp4')
    java=json.loads((E/'java-verification-result.json').read_text())
    assert (java['tests_found'],java['tests_failed'],java['tests_skipped'])==(3,0,0)
    for name,digest in java['source_sha256'].items():assert sha(R/'source/java'/name)==digest,name
    timing=json.loads((R/'source/timing.json').read_text())
    assert sha(R/'narration.wav')==timing['narration_sha256']
    return status
def packages():
    status=freeze();fields=json.loads((R/'source/publishing-fields.json').read_text());records=[]
    frozen={name:sha(R/name) for name in ['youtube-metadata.md','facebook-metadata.md','source/publishing-fields.json','platform-policy-review.md']}
    for platform,values in [('youtube-shorts',{'title':fields['title'],'description':fields['description'],'tags':fields['tags'],'pinned-comment':fields['pinned-comment']}),('facebook-reels',{'caption':fields['facebook-caption']})]:
        out=R/'platforms'/platform;out.mkdir(parents=True,exist_ok=True)
        for name in ['video.mp4','cover.png','first-frame.png','subtitles.srt','thumbnail-style.json','subtitle-style.json','platform-policy-review.md']:
            shutil.copy2(R/name,out/name)
        for name,text in values.items():(out/(name+'.txt')).write_text(text+'\n')
        (out/'upload-notes.md').write_text('Initialization failure. Approved publication2026-12-03, proposed19:00Asia/Phnom_Penh(12:00UTC), unchanged. Files prepared only; no upload/scheduling/publication. Actual auditory naturalness/terminology acceptance remains UNVERIFIED. Obtain manual publication approval. Choose the opening frame as thumbnail/cover where supported and confirm current crop/account/AI disclosure controls. No automatic cover selection or monetization guarantee.\n')
        p=run(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(out/'video.mp4')],out,'probe')
        run(['ffmpeg','-v','error','-i',str(out/'video.mp4'),'-f','null','-'],out,'decode')
        probe=json.loads(p.stdout);v=next(s for s in probe['streams'] if s['codec_type']=='video');a=next(s for s in probe['streams'] if s['codec_type']=='audio')
        assert (v['width'],v['height'],v['r_frame_rate'],v['codec_name'])==(1080,1920,'60/1','h264')
        assert a['codec_name']=='aac' and a['sample_rate']=='48000'
        assert all(v[k]=='bt709' for k in ['color_space','color_transfer','color_primaries'])
        assert sha(out/'video.mp4')==status['video_sha256']
        for name in ['cover.png','first-frame.png','subtitles.srt','thumbnail-style.json','subtitle-style.json']:assert sha(out/name)==sha(R/name)
        count=manifest(out);z=archive(R.parent/f'{R.name}-{platform}-upload.zip',out,platform)
        records.append({'platform':platform,'manifest_files_verified':count,'probe_and_full_decode_pass':True,'master_hash_equal':True,'archive':z})
    result={'master_sha256':status['video_sha256'],'metadata_sha256':frozen,'platforms':records,'publication':'No upload, scheduling, or publication.','auditory_acceptance':'UNVERIFIED'}
    write(E/'platform-copy-checks.json',result);print(json.dumps(result,indent=2))
def finalize():
    status=freeze()
    required=['video.mp4','cover.png','first-frame.png','thumbnail-style.json','subtitles.srt','subtitle-style.json','narration.wav','narration-script.md','storyboard.md','youtube-metadata.md','facebook-metadata.md','verification-report.md','asset-rights.md','originality-review.md','platform-policy-review.md','qa/qa-summary.json','qa/visual-review.md','source/README.md','source/java/README.md','source/voice/README.md','source/animation/render.py','source/audio/mix.py','source/qa/verify.py']
    assert all((R/name).is_file() and (R/name).stat().st_size for name in required)
    package=json.loads((E/'platform-copy-checks.json').read_text())
    assert package['master_sha256']==status['video_sha256']
    for name,digest in package['metadata_sha256'].items():assert sha(R/name)==digest,name
    archives=[]
    for item in package['platforms']:
        verify_manifest(R/'platforms'/item['platform'])
        p=R.parent/item['archive']['name'];assert sha(p)==item['archive']['sha256']
        archives.append(item['archive'])
    count=manifest(R)
    archives.append(archive(R.parent/f'{R.name}-production.zip',R,R.name))
    (R.parent/f'{R.name}-archives.sha256').write_text(''.join(x['sha256']+'  '+x['name']+'\n' for x in archives))
    for line in (R.parent/f'{R.name}-archives.sha256').read_text().splitlines():
        digest,name=line.split('  ',1);assert sha(R.parent/name)==digest
    result={'master_sha256':status['video_sha256'],'required_nonempty_files':len(required),'lesson_manifest_files_verified':count,'archives':archives,'excluded':sorted(EXCLUDED)+['*.pyc','*.pyo','symlinks'],'media':'Actual narrated MP4 and both upload packages generated and verified.','approval_status':'Manual voice-quality approval pending, as explicitly allowed by this lesson brief when listening review is unavailable. No auditory approval is claimed.','publication':'Not uploaded, scheduled or published.'}
    write(R.parent/f'{R.name}-delivery-audit.json',result);print(json.dumps(result,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--packages',action='store_true');g.add_argument('--finalize',action='store_true');a=p.parse_args()
    packages() if a.packages else finalize()
