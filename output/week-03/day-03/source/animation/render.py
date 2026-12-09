#!/usr/bin/env python3
"""Original iSLDevs Pillow animation of Jakarta PostConstruct timing.

Shows the verified setter-injection path, injected configuration validation,
per-bean scope and the transaction-proxy boundary.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import argparse, hashlib, json, math, subprocess
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
ASSETS=Path(__file__).resolve().parent/'assets'
W,H,FPS=1080,1920,60
NAVY='#090F20';WHITE='#FFFFFF';BLUE='#0866FF';CYAN='#5CDDFA';PURPLE='#B397FF';GREEN='#94E568';RED='#FF7D91';MUTED='#ADBCD2';CARD='#112137';EDGE='#2B3F5D'
HOOK='Your constructor and PostConstruct run at different times.'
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
    for i,(s,size) in enumerate(zip(['When Does','@PostConstruct','Actually Run?'],[104,100,104])):
        x=128 if i==1 else 110;y=475+i*150
        out.append({'text':s,'size':size,'origin':[x,y],'bbox':list(d.textbbox((x,y),s,font=font(size,weight=900)))})
    return out

def cover_headline(im):
    for item in headline_geometry():
        x,y=item['origin'];b=item['bbox']
        if item['text']=='@PostConstruct':box(im,(b[0]-18,b[1]-8,b[2]+18,b[3]+8),BLUE,None,20)
        txt(im,item['text'],x,y,item['size'],WHITE,weight=900)

def cover_mechanism(im,t=0):
    txt(im,'Same PaymentClient',110,935,38,CYAN,True)
    box(im,(110,1000,440,1255),outline=PURPLE,width=3)
    txt(im,'constructor',275,1025,37,PURPLE,True,center=True)
    txt(im,'Settings',275,1100,39,WHITE,True,center=True)
    txt(im,'null',275,1161,43,WHITE,mono=True,center=True)
    box(im,(620,1000,970,1255),outline=GREEN,width=3)
    txt(im,'@PostConstruct',795,1026,33,GREEN,True,center=True)
    txt(im,'Settings',795,1100,39,WHITE,True,center=True)
    txt(im,'available',795,1161,40,GREEN,True,center=True)
    arrow(im,(462,1124),(598,1124),1,CYAN)
    # Lifecycle progress moves from construction towards callback, not a new object.
    cx=465+130*((t/.9)%1);ImageDraw.Draw(im).ellipse((cx-6,1118,cx+6,1130),fill=WHITE)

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

def client_panel(im,y=700,present=False,validated=False):
    box(im,(110,y,970,y+310),outline=GREEN if validated else PURPLE,width=3)
    txt(im,'PaymentClient',145,y+16,47,PURPLE,True)
    txt(im,'settings: '+('present' if present else 'null'),160,y+107,42,GREEN if present else WHITE,mono=True)
    txt(im,'validated: '+str(validated).lower(),160,y+191,42,GREEN if validated else WHITE,mono=True)

def initial_scene(t,data):
    im=base(['Construct first.','Inject next.'])
    code_run(im,[('new ',CYAN),('PaymentClient',PURPLE),('(trace)',WHITE)],110,617,40)
    client_panel(im,720,False,False)
    txt(im,'Shown: setter-injected Settings',110,1130,39,CYAN,True)
    txt(im,'Trace is constructor instrumentation.',110,1202,35,MUTED)
    return im

def opening_visual(t,data):
    if t<=1:return cover_base(t)
    p=ease(t-1);im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True)
    old=Image.new('RGBA',(W,H),(0,0,0,0));cover_headline(old)
    old.putalpha(old.getchannel('A').point(lambda alpha:round(alpha*(1-ease((t-1)/.45)))))
    im=Image.alpha_composite(im.convert('RGBA'),old).convert('RGB')
    if t>=1.5:
        overlay=Image.new('RGBA',(W,H),(0,0,0,0));lines(overlay,['Construct first.','Inject next.'],110,420,66,WHITE,True,gap=1.08)
        overlay.putalpha(overlay.getchannel('A').point(lambda alpha:round(alpha*ease((t-1.5)/.5))))
        im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
    y=1000-280*p;x2=440+530*p;y2=1255-225*p
    box(im,(110,y,x2,y2),outline=PURPLE,width=3)
    if t<1.5:
        overlay=Image.new('RGBA',(W,H),(0,0,0,0))
        txt(overlay,'constructor',(110+x2)/2,y+25,37,PURPLE,True,center=True)
        txt(overlay,'Settings',(110+x2)/2,y+100,39,WHITE,True,center=True)
        txt(overlay,'null',(110+x2)/2,y+161,43,WHITE,mono=True,center=True)
        overlay.putalpha(overlay.getchannel('A').point(lambda alpha:round(alpha*(1-ease((t-1.2)/.3)))))
        im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
    else:
        overlay=Image.new('RGBA',(W,H),(0,0,0,0))
        txt(overlay,'PaymentClient',145,y+16,47,PURPLE,True)
        txt(overlay,'settings: null',160,y+107,42,WHITE,mono=True)
        txt(overlay,'validated: false',160,y+191,42,WHITE,mono=True)
        code_run(overlay,[('new ',CYAN),('PaymentClient',PURPLE),('(trace)',WHITE)],110,617,40)
        txt(overlay,'Shown: setter-injected Settings',110,1130,39,CYAN,True)
        txt(overlay,'Trace is constructor instrumentation.',110,1202,35,MUTED)
        overlay.putalpha(overlay.getchannel('A').point(lambda alpha:round(alpha*ease((t-1.5)/.5))))
        im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
    if t<1.3:
        overlay=Image.new('RGBA',(W,H),(0,0,0,0))
        txt(overlay,'Same PaymentClient',110,935,38,CYAN,True)
        box(overlay,(620,1000,970,1255),outline=GREEN,width=3)
        txt(overlay,'@PostConstruct',795,1026,33,GREEN,True,center=True)
        txt(overlay,'Settings',795,1100,39,WHITE,True,center=True)
        txt(overlay,'available',795,1161,40,GREEN,True,center=True)
        arrow(overlay,(462,1124),(598,1124),1,CYAN)
        overlay.putalpha(overlay.getchannel('A').point(lambda alpha:round(alpha*(1-ease((t-1)/.3)))))
        im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
    return im

def construction_scene(t,data):
    a=anchors(data);supplies=cue(a,'construction_supplies','construction_injection','construction_dependency')
    p=reveal(t,supplies,.55);present=p>=.85
    im=base(['Spring supplies','the Settings dependency.'])
    box(im,(110,640,970,970),outline=PURPLE,width=3)
    txt(im,'PaymentClient',145,659,47,PURPLE,True)
    code_run(im,[('setSettings',CYAN),('(',WHITE),('settings',PURPLE),(')',WHITE)],145,748,40)
    txt(im,'settings: '+('present' if present else 'null'),160,850,42,GREEN if present else WHITE,mono=True)
    if t>=supplies:
        box(im,(110,1050,470,1255),outline=CYAN,width=3)
        txt(im,'Settings',290,1070,44,CYAN,True,center=True)
        txt(im,'HTTPS endpoint',290,1162,35,WHITE,center=True)
        arrow(im,(478,1115),(900,1115),min(1,p*2),CYAN)
        if p>.5:arrow(im,(900,1115),(900,900),(p-.5)*2,CYAN)
    return im

def callback_scene(t,data):
    a=anchors(data);post=cue(a,'callback_postconstruct','callback_post_construct','callback_callback');val=cue(a,'callback_validates','callback_validate')
    im=base(['@PostConstruct uses','the injected Settings.'])
    box(im,(110,625,970,715),outline=PURPLE,width=3)
    txt(im,'Spring init post-processor',540,644,41,PURPLE,True,center=True)
    arrow(im,(540,729),(540,781),reveal(t,post,.4),CYAN)
    if t>=post:
        box(im,(110,800,970,1255),outline=CYAN,width=3)
        txt(im,'jakarta.annotation',140,816,36,MUTED,mono=True)
        txt(im,'@PostConstruct',140,874,52,CYAN,True)
        code_run(im,[('void ',WHITE),('validate',CYAN),('()',WHITE)],140,960,44)
        if t>=val:
            txt(im,'settings.endpoint()',140,1040,41,PURPLE,mono=True)
            txt(im,'Dependency available',140,1157,41,GREEN,True)
    return im

def outcomes_scene(t,data):
    a=anchors(data);valid=cue(a,'outcomes_valid');ready=cue(a,'outcomes_continue','outcomes_ready')
    im=base(['Validate configuration.','Then continue startup.'])
    txt(im,'Separate tested contexts',110,599,35,MUTED)
    if t<valid:
        box(im,(110,670,970,1000),outline=RED,width=3)
        txt(im,'endpoint = http://…',140,696,43,RED,mono=True)
        txt(im,'validate() throws',140,795,44,WHITE,True)
        txt(im,'IllegalStateException',140,886,42,RED,True)
        if t>=cue(a,'outcomes_fails','outcomes_initialization'):
            box(im,(110,1060,970,1255),outline=RED,width=3)
            txt(im,'BeanCreationException',140,1079,42,RED,True)
            txt(im,'Context refresh fails',140,1169,39,WHITE)
    else:
        box(im,(110,670,970,1000),outline=GREEN,width=3)
        txt(im,'endpoint = https://…',140,696,43,GREEN,mono=True)
        txt(im,'HTTPS + host present',140,795,44,WHITE,True)
        txt(im,'validated: true',140,886,42,GREEN,mono=True)
        if t>=ready:
            box(im,(110,1060,970,1255),outline=GREEN,width=3)
            txt(im,'Bean ready for normal use',140,1080,42,GREEN,True)
            txt(im,'Initialization succeeded',140,1170,39,WHITE)
    return im

def boundaries_scene(t,data):
    a=anchors(data);im=base(['Ready for this bean.','Not a global signal.'])
    box(im,(110,640,970,900),outline=PURPLE,width=3)
    txt(im,'Other beans may be lazy.',140,660,44,WHITE,True)
    txt(im,'unrelated creations: 0',140,750,40,CYAN,mono=True)
    txt(im,'Observed during this callback',140,830,36,MUTED)
    if t>=cue(a,'boundaries_transactional','boundaries_proxy'):
        box(im,(110,1010,970,1255),outline=CYAN,width=3)
        txt(im,'Transactional proxy advice',140,1032,42,CYAN,True)
        txt(im,'Do not assume it is active here.',140,1124,38,WHITE)
    return im

def recap(im,steps):
    txt(im,'This bean’s verified path',110,585,40,CYAN,True)
    names=['App: register(AppConfig), refresh()','new PaymentClient(trace)','setSettings(settings)','@PostConstruct validate()','getBean(PaymentClient.class)','use() → ready:…']
    for i,title in enumerate(names[:steps]):
        y=672+i*98;success=i>=4
        box(im,(130,y,950,y+78),fill='#16352E' if success else CARD,outline=GREEN if success else PURPLE if i in(1,3) else CYAN,r=15,width=2)
        txt(im,title,540,y+15,39,GREEN if success else WHITE,True,center=True)
        if i:arrow(im,(540,y-17),(540,y-4),1,CYAN,4)

def proof_scene(t,data):
    a=anchors(data);construct=cue(a,'proof_construct');inject=cue(a,'proof_inject');validate=cue(a,'proof_validate');use=cue(a,'proof_use')
    im=base(['Actual tests.','Configuration verified.'])
    if t<construct:
        box(im,(110,640,970,1255),outline=GREEN,width=3)
        txt(im,'ACTUAL JUNIT RESULTS',140,664,35,GREEN,True)
        txt(im,'Order + both outcomes',140,760,45,WHITE,True)
        txt(im,'3 passed · 0 failed',540,904,51,GREEN,True,center=True)
        txt(im,'ready:payments.example.test',540,1035,39,GREEN,mono=True,center=True)
        txt(im,'Invalid endpoint → failure',140,1150,38,RED,True)
    else:
        n=2 if t<inject else 3 if t<validate else 4 if t<use else 5 if t<a['recap_complete'] else 6
        recap(im,n)
    return im

def thanks_scene(u):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True);lines(im,['Thanks for','watching.'],540,765,88,WHITE,True,center=True)
    line(im,[(315,1010),(315+450*min(1,u*4),1010)],CYAN,5);return im

def render_frame(t,data,with_caption=True):
    idx=next((i for i,s in enumerate(data['scenes']) if s['start']<=t<s['end']),6)
    sc=data['scenes'][idx];u=(t-sc['start'])/(sc['end']-sc['start'])
    if t<2:im=opening_visual(t,data)
    elif idx==0:im=initial_scene(t,data)
    elif idx==1:im=construction_scene(t,data)
    elif idx==2:im=callback_scene(t,data)
    elif idx==3:im=outcomes_scene(t,data)
    elif idx==4:im=boundaries_scene(t,data)
    elif idx==5:im=proof_scene(t,data)
    else:im=thanks_scene(u)
    if with_caption:
        c=next((c for c in data['captions'] if c['start']<=t<c['end']),None)
        if c:caption(im,c['text'])
    return im

def write_styles(data):
    geom=headline_geometry();g=geom[1]['bbox'];sha=hashlib.sha256((ASSETS/'Inter-Variable.ttf').read_bytes()).hexdigest()
    thumb={'font_family':'Inter','font_weight':900,'font_sizes':[v['size'] for v in geom],'font_axes':{'opsz':32,'wght':900},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'headline_lines':[v['text'] for v in geom],'headline_line_bounds':geom,'headline_bounds':[min(v['bbox'][0] for v in geom),min(v['bbox'][1] for v in geom),max(v['bbox'][2] for v in geom),max(v['bbox'][3] for v in geom)],'headline_roi':HEADLINE_ROI,'technical_roi':TECHNICAL_ROI,'highlight':{'background':BLUE,'corner_radius':20,'padding':[18,8],'bounds':[g[0]-18,g[1]-8,g[2]+18,g[3]+8]},'highlighted_phrase':'@PostConstruct','safe_area':[90,250,990,1520],'source_frame0_pixel_identical_to_cover':True,'opening_caption':data['captions'][0]['text'],'spoken_hook':HOOK,'caption_region':CAPTION_REGION,'stable_headline_seconds':[0,1],'technical_transition_seconds':[1,2]}
    sub={'font_family':'Inter','font_weight':700,'font_size':52,'font_axes':{'opsz':32,'wght':700},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'background':{'color':'#000000','opacity':.82,'alpha':209,'corner_radius':12},'padding':[26,14],'max_width':840,'center':[540,1380],'max_lines':2,'caption_region':CAPTION_REGION,'measurement':'Pillow ImageDraw.textbbox; actual glyph bounds; RGBA alpha_composite','line_gap':10}
    (ROOT/'thumbnail-style.json').write_text(json.dumps(thumb,indent=2)+'\n');(ROOT/'subtitle-style.json').write_text(json.dumps(sub,indent=2)+'\n')

def write_storyboard(data):
    actions=[
        ('Complete thumbnail and timing hook','All headline words are visible from sourceframe0, with a separate exact first hook cue in the caption band. The same PaymentClient has a null setter dependency in its constructor and an available Settings reference at PostConstruct. A lifecycle marker moves from1/60s. From1–2s the constructor card becomes the enlarged original PaymentClient; old and new headlines leave/enter sequentially without doubling or a black frame.'),
        ('Construction then setter injection','The constructor has already received Trace instrumentation, while the illustrated Settings dependency is absent. Spring calls setSettings(settings). A Settings configuration object supplies the setter reference, and the target field changes from null to present.'),
        ('Jakarta callback after injection','A Spring initialization post-processor invokes the jakarta.annotation.PostConstruct validate callback. The callback reads settings.endpoint(); that injected business dependency is available. This is inside before-initialization bean post-processing, not after all processors or all application beans.'),
        ('Actual invalid and valid contexts','Separate tested contexts show http endpoint validation throwing actual IllegalStateException, nested in BeanCreationException as context refresh fails. The valid https endpoint includes a host, sets the demo validated field true and permits startup/normal use. No external payment or network check is performed.'),
        ('Per-bean boundary','The unrelated lazy bean has zero creations during the target callback, so this does not signal that every bean is ready. Transactional proxy advice must not be assumed active during this callback. No transactional proxy test or universal AOP claim is invented.'),
        ('Real tests and concrete overview','Show the three actual passing JUnit tests and real ready:payments.example.test result, then progressively reveal application registers AppConfig and refreshes→constructor→setSettings→PostConstruct validate→getBean→use. The completed view remains readable for at least two seconds before the outro.'),
        ('Thanks','A brief spoken Thanks for watching card inside the same MP4 follows the completed overview reading hold.')
    ]
    rows=['# Timed storyboard — @PostConstruct','','Locked topic and publication date2026-12-02 retained. Actual local ASR word windows drive cues. Native1080×1920/60FPS. Critical content90..990/250..1520; separate captionscenteredaroundY1380.','','| Time(s) | Scene | Mechanism and qualification |','| --- | --- | --- |']
    for sc,(title,action) in zip(data['scenes'],actions):rows.append(f"| {sc['start']:.6f}–{sc['end']:.6f} | {title} | {action} |")
    rows+=['',f"Completed recap hold: **{data['recap_hold_start']:.6f}–{data['recap_hold_end']:.6f}s** before Thanks.",'','## Verified target path','','constructed→injected→post-construct→validated→used. Constructor injection happens during construction; only the illustrated Settings setter dependency is absent initially. The demo validated flag is application state, not a universal Spring internal flag. Jakarta annotationAPI2.1.1/Spring6.2.11 tests verify order, callback access, normal use, invalid-init failure and a separate plain-new annotation control.','','## Final observed speech cues','','```json',json.dumps(data['scene_cues_absolute'],indent=2),'```','','Inter900104/100/104pxwhiteheadline, blue#0866FFrounded@PostConstructhighlight; Inter70052pxwhitecaptionsonblack82%RGBA,r12,padding26/14. Images and programmatic waveform checks do not establish auditory acceptance.']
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
    assert java['annotation_namespace']=='jakarta.annotation.PostConstruct' and all(java['verified_semantics'].values())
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
