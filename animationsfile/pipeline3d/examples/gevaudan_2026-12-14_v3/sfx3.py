import sys, json, numpy as np, soundfile as sf
sys.path.insert(0,'/home/claude/work/celkit')
from kit import sound as S
sys.path.insert(0,'/home/claude/beast3')
LN=json.load(open('/home/claude/beast3/lines.json')); FPS=30
CUTS=[0,2.42,3.75,6.0,7.65,9.2,10.6,12.0,14.4,16.5,18.25,19.5,21.0,22.45,25.0,26.4,28.25,29.6,30.85,32.75,34.4,37.15,40.1,42.2,44.3,45.3,46.9]
SHOTS=[int(round(c*FPS)) for c in CUTS]
NAMES=['hook','army','france','stalk','victim','jaws','size','order','duhamel','dl_duh','dl_drag','ladies','bait','tiktok','notfooled','gunbearer','boom','stuffed','dl_ant','dl_louis','again','papers','chastel','aim','dl_chas','shock','villager']
TOTAL=1471; DUR=TOTAL/FPS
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
# --- ambience beds per shot
for nm in NAMES:
    a,d=t_of(nm)
    if nm in ('hook','again'): put(wind(d+0.3),a,1.0)
    elif nm in ('stalk','jaws','notfooled','chastel','tiktok','dl_chas'): put(forest(d+0.3),a,1.0); put(wind(d+0.3),a,0.5)
    elif nm in ('army','size','ladies','bait','boom','aim','villager'): put(meadow(d+0.3),a,1.0); put(wind(d+0.3),a,0.3)
    elif nm in ('order','gunbearer','dl_ant','dl_louis','shock'): put(hall(d+0.3),a,1.0)
    else: put(S.bp(noise(d+0.3),300,2000)*0.03,a,1.0)
# --- spot effects
a,d=t_of('hook'); put(howl(2.2),a+0.05,0.9); put(growl(1.0,55),a,0.5)
a,d=t_of('army'); put(steps(d,8,0.5),a,0.9,-0.3); put(growl(d,60),a,0.7,0.4)
a,d=t_of('france'); put(steps(d*0.7,3,0.4),a,0.6)
a,d=t_of('stalk'); put(growl(d,48),a,0.6); put(S.rustle(0.8),a+0.3,0.5)
a,d=t_of('victim'); put(S.rustle(0.6),a,0.4); put(growl(0.8,60),a+0.4,0.5,-0.5)
a,d=t_of('jaws'); put(growl(d,52),a,1.0)
a,d=t_of('size'); put(thump(),a+0.2,0.8); put(thump(),a+0.8,0.8)
a,d=t_of('ladies'); put(S.rustle(1.0),a+0.2,0.5)
a,d=t_of('tiktok'); put(S.pop(),a+0.6,0.3)
a,d=t_of('notfooled'); put(growl(1.0,45),a+0.3,0.5)
a,d=t_of('boom'); put(gunshot(),a+0.3*d,1.0); put(thump(),a+0.45*d,0.9)
a,d=t_of('stuffed'); put(S.applause(d)*0.25,a,0.6)
a,d=t_of('again'); put(howl(2.4),a+0.6,1.0)
a,d=t_of('papers'); put(slide(0.6),a,0.9); put(laugh(d),a+0.4,1.0)
a,d=t_of('chastel'); put(steps(d*0.6,2.5,0.5),a,0.7)
a,d=t_of('aim'); put(growl(d*0.8,58),a,0.7,0.4); put(gunshot(),a+0.8*d,1.1)
a,d=t_of('shock'); put(S.sting(57)*0.0,a,0.0)
bed=np.stack([Lc,Rc],1)
v,vsr=sf.read('/home/claude/beast3/voice44.wav'); assert vsr==SR, (vsr,SR)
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
sf.write('/home/claude/beast3/mix.wav',mix,SR); print('mix',len(mix)/SR, 'LUFS', round(meter.integrated_loudness(mix),1))
