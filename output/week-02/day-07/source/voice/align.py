"""Caption and technical edit anchors from actual final Whisper word windows.

Preserve raw recognition. Exact utterance sample edges clamp approximate ASR
times; compound-name and spoken-number display mappings remain explicit.
"""
from pathlib import Path
import json,re,difflib,hashlib
R=Path(__file__).resolve().parent
d=json.loads((R.parent/'timing.json').read_text())
a=json.loads((R/'asr.json').read_text())
norm=lambda s:re.findall(r'[a-z0-9]+',s.lower().replace("'",'').replace('’',''))
words=[dict(w,token=t) for s in a['segments'] for w in s['words'] for t in norm(w['word'])]
ref=[t for p in d['phrases'] for t in norm(p['text'])]
hyp=[w['token'] for w in words]
matched={};changes=[]
for tag,i,j,k,l in difflib.SequenceMatcher(None,ref,hyp,autojunk=False).get_opcodes():
    if tag=='equal':
        for x,y in zip(range(i,j),range(k,l)):matched[x]=words[y]
    else:
        span=words[k:l] or [words[min(k,len(words)-1)]]
        changes.append({'tag':tag,'expected':ref[i:j],'observed':hyp[k:l],
                        'observed_span':[span[0]['start'],span[-1]['end']],
                        'method':'Retain observed ASR span; no invented division inside names or number.'})
        if j>i:
            for x in range(i,j):matched[x]={'token':ref[x],'start':span[0]['start'],'end':span[-1]['end']}
allowed=[(['orderservice'],['order','service']),(['paymentgateway'],['payment','gateway']),(['twenty','five','hundred'],['2','500'])]
assert all((c['expected'],c['observed']) in allowed for c in changes),changes
rows=[
 ['Test your Spring service without starting Spring.'],
 ['OrderService needs a PaymentGateway.','In this unit test,','we supply a recording fake.'],
 ['Pass that fake through the constructor,','using ordinary Java.','No application context is loaded.'],
 ['Order two items.','It multiplies price by quantity,','then calls our fake once','with twenty-five hundred cents.'],
 ['Assert the returned result,','amount, and call count.','That checks logic,','not Spring wiring or proxies.'],
 ['The real JUnit tests pass.','Supply the double, run the service,','verify its behavior.'],
 ['Thanks for watching.']
]
caps=[];offset=0;by_scene={}
for p,rs in zip(d['phrases'],rows):
    assert norm(' '.join(rs))==norm(p['text'])
    tokens=norm(p['text']);by_scene[p['scene']]=[matched[i] for i in range(offset,offset+len(tokens))]
    for i,text in enumerate(rs):
        n=len(norm(text));start=p['start'] if i==0 else max(p['start'],matched[offset]['start']);offset+=n
        end=p['end'] if i==len(rs)-1 else min(p['end'],matched[offset]['start'])
        assert start<end,(text,start,end)
        assert 3<=len(text.split())<=7,(text,len(text.split()))
        caps.append({'scene':p['scene'],'start':round(start,6),'end':round(end,6),'text':text})
assert offset==len(ref)
for x,y in zip(caps,caps[1:]):assert x['end']<=y['start']
phrases={s['scene']:s for s in d['phrases']}
def anchor(scene,token,occurrence=0):
    hits=[w for w in by_scene[scene] if w['token']==token]
    assert len(hits)>occurrence,(scene,token,occurrence)
    return round(max(phrases[scene]['start'],min(phrases[scene]['end'],hits[occurrence]['start'])),6)
def end(scene,token,occurrence=0):
    hits=[w for w in by_scene[scene] if w['token']==token]
    assert len(hits)>occurrence
    return round(max(phrases[scene]['start'],min(phrases[scene]['end'],hits[occurrence]['end'])),6)
anchors={
 'dependency':{'service':anchor(2,'orderservice'),'gateway':anchor(2,'paymentgateway'),'test':anchor(2,'test'),'fake':anchor(2,'fake')},
 'construction':{'pass':anchor(3,'pass'),'constructor':anchor(3,'constructor'),'ordinary':anchor(3,'ordinary'),'no_context':anchor(3,'no')},
 'execution':{'order':anchor(4,'order'),'items':anchor(4,'items'),'multiply':anchor(4,'multiplies'),'price':anchor(4,'price'),'quantity':anchor(4,'quantity'),'charge':anchor(4,'calls'),'fake':anchor(4,'fake'),'once':anchor(4,'once'),'amount':anchor(4,'twenty')},
 'assertions':{'result':anchor(5,'result'),'amount':anchor(5,'amount'),'count':anchor(5,'count'),'logic':anchor(5,'logic'),'scope':anchor(5,'not'),'wiring':anchor(5,'wiring'),'proxies':anchor(5,'proxies')},
 'proof':{'tests':anchor(6,'tests'),'pass':anchor(6,'pass'),'supply':anchor(6,'supply'),'double':anchor(6,'double'),'run':anchor(6,'run'),'service':anchor(6,'service'),'verify':anchor(6,'verify'),'behavior':anchor(6,'behavior'),
          'complete':round(min(end(6,'behavior')+.05,d['recap_hold_start']-.05),6)}
}
d['captions']=caps;d['scene_cues_absolute']=anchors
d['recap_cues_absolute']={'complete':anchors['proof']['complete'],'recap_hold_start':d['recap_hold_start'],'recap_hold_end':d['recap_hold_end']}
d['caption_method']='Final unprompted small.en observed word windows, exact sample-derived outer scene/cue edges, no evenly divided estimates. Raw ASR unchanged; explicit compound-name/number display mappings retained separately.'
d['narration_sha256']=hashlib.sha256((R.parent.parent/'narration.wav').read_bytes()).hexdigest()
d['anchor_method']='Observed final ASR word onsets/endings for the constructor-supplied fake, calculation/call/assertions and isolated test scope. Complete=behavior word end+.05s capped before the sample-derived full2sreadinghold. These are explanatory edit anchors, not Java/Spring runtime or benchmark measurements.'
(R.parent/'timing.json').write_text(json.dumps(d,indent=2)+'\n')
record={'changes':changes,'raw_asr_score_unchanged':True,'narration_sha256':d['narration_sha256'],
        'caption_count':len(caps),'caption_word_range':[min(len(c['text'].split()) for c in caps),max(len(c['text'].split()) for c in caps)],
        'sample_edge_clamping':'All words/caption edges are clamped inside exact source utterances. Early recognized Thanks onset remains untouched in raw ASR; closing cue starts at actual source segment.',
        'anchor_semantics':d['anchor_method'],'perceptual_acceptance':'UNVERIFIED'}
(R/'alignment-mappings.json').write_text(json.dumps(changes,indent=2)+'\n')
(R/'alignment-provenance.json').write_text(json.dumps(record,indent=2)+'\n')
def stamp(t):
    ms=round(t*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
(R.parent.parent/'subtitles.srt').write_text(''.join(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(caps,1)))
print(json.dumps({'duration':d['duration'],'caption_count':len(caps),'hook':caps[0],'anchors':anchors,'hold':[d['recap_hold_start'],d['recap_hold_end']],'mappings':changes},indent=2))
