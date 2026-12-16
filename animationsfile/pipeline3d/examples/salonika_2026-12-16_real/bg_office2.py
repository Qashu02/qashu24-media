"""Realistic interior plate: Gallieni's Paris HQ office, Sept 1914, daytime.
Oak wainscot, faded damask wallpaper, tall window with overcast daylight + Paris rooftops,
velvet curtains, framed war map with pins, tricolour, desk with lamp and papers,
herringbone parquet, Persian rug, light shafts with dust, soft contact shadows."""
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, zoom
W,H=1440,2560; rng=np.random.default_rng(1914)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def fbm(sh,oct=5,base=8):
    o=np.zeros(sh,np.float32);a=1
    for i in range(oct):
        n=rng.random((base*2**i+2,base*2**i*sh[1]//sh[0]+2)).astype(np.float32)
        o+=a*zoom(n,(sh[0]/n.shape[0],sh[1]/n.shape[1]),order=3)[:sh[0],:sh[1]];a*=.5
    return (o-o.min())/(o.max()-o.min())
def C(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)],np.float32)
def layer(fn,blur=0):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); fn(ImageDraw.Draw(L))
    if blur: L=L.filter(ImageFilter.GaussianBlur(blur))
    a=np.asarray(L).astype(np.float32)/255; return a[...,:3],a[...,3:]
def over(img,rgb,a): return img*(1-a)+rgb*a
HZ=1280; BASE=1590; WAIN=1220
tex=fbm((H,W),6,20)[...,None]
# --- wallpaper: faded olive damask
img=C('#5a5a42')*(.85+.25*tex)
dam=(np.sin(xx/38)*np.sin(yy/52)+np.sin((xx+yy)/60))*.5
img=img*(1+.05*dam[...,None])
# --- oak wainscot with raised panels
def wains(d):
    d.rectangle([0,WAIN,W,BASE],fill=(62,38,22,255)); d.rectangle([0,WAIN-26,W,WAIN],fill=(78,50,30,255))
    for x in range(-40,W,260):
        d.rectangle([x+24,WAIN+40,x+236,BASE-70],fill=(70,44,26,255),outline=(44,26,14,255),width=5)
    d.rectangle([0,BASE-40,W,BASE],fill=(40,24,12,255))
rgb,a=layer(wains,.7); grain=fbm((H,W),4,6)[...,None]; rgb=rgb*(.85+.3*grain)*(1+.06*np.sin(xx/7+grain[...,0]*20)[...,None]); img=over(img,rgb,a)
# --- tall window (left): overcast sky + soft Paris rooftops outside
wx0,wx1,wy0,wy1=60,560,180,1380
win=(xx>=wx0)&(xx<=wx1)&(yy>=wy0)&(yy<=wy1)
out=C('#dfe2e4')*(1-(yy-wy0)/(wy1-wy0)*.18)[...,None]
def roofs(d):
    x=wx0-20
    while x<wx1:
        w=rng.uniform(90,150); top=rng.uniform(820,980); d.rectangle([x,top,x+w,wy1],fill=(176,174,170,255)); d.polygon([(x,top),(x+w,top),(x+w-20,top-60),(x+20,top-60)],fill=(150,152,158,255))
        for k in range(int(w//40)): d.rectangle([x+10+k*40,top+40,x+26+k*40,top+70],fill=(140,138,136,255))
        x+=w
    d.line([(wx0+330,wy1),(wx0+330,600)],fill=(168,170,176,255),width=6)   # distant Eiffel hint
rgb,a=layer(roofs,3); out=over(out,rgb,a)
img=np.where(win[...,None],out,img)
def frame(d):
    d.rectangle([wx0-30,wy0-30,wx1+30,wy1+40],outline=(214,206,190,255),width=30)
    d.line([((wx0+wx1)/2,wy0),((wx0+wx1)/2,wy1)],fill=(214,206,190,255),width=16)
    for y in range(wy0+300,wy1,300): d.line([(wx0,y),(wx1,y)],fill=(214,206,190,255),width=12)
    d.rectangle([wx0-60,wy1+40,wx1+60,wy1+70],fill=(196,188,172,255))
rgb,a=layer(frame,.8); img=over(img,rgb,a)
# --- velvet curtains with folds
for cx0,cx1 in ((0,150),(470,640)):
    m=((xx>=cx0)&(xx<=cx1)&(yy>=120)&(yy<=BASE-20))
    fold=.55+.45*np.sin((xx-cx0)/(cx1-cx0)*np.pi*5+yy/900)**2
    img=np.where(m[...,None],C('#6e1c20')*fold[...,None]*(.9+.15*tex),img)
img[100:130]=C('#8a6a2a')*(.9+.2*tex[100:130])   # brass curtain rod
# --- framed war map with pins, string
def mapd(d):
    x0,y0,x1,y1=780,430,1370,960
    d.rectangle([x0-26,y0-26,x1+26,y1+26],fill=(120,90,40,255)); d.rectangle([x0-8,y0-8,x1+8,y1+8],fill=(170,132,60,255))
    d.rectangle([x0,y0,x1,y1],fill=(222,208,172,255))
    d.polygon([(860,520),(1060,470),(1260,560),(1300,760),(1180,900),(980,920),(850,800),(820,640)],fill=(200,206,160,255),outline=(120,110,90,255))
    d.line([(840,700),(950,680),(1060,720),(1180,690),(1300,720)],fill=(80,110,150,255),width=6)   # the Marne
    d.line([(860,600),(980,610),(1100,580),(1240,620)],fill=(80,110,150,255),width=4)
    for px,py in ((1040,760),(1100,700),(980,690),(1160,650),(1060,640)): d.ellipse([px-9,py-9,px+9,py+9],fill=(170,30,30,255))
    d.line([(1040,760),(1100,700),(1160,650)],fill=(150,30,30,255),width=3)
    for px,py in ((920,560),(1010,540),(1120,530)): d.ellipse([px-9,py-9,px+9,py+9],fill=(30,30,30,255))
rgb,a=layer(mapd,.9); rgb=rgb*(.9+.15*tex); img=over(img,rgb,a)
# --- desk at back right with green banker's lamp + papers
def deskd(d):
    d.rectangle([820,1330,1440,1380],fill=(70,40,20,255)); d.rectangle([840,1380,1440,1600],fill=(56,32,16,255))
    for y in (1410,1480,1550): d.rectangle([880,y,1100,y+50],outline=(36,20,10,255),width=4); d.ellipse([985,y+20,995,y+30],fill=(170,140,70,255))
    d.polygon([(900,1328),(1080,1318),(1100,1332),(920,1340)],fill=(232,224,204,255)); d.polygon([(940,1322),(1100,1306),(1120,1320),(960,1334)],fill=(240,234,216,255))
    d.rectangle([1230,1290,1246,1330],fill=(150,120,50,255)); d.pieslice([1170,1240,1310,1320],180,360,fill=(30,90,50,255)); d.rectangle([1200,1326,1280,1334],fill=(150,120,50,255))
    d.rectangle([1120,1270,1170,1330],fill=(24,24,24,255)); d.ellipse([1110,1255,1180,1275],fill=(24,24,24,255))   # telephone
rgb,a=layer(deskd,.8); rgb=rgb*(.85+.3*tex); img=over(img,rgb,a)
lamp=np.exp(-np.hypot(xx-1240,(yy-1335)*1.6)/120); img+=(lamp*.35)[...,None]*C('#f0d080')
# --- tricolour on a pole (right edge, partly out of frame)
def flag(d):
    d.line([(1400,200),(1400,1600)],fill=(120,90,40,255),width=12)
    for k,c in enumerate(((30,30,30,255),(236,230,214,255),(170,40,44,255)) if 'ger' in sys.argv[1] else ((40,60,130,255),(236,230,214,255),(170,40,44,255))):
        d.polygon([(1250+k*50,260),(1300+k*50,250),(1300+k*50,700),(1250+k*50,720)],fill=c)
rgb,a=layer(flag,1.0); fold=.8+.25*np.sin(xx/18)[...,None]; img=over(img,rgb*fold,a)
# --- herringbone parquet in perspective
fl=yy>=BASE
v=np.maximum(yy-HZ,1); X=(xx-W/2)/v*900; Z=1/v*90000
u=X/60; w=Z/60
hb=((np.floor(u)+np.floor(w))%2==0)
k=np.where(hb,(u%1),(w%1)); plank=np.floor(np.where(hb,w,u)*2)
col=C('#7a4a26')*(.75+.25*((np.sin(plank*12.9898+np.floor(u)*78.2)*43758.5)%1))[...,None]*(.8+.3*np.minimum(np.minimum(k,1-k)/.06,1))[...,None]
img=np.where(fl[...,None],col*(.85+.25*tex),img)
# Persian rug under the characters
rug=fl&(np.abs(X)<1150)&(Z>1700)&(Z<3600)
rp=(np.sin(X/40)*np.sin(Z/40)>0.2)
rugc=np.where(rp[...,None],C('#7a2a22'),C('#5a1e1a'))*(.8+.35*tex)
edge=fl&(np.abs(X)<1150)&(Z>1700)&(Z<3600)&((np.abs(X)>1050)|(Z<1800)|(Z>3500))
rugc=np.where(edge[...,None],C('#b08a4a')*(.8+.3*tex),rugc)
img=np.where(rug[...,None],rugc,img)
# --- daylight: window patch on the floor + shafts with dust
patch=np.zeros((H,W),np.float32); P=Image.new('L',(W,H),0); ImageDraw.Draw(P).polygon([(380,1610),(760,1610),(1340,2300),(640,2300)],fill=255)
patch=gaussian_filter(np.asarray(P).astype(np.float32)/255,30)
img=img*(1+patch[...,None]*.7)+patch[...,None]*C('#f4eee0')*.12
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).polygon([(wx0,wy0),(wx1,wy0),(1340,2300),(380,1610)],fill=255)
shaft=gaussian_filter(np.asarray(sh).astype(np.float32)/255,60)*(.6+.4*fbm((H,W),3,5))
img+=shaft[...,None]*C('#f2ead8')*.16
dust=np.zeros((H,W),np.float32); n=900; px=rng.uniform(80,1300,n); py=rng.uniform(200,2200,n)
for x_,y_ in zip(px.astype(int),py.astype(int)):
    if np.asarray(sh)[y_,x_]>0: dust[y_,x_]=rng.uniform(.4,1)
img+=gaussian_filter(dust,1.3)[...,None]*C("#ffffff")*1.2
# window light on the left wall area
img+=(np.exp(-np.hypot(xx-wx1,(yy-800)*.7)/500)*.18)[...,None]*C('#e8e4dc')*(~win)[...,None]
# --- general room falloff: darker to the right and top, ambient occlusion in corners
img*=(1-.35*np.clip((xx-300)/1300,0,1)*np.clip(1-patch*1.5,0,1))[...,None]
img*=(1-.25*np.exp(-((yy-BASE)/40)**2))[...,None]
img=np.clip(np.nan_to_num(img),0,1)
Image.fromarray((img*255).astype(np.uint8)).save(sys.argv[1])
