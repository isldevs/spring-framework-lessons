"""Exact-script captions bound to actual unprompted small.en word windows.
Only inspected identical-letter word boundaries are mapped; raw ASR/WER untouched.
"""
from pathlib import Path
import difflib,hashlib,json,re
R=Path(__file__).resolve().parent
d=json.loads((R.parent/'timing.json').read_text());a=json.loads((R/'asr.json').read_text())
norm=lambda s:re.findall(r'[a-z0-9]+',s.lower().replace("'",'').replace('’',''))
raw=[dict(w,token=t) for s in a['segments'] for w in s['words'] for t in norm(w['word'])]
for i,w in enumerate(raw):w['raw_token_index']=i
reference=[t for p in d['phrases'] for t in norm(p['text'])];hypothesis=[w['token'] for w in raw]
changes=[]
for tag,i,j,k,l in difflib.SequenceMatcher(None,reference,hypothesis,autojunk=False).get_opcodes():
 if tag!='equal':changes.append({'tag':tag,'expected':reference[i:j],'observed':hypothesis[k:l],'reference_token_start':i,'reference_token_end_exclusive':j,'observed_token_start':k,'observed_token_end_exclusive':l})
reviewed=R/'inspected-mappings.json'
inspected=json.loads(reviewed.read_text()) if reviewed.exists() else []
assert changes==inspected,('Unexpected actualASR difference requires inspection',changes)
# Indices refer to the untouched normalized raw stream, so repeated compounds
# are unambiguous; downstream audits can apply changes in reverse index order.
check=hypothesis.copy()
for c in reversed(changes):
 k=c['observed_token_start'];l=c['observed_token_end_exclusive'];assert check[k:l]==c['observed'];check[k:l]=c['expected']
assert check==reference
by_raw={c['observed_token_start']:c for c in changes};words=[];mapping_windows=[];i=0
while i<len(raw):
 if i in by_raw:
  c=by_raw[i];last=c['observed_token_end_exclusive'];assert len(c['expected'])==1 and ''.join(c['expected'])==''.join(c['observed'])
  w={'token':c['expected'][0],'word':c['expected'][0],'start':raw[i]['start'],'end':raw[last-1]['end'],'raw_token_indexes':list(range(i,last))};words.append(w)
  mapping_windows.append(dict(c,start=w['start'],end=w['end'],timing='Union of actual observed windows for identical-letter orthographic boundary; no estimated subword split.'));i=last
 else:words.append(raw[i]);i+=1
assert reference==[w['token'] for w in words]
matched=dict(enumerate(words))
rows=json.loads((R/'caption-parts.json').read_text())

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
 value=found[occurrence]['end' if ending else 'start'];return round(max(phrases[scene]['start'],min(phrases[scene]['end'],value)),6)
cues={
 'create':{'refresh':anchor(2,'refresh'),'creates':anchor(2,'creates'),'eager':anchor(2,'eager'),'check':anchor(2,'check')},
 'failure':{'invalid':anchor(3,'invalid'),'throw':anchor(3,'throw'),'wrap':anchor(3,'wraps'),'rootcause':anchor(3,'root'),'context':anchor(3,'context'),'cannot':anchor(3,'cannot'),'finish':anchor(3,'finish'),'starting':anchor(3,'starting')},
 'lazy':{'later':anchor(4,'later'),'running':anchor(4,'running'),'active':anchor(4,'active')},
 'corrected':{'endpoint':anchor(5,'endpoint'),'new':anchor(5,'new'),'initializes':anchor(5,'initializes')},
 'proof':{'tests':anchor(6,'tests'),'three':anchor(6,'three'),'rootcause':anchor(6,'root'),'fix':anchor(6,'fix'),'retry':anchor(6,'retry'),'complete':round(min(anchor(6,'startup',ending=True)+.05,d['recap_hold_start']-.05),6)}
}
def observed_anchor_word(scene,key,value):
 token={'wrap':'wraps','rootcause':'root'}.get(key,key)
 found=[w for w in by_scene[scene] if w['token']==token and round(max(phrases[scene]['start'],min(phrases[scene]['end'],w['start'])),6)==value]
 assert len(found)==1,(scene,key,value,found)
 return found[0]
anchor_windows={group:{key:observed_anchor_word(scene,key,value) for key,value in entries.items() if key!='complete'} for (group,entries),scene in zip(cues.items(),[2,3,4,5,6])}
assert cues['failure']['rootcause']>cues['failure']['throw']
assert cues['failure']['cannot']>cues['failure']['wrap']
d['captions']=captions;d['scene_cues_absolute']=cues
d['recap_cues_absolute']={'complete':cues['proof']['complete'],'recap_hold_start':d['recap_hold_start'],'recap_hold_end':d['recap_hold_end']}
d['narration_sha256']=hashlib.sha256((R.parent.parent/'narration.wav').read_bytes()).hexdigest()
d['caption_method']='Actual final unprompted small.en word windows plus exact source segment sample edges. Inspected identical-letter word boundary mappings only; raw ASR/times/WER preserved. No uniformly divided estimates.'
d['anchor_method']='Observed speech word onsets/endings for eager singleton creation/configuration check, callback throw/wrapping/refresh abort, later lazy failure with active context, corrected fresh context and actual tests/recap. Narrative edit cues, not Spring runtime measurements.'
(R.parent/'timing.json').write_text(json.dumps(d,indent=2)+'\n')
zero=[{'word':w['word'],'start':w['start'],'end':w['end']} for s in a['segments'] for w in s['words'] if w['end']<=w['start']]
thanks=[w for s in a['segments'] for w in s['words'] if norm(w['word'])==['thanks']]
record={'changes':changes,'mapping_windows':mapping_windows,'mapping_index_semantics':'Token indexes in untouched normalized raw ASR and reference; apply replacements in reverse observed index order.','orthographic_scope':'Joining inspected observed token letters yields the exact intended token; no semantic substitutions accepted.','anchor_word_windows':anchor_windows,'raw_asr_score_unchanged':True,'narration_sha256':d['narration_sha256'],'caption_count':len(captions),'caption_word_range':[min(len(c['text'].split()) for c in captions),max(len(c['text'].split()) for c in captions)],'display_minimum_caption_duration_seconds':min(c['end']-c['start'] for c in captions),'raw_zero_duration_words':zero,'raw_thanks_word':thanks,'actual_thanks_segment_start':d['thanks_start'],'sample_edge_clamping':'Outer caption/anchor bounds follow exact source segment sample edits. Raw ASR, including approximate outro onset, remains untouched.','anchor_semantics':d['anchor_method'],'perceptual_acceptance':'Manual approval pending; no auditory acceptance performed.'}
(R/'alignment-mappings.json').write_text(json.dumps(changes,indent=2)+'\n');(R/'alignment-provenance.json').write_text(json.dumps(record,indent=2)+'\n')
def stamp(value):
 ms=round(value*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
(R.parent.parent/'subtitles.srt').write_text(''.join(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(captions,1)))
print(json.dumps({'duration':d['duration'],'caption_count':len(captions),'minimum_caption_seconds':record['display_minimum_caption_duration_seconds'],'captions':captions,'anchors':cues,'hold':[d['recap_hold_start'],d['recap_hold_end']],'raw_zero_duration_words':zero},indent=2))
