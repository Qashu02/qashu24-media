import numpy as np, soundfile as sf, subprocess
from scipy.signal import butter, sosfilt
SR=48000; rng=np.random.default_rng(4)
T=lambda d: np.arange(int(d*SR))/SR
bp=lambda x,a,b: sosfilt(butter(2,[a,b],"band",fs=SR,output="sos"),x)
lp=lambda x,f: sosfilt(butter(4,f,"low",fs=SR,output="sos"),x)
ph=lambda f: 2*np.pi*np.cumsum(f)/SR
def fade(x,a=.002,r=.02): n=len(x); t=np.arange(n)/SR; return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/r,0,1)
def room(x,wet=.18,d=.35):
    n=int(d*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*16); ir=lp(ir,5000); y=np.convolve(x,ir)[:len(x)+n]; y/=np.abs(y).max()+1e-9; z=np.zeros(len(y)); z[:len(x)]=x; return z+wet*y
def add(*p):
    n=max(int(t*SR)+len(x) for t,x in p); z=np.zeros(n)
    for t,x in p: i=int(t*SR); z[i:i+len(x)]+=x
    return z
def bub(f0,f1,d,dec,pw=.7,h2=.12):                     # one water bubble: pitch rises, soft body
    t=T(d); u=t/d; f=f0+(f1-f0)*u**pw; p=ph(f); return fade((np.sin(p)+h2*np.sin(2*p))*np.exp(-t*dec),.003)
def click(lo,hi,dec,g): t=T(.05); return fade(bp(rng.standard_normal(len(t)),lo,hi)*np.exp(-t*dec)*g,.0005,.01)
S=[("BUBBLE (ABHI WALA)", add((0,bub(337,1150,.13,26,.6,.35)),(0,click(1200,5200,210,.7)))),
   ("GEHRA PAANI BUBBLE", room(bub(170,520,.20,13,1.3,.18),.12)),
   ("CHHOTA NARM BUBBLE", room(bub(520,1250,.10,30,1.1,.05),.15)),
   ("BLOOP (DO TONE)", room(add((0,bub(300,460,.09,16,1,.1)),(.075,bub(430,900,.13,20,1.1,.08)*.9)),.12)),
   ("BOTAL KA CORK", room(add((0,click(500,3000,120,1.6)),(0,bub(620,330,.09,42,.5,.25))),.22)),
   ("MUNH SE POP", add((0,click(300,1800,160,1.0)),(.004,bub(480,980,.07,40,.5,.3)))),
   ("KAGAZ + BUBBLE", add((0,fade(bp(rng.standard_normal(int(.09*SR)),1400,6500)*np.linspace(0,1,int(.09*SR))**2*.55,.002,.004)),(.085,click(700,3600,90,.9)),(.09,bub(300,820,.14,21,.9,.12)*.9))),
   ("BUBBLE + CHAMAK", room(add((0,bub(360,1000,.13,20,.9,.12)),(.09,fade(np.sin(2*np.pi*2093*T(.45))*np.exp(-T(.45)*11)*.16)),(.13,fade(np.sin(2*np.pi*3136*T(.4))*np.exp(-T(.4)*12)*.10))),.15))]
E='-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p'
F="/root/.fonts/BebasNeue-Regular.ttf"
import glob,os
F=next((p for p in glob.glob('/root/.fonts/**/*ebas*',recursive=True)),"/home/claude/football/fonts/cond.ttf")
# two moments: things stand up at ta / tb of each film
A=("/home/claude/d01/out/film.mp4",8.54); B=("/home/claude/d03/out/film.mp4",5.337); PRE,LEN=.55,1.5
au=[]; ls=[]
for i,(n,x) in enumerate(S):
    x=x/np.sqrt((x[:int(.12*SR)]**2).mean())*.17; x*=min(1,.85/np.abs(x).max()); sf.write(f"pop_{i+1}.wav",x.astype(np.float32),SR); print(i+1,n,"len %.2f peak %.2f"%(len(x)/SR,np.abs(x).max()))
    z=np.zeros(int(2*LEN*SR))
    for k in (0,1): j=int((k*LEN+PRE+.02)*SR); m=min(len(z)-j,len(x)); z[j:j+m]+=x[:m]
    au.append(z)
    d=(f"drawbox=x=0:y=0:w=iw:h=330:color=black@0.72:t=fill,drawtext=fontfile={F}:text='{i+1}':fontsize=230:fontcolor=0xFFD400:x=60:y=60,drawtext=fontfile={F}:text='{n}':fontsize=84:fontcolor=white:x=230:y=130")
    for k,(f,t) in enumerate((A,B)):
        o=f"s{i}{k}.mp4"; subprocess.run(f'ffmpeg -y -v error -ss {t-PRE:.3f} -t {LEN} -i {f} -vf "{d}" -an -r 30 {E} {o}',shell=True,check=True); ls.append(f"file '{o}'")
open("l.txt","w").write("\n".join(ls)); sf.write("all.wav",np.concatenate(au).astype(np.float32),SR)
subprocess.run(f"ffmpeg -y -v error -f concat -safe 0 -i l.txt -i all.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart popup_sound_samples.mp4",shell=True,check=True)
