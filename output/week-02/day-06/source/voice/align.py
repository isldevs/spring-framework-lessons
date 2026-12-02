"""Caption and technical edit anchors from actual final Whisper word windows.

Raw recognition is preserved. Exact source utterance edges clamp approximate
ASR word times; known-input mappings, if needed, remain explicit records.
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
        changes.append({'tag':tag,'expected':ref[i:j],'observed':hyp[k:l],
                        'observed_span':[words[min(k,len(words)-1)]['start'],words[max(k,l-1)]['end']]})
        if j>i:
            span=words[k:l] or [words[min(k,len(words)-1)]]
            for x in range(i,j):matched[x]={'token':ref[x],'start':span[0]['start'],'end':span[-1]['end']}
rows=[
 ['Two matching beans. Which one wins?'],
 ['Card and bank gateways','share one interface.','Our service requests just one.','The parameter name matches neither bean name.'],
 ['With no deciding rule,','this constructor is ambiguous,','and context startup fails.'],
 ['Primary prefers the card gateway','among eligible candidates','for this single dependency.'],
 ['A bank qualifier narrows the candidates.','Even a primary card gateway','cannot override that constraint.'],
 ['Three real context tests verify','the failure and both selections.','Filter first, then apply preference.'],
 ['Thanks for watching.']
]
caps=[];offset=0;by_scene={}
for p,rs in zip(d['phrases'],rows):
    assert norm(' '.join(rs))==norm(p['text'])
    scene_offset=offset;tokens=norm(p['text']);by_scene[p['scene']]=[matched[i] for i in range(offset,offset+len(tokens))]
    for i,text in enumerate(rs):
        n=len(norm(text));start=p['start'] if i==0 else max(p['start'],matched[offset]['start']);offset+=n
        end=p['end'] if i==len(rs)-1 else min(p['end'],matched[offset]['start'])
        assert start<end,(text,start,end)
        assert 3<=len(text.split())<=7,(text,len(text.split()))
        caps.append({'scene':p['scene'],'start':round(start,6),'end':round(end,6),'text':text})
assert offset==len(ref)
for x,y in zip(caps,caps[1:]):assert x['end']<=y['start']
scenes={s['scene']:s for s in d['scenes']}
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
 'implementations':{'card':anchor(2,'card'),'bank':anchor(2,'bank'),'interface':anchor(2,'interface'),'single':anchor(2,'one',1),'name_control':anchor(2,'parameter')},
 'ambiguity':{'rule':anchor(3,'rule'),'ambiguous':anchor(3,'ambiguous'),'fail':anchor(3,'fails')},
 'primary':{'label':anchor(4,'primary'),'prefer':anchor(4,'prefers'),'card':anchor(4,'card'),'eligible':anchor(4,'eligible'),'single':anchor(4,'single')},
 'qualifier':{'bank':anchor(5,'bank'),'label':anchor(5,'qualifier'),'narrow':anchor(5,'narrows'),'primary':anchor(5,'primary'),'constraint':anchor(5,'constraint')},
 'proof':{'verify':anchor(6,'verify'),'failure':anchor(6,'failure'),'selections':anchor(6,'selections'),'filter':anchor(6,'filter'),'preference':anchor(6,'preference'),
          'complete':round(min(end(6,'preference')+.05,d['recap_hold_start']-.05),6)}
}
d['captions']=caps;d['scene_cues_absolute']=anchors
d['recap_cues_absolute']={'complete':anchors['proof']['complete'],'recap_hold_start':d['recap_hold_start'],'recap_hold_end':d['recap_hold_end']}
d['caption_method']='Final unprompted small.en observed word windows, exact sample-derived outer scene/cue edges, no evenly divided estimates. Raw ASR unchanged; explicit display mappings retained separately.'
d['narration_sha256']=hashlib.sha256((R.parent.parent/'narration.wav').read_bytes()).hexdigest()
d['anchor_method']='Observed final ASR word onsets for the three distinct examples; complete=preference word end+.05s capped before the sample-derived full2sreadinghold. Filter/preference illustrates qualifier constraints and eligible-candidate primary preference for this controlled single-valued injection, not a universal framework call order or runtime performance.'
(R.parent/'timing.json').write_text(json.dumps(d,indent=2)+'\n')
record={'changes':changes,'raw_asr_score_unchanged':True,'narration_sha256':d['narration_sha256'],
        'caption_count':len(caps),'caption_word_range':[min(len(c['text'].split()) for c in caps),max(len(c['text'].split()) for c in caps)],
        'sample_edge_clamping':'All words/caption edges are clamped inside exact source utterances. Early recognized Thanks onset remains untouched in raw ASR; the closing cue starts at the actual source segment.',
        'anchor_semantics':d['anchor_method'],'perceptual_acceptance':'UNVERIFIED'}
(R/'alignment-mappings.json').write_text(json.dumps(changes,indent=2)+'\n')
(R/'alignment-provenance.json').write_text(json.dumps(record,indent=2)+'\n')
def stamp(t):
    ms=round(t*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
(R.parent.parent/'subtitles.srt').write_text(''.join(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(caps,1)))
print(json.dumps({'duration':d['duration'],'caption_count':len(caps),'hook':caps[0],'anchors':anchors,'hold':[d['recap_hold_start'],d['recap_hold_end']],'mappings':changes},indent=2))
