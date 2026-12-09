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
inspected=[{'tag':'replace','expected':['postconstruct'],'observed':['post','construct']},{'tag':'replace','expected':['postconstruct'],'observed':['post','construct']},{'tag':'replace','expected':['invalid'],'observed':['in','valid']}]
assert [{k:c[k] for k in ['tag','expected','observed']} for c in changes]==inspected,('Unexpected actualASR difference requiresinspection',changes)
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
rows=[
 ['Your constructor and PostConstruct','run at different times.'],
 ['Here, the constructor runs before setter injection.','Spring then supplies our configuration dependency.'],
 ['Spring invokes the Jakarta PostConstruct callback','to validate our injected configuration.'],
 ['Invalid configuration fails initialization.','Valid configuration lets startup continue.'],
 ['The whole application may not be ready.','Transactional proxy advice is not guaranteed','during this callback.'],
 ['Real context tests verify','the order and both outcomes.','Construct, inject, validate, then use the bean.'],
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
 value=found[occurrence]['end' if ending else 'start'];return round(max(phrases[scene]['start'],min(phrases[scene]['end'],value)),6)
cues={
 'construction':{'constructor':anchor(2,'constructor'),'setter':anchor(2,'setter'),'supplies':anchor(2,'supplies'),'dependency':anchor(2,'dependency')},
 'callback':{'invokes':anchor(3,'invokes'),'jakarta':anchor(3,'jakarta'),'postconstruct':anchor(3,'postconstruct'),'validate':anchor(3,'validate'),'injected':anchor(3,'injected'),'configuration':anchor(3,'configuration')},
 'outcomes':{'invalid':anchor(4,'invalid'),'fails':anchor(4,'fails'),'valid':anchor(4,'valid'),'startup':anchor(4,'startup'),'continue':anchor(4,'continue')},
 'boundaries':{'whole':anchor(5,'whole'),'application':anchor(5,'application'),'ready':anchor(5,'ready'),'transactional':anchor(5,'transactional'),'not':anchor(5,'not',1),'callback':anchor(5,'callback')},
 'proof':{'tests':anchor(6,'tests'),'order':anchor(6,'order'),'outcomes':anchor(6,'outcomes'),'construct':anchor(6,'construct'),'inject':anchor(6,'inject'),'validate':anchor(6,'validate'),'use':anchor(6,'use'),'bean':anchor(6,'bean'),'complete':round(min(anchor(6,'bean',ending=True)+.05,d['recap_hold_start']-.05),6)}
}
assert cues['outcomes']['valid']>cues['outcomes']['invalid']
outcome_words=[w for w in by_scene[4] if w['token'] in ['invalid','valid']]
assert [w['token'] for w in outcome_words]==['invalid','valid']
d['captions']=captions;d['scene_cues_absolute']=cues
d['recap_cues_absolute']={'complete':cues['proof']['complete'],'recap_hold_start':d['recap_hold_start'],'recap_hold_end':d['recap_hold_end']}
d['narration_sha256']=hashlib.sha256((R.parent.parent/'narration.wav').read_bytes()).hexdigest()
d['caption_method']='Actual final unprompted small.en word windows with exact source-segment outer edges. Three inspected identical-letter boundary maps: PostConstruct twice and in+valid→invalid once. Raw ASR/times/WER preserved. No uniformly divided estimates.'
d['anchor_method']='Observed speech word onsets/endings for constructor/setter supply, Jakarta callback invocation/validation, invalid/valid outcomes, all-beans/proxy boundary and actual tests/recap. These are edit cues, not Spring runtime measurements.'
(R.parent/'timing.json').write_text(json.dumps(d,indent=2)+'\n')
zero=[{'word':w['word'],'start':w['start'],'end':w['end']} for s in a['segments'] for w in s['words'] if w['end']<=w['start']]
thanks=[w for s in a['segments'] for w in s['words'] if norm(w['word'])==['thanks']]
record={'changes':changes,'mapping_windows':mapping_windows,'mapping_index_semantics':'Token indexes in untouched normalized raw ASR and reference; apply replacements in reverse observed index order.','orthographic_scope':'Joining observed token letters yields the exact intended token. Invalid source03/04stage audio is unchanged from prior correctly recognized candidate; no beings→beans semantic mapping accepted.','outcome_word_windows':outcome_words,'valid_outcome_cue_after_invalid_compound':True,'raw_asr_score_unchanged':True,'narration_sha256':d['narration_sha256'],'caption_count':len(captions),'caption_word_range':[min(len(c['text'].split()) for c in captions),max(len(c['text'].split()) for c in captions)],'display_minimum_caption_duration_seconds':min(c['end']-c['start'] for c in captions),'raw_zero_duration_words':zero,'raw_thanks_word':thanks,'actual_thanks_segment_start':d['thanks_start'],'sample_edge_clamping':'Outer caption/anchor bounds follow exact source segment sample edits. Raw ASR, including approximate outro onset, remains untouched.','anchor_semantics':d['anchor_method'],'perceptual_acceptance':'Manual approval pending; no auditory acceptance performed.'}
(R/'alignment-mappings.json').write_text(json.dumps(changes,indent=2)+'\n');(R/'alignment-provenance.json').write_text(json.dumps(record,indent=2)+'\n')
def stamp(value):
 ms=round(value*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
(R.parent.parent/'subtitles.srt').write_text(''.join(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(captions,1)))
print(json.dumps({'duration':d['duration'],'caption_count':len(captions),'minimum_caption_seconds':record['display_minimum_caption_duration_seconds'],'captions':captions,'anchors':cues,'hold':[d['recap_hold_start'],d['recap_hold_end']],'raw_zero_duration_words':zero},indent=2))
