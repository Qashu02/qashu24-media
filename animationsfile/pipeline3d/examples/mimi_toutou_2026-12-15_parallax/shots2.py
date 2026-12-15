import sys, math, json, os
E='/home/claude/qashu24-media/animationsfile/pipeline3d/examples/'
sys.path[:0]=['/home/claude/today2','/home/claude/today','/home/claude/work','/home/claude/work/celkit',E+'tanga_2026-12-12_parallax',E+'mons_2026-12-11_parallax','/home/claude/taxi']
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import scenes_t as T
from scenes_t import *
import scenes_m as M, scenes_x as X
from cast_mt import *
from engine import render, svg_layer, ease, lerp_cam
import engine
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
T.hive=lambda *a,**k: ""
LAKE=coast_wide()                  # Lake Tanganyika: German port + steamers
LAKE_E=ship_deck(EVENING,"sdl")    # German gunboat deck at sunset
SEA=[sky("ns_sky",SUNSET,9000,sun=(0,-2200,420,"#ffc080")), sea("ns_sea",0,"#3a4a88","#1e2a58",HZ,7000)]
SHORE=beach()
JUNG=bush("jg",JUNGLE)
OFFICE=M.office()
STREET=M.street()
SIL=X.silhouette_ridge("silm")
BURST=[sunburst("bu1",2600)]
BURST2=[sunburst("bu2",2600,"#7ac0e8","#3a7ab8")]
BS=1.4
def boat(name,x,z,y=0,hull="#3a4a5e",flag="#d83a2a",flip=False,cradle=False):
    svg=f'<g transform="scale({BS})">'+boat_svg(name,hull,flag,mir=flip)+(cradle_svg() if cradle else '')+'</g>'
    return dict(svg_layer(f'pb_{name}_{hull[1:]}_{int(cradle)}_{int(flip)}',svg,(-1250*BS,-800*BS,2750*BS,(1150 if cradle else 950)*BS),z,res=1.0),dx=x,dy=y,fg=True)
DECK=-260*BS
def kingani(name,x,z,y=0,s=1.6):
    o=T.steamer(s)+text(0,-80*s,name,110*s,"#fbf1d0",font="Luckiest Guy")
    return dict(svg_layer(f'kg_{name}_{s}',o,(-950*s,-1200*s,1900*s,1350*s),z),dx=x,dy=y,fg=True)
def gull(z,x,y,flap): return dict(seagull(z,x,y,flap),fg=True)
def sign(z,x,y,txt):
    o=sshape([(-600,-220),(600,-220),(600,0),(-600,0)],"#3a1e14",8)+text(0,-60,txt,170,"#f6c43a",font="Luckiest Guy")
    return L("sign_"+txt,o,(-650,-260,1300,300),z,dx=x,dy=y)
def news(z):
    o=sshape([(-700,-1000),(700,-1000),(700,0),(-700,0)],"#f2ead2",8)+text(0,-880,"THE DAILY NEWS",110,INK,font="Luckiest Guy")+stroke([(-640,-840),(640,-840)],8,INK)
    o+=text(0,-690,"SHIP SUNK!",170,"#8a1e1e",font="Luckiest Guy")+text(0,-590,"CAPTAIN WAS AT A HOTEL",62,INK,font="Luckiest Guy")
    for k in range(9): o+=stroke([(-600,-500+k*48),(600,-500+k*48)],6,"#6a6458",opacity=0.6)
    return L("news_hotel",o,(-760,-1060,1520,1120),z)
AFR=[(0.30,0.05),(0.55,0.03),(0.68,0.10),(0.75,0.13),(0.85,0.30),(0.98,0.33),(0.86,0.50),(0.79,0.62),(0.73,0.80),(0.60,0.94),(0.50,0.97),(0.43,0.86),(0.39,0.66),(0.35,0.49),(0.25,0.42),(0.10,0.41),(0.02,0.29),(0.07,0.15),(0.18,0.08)]
def amap():
    w,h=3000,3400; o=sshape([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],"#e8d6a8",10)
    o+=f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#7ab0c8" opacity="0.55"/>'
    o+=shape([(-w/2+x*w,-h/2+y*h) for x,y in AFR],"#d8b878",8,INK,0.5,2)
    o+=shape(ellipse_pts(-w/2+0.63*w,-h/2+0.55*h,40,170,12),"#3a7ab8",5,INK,0.3,1)
    o+=text(-w/2+0.78*w,-h/2+0.54*h,"LAKE",80,INK,font="Luckiest Guy")+text(-w/2+0.42*w,-h/2+0.99*h,"CAPE TOWN",80,INK,font="Luckiest Guy")
    o+=text(0,-h/2+180,"AFRICA 1915",150,"#8a1e1e",font="Luckiest Guy")
    return [L("amap",o,(-w/2-50,-h/2-50,w+100,h+100),3000)]
AMAP=amap()
def mappt(x,y): return (-1500+x*3000,-1700+y*3400)
ROUTE=[(0.47,0.95),(0.50,0.84),(0.54,0.74),(0.57,0.66),(0.56,0.60),(0.60,0.57),(0.625,0.555)]
# ---------------- shots: (fn) -> (layers, cam, fx)
def s_hook(f,t):   # low tracking speed-ramp beside tiny MIMI racing at the German steamers, Spicer pointing at the bow
    x=-1500+ramp(t)*2600
    lay=LAKE+[boat('MIMI',x,1700), ch(SPICER,st("anger","closed","point","down",f),x+450,DECK,1700)]
    return lay, C(x+250,-520,200), None
def s_german(f,t): # snap push: the German officer laughs on his big steamer
    lay=LAKE_E+[ch(GERMAN_OFF,st("smug","wide" if (f//5)%2 else "talk","chest","down",f,flip=True,bob=3*math.sin(f)),200,0,1250), ch(GSAIL,st("smug","talk" if (f//6)%2 else "closed","hold","down",f,off=4,flip=True),-500,0,1500)]
    return lay, mv(C(150,-850,150),C(200,-950,520),min(1,t*2.5),"out"), None
def s_name(f,t):   # pan from the hull name up to Spicer's smirk
    lay=LAKE+[boat('MIMI',0,1400), ch(SPICER,st("smug","smirk","chest","down",f,gaze=(-1,0),flip=True),700,DECK,1400)]
    return lay, mv(C(-900,-150,500),C(700,DECK-950,700),t,"io"), None
def s_crane(f,t):  # crane-down over the lake: Africa, 1915
    lay=LAKE+[boat('MIMI',-600,2600), ch(BSAIL,st("smug","closed","wave","down",f),-200,DECK,2600)]
    return lay, mv(C(0,-3400,-1500),C(-300,-700,0),t,"out"), None
def s_dolly(f,t):  # slow lateral dolly along the German crew to their smug officer
    lay=LAKE_E+[ch([GSAIL,GSAIL2][k%2],st("smug","closed","hold","down",f,off=k*9),-1800+k*600,0,1400+(k%2)*150) for k in range(4)]+[ch(GERMAN_OFF,st("smug","smirk","point","down",f,gaze=(1,-0.2)),900,0,1250)]
    return lay, mv(C(-1300,-850,150),C(800,-900,250),t,"lin"), None
def s_thisguy(f,t):# whip into London: low hero on Spicer
    lay=STREET+[ch(SPICER,st("smug","closed","chest","down",f,bob=breathe(f,3,12)),0,0,1150)]
    return lay, mv(C(-1400,-700,250),C(0,-650,330),min(1,t*3),"out"), ("whip",t) if t<0.2 else None
def s_tilt(f,t):   # tilt down from his face to the khaki skirt
    lay=STREET+[ch(SPICER,st("smug","smirk","chest","down",f,bob=breathe(f,3,12)),0,0,1150)]
    return lay, mv(C(0,-1000,650),C(0,-400,600),t,"io"), None
def s_react(f,t):  # pan from the skirt to a shocked sailor
    lay=STREET+[ch(SPICER,st("smug","closed","chest","down",f),-500,0,1150), ch(BSAIL,st("shock","o","down","down",f,gaze=(-1,0),flip=True),600,0,1250)]
    return lay, mv(C(-500,-450,550),C(600,-950,600),min(1,t*1.6),"io"), None
def s_torp(f,t):   # his last ship: BOOM at sea, camera shakes
    lay=SEA+[kingani("NIGER",0,2600,500)]
    a=1-abs(t-0.3)*4; sx,sy=shake(f,30*max(0,a))
    return lay, C(sx,-700+sy,200), ("flash",(720,1500,a))
def s_hotel(f,t):  # slow dolly: Spicer and his wife outside the HOTEL, having a lovely evening
    lay=STREET+[sign(1700,0,-1500,"HOTEL"), ch(SPICER,st("smug","smirk","chest","down",f,bob=breathe(f,3,10)),-350,0,1250), ch(WIFE,st("smug","smirk","chest","down",f,gaze=(-1,0),flip=True,off=9),400,0,1300)]
    return lay, mv(C(-400,-900,200),C(200,-900,300),t,"lin"), None
def s_news(f,t):   # the newspaper slides into the lens over Spicer's side-eye
    n=news(650); n["dx"]=534+900*(1-ease(min(1,t*1.6),"out")); n["dy"]=-90; n["s"]=0.15; n["fg"]=True
    lay=STREET+[ch(SPICER,st("worry","closed","chest","down",f,gaze=(1,-0.2)),-150,0,1150), n]
    return lay, mv(C(-120,-950,420),C(-100,-950,500),t,"lin"), None
def s_map(f,t):    # straight top-down on the map of Africa, the route draws north
    return AMAP, mv(C(0,0,-400),C(400,600,800),t,"io"), ("route",min(1,t*1.15),None)
def s_stamps(f,t): # stamps pop along the route: TRAINS / OXEN / STEAM TRACTORS
    return AMAP, mv(C(400,600,800),C(500,400,1100),t,"lin"), ("route",1,t)
def s_sil(f,t):    # SILHOUETTE: crew dragging the boat on its cradle over the ridge, giant moon
    x=-1800+t*1400
    lay=SIL+[dict(boat('MIMI',x,3800,-480,hull="#0a0c18",cradle=True),fg=False,sil=True)]+[dict(ch(BSAIL,st("worry","closed","raise","raise",f,off=k*5,walk=walk(f,k,1.4)),x+2200+k*450,-480,3800),sil=True) for k in range(3)]
    return lay, mv(C(0,-1300,0),C(0,-1300,0,1.08),t,"lin"), ("sil",)
EYE=[804,1376]
def s_remember(f,t): # jungle: hold on his face as he remembers London, creeping push
    lay=JUNG+[ch(SPICER,st("smug","closed","chest","down",f,gaze=(-1,-0.3),flip=True),0,0,1150)]
    return lay, mv(C(-30,-930,450),C(-30,-950,640),min(1,t*1.2),"in"), None
def s_divein(f,t):
    lay=JUNG+[ch(SPICER,st("worry","closed","chest","down",f,gaze=(-1,-0.3),flip=True),0,0,1150)]
    return lay, C(-30,-950,640), ("divein",t)
def s_catdog(f,t): # inside the memory: the Admiralty, OTS from the Admiral onto Spicer: "Cat and Dog!"
    lay=OFFICE+[X.desk(1050,-1100), ch(SPICER,st("smug",talk("S",f,"smirk"),"point","down",f,gaze=(1,0)),-250,0,1250), ch(ADMIRAL,st("worry","closed","down","down",f,flip=True),220,0,850)]
    return lay, mv(C(-150,-950,420),C(-180,-980,560),t,"lin"), ("irisopen",min(1,t*3))
def s_absol(f,t):  # reverse snap push on the Admiral: "Absolutely not."
    lay=OFFICE+[ch(ADMIRAL,st("anger",talk("A",f),"point","down",f,gaze=(-1,0),flip=True),300,0,1150)]
    return lay, mv(C(250,-900,300),C(280,-990,640),min(1,t*2.5),"out"), None
def s_diveout(f,t):
    lay=JUNG+[ch(SPICER,st("anger","closed","chest","down",f,gaze=(-1,-0.3),flip=True),0,0,1150)]
    return lay, C(-30,-950,640), ("diveout",t)
def s_boxing(f,t): # slow pan from MIMI waiting in the foreground to the German steamer KINGANI steaming in
    lay=LAKE+[boat('MIMI',-900,1500), ch(SPICER,st("worry","closed","hold","down",f,gaze=(1,-0.2)),-300,DECK,1500), kingani("KINGANI",1800-700*t,3600,300)]
    return lay, mv(C(-700,-800,250),C(900,-900,250),t,"io"), None
def s_boom(f,t):   # OTS from Spicer at the gun: BOOM, BOOM
    lay=LAKE+[ch(SPICER,st("anger","closed","point","down",f),-600,DECK,700), boat('MIMI',-900,700,flip=True), kingani("KINGANI",800,3400,300)]
    fl=None
    for t0 in (0.12,0.55):
        if t0<t<t0+0.2: fl=(1000,1500,1-(t-t0)*5)
    sx,sy=shake(f,14) if fl else (0,0)
    return lay, mv(C(-350+sx,-900+sy,150),C(-250+sx,-900+sy,300),t,"lin"), ("flash",fl) if fl else None
def s_giveup(f,t): # snap push: the German officer, hands up: "We give up!"
    lay=LAKE_E+[ch(GSAIL2,st("shock","o","raise","raise",f,off=4),-600,0,1500), ch(GERMAN_OFF,st("shock",talk("G",f,"o"),"raise","raise",f,flip=True),100,0,1150)]
    sx,sy=shake(f,5)
    return lay, mv(C(50+sx,-850+sy,200),C(80+sx,-950+sy,560),min(1,t*2.5),"out"), None
def s_creep(f,t):  # slow creeping push on Spicer smug on his deck
    lay=SHORE+[ch(SPICER,st("smug","smirk","chest","down",f,bob=breathe(f,3,14)),0,0,1150)]
    return lay, mv(C(0,-900,150),C(20,-960,600),t,"in"), None
def s_mimi(f,t):   # MIMI slides into the lens over a sunburst
    b=boat('MIMI',-400+1800*(1-ease(min(1,t*2),"out")),1100,200)
    return BURST+[b], C(-1450,-250,0), None
def s_toutou(f,t): # whip to TOUTOU
    b=boat('TOUTOU',-400-1800*(1-ease(min(1,t*2),"out")),1100,200,hull="#5a3a2e")
    return BURST2+[b], C(-1300,-250,0), ("whip",t) if t<0.15 else None
def s_laugh(f,t):  # two British sailors crack up on the shore, pan sailor to sailor
    lay=SHORE+[ch(BSAIL,st("smug","wide" if (f//5)%2 else "talk","chest","down",f,bob=3*math.sin(f*0.9)),-350,0,1250), ch(BSAIL2,st("smug","wide" if (f//6)%2 else "talk","chest","down",f,flip=True,bob=3*math.sin(f*1.1)),400,0,1300)]
    return lay, mv(C(-350,-950,450),C(400,-950,450),t,"io"), None
def s_wink(f,t):   # snap push on Spicer's proud smirk
    lay=SHORE+[ch(SPICER,st("smug","smirk","chest","down",f,gaze=(-1,0),flip=True),0,0,1150)]
    return lay, mv(C(0,-900,350),C(10,-990,660),min(1,t*3),"out"), None
def s_fifi(f,t):   # low hero crane-up: the captured steamer, renamed FIFI, Spicer proud at the bow
    lay=LAKE+[kingani("FIFI",200,1900,0,2.2), ch(SPICER,st("smug","closed","point","down",f,gaze=(1,-0.3)),-600,-200*2.2,1900)]
    return lay, mv(C(0,-300,0),C(-100,-1400,200),t,"io"), None
def s_tweet(f,t):  # the German officer, prisoner, deadpan; a little bird lands: tweet tweet
    gx=900-700*min(1,t*1.6); gy=-1300+250*min(1,t*1.6)
    lay=SHORE+[ch(GERMAN_OFF,st("worry","closed","chest","chest",f,gaze=(1,-0.6)),0,0,1150), gull(1000,gx,gy,(f//3)%2 if t<0.6 else 0)]
    return lay, mv(C(0,-950,400),C(10,-990,520),t,"lin"), None
def a(i): return int(round(LN[i][0]*FPS))
SHOTS=[(0,45,s_hook),(45,a(1),s_german),(a(1),a(2),s_name),(a(2),a(3),s_crane),(a(3),252,s_dolly),(252,a(4),s_thisguy),(a(4),336,s_tilt),(336,a(5),s_react),
 (a(5),408,s_torp),(408,a(6),s_hotel),(a(6),a(7),s_news),(a(7),a(8),s_map),(a(8),636,s_stamps),(636,a(9),s_sil),(a(9),700,s_remember),(700,a(10)+6,s_divein),
 (a(10)+6,a(11),s_catdog),(a(11),806,s_absol),(806,a(12)+4,s_diveout),(a(12)+4,a(13),s_boxing),(a(13),a(14),s_boom),(a(14),a(15),s_giveup),(a(15),a(16),s_creep),
 (a(16),1076,s_mimi),(1076,a(17),s_toutou),(a(17),1144,s_laugh),(1144,a(18),s_wink),(a(18),a(19),s_fifi),(a(19),TOTAL,s_tweet)]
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
BGC=dict(s_map="#6a3a1e",s_stamps="#6a3a1e",s_sil="#0a0c18",s_mimi="#e89a30",s_toutou="#3a7ab8")
def frame(f):
    for i,(a_,b_,fn) in enumerate(SHOTS):
        if a_<=f<b_ or (i==len(SHOTS)-1 and f>=a_):
            t=(f-a_)/max(1,b_-a_-1); lay,cam,fx=fn(f,t); nm=fn.__name__
            back=[l for l in lay if not ("char" in l or l.get("fg"))]; front=[l for l in lay if ("char" in l or l.get("fg")) and not l.get("sil")]
            sil=[l for l in lay if l.get("sil")]
            img=render(back,cam,bg=BGC.get(nm,"#2a2a3a"))
            if sil:
                s=render(sil,cam,bg=(0,0,0,0)); blk=Image.new('RGBA',s.size,(10,12,24,255)); blk.putalpha(s.getchannel('A')); img.alpha_composite(blk)
            if front: img.alpha_composite(outline(render(front,cam,bg=(0,0,0,0))))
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
                elif k=="route":
                    d=ImageDraw.Draw(img); pts=[proj(cam,*mappt(x,y),3000) for x,y in ROUTE]
                    n=fx[1]*(len(pts)-1); seg=[pts[0]]
                    for j in range(1,len(pts)):
                        if j<=n: seg.append(pts[j])
                        else:
                            fr=n-(j-1)
                            if fr>0: seg.append((pts[j-1][0]+(pts[j][0]-pts[j-1][0])*fr,pts[j-1][1]+(pts[j][1]-pts[j-1][1])*fr))
                            break
                    if len(seg)>1: d.line(seg,fill=(30,16,10),width=34); d.line(seg,fill=(200,40,30),width=20)
                    hx,hy=seg[-1]; d.ellipse([hx-26,hy-26,hx+26,hy+26],fill=(200,40,30),outline=(30,16,10),width=8)
                    if fx[2] is not None:
                        for j,(w0,lab) in enumerate(((0.0,"TRAINS!"),(0.28,"OXEN!"),(0.55,"STEAM TRACTORS!"))):
                            if fx[2]>=w0:
                                pp=pts[[1,3,5][j]]; s=min(1,(fx[2]-w0)*8); fnt=ImageFont.truetype('/root/.fonts/Luckiest.ttf',int(110*(0.6+0.4*s)))
                                tw=d.textlength(lab,font=fnt); x0=min(max(30,pp[0]-tw/2+[-260,260,-200][j]),W-tw-30); y0=pp[1]-170
                                d.text((x0,y0),lab,font=fnt,fill="#f6c43a",stroke_width=12,stroke_fill="#1a0d08")
            return img
