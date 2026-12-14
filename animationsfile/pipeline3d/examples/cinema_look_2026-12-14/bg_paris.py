"""Realistic night street plate, Paris 1914: hazy moonlit sky, Eiffel Tower in mist,
Haussmann limestone buildings with zinc mansard roofs, balconies, lit windows and shopfronts,
gas lamps with real light falloff, wet cobblestones with reflections, ground fog."""
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, zoom
W,H=1440,2560; rng=np.random.default_rng(1914)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def fbm(sh,oct=5,base=8):
    o=np.zeros(sh,np.float32);a=1
    for i in range(oct):
        n=rng.random((base*2**i//1+2,base*2**i*sh[1]//sh[0]+2)).astype(np.float32)
        o+=a*zoom(n,(sh[0]/n.shape[0],sh[1]/n.shape[1]),order=3)[:sh[0],:sh[1]];a*=.5
    return (o-o.min())/(o.max()-o.min())
def C(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)],np.float32)
HZ=1000      # horizon / far street level
ST=1440      # near sidewalk line
# --- sky
t=np.clip(yy/HZ,0,1)[...,None]
img=C('#070b16')*(1-t)+C('#2c3650')*t
cl=fbm((H,W),5,4); img+= (np.clip(cl-.45,0,1)*.35)[...,None]*C('#5a6684')*(yy<HZ)[...,None]*(t**.8)
mx,my=300,250   # moon behind thin cloud
r=np.hypot(xx-mx,yy-my); img+= (np.exp(-r/260)*.35)[...,None]*C('#c8cce0'); img=np.where((r<46)[...,None], C('#e8e6d8')*.9+img*.1, img)
def layer(draw_fn,blur=0):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); draw_fn(d)
    if blur: L=L.filter(ImageFilter.GaussianBlur(blur))
    a=np.asarray(L).astype(np.float32)/255; return a[...,:3],a[...,3:]
def over(img,rgb,a): return img*(1-a)+rgb*a
# --- Eiffel Tower far right in mist
def eiffel(d):
    cx,base,top=1120,HZ-10,260; col=(40,46,66,150)
    for s in (-1,1):
        d.polygon([(cx+s*150,base),(cx+s*110,base),(cx+s*14,top+120),(cx+s*22,top+120)],fill=col)
    d.polygon([(cx-6,top),(cx+6,top),(cx+14,top+160),(cx-14,top+160)],fill=col)
    for y,w in ((base-260,92),(base-560,52)): d.rectangle([cx-w,y,cx+w,y+16],fill=col)
    d.arc([cx-110,base-210,cx+110,base+30],180,360,fill=col,width=10)
    for y in range(top+170,base,26):
        w=14+(y-top)*.135; d.line([(cx-w,y),(cx+w,y+26)],fill=(40,46,66,70),width=2); d.line([(cx+w,y),(cx-w,y+26)],fill=(40,46,66,70),width=2)
rgb,a=layer(eiffel,1.2); img=over(img,rgb,a)
# --- haze
img=over(img,C('#39435c'),(np.exp(-((yy-HZ)/260)**2)*.45)[...,None])
# --- Haussmann row
blds=[];x=-60
while x<W+60:
    w=int(rng.uniform(300,420)); top=int(rng.uniform(560,680)); blds.append((x,w,top)); x+=w+int(rng.uniform(0,6))
lit=[]
def bldg(d):
    for (x,w,top) in blds:
        stone=tuple(int(v) for v in rng.uniform(.92,1.08)*np.array([58,56,62])); roof=(30,36,50)
        d.rectangle([x,top,x+w,ST],fill=stone+(255,))
        d.polygon([(x-6,top),(x+w+6,top),(x+w-30,top-150),(x+30,top-150)],fill=roof+(255,))  # zinc mansard
        for cx_ in (x+40,x+w-70): d.rectangle([cx_,top-215,cx_+34,top-150],fill=(44,40,44,255)); d.rectangle([cx_-4,top-222,cx_+38,top-212],fill=(36,34,38,255))
        n=max(3,w//95); pw=w/n
        for i in range(n):
            wx=x+pw*i+pw*.3; ww=pw*.4
            d.rectangle([wx,top-120,wx+ww,top-40],fill=(22,24,34,255))   # dormers
            if rng.random()<.25: lit.append((wx,top-120,wx+ww,top-40))
            for fl in range(5):
                y0=top+40+fl*120; y1=y0+82
                if y1>ST-230: break
                on=rng.random()<.3
                d.rectangle([wx,y0,wx+ww,y1],fill=(24,26,36,255))
                if on: lit.append((wx,y0,wx+ww,y1))
                if fl in (0,3): d.rectangle([x+6,y1+6,x+w-6,y1+16],fill=(20,20,26,255))  # wrought-iron balcony
            d.rectangle([wx-6,ST-210,wx+ww+6,ST-30],fill=(24,22,26,255))       # shopfront bays
            if rng.random()<.6: lit.append((wx-6,ST-210,wx+ww+6,ST-30))
        d.line([(x+w,top),(x+w,ST)],fill=(30,30,36,255),width=4)
        d.rectangle([x,ST-240,x+w,ST-222],fill=(46,44,48,255))  # cornice over shops
rgb,a=layer(bldg,.8)
tex=fbm((H,W),6,24)[...,None]; rgb=rgb*(.82+.36*tex)
img=over(img,rgb,a)
# lit windows: warm interior gradient + bloom
win=Image.new('L',(W,H),0); dw=ImageDraw.Draw(win)
for (a0,b0,a1,b1) in lit: dw.rectangle([a0+3,b0+3,a1-3,b1-3],fill=int(rng.uniform(150,255)))
wa=np.asarray(win).astype(np.float32)[...,None]/255
warm=C('#f0b060')*(0.7+0.3*fbm((H,W),3,16)[...,None])
img=img*(1-wa*.9)+warm*wa*.95
img+=gaussian_filter(wa[...,0],18)[...,None]*C('#e09a40')*.35
# --- sidewalk + curb
img=np.where(((yy>=ST)&(yy<ST+60))[...,None],C('#3a3a40')*(.85+.3*tex),img)
img=np.where(((yy>=ST+60)&(yy<ST+78))[...,None],C('#5a5a5e'),img)
# --- wet cobblestones (perspective rows)
road=(yy>=ST+78)
v=(yy-(ST+78))/(H-ST-78); rowh=12+v*70
ph=np.cumsum(1/np.maximum(rowh[:,0],1)); rowi=np.floor(ph)[:,None]+0*xx; fr=(ph[:,None]-np.floor(ph)[:,None])
colw=(30+v*120); off=(rowi%2)*colw*.5; cf=((xx+off)/colw)%1
seam=np.minimum(np.minimum(fr,1-fr)/0.08,1)*np.minimum(np.minimum(cf,1-cf)/0.06,1)
stone=np.sin(rowi*12.9898+np.floor((xx+off)/colw)*78.233)*43758.5453%1
cob=C('#24262e')*(.7+.5*stone[...,None])*(.35+.65*seam[...,None])
img=np.where(road[...,None],cob,img)
# --- gas lamps: posts, lanterns, light falloff, wet reflections
lamps=[110,560,1010,1430]
def posts(d):
    for lx in lamps:
        d.rectangle([lx-9,ST-470,lx+9,ST+40],fill=(18,20,22,255)); d.rectangle([lx-20,ST+20,lx+20,ST+50],fill=(18,20,22,255))
        d.polygon([(lx-34,ST-560),(lx+34,ST-560),(lx+24,ST-480),(lx-24,ST-480)],fill=(255,214,140,255))
        d.polygon([(lx-44,ST-560),(lx+44,ST-560),(lx,ST-600)],fill=(18,20,22,255)); d.line([(lx-34,ST-560),(lx-24,ST-480)],fill=(18,20,22,255),width=4); d.line([(lx+34,ST-560),(lx+24,ST-480)],fill=(18,20,22,255),width=4)
rgb,a=layer(posts,.6); img=over(img,rgb,a)
for lx in lamps:
    ly=ST-520; r=np.hypot(xx-lx,(yy-ly)*.9)
    img+= (np.exp(-r/70)*.9+np.exp(-r/300)*.28)[...,None]*C('#ffc070')     # glow + pool on facades
    pool=np.exp(-(((xx-lx)/260)**2+((yy-(ST+120))/90)**2)); img+=(pool*.25)[...,None]*C('#ffb060')*road[...,None]
    refl=np.exp(-((xx-lx)/np.maximum(26+0.05*(yy-ST),8))**2)*np.clip((yy-ST-78)/60,0,1)*np.exp(-(yy-ST)/900)*(.5+.5*fbm((H,W),2,40))
    img+=(refl*.55*road)[...,None]*C('#ffb868')
# shop-window reflections on the wet road
img+=(gaussian_filter((wa[...,0]*(yy>ST-230)*(yy<ST)),(6,3))[::-1,:]*0)[...,None]
# --- ground fog + overall moonlight cool
img=over(img,C('#40485e'),(np.exp(-((yy-(ST+20))/180)**2)*.28*(.6+.4*fbm((H,W),3,6)))[...,None])
img=np.clip(np.nan_to_num(img),0,1)
Image.fromarray((img*255).astype(np.uint8)).save(sys.argv[1])
