import sys, math, json, os
E='/home/claude/qashu24-media/animationsfile/pipeline3d/examples/'
sys.path[:0]=['/home/claude/today','/home/claude/work','/home/claude/work/celkit',E+'tanga_2026-12-12_parallax',E+'mons_2026-12-11_parallax',E+'taxis_2026-12-13_parallax']
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scenes_s import *
import scenes_m as M, scenes_x as X, scenes_t as T
from cast_s import *
from engine import render, svg_layer, ease, lerp_cam
import engine
import realism as RL
REAL=True
W,H=1440,2560; FPS=30
LN=json.load(open('/home/claude/today/lines.json')); ENV=json.load(open('/home/claude/today/env.json'))
TOTAL=int(np.ceil((LN[-1][1]+0.8)*FPS))
def C(x,y,z,zoom=1.0,roll=0.0): return dict(x=x,y=y,z=z,zoom=zoom,roll=roll)
def mv(a,b,t,k="io"): return lerp_cam(a,b,ease(t,k))
def blink(f,off=0): return ((f+off)%97)<3
def st(expr="smug",m="closed",aF="down",aB="down",f=0,off=0,**kw):
    e="closed" if blink(f,off) and expr not in ("shock","closed") else expr
    d=dict(expr=e,mouth=m,armF=aF,armB=aB); d.update(kw); return d
def ch(c,s_,x,y,z,s=1.0): return dict(char=c,st=s_,x=x,y=y,z=z,s=s)
def talk(who,f,rest="closed"):
    e=ENV.get(who); v=e[f] if e and f<len(e) else 0
    if v<0.12: return rest
    ph=(f//3)%3
    return ["wide","talk","o"][ph] if v>0.6 else ["talk","closed","talk"][ph]
def breathe(f,a=6,p=48): return a*math.sin(f/p*2*math.pi)
def walk(f,k=0,sp=2.4): return round(math.sin(f/sp+k),1)
def shake(f,a=10): return (a*math.sin(f*2.1),a*math.cos(f*2.7))
def ramp(t): return ease(t,"in") if t<0.5 else 0.125+(t-0.5)*1.75
# ---------------- sets
import plates as PL
SAL=PL.salonika()
FRONT=PL.landscape("day","fr")
DAWNF=PL.landscape("dawn","fd",tents=False)
DUSKF=PL.landscape("dusk","fe",tents=False)
PARIS=PL.interior("fr")
HQ=PL.interior("ger")
BURST=[sunburst("bu1",2600)]
BURST2=[sunburst("bu2",2600,"#e86a4a","#b83a2a")]
BMAP=bmap()
def news(z):
    o=sshape([(-700,-1000),(700,-1000),(700,0),(-700,0)],"#f2ead2",8)+text(0,-880,"LE PETIT JOURNAL",100,INK,font="Luckiest Guy")+stroke([(-640,-840),(640,-840)],8,INK)
    o+=text(0,-690,"GARDENERS!",190,"#8a1e1e",font="Luckiest Guy")+text(0,-590,"THE ARMY THAT DIGS",62,INK,font="Luckiest Guy")
    for k in range(9): o+=stroke([(-600,-500+k*48),(600,-500+k*48)],6,"#6a6458",opacity=0.6)
    return L("news_gard",o,(-760,-1060,1520,1120),z)
def tele(z):
    o=sshape([(-700,-900),(700,-900),(700,0),(-700,0)],"#f2ead2",8)+text(0,-760,"TELEGRAM",120,INK,font="Luckiest Guy")+stroke([(-640,-700),(640,-700)],8,INK)
    o+=text(0,-520,"BULGARIA",150,"#8a1e1e",font="Luckiest Guy")+text(0,-370,"SURRENDERS",120,"#8a1e1e",font="Luckiest Guy")+text(0,-200,"29 SEPT 1918",70,INK,font="Luckiest Guy")
    return L("tele_bulg",o,(-760,-960,1520,1000),z)
def big_num(z):
    o=text(-700,-200,"1",700,"#fbf1d0",font="Luckiest Guy")+text(0,-300,"vs",200,"#1a0d08",font="Luckiest Guy")+text(750,-200,"20+",620,"#f6c43a",font="Luckiest Guy")
    o+=text(-700,150,"WOUNDED",170,"#fbf1d0",font="Luckiest Guy")+text(750,150,"SICK",190,"#f6c43a",font="Luckiest Guy")
    return dict(L("bignum",o,(-1500,-900,3000,1200),z),fg=True)
# ---------------- shots: (f,t) -> (layers, cam, fx)
def s_hook_dig(f,t):   # low tracking speed-ramp along gardeners digging between cabbage rows
    x=-1500+ramp(t)*2400
    lay=FRONT+[cabbages(820,"cab_fg",-3000,14,1)]+[ch([GARD,GARD2][k%2],st("smug","closed","bent","bent",f,off=k*7,bob=8*math.sin(f/5+k)),-2200+k*900,0,1250+(k%2)*200) for k in range(6)]
    return lay, C(x,-480,250), None
def s_hook_clem(f,t):  # snap push on Clemenceau's smirk, Paris
    lay=PARIS+[ch(CLEM,st("smug","smirk","point","down",f,gaze=(-1,0),flip=True),100,0,1150)]
    return lay, mv(C(50,-850,250),C(100,-960,640),min(1,t*2.5),"out"), None
def s_hook_lud(f,t):   # flash-forward: Ludendorff shocked, dutch snap push
    lay=HQ+[ch(LUD,st("shock","o","hold","down",f),0,0,1150)]
    return lay, mv(C(0,-850,250,1,-0.12),C(0,-960,640,1,-0.06),min(1,t*2.5),"out"), None
def s_crane(f,t):      # crane-down over Salonika bay
    lay=SAL+[ch(TOMMY,st("smug","closed","hold","down",f,walk=walk(f,0)),-600+t*200,0,1500), ch(POILU,st("smug","closed","hold","down",f,walk=walk(f,1),off=5),300+t*200,0,1700)]
    return lay, mv(C(0,-3400,-1500),C(-100,-800,0),t,"out"), None
def s_march(f,t):      # slow lateral dolly along the landing army
    lay=SAL+[ch([TOMMY,POILU,TOMMY2,POILU2][k%4],st("smug","closed","hold","down",f,off=k*9,walk=walk(f,k,1.8)),-2400+k*650+t*300,0,1350+(k%2)*180) for k in range(8)]
    return lay, mv(C(-1200,-800,150),C(900,-800,200),t,"lin"), None
def s_dig(f,t):        # low angle: shovel swings into the lens
    lay=FRONT+[ch(GARD,st("anger","closed","bent","bent",f,bob=30*math.sin(f/3)),0,0,900), cabbages(700,"cab_low",-1200,6,1)]
    return lay, mv(C(-50,-650,-100),C(0,-750,100),min(1,t*2.2),"out"), None
def s_trench(f,t):     # slow pan along trenches/tents
    lay=FRONT+[ch(TOMMY2,st("smug","closed","bent","bent",f,bob=10*math.sin(f/4)),-1200+k*1300,0,1500) for k in range(3)]+[sign(1300,900,-200,"ROAD")]
    return lay, mv(C(-1500,-900,-300),C(800,-1000,-300),t,"io"), None
def s_garden(f,t):     # tilt up from the cabbages to the proud gardener holding a cabbage
    lay=FRONT+[stakes(1900), ch(GARD,st("smug","smirk","fist","down",f,bob=breathe(f,3,12)),0,0,1150)]
    return lay, mv(C(0,-150,300),C(0,-900,560),t,"io"), None
def s_clem_talk(f,t):  # Clemenceau talks, snap push
    lay=PARIS+[ch(CLEM,st("anger",talk("C",f,"smirk"),"point" if t>0.3 else "hold","down",f,gaze=(-1,0),flip=True),100,0,1150)]
    return lay, mv(C(-150,-880,250),C(60,-960,560),min(1,t*2.4),"out"), None
def s_clem_news(f,t):  # newspaper slides into the lens over his smirk
    n=news(650); n["dx"]=534+900*(1-ease(min(1,t*1.6),"out")); n["dy"]=-90; n["s"]=0.15; n["fg"]=True
    lay=PARIS+[ch(CLEM,st("smug","smirk","hold","down",f,gaze=(1,-0.2)),-150,0,1150), n]
    return lay, mv(C(-120,-950,420),C(-100,-950,500),t,"lin"), None
def s_bulg(f,t):       # slow pan along the bored Bulgarian line on the hills
    lay=FRONT+[ch([BULG,BULG2][k%2],st("smug","closed","hold","down",f,off=k*11,flip=True),-1800+k*800,0,1400+(k%2)*200) for k in range(5)]
    return lay, mv(C(-1400,-900,200),C(900,-900,250),t,"io"), None
def s_mosq(f,t):       # the mosquito slides into the lens over a sunburst (whip)
    return BURST+[mosq_layer(1000,-1400+1400*ease(min(1,t*1.8),"out"),-700,(f//2)%2,1.4)], C(0,-650,0), ("whip",t) if t<0.15 else None
def s_hosp(f,t):       # slow dolly along a queue of sick, shivering Tommies at the hospital tent
    lay=FRONT[:3]+[hospital(1900,600), sign(1800,-700,-300,"HOSPITAL")]+FRONT[3:]+[ch([TOMMY,TOMMY2][k%2],st("worry","frown","chest","chest",f,off=k*13,bob=4*math.sin(f*2.3+k)),-2000+k*620,0,1350+(k%2)*150) for k in range(6)]+[mosq_layer(1000,-1300+t*2200,-1300+120*math.sin(f/4),(f//2)%2,0.35)]
    return lay, mv(C(-1500,-850,150),C(700,-850,250),t,"lin"), None
def s_count(f,t):      # 1 vs 20+ stamp over the red sunburst
    b=big_num(900); s=min(1,t*5); b["s"]=0.6+0.4*s if False else 1
    return BURST2+[b], C(0,-450,-1300,0.85+0.15*ease(min(1,t*3),"out")), None
def s_cabbage(f,t):    # OTS from the officer onto the gardener: "Sir! The cabbages..."
    lay=FRONT+[stakes(1900), ch(GARD,st("smug",talk("T",f,"smirk"),"fist","down",f,gaze=(-1,0),flip=True),250,0,1250), ch(OFFICER,st("worry","closed","down","down",f),-480,0,750)]
    return lay, mv(C(-200,-950,200),C(-80,-980,420),t,"lin"), None
def s_remember(f,t):   # dawn 1918, the gardener at the parapet, remembering; creeping push
    lay=DAWNF+[ch(GARD2,st("worry","closed","hold","down",f,gaze=(1,-0.3)),0,0,1150), M.sandbags(800,"sbd")]
    return lay, mv(C(30,-930,450),C(30,-950,640),min(1,t*1.2),"in"), None
def s_divein(f,t):
    lay=DAWNF+[ch(GARD2,st("worry","closed","hold","down",f,gaze=(1,-0.3)),0,0,1150), M.sandbags(800,"sbd")]
    return lay, C(30,-950,640), ("divein",t)
def s_memory(f,t):     # inside the memory: Clemenceau and French officers laughing, pan person to person
    lay=PARIS+[ch(CLEM,st("smug","wide" if (f//5)%2 else "talk","chest","down",f,bob=4*math.sin(f*0.9)),-350,0,1250), ch(POILU3 if False else POILU,st("smug","wide" if (f//6)%2 else "talk","chest","down",f,flip=True,bob=3*math.sin(f*1.1)),420,0,1300)]
    return lay, mv(C(-350,-950,420),C(420,-950,440),t,"io"), ("irisopen",min(1,t*3))
def s_diveout(f,t):
    lay=DAWNF+[ch(GARD2,st("anger","closed","hold","down",f,gaze=(1,-0.3)),0,0,1150), M.sandbags(800,"sbd")]
    return lay, C(30,-950,640), ("diveout",t)
def s_map(f,t):        # top-down map: three arrows break north into Bulgaria
    return BMAP, mv(C(0,200,600),C(0,-300,1000),t,"io"), ("arrows",min(1,t*1.3))
def s_charge(f,t):     # low tracking speed-ramp: the gardeners charge at dawn (rifles and shovels)
    x=-1200+ramp(t)*2400
    lay=DAWNF+[ch([TOMMY,GARD,POILU,TOMMY2][k%4],st("anger","wide" if (f//4+k)%2 else "o","hold","raise" if k%2 else "down",f,off=k*5,walk=walk(f,k,1.0)),x-900+k*650+600*t,0,1250+(k%2)*250) for k in range(5)]
    return lay, C(x,-500,200), None
def s_boom(f,t):       # explosions on the Bulgarian hills, shake
    lay=FRONT+[ch(BULG,st("shock","o","raise","raise",f,flip=True),300,0,2200), ch(BULG2,st("shock","o","raise","raise",f,flip=True,off=3),-500,0,2400)]
    fl=None
    for t0 in (0.05,0.45):
        if t0<t<t0+0.25: fl=(500+t0*800,1300,1-(t-t0)*4)
    sx,sy=shake(f,16) if fl else (0,0)
    return lay, mv(C(sx-100,-900+sy,0),C(sx,-900+sy,300),t,"lin"), ("flash",fl) if fl else None
def s_surrender(f,t):  # snap push: a Bulgarian officer waves a white flag
    lay=FRONT+[ch(BULG2,st("worry","frown","up2","up2",f,flip=True),100,0,1150), ch(BULG,st("shock","closed","raise","raise",f,off=6),-600,0,1450)]
    return lay, mv(C(50,-850,200),C(100,-960,560),min(1,t*2.5),"out"), ("wflag",None)
def s_lud_read(f,t):   # German HQ: the telegram slides into the lens, past it Ludendorff reads
    n=tele(650); n["dx"]=-534-900*(1-ease(min(1,t*1.8),"out")); n["dy"]=-60; n["s"]=0.15; n["fg"]=True
    lay=HQ+[ch(LUD,st("worry","closed","hold","down",f,gaze=(1,0.2)),150,0,1150), n]
    return lay, mv(C(120,-930,380),C(120,-950,480),t,"lin"), None
def s_lud_rage(f,t):   # dutch shake snap push: NEIN!
    lay=HQ+[ch(LUD,st("anger",talk("L",f,"frown"),"fist","fist",f,bob=6*math.sin(f*1.7)),0,0,1150)]
    sx,sy=shake(f,9)
    return lay, mv(C(sx,-850+sy,250,1,0.1),C(sx,-960+sy,620,1,0.15),min(1,t*2.5),"out"), None
def s_kaiser(f,t):     # pan from Ludendorff to the Kaiser
    lay=HQ+[ch(LUD,st("worry","talk" if (f//5)%2 and t<0.6 else "closed","chest","down",f,gaze=(1,0)),-450,0,1250), ch(KAISER,st("shock","o" if t>0.55 else "closed","down","down",f,flip=True,off=7),450,0,1300)]
    return lay, mv(C(-450,-950,450),C(450,-980,480),min(1,t*1.3),"io"), None
def s_end(f,t):        # slow zoom-out: the gardener pats the mound, smug, garden at sunset
    lay=DUSKF+[stakes(2000), mound(1150,450), ch(GARD,st("smug","smirk","hold","down",f,gaze=(-1,0),flip=True),-400,0,1150), cabbages(800,"cab_e",-2400,12,1)]
    return lay, mv(C(-200,-950,560),C(0,-800,-200),t,"io"), None
def a(i): return int(round(LN[i][0]*FPS))
PLAN={0:[s_hook_dig,s_hook_clem],1:[s_hook_lud],2:[s_crane],3:[s_march,s_dig],4:[s_trench,s_garden],5:[s_clem_talk],6:[s_clem_news],
 7:[s_bulg,s_mosq],8:[s_hosp,s_count],9:[s_cabbage],10:[s_remember,s_divein,s_memory,s_diveout],11:[s_map,s_charge],12:[s_boom,s_surrender],
 13:[s_lud_read],14:[s_lud_rage],15:[s_kaiser],16:[s_end]}
WEIGHT={10:[0.22,0.13,0.4,0.25],8:[0.62,0.38],12:[0.45,0.55]}
SHOTS=[]
for i,fns in PLAN.items():
    s0=0 if i==0 else a(i); s1=a(i+1) if i+1<len(LN) else TOTAL
    w=WEIGHT.get(i,[1/len(fns)]*len(fns)); acc=s0
    for k,fn in enumerate(fns):
        e=s1 if k==len(fns)-1 else acc+int(round((s1-s0)*w[k])); SHOTS.append((acc,e,fn)); acc=e
EYE=[698,1376]
F1=ImageFont.truetype('/root/.fonts/Luckiest.ttf',120)
def outline(fg,px=9):
    al=fg.getchannel('A'); d=al.filter(ImageFilter.MaxFilter(2*px+1)).filter(ImageFilter.GaussianBlur(1.2))
    o=Image.new('RGBA',fg.size,(250,248,240,0)); o.putalpha(d); o.alpha_composite(fg); return o
def zoom_to(img,ex,ey,z):
    w,h=W/z,H/z; x0=min(max(0,ex-w*(ex/W)),W-w); y0=min(max(0,ey-h*(ey/H)),H-h)
    return img.transform((W,H),Image.EXTENT,(x0,y0,x0+w,y0+h),Image.BILINEAR)
def iris(img,r,col=(20,10,6),c=None):
    m=Image.new("L",(W,H),0); d=ImageDraw.Draw(m); cx,cy=c if c else (W/2,H/2)
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255); m=m.filter(ImageFilter.GaussianBlur(6))
    out=Image.new("RGB",(W,H),col); out.paste(img.convert("RGB"),(0,0),m)
    if r>10: ImageDraw.Draw(out).ellipse((cx-r,cy-r,cx+r,cy+r),outline=(74,48,32),width=int(max(6,r*0.12)))
    return out
def proj(cam,x,y,z):
    k=engine.F/(z-cam["z"])*cam.get("zoom",1); return ((x-cam["x"])*k+W/2,(y-cam["y"])*k+H/2)
BGC=dict(s_map="#6a3a1e",s_mosq="#e89a30",s_count="#b83a2a")
def frame(f):
    for i,(a_,b_,fn) in enumerate(SHOTS):
        if a_<=f<b_ or (i==len(SHOTS)-1 and f>=a_):
            t=(f-a_)/max(1,b_-a_-1); lay,cam,fx=fn(f,t); nm=fn.__name__
            back=[l for l in lay if not ("char" in l or l.get("fg"))]; front=[l for l in lay if ("char" in l or l.get("fg")) and not l.get("sil")]
            sil=[l for l in lay if l.get("sil")]
            GFX=nm in ("s_map","s_mosq","s_count")
            if GFX or not REAL:
                img=render(back,cam,bg=BGC.get(nm,"#2a2a3a"))
                if front: img.alpha_composite(outline(render(front,cam,bg=(0,0,0,0))))
            else:
                base=RL.group(back,cam,BGC.get(nm,"#2a2a3a"))
                if front:
                    fr=outline(render(front,cam,bg=(0,0,0,0))); base=base*(1-0.38*RL.shadow(fr))
                    img=Image.fromarray((np.clip(base,0,1)*255).astype(np.uint8)).convert("RGBA"); img.alpha_composite(fr)
                else: img=Image.fromarray((np.clip(base,0,1)*255).astype(np.uint8)).convert("RGBA")
            img=img.convert("RGB")
            if fx:
                k=fx[0]
                if k=="flash" and fx[1]:
                    x,y,am=fx[1]; fl=Image.new('L',img.size,0); ImageDraw.Draw(fl).ellipse([x-300,y-300,x+300,y+300],fill=int(255*max(0,min(1,am)))); fl=fl.filter(ImageFilter.GaussianBlur(120))
                    img=Image.composite(Image.new('RGB',img.size,(255,236,180)),img,fl)
                elif k=="whip":
                    A=np.asarray(img,np.float32); acc=sum(np.roll(A,j*70,axis=1) for j in range(-4,5))/9; am=1-fx[1]/0.2
                    img=Image.fromarray(np.clip(A*(1-am)+acc*am,0,255).astype(np.uint8))
                elif k=="divein":
                    ex,ey=EYE; z=1+30*ease(fx[1],"in"); img=zoom_to(img,ex,ey,z)
                    if fx[1]>0.6: img=iris(img,W*1.6*(1-(fx[1]-0.6)/0.4),c=(ex,ey))
                elif k=="diveout":
                    u=fx[1]; ex,ey=EYE
                    if u<0.7:
                        v=u/0.7; img=zoom_to(img,ex,ey,1+30*(1-ease(v,"out")))
                        if v<0.35: img=iris(img,W*1.6*(v/0.35),c=(ex,ey))
                elif k=="irisopen" and fx[1]<1:
                    img=iris(zoom_to(img,W/2,H/2,1+0.4*(1-fx[1])),W*1.25*ease(fx[1],"out"))
                elif k=="arrows":
                    d=ImageDraw.Draw(img)
                    for j,x0 in enumerate((-900,0,900)):
                        p0=proj(cam,x0,-150,3000); p1=proj(cam,x0*0.6,-150-1100*fx[1],3000)
                        if fx[1]>0.02:
                            d.line([p0,p1],fill=(30,16,10),width=60); d.line([p0,p1],fill=(200,40,30),width=40)
                            hx,hy=p1; d.polygon([(hx-70,hy+40),(hx+70,hy+40),(hx,hy-80)],fill=(200,40,30),outline=(30,16,10))
                elif k=="wflag":
                    pass
            if REAL: img=RL.grade(np.asarray(img).astype(np.float32)/255,f)
            return img
