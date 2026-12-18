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
