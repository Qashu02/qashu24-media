"""Beast of Gevaudan short: Unsplash photo plates + kit cast + giant beast, camera change ~every 2 s."""
import sys, math, os, json
sys.path.insert(0,'/home/claude/beast'); sys.path.insert(1,'/home/claude/look'); sys.path.insert(2,'/home/claude/taxi'); sys.path.insert(3,'/home/claude/work')
from cast_beast import *
from beast import beast_layer
import shots_x as S, engine
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance, ImageFont
W,H=1440,2560; U='/home/claude/beast/u/'; FPS=30
LN=json.load(open('/home/claude/beast/lines.json')); TOTAL=int(np.ceil((LN[-1][1]+0.8)*FPS))
def a(i): return int(LN[i][0]*FPS)
st=S.st; ch=S.ch
def ease(t, k="io"):
    t=min(1,max(0,t))
    return t*t*(3-2*t) if k=="io" else (1-(1-t)**3 if k=="out" else t**3)
PL={}
def plate(name, box, blur=3.0, bright=1.0, scale=1.2, src=None):
    k=(name,box,blur,bright)
    if k in PL: return PL[k]
    p=f'/home/claude/beast/plate_{name}_{abs(hash(k))%100000}.png'
    if not os.path.exists(p):
        im=Image.open((src or U)+name+'.jpg').convert('RGB').crop(box).resize((int(W*scale),int(H*scale)),Image.LANCZOS)
        if blur: im=im.filter(ImageFilter.GaussianBlur(blur))
        if bright!=1: im=ImageEnhance.Brightness(im).enhance(bright)
        im.save(p)
    PL[k]=Image.open(p); return PL[k]
def view(pl, z, cx, cy):
    w=pl.width/(pl.width/W)/z*(pl.width/W); h=w*H/W
    x0=min(max(0,cx*pl.width-w/2),pl.width-w); y0=min(max(0,cy*pl.height-h/2),pl.height-h)
    return pl.crop((int(x0),int(y0),int(x0+w),int(y0+h))).resize((W,H),Image.BICUBIC)
def cam(x, feet_y, z, cz, roll=0.0):
    """camera so that something standing at depth z has its feet at screen y=feet_y"""
    return S.C(x, -(feet_y-H/2)*(z-cz)/engine.F, cz, 1.0, roll)
def ground(img, y, col=(34,40,26), grass=True, seed=1):
    d=ImageDraw.Draw(img); rng=np.random.default_rng(seed)
    d.polygon([(0,y+30),(W*0.3,y-10),(W*0.7,y+20),(W,y-15),(W,H),(0,H)],fill=col)
    if grass:
        for k in range(260):
            x=rng.uniform(0,W); yy=rng.uniform(y,H); hgt=rng.uniform(30,110)*(0.6+(yy-y)/(H-y))
            c=tuple(int(v*rng.uniform(0.8,1.4)) for v in col)
            d.line([(x,yy),(x+rng.uniform(-20,20),yy-hgt)],fill=c,width=int(rng.uniform(3,7)))
    return img
def ridge(img, y):
    d=ImageDraw.Draw(img); d.polygon([(0,y+120),(W*0.25,y+20),(W*0.5,y-10),(W*0.75,y+40),(W,y+160),(W,H),(0,H)],fill=(22,24,22))
    return img
def shadows(img, lay, c):
    sh=Image.new('L',img.size,0); d=ImageDraw.Draw(sh)
    for L in lay:
        if L.get('noshadow'): continue
        dz=L['z']-c['z']
        if dz<=30: continue
        k=engine.F/dz
        x=((L['x'] if 'char' in L else L.get('dx',0))-c['x'])*k+W/2; y=(0-c['y'])*k+H/2
        w=(170 if 'char' in L else 900*L.get('g',1.5))*k*(L.get('s',1) if 'char' in L else 1)
        d.ellipse([x-w,y-w*.14,x+w,y+w*.12],fill=170)
    sh=sh.filter(ImageFilter.GaussianBlur(16))
    return Image.composite(Image.new('RGBA',img.size,(24,20,16,255)),img,sh)
def comp(bg, lay, c, fgfn=None, tint=None, shad=True, under=None):
    bg=bg.convert('RGBA')
    if under: bg=under(bg.convert('RGB')).convert('RGBA')
    if shad: bg=shadows(bg,lay,c)
    fg=engine.render(lay,c,bg=(0,0,0,0))
    rgb=ImageEnhance.Color(fg.convert('RGB')).enhance(0.88); al=fg.getchannel('A')
    if tint: rgb=Image.blend(rgb,Image.new('RGB',fg.size,tint[0]),tint[1])
    fg=rgb.convert('RGBA'); fg.putalpha(al); bg.alpha_composite(fg); out=bg.convert('RGB')
    if fgfn: out=fgfn(out)
    return out
def B(x,z,f,pose="walk",jaw=0.0,g=1.5,flip=False,sp=0.35):
    d=beast_layer('b',x,z,f*sp,pose,jaw,g,flip); d['g']=g; return d
def flash(img, x, y, r=260, amt=1.0):
    fl=Image.new('L',img.size,0); ImageDraw.Draw(fl).ellipse([x-r,y-r,x+r,y+r],fill=int(255*amt)); fl=fl.filter(ImageFilter.GaussianBlur(r*0.4))
    img=Image.composite(Image.new('RGB',img.size,(255,236,180)),img,fl)
    return ImageEnhance.Brightness(img).enhance(1+0.25*amt)
# ---------------------------------------------------------------- plates
FOGS=lambda: plate('fogslope',(156,0,1844,3000),blur=2.0)
FOGT=lambda: plate('fogtrees',(156,0,1844,3006),blur=3.0,bright=0.85)
VILL=lambda: plate('village',(156,0,1844,3000),blur=3.0)
MIRR=lambda: plate('mirrors',(65,0,1935,3324),blur=3.0)
VERS=lambda: plate('versailles',(1050,650,2000,2339),blur=2.0)
MEAD=lambda: plate('meadow',(156,0,1844,3006),blur=2.5,bright=0.85)
CITY=lambda: plate('courtyard',(710,500,2000,2793),blur=4.0,src='/home/claude/look/unsplash/')
# ---------------------------------------------------------------- shots  fn(f, t) -> (img, (focus_y0, focus_y1))
def s_hook(f,t):      # L0 low angle on the ridge: the giant beast howls in the fog, push-in
    c=cam(0,2650-600*ease(t),1500,-700+450*ease(t))
    lay=[B(-200,1500,f,"howl",0.8,1.6)]
    return comp(view(FOGS(),1.05,0.5,0.55-0.13*ease(t)),lay,c,under=lambda im: ridge(im,1950),shad=False),(600,2100)
def s_army(f,t):      # L1 dragoons flee across the meadow, beast chasing behind; fast lateral track
    x=-800+t*900
    lay=[ch(cc, st("shock","wide","raise","up2",f,off=k*7,walk=S.walk(f,k,1.4)), x+400+k*380,0,1300+k*60,1.0) for k,cc in enumerate((DRAGOON,DRAG2,DRAG3))]
    lay.append(B(x-1500,1700,f,"lunge",0.9,1.5,sp=0.6))
    return comp(view(MEAD(),1.05,0.3+0.4*t,0.6),lay,cam(x,2250,1400,-200)),(900,2300)
def s_france(f,t):    # L2 Versailles establishing, Louis struts in, slow crane down
    lay=[ch(LOUIS, st("smug","closed","chest","down",f,walk=S.walk(f,0,2.2) if t<0.7 else 0), -700+700*ease(min(1,t*1.4)),0,1300,1.0)]
    return comp(view(VERS(),1.0,0.5,0.3+0.3*ease(t)),lay,cam(0,3300-1100*ease(t),1300,-500+200*t)),(900,2300)
def s_stalk(f,t):     # L3a beast stalks through the foggy forest, low lateral dolly (foreground grass)
    x=-900+t*700
    lay=[B(x,1700,f,"crouch",0.3,1.5,sp=0.25)]
    return comp(view(FOGT(),1.05,0.4+0.2*t,0.5),lay,cam(x+300,2150,1700,0),under=lambda im: ground(im,2000)),(1000,2300)
def s_victim(f,t):    # L3b a peasant woman in the village street turns, terrified; snap push
    lay=[ch(PEASANT, st("shock","o","chest","down",f,gaze=(-1,0),flip=True), 150,0,1200,1.0)]
    return comp(view(VILL(),1.0,0.5,0.55),lay,cam(100,2350,1200,-200+500*ease(min(1,t*2.5),"out"))),(900,2400)
def s_jaws(f,t):      # L4a macro: the beast's jaws, fast push in on the teeth
    lay=[B(-1200,1300,f,"lunge",0.4+0.5*ease(t),1.5)]
    c=S.C(150,-1700,-200+300*ease(t),1.0)
    return comp(view(FOGT(),1.2,0.6,0.3),lay,c,shad=False),(800,1900)
def s_size(f,t):      # L4b size reveal: tilt up from a tiny dragoon to the towering beast
    lay=[ch(DRAGOON, st("shock","closed","hold","down",f,gaze=(-1,-0.6),flip=True), 900,0,1500,1.0), B(-300,1700,f,"walk",0,1.7,sp=0.0)]
    c=cam(250,2350-700*ease(t),1600,-500)
    return comp(view(MEAD(),1.0,0.5,0.62-0.12*ease(t)),lay,c),(700,2300)
def s_order(f,t):     # L5 Hall of Mirrors: Louis points, "send the soldiers!", slow push
    lay=[ch(LOUIS, st("anger","talk" if (f//4)%2 else "closed","point","down",f,bob=S.breathe(f,4,9)), -150,0,1250,1.0)]
    return comp(view(MIRR(),1.0,0.5,0.35+0.25*ease(t)),lay,cam(80,3400-1050*ease(t),1250,-250+200*t)),(800,2400)
def s_duhamel(f,t):   # L6 Duhamel's "genius plan": finger up, dragoons behind, dutch push
    lay=[ch(cc, st("worry","closed","hold","down",f,off=k*9), -700+k*560,0,2100,1.0) for k,cc in enumerate((DRAG2,DRAG3,DRAGOON))]
    lay.append(ch(DUHAMEL, st("smug","smirk","up2","down",f,gaze=(1,-0.2)), -80,0,1150,1.0))
    return comp(view(VILL(),1.0,0.3+0.15*ease(t),0.58),lay,cam(-700+660*ease(t),2380,1150,-100+200*ease(t),roll=3*t)),(800,2400)
def s_ladies(f,t):    # L7 reveal: three moustached dragoons in dresses, crane down from bonnets
    lay=[ch(cc, st(e,"closed","chest" if k==1 else "down","down",f,off=k*11,gaze=(1,0)), -560+k*560,0,1300,1.0) for k,(cc,e) in enumerate(((LADY1,"worry"),(LADY2,"smug"),(LADY3,"shock")))]
    return comp(view(MEAD(),1.0,0.5,0.6),lay,cam(0,2250+400*(1-ease(t)),1300,-250)),(800,2350)
def s_bait(f,t):      # L8 snap zoom on one moustache in a bonnet: "As bait!"
    lay=[ch(LADY1, st("worry","closed","down","down",f,gaze=(1,0.2)), 0,0,1200,1.0)]
    return comp(view(MEAD(),1.15,0.55,0.55),lay,S.C(60,-1100,-50+560*ease(min(1,t*3),"out"),1.0)),(500,1900)
def s_tiktok(f,t):    # L9 the 'lady' poses and waves for the camera, dutch angle, handheld wobble
    lay=[ch(LADY2, st("smug","smirk","wave","down",f,gaze=(-1,-0.1),flip=True), 120,0,1250,1.0), ch(LADY3, st("worry","closed","chest","down",f), -500,0,1500,1.0)]
    return comp(view(VILL(),1.0,0.5,0.6),lay,cam(30*math.sin(f*0.3),2350,1250,-100,roll=-6+2*math.sin(f*0.2))),(800,2400)
def s_notfooled(f,t): # L10 the beast in the trees, unimpressed, slow push on its eye
    lay=[B(-700,1500,f,"crouch",0.0,1.5,sp=0.0)]
    return comp(view(FOGT(),1.1,0.5,0.45),lay,S.C(300,-1550,-300+500*ease(t),1.0),under=lambda im: ground(im,2100),shad=False),(700,2000)
def s_hunter(f,t):    # L11 d'Enneval, 1,200 wolves: low-angle hero shot, crane up
    lay=[ch(DENNEVAL, st("smug","smirk","hold","down",f,bob=S.breathe(f,3,12)), 0,0,1150,1.0)]
    return comp(view(FOGT(),1.0,0.5,0.55-0.08*t),lay,cam(-60,2450-150*t,1150,-150),under=lambda im: ground(im,2250)),(800,2450)
def s_fails(f,t):     # L12 he fails: the beast's tail vanishes behind him, whip-in on his sad face
    lay=[ch(DENNEVAL, st("worry","closed","down","down",f,gaze=(-1,0),flip=True), 300,0,1200,1.0), B(-1500-500*t,2000,f,"walk",0,1.4,flip=True,sp=0.5)]
    return comp(view(FOGT(),1.0,0.45,0.55),lay,cam(200-300*(1-ease(min(1,t*2),"out")),2350,1200,-100+250*t),under=lambda im: ground(im,2200)),(800,2400)
def s_gunbearer(f,t): # L13 pan Louis -> Antoine, his own gun-bearer, in the Hall of Mirrors
    lay=[ch(LOUIS, st("smug","closed","point","down",f), -500,0,1300,1.0), ch(ANTOINE, st("smug","closed","hold","down",f,gaze=(-1,0),flip=True), 550,0,1300,1.0)]
    return comp(view(MIRR(),1.0,0.4+0.2*t,0.6),lay,cam(-500+1050*ease(t),2300,1300,-50)),(800,2350)
def s_boom(f,t):      # L14a BOOM: Antoine fires across the meadow, a big wolf drops
    lay=[ch(ANTOINE, st("anger","closed","point","down",f), -650,0,1250,1.0), B(900,2100,f,"walk" if t<0.35 else "dead",0,1.0,sp=0.0)]
    w=ease(min(1,max(0,(t-0.3)/0.15)))
    im=comp(view(MEAD(),1.0,0.35+0.3*w,0.6),lay,cam(-650+1550*w,2300,1250,-250+120*t))
    if 0.15<t<0.32: im=flash(im,1050,1300,220,1-abs(t-0.22)*8)
    return im,(900,2400)
def s_stuffed(f,t):   # L14b the stuffed wolf on show at Versailles, courtiers admire; tracking
    lay=[B(-200,1700,0,"walk",0,1.0,sp=0.0), ch(LOUIS, st("smug","smirk","chest","down",f,gaze=(-1,0),flip=True), 650,0,1350,1.0), ch(GENT, st("smug","closed","chest","down",f), -950,0,1450,1.0)]
    return comp(view(VERS(),1.0,0.35+0.3*ease(t),0.55),lay,cam(-950+1600*ease(t),2250,1400,-200)),(900,2300)
def s_mission(f,t):   # L15 "Mission accomplished": Louis smug, slow push into the mirrors
    lay=[ch(LOUIS, st("smug","smirk","chest","down",f,bob=S.breathe(f,3,14)), 0,0,1200,1.0)]
    return comp(view(MIRR(),1.05,0.55,0.55),lay,cam(40,2380,1200,-300+400*ease(t))),(800,2400)
def s_again(f,t):     # L16 two months later: the beast is back, howling on the ridge; slow tilt down out of the fog
    lay=[B(200,1700,f,"howl",0.9,1.6,flip=True)]
    return comp(view(FOGS(),1.0,0.6,0.35+0.12*ease(t)),lay,cam(0,2150-250*ease(t),1700,-400),under=lambda im: ridge(im,2050-250*ease(t)),shad=False),(700,2150)
def paper(img, t):
    d=ImageDraw.Draw(img); x0=int(140+(1-ease(min(1,t*2.5),"out"))*1400); y0=560
    pw,ph=1160,1050
    pap=Image.new('RGB',(pw,ph),(234,224,196)); pd=ImageDraw.Draw(pap)
    F1=ImageFont.truetype('/root/.fonts/Luckiest.ttf',92); F2=ImageFont.truetype('/root/.fonts/Luckiest.ttf',140)
    pd.text((pw/2,80),"COURRIER D'AVIGNON",font=F1,fill=(40,30,24),anchor='mm'); pd.line([(60,140),(pw-60,140)],fill=(40,30,24),width=6)
    pd.text((pw/2,300),"THE BEAST",font=F2,fill=(150,30,26),anchor='mm'); pd.text((pw/2,450),"IS BACK!",font=F2,fill=(150,30,26),anchor='mm')
    for k in range(9): pd.line([(80,560+k*48),(pw-80-(k%3)*90,560+k*48)],fill=(120,110,96),width=12)
    pap=pap.rotate(-4,expand=True,fillcolor=(0,0,0)); m=pap.convert('L').point(lambda v:255 if v>8 else 0)
    img.paste(pap,(x0,y0),m); return img
def s_papers(f,t):    # L17a newspaper slides into the lens over a laughing European square
    lay=[ch(GENT, st("smug","wide" if (f//5)%2 else "talk","chest","down",f,bob=4*math.sin(f*0.9)), -350,0,1700,1.0), ch(GENT2, st("smug","wide" if (f//4)%2 else "talk","chest","down",f,flip=True,bob=4*math.sin(f*1.1)), 350,0,1700,1.0)]
    return comp(view(CITY(),1.0,0.5,0.55),lay,cam(0,2250,1700,-100),fgfn=lambda im: paper(im,t)),(400,1700)
def s_chastel(f,t):   # L18a 1767: Jean Chastel steps out of the forest, musket ready; low push
    lay=[ch(CHASTEL, st("smug","closed","hold","down",f,walk=S.walk(f,0,2.0) if t<0.6 else 0), -500+500*ease(min(1,t*1.6)),0,1200,1.0)]
    return comp(view(FOGT(),1.0,0.5,0.55),lay,cam(-120,2380,1200,-250+250*t),under=lambda im: ground(im,2200,(30,36,24))),(800,2400)
def s_aim(f,t):       # L18b over-the-shoulder: Chastel aims at the beast across the meadow ... BANG
    lay=[ch(CHASTEL, st("anger","closed","point","down",f), -650,0,700,1.0), B(700,2600,f,"lunge" if t<0.8 else "dead",0.8,1.5,flip=True,sp=0.4)]
    im=comp(view(MEAD(),1.0,0.55,0.55),lay,cam(-150,2500,700,-120+80*t))
    if t>0.72: im=flash(im,900,1200,240,max(0,1-(t-0.72)*6))
    return im,(1200,2400)
def s_over(f,t):      # L19 "And it's over": the beast lies still, slow crane up and away
    lay=[B(-100,1500,0,"dead",0,1.5,sp=0.0), ch(CHASTEL, st("smug","closed","hold","down",f,gaze=(-1,0.4),flip=True), 1100,0,1700,1.0)]
    return comp(view(MEAD(),1.0,0.5,0.6+0.06*t),lay,cam(100,2250-150*ease(t),1500,-100-350*ease(t))),(1200,2400)
def s_shock(f,t):     # L20a Louis hears the news: shock, whip-in
    lay=[ch(LOUIS, st("shock","o","chest","down",f,bob=S.breathe(f,3,6)), 0,0,1200,1.0)]
    return comp(view(MIRR(),1.0,0.5,0.55),lay,cam(30,2380,1200,-450+700*ease(min(1,t*2.2),"out"))),(700,2400)
def s_villager(f,t):  # L20b Chastel proud beside the beast he brought down, slow push to finish
    lay=[ch(CHASTEL, st("smug","smirk","hold","down",f,bob=S.breathe(f,3,14)), 420,0,1250,1.0), B(-1000,1500,0,"dead",0,1.3,sp=0.0)]
    return comp(view(MEAD(),1.0,0.35+0.3*ease(t),0.6),lay,cam(-1000+1420*ease(t),2300,1250,-350+300*ease(t))),(900,2400)
SHOTS=[(0,s_hook),(a(1),s_army),(a(2),s_france),(a(3),s_stalk),(a(3)+48,s_victim),(a(4),s_jaws),(a(4)+40,s_size),(a(5),s_order),(a(6),s_duhamel),
       (a(7),s_ladies),(a(8),s_bait),(a(9),s_tiktok),(a(10),s_notfooled),(a(11),s_hunter),(a(12),s_fails),(a(13),s_gunbearer),(a(14),s_boom),
       (a(14)+40,s_stuffed),(a(15),s_mission),(a(16),s_again),(a(17),s_papers),(a(18),s_chastel),(a(18)+60,s_aim),(a(19),s_over),(a(20),s_shock),(a(20)+50,s_villager)]
EYE=(758,1679)
def dive(im,k):
    z=1+28*ease(k,'in'); e=ease(min(1,k*1.4))
    cx=W/2+(EYE[0]-W/2)*e; cy=H/2+(EYE[1]-H/2)*e
    w,h=W/z,H/z; x0=min(max(0,cx-w/2),W-w); y0=min(max(0,cy-h/2),H-h)
    return im.transform((W,H),Image.EXTENT,(x0,y0,x0+w,y0+h),Image.BILINEAR)
_mission=s_mission; _again=s_again
def s_mission(f,t):   # push in, then DIVE into Louis's eye: his memory of the beast opens from the pupil
    if t<0.55: return _mission(f,t)
    im,fy=_mission(f,0.55); k=(t-0.55)/0.45
    im=dive(im,k)
    if k>0.6: im=S.iris(im,W*1.6*(1-(k-0.6)/0.4),c=(W/2,H/2))
    return im,(0,H)
def s_again(f,t):     # ...out of the pupil: the beast is back on the ridge
    im,fy=_again(f,t)
    if t<0.3:
        k=t/0.3; im=S.zoom_to(im,W/2,H*0.45,1+3*(1-ease(k,"out"))); im=S.iris(im,W*1.7*ease(k,"out"),c=(W/2,H/2))
    return im,fy
SHOTS=[(a0,{'s_mission':s_mission,'s_again':s_again}.get(fn.__name__,fn)) for a0,fn in SHOTS]
def frame(f):
    for i,(a0,fn) in enumerate(SHOTS):
        b0=SHOTS[i+1][0] if i+1<len(SHOTS) else TOTAL
        if a0<=f<b0: return fn(f,(f-a0)/max(1,b0-a0-1))
    return SHOTS[-1][1](f,1.0)
