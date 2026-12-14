"""Beast of Gevaudan v3: a NEW camera angle + a NEW photo every ~2 s (no sliding plates), characters talk to each
other with lip-sync (shot / reverse shot), white sticker outline on every character, redrawn wolf."""
import sys, math, os, json
sys.path.insert(0,'/home/claude/beast3'); sys.path.insert(1,'/home/claude/look'); sys.path.insert(2,'/home/claude/taxi'); sys.path.insert(3,'/home/claude/work')
from cast_beast import *
from beast2 import beast_layer
import shots_x as S, engine
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance, ImageFont, ImageChops
W,H=1440,2560; U='/home/claude/beast3/u/'; FPS=30
LN=json.load(open('/home/claude/beast3/lines.json')); ENV=json.load(open('/home/claude/beast3/env.json'))
TOTAL=int(np.ceil((LN[-1][1]+0.8)*FPS))
st=S.st; ch=S.ch
def ease(t,k="io"):
    t=min(1,max(0,t)); return t*t*(3-2*t) if k=="io" else (1-(1-t)**3 if k=="out" else t**3)
def talk(who,f,rest="closed"):
    e=ENV.get(who); v=e[f] if e and f<len(e) else 0
    if v<0.12: return rest
    ph=(f//3)%3
    return ["wide","talk","o"][ph] if v>0.6 else ["talk","closed","talk"][ph]
PL={}
def plate(name, box, blur=2.5, bright=1.0, flip=False):
    k=(name,box,blur,bright,flip)
    if k in PL: return PL[k]
    p=f'/home/claude/beast3/plates/{name}_{abs(hash(k))%10**8}.png'; os.makedirs('/home/claude/beast3/plates',exist_ok=True)
    if not os.path.exists(p):
        im=Image.open(U+name+'.jpg').convert('RGB'); bx=box or (0,0,im.width,im.height)
        x0,y0,x1,y1=bx; w=x1-x0; h=y1-y0
        if w/h>W/H: nw=h*W/H; x0+= (w-nw)/2; x1=x0+nw
        else: nh=w*H/W; y0+=(h-nh)/2; y1=y0+nh
        im=im.crop((int(x0),int(y0),int(x1),int(y1))).resize((int(W*1.12),int(H*1.12)),Image.LANCZOS)
        if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
        if blur: im=im.filter(ImageFilter.GaussianBlur(blur))
        if bright!=1: im=ImageEnhance.Brightness(im).enhance(bright)
        im.save(p)
    PL[k]=Image.open(p); return PL[k]
def bg(name, box=None, t=0.0, push=0.06, cx=0.5, cy=0.5, **kw):
    """fixed angle on a photo with only a gentle push-in over the shot (no sliding)"""
    pl=plate(name,box,**kw); z=1.0+push*ease(t)
    w=W*1.12/1.12/z*1.0; w=W/z; h=H/z
    sx=pl.width/ (W*1.12); X=(pl.width-w*1.12*sx)/2; 
    ww=pl.width/1.12/z; hh=pl.height/1.12/z
    x0=(pl.width-ww)*cx; y0=(pl.height-hh)*cy
    return pl.crop((int(x0),int(y0),int(x0+ww),int(y0+hh))).resize((W,H),Image.BICUBIC)
def cam(x, feet_y, z, cz, roll=0.0): return S.C(x, -(feet_y-H/2)*(z-cz)/engine.F, cz, 1.0, roll)
def outline(fg, px=9):
    a=fg.getchannel('A'); d=a.filter(ImageFilter.MaxFilter(2*px+1)).filter(ImageFilter.GaussianBlur(1.2))
    o=Image.new('RGBA',fg.size,(250,248,240,0)); o.putalpha(d); o.alpha_composite(fg); return o
def shadows(img, lay, c):
    sh=Image.new('L',img.size,0); d=ImageDraw.Draw(sh)
    for L in lay:
        dz=L['z']-c['z']
        if dz<=30: continue
        k=engine.F/dz; x=((L['x'] if 'char' in L else L.get('dx',0))-c['x'])*k+W/2; y=(0-c['y'])*k+H/2
        w=(170*L.get('s',1) if 'char' in L else 900*L.get('g',1.5))*k
        if y<H+50: d.ellipse([x-w,y-w*.14,x+w,y+w*.12],fill=165)
    return Image.composite(Image.new('RGBA',img.size,(24,20,16,255)),img,sh.filter(ImageFilter.GaussianBlur(16)))
def comp(bgimg, lay, c, shad=True, fx=None):
    bgimg=bgimg.convert('RGBA')
    if shad: bgimg=shadows(bgimg,lay,c)
    fg=engine.render(lay,c,bg=(0,0,0,0))
    rgb=ImageEnhance.Color(fg.convert('RGB')).enhance(0.9); al=fg.getchannel('A'); fg=rgb.convert('RGBA'); fg.putalpha(al)
    bgimg.alpha_composite(outline(fg)); out=bgimg.convert('RGB')
    return fx(out) if fx else out
def B(x,z,f,pose="walk",jaw=0.0,g=1.5,flip=False,sp=0.35): return beast_layer('b',x,z,f*sp,pose,jaw,g,flip)
def flash(img, x, y, r=260, amt=1.0):
    fl=Image.new('L',img.size,0); ImageDraw.Draw(fl).ellipse([x-r,y-r,x+r,y+r],fill=int(255*max(0,min(1,amt)))); fl=fl.filter(ImageFilter.GaussianBlur(r*0.4))
    return ImageEnhance.Brightness(Image.composite(Image.new('RGB',img.size,(255,236,180)),img,fl)).enhance(1+0.25*max(0,amt))
def ridge(y):
    def f(im):
        d=ImageDraw.Draw(im); d.polygon([(0,y+120),(W*0.3,y+10),(W*0.55,y-20),(W*0.8,y+40),(W,y+150),(W,H),(0,H)],fill=(22,24,22)); return im
    return f
def CU(x, head_z, cz, hy=-930): return S.C(x, hy, cz, 1.0)        # close-up camera at head height
# ---------------------------------------------------------------- shots: (start_sec, fn)
def s01(f,t):  # LOW ANGLE: beast howls on a foggy ridge
    lay=[B(-150,1500,f,"howl",0.9,1.6)]
    im=comp(bg('fogslope',(0,300,2000,3000),t,cy=0.35),lay,cam(0,2250,1500,-500+120*t),shad=False)
    return ridge(2180)(im)
def s02(f,t):  # WIDE: dragoons flee across a misty field, the beast bursting out of the fog behind
    lay=[ch(c, st("shock","wide","up2","raise",f,off=k*7,walk=S.walk(f,k,1.3),flip=True), -200-k*330+t*-250,0,1500+k*80,1.0) for k,c in enumerate((DRAGOON,DRAG2,DRAG3))]
    lay.append(B(1100+t*-300,2200,f,"lunge",0.9,1.4,flip=True,sp=0.6))
    return comp(bg('mistfield',None,t),lay,cam(0,2250,1500,-300))
def s03(f,t):  # ESTABLISHING: Versailles, the King small in the courtyard
    lay=[ch(LOUIS, st("smug","closed","chest","down",f), 0,0,1600,1.0)]
    return comp(bg('versailles',(1050,650,2000,2339),t,push=0.08,blur=1.5),lay,cam(0,2250,1600,-700))
def s04(f,t):  # SIDE TRACK (beast moves, camera fixed): it stalks through a dark pine forest
    lay=[B(-1300+1100*t,1800,f,"crouch",0.3,1.5,sp=0.3)]
    return comp(bg('forest_dark',None,t,bright=0.9),lay,cam(0,2250,1800,0))
def s05(f,t):  # MEDIUM: a village woman freezes and looks back
    lay=[ch(PEASANT, st("shock","o","chest","down",f,gaze=(-1,0),flip=True), 120,0,1150,1.0)]
    return comp(bg('nightstreet',None,t,bright=1.1),lay,cam(80,2450,1150,-100))
def s06(f,t):  # EXTREME CLOSE-UP: the jaws
    lay=[B(-1500,1300,f,"lunge",0.5+0.5*ease(t),1.5)]
    return comp(bg('fogtrees',None,t,cy=0.2,blur=5),lay,S.C(300,-1800,-150+200*t,1.0),shad=False)
def s07(f,t):  # LOW ANGLE SIZE SHOT: towering beast over a tiny dragoon
    lay=[ch(DRAGOON, st("shock","closed","hold","down",f,gaze=(-1,-0.6),flip=True), 850,0,1350,1.0), B(-350,1650,f,"walk",0,1.8,sp=0.0)]
    return comp(bg('mistforest',None,t,cy=0.6),lay,cam(250,2500,1500,-450))
def s08(f,t):  # MEDIUM CLOSE-UP: Louis in his bedroom: "Send my soldiers!"
    lay=[ch(LOUIS, st("anger",talk("L",f),"point","down",f,bob=S.breathe(f,3,9)), 0,0,1150,1.0)]
    return comp(bg('redroom',None,t,blur=3.5),lay,CU(150,1150,250+60*t,-1000),shad=False)
def s09(f,t):  # WIDE: Duhamel in front of his dragoons in the village
    lay=[ch(c, st("worry","closed","hold","down",f,off=k*9), -650+k*520,0,2000,1.0) for k,c in enumerate((DRAG2,DRAG3,DRAGOON))]
    lay.append(ch(DUHAMEL, st("smug","smirk","up2","down",f,gaze=(1,-0.2)), -60,0,1150,1.0))
    return comp(bg('village',None,t,cy=0.6),lay,cam(-20,2400,1150,-150))
def s10(f,t):  # CLOSE-UP (over his men): Duhamel: "Men... put on the dresses."
    lay=[ch(DUHAMEL, st("smug",talk("D",f,"smirk"),"up2","down",f,gaze=(1,0)), -80,0,1150,1.0)]
    return comp(bg('square',(0,0,2000,2600),t,blur=4),lay,CU(-60,1150,450,-1000),shad=False)
def s11(f,t):  # REVERSE CLOSE-UP: the dragoon: "Sir... are you serious?"
    lay=[ch(DRAG2, st("shock",talk("S",f),"chest","down",f,gaze=(-1,0),flip=True), 80,0,1150,1.0)]
    return comp(bg('village',None,t,cx=0.2,cy=0.3,blur=5),lay,CU(60,1150,480,-1000),shad=False)
def s12(f,t):  # HIGH WIDE: three moustached 'peasant women' standing in the field
    lay=[ch(c, st(e,"closed","chest" if k==1 else "down","down",f,off=k*11,gaze=(1,0)), -560+k*560,0,1400,1.0) for k,(c,e) in enumerate(((LADY1,"worry"),(LADY2,"smug"),(LADY3,"shock")))]
    return comp(bg('meadow',None,t,cy=0.7),lay,cam(0,2150,1400,-300))
def s13(f,t):  # SNAP CLOSE-UP: moustache in a bonnet ("As bait!")
    lay=[ch(LADY1, st("worry","closed","down","down",f,gaze=(1,0.2)), 0,0,1200,1.0)]
    return comp(bg('meadow',None,t,cx=0.8,cy=0.4,blur=6),lay,S.C(60,-1080,300+250*ease(min(1,t*3),"out"),1.0),shad=False)
def s14(f,t):  # DUTCH ANGLE: the 'lady' poses and waves for the camera
    lay=[ch(LADY2, st("smug","smirk","wave","down",f,gaze=(-1,-0.1),flip=True), 100,0,1250,1.0)]
    return comp(bg('forest_lawn',None,t),lay,cam(0,2400,1250,-100,roll=-7))
def s15(f,t):  # CLOSE-UP: the beast, unimpressed, watching from the trees
    lay=[B(-850,1500,f,"crouch",0.0,1.5,sp=0.0)]
    return comp(bg('forest_dark',None,t,cx=0.7,cy=0.35,blur=4),lay,S.C(250,-1500,-150+250*t,1.0),shad=False)
def s16(f,t):  # TWO-SHOT: Louis hands the job to his gun-bearer Antoine (gold hall)
    lay=[ch(LOUIS, st("smug","closed","point","down",f), -420,0,1350,1.0), ch(ANTOINE, st("smug","closed","hold","down",f,gaze=(-1,0),flip=True), 480,0,1350,1.0)]
    return comp(bg('goldhall',None,t,cy=0.6),lay,cam(0,2350,1350,-150))
def s17(f,t):  # OVER-THE-SHOULDER: Antoine fires, the wolf drops
    lay=[ch(ANTOINE, st("anger","closed","point","down",f), -700,0,900,1.0), B(800,2400,f,"walk" if t<0.4 else "dead",0,1.0,sp=0.0)]
    im=comp(bg('mistforest',None,t,cy=0.55),lay,cam(-150,2450,900,-100))
    return flash(im,960,1350,220,1-abs(t-0.3)*7) if 0.18<t<0.45 else im
def s18(f,t):  # WIDE: the stuffed wolf shown off in the Versailles courtyard
    lay=[B(-150,1700,0,"walk",0,1.0,sp=0.0), ch(GENT, st("smug","closed","chest","down",f), -950,0,1450,1.0), ch(GENT2, st("smug","closed","chest","down",f,flip=True), 850,0,1450,1.0)]
    return comp(bg('courtyard',(710,500,2000,2793),t,blur=3),lay,cam(0,2250,1450,-250))
def s19(f,t):  # CLOSE-UP: Antoine: "Your Majesty, the beast is dead!"
    lay=[ch(ANTOINE, st("smug",talk("A",f),"hold","down",f,gaze=(-1,0),flip=True), 60,0,1150,1.0)]
    return comp(bg('mirrors',None,t,cy=0.55,blur=4),lay,CU(40,1150,470,-1000),shad=False)
EYE=[760,1640]
def s20(f,t):  # REVERSE CLOSE-UP: Louis: "Magnificent!" ... then the camera dives into his eye
    lay=[ch(LOUIS, st("smug",talk("L",f,"smirk"),"chest","down",f), 0,0,1150,1.0)]
    k=max(0,(t-0.5)/0.5); tt=min(t,0.5)
    im=comp(bg('goldhall',None,tt,cx=0.3,cy=0.5,blur=4),lay,CU(60,1150,300,-1000),shad=False)
    if k>0:
        z=1+28*ease(k,"in"); e=ease(min(1,k*1.4)); cx=W/2+(EYE[0]-W/2)*e; cy=H/2+(EYE[1]-H/2)*e
        w,h=W/z,H/z; x0=min(max(0,cx-w/2),W-w); y0=min(max(0,cy-h/2),H-h)
        im=im.transform((W,H),Image.EXTENT,(x0,y0,x0+w,y0+h),Image.BILINEAR)
        if k>0.6: im=S.iris(im,W*1.6*(1-(k-0.6)/0.4),c=(W/2,H/2))
    return im
def s21(f,t):  # ...out of the pupil: two months later, the beast howls again (different ridge)
    lay=[B(200,1700,f,"howl",0.9,1.6,flip=True)]
    im=ridge(2050)(comp(bg('fogslope',(0,0,2000,2400),t,cx=0.8,cy=0.3),lay,cam(0,2150,1700,-400),shad=False))
    if t<0.3:
        k=t/0.3; im=S.zoom_to(im,W/2,H*0.45,1+3*(1-ease(k,"out"))); im=S.iris(im,W*1.7*ease(k,"out"),c=(W/2,H/2))
    return im
def paper(t):
    def f(img):
        x0=int(140+(1-ease(min(1,t*2.5),"out"))*1400); pw,ph=1160,980
        pap=Image.new('RGB',(pw,ph),(234,224,196)); pd=ImageDraw.Draw(pap)
        F1=ImageFont.truetype('/root/.fonts/Luckiest.ttf',92); F2=ImageFont.truetype('/root/.fonts/Luckiest.ttf',140)
        pd.text((pw/2,80),"COURRIER D'AVIGNON",font=F1,fill=(40,30,24),anchor='mm'); pd.line([(60,140),(pw-60,140)],fill=(40,30,24),width=6)
        pd.text((pw/2,300),"THE BEAST",font=F2,fill=(150,30,26),anchor='mm'); pd.text((pw/2,450),"IS BACK!",font=F2,fill=(150,30,26),anchor='mm')
        for k in range(8): pd.line([(80,560+k*48),(pw-80-(k%3)*90,560+k*48)],fill=(120,110,96),width=12)
        pap=pap.rotate(-4,expand=True,fillcolor=(0,0,0)); m=pap.convert('L').point(lambda v:255 if v>8 else 0)
        img.paste(pap,(x0,300),m); return img
    return f
def s22(f,t):  # MEDIUM: an English gentleman laughs at the King over the newspaper
    lay=[ch(GENT2, st("smug",talk("G",f,"smirk"),"chest","down",f,bob=3*math.sin(f*0.9),flip=True), 300,0,1300,1.0), ch(GENT, st("smug","wide" if (f//5)%2 else "talk","chest","down",f,bob=3*math.sin(f*1.1)), -420,0,1450,1.0)]
    return comp(bg('square',(0,0,2000,2700),t,blur=3),lay,cam(0,2750,1300,-200),fx=paper(t) if t<0.45 else None)
def s23(f,t):  # LOW HERO ANGLE: 1767, Jean Chastel in the forest
    lay=[ch(CHASTEL, st("smug","closed","hold","down",f,bob=S.breathe(f,3,12)), 0,0,1150,1.0)]
    return comp(bg('forest_lawn',None,t,cy=0.4),lay,cam(-40,2500,1150,-200))
def s24(f,t):  # OVER-THE-SHOULDER: he aims at the charging beast... BANG
    lay=[ch(CHASTEL, st("anger","closed","point","down",f), -700,0,700,1.0), B(700,2600,f,"lunge" if t<0.82 else "dead",0.9,1.5,flip=True,sp=0.5)]
    im=comp(bg('mistfield',None,t,cx=0.3),lay,cam(-150,2500,700,-120))
    return flash(im,820,1250,240,1-(t-0.8)*6) if t>0.8 else im
def s25(f,t):  # CLOSE-UP: Chastel: "Got him."
    lay=[ch(CHASTEL, st("smug",talk("C",f,"smirk"),"hold","down",f), 40,0,1150,1.0)]
    return comp(bg('lamppath',None,t,blur=5,bright=1.2),lay,CU(40,1150,430,-960),shad=False)
def s26(f,t):  # CLOSE-UP: Louis, shocked, in his bedroom
    lay=[ch(LOUIS, st("shock","o","chest","down",f,bob=S.breathe(f,3,6)), 0,0,1150,1.0)]
    return comp(bg('redroom',None,t,cx=0.2,blur=4),lay,CU(60,1150,350+150*ease(min(1,t*2),"out"),-1000),shad=False)
def s27(f,t):  # WIDE: the villager beside the beast he brought down
    lay=[ch(CHASTEL, st("smug","smirk","hold","down",f,bob=S.breathe(f,3,14)), 520,0,1250,1.0), B(-700,1500,0,"dead",0,1.3,sp=0.0)]
    return comp(bg('mistfield',None,t,cx=0.7),lay,cam(80,2350,1250,-350))
T=lambda i: LN[i][0]
CUT=[(0,s01),(2.42,s02),(3.75,s03),(6.0,s04),(7.65,s05),(9.2,s06),(10.6,s07),(12.0,s08),(14.4,s09),(16.5,s10),(18.25,s11),
     (19.5,s12),(21.0,s13),(22.45,s14),(25.0,s15),(26.4,s16),(28.25,s17),(29.6,s18),(30.85,s19),(32.75,s20),(34.4,s21),
     (37.15,s22),(40.1,s23),(42.2,s24),(44.3,s25),(45.3,s26),(46.9,s27)]
SHOTS=[(int(round(a*FPS)),fn) for a,fn in CUT]
def frame(f):
    for i,(a0,fn) in enumerate(SHOTS):
        b0=SHOTS[i+1][0] if i+1<len(SHOTS) else TOTAL
        if a0<=f<b0: return fn(f,(f-a0)/max(1,b0-a0-1)), (0,H)
    return SHOTS[-1][1](f,1.0),(0,H)
