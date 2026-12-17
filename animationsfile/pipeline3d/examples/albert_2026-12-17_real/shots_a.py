import sys, math, json, os
E='/home/claude/qashu24-media/animationsfile/pipeline3d/examples/'
sys.path[:0]=['/home/claude/today','/home/claude/work','/home/claude/work/celkit',E+'tanga_2026-12-12_parallax',E+'mons_2026-12-11_parallax',E+'taxis_2026-12-13_parallax']
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scenes_a import *
import scenes_m as M, scenes_x as X, scenes_t as T
from cast_a import *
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
# ---------------- sets (Albert, Somme)
A15=albert('grey','a15',ruin=0.35)
A18=albert('dusk','a18',ruin=1.0)
A15F=albert('grey','a15',ruin=0.35,near=False)
A18F=albert('dusk','a18',ruin=1.0,near=False)
SMK=[smoke_layer('smk1',2600,-1800,-2600,3.0),smoke_layer('smk2',2600,2200,-3200,3.5),smoke_layer('smk3',1900,600,-1200,2.0,op=0.5)]
BURST=[sunburst("bu1",2600)]
BURST2=[sunburst("bu2",2600,"#e86a4a","#b83a2a")]
MOON=moon_set()+tower_sil()
def ST(a=95,**k): return statue(a,**k)
def with_statue(base,a=95,chain=True,**k):
    return base[:2]+[ST(a,**k)]+([chain_layer()] if chain and a>60 else [])+base[2:]
def walkers(f,xs,z=1300,cs=None,t=0,sp=0):
    cs=cs or [TOMMY,TOMMY2,AUSSIE]
    return [ch(cs[k%len(cs)],st("smug","closed","hold","down",f,off=k*9,walk=walk(f,k,1.8),gaze=(0.3,-1)),x+sp*t,0,z+(k%2)*200) for k,x in enumerate(xs)]
# ---------------- shots: (f,t) -> (layers, cam, fx)
def s_hook_tilt(f,t):   # 1918 dusk: soldiers march under the leaning statue, crane UP the tower to her
    lay=with_statue(A18,95)+SMK[:2]+walkers(f,[-1300,-500,300,1100],1350,sp=500,t=t)
    return lay, mv(C(-200,-800,150),C(-350,-4700,1500),t,"io"), None
def s_hook_cu(f,t):     # slow creeping push on the sideways statue against the smoky sky
    return with_statue(A18F,95)+SMK[:2], mv(C(-380,-5250,1900),C(-420,-5300,2250),t,"lin"), None
def s_old_look(f,t):    # old Tommy looks up at her, remembering: creeping push
    lay=A18+SMK[2:]+[ch(OLD,st("worry","closed","down","down",f,gaze=(0.4,-1)),0,0,1150)]
    return lay, mv(C(30,-900,420),C(40,-950,640),min(1,t*1.15),"in"), None
def s_divein(f,t):
    lay=A18+SMK[2:]+[ch(OLD,st("worry","closed","down","down",f,gaze=(0.4,-1)),0,0,1150)]
    return lay, C(40,-950,640), ("divein",t)
def s_mem_crane(f,t):   # 1915: the iris opens on Albert, crane down from the upright golden statue to the street
    lay=with_statue(A15,0)+[ch(ENGINEER,st("smug","closed","down","down",f,walk=walk(f,0)),-500+300*t,0,1400),ch(TOMMY2,st("smug","closed","hold","down",f,walk=walk(f,1),off=4),400+300*t,0,1600)]
    return lay, mv(C(0,-5000,1300),C(0,-900,150),ease(t,"io")), ("irisopen",min(1,t*2.5))
def s_shell(f,t):       # a shell bursts on the dome; the statue jolts (shake)
    a=0 if t<0.25 else 8+10*math.sin(t*30)*(1-t)
    fl=(W*0.5,H*0.52,1-(t-0.2)*3) if 0.2<t<0.55 else None
    sx,sy=shake(f,14) if t>0.2 else (0,0)
    lay=with_statue(A15F,a,chain=False)+([smoke_layer('smk4',TZ-30,300,-5000,1.6,op=0.85)] if t>0.25 else [])
    return lay, C(sx-100,-5000+sy,1000), ("flash",fl) if fl else None
def s_tip(f,t):         # ...and she slowly tips over, sideways (slow push)
    a=12+83*ease(min(1,t*1.25),"io")
    return with_statue(A15F,a,chain=False)+[smoke_layer('smk4',TZ-30,300,-5000,1.6,op=0.6)], mv(C(-250,-5150,1500),C(-380,-5250,1900),t,"io"), None
def s_engineer(f,t):    # the French engineer hauls the chain; tilt from him up the chain to the statue
    lay=with_statue(A15,95)+[ch(ENGINEER,st("anger","closed","chest","raise",f,gaze=(0.3,-1),bob=breathe(f,5,10)),-250,0,1150)]
    return lay, mv(C(-250,-950,520),C(-380,-5200,1700),ease(t,"io")), None
def s_aussie(f,t):      # OTS over the Tommy's shoulder; snap push on the Aussie pointing up: "Oi!"
    lay=with_statue(A15,95)+[ch(AUSSIE,st("smug",talk("A",f,"smirk"),"upF","down",f,gaze=(0.3,-1),flip=True),280,0,1250),ch(TOMMY2,st("smug","closed","hold","down",f),-520,0,720)]
    return lay, mv(C(-150,-950,150),C(150,-980,520),min(1,t*2.6),"out"), None
def s_tommy(f,t):       # whip from the Aussie to the Tommy: "When she falls, mate..."
    lay=with_statue(A15,95)+[ch(AUSSIE,st("smug","closed","upF","down",f,flip=True),600,0,1250),ch(TOMMY2,st("smug",talk("T",f,"smirk"),"point","down",f,gaze=(1,-0.6)),-450,0,1200)]
    x=lerp(400,-420,ease(min(1,t*3.5),"io"))
    return lay, C(x,-970,560), ("whip",t) if t<0.15 else None
def s_germans(f,t):     # slow lateral dolly along the German line staring at her from the ruins
    lay=with_statue(A15,95)+[ch([GERM,GERM2][k%2],st("worry","closed","hold","down",f,off=k*11,gaze=(-0.2,-1),flip=True),-1600+k*800,0,1300+(k%2)*200) for k in range(5)]
    return lay, mv(C(-1300,-900,200),C(900,-950,260),t,"lin"), None
def s_stamp(f,t):       # KNOCK HER DOWN? YOU LOSE stamp over a red sunburst
    return BURST2+[stamp(900)], C(0,-450,-1300,0.85+0.15*ease(min(1,t*3),"out")), None
def s_moon(f,t):        # silhouette of the sideways statue against a giant moon (years pass)
    lay=MOON+[ST(95,sil=True)]
    return lay, mv(C(-100,-4300,-2500),C(-250,-4700,-1200),t,"io"), None
def s_diveout(f,t):
    lay=A18+SMK[2:]+[ch(OLD,st("anger","closed","down","down",f,gaze=(0.4,-1)),0,0,1150)]
    return lay, C(40,-950,640), ("diveout",t)
def s_charge(f,t):      # 1918: Germans storm the ruined town, low tracking speed-ramp
    x=-1200+ramp(t)*2400
    lay=with_statue(A18,95)+SMK+[ch([GERM,GERM2][k%2],st("anger","wide" if (f//4+k)%2 else "o","hold","down",f,off=k*5,walk=walk(f,k,1.0)),x-900+k*650+600*t,0,1250+(k%2)*250) for k in range(5)]
    return lay, C(x,-520,200), None
def s_gun(f,t):         # the British gunner officer points; the field gun fires past camera
    fl=(W*0.86,H*0.6,1-(t-0.55)*3) if 0.55<t<0.9 else None
    sx,sy=shake(f,8) if fl else (0,0)
    lay=A18F+SMK+[field_gun(1000,300), ch(OFFICER,st("anger","shout" if False else ("wide" if 0.3<t<0.55 else "closed"),"point","down",f),-450,0,1250)]
    return lay, mv(C(-300+sx,-850+sy,200),C(-100+sx,-850+sy,320),t,"lin"), ("flash",fl) if fl else None
def s_boom(f,t):        # the dome is hit: flash + shake, she shudders
    fl=(W*0.5,H*0.5,1-t*2.4) if t<0.42 else None
    sx,sy=shake(f,18) if t<0.6 else (0,0)
    lay=with_statue(A18F,95+6*math.sin(t*40)*(1-t),z=TZ-60)+SMK[:2]+[smoke_layer('smk6',TZ-40,300,-5000,1.6,op=0.7)]
    return lay, C(-300+sx,-5100+sy,1100), ("flash",fl) if fl else None
def s_fall(f,t):        # ...and down she goes (slow motion, the camera follows her down)
    u=ease(t,"in"); a=95+80*u; drop=2600*u*u
    lay=A18F+[ST(a,drop=drop,dx=-200*u,z=TZ-60)]+SMK[:2]+[smoke_layer('smk6',TZ-40,300,-5000,1.6,op=0.6)]
    return lay, mv(C(-400,-5000,900),C(-500,-3600,700),t,"io"), None
def s_officer(f,t):     # dutch snap push on the gunner officer: "Oh no. Did we just lose the war?"
    lay=A18+SMK[2:]+[ch(OFFICER,st("worry",talk("O",f,"frown"),"chin","down",f,gaze=(0.2,-0.6)),0,0,1150)]
    return lay, mv(C(0,-850,250,1,-0.1),C(0,-960,620,1,-0.05),min(1,t*2.5),"out"), None
def s_news(f,t):        # the armistice paper slides into the lens over cheering soldiers
    n=armistice(650); n["dx"]=766+900*(1-ease(min(1,t*1.8),"out")); n["dy"]=-110; n["s"]=0.15; n["fg"]=True
    lay=A15+[ch(TOMMY2,st("smug","wide","raise","raise",f,bob=10*math.sin(f/3)),350,0,1250),ch(AUSSIE,st("smug","wide","upF","raise",f,flip=True,bob=10*math.sin(f/3+1)),-250,0,1500),n]
    return lay, mv(C(120,-930,380),C(120,-950,480),t,"lin"), None
def s_end(f,t):         # the officer's relieved smirk, slow zoom-out to the tower with no statue on top
    lay=A15+[ch(OFFICER,st("smug","smirk","hip","down",f,gaze=(-0.3,-0.8),flip=True),300,0,1150),ch(TOMMY2,st("smug","smirk","raise","down",f),-500,0,1350),ch(AUSSIE,st("smug","closed","upF","down",f,flip=True),900,0,1450)]
    return lay, mv(C(250,-960,620),C(0,-2200,-1400),t,"io"), None
def lerp(a,b,t): return a+(b-a)*t
def a(i): return int(round(LN[i][0]*FPS))
PLAN={0:[s_hook_tilt,s_hook_cu],1:[s_old_look,s_divein],2:[s_mem_crane],3:[s_shell,s_tip],4:[s_engineer],5:[s_aussie],6:[s_tommy],
 7:[s_germans,s_stamp],8:[s_moon,s_diveout],9:[s_charge],10:[s_gun,s_boom],11:[s_fall],12:[s_officer],13:[s_news],14:[s_end]}
WEIGHT={0:[0.6,0.4],1:[0.68,0.32],3:[0.4,0.6],7:[0.55,0.45],8:[0.6,0.4],10:[0.55,0.45]}
SHOTS=[]
for i,fns in PLAN.items():
    s0=0 if i==0 else a(i); s1=a(i+1) if i+1<len(LN) else TOTAL
    w=WEIGHT.get(i,[1/len(fns)]*len(fns)); acc=s0
    for k,fn in enumerate(fns):
        e=s1 if k==len(fns)-1 else acc+int(round((s1-s0)*w[k])); SHOTS.append((acc,e,fn)); acc=e
EYE=[810,1380]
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
BGC=dict(s_stamp="#b83a2a",s_moon="#141a3a")
def frame(f):
    for i,(a_,b_,fn) in enumerate(SHOTS):
        if a_<=f<b_ or (i==len(SHOTS)-1 and f>=a_):
            t=(f-a_)/max(1,b_-a_-1); lay,cam,fx=fn(f,t); nm=fn.__name__
            back=[l for l in lay if not ("char" in l or l.get("fg"))]; front=[l for l in lay if ("char" in l or l.get("fg")) and not l.get("sil")]
            sil=[l for l in lay if l.get("sil")]
            GFX=nm in ("s_stamp","s_moon")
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
