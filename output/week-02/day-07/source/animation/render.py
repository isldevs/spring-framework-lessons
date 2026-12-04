#!/usr/bin/env python3
"""Original iSLDevs Pillow animation of isolated constructor-injection unit tests.

The illustrated result and interactions were verified by real isolated JUnit tests.
Narration/visual cues follow observed local ASR timestamps. No container/proxy or
performance behavior is implied by the plain-Java test.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import argparse, hashlib, json, math, subprocess
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
ASSETS=Path(__file__).resolve().parent/'assets'
W,H,FPS=1080,1920,60
NAVY='#090F20';WHITE='#FFFFFF';BLUE='#0866FF';CYAN='#5CDDFA';PURPLE='#B397FF';GREEN='#94E568';RED='#FF7D91';MUTED='#ADBCD2';CARD='#112137';EDGE='#2B3F5D'
HOOK='Test your Spring service without starting Spring.'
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
    if text==HOOK:rows=['Test your Spring service','without starting Spring.']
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
    for i,(s,size) in enumerate([('Test Spring',104),('Services Without',100),('Starting Spring',104)]):
        x=128 if i==2 else 110;y=475+i*150
        out.append({'text':s,'size':size,'origin':[x,y],'bbox':list(d.textbbox((x,y),s,font=font(size,weight=900)))})
    return out

def cover_headline(im):
    for item in headline_geometry():
        x,y=item['origin'];b=item['bbox']
        if item['text']=='Starting Spring':box(im,(b[0]-18,b[1]-8,b[2]+18,b[3]+8),BLUE,None,20)
        txt(im,item['text'],x,y,item['size'],WHITE,weight=900)

def test_panel(im,y=945,t=0):
    # Literal operations and result from the executed isolated JUnit test.
    box(im,(110,y,970,y+330),outline=CYAN,r=18)
    txt(im,'JUnit · no Spring context',140,y+18,35,GREEN,True)
    code_run(im,[('new ',PURPLE),('OrderService',WHITE),('(',WHITE),('fake',CYAN),(')',WHITE)],140,y+86,43)
    txt(im,'placeOrder(1250, 2)',140,y+153,43,WHITE,mono=True)
    check(im,155,y+262);txt(im,'2 isolated tests passed',188,y+235,40,GREEN,True)
    # A reference highlight traverses the actual fake constructor argument.
    d=ImageDraw.Draw(im);f=font(43,mono=True);x=140+d.textlength('new OrderService(',font=f)
    width=d.textlength('fake',font=f);line(im,[(x,y+141),(x+width,y+141)],CYAN,3)
    q=(t/.85)%1;cx=x+width*q
    d.ellipse((cx-5,y+136,cx+5,y+146),fill=WHITE)

def cover_base(t=0):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True);cover_headline(im);test_panel(im,945,t);return im

def cover():
    im=cover_base();caption(im,HOOK);return im

def anchors(data):
    out={k+'_'+n:float(v) for k,d in data['scene_cues_absolute'].items() for n,v in d.items()}
    out['recap_complete']=float(data['recap_cues_absolute']['complete']);return out

def opening_visual(t,data):
    if t<=1:return cover_base(t)
    p=ease(t-1);im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True)
    old=Image.new('RGBA',(W,H),(0,0,0,0));cover_headline(old)
    old.putalpha(old.getchannel('A').point(lambda a:round(a*(1-ease((t-1)/.45)))))
    im=Image.alpha_composite(im.convert('RGBA'),old).convert('RGB')
    if t>=1.5:
        layer=Image.new('RGBA',(W,H),(0,0,0,0));lines(layer,['One service.','One dependency.'],110,420,66,WHITE,True,gap=1.08)
        layer.putalpha(layer.getchannel('A').point(lambda a:round(a*ease((t-1.5)/.5))))
        im=Image.alpha_composite(im.convert('RGBA'),layer).convert('RGB')
    test_panel(im,945-300*p,t);return im

def tile(im,title,xy,color=PURPLE,sub=None,size=43,mono=False):
    x,y,x2,y2=xy;box(im,xy,fill='#16352E' if color==GREEN else CARD,outline=color,r=18,width=3)
    txt(im,title,(x+x2)/2,y+18,size,color,True,mono=mono,center=True)
    if sub:txt(im,sub,(x+x2)/2,y2-50,35,WHITE,center=True)

def dependency_scene(t,data):
    a=anchors(data);im=base(['One service.','One dependency.'])
    if t<a['dependency_service']:
        # The hook may finish after2s; retain the technical introduction, never outro.
        test_panel(im,645,t);return im
    box(im,(110,640,970,925),outline=PURPLE)
    code_run(im,[('class ',PURPLE),('OrderService',WHITE)],140,662,43)
    if t>=a['dependency_gateway']:
        txt(im,'OrderService(PaymentGateway',140,740,40,WHITE,mono=True)
        txt(im,'             gateway)',140,802,40,CYAN,mono=True)
        txt(im,'Required constructor dependency',140,864,35,MUTED)
    if t>=a['dependency_test']:
        txt(im,'Plain Java unit test',110,970,43,CYAN,True)
    if t>=a['dependency_fake']:
        tile(im,'RecordingGateway',(110,1040,970,1235),PURPLE,'implements PaymentGateway',46)
    return im

def construction_scene(t,data):
    a=anchors(data);im=base(['Supply the fake','through the constructor.'])
    tile(im,'RecordingGateway fake',(110,640,970,805),PURPLE,'calls = 0 · lastCents = 0',44)
    arrow(im,(540,820),(540,900),reveal(t,a['construction_pass'],.38),CYAN)
    box(im,(110,920,970,1125),outline=CYAN)
    code_run(im,[('new ',PURPLE),('OrderService',WHITE),('(',WHITE),('fake',CYAN),(')',WHITE)],140,944,44)
    if t>=a['construction_constructor']:
        txt(im,'gateway → the same fake reference',140,1034,38,GREEN,True)
    if t>=a['construction_no_context']:
        tile(im,'No ApplicationContext loaded',(110,1160,970,1275),GREEN,None,41)
    return im

def execution_scene(t,data):
    a=anchors(data);im=base(['Run the business logic.'])
    box(im,(110,640,970,765),outline=CYAN)
    txt(im,'service.placeOrder(1250, 2)',540,674,42,CYAN,mono=True,center=True)
    if t>=a['execution_multiply']:
        txt(im,'1250 × 2',540,800,70,WHITE,True,center=True)
    if t>=a['execution_quantity']:
        txt(im,'= 2500 cents',540,885,57,GREEN,True,center=True)
    if t>=a['execution_charge']:
        arrow(im,(540,958),(540,997),reveal(t,a['execution_charge'],.26),CYAN)
        box(im,(110,1012,970,1265),outline=PURPLE)
        txt(im,'RecordingGateway',540,1034,43,PURPLE,True,center=True)
        txt(im,'charge(2500)',540,1103,43,CYAN,mono=True,center=True)
        called=t>=a['execution_fake']
        txt(im,'calls: '+('1' if called else '0'),150,1167,35,GREEN if called else WHITE,mono=True)
        txt(im,'lastCents: '+('2500' if called else '0'),490,1167,35,GREEN if called else WHITE,mono=True)
        if t>=a['execution_amount']:
            txt(im,'returns "fake-paid:2500"',540,1221,35,GREEN,mono=True,center=True)
    return im

def assertions_scene(t,data):
    a=anchors(data);im=base(['Assert results','and interactions.'])
    box(im,(110,640,970,1100),outline=GREEN)
    txt(im,'ACTUAL JUNIT ASSERTIONS',140,665,35,GREEN,True)
    if t>=a['assertions_result']:
        code_run(im,[('assertEquals',PURPLE),('(',WHITE)],140,735,38)
        txt(im,'  "order:fake-paid:2500", result);',140,788,38,GREEN,mono=True)
    if t>=a['assertions_amount']:
        txt(im,'assertEquals(2500,',140,872,38,WHITE,mono=True)
        txt(im,'             fake.lastCents);',140,924,38,CYAN,mono=True)
    if t>=a['assertions_count']:
        txt(im,'assertEquals(1, fake.calls);',140,1010,38,WHITE,mono=True)
    if t>=a['assertions_logic']:
        box(im,(110,1140,970,1275),fill='#16352E',outline=GREEN)
        txt(im,'Logic and delegation',540,1154,43,GREEN,True,center=True)
        if t>=a['assertions_scope']:
            txt(im,'Not container wiring or proxies',540,1218,35,WHITE,center=True)
    return im

def recap(im,stage):
    tile(im,'JUnit creates the fake',(130,625,950,750),PURPLE,'RecordingGateway',43)
    if stage>=1:
        arrow(im,(540,761),(540,794),1,CYAN)
        tile(im,'new OrderService(fake)',(130,805,950,930),CYAN,'same reference supplied',42,mono=True)
    if stage>=2:
        arrow(im,(540,941),(540,974),1,CYAN)
        tile(im,'placeOrder(1250, 2)',(130,985,950,1110),CYAN,'charge(2500) → fake receipt',42,mono=True)
    if stage>=3:
        arrow(im,(540,1120),(540,1154),1,GREEN)
        tile(im,'Assert result + interactions',(130,1165,950,1285),GREEN,'receipt · 2500 cents · 1 call',39)

def proof_scene(t,data):
    a=anchors(data);im=base(['Two isolated tests.','Both passed.'])
    if t<a['proof_supply']:
        box(im,(110,640,970,1225),outline=GREEN)
        txt(im,'ACTUAL JUNIT RESULTS',140,670,35,GREEN,True)
        if t>=a['proof_tests']:
            txt(im,'Total and fake call verified',145,770,43,GREEN,True)
            txt(im,'Zero quantity rejected',145,874,43,WHITE,True)
            txt(im,'before any gateway call',145,930,37,MUTED)
        if t>=a['proof_pass']:
            txt(im,'2 passed · 0 failed',540,1090,51,GREEN,True,center=True)
    else:
        stage=0 if t<a['proof_double'] else 1 if t<a['proof_run'] else 2 if t<a['recap_complete'] else 3
        recap(im,stage)
    return im

def thanks_scene(u):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True)
    lines(im,['Thanks for','watching.'],540,765,88,WHITE,True,center=True)
    line(im,[(315,1010),(315+450*min(1,u*4),1010)],CYAN,5);return im

def render_frame(t,data,with_caption=True):
    idx=next((i for i,s in enumerate(data['scenes']) if s['start']<=t<s['end']),6)
    sc=data['scenes'][idx];u=(t-sc['start'])/(sc['end']-sc['start'])
    if t<2:im=opening_visual(t,data)
    elif idx in (0,1):im=dependency_scene(t,data)
    elif idx==2:im=construction_scene(t,data)
    elif idx==3:im=execution_scene(t,data)
    elif idx==4:im=assertions_scene(t,data)
    elif idx==5:im=proof_scene(t,data)
    else:im=thanks_scene(u)
    if with_caption:
        c=next((c for c in data['captions'] if c['start']<=t<c['end']),None)
        if c:caption(im,c['text'])
    return im

def write_styles(data):
    geom=headline_geometry();g=geom[2]['bbox'];sha=hashlib.sha256((ASSETS/'Inter-Variable.ttf').read_bytes()).hexdigest()
    thumb={'font_family':'Inter','font_weight':900,'font_sizes':[104,100,104],'font_axes':{'opsz':32,'wght':900},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'headline_lines':[v['text'] for v in geom],'headline_line_bounds':geom,'headline_bounds':[min(v['bbox'][0] for v in geom),min(v['bbox'][1] for v in geom),max(v['bbox'][2] for v in geom),max(v['bbox'][3] for v in geom)],'headline_roi':HEADLINE_ROI,'technical_roi':TECHNICAL_ROI,'highlight':{'background':BLUE,'corner_radius':20,'padding':[18,8],'bounds':[g[0]-18,g[1]-8,g[2]+18,g[3]+8]},'highlighted_phrase':'Starting Spring','safe_area':[90,250,990,1520],'source_frame0_pixel_identical_to_cover':True,'opening_caption':HOOK,'caption_region':CAPTION_REGION,'stable_headline_seconds':[0,1],'technical_transition_seconds':[1,2]}
    sub={'font_family':'Inter','font_weight':700,'font_size':52,'font_axes':{'opsz':32,'wght':700},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'background':{'color':'#000000','opacity':.82,'alpha':209,'corner_radius':12},'padding':[26,14],'max_width':840,'center':[540,1380],'max_lines':2,'caption_region':CAPTION_REGION,'measurement':'Pillow ImageDraw.textbbox; actual glyph bounds; RGBA alpha_composite','line_gap':10}
    (ROOT/'thumbnail-style.json').write_text(json.dumps(thumb,indent=2)+'\n');(ROOT/'subtitle-style.json').write_text(json.dumps(sub,indent=2)+'\n')

def write_storyboard(data):
    actions=[
        ('Cover + audible hook','Full white/blue headline from frame0; actual constructor/test code and passing isolated-test result. Cyan fake-reference marker moves immediately; same panel transitions1–2s.'),
        ('Service dependency','Reveal OrderService constructor requiring PaymentGateway, then RecordingGateway implementing that interface. No container discovery is claimed.'),
        ('Direct construction','Pass the explicit fake reference into new OrderService(fake), show the stored identity, then the verified absence of ApplicationContext.'),
        ('Business execution','Call placeOrder(1250,2), multiply1250×2→2500cents, then charge the recording fake once and return fake-paid:2500. These are explanatory edit cues, not runtime speed measurements.'),
        ('Assertions + scope','Reveal actual receipt, amount and call-count assertions. Keep the boundary visible: logic/delegation verified; container wiring/proxies are not covered by these isolated tests.'),
        ('Real proof + recap','Show2actual isolated JUnit tests passed, including quantity0 rejected before payment. Progressively recap JUnit fake→constructor→placeOrder→assert result/interactions. A separate managed-context test exists in the project but is not conflated with this proof.'),
        ('Thanks','Separate brief Thanks for watching card follows the completed recap reading hold.')
    ]
    rows=['# Timed storyboard — Injection unit tests','','All timings follow the final local narration/observed word windows. No public internal curriculum numbering is rendered. Native1080×1920/60FPS, criticalsafearea90..990/250..1520.','','| Time(s) | Scene idea | Meaningful animation and technical boundary |','| --- | --- | --- |']
    for sc,(title,action) in zip(data['scenes'],actions):rows.append(f"| {sc['start']:.6f}–{sc['end']:.6f} | {title} | {action} |")
    rows+=['',f"Completed recap reading hold: **{data['recap_hold_start']:.6f}–{data['recap_hold_end']:.6f}s**, exactly2seconds before Thanks.",'','## Actual Java facts illustrated','','- Isolated runtime contains only core/test/JUnit classes; Spring JARs are absent and ApplicationContext class absence is asserted.','- new OrderService(fake).placeOrder(1250,2) returns order:fake-paid:2500.','- Exactly1fake gateway call, charged amount2500cents, and the supplied reference identity are asserted.','- Quantity0 raises IllegalArgumentException before any gateway call.','- Two isolated tests verify calculation/delegation; the third separate context test verifies managed construction. No payment or benchmark is performed.','','## Actual visual cues','', '```json',json.dumps(data['scene_cues_absolute'],indent=2),'```','','Opening uses the full cover composition with a separate exact-hook caption; Inter900104/100/104white/blue headline and Inter70052px rounded black82%captions. Caption band is reserved aroundY1380. No stock images, decorative footer slogan, karaoke words or automatic publication. Actual auditory acceptance remains unverified and is not supplied by this storyboard.']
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
    opening.save(ROOT/'qa/source-opening-contact.png')
    return result

def main():
    global RECORD
    data=json.loads((ROOT/'source/timing.json').read_text());result=preflight(data)
    print(json.dumps(result,indent=2),flush=True)
    if '--render-silent' not in __import__('sys').argv:return
    RECORD=False;TEXT_BOUNDS.clear();SHAPE_BOUNDS.clear();CAPTION_LAYOUTS.clear();count=math.ceil(data['duration']*FPS)
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','pipe:0','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','fast','-crf','19','-threads','2','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1','-t',str(count/FPS),'-movflags','+faststart',str(ROOT/'video-silent.mp4')]
    (ROOT/'source/evidence/animation-render.command.json').write_text(json.dumps(cmd,indent=2)+'\n')
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        for n in range(count):
            p.stdin.write(render_frame(n/FPS,data).tobytes())
            if n%300==0:print(n,count,flush=True)
        p.stdin.close();code=p.wait();assert code==0,code
    except BaseException:
        p.kill();raise
    probe=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(ROOT/'video-silent.mp4')],capture_output=True,text=True)
    assert probe.returncode==0 and not probe.stderr
    (ROOT/'source/evidence/animation-render.result.json').write_text(json.dumps({'frames':count,'fps':FPS,'duration':count/FPS,'exit_code':code,'dimensions':[W,H],'output':'video-silent.mp4','ffprobe':json.loads(probe.stdout)},indent=2)+'\n')
if __name__=='__main__':main()
