"""Exact-script phrase captions and lifecycle edit cues from observed ASR windows.

Raw unprompted recognition is retained. No evenly divided word timing is used;
sample-derived utterance edges bound the independent recognizer's approximation.
"""
from pathlib import Path
import difflib,hashlib,json,re
R=Path(__file__).resolve().parent
d=json.loads((R.parent/'timing.json').read_text());a=json.loads((R/'asr.json').read_text())
norm=lambda s:re.findall(r'[a-z0-9]+',s.lower().replace("'",'').replace('’',''))
words=[dict(w,token=t) for s in a['segments'] for w in s['words'] for t in norm(w['word'])]
reference=[t for p in d['phrases'] for t in norm(p['text'])];hypothesis=[w['token'] for w in words]
matched={};changes=[]
for tag,i,j,k,l in difflib.SequenceMatcher(None,reference,hypothesis,autojunk=False).get_opcodes():
    if tag=='equal':
        for x,y in zip(range(i,j),range(k,l)):matched[x]=words[y]
    else:changes.append({'tag':tag,'expected':reference[i:j],'observed':hypothesis[k:l]})
assert not changes,('Unexpected ASR change requires actual inspection',changes)
rows=[
 ['Creating a bean is only the beginning.'],
 ['This new object exists,','but its repository is still missing.','In our setter-injection example,','Spring supplies it next.'],
 ['Before initialization, processors inspect it.','Then our initialization callback','checks its dependencies','and sets the initialized flag.'],
 ['After-initialization processors run','before the application uses the bean.'],
 ['Constructor injection happens during construction.','Lazy beans can wait','until they\'re requested.'],
 ['Our real context tests confirm the sequence','and the ready state.','Follow the initialization path.'],
 ['Thanks for watching.']
]
captions=[];offset=0;by_scene={}
for phrase,parts in zip(d['phrases'],rows):
    assert norm(' '.join(parts))==norm(phrase['text'])
    tokens=norm(phrase['text']);by_scene[phrase['scene']]=[matched[i] for i in range(offset,offset+len(tokens))]
    for i,text in enumerate(parts):
        count=len(norm(text));start=phrase['start'] if i==0 else max(phrase['start'],matched[offset]['start']);offset+=count
        end=phrase['end'] if i==len(parts)-1 else min(phrase['end'],matched[offset]['start'])
        assert start<end,(text,start,end)
        assert 3<=len(text.split())<=7,(text,len(text.split()))
        captions.append({'scene':phrase['scene'],'start':round(start,6),'end':round(end,6),'text':text})
assert offset==len(reference)
for x,y in zip(captions,captions[1:]):assert x['end']<=y['start']
phrases={p['scene']:p for p in d['phrases']}
def anchor(scene,token,occurrence=0,ending=False):
    found=[w for w in by_scene[scene] if w['token']==token];assert len(found)>occurrence,(scene,token)
    value=found[occurrence]['end' if ending else 'start']
    return round(max(phrases[scene]['start'],min(phrases[scene]['end'],value)),6)
cues={
 'instantiation':{'creating':anchor(1,'creating'),'bean':anchor(1,'bean'),'beginning':anchor(1,'beginning')},
 'population':{'object':anchor(2,'object'),'repository':anchor(2,'repository'),'missing':anchor(2,'missing'),'setter':anchor(2,'setter'),'spring':anchor(2,'spring'),'supplies':anchor(2,'supplies'),'next':anchor(2,'next')},
 'initialization':{'before':anchor(3,'before'),'processors':anchor(3,'processors'),'inspect':anchor(3,'inspect'),'callback':anchor(3,'callback'),'checks':anchor(3,'checks'),'dependencies':anchor(3,'dependencies'),'initialized':anchor(3,'initialized'),'flag':anchor(3,'flag')},
 'after_processing':{'after':anchor(4,'after'),'processors':anchor(4,'processors'),'run':anchor(4,'run'),'before_use':anchor(4,'before'),'application':anchor(4,'application'),'uses':anchor(4,'uses'),'bean':anchor(4,'bean')},
 'boundaries':{'constructor':anchor(5,'constructor'),'construction':anchor(5,'construction'),'lazy':anchor(5,'lazy'),'wait':anchor(5,'wait'),'requested':anchor(5,'requested')},
 'proof':{'tests':anchor(6,'tests'),'confirm':anchor(6,'confirm'),'sequence':anchor(6,'sequence'),'ready':anchor(6,'ready'),'follow':anchor(6,'follow'),'initialization':anchor(6,'initialization'),'path':anchor(6,'path'),
          'complete':round(min(anchor(6,'path',ending=True)+.05,d['recap_hold_start']-.05),6)}
}
d['captions']=captions;d['scene_cues_absolute']=cues
d['recap_cues_absolute']={'complete':cues['proof']['complete'],'recap_hold_start':d['recap_hold_start'],'recap_hold_end':d['recap_hold_end']}
d['narration_sha256']=hashlib.sha256((R.parent.parent/'narration.wav').read_bytes()).hexdigest()
d['caption_method']='Observed final unprompted small.en word windows plus exact sample-derived source utterance edges. Raw ASR unchanged; no display mappings or uniformly divided estimated timing.'
d['anchor_method']='Observed ASR word onsets/endings for instantiation, shown setter population, before/init/after stages, constructor/lazy qualifications and test proof. These are explanatory edit cues, not Spring runtime/performance measurements.'
(R.parent/'timing.json').write_text(json.dumps(d,indent=2)+'\n')
zero=[{'word':w['word'],'start':w['start'],'end':w['end']} for s in a['segments'] for w in s['words'] if w['end']<=w['start']]
thanks=[w for s in a['segments'] for w in s['words'] if norm(w['word'])==['thanks']]
record={'changes':changes,'raw_asr_score_unchanged':True,'narration_sha256':d['narration_sha256'],'caption_count':len(captions),'caption_word_range':[min(len(c['text'].split()) for c in captions),max(len(c['text'].split()) for c in captions)],'display_minimum_caption_duration_seconds':min(c['end']-c['start'] for c in captions),'raw_zero_duration_words':zero,'raw_thanks_word':thanks,'actual_thanks_segment_start':d['thanks_start'],'sample_edge_clamping':'Caption/anchor outer bounds use exact source segment samples. Raw ASR is unchanged even if an outro onset appears inside the intentional reading hold.','anchor_semantics':d['anchor_method'],'perceptual_acceptance':'Manual approval pending; no auditory acceptance performed.'}
(R/'alignment-mappings.json').write_text('[]\n');(R/'alignment-provenance.json').write_text(json.dumps(record,indent=2)+'\n')
def stamp(value):
    ms=round(value*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
(R.parent.parent/'subtitles.srt').write_text(''.join(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(captions,1)))
print(json.dumps({'duration':d['duration'],'caption_count':len(captions),'minimum_caption_seconds':record['display_minimum_caption_duration_seconds'],'captions':captions,'anchors':cues,'hold':[d['recap_hold_start'],d['recap_hold_end']],'raw_zero_duration_words':zero},indent=2))
