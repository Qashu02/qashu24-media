import sys, json, numpy as np, soundfile as sf
sys.path.insert(0,'/home/claude/work/celkit')
from kit import sound as S
sys.path.insert(0,'/home/claude/train')
LN=json.load(open('/home/claude/train/lines.json')); FPS=30
import importlib.util
from shots_t2 import SHOTS as _SH, TOTAL
SHOTS=[s[0] for s in _SH]; NAMES=[s[2].__name__[2:] for s in _SH]; DUR=TOTAL/FPS
S.set_total(DUR+1); SR=S.SR; N=int((DUR+1)*SR)
rng=np.random.default_rng(7); Lc=np.zeros(N,np.float32); Rc=np.zeros(N,np.float32)
def noise(sec): return rng.standard_normal(int(sec*SR)).astype(np.float32)
def fade(x,a=0.05,b=0.1):
    x=x.copy(); na,nb=int(a*SR),int(b*SR)
    if na: x[:na]*=np.linspace(0,1,na)
    if nb: x[-nb:]*=np.linspace(1,0,nb)
    return x
def put(x,t,g=1.0,pan=0.0):
    i=int(max(0,t)*SR); x=np.asarray(x,np.float32)[:max(0,N-i)]
    Lc[i:i+len(x)]+=x*g*(1-max(0,pan)); Rc[i:i+len(x)]+=x*g*(1+min(0,pan))
def t_of(name, frac=0.0):
    i=NAMES.index(name); a=SHOTS[i]; b=SHOTS[i+1] if i+1<len(SHOTS) else TOTAL
    return (a+(b-a)*frac)/FPS, (b-a)/FPS
def wind(sec): t=np.arange(int(sec*SR))/SR; return fade(S.bp(noise(sec),150,900)*0.22*(0.5+0.5*np.sin(2*np.pi*t/3.7)**2),0.3,0.3)
def forest(sec): return fade(S.bp(noise(sec),1200,5000)*0.025+S.lp(noise(sec),300)*0.08,0.2,0.2)
def meadow(sec):
    x=fade(S.bp(noise(sec),2000,7000)*0.02,0.2,0.2); t=np.arange(len(x))/SR
    x+= (np.sin(2*np.pi*4200*t)*(np.sin(2*np.pi*14*t)>0.6)*0.012*(np.sin(2*np.pi*t/1.3)>0)).astype(np.float32)   # crickets
    return x
def hall(sec): return fade(S.reverb(S.bp(noise(sec),200,1200)*0.05,1.5,2.0)[:int(sec*SR)],0.2,0.2)
def growl(L0=1.2,f0=70):
    t=np.arange(int(L0*SR))/SR; m=0.6+0.4*np.sin(2*np.pi*23*t)
    x=S.bp(noise(L0),60,500)*m+np.sin(2*np.pi*f0*t+3*np.sin(2*np.pi*7*t))*0.3
    return (x*S.env(L0,0.1,0.4,0.8,0.4)*0.9).astype(np.float32)
def howl(L0=2.2):
    t=np.arange(int(L0*SR))/SR; f=380+260*np.sin(np.pi*t/L0)+8*np.sin(2*np.pi*5*t)
    ph=2*np.pi*np.cumsum(f)/SR; x=np.sin(ph)+0.35*np.sin(2*ph)+0.15*np.sin(3*ph)+S.bp(noise(L0),300,2000)*0.15
    return S.reverb((x*S.env(L0,0.3,0.6,0.8,0.6)*0.35).astype(np.float32),2.5,2.2)
def steps(sec,rate=6,g=0.5):
    o=np.zeros(int(sec*SR),np.float32); tt=np.arange(int(0.1*SR))/SR
    for k in range(int(sec*rate)):
        x=S.lp(noise(0.1),700)*np.exp(-tt*45)*g; i=int(k/rate*SR); o[i:i+len(x)]+=x[:len(o)-i]
    return o
def gunshot():
    L0=2.0; t=np.arange(int(L0*SR))/SR
    x=noise(L0)*np.exp(-t*30)*1.2+S.lp(noise(L0),200)*np.exp(-t*3)*0.9
    return S.reverb(x.astype(np.float32),2.0,2.6)[:int(L0*SR)]
def slide(L0=0.6): t=np.arange(int(L0*SR))/SR; return fade(S.bp(noise(L0),300,2500)*0.4*np.exp(-t*2),0.02,0.2)
def laugh(sec):
    t=np.arange(int(sec*SR))/SR; o=np.zeros(len(t),np.float32)
    for f0,ph in ((150,0),(210,1.3),(120,2.1)):
        burst=(np.sin(2*np.pi*4.5*t+ph)>0.2).astype(np.float32)
        o+=S.bp(noise(sec),f0*2,f0*12)*burst*0.18
    return fade(o,0.1,0.3)
def thump(): return (S.thud()*0.9).astype(np.float32)

def lap(sec):
    t=np.arange(int(sec*SR))/SR; x=S.bp(noise(sec),200,1400)*0.08*(0.4+0.6*np.sin(2*np.pi*t/1.7)**2)
    return fade(x.astype(np.float32),0.2,0.2)
def engine_put(sec,rate=9,g=0.4):
    t=np.arange(int(sec*SR))/SR; pulse=(np.sin(2*np.pi*rate*t)>0.3).astype(np.float32)
    return fade((S.lp(noise(sec),180)*pulse*g).astype(np.float32),0.1,0.2)
def whistle(L0=1.2):
    t=np.arange(int(L0*SR))/SR; x=(np.sin(2*np.pi*620*t)+0.6*np.sin(2*np.pi*780*t)+0.2*S.bp(noise(L0),500,3000))*0.25
    return fade(x.astype(np.float32),0.08,0.3)
def chuff(sec,rate=3.5):
    o=np.zeros(int(sec*SR),np.float32)
    for k in range(int(sec*rate)):
        x=fade(S.bp(noise(0.25),300,3000)*0.35,0.01,0.2); i=int(k/rate*SR); o[i:i+len(x)]+=x[:len(o)-i]
    return o
def chirp(L0=0.16,f0=3200,f1=4600):
    t=np.arange(int(L0*SR))/SR; f=f0+(f1-f0)*np.sin(np.pi*t/L0); ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)*np.sin(np.pi*t/L0)*0.35).astype(np.float32)
def boom2():
    return (gunshot()*1.0+np.pad(S.rumble(1.5)[:int(1.9*SR)],(0,0))[:int(2.0*SR)]*0.0).astype(np.float32)
def room(sec,g=0.03): return fade(S.bp(noise(sec),250,1500)*g,0.2,0.2)
def buzzm(sec,g=0.25,f0=560):
    t=np.arange(int(sec*SR))/SR; f=f0+40*np.sin(2*np.pi*3*t); ph=2*np.pi*np.cumsum(f)/SR
    x=np.sign(np.sin(ph))*0.5+np.sin(2*ph)*0.3; x=S.bp(x.astype(np.float32),300,4000)*g
    return fade(x.astype(np.float32),0.1,0.2)
def dig(sec,rate=1.6,g=0.6):
    o=np.zeros(int(sec*SR),np.float32); tt=np.arange(int(0.25*SR))/SR
    for k in range(int(sec*rate)):
        x=(S.bp(noise(0.25),200,3000)*np.exp(-tt*14)*g).astype(np.float32); i=int(k/rate*SR); o[i:i+len(x)]+=x[:len(o)-i]
    return o
def bell(L0=2.5,f0=392):
    t=np.arange(int(L0*SR))/SR; x=sum(g*np.sin(2*np.pi*f0*r*t)*np.exp(-t*dk) for r,g,dk in ((1,0.5,1.2),(2.01,0.3,2),(2.76,0.2,3),(5.4,0.1,5)))
    return S.reverb(x.astype(np.float32)*0.5,1.5,2.0)[:int(L0*SR)]
def creak(L0=1.2):
    t=np.arange(int(L0*SR))/SR; f=180+90*np.sin(2*np.pi*t/L0*1.5); ph=2*np.pi*np.cumsum(f)/SR
    x=np.sign(np.sin(ph))*(np.sin(2*np.pi*23*t)>0)*0.15+S.bp(noise(L0),800,3000)*0.05
    return fade(S.bp(x.astype(np.float32),150,2500),0.1,0.2)
def clinks(sec,rate=7,g=0.4):
    o=np.zeros(int(sec*SR),np.float32); tt=np.arange(int(0.12*SR))/SR
    for k in range(int(sec*rate)):
        f0=rng.uniform(2500,4200); x=(np.sin(2*np.pi*f0*tt)*np.exp(-tt*40)*g+S.bp(noise(0.12),3000,8000)*np.exp(-tt*60)*g*0.5).astype(np.float32)
        i=int((k+rng.uniform(-0.3,0.3))/rate*SR); i=max(0,i); o[i:i+len(x)]+=x[:len(o)-i]
    return o
def incoming(L0=1.0):
    t=np.arange(int(L0*SR))/SR; f=1400-900*t/L0; ph=2*np.pi*np.cumsum(f)/SR
    return fade((np.sin(ph)*0.18*(t/L0)).astype(np.float32),0.05,0.02)
def distant(sec,g=0.5):
    o=np.zeros(int(sec*SR),np.float32)
    for k in range(int(sec/1.4)):
        x=S.lp(gunshot(),300)*g; i=int((k*1.4+rng.uniform(0,0.8))*SR); o[i:i+len(x)]+=x[:len(o)-i]
    return o
def cheer(sec): return fade(S.reverb(laugh(sec)*1.2,1.2,1.5)[:int(sec*SR)],0.1,0.3)
def brass(L0,f0=440.0,bend=None,g=0.35):
    t=np.arange(int(L0*SR))/SR
    fr=f0*np.ones_like(t) if bend is None else bend(t)
    ph=2*np.pi*np.cumsum(fr)/SR
    x=sum((0.9/k)*np.sin(k*ph) for k in range(1,9))*(1+0.04*np.sin(2*np.pi*5.5*t))
    x=S.lp(x.astype(np.float32),3500)
    return fade((x*g).astype(np.float32),0.06,0.15)
def chug(sec,rate=4.0,g=0.5):
    o=np.zeros(int(sec*SR),np.float32)
    for k in range(int(sec*rate)):
        x=fade(S.bp(noise(0.22),200,2500)*0.5*g*(1.0 if k%2 else 0.7),0.005,0.15); i=int(k/rate*SR); o[i:i+len(x)]+=x[:len(o)-i]
    return o+fade(S.lp(noise(sec),120)*0.25*g,0.2,0.3)
def clack(sec,rate=2.2,g=0.5):
    o=np.zeros(int(sec*SR),np.float32); tt=np.arange(int(0.08*SR))/SR
    for k in range(int(sec*rate)):
        for d in (0,0.11):
            x=(S.bp(noise(0.08),800,4000)*np.exp(-tt*60)*g).astype(np.float32); i=int((k/rate+d)*SR); o[i:i+len(x)]+=x[:len(o)-i]
    return o
def steam_whistle(L0=1.4,g=0.4):
    t=np.arange(int(L0*SR))/SR; x=(np.sin(2*np.pi*740*t)+0.7*np.sin(2*np.pi*932*t)+0.25*S.bp(noise(L0),600,3000))*g
    return fade(x.astype(np.float32),0.05,0.3)
def hail(sec,g=0.35):
    o=np.zeros(int(sec*SR),np.float32); tt=np.arange(int(0.03*SR))/SR
    for k in range(int(sec*60)):
        x=(S.bp(noise(0.03),2000,9000)*np.exp(-tt*200)*g*rng.uniform(0.3,1)).astype(np.float32); i=int(rng.uniform(0,sec)*SR); o[i:i+len(x)]+=x[:len(o)-i]
    return o
def crickets(sec):
    t=np.arange(int(sec*SR))/SR; return fade((np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*16*t)>0.5)*(np.sin(2*np.pi*t/0.9)>0)*0.02).astype(np.float32),0.2,0.2)
def beep(n=3):
    o=np.zeros(int(0.9*SR),np.float32); tt=np.arange(int(0.12*SR))/SR
    for k in range(n): x=(np.sin(2*np.pi*1800*tt)*0.3).astype(np.float32); i=int(k*0.2*SR); o[i:i+len(x)]+=x
    return o
def carpass(L0=1.6,g=0.6):
    t=np.arange(int(L0*SR))/SR; env=np.exp(-((t-L0*0.45)/(L0*0.18))**2)
    f=180+80*np.tanh(-(t-L0*0.45)*6); ph=2*np.pi*np.cumsum(f)/SR
    x=(np.sign(np.sin(ph))*0.3+S.bp(noise(L0),300,3000))*env*g
    return S.lp(x.astype(np.float32),2500)
def doppler(c): return lambda t: 466*(1-0.06*np.tanh((t-c)*5))   # higher coming in, lower going away
WINTER=('winter','winter_cu','frozen'); NIGHT=('stars','nope'); TODAY=('cop','car')
for nm in NAMES:
    a,d=t_of(nm)
    if nm=='idea': pass
    elif nm in WINTER: put(wind(d+0.3),a,0.7); put(hail(d+0.3),a,1.0)
    elif nm in NIGHT: put(crickets(d+0.3),a,1.0); put(wind(d+0.3),a,0.15)
    elif nm in TODAY: put(wind(d+0.3),a,0.25); put(meadow(d+0.3),a,0.6)
    else: put(meadow(d+0.3),a,1.0); put(wind(d+0.3),a,0.2)
a,d=t_of('hook_track'); put(chug(d+0.2,5,0.6),a,1.0); put(clack(d,2.6,0.5),a,1.0); put(brass(d,466,g=0.18),a,1.0); put(steam_whistle(0.9),a+0.2,0.4)
a,d=t_of('hook_horns'); put(chug(d,5,0.4),a,1.0); put(brass(d,466,g=0.28),a,1.0)
a,d=t_of('hook_pov'); put(brass(d,bend=doppler(d*0.5),g=0.3)*np.exp(-((np.arange(int(d*SR))/SR-d*0.5)/(d*0.4))**2).astype(np.float32),a,1.0); put(carpass(d,0.5),a,1.0); put(clack(d,4,0.6),a,1.0)
a,d=t_of('buys_cmd'); put(chug(d,3,0.35),a,1.0)
a,d=t_of('name'); put(steps(d,3,0.3),a,0.8)
a,d=t_of('idea'); put(brass(d,bend=doppler(d*0.5),g=0.16),a,1.0)
a,d=t_of('listen'); put(steps(d,2,0.25),a,0.7)
a,d=t_of('winter'); put(chug(d,2,0.35),a,1.0); [put(brass(0.25,300+k*40,g=0.15),a+0.4+k*0.5,1.0) for k in range(3)]
a,d=t_of('winter_cu'); put(brass(0.3,250,g=0.2),a+0.3,1.0); put(brass(0.2,220,g=0.2),a+0.9,1.0)
a,d=t_of('june'); put(chirp(),a+0.2,0.6); put(chirp(),a+0.6,0.5)
a,d=t_of('roar'); put(chug(d+0.3,6,0.8),a,1.0); put(clack(d,3,0.6),a,1.0); put(steam_whistle(1.2,0.5),a+0.1,0.8); put(brass(d,466,g=0.22),a,1.0)
a,d=t_of('listener'); put(brass(d,bend=doppler(d*0.5),g=0.32)*np.exp(-((np.arange(int(d*SR))/SR-d*0.5)/(d*0.45))**2).astype(np.float32),a,1.0); put(chug(d,6,0.5)*np.exp(-((np.arange(int(d*SR))/SR-d*0.5)/(d*0.4))**2).astype(np.float32),a,1.0)
a,d=t_of('waves'); put(brass(d,bend=doppler(d*0.5),g=0.2),a,1.0)
a,d=t_of('right'); put(cheer(d),a+0.1,1.0); put(thump(),a+0.05,0.5)
a,d=t_of('nope'); put(thump(),a+0.1,0.4)
a,d=t_of('cop'); put(beep(3),a+0.5,0.7)
a,d=t_of('car'); put(carpass(1.4,0.8),a,1.0); put(thump(),a+0.45*d,1.0); put(beep(2),a+0.4*d,0.6)
bed=np.stack([Lc,Rc],1)
v,vsr=sf.read('/home/claude/train/voice44.wav'); assert vsr==SR, (vsr,SR)
v=np.pad(v.astype(np.float32),(0,max(0,N-len(v))))[:N]
# sidechain duck the bed under the voice
envv=np.abs(v); k=int(0.15*SR); envv=np.convolve(envv,np.ones(k)/k,'same'); duck=1-0.55*np.clip(envv/0.08,0,1)
import pyloudnorm as pyln
meter=pyln.Meter(SR)
bl=meter.integrated_loudness(bed); bed=bed*10**((-24-bl)/20)
mix=bed*duck[:,None]+np.stack([v,v],1)*1.0
ml=meter.integrated_loudness(mix); mix=mix*10**((-14-ml)/20); pk=np.abs(mix).max()
if pk>0.97: mix=mix/pk*0.97
mix=mix[:int(DUR*SR)]
sf.write('/home/claude/train/mix.wav',mix,SR); print('mix',len(mix)/SR, 'LUFS', round(meter.integrated_loudness(mix),1))
