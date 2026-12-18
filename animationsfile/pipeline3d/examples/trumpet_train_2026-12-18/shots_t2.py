import sys, math, json, os
E='/home/claude/qashu24-media/animationsfile/pipeline3d/examples/'
sys.path[:0]=['/home/claude/train','/home/claude/work','/home/claude/work/celkit',E+'tanga_2026-12-12_parallax',E+'mons_2026-12-11_parallax',E+'taxis_2026-12-13_parallax']
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scenes_t2 import *
import scenes_m as M, scenes_x as X, scenes_t as T
from cast_t2 import *
from engine import render, svg_layer, ease, lerp_cam
import engine
import realism as RL
REAL=True
W,H=1440,2560; FPS=30
LN=json.load(open('/home/claude/train/lines.json')); ENV=json.load(open('/home/claude/train/env.json'))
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
# ---------------- sets (Utrecht - Maarssen line, 1845)
JUN=holland('june','hj'); FEB=holland('winter','hw')
TS=1.4                      # train scale (people s=1)
TRK=lambda z=1700,snow=False: tracks('trk%d%s'%(z,'s' if snow else ''),z,0,snow)
STA=lambda snow=False: station('sta'+('s' if snow else ''),1950,snow)
BURST=[sunburst("bu1",2600)]; BURST2=[sunburst("bu2",2600,"#e86a4a","#b83a2a")]
STARS=star_sky()
def trn(X0,z,ang=0.0,car=True,flip=False,key='tr'):
    d=train(key,0,z,0,TS,ang,car,flip); d['dx']=X0+(-4000)*(TS-1); d['dy']=(-1700)*(TS-1); return d
def onboard(X0,z,f,kind="play",shiver=False,talker=None):
    # the three trumpeters standing on the open car (car floor at local y=-560)
    out=[]
    for k,(lx,c) in enumerate(((-3650,TRUMP1),(-3150,TRUMP2),(-2650,TRUMP3))):
        m="closed"
        if talker==k: m=talk("T",f,"frown")
        arm="chest" if kind=="play" else ("hold" if k%2 else "down")
        bob=(5*math.sin(f*2.7+k) if shiver else 2*math.sin(f/4+k))
        out.append(ch(c,st("worry" if shiver else "smug",m,arm,"down",f,off=k*7,bob=bob),X0+lx*TS,-560*TS,z-20))
    return out
def driver(X0,z,f,m="closed",arm="down"):
    return [ch(BUYS,st("smug",m,arm,"down",f,gaze=(1,0)),X0-960*TS,-520*TS,z-20)]
def crowd(f,xs,z=1450,expr="smug",arm="down",mouth=None,cs=None,flip=False,bob=0):
    cs=cs or [LIST1,LIST2,LADY]
    return [ch(cs[k%len(cs)],st(expr,mouth or "closed",arm,"down",f,off=k*7,flip=flip,bob=bob*math.sin(f/3+k)),x,0,z+(k%2)*160) for k,x in enumerate(xs)]
def puff(X0,z,f,k=0): return steam(f'stm{k}',X0+790*TS,-1750*TS-150,z+10,1.3,(f/6.0+k*0.37))
# ---------------- shots
def s_hook_track(f,t):   # low tracking speed-ramp beside the wheels: the train roars along, trumpets blaring
    X0=3400+ramp(t)*1800; ang=f*0.5
    lay=JUN+[TRK(1700),trn(X0,1700,ang),puff(X0,1700,f)]+onboard(X0,1700,f)+[dict(seagull(1100,X0+900,-2100,(f//3)%2),fg=True)]
    return lay, C(X0-3600,-900,250), None
def s_hook_horns(f,t):   # snap push on the trumpeters blowing on the open car
    X0=4200+300*t
    lay=JUN+[TRK(1700),trn(X0,1700,f*0.5),puff(X0,1700,f)]+onboard(X0,1700,f)
    cx=X0-3150*TS
    return lay, mv(C(cx-300,-1500,500),C(cx,-1650,1000),min(1,t*2.4),"out"), None
def s_hook_pov(f,t):     # platform POV: the train whooshes past right in front of the lens
    X0=-5500+14000*t
    lay=JUN+[STA(),TRK(1500),trn(X0,1500,f*0.6),puff(X0,1500,f)]+onboard(X0,1500,f)+crowd(f,[-650,700],800,expr="shock",mouth="o")
    return lay, C(0,-1000,-300), None
def s_buys_cmd(f,t):     # OTS from a trumpeter to Buys Ballot on the footplate: "Play! And do NOT stop!"
    X0=1500
    lay=JUN+[TRK(1800),trn(X0,1800,0.0),puff(X0,1800,f)]+driver(X0,1800,f,talk("B",f,"smirk"),"point" if 0.2<t<0.7 else "down")+[ch(TRUMP2,st("worry","closed","chest","down",f,flip=False),X0-3100*TS,-560*TS,1100)]
    bx=X0-960*TS
    return lay, mv(C(bx+250,-1450,500),C(bx+120,-1550,800),t,"lin"), None
def s_name(f,t):         # crane down to Buys Ballot on the busy platform at Maarssen
    lay=JUN+[STA(),TRK(1500)]+crowd(f,[-1500,-900,900,1500],2000)+[ch(BUYS,st("smug","smirk","hold","down",f,gaze=(1,0)),0,0,1150), crates('cr1',-700,800,2), barrel('ba1',800,800)]
    return lay, mv(C(0,-3200,-600),C(0,-950,400),t,"out"), None
def s_idea(f,t):         # the idea, as a picture: a horn on a moving cart, sound rings bunch up in front (graphic)
    X0=-1800+2600*t
    lay=BURST+[trn(X0,1900,f*0.5,flip=False)]+onboard(X0,1900,f)
    wx=X0-3150*TS+300
    return lay, C(wx+700,-1400,-600), ("waves",(wx,-560*TS-760,1880,t,2600))
def s_listen(f,t):       # slow lateral dolly along the listeners waiting on the platform
    lay=JUN+[STA(),TRK(1500)]+crowd(f,[-2400,-1800,-1200,-600,0,600,1200],1350)+[barrel('ba2',-2000,850),rope('rp1',1700,850)]
    return lay, mv(C(-1500,-950,150),C(900,-950,250),t,"lin"), None
def s_winter(f,t):       # February: freezing polder, hail pelting the train (slow crane, hail)
    X0=4000+400*t
    lay=FEB+[TRK(1700,True),trn(X0,1700,f*0.2),puff(X0,1700,f)]+onboard(X0,1700,f,"hold",shiver=True)
    cam=mv(C(X0-3600,-2400,-600),C(X0-3800,-1300,0),t,"io"); lay=lay+[flakes(f,cx=cam['x'],cy=cam['y'])]
    return lay, cam, None
def s_winter_cu(f,t):    # snap push on the shivering trumpeters, hail, shake
    X0=4400; sx,sy=shake(f,7)
    lay=FEB+[TRK(1700,True),trn(X0,1700,0.0)]+onboard(X0,1700,f,"hold",shiver=True)+[flakes(f,'snow2',1450,160,cx=X0-3150*TS,cy=-1600)]
    cx=X0-3150*TS
    return lay, mv(C(cx+sx-200,-1500+sy,500),C(cx+sx,-1650+sy,950),min(1,t*2.3),"out"), None
def s_frozen(f,t):       # close-up: "My lips... are FROZEN!"
    X0=4400; sx,sy=shake(f,4)
    lay=FEB+[TRK(1700,True),trn(X0,1700,0.0)]+onboard(X0,1700,f,"hold",shiver=True,talker=1)+[flakes(f,'snow3',1560,140,cx=X0-3150*TS,cy=-1700)]
    cx=X0-3150*TS
    return lay, mv(C(cx+sx,-1700+sy,1050),C(cx+sx,-1720+sy,1200),t,"lin"), None
def s_june(f,t):         # whip into June: sunshine, windmills, birds (whip smear on entry)
    lay=JUN+[TRK(1900),trn(4600,1900,0.0)]+onboard(4600,1900,f,"hold")+[dict(seagull(1200,-600+700*t,-2300,(f//4)%2),fg=True),dict(seagull(1400,400+500*t,-2600,(f//3)%2),fg=True)]+crowd(f,[-1200,-500],1300)+[barrel('ba4',700,850)]
    return lay, mv(C(-300,-1300,0),C(150,-1400,150),t,"lin"), ("whip",t) if t<0.2 else None
def s_roar(f,t):         # low hero angle: the train charges at the camera side, steam billowing
    X0=-2600+3400*ease(t,"in")
    lay=JUN+[TRK(1400),trn(X0,1400,f*0.6),puff(X0,1400,f),puff(X0,1400,f,1)]+onboard(X0,1400,f)+driver(X0,1400,f)
    return lay, C(-300,-1150,450,1,0.05), None
def s_listener(f,t):     # the listener on the platform: "Whoa! It went UP... then DOWN!" (train streaks past behind him)
    X0=-6000+11000*t
    lay=JUN+[STA(),TRK(2300),trn(X0,2300,f*0.6),puff(X0,2300,f)]+onboard(X0,2300,f)+[ch(LIST1,st("shock",talk("L",f,"o"),"down","down",f,gaze=(-1 if t<0.5 else 1,0),flip=t>0.5),0,0,1150), ch(LIST2,st("smug","closed","down","down",f),900,0,1500)]
    return lay, mv(C(0,-930,420),C(0,-960,560),t,"lin"), None
def s_waves(f,t):        # the Doppler picture: rings squeezed ahead (HIGH) and stretched behind (LOW)
    X0=2500+3000*t
    lay=JUN+[TRK(1900),trn(X0,1900,f*0.5)]+onboard(X0,1900,f)
    wx=X0-3150*TS+300
    return lay, C(wx+700,-1500,-900), ("waves",(wx,-560*TS-760,1880,t,3000))
def s_right(f,t):        # the platform crowd cheers: Doppler was RIGHT (one cheer beat: arms up)
    lay=JUN+[STA(),TRK(1500)]+crowd(f,[-1300,-750,-200,450,1000,1500],1500,expr="smug",arm="raise",mouth="wide",bob=10)+[ch(BUYS,st("smug","smirk","down","down",f),-100,0,1050),confetti('conf',f)]
    return lay, mv(C(-200,-1000,0),C(0,-1050,250),t,"out"), None
def s_funny(f,t):        # "But here's the funny part": slow creep on Buys Ballot at dusk, alone, side-eye
    lay=JUN+[STA()]+[ch(BUYS,st("smug","closed","down","down",f,gaze=(-1,-0.3),flip=True),0,0,1150)]
    return lay, mv(C(0,-930,380),C(0,-950,560),t,"in"), None
def s_stars(f,t):        # night: tilt up from Buys Ballot to a sky full of coloured stars
    lay=STARS+[ch(BUYS,st("smug","closed","down","down",f,gaze=(0.3,-1)),0,0,1150)]
    return lay, mv(C(0,-900,300),C(0,-2400,-200),t,"io"), None
def s_nope(f,t):         # snap push: he shakes his head, smug: "Stars? Nah."
    lay=STARS+[ch(BUYS,st("smug","smirk","down","down",f,flip=(f//6)%2==1),0,0,1150)]
    return lay, mv(C(0,-900,300),C(0,-980,640),min(1,t*2.5),"out"), None
def s_cop(f,t):          # TODAY: a police officer aims his radar gun down the road (point beat)
    lay=JUN[:2]+[road('rd',1500),ch(COP,st("smug","smirk","point","down",f,flip=True),300,0,1150), barrel('ba3',-1200,900)]
    return lay, mv(C(-200,-950,250),C(100,-980,450),t,"lin"), None
def s_car(f,t):          # a speeding car zooms past; radar beep; the stamp lands: CAUGHT!
    X0=-3000+6000*ease(min(1,t*1.4),"in")
    lay=JUN[:2]+[road('rd',1500),car_layer('car',X0,1450,1.0)]+([stamp_text('stamp','CAUGHT BY','DOPPLER!')] if t>0.45 else [])
    sx,sy=shake(f,8) if 0.45<t<0.6 else (0,0)
    return lay, C(sx,-900+sy,-200), None
def lerp(a,b,t): return a+(b-a)*t
def a(i): return int(round(LN[i][0]*FPS))
PLAN={0:[s_hook_track,s_hook_horns,s_hook_pov],1:[s_buys_cmd],2:[s_name,s_idea,s_listen],3:[s_winter,s_winter_cu],4:[s_frozen],5:[s_june],
 6:[s_roar],7:[s_listener],8:[s_waves,s_right],9:[s_funny],10:[s_stars,s_nope],11:[s_cop,s_car]}
WEIGHT={0:[0.36,0.32,0.32],2:[0.34,0.36,0.30],3:[0.55,0.45],8:[0.55,0.45],10:[0.55,0.45],11:[0.45,0.55]}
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
BGC=dict(s_idea="#e89a30")
def frame(f):
    for i,(a_,b_,fn) in enumerate(SHOTS):
        if a_<=f<b_ or (i==len(SHOTS)-1 and f>=a_):
            t=(f-a_)/max(1,b_-a_-1); lay,cam,fx=fn(f,t); nm=fn.__name__
            back=[l for l in lay if not ("char" in l or l.get("fg"))]; front=[l for l in lay if ("char" in l or l.get("fg")) and not l.get("sil")]
            sil=[l for l in lay if l.get("sil")]
            GFX=nm in ("s_idea",)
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
                elif k=="waves":
                    wx,wy,wz,tt,v=fx[1]; d=ImageDraw.Draw(img); kk=engine.F/(wz-cam["z"])*cam.get("zoom",1)
                    c=2.0*v; n=9
                    for j in range(n):
                        age=(j+((tt*12)%1))/12.0
                        if age>tt+0.35: continue
                        cxw=wx-v*age; r=c*age
                        px,py=proj(cam,cxw,wy,wz); R=r*kk
                        if R<8: continue
                        wdt=max(6,int(16*(1-age*1.4)))
                        d.ellipse([px-R,py-R,px+R,py+R],outline=(30,16,10),width=wdt+8); d.ellipse([px-R,py-R,px+R,py+R],outline=(255,236,150),width=wdt)
                    F2=ImageFont.truetype('/root/.fonts/Luckiest.ttf',120); hx,hy=proj(cam,wx+1300,wy-900,wz); lx,ly=proj(cam,wx-1900,wy-900,wz)
                    for (tx,ty,txt,col) in ((hx,hy,"HIGH!","#f6c43a"),(lx,ly,"LOW...","#fbf1d0")):
                        if 0<tx<W-200: d.text((tx-160,ty),txt,font=F2,fill=col,stroke_width=12,stroke_fill='#1a0d08')
                elif k=="route":
                    d=ImageDraw.Draw(img); n=len(ROUTE)-1; u=fx[1]*n; pts=[]
                    for j in range(n):
                        if u<=j: break
                        a0=ROUTE[j]; b0=ROUTE[j+1]; v=min(1,u-j)
                        pts.append(proj(cam,a0[0],a0[1],3000)); pts.append(proj(cam,a0[0]+(b0[0]-a0[0])*v,a0[1]+(b0[1]-a0[1])*v,3000))
                    for p0,p1 in zip(pts[::2],pts[1::2]):
                        d.line([p0,p1],fill=(30,16,10),width=44); d.line([p0,p1],fill=(220,50,40),width=26)
                    if pts:
                        hx,hy=pts[-1]; d.ellipse([hx-40,hy-40,hx+40,hy+40],fill=(246,196,58),outline=(30,16,10),width=8)
            if REAL: img=RL.grade(np.asarray(img).astype(np.float32)/255,f)
            return img
