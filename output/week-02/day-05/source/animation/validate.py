#!/usr/bin/env python3
"""Validate actual Field vs constructor media; objective checks do not approve a voice."""
from pathlib import Path
import hashlib, importlib.util, json, math, re, struct, subprocess
import numpy as np
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
E=ROOT/'source/evidence'; Q=ROOT/'qa'; V=ROOT/'video.mp4'
E.mkdir(parents=True,exist_ok=True);Q.mkdir(exist_ok=True)
SAFE=(90,250,990,1520)

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,data):p.write_text(json.dumps(data,indent=2)+'\n')
def run(cmd,name):
    p=subprocess.run(cmd,capture_output=True)
    (E/(name+'.stdout.txt')).write_bytes(p.stdout);(E/(name+'.stderr.txt')).write_bytes(p.stderr)
    write(E/(name+'.command.json'),{'command':cmd,'exit_code':p.returncode})
    assert p.returncode==0,(name,p.stderr[-1000:].decode(errors='replace'))
    return p

def safe(b):return b[0]>=90 and b[1]>=250 and b[2]<=990 and b[3]<=1520

def atoms(path):
    result=[]
    with path.open('rb') as f:
        total=path.stat().st_size
        while f.tell()<total:
            start=f.tell();header=f.read(8);assert len(header)==8
            size,kind=struct.unpack('>I4s',header)
            if size==1:size=struct.unpack('>Q',f.read(8))[0]
            elif size==0:size=total-start
            assert size>=8 and start+size<=total
            result.append({'type':kind.decode('ascii'),'offset':start,'bytes':size});f.seek(start+size)
    return result

def normalized(s):return re.findall(r'[a-z0-9]+',s.lower().replace("'",'').replace('’',''))

def image_check(m,d,t,name):
    frame=round(t*60);src=E/(name+'-source.png');dst=Q/(name+'.png')
    m.render_frame(frame/60,d).save(src)
    stats=E/(name+'-ssim.txt')
    run(['ffmpeg','-y','-hide_banner','-nostats','-i',str(V),'-loop','1','-framerate','60','-i',str(src),'-filter_complex',f'[0:v]trim=start_frame={frame}:end_frame={frame+1},setpts=PTS-STARTPTS[actual];[1:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p[expected];[actual][expected]ssim=stats_file={stats}[checked]','-map','[checked]','-frames:v','1','-an',str(dst)],name)
    scores=re.findall(r'All:([0-9.]+)',stats.read_text());assert len(scores)==1
    score=float(scores[0]);assert score>.99,(name,score)
    with Image.open(dst) as im:a=np.asarray(im.convert('RGB'),dtype=np.int16)
    with Image.open(src) as im:b=np.asarray(im.convert('RGB'),dtype=np.int16)
    mae=float(np.abs(a-b).mean());assert mae<4,(name,mae)
    return {'time_s':frame/60,'frame':frame,'ssim':score,'mean_rgb_error':mae,'decoded':str(dst.relative_to(ROOT))}

def style_check(m,d,thumb,sub):
    assert thumb['headline_lines']==['Field Injection','vs Constructor','Which Is Better?']
    assert 800<=thumb['font_weight']<=900 and all(88<=x<=120 for x in thumb['font_sizes'])
    assert thumb['text_color'].upper()=='#FFFFFF' and safe(thumb['headline_bounds'])
    hi=thumb['highlight'];assert hi['background'].upper()=='#0866FF' and hi['corner_radius']==20 and hi['padding']==[18,8]
    assert safe(hi['bounds']) and thumb['highlighted_phrase']=='vs Constructor'
    assert sub['font_weight'] in [700,800] and 48<=sub['font_size']<=56
    assert sub['text_color'].upper()=='#FFFFFF';bg=sub['background']
    assert bg['color']=='#000000' and abs(bg['opacity']-.82)<.005 and bg['corner_radius']==12
    assert sub['padding']==[26,14] and sub['max_width']==840 and sub['center']==[540,1380] and sub['max_lines']==2
    for item in [thumb,sub]:assert digest(ROOT/item['font_file'])==item['font_sha256']
    layouts=[]
    for cue in d['captions']:
        layout=m.caption_layout(cue['text']);rect=layout['rect'];assert safe(rect) and rect[2]-rect[0]<=840
        assert 1<=len(layout['text_lines'])<=2 and 3<=len(cue['text'].split())<=7
        assert layout['font_size']==sub['font_size'] and layout['weight']==sub['font_weight']
        assert abs((rect[0]+rect[2])/2-540)<=1 and abs((rect[1]+rect[3])/2-1380)<=1
        for b in layout['text_bounds']:
            assert safe(b) and b[0]>=rect[0]+25 and b[2]<=rect[2]-25 and b[1]>=rect[1]+13 and b[3]<=rect[3]-13
        im=Image.new('RGB',(1080,1920),(120,80,40));returned=m.caption(im,cue['text'])
        if isinstance(returned,Image.Image):im=returned
        point=im.getpixel((round(rect[0]+13),round((rect[1]+rect[3])/2)))
        assert max(abs(a-b) for a,b in zip(point,(22,14,7)))<=2,point
        assert im.getpixel((round(rect[0]),round(rect[1])))==(120,80,40)
        mid=(cue['start']+cue['end'])/2
        raw=np.asarray(m.render_frame(mid,d,with_caption=False));x1,y1,x2,y2=map(round,rect)
        assert not np.any(raw[y1:y2,x1:x2].max(axis=2)>=90),('Technical content under caption',cue)
        layouts.append({'cue':cue,'layout':layout,'actual_alpha_probe':point})
    assert len({x['layout']['rect'][2]-x['layout']['rect'][0] for x in layouts})>1
    write(Q/'caption-layout-checks.json',layouts)
    return len(layouts)

def java_check():
    j=json.loads((E/'java-verification-result.json').read_text())
    assert j['tests_found']==4 and j['tests_failed']==0 and j.get('tests_skipped',0)==0
    assert j['spring_tests_found']==2 and j['isolated_tests_found']==2
    assert j['isolated_runtime_no_spring_jars'] and j['isolated_spring_class_absent']
    for rel,expected in j['source_sha256'].items():assert digest(ROOT/'source/java'/rel)==expected
    # Exact runtime schema is supplied by the Java verifier. These checks cover
    # command provenance, not merely a statement that a test was isolated.
    classpath=j['isolated_runtime_classpath']
    entries=classpath.split(':') if isinstance(classpath,str) else classpath
    assert entries and not any('spring' in str(x).lower() for x in entries)
    assert any('junit-platform-console-standalone' in str(x) for x in entries)
    isolated_command=json.loads((E/'java-junit-isolated.command.json').read_text())
    command=isolated_command.get('command',isolated_command)
    assert '-cp' in command or '--class-path' in command
    assert not any('spring' in str(x).lower() for x in command)
    assert (E/'java-junit-isolated.exit-code.txt').read_text().strip()=='0'
    for line in j['proof_lines']:
        raw='\n'.join(p.read_text() for p in E.glob('java-junit-*.stdout.txt'))
        assert line in raw.splitlines(),line
    docs=json.loads((E/'java-doc-official-documentation.json').read_text());claim_count=0
    for page in docs:
        assert page['http_status']==200
        assert digest(E/f"java-doc-{page['slug']}.html")==page['response_sha256']
        text_path=E/f"java-doc-{page['slug']}.txt";assert digest(text_path)==page['text_sha256'];text=text_path.read_text()
        for claim in page['claims']:
            assert text.find(claim['needle'])==claim['offset'] and claim['exact_excerpt'] in text;claim_count+=1
    jars=json.loads((E/'java-published-checksums.json').read_text());assert len(jars)==11
    for jar in jars:assert jar['published_sha1_verified'] and jar['published_sha1_http_status']==200 and digest(ROOT/'source/java/lib'/jar['artifact'])==jar['sha256']
    j=dict(j,qa_official_pages_hash_checked=len(docs),qa_official_claims_checked=claim_count,qa_pinned_jars_hash_checked=len(jars))
    return j

def main():
    spec=importlib.util.spec_from_file_location('field_render',ROOT/'source/animation/render.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    d=json.loads((ROOT/'source/timing.json').read_text());thumb=json.loads((ROOT/'thumbnail-style.json').read_text());sub=json.loads((ROOT/'subtitle-style.json').read_text())
    assert len(d['scenes'])==7 and d['phrases'][0]['text']=='This service hides a required dependency.'
    assert normalized(' '.join(c['text'] for c in d['captions']))==normalized(' '.join(c['text'] for c in d['phrases']))
    assert d['captions'][0]['start']==0 and d['captions'][0]['text']==d['phrases'][0]['text'] and d['captions'][0]['end']==d['phrases'][0]['end']
    srt=(ROOT/'subtitles.srt').read_text();blocks=re.split(r'\n\s*\n',srt.strip());assert len(blocks)==len(d['captions'])
    for b,c in zip(blocks,d['captions']):assert ' '.join(b.splitlines()[2:])==c['text']
    for x,y in zip(d['captions'],d['captions'][1:]):assert x['start']<x['end']<=y['start']
    caption_count=style_check(m,d,thumb,sub)
    probe=json.loads(run(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(V)],'final-ffprobe').stdout)
    v=next(s for s in probe['streams'] if s['codec_type']=='video');a=next(s for s in probe['streams'] if s['codec_type']=='audio')
    assert (v['width'],v['height'],v['codec_name'],v['r_frame_rate'],v['pix_fmt'])==(1080,1920,'h264','60/1','yuv420p')
    assert a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==2
    assert all(v[x]=='bt709' for x in ['color_space','color_transfer','color_primaries']) and v['color_range']=='tv'
    duration=float(probe['format']['duration']);assert duration<45 and 35<=duration<=40
    frames=int(v['nb_read_frames']);assert frames==math.ceil(d['duration']*60)
    parsed_atoms=atoms(V);moov=next(x['offset'] for x in parsed_atoms if x['type']=='moov');mdat=next(x['offset'] for x in parsed_atoms if x['type']=='mdat');assert moov<mdat
    write(E/'final-mp4-atoms.json',parsed_atoms)
    run(['ffmpeg','-v','error','-i',str(V),'-f','null','-'],'final-decode');assert not (E/'final-decode.stderr.txt').read_text()
    run(['ffmpeg','-hide_banner','-i',str(V),'-af','loudnorm=I=-16:TP=-1.5:print_format=json','-f','null','-'],'final-loudness')
    loudraw=(E/'final-loudness.stderr.txt').read_text();loud=json.JSONDecoder().raw_decode(loudraw[loudraw.rfind('{'):])[0];assert -18<float(loud['input_i'])<-14 and float(loud['input_tp'])<0
    run(['ffmpeg','-hide_banner','-i',str(V),'-vf','blackdetect=d=0.05:pix_th=0.02','-an','-f','null','-'],'final-black');assert 'black_start:' not in (E/'final-black.stderr.txt').read_text()
    run(['ffmpeg','-hide_banner','-i',str(V),'-af','silencedetect=noise=-45dB:d=0.6','-vn','-f','null','-'],'final-silence')
    silence=(E/'final-silence.stderr.txt').read_text();intervals=[]
    for x,y in re.findall(r'silence_start: ([0-9.]+).*?silence_end: ([0-9.]+)',silence,re.S):
        start,end=float(x),float(y);intervals.append([start,end]);assert (d['recap_hold_start']-.1<=start<end<=d['recap_hold_end']+.1) or start>=d['phrases'][-1]['end']-.5,('Unexpected quiet interval',start,end)
    cover=Image.open(ROOT/'cover.png').convert('RGB');assert cover.size==(1080,1920) and np.array_equal(np.asarray(cover),np.asarray(m.render_frame(0,d)))
    roi=tuple(thumb['headline_roi']);core=tuple(thumb['technical_roi']);base=np.asarray(cover.crop(roi));hashes=[]
    for i in range(61):
        im=m.render_frame(i/60,d);assert np.array_equal(base,np.asarray(im.crop(roi)));hashes.append(hashlib.sha256(im.crop(core).tobytes()).hexdigest())
    assert hashes[0]!=hashes[1] and len(set(hashes))>=12
    previous=np.asarray(m.render_frame(1,d),dtype=np.int16);deltas=[]
    for i in range(61,122):
        current=np.asarray(m.render_frame(i/60,d),dtype=np.int16);deltas.append(float(np.abs(current-previous).mean()));previous=current
    assert max(deltas)<20
    early_times=[0,.25,.5,1,1.25,1.5,1.75,2,2.05,2.2,2.3]
    for t in [2.05,2.2,2.3]:
        m.TEXT_BOUNDS.clear();m.render_frame(t,d);assert not any('Thanks' in x.get('text','') or 'watching.' in x.get('text','') for x in m.TEXT_BOUNDS),('Premature Thanks state',t)
    opening=[image_check(m,d,t,'opening-'+f'{t:.2f}s') for t in early_times]
    for t in [0,.5,1,2]:Image.open(Q/('opening-'+f'{t:.2f}s.png')).save(Q/f'opening-{t:.1f}s.png')
    Image.open(Q/'opening-0.00s.png').save(ROOT/'first-frame.png')
    for name,xy,size in [('cover-grid-square',(0,420,1080,1500),(360,360)),('cover-feed-3x4',(0,240,1080,1680),(360,480)),('cover-feed-9x16',(0,0,1080,1920),(270,480))]:
        b=thumb['headline_bounds'];assert b[0]>=xy[0] and b[1]>=xy[1] and b[2]<=xy[2] and b[3]<=xy[3];cover.crop(xy).resize(size,Image.Resampling.LANCZOS).save(Q/(name+'.png'))
    opening_contact=Image.new('RGB',(1080,math.ceil(len(opening)/4)*480),m.NAVY)
    for i,item in enumerate(opening):opening_contact.paste(Image.open(ROOT/item['decoded']).resize((270,480)),(i%4*270,i//4*480))
    opening_contact.save(Q/'encoded-opening-contact.png')
    sampled=[];m.TEXT_BOUNDS.clear()
    times=list(np.linspace(0,d['duration']-1/60,250))+[(c['start']+c['end'])/2 for c in d['captions']]
    for t in times:m.render_frame(float(t),d)
    for item in m.TEXT_BOUNDS:assert safe(item['bbox']),item
    write(Q/'source-bound-checks.json',{'sampled_states':len(times),'text_bounds':len(m.TEXT_BOUNDS),'all_safe':True,'scope':'Sampled glyph bounds, not every-frame manual inspection.'})
    scenes=[];cuts=[]
    for i,sc in enumerate(d['scenes']):scenes.append(image_check(m,d,sc['start']+.85*(sc['end']-sc['start']),f'encoded-scene-{i}'))
    scene_contact=Image.new('RGB',(1080,960),m.NAVY)
    for i,item in enumerate(scenes):scene_contact.paste(Image.open(ROOT/item['decoded']).resize((270,480)),(i%4*270,i//4*480))
    scene_contact.save(Q/'encoded-mobile-preview.png')
    cut_contact=Image.new('RGB',(720,6*640),m.NAVY)
    for i,sc in enumerate(d['scenes'][1:]):
        boundary=math.ceil(sc['start']*60)
        pair=[image_check(m,d,(boundary-1)/60,f'cut-{i}-before'),image_check(m,d,boundary/60,f'cut-{i}-after')];cuts.append(pair)
        for k,item in enumerate(pair):cut_contact.paste(Image.open(ROOT/item['decoded']).resize((360,640)),(k*360,i*640))
    cut_contact.save(Q/'encoded-transition-contact.png')
    last=image_check(m,d,(frames-1)/60,'last-frame')
    bounds=[]
    for path in sorted(Q.glob('encoded-scene-*.png'))+sorted(Q.glob('cut-*.png'))+[Q/'last-frame.png']:
        aimg=np.asarray(Image.open(path).convert('RGB'));yy,xx=np.where(aimg.max(axis=2)>=90);b=[int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())];assert safe(b),(path.name,b);bounds.append({'file':path.name,'bright_content_bounds':b})
    write(Q/'decoded-bound-checks.json',bounds)
    first=math.ceil(d['recap_hold_start']*60);stop=math.ceil(d['recap_hold_end']*60);assert stop-first==120 and abs(d['recap_hold_end']-d['recap_hold_start']-2)<1e-5
    crop=(100,330,980,1290);expected=np.asarray(m.render_frame(first/60,d,False).crop(crop))
    assert all(np.array_equal(expected,np.asarray(m.render_frame(i/60,d,False).crop(crop))) for i in range(first,stop))
    raw=run(['ffmpeg','-v','error','-i',str(V),'-vf',f'select=between(n\\,{first}\\,{stop-1}),crop=880:960:100:330,scale=110:120','-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],'final-hold-decoded').stdout
    decoded=np.frombuffer(raw,np.uint8).reshape(-1,120,110,3);assert len(decoded)==120
    hold_errors=np.abs(decoded.astype(float)-decoded[0].astype(float)).mean(axis=(1,2,3));assert hold_errors.max()<2
    ptsraw=run(['ffprobe','-v','error','-select_streams','v','-show_entries','frame=best_effort_timestamp_time','-of','csv=p=0',str(V)],'final-timestamps').stdout.decode();pts=[float(x.split(',')[0]) for x in ptsraw.splitlines() if x.strip()];assert len(pts)==frames and all(abs(t-i/60)<1e-5 for i,t in enumerate(pts))
    j=java_check();asr=json.loads((ROOT/'source/voice/asr-summary.json').read_text());assert asr['narration_sha256']==digest(ROOT/'narration.wav')
    metrics=json.loads((ROOT/'source/voice/qa-metrics.json').read_text());assert metrics['clipped_samples']==0 and metrics['speech_above_minus60db_onset_s']<.1
    frozen=['video.mp4','cover.png','first-frame.png','thumbnail-style.json','subtitle-style.json','subtitles.srt','narration.wav','source/timing.json','source/script-input.json','source/animation/render.py','source/animation/validate.py','source/animation/report.py','source/animation/deliver.py','source/animation/audio_mix.py','source/animation/mix.wav','source/voice/asr-summary.json','source/voice/asr.json','source/evidence/java-verification-result.json','source/evidence/java-junit-spring.stdout.txt','source/evidence/java-junit-isolated.stdout.txt','source/evidence/java-junit-spring.stderr.txt','source/evidence/java-junit-isolated.stderr.txt','source/evidence/java-junit-spring.command.json','source/evidence/java-junit-isolated.command.json','source/evidence/java-doc-official-documentation.json','source/evidence/java-published-checksums.json']
    summary={'duration':duration,'frames':frames,'fps':v['r_frame_rate'],'resolution':[1080,1920],'video_codec':v['codec_name'],'audio_codec':a['codec_name'],'audio_sample_rate':a['sample_rate'],'audio_channels':a['channels'],'color':'Rec.709 SDR','pixel_format':v['pix_fmt'],'decode_pass':True,'black_intervals':0,'fast_start':True,'mp4_atoms':parsed_atoms,'opening':opening,'source_cover_frame0_exact':True,'headline_stable_61_samples':True,'opening_unique_technical_frames':len(set(hashes)),'motion_begins':1/60,'transition_max_mean_delta':max(deltas),'captions':caption_count,'source_bound_samples':len(times),'decoded_bound_images':len(bounds),'recap_source_frames_checked':120,'recap_encoded_downsampled_frames_checked':120,'recap_hold_max_mean_rgb_variation':float(hold_errors.max()),'recap_hold_start':d['recap_hold_start'],'recap_hold_end':d['recap_hold_end'],'timestamps_checked':len(pts),'last_frame':last,'mechanism_anchors':m.mechanism_anchors(d),'java_tests':j['tests_found'],'java_verification':j,'loudness':loud,'silence_intervals':intervals,'sha256':digest(V),'asr':asr,'narration_metrics':metrics,'listening_acceptance':'INCOMPLETE: no actual auditory review performed','browser_phone_playback':'UNTESTED','validated_file_sha256':{p:digest(ROOT/p) for p in frozen}}
    write(E/'final-summary.json',summary);write(Q/'qa-summary.json',summary);print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
