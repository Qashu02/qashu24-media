import sys, json, numpy as np, soundfile as sf
sys.path.insert(0,'/home/claude/work/celkit')
from kit import sound as S
sys.path.insert(0,'/home/claude/today')
LN=json.load(open('/home/claude/today/lines.json')); FPS=30
import importlib.util
from shots_a import SHOTS as _SH, TOTAL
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
Y18=('hook_tilt','hook_cu','old_look','divein','diveout','charge','gun','boom','fall','officer')
for nm in NAMES:
    a,d=t_of(nm)
    if nm in ('stamp',): pass
    elif nm in Y18: put(wind(d+0.3),a,0.4); put(distant(d+0.3,0.35),a,1.0)
    elif nm=='moon': put(wind(d+0.3),a,0.3); put(meadow(d+0.3),a,1.0)
    else: put(wind(d+0.3),a,0.3); put(forest(d+0.3),a,0.8)
a,d=t_of('hook_tilt'); put(steps(d,5,0.5),a,0.9)
a,d=t_of('divein'); put(S.rustle(0.4),a,0.3)
a,d=t_of('mem_crane'); put(bell(3.0),a+0.2,0.6); put(bell(2.5,330),a+1.0,0.45)
a,d=t_of('shell'); put(incoming(0.9),a-0.5,0.8); put(gunshot(),a+0.2*d,1.2); put(S.rumble(1.5),a+0.25*d,0.8)
a,d=t_of('tip'); put(creak(d),a,0.9)
a,d=t_of('engineer'); put(clinks(d,6,0.35),a,1.0)
a,d=t_of('germans'); put(steps(d,2,0.3),a,0.6)
a,d=t_of('stamp'); put(thump(),a+0.05,0.8)
a,d=t_of('diveout'); put(S.rustle(0.4),a,0.3)
a,d=t_of('charge'); put(steps(d,8,0.7),a,1.0); put(whistle(0.9),a,0.5)
a,d=t_of('gun'); put(gunshot(),a+0.55*d,1.3); put(clinks(0.4,6,0.3),a+0.2,0.8)
a,d=t_of('boom'); put(incoming(0.5),a-0.4,0.7); put(gunshot(),a+0.02,1.3); put(S.rumble(1.5),a+0.1*d,0.9)
a,d=t_of('fall'); put(creak(0.8),a,0.8); put(thump(),a+d-0.1,1.2); put(S.rumble(1.5),a+d-0.05,1.0)
a,d=t_of('news'); put(slide(0.6),a,0.9); put(cheer(d),a+0.2,0.9)
a,d=t_of('end'); put(bell(3.0),a+0.4,0.4); put(chirp(),a+1.4,0.5); put(chirp(),a+1.7,0.4)
bed=np.stack([Lc,Rc],1)
v,vsr=sf.read('/home/claude/today/voice44.wav'); assert vsr==SR, (vsr,SR)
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
sf.write('/home/claude/today/mix.wav',mix,SR); print('mix',len(mix)/SR, 'LUFS', round(meter.integrated_loudness(mix),1))
