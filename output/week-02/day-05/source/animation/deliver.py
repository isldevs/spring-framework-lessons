#!/usr/bin/env python3
"""Prepare verified platform copies, then finalize frozen production ZIPs. Never publish."""
from pathlib import Path
import argparse,hashlib,json,shutil,subprocess,zipfile
R=Path(__file__).resolve().parents[2];P=R.parent;E=R/'source/evidence'
EXCLUDED={'.venv','venv','models','__pycache__'}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,d):p.write_text(json.dumps(d,indent=2)+'\n')
def files(base):return sorted(p for p in base.rglob('*') if p.is_file() and not p.is_symlink() and not EXCLUDED.intersection(p.relative_to(base).parts) and p.suffix not in {'.pyc','.pyo'})
def manifest(base):
    m=base/'checksums.sha256';m.write_text(''.join(sha(p)+'  '+p.relative_to(base).as_posix()+'\n' for p in files(base) if p!=m));return verify_manifest(base)
def verify_manifest(base):
    count=0
    for line in (base/'checksums.sha256').read_text().splitlines():
        expected,rel=line.split('  ',1);assert sha(base/rel)==expected,rel;count+=1
    return count

def verify_freeze(q):
    assert sha(R/'video.mp4')==q['sha256']
    for rel,h in q['validated_file_sha256'].items():assert sha(R/rel)==h,('Validated asset changed',rel)
    j=q['java_verification']
    for rel,h in j['source_sha256'].items():assert sha(R/'source/java'/rel)==h,('Tested source changed',rel)

def write_zip(path,base,prefix):
    members=files(base)
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in members:z.write(p,Path(prefix)/p.relative_to(base))
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        expected={(Path(prefix)/p.relative_to(base)).as_posix() for p in members}
        assert set(z.namelist())==expected
        for p in members:assert hashlib.sha256(z.read((Path(prefix)/p.relative_to(base)).as_posix())).hexdigest()==sha(p)

def packages(q):
    fields=json.loads((R/'source/publishing-fields.json').read_text());results=[]
    frozen_metadata={p:sha(R/p) for p in ['youtube-metadata.md','facebook-metadata.md','source/publishing-fields.json','platform-policy-review.md']}
    for platform,values in [('youtube-shorts',{'title':fields['title'],'description':fields['description'],'tags':fields['tags'],'pinned-comment':fields['pinned-comment']}),('facebook-reels',{'caption':fields['facebook-caption']})]:
        out=R/'platforms'/platform
        if out.exists():shutil.rmtree(out)
        out.mkdir(parents=True)
        for name in ['video.mp4','cover.png','first-frame.png','subtitles.srt','thumbnail-style.json','subtitle-style.json','platform-policy-review.md']:shutil.copy2(R/name,out/name)
        for name,text in values.items():(out/(name+'.txt')).write_text(text+'\n')
        (out/'upload-notes.md').write_text('Approved topic Field vs constructor; publication2026-11-27, proposed19:00Asia/Phnom_Penh(12:00UTC). Files only, no publication. Manual approval and actual voice listening acceptance required. Choose opening thumbnail frame where supported; confirm current AI disclosure, crop and account controls. No automatic thumbnail selection or monetization approval.\n')
        for label,cmd in [('probe',['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(out/'video.mp4')]),('decode',['ffmpeg','-v','error','-i',str(out/'video.mp4'),'-f','null','-'])]:
            run=subprocess.run(cmd,capture_output=True);assert run.returncode==0 and not run.stderr,(platform,label,run.stderr)
            (out/(label+'.stdout.txt')).write_bytes(run.stdout);(out/(label+'.stderr.txt')).write_bytes(run.stderr);write(out/(label+'.command.json'),{'command':cmd,'exit_code':run.returncode})
        probe=json.loads((out/'probe.stdout.txt').read_text());v=next(s for s in probe['streams'] if s['codec_type']=='video');a=next(s for s in probe['streams'] if s['codec_type']=='audio')
        assert (v['width'],v['height'],v['r_frame_rate'],v['codec_name'],int(v['nb_read_frames']))==(1080,1920,'60/1','h264',q['frames'])
        assert a['codec_name']=='aac' and a['sample_rate']=='48000' and all(v[k]=='bt709' for k in ['color_space','color_transfer','color_primaries'])
        assert sha(out/'video.mp4')==q['sha256']
        for n in ['cover.png','first-frame.png','subtitles.srt','thumbnail-style.json','subtitle-style.json']:assert sha(out/n)==sha(R/n)
        count=manifest(out);archive=P/f'{R.name}-{platform}-upload.zip';write_zip(archive,out,platform)
        results.append({'platform':platform,'probe_pass':True,'full_decode_pass':True,'master_hash_equal':True,'manifest_files_verified':count,'zip_crc_members_and_hashes_pass':True,'archive':archive.name,'archive_sha256':sha(archive)})
    result={'master_sha256':q['sha256'],'validated_metadata_sha256':frozen_metadata,'platform_copies':results,'strict_status':'INCOMPLETE: perceptual listening acceptance remains unverified','publication':'No social upload, scheduling or live player deployment.'}
    write(E/'platform-copy-checks.json',result);print(json.dumps(result,indent=2))

def finalize(q):
    required=['video.mp4','cover.png','first-frame.png','thumbnail-style.json','subtitles.srt','subtitle-style.json','narration.wav','narration-script.md','storyboard.md','youtube-metadata.md','facebook-metadata.md','verification-report.md','asset-rights.md','originality-review.md','platform-policy-review.md','qa/qa-summary.json','qa/visual-review.md','qa/opening-0.0s.png','qa/opening-0.5s.png','qa/opening-1.0s.png','qa/opening-2.0s.png','qa/encoded-mobile-preview.png','qa/encoded-transition-contact.png','qa/last-frame.png','source/README.md','source/voice/README.md','source/java/README.md']
    assert all((R/p).is_file() and (R/p).stat().st_size>0 for p in required)
    copies=json.loads((E/'platform-copy-checks.json').read_text());assert copies['master_sha256']==q['sha256']
    for rel,h in copies['validated_metadata_sha256'].items():assert sha(R/rel)==h,('Publishing metadata changed after packages',rel)
    archives=[]
    for record in copies['platform_copies']:
        base=R/'platforms'/record['platform'];verify_manifest(base);path=P/record['archive'];assert sha(path)==record['archive_sha256']
        with zipfile.ZipFile(path) as z:
            assert z.testzip() is None
            expected={(Path(record['platform'])/p.relative_to(base)).as_posix() for p in files(base)};assert set(z.namelist())==expected
            for p in files(base):assert hashlib.sha256(z.read((Path(record['platform'])/p.relative_to(base)).as_posix())).hexdigest()==sha(p)
        archives.append(path)
    for p in files(R):
        if p.suffix=='.sh':p.chmod(0o755)
    count=manifest(R);production=P/f'{R.name}-production.zip';write_zip(production,R,R.name);archives.append(production)
    archive_manifest=P/f'{R.name}-archives.sha256';archive_manifest.write_text(''.join(sha(p)+'  '+p.name+'\n' for p in archives))
    for line in archive_manifest.read_text().splitlines():
        h,n=line.split('  ',1);assert sha(P/n)==h
    result={'master_sha256':q['sha256'],'required_nonempty_files':len(required),'manifest_files_verified':count,'platform_copies':copies['platform_copies'],'zip_crcs_and_production_member_hashes':True,'archives':[{'name':p.name,'bytes':p.stat().st_size,'sha256':sha(p)} for p in archives],'excluded':sorted(EXCLUDED)+['*.pyc','*.pyo','symlinks'],'status':'INCOMPLETE for perceptual listening acceptance','publication':'No social upload, scheduling or live-player deployment; manual approval required.'}
    write(P/f'{R.name}-delivery-audit.json',result);print(json.dumps(result,indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--packages',action='store_true');parser.add_argument('--finalize',action='store_true');args=parser.parse_args();assert args.packages != args.finalize,'Choose one stage explicitly'
    q=json.loads((E/'final-summary.json').read_text());verify_freeze(q)
    if args.packages:packages(q)
    else:finalize(q)
