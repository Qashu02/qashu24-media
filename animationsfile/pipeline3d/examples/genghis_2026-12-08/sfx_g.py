import sys, json, numpy as np, soundfile as sf
sys.path.insert(0,'/home/claude/w/celkit')
from kit import sound as S
LF=json.load(open('lines_f.json')); DUR=json.load(open('dur.json'))['frames']/30
S.set_total(DUR+1); SR=S.SR
s=lambda i: LF[i][0]/30; e=lambda i: LF[i][1]/30
rng=np.random.default_rng(7)
N=int((DUR+1)*SR); L=np.zeros(N,np.float32); R=np.zeros(N,np.float32)
def noise(sec): return rng.standard_normal(int(sec*SR)).astype(np.float32)
def fade(x,a,b):
    x=x.copy(); na,nb=int(a*SR),int(b*SR)
    if na: x[:na]*=np.linspace(0,1,na)
    if nb: x[-nb:]*=np.linspace(1,0,nb)
    return x
def put(x,t,g=1.0,pan=0.0):
    i=int(max(0,t)*SR); x=np.asarray(x,np.float32)[:max(0,N-i)]
    L[i:i+len(x)]+=x*g*(1-max(0,pan)); R[i:i+len(x)]+=x*g*(1+min(0,pan))
def wind(sec): return fade(S.lp(noise(sec),500)*0.25+S.bp(noise(sec),800,2500)*0.04*(1+np.sin(np.arange(int(sec*SR))/SR*0.7)),0.5,0.5)
def hoof(L0=0.12):
    t=np.arange(int(L0*SR))/SR
    return (np.sin(2*np.pi*(140-200*t)*t)*np.exp(-t*35)+S.lp(noise(L0),900)*np.exp(-t*40)*0.5).astype(np.float32)
def gallop(sec,n=1,rate=0.42):
    out=np.zeros(int(sec*SR),np.float32)
    for h in range(n):
        t=rng.uniform(0,rate)
        while t<sec-0.15:
            for d in (0,0.08,0.16):
                x=hoof()*rng.uniform(0.5,1); i=int((t+d)*SR); out[i:i+len(x)]+=x[:len(out)-i]
            t+=rate*rng.uniform(0.95,1.05)
    return fade(out/np.sqrt(n),0.1,0.3)
def whinny(L0=1.1):
    t=np.arange(int(L0*SR))/SR
    f0=700+250*np.sin(2*np.pi*9*t)*np.exp(-t*1.5)-200*t
    x=np.sign(np.sin(2*np.pi*np.cumsum(f0)/SR))*0.4+np.sin(2*np.pi*np.cumsum(f0*2)/SR)*0.3
    return (S.bp(x.astype(np.float32)+0.3*noise(L0),400,3500)*S.env(L0,0.05,0.6,0.5,0.3)*0.4).astype(np.float32)
def snort():
    t=np.arange(int(0.4*SR))/SR
    return (S.lp(noise(0.4),700)*np.exp(-t*8)*0.5).astype(np.float32)
def crowd(sec,excite=0.5):
    x=S.bp(noise(sec),300,2200)*0.25
    m=1+excite*np.sin(np.arange(len(x))/SR*2.3)*0.5
    return fade(x*m,0.3,0.3)
def warcry(L0=1.4):
    out=np.zeros(int(L0*SR),np.float32)
    for k in range(6):
        t=np.arange(int(L0*SR))/SR; f=rng.uniform(180,320)*(1+0.15*np.sin(2*np.pi*rng.uniform(4,7)*t))
        v=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.3
        out+=S.bp(v.astype(np.float32),300,2500)*S.env(L0,0.1,0.8,0.7,0.4)*0.25
    return out
def thwip():
    L0=0.35; t=np.arange(int(L0*SR))/SR
    return (S.bp(noise(L0),1500,7000)*np.exp(-((t-0.08)/0.07)**2)*0.9 + np.sin(2*np.pi*(900-1500*t)*t)*np.exp(-t*25)*0.3).astype(np.float32)
def twang():
    L0=0.5; t=np.arange(int(L0*SR))/SR
    return (np.sin(2*np.pi*110*t)*np.exp(-t*9)*0.6+np.sin(2*np.pi*220*t)*np.exp(-t*14)*0.3).astype(np.float32)
def creak(L0=0.9):
    t=np.arange(int(L0*SR))/SR; f=90+40*t
    x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*S.bp(noise(L0),600,3000)
    return (x*S.env(L0,0.2,0.6,0.5,0.2)*0.25).astype(np.float32)
def step(): 
    t=np.arange(int(0.12*SR))/SR
    return (S.lp(noise(0.12),600)*np.exp(-t*40)*0.6).astype(np.float32)
def flag(sec): return fade(S.bp(noise(sec),300,1500)*0.12*(0.6+0.4*np.abs(np.sin(np.arange(int(sec*SR))/SR*5))),0.3,0.3)
def impact():
    out=np.zeros(int(1.4*SR),np.float32)
    h=S.hit(50,1.2); out[:len(h)]+=h*0.9
    t=S.thud(); out[int(0.25*SR):int(0.25*SR)+len(t)]+=t
    r=S.rumble(1.0)*0.6; out[int(0.2*SR):int(0.2*SR)+len(r)]+=r[:len(out)-int(0.2*SR)]
    return out
HIT=s(5)+15/30; REL=s(5)+4/30
D=DUR
put(wind(D),0,0.55)
# hook: bow creak on the hilltop, distant charging army
put(creak(1.0),0.1,0.8,0.2); put(gallop(s(1),6),0,0.35,-0.2); put(warcry(1.5),0.4,0.25,-0.3)
put(S.whoosh(0.4),s(1)-0.3,0.8)
put(crowd(s(3)-s(1)),s(1),0.35); put(flag(s(3)-s(1)),s(1),0.5,0.3)
put(S.whoosh(0.25),s(2)-0.05,0.6)
# battle
put(gallop(s(6)-s(3),8,0.38),s(3),0.75); put(warcry(2.0),s(3)+0.3,0.55,0.2); put(flag(2.0),s(3),0.5,-0.3)
put(S.whoosh(0.35),s(4)-0.1,0.6)
put(creak(0.5),s(5),0.9,0.3); put(twang(),REL,0.9); put(thwip(),REL+0.02,1.2); put(S.whoosh(0.3,True),REL+0.1,0.6)
put(impact(),HIT,1.0); put(whinny(),HIT+0.05,0.8,-0.2); put(snort(),HIT+0.9,0.5)
# camp
put(crowd(s(16)-s(6),0.2),s(6),0.4); put(flag(s(16)-s(6)),s(6),0.4,0.4)
for k in range(8): put(step(),s(6)+0.15+k*0.32,0.7,-0.3)
put(snort(),s(6)+1.5,0.4,0.6)
put(S.whoosh(0.3),s(8)-0.05,0.7)
for k in range(3): put(step(),s(9)+0.3+k*0.35,0.8)
put(S.rustle(0.6),s(15)+0.1,0.6)
put(S.whoosh(0.25),s(15)+(e(15)-s(15))*0.55,0.7)
# gallop montage
put(gallop(s(17)-s(16)+0.3,9,0.36),s(16)-0.1,0.9); put(warcry(1.6),s(16)+0.2,0.5); put(S.whoosh(0.4),s(16)+(e(16)-s(16))*0.42,0.6)
# the herd
put(S.whoosh(0.3),s(18)-0.05,0.8)
put(gallop(D-s(18)+0.5,14,0.34),s(18)-0.4,1.0); put(S.rumble(2.5)*0.5,s(18)-0.2,0.6)
put(whinny(),s(18)+0.6,0.6,0.4); put(whinny(1.3),s(19)+0.3,0.5,-0.3); put(snort(),s(19)+0.8,0.6)
put(S.pop(),e(20)-0.1,0.4)
mix=np.stack([L,R],1); mix/=np.max(np.abs(mix))+1e-9
sf.write('sfx.wav',mix*0.9,SR); print('sfx ok')
