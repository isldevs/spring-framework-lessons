#!/usr/bin/env python3
"""Original iSLDevs Pillow animation of Spring bean initialization.

The illustrated field states and lifecycle order were recorded in real Spring tests.
Setter population is this example; constructor injection occurs during construction.
The custom observer returns the original bean, without universal proxy claims.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import argparse, hashlib, json, math, subprocess
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
ASSETS=Path(__file__).resolve().parent/'assets'
W,H,FPS=1080,1920,60
NAVY='#090F20';WHITE='#FFFFFF';BLUE='#0866FF';CYAN='#5CDDFA';PURPLE='#B397FF';GREEN='#94E568';RED='#FF7D91';MUTED='#ADBCD2';CARD='#112137';EDGE='#2B3F5D'
HOOK='Creating a bean is only the beginning.'
CAPTION_REGION=[90,1295,990,1505]
HEADLINE_ROI=[100,450,990,910]
TECHNICAL_ROI=[100,930,980,1275]
FONTS={};TEXT_BOUNDS=[];SHAPE_BOUNDS=[];CAPTION_LAYOUTS=[];CAPTION_CACHE={}
RECORD=True

def font(size,bold=False,mono=False,weight=None):
    weight=weight or (800 if bold else 500);key=(size,mono,weight)
    if key not in FONTS:
        f=ImageFont.truetype(str(ASSETS/('DejaVuSansMono.ttf' if mono else 'Inter-Variable.ttf')),size)
        if not mono:f.set_variation_by_axes([32,weight])
        FONTS[key]=f
    return FONTS[key]

def txt(im,s,x,y,size=44,color=WHITE,bold=False,mono=False,center=False,weight=None):
    d=ImageDraw.Draw(im);f=font(size,bold,mono,weight)
    if center:x-=d.textlength(s,font=f)/2
    x,y=round(x),round(y);b=d.textbbox((x,y),s,font=f)
    if RECORD:TEXT_BOUNDS.append({'text':s,'bbox':list(b),'size':size,'weight':weight or(800 if bold else 500)})
    d.text((x,y),s,font=f,fill=color)

def lines(im,items,x,y,size=44,color=WHITE,bold=False,mono=False,gap=1.2,center=False,weight=None):
    for i,s in enumerate(items):txt(im,s,x,y+i*size*gap,size,color,bold,mono,center,weight)
def box(im,xy,fill=CARD,outline=EDGE,r=20,width=2):
    xy=list(map(round,xy));ImageDraw.Draw(im).rounded_rectangle(xy,r,fill,outline,width)
    if RECORD:SHAPE_BOUNDS.append({'bbox':xy,'kind':'box'})
def line(im,pts,color=CYAN,width=4):ImageDraw.Draw(im).line(pts,fill=color,width=width,joint='curve')
def ease(v):v=max(0,min(1,v));return v*v*(3-2*v)
def reveal(t,start,duration=.25):return ease((t-start)/duration)
def arrow(im,a,b,p=1,color=CYAN,width=5):
    p=max(0,min(1,p));e=(a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p);line(im,[a,e],color,width)
    if p>.01:
        ang=math.atan2(b[1]-a[1],b[0]-a[0]);n=13
        line(im,[(e[0]-n*math.cos(ang-.55),e[1]-n*math.sin(ang-.55)),e,(e[0]-n*math.cos(ang+.55),e[1]-n*math.sin(ang+.55))],color,width)
def check(im,x,y,color=GREEN):line(im,[(x-12,y),(x-3,y+12),(x+15,y-14)],color,5)
def cross(im,x,y,color=RED):line(im,[(x-10,y-10),(x+10,y+10)],color,4);line(im,[(x-10,y+10),(x+10,y-10)],color,4)

def make_bg():
    yy,xx=np.mgrid[0:H,0:W];glow=np.exp(-(((xx-800)/780)**2+((yy-1000)/1000)**2));a=np.zeros((H,W,3),np.uint8)
    for k,(b,v) in enumerate(zip((9,15,32),(4,8,15))):a[:,:,k]=b+v*glow
    return Image.fromarray(a)
BG=make_bg()

def caption_layout(text):
    f=font(52,weight=700);d=ImageDraw.Draw(BG);rows=[];row=''
    if text==HOOK:rows=['Creating a bean is','only the beginning.']
    else:
        for word in text.split():
            candidate=(row+' '+word).strip();b=d.textbbox((0,0),candidate,font=f)
            if b[2]-b[0]>788 and row:rows.append(row);row=word
            else:row=candidate
        if row:rows.append(row)
    if len(rows)>2:raise ValueError(('Caption needs shorter phrase',text,rows))
    dims=[d.textbbox((0,0),s,font=f) for s in rows];widths=[b[2]-b[0] for b in dims];heights=[b[3]-b[1] for b in dims]
    if max(widths,default=0)>788:raise ValueError(('Caption word too wide',text))
    rh=sum(heights)+10*(len(rows)-1)+28;rw=max(widths,default=0)+52
    left=round(540-rw/2);top=round(1380-rh/2);rect=[left,top,left+rw,top+rh]
    bounds=[];origins=[];y=top+14
    for s,b,w,h in zip(rows,dims,widths,heights):
        x=round(540-w/2);bounds.append([x,y,x+w,y+h]);origins.append([x-b[0],y-b[1]]);y+=h+10
    out={'text_lines':rows,'text_bounds':bounds,'rect':rect,'origins':origins,'font_size':52,'weight':700,'opacity':.82,'alpha':209,'padding':[26,14],'corner_radius':12,'max_width':840,'center':[540,1380]}
    assert 90<=rect[0]<rect[2]<=990 and 250<=rect[1]<rect[3]<=1520,('Unsafe caption',text,out)
    return out

def caption(im,text):
    if text not in CAPTION_CACHE:
        layout=caption_layout(text);overlay=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(overlay)
        d.rounded_rectangle(tuple(layout['rect']),12,fill=(0,0,0,209))
        for s,origin in zip(layout['text_lines'],layout['origins']):d.text(tuple(origin),s,font=font(52,weight=700),fill=(255,255,255,255))
        CAPTION_CACHE[text]=(overlay,layout)
    overlay,layout=CAPTION_CACHE[text]
    im.paste(Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB'))
    if RECORD:
        for s,b in zip(layout['text_lines'],layout['text_bounds']):TEXT_BOUNDS.append({'text':s,'bbox':b,'size':52,'weight':700,'caption':True})
        CAPTION_LAYOUTS.append({'text':text,**layout})
    return layout

def base(title):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True)
    lines(im,title,110,420,66,WHITE,True,gap=1.08);return im

def code_run(im,runs,x,y,size=38):
    d=ImageDraw.Draw(im);f=font(size,mono=True)
    for s,color in runs:txt(im,s,x,y,size,color,mono=True);x+=d.textlength(s,font=f)

def node(im,title,xy,color=PURPLE,sub=None,size=40):
    x,y,x2,y2=xy;box(im,xy,fill='#16352E' if color==GREEN else CARD,outline=color,r=18,width=3)
    txt(im,title,(x+x2)/2,y+18,size,color,True,center=True)
    if sub:txt(im,sub,(x+x2)/2,y2-48,32,WHITE,center=True)


def headline_geometry():
    d=ImageDraw.Draw(BG);out=[]
    for i,(s,size) in enumerate([('How Spring',104),('Brings Beans',104),('To Life',104)]):
        x=128 if i==2 else 110;y=475+i*150
        out.append({'text':s,'size':size,'origin':[x,y],'bbox':list(d.textbbox((x,y),s,font=font(size,weight=900)))})
    return out

def cover_headline(im):
    for item in headline_geometry():
        x,y=item['origin'];b=item['bbox']
        if item['text']=='To Life':box(im,(b[0]-18,b[1]-8,b[2]+18,b[3]+8),BLUE,None,20)
        txt(im,item['text'],x,y,item['size'],WHITE,weight=900)

def bean_card(im,y=640,populated=False,initialized=False,cover_mode=False,t=None,creation=True):
    # Only the repository slot is missing: Trace already came through construction.
    box(im,(110,y,970,y+330),outline=PURPLE,r=20,width=3)
    if creation:code_run(im,[('new ',PURPLE),('LifecycleBean',WHITE),('(',WHITE),('trace',CYAN),(')',WHITE)],140,y+20,40)
    else:txt(im,'LifecycleBean · same object',140,y+20,42,PURPLE,True)
    txt(im,'repository: '+('Repository' if populated else 'null'),140,y+103,42,GREEN if populated else MUTED,mono=True)
    txt(im,'initialized: '+('true' if initialized else 'false'),140,y+171,42,GREEN if initialized else WHITE,mono=True)
    txt(im,'Demo fields · setter example',140,y+260,35,MUTED)
    if cover_mode and t is not None:
        d=ImageDraw.Draw(im);x0=140;x1=935;q=(t/.9)%1;cx=x0+(x1-x0)*q
        line(im,[(x0,y+83),(x1,y+83)],CYAN,3);d.ellipse((cx-5,y+78,cx+5,y+88),fill=WHITE)

def cover_base(t=0):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True);cover_headline(im);bean_card(im,945,False,False,True,t);return im

def cover():
    im=cover_base();caption(im,HOOK);return im

def anchors(data):
    a={k+'_'+n:float(v) for k,d in data['scene_cues_absolute'].items() for n,v in d.items()}
    a['recap_complete']=float(data['recap_cues_absolute']['complete']);return a

def pick(a,*keys):
    for key in keys:
        if key in a:return a[key]
    raise KeyError('Actual word cue missing: '+','.join(keys))

def opening_visual(t,data):
    if t<=1:return cover_base(t)
    p=ease(t-1);im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True)
    old=Image.new('RGBA',(W,H),(0,0,0,0));cover_headline(old)
    old.putalpha(old.getchannel('A').point(lambda a:round(a*(1-ease((t-1)/.45)))))
    im=Image.alpha_composite(im.convert('RGBA'),old).convert('RGB')
    if t>=1.5:
        layer=Image.new('RGBA',(W,H),(0,0,0,0));lines(layer,['Constructed is not','fully initialized.'],110,420,66,WHITE,True,gap=1.08)
        layer.putalpha(layer.getchannel('A').point(lambda a:round(a*ease((t-1.5)/.5))))
        im=Image.alpha_composite(im.convert('RGBA'),layer).convert('RGB')
    bean_card(im,945-300*p,False,False,True,t);return im

def tile(im,title,xy,color=PURPLE,sub=None,size=43,mono=False):
    x,y,x2,y2=xy;box(im,xy,fill='#16352E' if color==GREEN else CARD,outline=color,r=18,width=3)
    txt(im,title,(x+x2)/2,y+16,size,color,True,mono=mono,center=True)
    if sub:txt(im,sub,(x+x2)/2,y2-48,34,WHITE,center=True)

def population_scene(t,data):
    a=anchors(data);im=base(['Constructed is not','fully initialized.'])
    supply=pick(a,'population_supplies','object_supply','population_supply','setter_supply')
    setter=pick(a,'object_setter','population_setter','setter_setter')
    populated=t>=supply+.25
    bean_card(im,640,populated,False,creation=not populated)
    if t>=setter:
        txt(im,'setRepository(repo)',110,995,36,CYAN,mono=True)
        tile(im,'Repository',(110,1060,970,1265),CYAN,'Spring resolves this dependency',44)
        arrow(im,(850,1045),(850,985),reveal(t,supply,.35),CYAN)
    return im

def initialization_scene(t,data):
    a=anchors(data);im=base(['Process before init.','Then initialize.'])
    before=pick(a,'initialization_before','callbacks_before','before_processor')
    callback=pick(a,'initialization_callback','callbacks_callback','callback_callback')
    flag=pick(a,'initialization_flag','callbacks_flag','callback_flag')
    bean_card(im,640,True,t>=flag,creation=False)
    box(im,(110,1000,970,1275),outline=PURPLE)
    txt(im,'BeanPostProcessor: before',140,1019,39,PURPLE,True)
    if t>=callback:
        txt(im,'→ afterPropertiesSet()',140,1080,40,CYAN,mono=True)
        txt(im,'checks repository',140,1147,37,WHITE)
    elif t>=before:
        txt(im,'repository present',140,1103,39,WHITE)
        txt(im,'initialized is still false',140,1175,37,MUTED)
    if t>=flag:txt(im,'initialized = true',140,1205,37,GREEN,mono=True)
    return im

def after_scene(t,data):
    a=anchors(data);im=base(['Post-process,','then normal use.'])
    after=pick(a,'after_processing_after','after_processing','processing_after','after_after')
    use=pick(a,'after_processing_uses','after_use','processing_use','after_application')
    box(im,(110,630,970,905),outline=PURPLE,r=20,width=3)
    txt(im,'LifecycleBean',140,650,46,PURPLE,True)
    txt(im,'repository: Repository',140,729,41,GREEN,mono=True)
    txt(im,'initialized: true',140,802,41,GREEN,mono=True)
    if t>=after:
        arrow(im,(540,917),(540,945),reveal(t,after,.25),PURPLE)
        tile(im,'After-init processor',(110,950,970,1070),PURPLE,'returns the original object here',42)
    if t>=use:
        arrow(im,(540,1080),(540,1108),reveal(t,use,.25),CYAN)
        box(im,(110,1115,970,1275),fill='#16352E',outline=GREEN,r=18,width=3)
        txt(im,'getBean(...) → use()',540,1128,43,GREEN,mono=True,center=True)
        txt(im,'ready:repository',540,1205,37,WHITE,mono=True,center=True)
    return im

def boundaries_scene(t,data):
    a=anchors(data);im=base(['Two timing boundaries.'])
    constructor=pick(a,'boundaries_constructor','timing_constructor','qualification_constructor')
    during=pick(a,'boundaries_construction','timing_construction','qualification_construction')
    lazy=pick(a,'boundaries_lazy','timing_lazy','qualification_lazy')
    request=pick(a,'boundaries_requested','timing_requested','qualification_requested')
    txt(im,'Constructor injection',110,630,44,CYAN,True)
    tile(im,'Repository',(110,710,455,855),CYAN,None,42)
    tile(im,'Constructor',(610,710,970,855),PURPLE,None,42)
    arrow(im,(475,780),(590,780),reveal(t,constructor,.35),CYAN)
    if t>=during:txt(im,'Dependency present during construction',110,894,39,GREEN,True)
    if t>=lazy:
        txt(im,'@Lazy can defer this creation',110,997,40,PURPLE,True)
        tile(im,'Target definition',(110,1060,455,1265),PURPLE,'after refresh',36)
    if t>=request:
        txt(im,'lookup',532,1101,32,CYAN,True,center=True)
        arrow(im,(475,1160),(590,1160),reveal(t,request,.35),CYAN)
        
        if t>=request+.25:tile(im,'Bean instance',(610,1060,970,1265),GREEN,'created + initialized',38)
    return im

def recap(im,steps):
    txt(im,'App registers LifecycleConfig',110,585,37,CYAN,True)
    txt(im,'then calls context.refresh()',110,632,35,CYAN,mono=True)
    names=['Construct object','Populate repository','Process before init','Run init callback','Process after init','Ready → lookup and use']
    for i,title in enumerate(names[:steps]):
        y=690+i*96
        box(im,(130,y,950,y+76),fill='#16352E' if i==5 else CARD,outline=GREEN if i==5 else PURPLE if i in(2,4) else CYAN,r=15,width=2)
        txt(im,title,540,y+14,40,GREEN if i==5 else WHITE,True,center=True)
        if i:arrow(im,(540,y-17),(540,y-3),1,CYAN,4)

def proof_scene(t,data):
    a=anchors(data);im=base(['Three context tests.','Verified initialization.'])
    tests=pick(a,'proof_tests','verification_tests')
    sequence=pick(a,'proof_sequence','verification_sequence')
    ready=pick(a,'proof_ready','verification_ready')
    follow=pick(a,'proof_follow','verification_follow')
    if t<sequence:
        box(im,(110,640,970,1275),outline=GREEN)
        txt(im,'ACTUAL JUNIT RESULTS',140,665,35,GREEN,True)
        if t>=tests:
            txt(im,'Lifecycle order + ready state',145,770,43,GREEN,True)
            txt(im,'Lazy and constructor controls',145,880,40,WHITE,True)
            txt(im,'3 passed · 0 failed',540,1090,51,GREEN,True,center=True)
    else:
        n=2 if t<ready else 4 if t<follow else 5 if t<a['recap_complete'] else 6
        recap(im,n)
    return im

def thanks_scene(u):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True);lines(im,['Thanks for','watching.'],540,765,88,WHITE,True,center=True)
    line(im,[(315,1010),(315+450*min(1,u*4),1010)],CYAN,5);return im

def render_frame(t,data,with_caption=True):
    idx=next((i for i,s in enumerate(data['scenes']) if s['start']<=t<s['end']),6)
    sc=data['scenes'][idx];u=(t-sc['start'])/(sc['end']-sc['start'])
    if t<2:im=opening_visual(t,data)
    elif idx in (0,1):im=population_scene(t,data)
    elif idx==2:im=initialization_scene(t,data)
    elif idx==3:im=after_scene(t,data)
    elif idx==4:im=boundaries_scene(t,data)
    elif idx==5:im=proof_scene(t,data)
    else:im=thanks_scene(u)
    if with_caption:
        c=next((c for c in data['captions'] if c['start']<=t<c['end']),None)
        if c:caption(im,c['text'])
    return im
def write_styles(data):
    geom=headline_geometry();g=geom[2]['bbox'];sha=hashlib.sha256((ASSETS/'Inter-Variable.ttf').read_bytes()).hexdigest()
    thumb={'font_family':'Inter','font_weight':900,'font_sizes':[104,104,104],'font_axes':{'opsz':32,'wght':900},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'headline_lines':[v['text'] for v in geom],'headline_line_bounds':geom,'headline_bounds':[min(v['bbox'][0] for v in geom),min(v['bbox'][1] for v in geom),max(v['bbox'][2] for v in geom),max(v['bbox'][3] for v in geom)],'headline_roi':HEADLINE_ROI,'technical_roi':TECHNICAL_ROI,'highlight':{'background':BLUE,'corner_radius':20,'padding':[18,8],'bounds':[g[0]-18,g[1]-8,g[2]+18,g[3]+8]},'highlighted_phrase':'To Life','safe_area':[90,250,990,1520],'source_frame0_pixel_identical_to_cover':True,'opening_caption':HOOK,'caption_region':CAPTION_REGION,'stable_headline_seconds':[0,1],'technical_transition_seconds':[1,2]}
    sub={'font_family':'Inter','font_weight':700,'font_size':52,'font_axes':{'opsz':32,'wght':700},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'background':{'color':'#000000','opacity':.82,'alpha':209,'corner_radius':12},'padding':[26,14],'max_width':840,'center':[540,1380],'max_lines':2,'caption_region':CAPTION_REGION,'measurement':'Pillow ImageDraw.textbbox; actual glyph bounds; RGBA alpha_composite','line_gap':10}
    (ROOT/'thumbnail-style.json').write_text(json.dumps(thumb,indent=2)+'\n');(ROOT/'subtitle-style.json').write_text(json.dumps(sub,indent=2)+'\n')

def write_storyboard(data):
    actions=[
        ('Cover and instantiated object','All cover words visible fromframe0 with a separate exact spoken-hook caption. The repository slot is null and the demo initialized field false; Trace is already constructor-supplied instrumentation, not depicted as missing. Cyan construction marker moves from1/60s. The same object panel moves1–2s into the explanation.'),
        ('Setter population','The constructed LifecycleBean exists but its repository field is unpopulated. Spring resolves Repository and invokes @Autowired setRepository(repo); a reference travels into the object, changing only that field. The demo initialized field remains false.'),
        ('Before processing and init callback','The observer records before-init with repository present and initialized false. InitializingBean.afterPropertiesSet checks the repository and sets the demo application field initialized true. This is not a universal Spring internal status bit. The same object persists.'),
        ('After processing and normal use','Observer after-init runs on the initialized object. It returns the original reference in this demo; no universal proxy wrapping claim. Only then does application lookup/use show ready:repository.'),
        ('Timing boundaries','Separate verified controls: a repository parameter is already available inside constructor injection, while @Lazy leaves the target as a definition after refresh until lookup creates and initializes it. The target’s deferred creation does not imply an empty container.'),
        ('Real tests and progressive initialization recap','Show3actual passing context tests. Recap application register LifecycleConfig/refresh → construct → populate repository → process before init → run init callback → process after init → ready lookup/use. Completed overview is held for2s before the separate outro.'),
        ('Thanks','Brief Thanks for watching card follows the completed recap hold, inside the same MP4.')
    ]
    rows=['# Timed storyboard — Bean initialization','','The approved topic/date are preserved. All animation cues follow actual final narration word windows; no public internal curriculum numbering. Native1080×1920/60FPS, criticalsafearea90..990/250..1520.','','| Time(s) | Scene idea | Mechanism and qualification |','| --- | --- | --- |']
    for sc,(title,action) in zip(data['scenes'],actions):rows.append(f"| {sc['start']:.6f}–{sc['end']:.6f} | {title} | {action} |")
    rows+=['',f"Complete recap reading hold: **{data['recap_hold_start']:.6f}–{data['recap_hold_end']:.6f}s**, exactly2seconds before Thanks.",'','## Actual demonstrated events','','instantiated(repository absent,initialized false) → populated(present,false) → before-init(present,false) → initialized(present,true) → after-init(present,true) → used(present,true). The illustrated field names belong to LifecycleBean. Trace is constructor-supplied instrumentation. Only relevant target events are shown, not every Spring infrastructure callback.','','The actual observer returns the original bean; lookup identity and ready:repository are verified. Constructor injection is a separate construction-time control. The lazy target produces0events after refresh and5after lookup, not a general claim that all beans are eager or all injection occurs after construction. No performance benchmark.','','## Word-based edit cues','','```json',json.dumps(data['scene_cues_absolute'],indent=2),'```','','Inter900104pxwhiteheadline/blue#0866FFToLifehighlight; separate Inter70052px white captions on rounded black82%RGBA panels aroundY1380. Actual listening acceptance remains pending when unavailable; no source or image establishes auditory naturalness.']
    (ROOT/'storyboard.md').write_text('\n'.join(rows)+'\n')

def preflight(data):
    ROOT.joinpath('qa').mkdir(exist_ok=True);ROOT.joinpath('source/evidence').mkdir(exist_ok=True)
    cover().save(ROOT/'cover.png');write_styles(data);write_storyboard(data);TEXT_BOUNDS.clear();SHAPE_BOUNDS.clear();CAPTION_LAYOUTS.clear()
    samples=[c['start']+v for c in data['captions'] for v in [0,.001] if c['start']+v<data['duration']]+[max(c['start'],c['end']-.001) for c in data['captions']]+list(np.linspace(0,data['duration']-1/60,250))+[0,.5,1,1.25,1.5,1.75,2,2.3,2.5]+[t+v for t in anchors(data).values() for v in [-.001,.001,.3] if 0<=t+v<data['duration']]
    for t in samples:render_frame(float(t),data)
    bad=[b for b in TEXT_BOUNDS if b['bbox'][0]<90 or b['bbox'][1]<250 or b['bbox'][2]>990 or b['bbox'][3]>1520]
    bad_shapes=[b for b in SHAPE_BOUNDS if b['bbox'][0]<90 or b['bbox'][1]<250 or b['bbox'][2]>990 or b['bbox'][3]>1290]
    caption_overlap=[b for b in TEXT_BOUNDS if not b.get('caption') and b['bbox'][3]>CAPTION_REGION[1]]
    exact=np.array_equal(np.asarray(cover()),np.asarray(render_frame(0,data)))
    result={'samples':len(samples),'unique_text_bounds':len({(r['text'],tuple(r['bbox'])) for r in TEXT_BOUNDS}),'violations':bad,'shape_violations':bad_shapes,'caption_region_overlaps':caption_overlap,'source_frame0_cover_exact':bool(exact),'passed':not(bad or bad_shapes or caption_overlap) and bool(exact)}
    (ROOT/'source/evidence/layout-preflight.json').write_text(json.dumps(result,indent=2)+'\n');(ROOT/'source/evidence/caption-layouts.json').write_text(json.dumps(CAPTION_LAYOUTS,indent=2)+'\n')
    assert result['passed'],result
    thumbs=[]
    for i,s in enumerate(data['scenes']):
        t=max(0,s['end']-.15) if i<6 else s['start']+.7
        im=render_frame(t,data);im.save(ROOT/f'qa/scene-{i}.png');thumbs.append(im.resize((270,480)))
    contact=Image.new('RGB',(1080,960),NAVY)
    for i,im in enumerate(thumbs):contact.paste(im,(i%4*270,i//4*480))
    contact.save(ROOT/'qa/mobile-preview.png')
    for name,crop,size in [('cover-feed',(0,0,1080,1920),(200,356)),('cover-profile-square',(0,420,1080,1500),(360,360)),('cover-profile-portrait',(0,240,1080,1680),(360,480))]:cover().crop(crop).resize(size,Image.Resampling.LANCZOS).save(ROOT/'qa'/f'{name}.png')
    opening=Image.new('RGB',(1512,384),NAVY)
    for i,t in enumerate([0,.5,1,1.25,1.5,1.75,2]):opening.paste(render_frame(t,data).resize((216,384)),(i*216,0))
    opening.save(ROOT/'qa/source-opening-contact.png');return result

def main():
    global RECORD
    data=json.loads((ROOT/'source/timing.json').read_text());result=preflight(data);print(json.dumps(result,indent=2),flush=True)
    if '--render-silent' not in __import__('sys').argv:return
    frozen_files=['source/animation/render.py','source/animation/assets/Inter-Variable.ttf','source/timing.json','source/script-input.json','narration.wav','subtitles.srt','cover.png','thumbnail-style.json','subtitle-style.json']
    frozen={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in frozen_files}
    (ROOT/'source/evidence/animation-input-freeze.json').write_text(json.dumps(frozen,indent=2)+'\n')
    RECORD=False;TEXT_BOUNDS.clear();SHAPE_BOUNDS.clear();CAPTION_LAYOUTS.clear();count=math.ceil(data['duration']*FPS)
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','pipe:0','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','fast','-crf','19','-threads','2','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1','-t',str(count/FPS),'-movflags','+faststart',str(ROOT/'video-silent.mp4')]
    (ROOT/'source/evidence/animation-render.command.json').write_text(json.dumps(cmd,indent=2)+'\n');p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        for n in range(count):
            p.stdin.write(render_frame(n/FPS,data).tobytes())
            if n%300==0:print(n,count,flush=True)
        p.stdin.close();code=p.wait();assert code==0,code
    except BaseException:p.kill();raise
    probe=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(ROOT/'video-silent.mp4')],capture_output=True,text=True);assert probe.returncode==0 and not probe.stderr
    check_inputs={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h for n,h in frozen.items()};assert all(check_inputs.values()),check_inputs
    result={'frames':count,'fps':FPS,'duration':count/FPS,'exit_code':code,'dimensions':[W,H],'output':'video-silent.mp4','bytes':(ROOT/'video-silent.mp4').stat().st_size,'sha256':hashlib.sha256((ROOT/'video-silent.mp4').read_bytes()).hexdigest(),'input_hashes_unchanged':check_inputs,'ffprobe':json.loads(probe.stdout)}
    (ROOT/'source/evidence/animation-render.result.json').write_text(json.dumps(result,indent=2)+'\n');(ROOT/'source/evidence/animation-final-check.json').write_text(json.dumps({'source_inputs_unchanged':all(check_inputs.values()),'output_sha256':result['sha256'],'exit_code':code},indent=2)+'\n');print(json.dumps({k:result[k] for k in ['frames','fps','duration','bytes','sha256']},indent=2),flush=True)
if __name__=='__main__':main()
