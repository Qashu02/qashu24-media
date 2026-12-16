import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter, zoom
from engine import render
W,H=1440,2560
_rng=np.random.default_rng(5)
def _fbm(h,w,oct=5,base=6):
    o=np.zeros((h,w),np.float32);a=1
    for i in range(oct):
        n=_rng.random((base*2**i+2,int(base*2**i*w/h)+2)).astype(np.float32)
        o+=a*zoom(n,(h/n.shape[0],w/n.shape[1]),order=3)[:h,:w];a*=.5
    return (o-o.min())/(o.max()-o.min())
TEX=_fbm(H+400,W+400)          # big texture, shifted with the camera so it is world-anchored-ish
def tex(cam,par):
    ox=int((cam["x"]*par)%400); oy=int((cam["y"]*par)%400)
    return TEX[oy:oy+H,ox:ox+W]
def arr(im): return np.asarray(im).astype(np.float32)/255
def group(back,cam,bgcol):
    far=[l for l in back if l["z"]>=5000]; mid=[l for l in back if 1800<=l["z"]<5000]; near=[l for l in back if l["z"]<1800]
    base=arr(render(far,cam,bg=bgcol).convert("RGB"))
    # far: soft focus + haze toward a light horizon tone + painterly cloud/texture variation
    t=tex(cam,0.05)[...,None]
    base=gaussian_filter(base,(4,4,0))*(0.97+0.06*t)
    hz=base.mean(axis=(0,1))*0.4+np.array([0.92,0.86,0.80])*0.6
    base=base*0.78+hz*0.22
    for grp,bl,hzk,par in ((mid,2.6,0.10,0.3),(near,1.2,0.0,0.6)):
        if not grp: continue
        im=arr(render(grp,cam,bg=(0,0,0,0)))
        rgb,a=im[...,:3],im[...,3:]
        rgb=gaussian_filter(rgb*a,(bl,bl,0)); a2=gaussian_filter(a,(bl,bl,0)); rgb=np.where(a2>1e-3,rgb/np.maximum(a2,1e-3),0)
        t=tex(cam,par)[...,None]; rgb=rgb*(0.97+0.06*t)              # surface variation (dirt, grass, plaster)
        rgb=rgb*(1-hzk)+hz*hzk
        base=base*(1-a2)+rgb*a2
    # ground falloff: darker toward the bottom of frame, as if lit from above/behind
    yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None]
    base=base*(1-0.22*np.clip((yy-0.6)/0.4,0,1))
    return base
def shadow(front_rgba):
    a=arr(front_rgba)[...,3]
    s=np.roll(np.roll(a,36,1),26,0); s=gaussian_filter(s,22)
    return np.clip(s,0,1)[...,None]
_grain_rng=np.random.default_rng(35)
def grade(out,f,key=(0.22,0.28)):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    k=np.exp(-(((xx-W*key[0])/(W*0.95))**2+((yy-H*key[1])/(H*0.6))**2))
    out=out*(0.80+0.34*k)[...,None]
    lum=(out@[.2126,.7152,.0722])[...,None]; out=lum+(out-lum)*.8
    out=np.clip(out,0,1); out=out*out*(3-2*out)*.5+out*.5; out=.015+out*.97
    lum=(out@[.2126,.7152,.0722])[...,None]; out=out+(lum-.45)*np.array([.05,.015,-.04])
    out=gaussian_filter(out,(0.7,0.7,0))
    hi=np.clip(out-.72,0,1); out=out+gaussian_filter(hi,(20,20,0))*np.array([.3,.2,.1])
    r=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2); out=out*(1-.18*np.clip(r-.6,0,1)**1.5)[...,None]
    g=np.random.default_rng(1000+f).normal(0,1,(int(H/1.6),int(W/1.6))).astype(np.float32)
    g=zoom(g,(H/g.shape[0],W/g.shape[1]),order=1)[:H,:W]; g=g/g.std()*.04
    lum=out@[.2126,.7152,.0722]; out=out+(g*(.6+.8*lum*(1-lum)*2))[...,None]
    return Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8))
