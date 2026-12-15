import sys, json, numpy as np, soundfile as sf
sys.path.insert(0,'/home/claude/work/celkit')
from kit import sound as S
sys.path.insert(0,'/home/claude/today')
LN=json.load(open('/home/claude/today/lines.json')); FPS=30
CUTS=[0,1.4,2.71,4.59,6.49,8.35,9.97,11.0,12.09,13.55,15.72,17.35,19.44,20.3,21.15,21.97,23.94,25.97,26.95,27.43,29.68,31.25,32.54,35.04,35.88,36.71,38.15,39.36,41.84]
SHOTS=[int(round(c*FPS)) for c in CUTS]
NAMES=['hook','german','smirk','africa','gerlake','london','docks','knees','torpedo','hotel','news','office','train','oxen','mount','memin','cat','absolut','memout','kingani','boom','giveup','push','mimi','toutou','laugh','wink','fifi','tweet']
TOTAL=1306; DUR=TOTAL/FPS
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
for nm in NAMES:
    a,d=t_of(nm)
    if nm in ('hook','german','smirk','gerlake','kingani','boom','giveup','push','mimi','toutou','laugh','wink','fifi','tweet'): put(lap(d+0.3),a,1.0); put(wind(d+0.3),a,0.25)
    elif nm in ('africa','mount','oxen'): put(wind(d+0.3),a,0.8)
    elif nm in ('memin','memout'): put(forest(d+0.3),a,1.0)
    elif nm in ('docks','knees','torpedo'): put(wind(d+0.3),a,0.6); put(lap(d+0.3),a,0.7)
    else: put(room(d+0.3),a,1.0)
a,d=t_of('hook'); put(engine_put(d,8,0.35),a,1.0)
a,d=t_of('german'); put(laugh(d),a+0.1,1.0); put(engine_put(d,6,0.4),a,0.7)
a,d=t_of('africa'); put(steps(d,3,0.4),a,0.5)
a,d=t_of('london'); put(steps(d,4,0.4),a,0.6); put(room(d,0.05),a,1.0)
a,d=t_of('torpedo'); put(gunshot(),a+0.2*d,1.3); put(thump(),a+0.3*d,1.0); put(S.rumble(1.5),a+0.25*d,0.8)
a,d=t_of('hotel'); put(S.clink(),a+0.5,0.6); put(S.clink(),a+1.2,0.4)
a,d=t_of('news'); put(slide(0.6),a,0.9)
a,d=t_of('office'); [put(S.tick(k%2==0),a+k*0.5,0.4) for k in range(int(d*2))]
a,d=t_of('train'); put(chuff(d),a,1.0); put(whistle(0.8),a+0.05,0.8)
a,d=t_of('oxen'); put(steps(d,2.5,0.6),a,0.8); put(S.rustle(0.8),a,0.4)
a,d=t_of('mount'); put(steps(d,3,0.6),a,0.7)
a,d=t_of('absolut'); put(thump(),a+0.25,0.8)
a,d=t_of('kingani'); put(engine_put(d,6,0.45),a,1.0,0.4)
a,d=t_of('boom'); put(gunshot(),a+0.15*d,1.2); put(gunshot(),a+0.55*d,1.2); put(thump(),a+0.6*d,0.8)
a,d=t_of('giveup'); put(S.rustle(0.6),a,0.5)
a,d=t_of('laugh'); put(laugh(d),a+0.1,1.0)
a,d=t_of('tweet'); put(chirp(),a+0.35,0.8); put(chirp(0.14,3600,5000),a+0.6,0.8)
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
