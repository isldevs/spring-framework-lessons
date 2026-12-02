#!/usr/bin/env python3
"""Original iSLDevs Pillow animation: multiple Spring implementations.

Rendering follows observed narration timestamps. Candidate filtering is a controlled
single-valued injection illustration, not a universal ordered framework algorithm.
No payment, Java output, or auditory review is invented by this renderer.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import argparse, hashlib, json, math, subprocess
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
ASSETS=Path(__file__).resolve().parent/'assets'
W,H,FPS=1080,1920,60
NAVY='#090F20';WHITE='#FFFFFF';BLUE='#0866FF';CYAN='#5CDDFA';PURPLE='#B397FF';GREEN='#94E568';RED='#FF7D91';MUTED='#ADBCD2';CARD='#112137';EDGE='#2B3F5D'
HOOK='Two matching beans. Which one wins?'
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
    if text==HOOK:rows=['Two matching beans.','Which one wins?']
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

def bean(im,which,x,y,w=400,h=170,primary=False,eligible=True,selected=False,tag=True):
    color=GREEN if selected else PURPLE if eligible else MUTED
    box(im,(x,y,x+w,y+h),fill='#16352E' if selected else CARD,outline=color,width=3)
    txt(im,('Card' if which=='card' else 'Bank')+'PaymentGateway',x+w/2,y+18,36,color,True,center=True)
    txt(im,which+'Gateway',x+w/2,y+73,32,WHITE,mono=True,center=True)
    if tag:txt(im,'@Primary' if primary else '@Qualifier("'+which+'")',x+w/2,y+120,30,GREEN if primary else MUTED,mono=True,center=True)
    if not eligible:
        line(im,[(x+15,y+20),(x+w-15,y+h-20)],RED,4)

def headline_geometry():
    d=ImageDraw.Draw(BG);out=[]
    for i,(s,size) in enumerate([('Two Beans.',104),('One Dependency.',100),('Which Wins?',104)]):
        x=128 if i==2 else 110;y=475+i*150
        out.append({'text':s,'size':size,'origin':[x,y],'bbox':list(d.textbbox((x,y),s,font=font(size,weight=900)))})
    return out

def cover_headline(im):
    for item in headline_geometry():
        x,y=item['origin'];b=item['bbox']
        if item['text']=='Which Wins?':box(im,(b[0]-18,b[1]-8,b[2]+18,b[3]+8),BLUE,None,20)
        txt(im,item['text'],x,y,item['size'],WHITE,weight=900)

def overview(im,y=945,t=0,full=True):
    # Concrete constructor requirement and two compatible bean registrations.
    box(im,(110,y,970,y+88),outline=CYAN,r=16)
    txt(im,'PaymentGateway dependency',540,y+20,43,CYAN,mono=True,center=True)
    bean(im,'card',120,y+150,400,170,tag=False)
    bean(im,'bank',560,y+150,400,170,tag=False)
    arrow(im,(320,y+140),(440,y+101),1,CYAN,4)
    arrow(im,(760,y+140),(640,y+101),1,CYAN,4)
    q=(t/.85)%1
    for a,b in [((320,y+140),(440,y+101)),((760,y+140),(640,y+101))]:
        cx=a[0]+(b[0]-a[0])*q;cy=a[1]+(b[1]-a[1])*q
        ImageDraw.Draw(im).ellipse((cx-5,cy-5,cx+5,cy+5),fill=WHITE)

def cover_base(t=0):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True);cover_headline(im);overview(im,945,t);return im

def cover():
    im=cover_base();caption(im,HOOK);return im

def anchors(data):
    return {**{k+'_'+n:float(v) for k,d in data['scene_cues_absolute'].items() for n,v in d.items()},'recap_complete':float(data['recap_cues_absolute']['complete'])}

def opening_visual(t,data):
    if t<=1:return cover_base(t)
    p=ease(t-1);im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True)
    old=Image.new('RGBA',(W,H),(0,0,0,0));cover_headline(old);old.putalpha(old.getchannel('A').point(lambda a:round(a*(1-ease((t-1)/.45)))))
    im=Image.alpha_composite(im.convert('RGBA'),old).convert('RGB')
    if t>=1.5:
        layer=Image.new('RGBA',(W,H),(0,0,0,0));lines(layer,['Two beans share','one interface.'],110,420,66,WHITE,True,gap=1.08)
        layer.putalpha(layer.getchannel('A').point(lambda a:round(a*ease((t-1.5)/.5))))
        im=Image.alpha_composite(im.convert('RGBA'),layer).convert('RGB')
    overview(im,945-300*p,t);return im

def implementations_scene(t,data):
    a=anchors(data);im=base(['Two beans share','one interface.']);overview(im,645,t)
    if t>=a['implementations_interface']:
        txt(im,'Both implement PaymentGateway',110,1025,43,PURPLE,True)
    if t>=a['implementations_single']:
        box(im,(110,1102,970,1255),outline=CYAN)
        txt(im,'OrderService(PaymentGateway',140,1125,38,WHITE,mono=True)
        txt(im,'  dependency)',140,1180,38,CYAN,mono=True)
    if t>=a['implementations_name_control']:
        # Parameter and bean IDs visibly differ; no accidental name tie-breaker.
        box(im,(136,1173,463,1235),fill='#182B43',outline=CYAN,r=12,width=2)
        txt(im,'  dependency)',140,1180,38,CYAN,mono=True)
    return im

def ambiguity_scene(t,data):
    a=anchors(data);im=base(['One constructor.','Two eligible beans.'])
    txt(im,'FRESH CONTEXT: NO PREFERENCE',110,580,31,MUTED,True)
    bean(im,'card',120,650,400,170,tag=False);bean(im,'bank',560,650,400,170,tag=False)
    arrow(im,(320,835),(455,935),reveal(t,data['scenes'][2]['start']+.15,.4),CYAN)
    arrow(im,(760,835),(625,935),reveal(t,data['scenes'][2]['start']+.35,.4),CYAN)
    node(im,'OrderService',(260,950,820,1080),RED if t>=a['ambiguity_ambiguous'] else CYAN,'needs one PaymentGateway',42)
    if t>=a['ambiguity_ambiguous']:
        cross(im,540,900);txt(im,'2 candidates; no unique choice',540,1120,42,RED,True,center=True)
    if t>=a['ambiguity_fail']:
        box(im,(110,1190,970,1275),fill='#351A29',outline=RED,r=14)
        txt(im,'NoUniqueBeanDefinitionException',540,1212,34,RED,mono=True,center=True)
    return im

def resolution(im,t,data,qualified=False):
    a=anchors(data);start=data['scenes'][4 if qualified else 3]['start'];imtitle=['Qualifier narrows','eligible candidates.'] if qualified else ['Primary expresses','a preference.']
    if qualified:
        txt(im,'FRESH CONTEXT: BANK CONSTRAINT',110,580,31,MUTED,True)
        box(im,(110,630,970,790),outline=CYAN)
        code_run(im,[('@Qualifier',PURPLE),('("bank")',GREEN)],140,651,40)
        txt(im,'PaymentGateway dependency',140,717,40,CYAN,mono=True)
        narrowed=t>=a['qualifier_narrow']
        bean(im,'card',120,860,400,170,primary=True,eligible=not narrowed,selected=False)
        bean(im,'bank',560,860,400,170,selected=t>=a['qualifier_narrow']+.25)
        if narrowed:
            txt(im,'excluded',320,1042,35,RED,True,center=True)
            txt(im,'eligible' if t<a['qualifier_narrow']+.25 else 'eligible → selected',760,1042,35,GREEN,True,center=True)
        arrow(im,(760,846),(650,808),reveal(t,a['qualifier_narrow'],.35),GREEN)
        if t>=a['qualifier_constraint']:
            node(im,'BankPaymentGateway injected',(125,1145,955,1265),GREEN,'card stays registered and primary',42)
    else:
        txt(im,'FRESH CONTEXT: UNQUALIFIED REQUEST',110,580,31,MUTED,True)
        bean(im,'card',120,650,400,180,primary=t>=a['primary_label'],selected=t>=a['primary_card'])
        bean(im,'bank',560,650,400,180)
        txt(im,'Both eligible',755,887,40,PURPLE,True,center=True)
        arrow(im,(320,844),(460,965),reveal(t,a['primary_prefer'],.45),GREEN)
        if t>=a['primary_card']:
            node(im,'OrderService',(180,985,900,1130),GREEN,'receives CardPaymentGateway',44)
        if t>=a['primary_single']:
            txt(im,'One dependency, one preferred bean.',540,1195,40,GREEN,True,center=True)
    return im

def primary_scene(t,data):return resolution(base(['Primary expresses','a preference.']),t,data,False)
def qualifier_scene(t,data):return resolution(base(['Qualifier narrows','eligible candidates.']),t,data,True)

def recap(im,stage):
    # Concrete local eligibility -> primary preference -> constructor injection.
    node(im,'PaymentGateway dependency',(130,625,950,745),CYAN,'a single constructor parameter',43)
    if stage>=1:
        arrow(im,(540,759),(540,800),1,CYAN)
        node(im,'Apply qualifier constraints',(130,815,950,935),PURPLE,'bank qualifier excludes the card candidate',41)
    if stage>=2:
        arrow(im,(540,950),(540,990),1,CYAN)
        node(im,'Select among eligible beans',(130,1005,950,1125),GREEN,'primary cannot bypass the qualifier',41)
    if stage>=3:
        arrow(im,(540,1138),(540,1170),1,GREEN)
        txt(im,'Bank reference → constructor',540,1198,43,GREEN,True,center=True)

def proof_scene(t,data):
    a=anchors(data);im=base(['Three context tests.','Selection verified.'])
    if t<a['proof_filter']:
        box(im,(110,630,970,1215),outline=GREEN)
        txt(im,'ACTUAL JUNIT RESULTS',140,655,35,GREEN,True)
        if t>=a['proof_verify']:
            txt(im,'Ambiguous → expected failure',145,755,43,WHITE,True)
        if t>=a['proof_failure']:
            txt(im,'Primary → CardPaymentGateway',145,872,41,GREEN,True)
        if t>=a['proof_selections']:
            txt(im,'Qualifier → BankPaymentGateway',145,989,39,GREEN,True)
            txt(im,'3 passed · 0 failed',540,1118,49,GREEN,True,center=True)
    else:
        stage=0 if t<a['proof_filter']+.30 else 1 if t<a['proof_preference'] else 2 if t<a['recap_complete'] else 3
        recap(im,stage)
    return im

def thanks_scene(u):
    im=BG.copy();txt(im,'iSLDevs',110,280,31,WHITE,True);lines(im,['Thanks for','watching.'],540,765,88,WHITE,True,center=True)
    line(im,[(315,1010),(315+450*min(1,u*4),1010)],CYAN,5);return im

def render_frame(t,data,with_caption=True):
    idx=next((i for i,s in enumerate(data['scenes']) if s['start']<=t<s['end']),6);sc=data['scenes'][idx];u=(t-sc['start'])/(sc['end']-sc['start'])
    im=opening_visual(t,data) if t<2 else [implementations_scene,implementations_scene,ambiguity_scene,primary_scene,qualifier_scene,proof_scene][idx](t,data) if idx<6 else thanks_scene(u)
    if with_caption:
        c=next((c for c in data['captions'] if c['start']<=t<c['end']),None)
        if c:caption(im,c['text'])
    return im

def write_styles(data):
    geom=headline_geometry();g=geom[2]['bbox'];sha=hashlib.sha256((ASSETS/'Inter-Variable.ttf').read_bytes()).hexdigest()
    thumb={'font_family':'Inter','font_weight':900,'font_sizes':[104,100,104],'font_axes':{'opsz':32,'wght':900},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'headline_lines':[g['text'] for g in geom],'headline_line_bounds':geom,'headline_bounds':[min(g['bbox'][0] for g in geom),min(g['bbox'][1] for g in geom),max(g['bbox'][2] for g in geom),max(g['bbox'][3] for g in geom)],'headline_roi':HEADLINE_ROI,'technical_roi':TECHNICAL_ROI,'highlight':{'background':BLUE,'corner_radius':20,'padding':[18,8],'bounds':[g[0]-18,g[1]-8,g[2]+18,g[3]+8]},'highlighted_phrase':'Which Wins?','safe_area':[90,250,990,1520],'source_frame0_pixel_identical_to_cover':True,'opening_caption':HOOK,'caption_region':CAPTION_REGION,'stable_headline_seconds':[0,1],'technical_transition_seconds':[1,2]}
    sub={'font_family':'Inter','font_weight':700,'font_size':52,'font_axes':{'opsz':32,'wght':700},'font_file':'source/animation/assets/Inter-Variable.ttf','font_sha256':sha,'text_color':WHITE,'background':{'color':'#000000','opacity':.82,'alpha':209,'corner_radius':12},'padding':[26,14],'max_width':840,'center':[540,1380],'max_lines':2,'caption_region':CAPTION_REGION,'measurement':'Pillow ImageDraw.textbbox; actual glyph bounds; RGBA alpha_composite','line_gap':10}
    (ROOT/'thumbnail-style.json').write_text(json.dumps(thumb,indent=2)+'\n');(ROOT/'subtitle-style.json').write_text(json.dumps(sub,indent=2)+'\n')

def preflight(data):
    ROOT.joinpath('qa').mkdir(exist_ok=True);ROOT.joinpath('source/evidence').mkdir(exist_ok=True)
    cover().save(ROOT/'cover.png');write_styles(data);TEXT_BOUNDS.clear();SHAPE_BOUNDS.clear();CAPTION_LAYOUTS.clear()
    samples=list(np.linspace(0,data['duration']-1/60,250))+[0,.5,1,1.25,1.5,1.75,2]+[t+v for t in anchors(data).values() for v in [-.001,.001,.3] if 0<=t+v<data['duration']]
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
    (ROOT/'source/evidence/animation-render.result.json').write_text(json.dumps({'frames':count,'fps':FPS,'duration':count/FPS,'exit_code':code,'dimensions':[W,H],'output':'video-silent.mp4'},indent=2)+'\n')
if __name__=='__main__':main()
