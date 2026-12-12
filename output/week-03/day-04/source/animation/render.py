#!/usr/bin/env python3
"""Original iSLDevs Pillow animation of eager initialization failure.

Shared native rendering and measured-caption utilities; lesson-specific mechanism
functions are added only after actual Java verification.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import argparse, hashlib, json, math, subprocess
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
ASSETS=Path(__file__).resolve().parent/'assets'
W,H,FPS=1080,1920,60
NAVY='#090F20';WHITE='#FFFFFF';BLUE='#0866FF';CYAN='#5CDDFA';PURPLE='#B397FF';GREEN='#94E568';RED='#FF7D91';MUTED='#ADBCD2';CARD='#112137';EDGE='#2B3F5D'
HOOK='One initialization exception can stop your entire app.'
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
    for i,s in enumerate(['One Failed Bean','Can Stop','Spring Startup']):
        x=128 if i==2 else 110;y=475+i*150
        out.append({'text':s,'size':104,'origin':[x,y],'bbox':list(d.textbbox((x,y),s,font=font(104,weight=900)))})
    return out

def cover_headline(im):
    for item in headline_geometry():
        x,y=item['origin'];b=item['bbox']
        if item['text']=='Spring Startup':box(im,(b[0]-18,b[1]-8,b[2]+18,b[3]+8),BLUE,None,20)
        txt(im,item['text'],x,y,item['size'],WHITE,weight=900)

def cover_mechanism(im,t=0):
    txt(im,'Eager singleton → refresh',110,935,38,CYAN,True)
    box(im,(110,1000,440,1255),outline=PURPLE,width=3)
    txt(im,'init callback',275,1027,38,PURPLE,True,center=True)
    txt(im,'throws',275,1114,43,RED,True,center=True)
    txt(im,'exception',275,1180,36,WHITE,center=True)
    box(im,(620,1000,970,1255),outline=RED,width=3)
    txt(im,'refresh()',795,1027,40,CYAN,mono=True,center=True)
    txt(im,'fails',795,1114,44,RED,True,center=True)
    txt(im,'active: false',795,1184,32,WHITE,mono=True,center=True)
    arrow(im,(462,1124),(598,1124),1,RED)
    cx=465+130*max(0,min(1,t));ImageDraw.Draw(im).ellipse((cx-6,1118,cx+6,1130),fill=WHITE)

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
    raise KeyError('Actual observed word cue missing: '+','.join(keys))

def validator_panel(im,y=720,initialized=False):
    box(im,(110,y,970,y+310),outline=GREEN if initialized else PURPLE,width=3)
    txt(im,'ConfigValidator',145,y+16,47,PURPLE,True)
    txt(im,'endpoint: '+('https://…' if initialized else 'http://…'),145,y+107,41,GREEN if initialized else RED,mono=True)
    txt(im,'initialized: '+str(initialized).lower(),145,y+191,40,GREEN if initialized else WHITE,mono=True)

def initial_scene(t,data):
    im=base(['An eager singleton','must finish initialization.'])
    code_run(im,[('new ',CYAN),('ConfigValidator',PURPLE),('(settings, trace)',WHITE)],110,617,39)
    validator_panel(im,720,False)
    txt(im,'@Bean  @Lazy(false)',110,1130,41,CYAN,mono=True)
    txt(im,'Settings is constructor-supplied.',110,1202,36,MUTED)
    return im

def opening_visual(t,data):
    if t<=1:return cover_base(t)
    p=ease(t-1);im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True)
    old=Image.new('RGBA',(W,H),(0,0,0,0));cover_headline(old)
    old.putalpha(old.getchannel('A').point(lambda alpha:round(alpha*(1-ease((t-1)/.45)))))
    im=Image.alpha_composite(im.convert('RGBA'),old).convert('RGB')
    if t>=1.5:
        overlay=Image.new('RGBA',(W,H),(0,0,0,0));lines(overlay,['An eager singleton','must finish initialization.'],110,420,66,WHITE,True,gap=1.08)
        overlay.putalpha(overlay.getchannel('A').point(lambda alpha:round(alpha*ease((t-1.5)/.5))))
        im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
    y=1000-280*p;x2=440+530*p;y2=1255-225*p
    box(im,(110,y,x2,y2),outline=PURPLE,width=3)
    if t<1.5:
        overlay=Image.new('RGBA',(W,H),(0,0,0,0))
        txt(overlay,'init callback',(110+x2)/2,y+27,38,PURPLE,True,center=True)
        txt(overlay,'throws',(110+x2)/2,y+114,43,RED,True,center=True)
        txt(overlay,'exception',(110+x2)/2,y+180,36,WHITE,center=True)
        overlay.putalpha(overlay.getchannel('A').point(lambda alpha:round(alpha*(1-ease((t-1.2)/.3)))))
        im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
    else:
        overlay=Image.new('RGBA',(W,H),(0,0,0,0))
        txt(overlay,'ConfigValidator',145,y+16,47,PURPLE,True)
        txt(overlay,'endpoint: http://…',145,y+107,41,RED,mono=True)
        txt(overlay,'initialized: false',145,y+191,40,WHITE,mono=True)
        code_run(overlay,[('new ',CYAN),('ConfigValidator',PURPLE),('(settings, trace)',WHITE)],110,617,39)
        txt(overlay,'@Bean  @Lazy(false)',110,1130,41,CYAN,mono=True)
        txt(overlay,'Settings is constructor-supplied.',110,1202,36,MUTED)
        overlay.putalpha(overlay.getchannel('A').point(lambda alpha:round(alpha*ease((t-1.5)/.5))))
        im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
    if t<1.3:
        overlay=Image.new('RGBA',(W,H),(0,0,0,0))
        txt(overlay,'Eager singleton → refresh',110,935,38,CYAN,True)
        box(overlay,(620,1000,970,1255),outline=RED,width=3)
        txt(overlay,'refresh()',795,1027,40,CYAN,mono=True,center=True)
        txt(overlay,'fails',795,1114,44,RED,True,center=True)
        txt(overlay,'active: false',795,1184,32,WHITE,mono=True,center=True)
        arrow(overlay,(462,1124),(598,1124),1,RED)
        overlay.putalpha(overlay.getchannel('A').point(lambda alpha:round(alpha*(1-ease((t-1)/.3)))))
        im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
    return im

def create_scene(t,data):
    a=anchors(data);creates=cue(a,'create_creates','create_eager');check_at=cue(a,'create_check','create_configuration')
    im=base(['Refresh creates','an eager singleton.'])
    box(im,(110,625,970,725),outline=CYAN,width=3)
    txt(im,'ApplicationContext.refresh()',540,647,41,CYAN,mono=True,center=True)
    if t>=creates:
        arrow(im,(540,737),(540,771),reveal(t,creates,.35),CYAN)
        box(im,(110,780,970,1015),outline=PURPLE,width=3)
        txt(im,'ConfigValidator',140,796,46,PURPLE,True)
        txt(im,'endpoint: http://…',140,882,40,RED,mono=True)
        txt(im,'constructed; not initialized',140,957,37,WHITE)
    if t>=check_at:
        arrow(im,(540,1023),(540,1057),reveal(t,check_at,.35),CYAN)
        box(im,(110,1065,970,1255),outline=PURPLE,width=3)
        txt(im,'afterPropertiesSet()',540,1080,40,CYAN,mono=True,center=True)
        txt(im,'Check required HTTPS endpoint',540,1173,38,WHITE,True,center=True)
    return im

def failure_scene(t,data):
    a=anchors(data);throw=cue(a,'failure_throw','failure_exception','failure_invalid');wrap=cue(a,'failure_wrap','failure_wraps');fails=cue(a,'failure_fails','failure_refresh','failure_cannot','failure_context','failure_starting')
    failed=t>=fails
    im=base(['Refresh cannot finish.','This context is inactive.'] if failed else ['Follow the exception','back to its root cause.'])
    box(im,(110,625,970,805),outline=PURPLE,width=3)
    txt(im,'afterPropertiesSet()',140,640,42,CYAN,mono=True)
    txt(im,'endpoint = http://…',140,720,43,RED,mono=True)
    if t>=throw:
        arrow(im,(540,813),(540,845),reveal(t,throw,.3),RED)
        box(im,(110,853,970,1015),outline=RED,width=3)
        txt(im,'IllegalStateException',540,864,46,RED,True,center=True)
        txt(im,'HTTPS + host required',540,946,37,WHITE,True,center=True)
    if t>=wrap:
        arrow(im,(540,1023),(540,1052),reveal(t,wrap,.3),RED)
        box(im,(110,1060,970,1255),outline=RED,width=3)
        txt(im,'BeanCreationException',540,1077,43,RED,True,center=True)
        if failed:txt(im,'refresh fails · active: false',540,1170,38,WHITE,True,center=True)
        else:txt(im,'Original cause is retained',540,1170,38,WHITE,center=True)
    return im

def lazy_scene(t,data):
    a=anchors(data);later=cue(a,'lazy_later','lazy_fail');running=cue(a,'lazy_running','lazy_context','lazy_active');active=cue(a,'lazy_active')
    im=base(['Lazy failure can happen','after this context starts.'])
    box(im,(110,625,970,790),outline=GREEN,width=3)
    txt(im,'Separate lazy context',140,642,44,PURPLE,True)
    txt(im,'refresh(): passed',140,717,40,GREEN,mono=True)
    if t>=later:
        arrow(im,(540,801),(540,837),reveal(t,later,.3),CYAN)
        box(im,(110,845,970,1055),outline=RED,width=3)
        txt(im,'getBean(ConfigValidator.class)',140,862,36,CYAN,mono=True)
        txt(im,'BeanCreationException',140,960,43,RED,True)
    if t>=running:
        box(im,(110,1110,970,1255),outline=GREEN,width=3)
        txt(im,'context active: true',540,1121,40,GREEN,mono=True,center=True)
        if t>=active:txt(im,'HealthyBean → healthy',540,1192,38,GREEN,True,center=True)
    return im

def corrected_scene(t,data):
    a=anchors(data);endpoint=cue(a,'corrected_endpoint','corrected_correct');new=cue(a,'corrected_new','corrected_context');initializes=cue(a,'corrected_initializes','corrected_initialization')
    im=base(['Correct configuration.','Refresh a NEW context.'])
    box(im,(110,640,970,875),outline=GREEN if t>=endpoint else PURPLE,width=3)
    txt(im,'DemoConfigs.Valid',140,658,43,PURPLE,True)
    txt(im,'https://api.example.test' if t>=endpoint else 'http://api.example.test',140,757,40,GREEN if t>=endpoint else RED,mono=True)
    if t>=new:
        arrow(im,(540,885),(540,931),reveal(t,new,.35),CYAN)
        box(im,(110,940,970,1255),outline=GREEN if t>=initializes else CYAN,width=3)
        txt(im,'NEW context · refresh()',140,962,42,CYAN,True)
        txt(im,'afterPropertiesSet()',140,1054,40,PURPLE,mono=True)
        if t>=initializes:txt(im,'initialized: true',140,1164,43,GREEN,mono=True)
    return im

def recap(im,steps,complete):
    txt(im,'This example’s startup path',110,585,40,CYAN,True)
    names=['App: EagerInvalid → refresh()','afterPropertiesSet(): check endpoint','IllegalStateException: root cause','BeanCreationException → refresh fails','Fix endpoint → NEW Valid context','refresh → getBean → use: ready']
    for i,title in enumerate(names[:steps]):
        y=672+i*98;success=i>=4
        box(im,(130,y,950,y+78),fill='#16352E' if success else CARD,outline=GREEN if success else RED if i in(2,3) else CYAN,r=15,width=2)
        color=GREEN if success else RED if i in(2,3) else WHITE
        txt(im,title,540,y+15,38,color,True,center=True)
        if i:arrow(im,(540,y-17),(540,y-4),1,CYAN,4)

def proof_scene(t,data):
    a=anchors(data);root=cue(a,'proof_rootcause','proof_root','proof_read');fix=cue(a,'proof_fix');retry=cue(a,'proof_retry')
    im=base(['Three actual tests.','Startup behavior verified.'])
    if t<root:
        box(im,(110,640,970,1255),outline=GREEN,width=3)
        txt(im,'ACTUAL JUNIT RESULTS',140,660,35,GREEN,True)
        txt(im,'3 passed · 0 failed',540,758,51,GREEN,True,center=True)
        txt(im,'eager invalid → refresh fails',140,897,39,RED,True)
        txt(im,'fresh valid → ready:api.example.test',140,1002,36,GREEN,True)
        txt(im,'lazy failure → active + healthy',140,1112,38,GREEN,True)
    else:
        n=3 if t<fix else 5 if t<retry else 6
        recap(im,n,t>=a['recap_complete'])
    return im

def thanks_scene(u):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True);lines(im,['Thanks for','watching.'],540,765,88,WHITE,True,center=True)
    line(im,[(315,1010),(315+450*min(1,u*4),1010)],CYAN,5);return im

def render_frame(t,data,with_caption=True):
    idx=next((i for i,s in enumerate(data['scenes']) if s['start']<=t<s['end']),6)
    sc=data['scenes'][idx];u=(t-sc['start'])/(sc['end']-sc['start'])
    if t<2:im=opening_visual(t,data)
    elif idx==0:im=initial_scene(t,data)
    elif idx==1:im=create_scene(t,data)
    elif idx==2:im=failure_scene(t,data)
    elif idx==3:im=lazy_scene(t,data)
    elif idx==4:im=corrected_scene(t,data)
    elif idx==5:im=proof_scene(t,data)
    else:im=thanks_scene(u)
    if with_caption:
        c=next((c for c in data['captions'] if c['start']<=t<c['end']),None)
        if c:caption(im,c['text'])
    return im

def write_styles(data):
    geom=headline_geometry();g=geom[2]['bbox'];sha=hashlib.sha256((ASSETS/'Inter-Variable.ttf').read_bytes()).hexdigest()
    thumb={'font_family':'Inter','font_weight':900,'font_sizes':[v['size'] for v in geom],'font_axes':{'opsz':32,'wght':900},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'headline_lines':[v['text'] for v in geom],'headline_line_bounds':geom,'headline_bounds':[min(v['bbox'][0] for v in geom),min(v['bbox'][1] for v in geom),max(v['bbox'][2] for v in geom),max(v['bbox'][3] for v in geom)],'headline_roi':HEADLINE_ROI,'technical_roi':TECHNICAL_ROI,'highlight':{'background':BLUE,'corner_radius':20,'padding':[18,8],'bounds':[g[0]-18,g[1]-8,g[2]+18,g[3]+8]},'highlighted_phrase':'Spring Startup','safe_area':[90,250,990,1520],'source_frame0_pixel_identical_to_cover':True,'opening_caption':data['captions'][0]['text'],'spoken_hook':HOOK,'caption_region':CAPTION_REGION,'stable_headline_seconds':[0,1],'technical_transition_seconds':[1,2]}
    sub={'font_family':'Inter','font_weight':700,'font_size':52,'font_axes':{'opsz':32,'wght':700},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'background':{'color':'#000000','opacity':.82,'alpha':209,'corner_radius':12},'padding':[26,14],'max_width':840,'center':[540,1380],'max_lines':2,'caption_region':CAPTION_REGION,'measurement':'Pillow ImageDraw.textbbox; actual glyph bounds; RGBA alpha_composite','line_gap':10}
    (ROOT/'thumbnail-style.json').write_text(json.dumps(thumb,indent=2)+'\n');(ROOT/'subtitle-style.json').write_text(json.dumps(sub,indent=2)+'\n')

def write_storyboard(data):
    actions=[
        ('Complete thumbnail and immediate hook','Complete requested cover headline visible from sourceframe0; only Spring Startup is blue. Exact first speech cue appears in its own caption band. An exception marker moves from an eager singleton initialization callback toward failing refresh from1/60s. From1–2s the same callback card expands into the ConfigValidator construction scene; headlines leave/enter sequentially without black or doubling.'),
        ('Eager creation and required check','ApplicationContext.refresh creates this non-lazy singleton. Settings is constructor-supplied. The instance exists but its private initialized demo flag is false. InitializingBean.afterPropertiesSet checks the required HTTPS endpoint before the bean can be used normally.'),
        ('Actual exception propagation','Invalid HTTP settings cause afterPropertiesSet to throw the actual IllegalStateException. Spring retains the root cause in BeanCreationException and the eager refresh aborts, leaving this context inactive. Object construction and completed bean initialization are distinct; no JVM termination or all-side-effects rollback claim is shown.'),
        ('Counterexample: lazy lookup after startup','A separate lazy context refreshes successfully with zero target callbacks. Later getBean creates the bad target and raises BeanCreationException, but this already-running context stays active and the same HealthyBean still returns healthy. This is not a guarantee that application code always recovers.'),
        ('Corrected separate fresh context','Change the configuration to the tested https://api.example.test endpoint, then register DemoConfigs.Valid in a NEW context and refresh it. afterPropertiesSet succeeds and the target initializes. The failed eager context is not resumed or refreshed again; no network request/payment occurs.'),
        ('Actual three-case proof and recap','Three actual JUnit tests passed: eager refresh failure, corrected fresh-context success, and later lazy lookup failure with continued context activity. Reveal the concrete startup/exception/root-cause/fix/new-context/use path; hold the complete overview for at least2seconds before Thanks.'),
        ('Thanks','Brief spoken Thanks for watching follows the completed overview hold inside this same MP4.')
    ]
    rows=['# Timed storyboard — Initialization failure','','Locked topic and publication date2026-12-03 retained. Final local ASR word windows drive edit cues. Native1080×1920/60FPS. Critical content90..990/250..1520; dedicated captionscenteredaroundY1380.','','| Time(s) | Scene | Mechanism and qualification |','| --- | --- | --- |']
    for sc,(title,action) in zip(data['scenes'],actions):rows.append(f"| {sc['start']:.6f}–{sc['end']:.6f} | {title} | {action} |")
    rows+=['',f"Completed recap hold: **{data['recap_hold_start']:.6f}–{data['recap_hold_end']:.6f}s** before Thanks.",'','## Verified cases','','Eager invalid: constructed→initializing→rejected, BeanCreationException/IllegalStateException, context inactive. Corrected separate fresh context: constructed→initializing→initialized→used, ready:api.example.test. Lazy invalid: refresh succeeds without target initialization; later getBean fails while this context remains active and HealthyBean stays usable. The initialized flag is application demo state, not a universal Spring status bit. The callback is InitializingBean.afterPropertiesSet, not PostConstruct.','','## Final observed speech cues','','```json',json.dumps(data['scene_cues_absolute'],indent=2),'```','','Inter900104pxwhiteheadline, only Spring Startup highlightedblue#0866FF,r20,pad18/8. Inter70052pxwhitecaptionsblack82%RGBA,r12,pad26/14. Measured images and signal checks do not establish auditory naturalness or perceived age.']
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
    java=json.loads((ROOT/'source/evidence/java-verification-result.json').read_text())
    assert (java['tests_found'],java['tests_failed'],java['tests_skipped'])==(3,0,0)
    assert (java['compile_exit'],java['junit_exit'],java['application_exit'])==(0,0,0)
    assert java['initialization_callback']=='org.springframework.beans.factory.InitializingBean.afterPropertiesSet' and all(java['verified_semantics'].values())
    assert not java['cases']['eager_invalid']['context_active_after_failure']
    assert java['cases']['lazy_invalid']['context_active_after_lookup_failure']
    for name,digest in java['source_sha256'].items():assert hashlib.sha256((ROOT/'source/java'/name).read_bytes()).hexdigest()==digest,name
    data=json.loads((ROOT/'source/timing.json').read_text());result=preflight(data);print(json.dumps(result,indent=2),flush=True)
    if '--render-silent' not in __import__('sys').argv:return
    frozen_files=['source/animation/render.py','source/animation/assets/Inter-Variable.ttf','source/timing.json','source/script-input.json','narration.wav','subtitles.srt','cover.png','thumbnail-style.json','subtitle-style.json','source/evidence/java-verification-result.json','source/evidence/java-source-hashes.sha256']+[str(Path('source/java')/name) for name in java['source_sha256']]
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
