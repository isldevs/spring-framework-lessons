#!/usr/bin/env python3
"""Original native-resolution Pillow animation of Spring-managed field injection and explicit constructor dependencies.

Cover and source frame0 share the exact same composition. Inter axes, measured
RGBA captions and opening motion are recorded for reproducible QA.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import argparse, hashlib, json, math, subprocess
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
ASSETS=ROOT/'source/assets'
W,H,FPS=1080,1920,60
NAVY='#090F20';WHITE='#FFFFFF';BLUE='#0866FF';CYAN='#5CDDFA';PURPLE='#B397FF';GREEN='#94E568';RED='#FF7D91';MUTED='#ADBCD2';CARD='#112137';EDGE='#2B3F5D'
HOOK="This service hides a required dependency."
FONTS={};TEXT_BOUNDS=[];CAPTION_LAYOUTS=[]
CAPTION_REGION=[90,1295,990,1505]
HEADLINE_ROI=[100,450,990,915]
TECHNICAL_ROI=[100,930,980,1275]

def font(size,bold=False,mono=False,weight=None):
    weight=weight or (800 if bold else 500)
    key=(size,mono,weight)
    if key not in FONTS:
        f=ImageFont.truetype(str(ASSETS/('DejaVuSansMono.ttf' if mono else 'Inter-Variable.ttf')),size)
        if not mono:f.set_variation_by_axes([32,weight])
        FONTS[key]=f
    return FONTS[key]

def txt(im,s,x,y,size=44,color=WHITE,bold=False,mono=False,center=False,weight=None):
    d=ImageDraw.Draw(im);f=font(size,bold,mono,weight)
    if center:x-=d.textlength(s,font=f)/2
    x,y=round(x),round(y);b=d.textbbox((x,y),s,font=f)
    TEXT_BOUNDS.append({'text':s,'bbox':list(b),'size':size,'weight':weight or(800 if bold else 500)})
    d.text((x,y),s,font=f,fill=color)

def lines(im,items,x,y,size=44,color=WHITE,bold=False,mono=False,gap=1.2,center=False,weight=None):
    for i,s in enumerate(items):txt(im,s,x,y+i*size*gap,size,color,bold,mono,center,weight)
def box(im,xy,fill=CARD,outline=EDGE,r=20,width=2):ImageDraw.Draw(im).rounded_rectangle(tuple(map(round,xy)),r,fill,outline,width)
def line(im,pts,color=CYAN,width=4):ImageDraw.Draw(im).line(pts,fill=color,width=width,joint='curve')
def ease(v):v=max(0,min(1,v));return v*v*(3-2*v)
def reveal(t,start,duration=.25):return ease((t-start)/duration)
def arrow(im,a,b,p=1,color=CYAN,width=5):
    p=max(0,min(1,p));e=(a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p);line(im,[a,e],color,width)
    if p>.01:
        angle=math.atan2(b[1]-a[1],b[0]-a[0]);n=13
        line(im,[(e[0]-n*math.cos(angle-.55),e[1]-n*math.sin(angle-.55)),e,(e[0]-n*math.cos(angle+.55),e[1]-n*math.sin(angle+.55))],color,width)
def check(im,x,y,color=GREEN):line(im,[(x-12,y),(x-3,y+12),(x+15,y-14)],color,5)

def make_bg():
    yy,xx=np.mgrid[0:H,0:W];glow=np.exp(-(((xx-800)/780)**2+((yy-1000)/1000)**2));a=np.zeros((H,W,3),np.uint8)
    for k,(b,v) in enumerate(zip((9,15,32),(4,8,15))):a[:,:,k]=b+v*glow
    im=Image.fromarray(a);d=ImageDraw.Draw(im)
    for x in range(90,1000,90):d.line((x,920,x,1290),fill='#15253D',width=1)
    for y in range(940,1290,70):d.line((90,y,990,y),fill='#15253D',width=1)
    return im
BG=make_bg()

def caption_layout(text):
    size=52;weight=700;f=font(size,weight=weight);d=ImageDraw.Draw(BG);rows=[];row=''
    if text==HOOK:
        # Coherent balanced wrapping, retaining the exact complete spoken cue.
        rows=["This service hides", "a required dependency."]
    else:
        for word in text.split():
            candidate=(row+' '+word).strip();b=d.textbbox((0,0),candidate,font=f)
            if b[2]-b[0]>788 and row:rows.append(row);row=word
            else:row=candidate
        if row:rows.append(row)
    if len(rows)>2:raise ValueError(('Caption needs shorter phrase',text,rows))
    dims=[d.textbbox((0,0),s,font=f) for s in rows]
    widths=[b[2]-b[0] for b in dims];heights=[b[3]-b[1] for b in dims]
    if max(widths,default=0)>788:raise ValueError(('Caption word too wide',text))
    gap=10;content_h=sum(heights)+gap*(len(rows)-1);rw=max(widths,default=0)+52;rh=content_h+28
    left=round(540-rw/2);top=round(1380-rh/2);rect=[left,top,left+rw,top+rh]
    bounds=[];origins=[];y=top+14
    for s,b,w,h in zip(rows,dims,widths,heights):
        x=round(540-w/2);bounds.append([x,y,x+w,y+h]);origins.append([x-b[0],y-b[1]]);y+=h+gap
    result={'text_lines':rows,'text_bounds':bounds,'rect':rect,'origins':origins,'font_size':size,'weight':weight,'opacity':.82,'alpha':209,'padding':[26,14],'corner_radius':12,'max_width':840,'center':[540,1380]}
    if not(90<=rect[0]<rect[2]<=990 and 250<=rect[1]<rect[3]<=1520):raise ValueError(('Unsafe caption',text,result))
    return result

def caption(im,text):
    layout=caption_layout(text);overlay=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(overlay)
    d.rounded_rectangle(tuple(layout['rect']),12,fill=(0,0,0,209))
    f=font(52,weight=700)
    for s,origin,b in zip(layout['text_lines'],layout['origins'],layout['text_bounds']):
        d.text(tuple(origin),s,font=f,fill=(255,255,255,255));TEXT_BOUNDS.append({'text':s,'bbox':b,'size':52,'weight':700,'caption':True})
    im.paste(Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB'))
    CAPTION_LAYOUTS.append({'text':text,**layout})
    return layout

def base(title):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True)
    lines(im,title,110,422,64,WHITE,True,gap=1.08)
    return im

def context(im,xy=(110,900,970,1268),ready=False):
    box(im,xy,fill='#0C1D30',outline=PURPLE,r=23,width=2)
    x,y,x2,y2=xy;txt(im,'SPRING CONTAINER',x+24,y+15,30,PURPLE,True)
    if ready:txt(im,'READY',x2-136,y+18,28,GREEN,True)

def node(im,title,x,y,w=340,h=135,sub=None,color=GREEN,size=40):
    box(im,(x,y,x+w,y+h),fill='#16352E' if color==GREEN else '#17253E',outline=color,r=18,width=3)
    txt(im,title,x+w/2,y+18,size,color,True,center=True)
    if sub:txt(im,sub,x+w/2,y+h-40,28,WHITE,center=True)

def code_run(im,runs,x,y,size=36):
    d=ImageDraw.Draw(im);f=font(size,mono=True)
    for s,color in runs:
        txt(im,s,x,y,size,color,mono=True);x+=d.textlength(s,font=f)




def headline_geometry():
    d=ImageDraw.Draw(BG);out=[]
    for i,s in enumerate(['Field Injection','vs Constructor','Which Is Better?']):
        x=128 if i==1 else 110;y=475+i*151;f=font(104,weight=900)
        out.append({'text':s,'size':104,'origin':[x,y],'bbox':list(d.textbbox((x,y),s,font=f))})
    return out

def cover_headline(im,alpha=1):
    for item in headline_geometry():
        x,y=item['origin'];b=item['bbox']
        if item['text']=='vs Constructor':box(im,(b[0]-18,b[1]-8,b[2]+18,b[3]+8),BLUE,None,20)
        txt(im,item['text'],x,y,item['size'],WHITE,weight=900)

def field_card(im,y=945,progress=1,motion_t=None):
    # One real annotated field and a managed reference supplied after construction.
    box(im,(110,y,970,y+325),outline=CYAN,r=22)
    txt(im,'@Autowired',140,y+18,40,PURPLE,mono=True)
    code_run(im,[('private ',WHITE),('PaymentGateway',CYAN)],140,y+76,40)
    txt(im,'    gateway;',140,y+132,40,WHITE,mono=True)
    box(im,(140,y+213,355,y+300),fill='#18273E',outline=PURPLE,r=15)
    txt(im,'Spring',247,y+231,37,PURPLE,True,center=True)
    arrow(im,(372,y+257),(520,y+257),progress,CYAN,5)
    box(im,(540,y+213,938,y+300),fill='#16352E',outline=GREEN,r=15)
    txt(im,'field: managed ref',739,y+236,34,GREEN,True,center=True)
    if motion_t is not None:
        cx=374+132*((motion_t/.85)%1);ImageDraw.Draw(im).ellipse((cx-6,y+251,cx+6,y+263),fill=WHITE)

def cover_base(t=0):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True);cover_headline(im)
    field_card(im,945,1,t)
    return im

def cover():
    im=cover_base();caption(im,HOOK);return im

def cue(data,key,name,scene,fraction):
    return float(data.get('scene_cues_absolute',{}).get(key,{}).get(name,data['scenes'][scene-1]['start']+(data['scenes'][scene-1]['end']-data['scenes'][scene-1]['start'])*fraction))

def anchors(data):
    vals={
      'managed_constructs':cue(data,'managed','constructs',2,.15),
      'managed_sets':cue(data,'managed','sets',2,.60),
      'direct_new':cue(data,'direct','new',3,.05),
      'direct_null':cue(data,'direct','null',3,.50),
      'direct_fails':cue(data,'direct','fails',3,.80),
      'constructor_explicit':cue(data,'constructor','explicit',4,.25),
      'constructor_guard':cue(data,'constructor','guard',4,.45),
      'constructor_rejects':cue(data,'constructor','rejects',4,.60),
      'unit_fake':cue(data,'unit','fake',5,.18),
      'unit_direct':cue(data,'unit','direct',5,.38),
      'unit_records':cue(data,'unit','records',5,.56),
      'unit_nospring':cue(data,'unit','nospring',5,.78),
      'proof_managed':cue(data,'proof','managed',6,.02),
      'proof_isolated':cue(data,'proof','isolated',6,.25),
      'proof_recap':cue(data,'proof','recap',6,.48),
      'recap_complete':cue(data,'proof','complete',6,.69)}
    vals['recap_complete']=min(vals['recap_complete'],float(data['recap_hold_start'])-.02)
    return vals

def mechanism_anchors(data):return anchors(data)

def opening_visual(t,data):
    if t<=1:return cover_base(t)
    p=ease(t-1);im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True)
    old=Image.new('RGBA',(W,H),(0,0,0,0));cover_headline(old)
    old.putalpha(old.getchannel('A').point(lambda a:round(a*(1-ease((t-1)/.45)))))
    im=Image.alpha_composite(im.convert('RGBA'),old).convert('RGB')
    if t>=1.5:
        layer=Image.new('RGBA',(W,H),(0,0,0,0));lines(layer,['Field injection works','inside Spring.'],110,422,64,WHITE,True,gap=1.08)
        layer.putalpha(layer.getchannel('A').point(lambda a:round(a*ease((t-1.5)/.5))))
        im=Image.alpha_composite(im.convert('RGBA'),layer).convert('RGB')
    # The annotated field and its actual reference path travel into the explanation.
    field_card(im,945-325*p,1,t)
    return im

def managed_scene(t,data):
    a=anchors(data);im=base(['Field injection works','inside Spring.'])
    txt(im,'SPRING-MANAGED INSTANCE',110,574,32,PURPLE,True)
    box(im,(110,625,970,860),outline=CYAN)
    txt(im,'@Autowired',140,648,40,PURPLE,mono=True)
    code_run(im,[('private ',WHITE),('PaymentGateway',CYAN)],140,711,40)
    txt(im,'    gateway;',140,774,40,WHITE,mono=True)
    if t>=a['managed_constructs']:
        node(im,'FieldPaymentService',490,970,460,170,'constructed; field unset',PURPLE,42)
        txt(im,'1  Construct service',135,890,38,WHITE,True)
    if t>=a['managed_sets']:
        node(im,'Gateway',130,990,305,130,'managed bean',PURPLE,40)
        arrow(im,(447,1055),(480,1055),reveal(t,a['managed_sets'],.25),CYAN)
        box(im,(490,970,950,1140),fill='#16352E',outline=GREEN)
        txt(im,'FieldPaymentService',720,994,42,GREEN,True,center=True)
        txt(im,'gateway: managed ref',720,1080,33,WHITE,mono=True,center=True)
        txt(im,'2  Spring sets the field',135,1205,40,GREEN,True)
    return im

def direct_scene(t,data):
    a=anchors(data);im=base(['Plain new skips','Spring field injection.'])
    txt(im,'OUTSIDE SPRING',110,580,32,PURPLE,True)
    box(im,(110,635,970,810),outline=CYAN)
    txt(im,'new FieldPaymentService()',140,690,43,CYAN,mono=True)
    if t>=a['direct_new']:
        arrow(im,(540,830),(540,905),reveal(t,a['direct_new'],.25),CYAN)
        node(im,'FieldPaymentService',130,925,820,140,'gateway: null',RED if t>=a['direct_null'] else PURPLE,44)
    if t>=a['direct_fails']:
        txt(im,'pay(2500)',140,1110,43,CYAN,mono=True)
        arrow(im,(420,1139),(530,1139),reveal(t,a['direct_fails'],.22),RED)
        txt(im,'NullPointerException',140,1190,43,RED,mono=True)
    return im

def constructor_scene(t,data):
    a=anchors(data);im=base(['Put required inputs','in the constructor.'])
    box(im,(110,610,970,1145),outline=CYAN)
    code_run(im,[('final ',PURPLE),('PaymentGateway',CYAN),(' gateway;',WHITE)],140,634,40)
    txt(im,'ConstructorPaymentService(',140,725,40,WHITE,mono=True)
    code_run(im,[('  PaymentGateway',CYAN),(' gateway) {',WHITE)],140,787,40)
    if t>=a['constructor_guard']:
        txt(im,'  this.gateway =',140,878,40,WHITE,mono=True)
        txt(im,'    Objects.requireNonNull(',140,940,40,GREEN,mono=True)
        txt(im,'      gateway, "gateway");',140,1002,40,GREEN,mono=True)
        txt(im,'}',140,1064,40,WHITE,mono=True)
    if t>=a['constructor_rejects']:
        txt(im,'Our explicit guard rejects null.',110,1202,40,GREEN,True)
    else:txt(im,'The argument is visible to callers.',110,1202,39,WHITE,True)
    return im

def unit_scene(t,data):
    a=anchors(data);im=base(['Pass a fake directly.','No Spring context.'])
    if t>=a['unit_fake']:
        node(im,'fake PaymentGateway',130,630,820,120,'a test double, not a Spring bean',PURPLE,46)
    if t>=a['unit_direct']:
        arrow(im,(540,767),(540,838),reveal(t,a['unit_direct'],.23),CYAN)
        box(im,(110,855,970,1015),outline=CYAN)
        txt(im,'new ConstructorPaymentService(',140,878,40,WHITE,mono=True)
        txt(im,'  fake)',140,944,40,CYAN,mono=True)
    if t>=a['unit_records']:
        txt(im,'pay(2500) → fake-paid:2500',140,1085,40,GREEN,mono=True)
        txt(im,'fake.calls: 1   lastCents: 2500',140,1161,37,WHITE,mono=True)
    return im

def recap(im,stage=3):
    node(im,'Unit test creates fake',140,625,800,135,'PaymentGateway test double',PURPLE,43)
    if stage>=1:
        arrow(im,(540,775),(540,830),1,CYAN)
        node(im,'ConstructorPaymentService',140,840,800,135,'caller supplies fake as constructor argument',GREEN,41)
    if stage>=2:
        arrow(im,(540,990),(540,1040),1,CYAN)
        node(im,'pay(2500) → fake-paid:2500',140,1050,800,135,'one recorded call; assertion passes',GREEN,40)
    txt(im,'ISOLATED: NO SPRING CONTEXT',110,1225,34,PURPLE,True)

def proof_scene(t,data):
    a=anchors(data);im=base(['Spring wiring verified.','Plain Java test passes.'])
    if t<a['proof_recap']:
        box(im,(110,630,970,1140),outline=GREEN)
        txt(im,'ACTUAL JUNIT RESULTS',140,655,34,GREEN,True)
        if t>=a['proof_managed']:
            txt(im,'Field + constructor: pass',140,744,45,WHITE,True)
            txt(im,'Spring-managed: same gateway',140,825,38,WHITE,True)
        if t>=a['proof_isolated']:
            txt(im,'Isolated fake test: pass',140,925,45,GREEN,True)
            txt(im,'Null guard test: pass',140,1010,42,WHITE,True)
    else:
        p=(t-a['proof_recap'])/max(.1,a['recap_complete']-a['proof_recap'])
        recap(im,0 if p<.33 else 1 if p<.66 else 2)
    return im

def thanks_scene(u):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True)
    lines(im,['Thanks for','watching.'],540,765,88,WHITE,True,center=True)
    line(im,[(315,1010),(315+450*min(1,u*4),1010)],CYAN,5)
    return im

def render_frame(t,data,with_caption=True):
    idx=next((i for i,s in enumerate(data['scenes']) if s['start']<=t<s['end']),6)
    sc=data['scenes'][idx];u=(t-sc['start'])/(sc['end']-sc['start'])
    im=opening_visual(t,data) if t<2 else [managed_scene,managed_scene,direct_scene,constructor_scene,unit_scene,proof_scene][idx](t,data) if idx<6 else thanks_scene(u)
    if with_caption:
        c=next((c for c in data['captions'] if c['start']<=t<c['end']),None)
        if c:caption(im,c['text'])
    return im

def write_styles(data):
    geometry=headline_geometry();g=geometry[1]['bbox'];fontsha=hashlib.sha256((ASSETS/'Inter-Variable.ttf').read_bytes()).hexdigest()
    thumb={'font_family':'Inter','font_weight':900,'font_sizes':[104,104,104],'font_size':104,'font_axes':{'opsz':32,'wght':900},'font_file':'source/assets/Inter-Variable.ttf','font_sha256':fontsha,'text_color':WHITE,'headline_lines':[g['text'] for g in geometry],'headline_line_bounds':geometry,'headline_bounds':[min(g['bbox'][0] for g in geometry),min(g['bbox'][1] for g in geometry),max(g['bbox'][2] for g in geometry),max(g['bbox'][3] for g in geometry)],'headline_roi':HEADLINE_ROI,'technical_roi':TECHNICAL_ROI,'highlight':{'background':BLUE,'corner_radius':20,'padding':[18,8],'bounds':[g[0]-18,g[1]-8,g[2]+18,g[3]+8]},'highlighted_phrase':'vs Constructor','safe_area':[90,250,990,1520],'source_frame0_pixel_identical_to_cover':True,'opening_caption':HOOK,'caption_region':CAPTION_REGION,'stable_headline_seconds':[0,1],'technical_transition_seconds':[1,2]}
    sub={'font_family':'Inter','font_weight':700,'font_size':52,'font_axes':{'opsz':32,'wght':700},'font_file':'source/assets/Inter-Variable.ttf','font_sha256':fontsha,'text_color':WHITE,'background':{'color':'#000000','opacity':.82,'alpha':209,'corner_radius':12},'padding':[26,14],'max_width':840,'center':[540,1380],'max_lines':2,'caption_region':CAPTION_REGION,'measurement':'Pillow ImageDraw.textbbox; actual glyph bounds; RGBA alpha_composite','line_gap':10}
    (ROOT/'thumbnail-style.json').write_text(json.dumps(thumb,indent=2)+'\n');(ROOT/'subtitle-style.json').write_text(json.dumps(sub,indent=2)+'\n')

def main():
    data=json.loads((ROOT/'source/timing.json').read_text());cover().save(ROOT/'cover.png');write_styles(data)
    thumbs=[];TEXT_BOUNDS.clear();CAPTION_LAYOUTS.clear()
    samples=list(np.linspace(0,data['duration']-1/60,250))+[0,.5,1,1.25,1.5,1.75,2]+[t+v for t in anchors(data).values() for v in [-.001,.001,.3] if 0<=t+v<data['duration']]
    for t in samples:render_frame(float(t),data)
    bad=[b for b in TEXT_BOUNDS if b['bbox'][0]<90 or b['bbox'][1]<250 or b['bbox'][2]>990 or b['bbox'][3]>1520]
    exact=np.array_equal(np.asarray(cover()),np.asarray(render_frame(0,data)))
    result={'samples':len(samples),'unique_text_bounds':len({(r['text'],tuple(r['bbox'])) for r in TEXT_BOUNDS}),'violations':bad,'source_frame0_cover_exact':bool(exact),'passed':not bad and bool(exact)}
    (ROOT/'source/evidence/layout-preflight.json').write_text(json.dumps(result,indent=2)+'\n');assert result['passed'],result
    (ROOT/'source/evidence/caption-layouts.json').write_text(json.dumps(CAPTION_LAYOUTS,indent=2)+'\n')
    for i,s in enumerate(data['scenes']):
        im=render_frame(s['start']+(s['end']-s['start'])*.85,data);im.save(ROOT/f'qa/scene-{i}.png');thumbs.append(im.resize((270,480)))
    contact=Image.new('RGB',(1080,960),NAVY)
    for i,im in enumerate(thumbs):contact.paste(im,(i%4*270,i//4*480))
    contact.save(ROOT/'qa/mobile-preview.png')
    for name,crop,size in [('cover-feed',(0,0,1080,1920),(270,480)),('cover-profile-square',(0,420,1080,1500),(360,360)),('cover-profile-portrait',(0,240,1080,1680),(360,480))]:cover().crop(crop).resize(size,Image.Resampling.LANCZOS).save(ROOT/'qa'/f'{name}.png')
    opening=Image.new('RGB',(1512,384),NAVY)
    for i,t in enumerate([0,.5,1,1.25,1.5,1.75,2]):opening.paste(render_frame(t,data).resize((216,384)),(i*216,0))
    opening.save(ROOT/'qa/source-opening-contact.png')
    if '--render' not in __import__('sys').argv:
        print(json.dumps(result,indent=2));return
    count=math.ceil(data['duration']*FPS)
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','pipe:0','-i',str(ROOT/'source/animation/mix.wav'),'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','fast','-crf','19','-threads','2','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t',str(count/60),'-movflags','+faststart',str(ROOT/'video.mp4')]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for n in range(count):
        p.stdin.write(render_frame(n/60,data).tobytes())
        if n%600==0:print(n,count,flush=True)
    p.stdin.close();assert p.wait()==0
if __name__=='__main__':main()
