#!/usr/bin/env python3
"""Original iSLDevs Pillow animation of BeanPostProcessor instance replacement.

Real Spring tests record before-init, initialization, after-init and replacement.
The demonstrated replacement is a handwritten MessageService wrapper, not an AOP proxy.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import argparse, hashlib, json, math, subprocess
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
ASSETS=Path(__file__).resolve().parent/'assets'
W,H,FPS=1080,1920,60
NAVY='#090F20';WHITE='#FFFFFF';BLUE='#0866FF';CYAN='#5CDDFA';PURPLE='#B397FF';GREEN='#94E568';RED='#FF7D91';MUTED='#ADBCD2';CARD='#112137';EDGE='#2B3F5D'
HOOK='Spring can change your bean before you use it.'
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
    for i,s in enumerate(['How Spring','Transforms','Your Beans']):
        x=128 if i==1 else 110;y=475+i*150
        out.append({'text':s,'size':104,'origin':[x,y],'bbox':list(d.textbbox((x,y),s,font=font(104,weight=900)))})
    return out

def cover_headline(im):
    for item in headline_geometry():
        x,y=item['origin'];b=item['bbox']
        if item['text']=='Transforms':box(im,(b[0]-18,b[1]-8,b[2]+18,b[3]+8),BLUE,None,20)
        txt(im,item['text'],x,y,104,WHITE,weight=900)

def cover_mechanism(im,t=0):
    txt(im,'MessageService',110,935,38,CYAN,True)
    box(im,(110,1000,440,1255),outline=PURPLE,width=3)
    txt(im,'original',275,1032,42,PURPLE,True,center=True)
    txt(im,'hello',275,1131,42,WHITE,mono=True,center=True)
    box(im,(620,1000,970,1255),outline=GREEN,width=3)
    txt(im,'wrapper',795,1017,42,GREEN,True,center=True)
    box(im,(655,1090,935,1230),outline=PURPLE,r=15)
    txt(im,'same target',795,1117,36,WHITE,True,center=True)
    arrow(im,(462,1124),(598,1124),1,CYAN)
    # A request marker moves towards the exposed wrapper from frame1/60.
    q=(t/.9)%1;cx=465+130*q
    ImageDraw.Draw(im).ellipse((cx-6,1118,cx+6,1130),fill=WHITE)

def cover_base(t=0):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True);cover_headline(im);cover_mechanism(im,t);return im

def cover(data):
    im=cover_base();caption(im,data['captions'][0]['text']);return im

def anchors(data):
    a={}
    for key,value in data['scene_cues_absolute'].items():
        if isinstance(value,dict):a.update({key+'_'+name:float(t) for name,t in value.items()})
        else:a[key]=float(value)
    a['recap_complete']=float(data['recap_cues_absolute']['complete']);return a

def cue(a,*keys):
    for key in keys:
        if key in a:return a[key]
    raise KeyError('Actual word cue missing: '+','.join(keys))

def target_panel(im,y=660,initialized=False,wrapped=False):
    # The initialized field is this demo's application state, not a Spring flag.
    if wrapped:
        box(im,(110,y,970,y+380),outline=GREEN,width=4)
        txt(im,'WrappedMessageService',140,y+14,43,GREEN,True)
        box(im,(145,y+90,935,y+350),outline=PURPLE,width=3)
        yy=y+108
    else:
        box(im,(110,y,970,y+285),outline=PURPLE,width=3);yy=y+18
    txt(im,'DefaultMessageService',160,yy,43,PURPLE,True)
    txt(im,'initialized: '+('true' if initialized else 'false'),160,yy+82,41,GREEN if initialized else WHITE,mono=True)
    txt(im,'Same original instance',160,yy+159,38,MUTED)

def instance_scene(t,data):
    im=base(['A bean instance','can be replaced.']);target_panel(im,660,False)
    txt(im,'Returned to the container',110,1078,41,CYAN,True)
    txt(im,'before normal application use',110,1146,38,WHITE)
    return im

def opening_visual(t,data):
    if t<=1:return cover_base(t)
    p=ease(t-1);im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True)
    old=Image.new('RGBA',(W,H),(0,0,0,0));cover_headline(old)
    old.putalpha(old.getchannel('A').point(lambda a:round(a*(1-ease((t-1)/.45)))))
    im=Image.alpha_composite(im.convert('RGBA'),old).convert('RGB')
    # Move the same original object into the explanation. The old headline
    # finishes leaving before the new one enters, preventing doubled labels.
    if t>=1.5:
        heading=Image.new('RGBA',(W,H),(0,0,0,0));lines(heading,['A bean instance','can be replaced.'],110,420,66,WHITE,True,gap=1.08)
        heading.putalpha(heading.getchannel('A').point(lambda a:round(a*ease((t-1.5)/.5))))
        im=Image.alpha_composite(im.convert('RGBA'),heading).convert('RGB')
    y=1000-340*p;x2=440+530*p;y2=1255-310*p
    box(im,(110,y,x2,y2),outline=PURPLE,width=3)
    if t<1.5:
        overlay=Image.new('RGBA',(W,H),(0,0,0,0))
        txt(overlay,'original',(110+x2)/2,y+32,42,PURPLE,True,center=True)
        txt(overlay,'hello',(110+x2)/2,y+131,42,WHITE,mono=True,center=True)
        overlay.putalpha(overlay.getchannel('A').point(lambda a:round(a*(1-ease((t-1.2)/.3)))))
        im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
    if t>=1.5:
        detail=Image.new('RGBA',(W,H),(0,0,0,0))
        txt(detail,'DefaultMessageService',160,y+18,43,PURPLE,True)
        txt(detail,'initialized: false',160,y+100,41,WHITE,mono=True)
        txt(detail,'Same original instance',160,y+177,38,MUTED)
        txt(detail,'Returned to the container',110,1078,41,CYAN,True)
        txt(detail,'before normal application use',110,1146,38,WHITE)
        detail.putalpha(detail.getchannel('A').point(lambda a:round(a*ease((t-1.5)/.5))))
        im=Image.alpha_composite(im.convert('RGBA'),detail).convert('RGB')
    if t<1.3:
        remaining=Image.new('RGBA',(W,H),(0,0,0,0))
        txt(remaining,'MessageService',110,935,38,CYAN,True)
        box(remaining,(620,1000,970,1255),outline=GREEN,width=3)
        txt(remaining,'wrapper',795,1017,42,GREEN,True,center=True)
        box(remaining,(655,1090,935,1230),outline=PURPLE,r=15)
        txt(remaining,'same target',795,1117,36,WHITE,True,center=True)
        arrow(remaining,(462,1124),(598,1124),1,CYAN)
        remaining.putalpha(remaining.getchannel('A').point(lambda a:round(a*(1-ease((t-1)/.3)))))
        im=Image.alpha_composite(im.convert('RGBA'),remaining).convert('RGB')
    return im

def distinction_scene(t,data):
    a=anchors(data);im=base(['Instances and definitions','are different.'])
    box(im,(110,640,970,892),outline=PURPLE,width=3)
    txt(im,'BeanPostProcessor',140,660,45,PURPLE,True)
    if t>=cue(a,'distinction_instance'):
        txt(im,'→ bean instance',140,746,44,CYAN,True)
        txt(im,'The object can be replaced.',140,817,37,WHITE)
    if t>=cue(a,'distinction_metadata'):
        box(im,(110,980,970,1255),outline=CYAN,width=3)
        txt(im,'BeanFactoryPostProcessor',140,1000,41,CYAN,True)
        txt(im,'→ bean definition metadata',140,1080,40,WHITE,True)
        txt(im,'Describes how to create a bean.',140,1171,37,MUTED)
        # The disconnected panels are intentionally distinct paths, not
        # sequential processing or a claim that definitions are instances.
    return im

def pipeline_scene(t,data):
    a=anchors(data);before=cue(a,'pipeline_before');init=cue(a,'pipeline_initialization');after=cue(a,'pipeline_after');returned=cue(a,'pipeline_returns');wrapper=cue(a,'pipeline_wrapper')
    initialized=t>=init+.3;wrapped=t>=wrapper
    title=['Before. Initialize. After.'] if not wrapped else ['After init can','return a replacement.']
    im=base(title);target_panel(im,620,initialized,wrapped)
    top=1045 if wrapped else 997
    if t<init:
        box(im,(110,top,970,1255),outline=PURPLE)
        txt(im,'before-initialization hook',140,top+20,42,PURPLE,True)
        txt(im,'returns the same object here',140,top+111,39,WHITE)
    elif t<after:
        box(im,(110,top,970,1255),outline=CYAN)
        txt(im,'afterPropertiesSet()',140,top+20,42,CYAN,mono=True)
        txt(im,'sets initialized = true',140,top+111,39,GREEN,True)
    else:
        box(im,(110,top,970,1255),outline=GREEN)
        txt(im,'after-initialization hook',140,top+16,40,PURPLE,True)
        if t>=returned:txt(im,'returns a compatible wrapper',140,top+91,39,GREEN,True)
    return im

def exposed_scene(t,data):
    a=anchors(data);interface=cue(a,'exposed_interface');delegates=cue(a,'exposed_delegates');prefix=cue(a,'exposed_prefix')
    im=base(['The caller gets','the exposed wrapper.'])
    code_run(im,[('getBean',CYAN),('(',WHITE),('MessageService',PURPLE),('.class)',WHITE)],110,605,36)
    arrow(im,(540,672),(540,719),reveal(t,cue(a,'exposed_context'),.35),CYAN)
    target_panel(im,730,True,True)
    if t>=interface:txt(im,'Both implement MessageService',110,1141,39,WHITE,True)
    if t>=delegates:
        arrow(im,(900,795),(900,925),reveal(t,delegates,.4),CYAN)
    if t>=prefix:
        box(im,(110,1205,970,1275),fill='#16352E',outline=GREEN,r=14)
        txt(im,'hello → wrapped:hello',540,1210,40,GREEN,mono=True,center=True)
    return im

def boundaries_scene(t,data):
    a=anchors(data);im=base(['Wrapping is an option,','not a universal step.'])
    box(im,(110,640,970,855),outline=PURPLE,width=3)
    txt(im,'A processor may return',140,658,43,WHITE,True)
    txt(im,'the original or a replacement.',140,743,40,CYAN,True)
    if t>=cue(a,'boundaries_advanced'):
        box(im,(110,970,970,1255),outline=CYAN,width=3)
        txt(im,'Advanced proxy creation',140,995,44,CYAN,True)
        txt(im,'can happen at other stages.',140,1082,40,WHITE)
        txt(im,'This demo: a manual wrapper',140,1177,37,MUTED)
    return im

def recap(im,steps):
    txt(im,'This example’s instance path',110,585,40,CYAN,True)
    names=['Original object','Before-init hook','Initialization callback','After-init → wrapper','Context exposes wrapper','Caller → wrapper → target']
    for i,title in enumerate(names[:steps]):
        y=672+i*98
        box(im,(130,y,950,y+78),fill='#16352E' if i>=4 else CARD,outline=GREEN if i>=4 else PURPLE if i in(1,3) else CYAN,r=15,width=2)
        txt(im,title,540,y+15,39,GREEN if i>=4 else WHITE,True,center=True)
        if i:arrow(im,(540,y-17),(540,y-4),1,CYAN,4)

def proof_scene(t,data):
    a=anchors(data);follow=cue(a,'proof_follow');initialization=cue(a,'proof_initialization');caller=cue(a,'proof_caller')
    im=base(['Real context tests.','Replacement verified.'])
    if t<follow:
        box(im,(110,640,970,1255),outline=GREEN,width=3)
        txt(im,'ACTUAL JUNIT RESULTS',140,664,35,GREEN,True)
        txt(im,'Compatible exposed wrapper',140,760,42,WHITE,True)
        if t>=cue(a,'proof_delegation'):txt(im,'Delegates to original target',140,848,41,WHITE,True)
        txt(im,'3 passed · 0 failed',540,985,51,GREEN,True,center=True)
        txt(im,'wrapped:hello',540,1112,45,GREEN,mono=True,center=True)
    else:
        n=2 if t<initialization else 4 if t<caller else 5 if t<a['recap_complete'] else 6
        recap(im,n)
    return im

def thanks_scene(u):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True);lines(im,['Thanks for','watching.'],540,765,88,WHITE,True,center=True)
    line(im,[(315,1010),(315+450*min(1,u*4),1010)],CYAN,5);return im

def render_frame(t,data,with_caption=True):
    idx=next((i for i,s in enumerate(data['scenes']) if s['start']<=t<s['end']),6)
    sc=data['scenes'][idx];u=(t-sc['start'])/(sc['end']-sc['start'])
    if t<2:im=opening_visual(t,data)
    elif idx==0:im=instance_scene(t,data)
    elif idx==1:im=distinction_scene(t,data)
    elif idx==2:im=pipeline_scene(t,data)
    elif idx==3:im=exposed_scene(t,data)
    elif idx==4:im=boundaries_scene(t,data)
    elif idx==5:im=proof_scene(t,data)
    else:im=thanks_scene(u)
    if with_caption:
        c=next((c for c in data['captions'] if c['start']<=t<c['end']),None)
        if c:caption(im,c['text'])
    return im

def write_styles(data):
    geom=headline_geometry();g=geom[1]['bbox'];sha=hashlib.sha256((ASSETS/'Inter-Variable.ttf').read_bytes()).hexdigest()
    thumb={'font_family':'Inter','font_weight':900,'font_sizes':[104,104,104],'font_axes':{'opsz':32,'wght':900},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'headline_lines':[v['text'] for v in geom],'headline_line_bounds':geom,'headline_bounds':[min(v['bbox'][0] for v in geom),min(v['bbox'][1] for v in geom),max(v['bbox'][2] for v in geom),max(v['bbox'][3] for v in geom)],'headline_roi':HEADLINE_ROI,'technical_roi':TECHNICAL_ROI,'highlight':{'background':BLUE,'corner_radius':20,'padding':[18,8],'bounds':[g[0]-18,g[1]-8,g[2]+18,g[3]+8]},'highlighted_phrase':'Transforms','safe_area':[90,250,990,1520],'source_frame0_pixel_identical_to_cover':True,'opening_caption':data['captions'][0]['text'],'spoken_hook':HOOK,'caption_region':CAPTION_REGION,'stable_headline_seconds':[0,1],'technical_transition_seconds':[1,2]}
    sub={'font_family':'Inter','font_weight':700,'font_size':52,'font_axes':{'opsz':32,'wght':700},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'background':{'color':'#000000','opacity':.82,'alpha':209,'corner_radius':12},'padding':[26,14],'max_width':840,'center':[540,1380],'max_lines':2,'caption_region':CAPTION_REGION,'measurement':'Pillow ImageDraw.textbbox; actual glyph bounds; RGBA alpha_composite','line_gap':10}
    (ROOT/'thumbnail-style.json').write_text(json.dumps(thumb,indent=2)+'\n');(ROOT/'subtitle-style.json').write_text(json.dumps(sub,indent=2)+'\n')

def write_storyboard(data):
    actions=[
        ('Complete cover and instance hook','All headline words visible from sourceframe0. Separate actual first hook phrase appears in the caption band. The original target and compatible wrapper composition communicate replacement; a white request marker moves along the dependency arrow from1/60s. From1–2s the fully lit composition blends into the same original target’s explanation; no black frame.'),
        ('Instances versus definitions','BeanPostProcessor points to an instance. BeanFactoryPostProcessor separately points to definition metadata. The two panels are explicitly separate mechanisms, not a sequence transforming metadata into an object.'),
        ('Before, initialization, after','The target begins with the demo initialized field false. Before-init returns the same original. afterPropertiesSet changes initialized to true. The after-init callback returns a compatible WrappedMessageService enclosing that same initialized target. The visible flag belongs to the demo, not a universal Spring internal flag.'),
        ('Exposed wrapper and delegation','getBean(MessageService.class) returns WrappedMessageService, which shares the MessageService interface with the target. The call arrow enters the enclosed target. Actual demo output hello becomes wrapped:hello after prefix addition.'),
        ('Scope boundary','A processor can return the original or a replacement. Not every processor wraps or proxies beans. Advanced proxy creation can happen at other stages. This example is a handwritten wrapper, not a JDK/CGLIB/Spring AOP proxy.'),
        ('Actual tests and concrete recap','Three actual JUnit context tests passed. Show replacement compatibility, delegation, and wrapped:hello. Progressively reveal the bounded demonstrated instance path: original→before-init→initialization→after-init wrapper→exposed wrapper→caller delegating to target. Complete diagram remains readable for at least2seconds before the outro.'),
        ('Thanks','Brief spoken Thanks for watching card inside the same MP4 follows the completed recap reading hold.')
    ]
    rows=['# Timed storyboard — BeanPostProcessor','','Locked topic and publication date2026-12-01 retained. Animation cues use final local ASR word windows. Native1080×1920/60FPS. Critical content90..990/250..1520; dedicated captionsaroundY1380.','','| Time(s) | Scene | Mechanism and qualification |','| --- | --- | --- |']
    for sc,(title,action) in zip(data['scenes'],actions):rows.append(f"| {sc['start']:.6f}–{sc['end']:.6f} | {title} | {action} |")
    rows+=['',f"Completed recap hold: **{data['recap_hold_start']:.6f}–{data['recap_hold_end']:.6f}s** before Thanks.",'','## Verified instance path','','constructed→before-init→initialized→after-init→wrapper-created→caller-received-wrapper→wrapper-call→target-call. Tests assert interface compatibility, replacement identity, same original delegate, and one wrapper/target call. A separate non-target instance remains unchanged. A static BeanFactoryPostProcessor metadata control runs while this target singleton is absent. This does not claim that no infrastructure beans exist beforehand.','','## Final word-based edit cues','','```json',json.dumps(data['scene_cues_absolute'],indent=2),'```','','Inter900104pxwhiteheadline, blue#0866FF rounded Transforms highlight; Inter70052pxwhitecaptions on black82%RGBA r12 panels. No auditory naturalness approval is inferred from images or programmatic signal checks.']
    (ROOT/'storyboard.md').write_text('\n'.join(rows)+'\n')



def preflight(data):
    ROOT.joinpath('qa').mkdir(exist_ok=True);ROOT.joinpath('source/evidence').mkdir(exist_ok=True)
    cover(data).save(ROOT/'cover.png');write_styles(data);write_storyboard(data);TEXT_BOUNDS.clear();SHAPE_BOUNDS.clear();CAPTION_LAYOUTS.clear()
    samples=[c['start']+v for c in data['captions'] for v in [0,.001] if c['start']+v<data['duration']]+[max(c['start'],c['end']-.001) for c in data['captions']]+list(np.linspace(0,data['duration']-1/60,250))+[0,.5,1,1.25,1.5,1.75,2,2.3,2.5]+[t+v for t in anchors(data).values() for v in [-.001,.001,.3] if 0<=t+v<data['duration']]
    for t in samples:render_frame(float(t),data)
    bad=[b for b in TEXT_BOUNDS if b['bbox'][0]<90 or b['bbox'][1]<250 or b['bbox'][2]>990 or b['bbox'][3]>1520]
    bad_shapes=[b for b in SHAPE_BOUNDS if b['bbox'][0]<90 or b['bbox'][1]<250 or b['bbox'][2]>990 or b['bbox'][3]>1290]
    caption_overlap=[b for b in TEXT_BOUNDS if not b.get('caption') and b['bbox'][3]>CAPTION_REGION[1]]
    exact=np.array_equal(np.asarray(cover(data)),np.asarray(render_frame(0,data)))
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
    for name,crop,size in [('cover-feed',(0,0,1080,1920),(200,356)),('cover-profile-square',(0,420,1080,1500),(360,360)),('cover-profile-portrait',(0,240,1080,1680),(360,480))]:cover(data).crop(crop).resize(size,Image.Resampling.LANCZOS).save(ROOT/'qa'/f'{name}.png')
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
