"""Realistic painted landscape plates (numpy) for the Macedonian front / Salonika, as parallax layers."""
import numpy as np, os, sys
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, zoom
sys.path.insert(0,'/home/claude/work')
OUT='/home/claude/train/plates'
F=1000.0
def C(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)],np.float32)
def fbm(sh,oct=5,base=6,seed=0):
    rng=np.random.default_rng(seed); o=np.zeros(sh,np.float32);a=1
    for i in range(oct):
        n=rng.random((int(base*2**i)+2,int(base*2**i*sh[1]/sh[0])+2)).astype(np.float32)
        o+=a*zoom(n,(sh[0]/n.shape[0],sh[1]/n.shape[1]),order=3)[:sh[0],:sh[1]];a*=.5
    return (o-o.min())/(o.max()-o.min()+1e-9)
def fbm1(n,oct=6,base=4,seed=0):
    rng=np.random.default_rng(seed); o=np.zeros(n,np.float32);a=1
    for i in range(oct):
        k=int(base*2**i)+2; v=rng.random(k).astype(np.float32); o+=a*np.interp(np.linspace(0,k-1,n),np.arange(k),v); a*=.5
    return (o-o.min())/(o.max()-o.min())
PAL=dict(
 day=dict(top='#3a6aa8',hor='#e8e2d0',sun=(0.25,0.18,'#fff2d0'),mtn='#7a7f98',mtn2='#5e6378',snow='#eef0f4',hill='#a89a62',hill2='#6f7a3e',ground='#b39a68',ground2='#7a7040',light=1.0,cloud='#f6f2ea'),
 dawn=dict(top='#46557e',hor='#f2c49a',sun=(0.72,0.40,'#ffd8a0'),mtn='#6a6688',mtn2='#4a4866',snow='#f4dcd0',hill='#8a7a58',hill2='#5a5a3a',ground='#9a8462',ground2='#5e5438',light=0.85,cloud='#f0c8b0'),
 dusk=dict(top='#2e2a58',hor='#f0a060',sun=(0.22,0.36,'#ffc070'),mtn='#5e4a70',mtn2='#40345a',snow='#f2c8b8',hill='#8a6a48',hill2='#55482e',ground='#8a6e4e',ground2='#54442e',light=0.8,cloud='#f4b088'),
)
def save(key,rgb,a=None):
    if a is None: a=np.ones(rgb.shape[:2]+(1,),np.float32)
    im=np.concatenate([np.clip(rgb,0,1),np.clip(a,0,1)],2)
    p=f'{OUT}/{key}.png'; Image.fromarray((im*255).astype(np.uint8),'RGBA').save(p); return p
def lay(key,box,z,res,fn):
    x0,y0,w,h=box; rs=F/z*res; pw,ph=int(w*rs),int(h*rs); p=f'{OUT}/{key}.png'
    if not os.path.exists(p): fn(p,pw,ph,x0,y0,rs)
    return dict(path=p,x0=x0,y0=y0,rs=rs,z=z)
def sky(pal,key):
    P=PAL[pal]
    def fn(p,pw,ph,x0,y0,rs):
        yy,xx=np.mgrid[0:ph,0:pw].astype(np.float32); hy=(0-y0)*rs   # horizon (y=0) row
        t=np.clip(yy/hy,0,1)[...,None]**1.4
        img=C(P['top'])*(1-t)+C(P['hor'])*t
        sx,sy,sc=P['sun']; r=np.hypot(xx-pw*sx,yy-hy*(0.35+sy))
        img+=(np.exp(-r/(pw*0.08))*0.55+np.exp(-r/(pw*0.02))*0.6)[...,None]*C(sc)
        cl=fbm((ph,pw),6,3,seed=hash(key)%999); cl2=fbm((ph,pw),5,6,seed=7)
        m=np.clip((cl*0.7+cl2*0.3-0.52)*3.2,0,1)*np.clip(yy/hy*1.4,0,1)*(yy<hy)
        lit=np.clip(1-(np.roll(cl,6,0)-cl)*6,0.5,1.2)
        img=img*(1-m[...,None]*0.75)+(C(P['cloud'])*lit[...,None]*0.95)*(m[...,None]*0.75)
        save(key,gaussian_filter(img,(1.5,1.5,0)),None) if False else Image.fromarray((np.clip(gaussian_filter(img,(1.5,1.5,0)),0,1)*255).astype(np.uint8)).convert('RGBA').save(p)
    return lay(key,(-9000,-22000,18000,40000),9000,0.5,fn)
def mountains(pal,key):
    P=PAL[pal]
    def fn(p,pw,ph,x0,y0,rs):
        yy,xx=np.mgrid[0:ph,0:pw].astype(np.float32); img=np.zeros((ph,pw,3),np.float32); A=np.zeros((ph,pw),np.float32)
        tex=fbm((ph,pw),6,8,seed=3)
        for k,(amp,base,col,haze,sd) in enumerate(((3300,400,P['mtn'],0.45,11),(2300,300,P['mtn2'],0.2,12))):
            ridge=fbm1(pw,7,3,seed=sd); ridge=ridge**1.6
            top=(base-amp*ridge - y0)*rs     # row of the ridge
            inside=yy>=top[None,:]
            slope=np.gradient(top)[None,:]
            shade=np.clip(0.85-slope*0.08+0.25*(tex-0.5),0.45,1.2)[...,None]
            c=C(col)*shade
            sn=(yy<top[None,:]+(amp*0.22*ridge[None,:]*rs)*(0.6+0.8*tex))&(ridge[None,:]>0.45)
            c=np.where(sn[...,None],C(P['snow'])*np.clip(shade*1.05,0.6,1.1),c)
            c=c*(1-haze)+C(P['hor'])*haze
            img=np.where(inside[...,None],c,img); A=np.maximum(A,inside.astype(np.float32))
        img=gaussian_filter(img,(1.6,1.6,0)); A=gaussian_filter(A,1.2)
        save(key[:0]+os.path.basename(p)[:-4],img,A[...,None])
    return lay(key,(-8000,-3800,16000,4300),6200,0.7,fn)
def olive_canopy(d,x,y,s,rng):
    for i in range(14):
        dx,dy,r=rng.normal(0,60*s),rng.normal(-260*s,50*s),rng.uniform(40,80)*s
        c=int(rng.uniform(70,110)); d.ellipse([x+dx-r,y+dy-r*0.8,x+dx+r,y+dy+r*0.8],fill=(c-20,c+10,c-45,255))
    d.line([(x,y),(x+10*s,y-200*s)],fill=(70,52,36,255),width=max(2,int(22*s)))
def hills(pal,key,tents=True,trench=True,town=False):
    P=PAL[pal]
    def fn(p,pw,ph,x0,y0,rs):
        yy,xx=np.mgrid[0:ph,0:pw].astype(np.float32)
        ridge=fbm1(pw,6,3,seed=21)
        top=((-650+500*ridge)-y0)*rs
        inside=(yy>=top[None,:]).astype(np.float32)
        tex=fbm((ph,pw),7,10,seed=5); tex2=fbm((ph,pw),5,40,seed=6)
        depth=np.clip((yy-top[None,:])/(ph*0.6),0,1)
        c=C(P['hill'])*(1-tex[...,None]*0.6)+C(P['hill2'])*(tex[...,None]*0.6)
        c=c*(0.8+0.3*tex2[...,None])*(1.08-0.25*depth[...,None])*P['light']
        c=c*0.82+C(P['hor'])*0.18
        L=Image.new('RGBA',(pw,ph),(0,0,0,0)); d=ImageDraw.Draw(L); rng=np.random.default_rng(9)
        if trench:
            pts=[(i, (250-y0)*rs + (-25 if (i//90)%2 else 18)*rs*3) for i in range(0,pw,30)]
            d.line(pts,fill=(70,50,30,255),width=int(60*rs)); d.line([(x,y+8) for x,y in pts],fill=(150,130,90,200),width=int(14*rs))
        if tents:
            for tx in (-4200,-2600,3200,4800):
                X=(tx-x0)*rs; Y=(120-y0)*rs; s=380*rs
                d.polygon([(X-s,Y),(X,Y-1.3*s),(X+s,Y)],fill=(226,220,200,255)); d.polygon([(X,Y-1.3*s),(X+s,Y),(X+0.15*s,Y)],fill=(170,164,146,255))
        for i in range(16):
            x=rng.uniform(0,pw); yb=float(top[int(min(pw-1,x))])+rng.uniform(20,ph*0.35)
            olive_canopy(d,x,yb,rs*rng.uniform(0.8,1.3),rng)
        a=np.asarray(L.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)/255
        img=c*(1-a[...,3:])+a[...,:3]*(0.85+0.3*tex[...,None])*a[...,3:]
        sh=gaussian_filter(a[...,3],6); img=img*(1-0.2*np.roll(sh,int(8),1)[...,None]*(1-a[...,3:]))
        img=gaussian_filter(img,(1.0,1.0,0))
        save(os.path.basename(p)[:-4],img,inside[...,None])
    return lay(key,(-7000,-1300,14000,4300),3200,0.9,fn)
def ground(pal,key,stone=False,z=1250):
    P=PAL[pal]
    def fn(p,pw,ph,x0,y0,rs):
        yy,xx=np.mgrid[0:ph,0:pw].astype(np.float32)
        t1=fbm((ph,pw),7,6,seed=31); t2=fbm((ph,pw),4,60,seed=32); t3=fbm((ph,pw),3,200,seed=33)
        c=C(P['ground'])*(1-t1[...,None]*0.5)+C(P['ground2'])*(t1[...,None]*0.5)
        c=c*(0.78+0.22*t2[...,None])*(0.9+0.15*t3[...,None])
        if stone:
            u=(xx/ (90*rs)); v=(yy/(60*rs)); g=np.minimum(np.abs(u-np.round(u+0.5*(np.floor(v)%2))),np.abs(v-np.round(v)))
            c=np.where(g[...,None]<0.06,c*0.6,c*1.05)
        L=Image.new('RGBA',(pw,ph),(0,0,0,0)); d=ImageDraw.Draw(L); rng=np.random.default_rng(41)
        for i in range(900):
            x=rng.uniform(0,pw); y=rng.uniform(20,ph); s=0.6+y/ph
            if rng.random()<0.6:
                for j in range(4): d.line([(x,y),(x+rng.normal(0,8)*s,y-rng.uniform(15,40)*s)],fill=(90,100,50,200),width=max(1,int(3*s)))
            else:
                r=rng.uniform(4,12)*s; d.ellipse([x-r,y-r*0.6,x+r,y+r*0.6],fill=(150,135,110,230))
        a=np.asarray(L.filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32)/255
        c=c*(1-a[...,3:])+a[...,:3]*a[...,3:]
        yyn=yy/ph; c=c*(1.0-0.2*yyn)[...,None]*P['light']
        c=c*(1-np.exp(-yy/(ph*0.05))[...,None]*0.25)+C(P['hor'])*np.exp(-yy/(ph*0.05))[...,None]*0.25   # haze at the far edge
        save(os.path.basename(p)[:-4],gaussian_filter(c,(0.8,0.8,0)),None)
    return lay(key,(-3600*z/1250,-40,7200*z/1250,2600*z/1250),z,0.8,fn)
def town(key):
    def fn(p,pw,ph,x0,y0,rs):
        P=PAL['day']; yy,xx=np.mgrid[0:ph,0:pw].astype(np.float32)
        img=np.zeros((ph,pw,3),np.float32); A=np.zeros((ph,pw,1),np.float32)
        sea_top=(-60-y0)*rs; seam=yy>=sea_top
        t=np.clip((yy-sea_top)/(ph-sea_top),0,1)[...,None]; sea=C('#5a8ab8')*(1-t)+C('#2a5a8a')*t
        sp=fbm((ph,pw),5,30,seed=51); sea=sea+np.clip(sp-0.75,0,1)[...,None]*1.6*C('#fff4dc')*(1-t)
        img=np.where(seam[...,None],sea,img); A=np.maximum(A,seam[...,None].astype(np.float32))
        L=Image.new('RGBA',(pw,ph),(0,0,0,0)); d=ImageDraw.Draw(L); rng=np.random.default_rng(61); X=lambda x:(x-x0)*rs; Y=lambda y:(y-y0)*rs
        x=-6200
        while x<6200:
            bw=rng.uniform(260,520); bh=rng.uniform(300,1000); wall=tuple(int(v) for v in rng.uniform([215,205,185],[245,238,222]))
            d.rectangle([X(x),Y(-60-bh),X(x+bw),Y(-60)],fill=wall+(255,)); d.rectangle([X(x+bw*0.7),Y(-60-bh),X(x+bw),Y(-60)],fill=tuple(int(v*0.82) for v in wall)+(255,))
            d.polygon([(X(x-20),Y(-60-bh)),(X(x+bw/2),Y(-60-bh-140)),(X(x+bw+20),Y(-60-bh))],fill=(176,92,60,255))
            for wy in np.arange(-60-bh+80,-140,140):
                for wx in np.arange(x+50,x+bw-60,110): d.rectangle([X(wx),Y(wy),X(wx+50),Y(wy+70)],fill=(70,80,96,255))
            x+=bw+rng.uniform(30,140)
        for mx in (-3300,1400,4200):
            d.rectangle([X(mx-50),Y(-1900),X(mx+50),Y(-60)],fill=(236,230,214,255)); d.rectangle([X(mx+10),Y(-1900),X(mx+50),Y(-60)],fill=(200,194,180,255))
            d.polygon([(X(mx-70),Y(-1900)),(X(mx),Y(-2300)),(X(mx+70),Y(-1900))],fill=(96,106,128,255))
        d.rectangle([X(-620),Y(-1500),X(-130),Y(-60)],fill=(240,234,220,255)); d.rectangle([X(-330),Y(-1500),X(-130),Y(-60)],fill=(204,198,184,255))
        d.rectangle([X(-520),Y(-1850),X(-230),Y(-1500)],fill=(236,230,214,255))
        a=np.asarray(L.filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32)/255
        tex=fbm((ph,pw),5,20,seed=62)[...,None]
        img=img*(1-a[...,3:])+a[...,:3]*(0.88+0.2*tex)*a[...,3:]; A=np.maximum(A,a[...,3:])
        img=img*0.85+C(P['hor'])*0.15
        save(os.path.basename(p)[:-4],gaussian_filter(img,(1.2,1.2,0)),A)
    return lay(key,(-7000,-2450,14000,4700),3400,0.9,fn)
def landscape(pal,key,tents=True,trench=True):
    return [sky(pal,key+'_sky'),mountains(pal,key+'_mtn'),hills(pal,key+'_hill',tents,trench),ground(pal,key+'_gnd')]
def salonika():
    return [sky('day','sal_sky'),mountains('day','sal_mtn'),town('sal_town'),ground('day','sal_gnd2',z=1900)]
def interior(name):
    p=f'{OUT}/office_{name}.png'
    return [dict(path=p,x0=-1800,y0=-3900,rs=0.4,z=1900)]
if __name__=='__main__':
    import time; t0=time.time()
    landscape('day','fr'); landscape('dawn','fd',tents=False); landscape('dusk','fe',tents=False); salonika(); print('plates',round(time.time()-t0,1))
