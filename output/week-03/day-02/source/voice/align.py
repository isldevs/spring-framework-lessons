"""Bind exact-script phrase captions to observed unprompted small.en windows.

Only two inspected Java compound-name spacing differences are mapped. The raw
recognition and raw WER remain intact; no evenly divided timing is generated.
"""
from pathlib import Path
import difflib,hashlib,json,re
R=Path(__file__).resolve().parent
d=json.loads((R.parent/'timing.json').read_text());a=json.loads((R/'asr.json').read_text())
norm=lambda s:re.findall(r'[a-z0-9]+',s.lower().replace("'",'').replace('’',''))
raw=[dict(w,token=t) for s in a['segments'] for w in s['words'] for t in norm(w['word'])]
reference=[t for p in d['phrases'] for t in norm(p['text'])];hypothesis=[w['token'] for w in raw]
changes=[]
for tag,i,j,k,l in difflib.SequenceMatcher(None,reference,hypothesis,autojunk=False).get_opcodes():
 if tag!='equal':changes.append({'tag':tag,'expected':reference[i:j],'observed':hypothesis[k:l]})
allowed=[{'tag':'replace','expected':['beanpostprocessor'],'observed':['bean','post','processor']},{'tag':'replace','expected':['beanfactorypostprocessor'],'observed':['bean','factory','post','processor']}]
assert changes==allowed,('Unexpected ASR change requires actual inspection',changes)
words=[];i=0;mapping_windows=[]
while i<len(raw):
 found=False
 for row in allowed:
  n=len(row['observed'])
  if [w['token'] for w in raw[i:i+n]]==row['observed']:
   words.append({'token':row['expected'][0],'word':row['expected'][0],'start':raw[i]['start'],'end':raw[i+n-1]['end']})
   mapping_windows.append(dict(row,start=raw[i]['start'],end=raw[i+n-1]['end'],timing='Union of actual compound-word ASR windows; no split or estimated subword timing.'))
   i+=n;found=True;break
 if not found:words.append(raw[i]);i+=1
assert reference==[w['token'] for w in words]
matched=dict(enumerate(words))
rows=[
 ['Spring can change your bean','before you use it.'],
 ['BeanPostProcessor works on instances.','BeanFactoryPostProcessor works on metadata.'],
 ['Our before hook runs, then initialization.','After initialization, our processor returns','a compatible wrapper.'],
 ['The context exposes the wrapper','through the same interface.','It delegates to the initialized target','and adds a prefix.'],
 ['Not every processor wraps beans.','Advanced proxy creation can happen','at other stages.'],
 ['Real context tests verify','the replacement and delegation.','Follow the instance through initialization','to the caller.'],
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
 'distinction':{'instance':anchor(2,'instances'),'metadata':anchor(2,'metadata')},
 'pipeline':{'before':anchor(3,'before'),'initialization':anchor(3,'initialization'),'after':anchor(3,'after'),'returns':anchor(3,'returns'),'wrapper':anchor(3,'wrapper')},
 'exposed':{'context':anchor(4,'context'),'interface':anchor(4,'interface'),'delegates':anchor(4,'delegates'),'prefix':anchor(4,'prefix')},
 'boundaries':{'not_every':anchor(5,'not'),'advanced':anchor(5,'advanced'),'stages':anchor(5,'stages')},
 'proof':{'tests':anchor(6,'tests'),'replacement':anchor(6,'replacement'),'delegation':anchor(6,'delegation'),'follow':anchor(6,'follow'),'initialization':anchor(6,'initialization'),'caller':anchor(6,'caller'),
          'complete':round(min(anchor(6,'caller',ending=True)+.05,d['recap_hold_start']-.05),6)}
}
d['captions']=captions;d['scene_cues_absolute']=cues
d['recap_cues_absolute']={'complete':cues['proof']['complete'],'recap_hold_start':d['recap_hold_start'],'recap_hold_end':d['recap_hold_end']}
d['narration_sha256']=hashlib.sha256((R.parent.parent/'narration.wav').read_bytes()).hexdigest()
d['caption_method']='Observed final unprompted small.en word windows plus exact sample-derived source utterance edges. Two inspected compound-name spacing mappings only; raw ASR and raw WER unchanged; no uniformly divided estimated timing.'
d['anchor_method']='Observed ASR word onsets/endings for instance/metadata distinction, before/init/after callbacks, wrapper return/exposure/delegation, advanced-boundary qualification and test proof. Explanatory edit cues, not Spring runtime/performance measurements.'
(R.parent/'timing.json').write_text(json.dumps(d,indent=2)+'\n')
zero=[{'word':w['word'],'start':w['start'],'end':w['end']} for s in a['segments'] for w in s['words'] if w['end']<=w['start']]
thanks=[w for s in a['segments'] for w in s['words'] if norm(w['word'])==['thanks']]
record={'changes':changes,'mapping_windows':mapping_windows,'raw_asr_score_unchanged':True,'narration_sha256':d['narration_sha256'],'caption_count':len(captions),'caption_word_range':[min(len(c['text'].split()) for c in captions),max(len(c['text'].split()) for c in captions)],'display_minimum_caption_duration_seconds':min(c['end']-c['start'] for c in captions),'raw_zero_duration_words':zero,'raw_thanks_word':thanks,'actual_thanks_segment_start':d['thanks_start'],'sample_edge_clamping':'Caption/anchor outer bounds use exact source segment samples. Raw ASR is unchanged, including its approximate outro onset inside the intentional reading hold and a zero-duration Bean token inside the compound name.','anchor_semantics':d['anchor_method'],'perceptual_acceptance':'Manual approval pending; no auditory acceptance performed.'}
(R/'alignment-mappings.json').write_text(json.dumps(changes,indent=2)+'\n');(R/'alignment-provenance.json').write_text(json.dumps(record,indent=2)+'\n')
def stamp(value):
 ms=round(value*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
(R.parent.parent/'subtitles.srt').write_text(''.join(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(captions,1)))
print(json.dumps({'duration':d['duration'],'caption_count':len(captions),'minimum_caption_seconds':record['display_minimum_caption_duration_seconds'],'captions':captions,'anchors':cues,'hold':[d['recap_hold_start'],d['recap_hold_end']],'raw_zero_duration_words':zero},indent=2))
