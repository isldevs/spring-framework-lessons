#!/usr/bin/env python3
"""Reproduce objective QA of the actual encoded lesson, without claiming auditory review."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,math,re,struct,subprocess,sys
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[2];Q=R/'qa';E=Q/'final-evidence';Q.mkdir(exist_ok=True);E.mkdir(exist_ok=True)

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run(cmd,name,binary=False):
    p=subprocess.run(cmd,cwd=R,capture_output=True,text=not binary)
    (E/(name+'.command.json')).write_text(json.dumps({'command':list(map(str,cmd)),'cwd':str(R),'exit_code':p.returncode},indent=2)+'\n')
    if binary:
        (E/(name+'.stderr.txt')).write_bytes(p.stderr)
    else:
        (E/(name+'.stdout.txt')).write_text(p.stdout);(E/(name+'.stderr.txt')).write_text(p.stderr)
    if p.returncode:raise RuntimeError(name+' exit '+str(p.returncode)+' '+str(p.stderr)[-1500:])
    return p

def tokens(s):return re.findall(r"[a-z0-9]+(?:'[a-z]+)?",s.lower())
def timestamp(s):
    h,m,rest=s.replace(',','.').split(':');return int(h)*3600+int(m)*60+float(rest)
def parse_srt():
    out=[]
    for block in (R/'subtitles.srt').read_text().strip().split('\n\n'):
        rows=block.splitlines();a,b=rows[1].split(' --> ');out.append({'start':timestamp(a),'end':timestamp(b),'text':' '.join(rows[2:])})
    return out

def atoms(p):
    found=[]
    with p.open('rb') as f:
        n=p.stat().st_size;pos=0
        while pos<n:
            f.seek(pos);b=f.read(8)
            if len(b)<8:break
            size,kind=struct.unpack('>I4s',b)
            if size==1:size=struct.unpack('>Q',f.read(8))[0]
            if size==0:size=n-pos
            assert size>=8
            found.append({'kind':kind.decode('ascii','replace'),'offset':pos,'size':size});pos+=size
    return found

def source_bounds(timing):
    renderer=R/'source/animation/render.py'
    assert renderer.is_file(),'Required renderer is missing'
    spec=importlib.util.spec_from_file_location('lesson_renderer_qa',renderer);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    fn=getattr(m,'frame',None) or getattr(m,'render_frame',None)
    assert fn is not None,'Required renderer frame API is missing'
    samples=set([0,.5,1,1.5,2, timing['recap_hold_start'],timing['recap_hold_end']-1/60,timing['duration']-1/60])
    samples.update(np.arange(0,timing['duration'],.25).tolist())
    for c in timing['captions']:
        samples.update([c['start'],(c['start']+c['end'])/2,max(c['start'],c['end']-.001)])
    for s in timing['scenes']:
        samples.update([s['start'],max(0,s['start']-.02),min(timing['duration']-.001,s['start']+.02)])
    errors=[];unique={};unique_shapes={};cap_count=0
    for t in sorted(samples):
        if t>=timing['duration']:continue
        if hasattr(m,'TEXT_BOUNDS'):m.TEXT_BOUNDS.clear()
        if hasattr(m,'CAPTION_LAYOUTS'):m.CAPTION_LAYOUTS.clear()
        if hasattr(m,'SHAPE_BOUNDS'):m.SHAPE_BOUNDS.clear()
        im=fn(t,timing) if fn.__name__=="render_frame" else fn(t)
        if t==0:
            ref=np.array(Image.open(R/'cover.png').convert('RGB'));arr=np.array(im.convert('RGB'))
            assert np.array_equal(ref,arr),'source frame0 does not equal cover'
        for b in getattr(m,'TEXT_BOUNDS',[]):
            box=b.get('bbox') or b.get('bounds');unique[(b.get('text',''),tuple(box))]=b
            if not (90<=box[0]<=box[2]<=990 and 250<=box[1]<=box[3]<=1520):errors.append({'time':t,'type':'unsafe_text',**b})
        for b in getattr(m,'SHAPE_BOUNDS',[]):
            box=b['bbox'];unique_shapes[tuple(box)]=b
            if not(90<=box[0]<=box[2]<=990 and 250<=box[1]<=box[3]<=1520):errors.append({'time':t,'type':'unsafe_shape',**b})
        for c in getattr(m,'CAPTION_LAYOUTS',[]):
            cap_count+=1;box=c.get('rect');assert box is not None
            if not(90<=box[0]<=box[2]<=990 and 250<=box[1]<=box[3]<=1520):errors.append({'time':t,'type':'unsafe_caption',**c})
            if box[2]-box[0]>840:errors.append({'time':t,'type':'caption_width',**c})
            for shape in getattr(m,'SHAPE_BOUNDS',[]):
                r=shape['bbox']
                if r[0]<box[2] and r[2]>box[0] and r[1]<box[3] and r[3]>box[1]:errors.append({'time':t,'type':'caption_shape_overlap','caption':c,'element':shape})
            for b in getattr(m,'TEXT_BOUNDS',[]):
                if b.get('caption'):continue
                r=b.get('bbox') or b.get('bounds')
                if r[0]<box[2] and r[2]>box[0] and r[1]<box[3] and r[3]>box[1]:errors.append({'time':t,'type':'caption_overlap','caption':c,'element':b})
    head_roi=tuple(m.HEADLINE_ROI);tech_roi=tuple(m.TECHNICAL_ROI);opening_head=[];opening_tech=[]
    for k in range(61):
        im=fn(k/60,timing) if fn.__name__=='render_frame' else fn(k/60)
        opening_head.append(hashlib.sha256(im.crop(head_roi).tobytes()).hexdigest());opening_tech.append(hashlib.sha256(im.crop(tech_roi).tobytes()).hexdigest())
    assert len(set(opening_head))==1,'Thumbnail headline moves before1s'
    assert opening_tech[1]!=opening_tech[0],'No technical-background motion from1/60s'
    result={'status':'PASS' if not errors else 'FAIL','source_frame0_equal_cover':True,'opening_headline_stable_samples':61,'opening_technical_unique_states':len(set(opening_tech)),'first_technical_motion_seconds':1/60,'headline_roi':list(head_roi),'technical_roi':list(tech_roi),'sampled_source_states':len(samples),'unique_text_bounds':len(unique),'unique_shape_bounds':len(unique_shapes),'caption_layout_samples':cap_count,'violations':errors,'scope':'Sampled critical scene/caption boundaries plus every0.25s; not every-frame human review.'}
    (E/'source-layout-check.json').write_text(json.dumps(result,indent=2)+'\n')
    assert not errors,errors[:4]
    return result

def verify():
    video=R/'video.mp4';cover=R/'cover.png';assert video.is_file() and video.stat().st_size>0;assert cover.is_file()
    frozen_paths=[R/'source/timing.json',R/'source/script-input.json',R/'source/animation/render.py',R/'subtitles.srt',R/'narration.wav',R/'cover.png',R/'source/voice/asr-summary.json',R/'source/voice/asr.json',R/'source/voice/alignment-mappings.json',R/'source/voice/alignment-provenance.json',R/'source/voice/qa-metrics.json',R/'thumbnail-style.json',R/'subtitle-style.json',R/'source/animation/assets/Inter-Variable.ttf',R/'source/animation/assets/DejaVuSansMono.ttf',R/'source/evidence/java-verification-result.json',R/'source/evidence/java-source-hashes.sha256',R/'source/evidence/java-junit.stdout.txt',R/'source/evidence/java-application.stdout.txt',R/'source/evidence/java-framework-source-provenance.json',R/'source/evidence/java-doc-official-documentation.json',R/'source/evidence/java-invalid-context-stacktrace.txt',R/'source/evidence/java-junit.stderr.txt',R/'source/evidence/java-application.stderr.txt',R/'source/qa/verify.py',R/'source/java/logging.properties',R/'source/evidence/java-junit.command.json'];frozen_hashes={str(p.relative_to(R)):sha(p) for p in frozen_paths}
    timing=json.loads((R/'source/timing.json').read_text());fps=60;expected=math.ceil(timing['duration']*fps)
    probe=run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(video)],'ffprobe');data=json.loads(probe.stdout)
    vs=[s for s in data['streams'] if s['codec_type']=='video'];aus=[s for s in data['streams'] if s['codec_type']=='audio'];assert len(vs)==len(aus)==1
    v,a=vs[0],aus[0]
    assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['avg_frame_rate'])==(1080,1920,'h264','yuv420p','60/1'),v
    assert (a['codec_name'],a['sample_rate'],a['channels'])==('aac','48000',2),a
    assert all(v.get(x)=='bt709' for x in ['color_space','color_transfer','color_primaries']),v
    duration=float(data['format']['duration']);assert 35<=duration<45;assert abs(float(a['duration'])-float(v['duration']))<.03
    assert int(v['nb_frames'])==expected,(v['nb_frames'],expected)
    decode=run(['ffmpeg','-v','error','-i',str(video),'-f','null','-'],'full-decode');assert not decode.stderr.strip(),decode.stderr
    tf=run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','json',str(video)],'frame-timestamps')
    ts=np.array([float(x['best_effort_timestamp_time']) for x in json.loads(tf.stdout)['frames']]);assert len(ts)==expected;assert abs(ts[0])<1e-6;assert np.max(np.abs(np.diff(ts)-1/fps))<2e-6
    ap=run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','packet=pts_time,duration_time','-of','json',str(video)],'audio-packets');packets=json.loads(ap.stdout)['packets'];audio_pts=np.array([float(x['pts_time']) for x in packets]);assert np.max(np.abs(np.diff(audio_pts)-1024/48000))<2e-6
    aa=atoms(video);lookup={x['kind']:x['offset'] for x in aa};assert lookup['moov']<lookup['mdat'];(E/'mp4-atoms.json').write_text(json.dumps(aa,indent=2)+'\n')
    black=run(['ffmpeg','-hide_banner','-i',str(video),'-vf','blackdetect=d=0.02:pix_th=0.02','-an','-f','null','-'],'blackdetect');assert 'black_start:' not in black.stderr
    silence=run(['ffmpeg','-hide_banner','-i',str(video),'-af','silencedetect=noise=-45dB:d=0.15','-vn','-f','null','-'],'silencedetect')
    loud=run(['ffmpeg','-hide_banner','-i',str(video),'-af','loudnorm=I=-14:TP=-1:LRA=7:print_format=json','-vn','-f','null','-'],'loudness')
    lj=json.loads(re.findall(r'\{\s*"input_i".*?\}',loud.stderr,re.S)[-1]);assert float(lj['input_tp'])<=-1.0 and -15.0<=float(lj['input_i'])<=-13.0,lj
    for t,name in [(0,'first-frame.png'),(.5,'qa/opening-0.5.png'),(1,'qa/opening-1.0.png'),(2,'qa/opening-2.0.png')]:
        run(['ffmpeg','-v','error','-ss',str(t),'-i',str(video),'-frames:v','1','-update','1','-y',str(R/name)],'extract-'+str(t))
    ss=run(['ffmpeg','-hide_banner','-i',str(cover),'-i',str(R/'first-frame.png'),'-lavfi','[0:v]format=yuv444p[ref];[1:v]format=yuv444p[enc];[ref][enc]ssim','-f','null','-'],'cover-ssim')
    score=float(re.findall(r'All:([0-9.]+)',ss.stderr)[-1]);assert score>=.95,score
    side=Image.new('RGB',(720,680),'#090F20');d=ImageDraw.Draw(side)
    for x,p,label in [(0,cover,'Cover source'),(360,R/'first-frame.png','Decoded MP4 frame0')]:
        side.paste(Image.open(p).convert('RGB').resize((360,640)),(x,40));d.text((x+10,12),label,fill='white')
    side.save(Q/'final-cover-side-by-side.png')
    Image.open(R/'first-frame.png').resize((200,356)).save(Q/'final-mobile-opening.png')
    scene_times=[min(.5,timing['scenes'][0]['end']-.05)]+[max(scene['start']+.05,scene['end']-.15) for scene in timing['scenes'][1:]]
    contact=Image.new('RGB',(864,2*414),'#090F20');d=ImageDraw.Draw(contact)
    for i,t in enumerate(scene_times):
        p=Q/f'final-scene-{i+1}.png';run(['ffmpeg','-v','error','-ss',str(t),'-i',str(video),'-frames:v','1','-update','1','-y',str(p)],'scene-'+str(i+1));img=Image.open(p).convert('RGB').resize((216,384));x=(i%4)*216;y=(i//4)*414;contact.paste(img,(x,y+30));d.text((x+8,y+8),f'{t:.2f}s',fill='white')
    contact.save(Q/'final-scene-contact.png')
    cut_pairs=[]
    for i,s in enumerate(timing['scenes'][1:]):
        pair=Image.new('RGB',(432,414),'#090F20');dd=ImageDraw.Draw(pair)
        for j,t in enumerate([max(0,s['start']-1/fps),s['start']+1/fps]):
            p=run(['ffmpeg','-v','error','-ss',str(t),'-i',str(video),'-frames:v','1','-vf','scale=216:384','-f','rawvideo','-pix_fmt','rgb24','-'],'cut-'+str(i)+'-'+str(j),True)
            img=Image.frombytes('RGB',(216,384),p.stdout);pair.paste(img,(216*j,30));dd.text((216*j+8,8),f'{t:.3f}s',fill='white')
        path=Q/f'final-cut-{i+1}.png';pair.save(path);cut_pairs.append(str(path.relative_to(R)))
    h0=math.ceil(timing['recap_hold_start']*fps);h1=math.ceil(timing['recap_hold_end']*fps);count=h1-h0;assert count==120
    hold=run(['ffmpeg','-v','error','-i',str(video),'-vf',f'select=between(n\\,{h0}\\,{h1-1}),scale=110:196','-fps_mode','passthrough','-frames:v',str(count),'-f','rawvideo','-pix_fmt','rgb24','-'],'recap-hold',True)
    arr=np.frombuffer(hold.stdout,np.uint8).reshape(count,196,110,3);delta=np.abs(arr.astype(np.float32)-arr[0].astype(np.float32)).mean(axis=(1,2,3));assert float(delta.max())<1.5,float(delta.max())
    (E/'recap-hold-metrics.json').write_text(json.dumps({'start':timing['recap_hold_start'],'end':timing['recap_hold_end'],'duration':2.0,'encoded_frame_start':h0,'encoded_frame_end_exclusive':h1,'frames_checked':count,'max_mean_absolute_rgb_difference_from_first':float(delta.max()),'downsampled_size':[110,196],'scope':'Decoded overview reading hold stability; not pixel-identical lossy encoding.'},indent=2)+'\n')
    run(['ffmpeg','-v','error','-i',str(video),'-vf',f'select=eq(n\\,{expected-1})','-frames:v','1','-update','1','-y',str(Q/'final-last-frame.png')],'last-frame')
    cues=parse_srt();assert len(cues)==len(timing['captions']) and len(cues)>0
    for cue,aligned in zip(cues,timing['captions']):
        assert cue['text']==aligned['text'];assert abs(cue['start']-aligned['start'])<=.0011 and abs(cue['end']-aligned['end'])<=.0011
    assert all(c['end']>c['start'] and 3<=len(c['text'].split())<=7 for c in cues)
    assert all(a['end']<=b['start'] for a,b in zip(cues,cues[1:]));assert cues[0]['start']==0
    script=json.loads((R/'source/script-input.json').read_text());assert tokens(' '.join(script['phrases']))==tokens(' '.join(c['text'] for c in cues))
    assert sha(R/'narration.wav')==timing['narration_sha256']
    narration_probe=run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(R/'narration.wav')],'narration-ffprobe')
    narration_data=json.loads(narration_probe.stdout);narration_stream=narration_data['streams'][0]
    assert (narration_stream['codec_name'],narration_stream['sample_rate'],narration_stream['channels'])==('pcm_s24le','48000',1)
    signal=json.loads((R/'source/voice/qa-metrics.json').read_text())
    assert abs(signal['duration_s']-timing['duration'])<1e-7
    assert signal['clipped_samples']==0 and signal['speech_above_minus60db_onset_s']<=.1
    source_signal={'codec':narration_stream['codec_name'],'sample_rate':48000,'channels':1,'duration':signal['duration_s'],'clipped_samples':signal['clipped_samples'],'above_minus60db_onset_seconds':signal['speech_above_minus60db_onset_s'],'scope':'Observed threshold onset and PCM metadata, not proof of digital silence or auditory naturalness.'}
    asr_summary=json.loads((R/'source/voice/asr-summary.json').read_text())
    alignment_provenance=json.loads((R/'source/voice/alignment-provenance.json').read_text())
    display_mappings=json.loads((R/'source/voice/alignment-mappings.json').read_text())
    assert asr_summary['narration_sha256']==alignment_provenance['narration_sha256']==timing['narration_sha256']
    assert alignment_provenance['changes']==display_mappings and alignment_provenance['raw_asr_score_unchanged']
    raw_observed=tokens(asr_summary['transcript']);observed=list(raw_observed)
    indexed=[]
    for mapping in display_mappings:
        old=mapping['observed'];new=mapping['expected'];assert old and new,mapping
        assert ''.join(old)==''.join(new),('Only compound-spacing display mappings are permitted',mapping)
        if 'observed_token_start' in mapping:
            i=int(mapping['observed_token_start']);assert raw_observed[i:i+len(old)]==old,mapping
            assert mapping.get('observed_token_end_exclusive',i+len(old))==i+len(old),mapping
            if 'reference_token_start' in mapping:
                ref=int(mapping['reference_token_start']);assert tokens(' '.join(script['phrases']))[ref:ref+len(new)]==new,mapping
                assert mapping.get('reference_token_end_exclusive',ref+len(new))==ref+len(new),mapping
        else:
            positions=[i for i in range(len(raw_observed)-len(old)+1) if raw_observed[i:i+len(old)]==old]
            assert len(positions)==1,(mapping,positions)
            i=positions[0]
        indexed.append((i,i+len(old),new,mapping))
    ordered=sorted(indexed,key=lambda x:x[0])
    assert all(x[1]<=y[0] for x,y in zip(ordered,ordered[1:])), 'Display mapping spans overlap'
    for i,j,new,mapping in reversed(ordered):observed[i:j]=new
    assert observed==tokens(' '.join(script['phrases'])),'Raw transcript differs beyond documented observed-span display mappings'
    alignment_check={'source_wav_hash_matches':True,'raw_asr_model':asr_summary['model'],'raw_reference_words':asr_summary['reference_words'],'raw_observed_words':asr_summary['asr_words'],'raw_edit_distance':asr_summary['edit_distance'],'raw_normalized_wer':asr_summary['normalized_word_error_rate'],'documented_display_mapping_count':len(display_mappings),'mapped_tokens_match_literal_script':True,'raw_transcript_and_score_unchanged':True,'scope':('Documented display mappings retain observed spans; raw ASR is unchanged. Not auditory approval.' if display_mappings else 'No display mappings used. Raw ASR matches the final script under documented normalization; this is not auditory approval.')}
    # Independent raw-word check: the valid branch must not bind to the raw
    # 'valid' inside Whisper's orthographic 'In valid' split of Invalid.
    flat_words=[w for seg in json.loads((R/'source/voice/asr.json').read_text())['segments'] for w in seg['words']]
    assert len(flat_words)==len(raw_observed) and all(tokens(w['word'])==[token] for w,token in zip(flat_words,raw_observed))
    invalid_map=next(x for x in display_mappings if x['expected']==['invalid'])
    invalid_index=invalid_map['observed_token_start'];invalid_end=invalid_map['observed_token_end_exclusive']
    valid_index=next(i for i in range(invalid_end,len(raw_observed)) if raw_observed[i]=='valid')
    assert raw_observed[valid_index+1]=='configuration'
    outcomes=timing['scene_cues_absolute']['outcomes']
    assert outcomes['invalid']==float(flat_words[invalid_index]['start'])
    assert outcomes['valid']==float(flat_words[valid_index]['start']) and outcomes['valid']>outcomes['invalid']
    assert timing['scenes'][3]['start']<=outcomes['invalid']<outcomes['valid']<timing['scenes'][3]['end']
    alignment_check['outcome_anchor_check']={'invalid_raw_token_span':[invalid_index,invalid_end],'invalid_seconds':outcomes['invalid'],'later_valid_raw_token_index':valid_index,'valid_seconds':outcomes['valid'],'later_valid_not_prefix_split':True,'raw_zero_duration_valid_word_retained':flat_words[valid_index]['start']==flat_words[valid_index]['end']}
    thumbnail=json.loads((R/'thumbnail-style.json').read_text());subtitle_style=json.loads((R/'subtitle-style.json').read_text())
    assert thumbnail['headline_lines']==['When Does','@PostConstruct','Actually Run?']
    assert thumbnail['highlighted_phrase']=='@PostConstruct'
    assert thumbnail['font_family']=='Inter' and 800<=thumbnail['font_weight']<=900
    assert all(88<=x<=120 for x in thumbnail['font_sizes'])
    assert thumbnail['text_color']=='#FFFFFF' and thumbnail['highlight']['background']=='#0866FF'
    assert thumbnail['highlight']['corner_radius']==20 and thumbnail['highlight']['padding']==[18,8]
    assert thumbnail['opening_caption']==timing['captions'][0]['text']
    assert sha(R/thumbnail['font_file'])==thumbnail['font_sha256']
    assert subtitle_style['font_family']=='Inter' and 700<=subtitle_style['font_weight']<=800 and 48<=subtitle_style['font_size']<=56
    assert subtitle_style['text_color']=='#FFFFFF' and subtitle_style['background']['color']=='#000000'
    assert subtitle_style['background']['alpha']==209 and subtitle_style['background']['corner_radius']==12
    assert subtitle_style['padding']==[26,14] and subtitle_style['max_width']==840 and subtitle_style['max_lines']==2
    assert subtitle_style['center']==[540,1380]
    assert sha(R/subtitle_style['font_file'])==subtitle_style['font_sha256']
    design_check={'headline_lines':thumbnail['headline_lines'],'highlighted_phrase':thumbnail['highlighted_phrase'],'font_sizes':thumbnail['font_sizes'],'font_weight':thumbnail['font_weight'],'caption_font_size':subtitle_style['font_size'],'caption_font_weight':subtitle_style['font_weight'],'opening_caption_matches_first_actual_cue':True,'font_hashes_match':True,'scope':'Actual exported parameters and font hashes; source bounds and root visual review independently check layout/readability.'}
    java=json.loads((R/'source/evidence/java-verification-result.json').read_text())
    assert (java['tests_found'],java['tests_failed'],java['tests_skipped'])==(3,0,0)
    assert (java['compile_exit'],java['junit_exit'],java['application_exit'])==(0,0,0)
    junit_command=json.loads((R/'source/evidence/java-junit.command.json').read_text())
    assert '-Djava.util.logging.config.file=logging.properties' in junit_command['command']
    assert '.level=SEVERE' in (R/'source/java/logging.properties').read_text()
    assert java['annotation_namespace']=='jakarta.annotation.PostConstruct'
    assert java['jakarta_annotation_api']=='2.1.1'
    expected_order=['constructed','injected','post-construct','validated','used']
    expected_states=[{'stage':stage,'dependency_present':dep,'validated':valid} for stage,dep,valid in [('constructed',False,False),('injected',True,False),('post-construct',True,False),('validated',True,True),('used',True,True)]]
    assert java['target_lifecycle_order']==expected_order
    assert java['states']==expected_states
    assert all(java['verified_semantics'].values())
    raw_junit=(R/'source/evidence/java-junit.stdout.txt').read_text()
    raw_application=(R/'source/evidence/java-application.stdout.txt').read_text()
    assert all(line in raw_junit.splitlines() for line in java['proof_lines'])
    assert all(line in raw_application.splitlines() for line in java['application_output_lines'])
    actual_trace=next(line.removeprefix('trace: ') for line in raw_application.splitlines() if line.startswith('trace: ')).split(' > ')
    assert actual_trace==expected_order,'Actual application trace must retain construction/injection/callback/use order'
    actual_states=[]
    for rawline in raw_application.splitlines():
        match=re.fullmatch(r'([^|]+) \| dependency=(true|false) \| validated=(true|false)',rawline)
        if match:actual_states.append({'stage':match.group(1),'dependency_present':match.group(2)=='true','validated':match.group(3)=='true'})
    assert actual_states==expected_states
    for line in ['events before lookup: 4','same bean on repeated lookup: true','callback calls: 1','dependency available in callback: true','configuration validated: true','unrelated lazy creations before use: 0','use result: ready:payments.example.test','unrelated lazy creations after lookup: 1']:
        assert line in raw_application.splitlines(),line
    invalid=java['invalid_configuration'];stack=R/'source/evidence'/invalid['stacktrace_file']
    assert sha(stack)==invalid['stacktrace_sha256']
    stacktext=stack.read_text()
    assert invalid['exception']=='org.springframework.beans.factory.BeanCreationException'
    assert invalid['root_cause']=='java.lang.IllegalStateException'
    assert invalid['root_message']=='endpoint must use https and include a host'
    assert invalid['context_active'] is False
    assert all(x in stacktext for x in [invalid['exception'],invalid['root_cause'],invalid['root_message']])
    client=R/'source/java/src/main/java/lesson/postconstruct/PaymentClient.java'
    assert 'import jakarta.annotation.PostConstruct;' in client.read_text()
    xml_reports=[ET.parse(R/'source/java'/item['file']).getroot() for item in java['reports']]
    assert sum(int(item.attrib['tests']) for item in xml_reports)==3
    assert sum(int(item.attrib.get('failures','0'))+int(item.attrib.get('errors','0')) for item in xml_reports)==0
    assert sum(int(item.attrib.get('skipped','0')) for item in xml_reports)==0
    stderr_records={}
    for stem in ['compile-main','compile-test','junit','application']:
        assert (R/'source/evidence'/('java-'+stem+'.exit-code.txt')).read_text().strip()=='0'
        raw=(R/'source/evidence'/('java-'+stem+'.stderr.txt')).read_text()
        stderr_records[stem]={'bytes':len(raw.encode()),'empty':not raw}
    assert java['compile_stderr_empty']==all(stderr_records[x]['empty'] for x in ['compile-main','compile-test'])
    assert java['junit_stderr_empty']==stderr_records['junit']['empty']
    assert java['application_stderr_empty']==stderr_records['application']['empty']
    for rel,h in java['source_sha256'].items():assert sha(R/'source/java'/rel)==h
    framework=json.loads((R/'source/evidence/java-framework-source-provenance.json').read_text())
    assert framework['version']==java['spring']=='6.2.11'
    assert {x['artifact'] for x in framework['artifacts']}=={'spring-beans','spring-context'}
    source_count=0
    for artifact in framework['artifacts']:
        assert artifact['published_sha1_verified'] and artifact['published_checksum_http_status']==200
        sourcejar=R/'source/evidence'/artifact['jar_file']
        assert sha(sourcejar)==artifact['jar_sha256']
        assert hashlib.sha1(sourcejar.read_bytes()).hexdigest()==artifact['published_sha1']
        for item in artifact['sources']:
            assert sha(R/'source/evidence'/item['local_file'])==item['sha256']
            source_count+=1
        for item in artifact['license_provenance']['files']:
            assert sha(R/'source/evidence'/item['local_file'])==item['sha256']
    official=json.loads((R/'source/evidence/java-doc-official-documentation.json').read_text())
    assert {item['name'] for item in official}=={'beans-overview','postconstruct-reference','common-annotation-api','lifecycle-reference','transaction-reference','jakarta-postconstruct-api'}
    assert all(item['http_status']==200 for item in official)
    for item in official:
        assert sha(R/'source/evidence'/item['html_file'])==item['html_sha256']
        assert sha(R/'source/evidence'/item['text_file'])==item['text_sha256']
    java_check={'tests':3,'context_tests':2,'plain_java_control_tests':1,'failures':0,'standalone_application_exit':0,'command_stderr':stderr_records,'logging_policy':java['logging_policy'],'junit_logging_policy_matches_command_and_file':True,'tested_source_hashes_match':True,'tested_source_count':len(java['source_sha256']),'target_lifecycle_order':expected_order,'states':expected_states,'verified_semantics':java['verified_semantics'],'raw_proof_lines_retained':True,'raw_application_trace_and_states_match':True,'actual_invalid_configuration_stacktrace_hash_verified':True,'actual_junit_xml_totals_pass':True,'command_exit_and_stderr_records_match':True,'framework_version':framework['version'],'jakarta_annotation_api':java['jakarta_annotation_api'],'annotation_namespace':java['annotation_namespace'],'framework_source_files_hashed':source_count,'framework_source_jars_hashed':len(framework['artifacts']),'framework_source_jar_checksum_pass':True,'official_document_pages_hashed':len(official),'scope':java['scope']}
    bounds=source_bounds(timing)
    assert all(sha(R/rel)==h for rel,h in frozen_hashes.items()),'Source changed during QA; rerun frozen artifacts.'
    assert (a.get('codec_type'),a.get('codec_name'),a.get('sample_rate'),a.get('channels'))==('audio','aac','48000',2),'Audio summary variable must retain actual FFprobe audio stream'
    result={'status':'PASS objective encoded-media and source checks; auditory approval pending manual listening','video_sha256':sha(video),'video_bytes':video.stat().st_size,'validated_file_sha256':{**frozen_hashes,**{str(p.relative_to(R)):sha(p) for p in [video,R/'first-frame.png']}},'duration':duration,'video_stream':v,'audio_stream':a,'frames':expected,'frame_timestamps_checked':len(ts),'audio_packet_timestamps_checked':len(audio_pts),'maximum_audio_packet_step_error_seconds':float(np.max(np.abs(np.diff(audio_pts)-1024/48000))),'maximum_frame_step_error_seconds':float(np.max(np.abs(np.diff(ts)-1/fps))),'full_decode_exit':decode.returncode,'full_decode_errors':decode.stderr,'black_intervals':0,'silence_evidence':'qa/final-evidence/silencedetect.stderr.txt','loudness':lj,'cover_first_frame_ssim':score,'faststart':True,'captions':{'cues':len(cues),'exact_script_tokens':True,'actual_word_alignment_and_sample_edges':'source/timing.json and source/voice final ASR evidence; no uniformly estimated division','srt_timing_tolerance_seconds':.0011,'no_overlaps':True,'alignment_provenance_check':alignment_check},'source_layout':bounds,'design_style':design_check,'source_narration':source_signal,'java':java_check,'recap_hold':{'frames':count,'duration':2,'max_mean_rgb_difference':float(delta.max())},'actual_scene_samples_seconds':scene_times,'transition_pairs':cut_pairs,'limitations':['No auditory naturalness/pronunciation/perceived-age acceptance is established by objective measurements.','No every-frame manual watch, browser playback, physical phone review or social upload was performed by this QA script.','SSIM allows normal H264 encoding differences and is not a pixel identity claim.']}
    (Q/'qa-summary.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:result[k] for k in ['status','duration','frames','cover_first_frame_ssim','loudness','faststart']},indent=2))

if __name__=='__main__':verify()
