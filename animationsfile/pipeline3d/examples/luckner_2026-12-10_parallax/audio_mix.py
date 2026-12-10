import sys, json, numpy as np, soundfile as sf
sys.path.insert(0,'/home/claude/work/celkit')
from kit import sound as S
LF=json.load(open('lines_f.json')); NF=json.load(open('dur.json'))['frames']; DUR=NF/30
S.set_total(DUR+1); SR=S.SR
s=lambda i: LF[i][0]/30; e=lambda i: LF[i][1]/30
fs=lambda f: f/30
rng=np.random.default_rng(11)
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
def waves(sec):
    t=np.arange(int(sec*SR))/SR
    m=0.55+0.45*np.sin(2*np.pi*t/3.1)**2
    return fade(S.lp(noise(sec),700)*0.35*m+S.bp(noise(sec),1500,5000)*0.04*m,0.4,0.4)
def gull():
    L0=0.6; t=np.arange(int(L0*SR))/SR; f=1700+500*np.sin(2*np.pi*3*t)-900*t
    x=np.sin(2*np.pi*np.cumsum(f)/SR)+0.4*np.sin(4*np.pi*np.cumsum(f)/SR)
    return (S.bp(x.astype(np.float32),900,5000)*S.env(L0,0.03,0.4,0.4,0.2)*0.18).astype(np.float32)
def creak(L0=0.9,f0=90):
    t=np.arange(int(L0*SR))/SR; f=f0+40*t
    x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*S.bp(noise(L0),600,3000)
    return (x*S.env(L0,0.2,0.6,0.5,0.2)*0.25).astype(np.float32)
def step():
    t=np.arange(int(0.12*SR))/SR
    return (S.lp(noise(0.12),900)*np.exp(-t*40)*0.6).astype(np.float32)
def flag(sec): return fade(S.bp(noise(sec),300,1500)*0.12*(0.6+0.4*np.abs(np.sin(np.arange(int(sec*SR))/SR*5))),0.3,0.3)
def slide(L0=1.0):
    t=np.arange(int(L0*SR))/SR
    return fade(S.bp(noise(L0),200,1400)*0.35*(0.7+0.3*np.sin(2*np.pi*13*t)),0.05,0.2)
def horn(L0=1.6):
    t=np.arange(int(L0*SR))/SR
    x=np.sign(np.sin(2*np.pi*98*t))*0.3+np.sin(2*np.pi*196*t)*0.3
    return (S.lp(x.astype(np.float32),900)*S.env(L0,0.15,0.3,0.9,0.4)*0.5).astype(np.float32)
def knock():
    o=np.zeros(int(0.6*SR),np.float32)
    for k in range(3):
        x=S.thud()[:int(0.15*SR)]; i=int(k*0.17*SR); o[i:i+len(x)]+=x*0.6
    return o
def chess():
    t=np.arange(int(0.08*SR))/SR
    return (S.bp(noise(0.08),1500,5000)*np.exp(-t*80)*0.7).astype(np.float32)
def splash(L0=1.2):
    t=np.arange(int(L0*SR))/SR
    return (S.bp(noise(L0),300,6000)*np.exp(-t*3)*0.6).astype(np.float32)
def crowdlaugh(sec):
    return fade(S.bp(noise(sec),250,1800)*0.2*(0.6+0.4*np.abs(np.sin(np.arange(int(sec*SR))/SR*7))),0.2,0.4)
D=DUR
# beds
put(waves(fs(456)),0,0.5); put(waves(D-fs(877)),fs(877),0.55)
put(S.lp(noise(fs(764)-fs(718)),300)*0.05,fs(718),1.0)  # hold rumble
for t in (0.6,fs(140),fs(920),fs(1000),fs(1080),fs(1130)): put(gull(),t,0.8,rng.uniform(-0.5,0.5))
put(creak(1.2),0.05,0.7,0.2); put(flag(fs(62)),0,0.5,-0.3)
SH=[0,32,62,94,128,200,262,316,366,406,456,494,537,595,634,676,718,764,796,825,877,912,948,1020,1064,1114]
for f in SH[1:]: put(S.whoosh(0.28),fs(f)-0.12,0.45)
put(S.whoosh(0.45),fs(88),0.9); put(S.whoosh(0.45),fs(868),0.9)   # whips
put(S.pop(),fs(100),0.35)                                         # coy wave
# harbor
for k in range(9): put(step(),fs(205)+k*0.34,0.6,-0.2)
put(creak(1.0,70),fs(270),0.6)
put(slide(1.3),fs(320),0.9); put(S.thud(),fs(352),0.9)            # lumber slides over the cannon
put(flag(1.4),fs(366),0.9,0.3)
put(horn(1.8),fs(410),0.9)                                        # warship horn
put(knock(),fs(458),0.9); 
for k in range(4): put(step(),fs(462)+k*0.3,0.6,-0.4)
put(S.rustle(0.6),fs(500),0.5)
put(S.sting(57),fs(537)+0.05,0.0)
put(crowdlaugh(1.2),fs(600),0.5)
put(S.hit(45,1.0),fs(634),0.35)
put(S.rumble(1.2),fs(680),0.45); put(splash(1.2),fs(700),0.5)
for k in range(3): put(S.clink(),fs(770)+k*0.18,0.5)
put(chess(),fs(790),0.9); put(chess(),fs(800),0.7)
put(S.thud(),fs(880),0.9); put(S.rumble(1.4),fs(880),0.7); put(creak(1.4,60),fs(885),0.7); put(splash(1.4),fs(890),0.7)
put(creak(0.8,110),fs(925),0.4)
put(S.thud(),fs(1022),0.5)
put(S.pop(),fs(1100),0.4); put(gull(),fs(1095),1.0,0.4)
mix=np.stack([L,R],1); sfx=mix/(np.max(np.abs(mix))+1e-9)*0.9
# ---------------- music: mystery tick bed -> heartbeat build -> silence before reveal -> sting -> playful resolve
M=S.z(); BPM=110; b=60/BPM; e8=b/2
def ost(t0,t1,notes,g=0.4,oc=0):
    t=t0;k=0
    while t<t1-0.05: S.add(M,S.pluck(notes[k%len(notes)]+oc,0.4),t,g); t+=e8; k+=1
def bass(t0,t1,notes,g=0.5):
    t=t0;k=0
    while t<t1-0.05: S.add(M,S.pluck(notes[k%len(notes)]-12,0.7),t,g); t+=b; k+=1
def tk(t0,t1,g=0.2,rate=1):
    t=t0;k=0
    while t<t1: S.add(M,S.tick(k%2==0),t,g); t+=e8/rate; k+=1
def pad(t0,t1,notes,g=0.2,br=800):
    if t1-t0>0.2: S.add(M,S.pad(notes,t1-t0,br),t0,g)
ost(0,fs(200),[62,69,65,69,64,69,65,69],0.38); tk(0,fs(200),0.16); pad(0,fs(200),[50,57,62],0.2,700)
for k,n in enumerate([62,65,69,72]): S.add(M,S.musicbox(n+12,0.9),fs(100)+k*0.12,0.3)
bass(fs(200),fs(456),[50,50,53,55],0.42); ost(fs(200),fs(406),[74,69,72,69],0.25); pad(fs(406),fs(456),[48,55,60],0.22,600)
tk(fs(456),fs(530),0.2,2)
for k in range(int((fs(530)-fs(456))/0.55)): S.add(M,S.heartbeat(),fs(456)+k*0.55,0.45)
for k,n in enumerate([74,78,81,86]): S.add(M,S.musicbox(n,1.3),fs(540)+k*0.12,0.42)   # reveal twinkle (after a beat of silence)
ost(fs(595),fs(634),[74,78,81,78],0.3)
tk(fs(634),fs(676),0.22,2)
bass(fs(676),fs(796),[50,57,55,57],0.42); ost(fs(676),fs(796),[62,66,69,74,69,66],0.3)
pad(fs(796),fs(877),[50,53,57],0.22,600)
tk(fs(877),fs(1010),0.18); bass(fs(877),fs(1010),[50,50,49,49],0.4)
for k in range(int((fs(1060)-fs(1010))/0.5)): S.add(M,S.heartbeat(),fs(1010)+k*0.5,0.5)
for k,n in enumerate([74,78,81,86]): S.add(M,S.musicbox(n,1.4),fs(1072)+k*0.13,0.42)   # "no gun" twinkle
S.add(M,S.sting(57),fs(1158),0.45)
bass(fs(1160),D-0.3,[50,57,53,57],0.4); ost(fs(1165),D-0.4,[74,69,77,69],0.24)
M=S.lp(M,8000); M=M/(np.max(np.abs(M))+1e-9)
# ---------------- voice (megaphone colour on the police line) + ducking
v,vsr=sf.read('voice.wav'); v=v.astype(np.float32)
if vsr!=SR:
    import scipy.signal as ss; v=ss.resample_poly(v,SR,vsr).astype(np.float32)
a,b_=int(LF[15][0]/30*SR),int(LF[15][1]/30*SR)+SR//10
seg=v[a:b_]; seg=S.bp(np.tanh(seg*3)/3,450,3200)*2.4; v[a:b_]=seg
V=np.zeros(N,np.float32); V[:min(N,len(v))]=v[:N]
envv=np.convolve(np.abs(V),np.ones(int(0.25*SR))/(0.25*SR),'same')
duck=np.clip(1-envv/ (np.percentile(envv,90)+1e-9),0.0,1.0)
mg=0.05+0.10*duck
# drop to silence before the reveal and before 'there was no gun'
for t0,t1 in ((fs(526),fs(540)),(fs(1058),fs(1072))):
    mg[int(t0*SR):int(t1*SR)]*=0.0
mus=M*mg
out=np.stack([V*0.95+mus+sfx[:,0]*0.22, V*0.95+mus+sfx[:,1]*0.22],1)
import pyloudnorm as pyln
m=pyln.Meter(SR); lu=m.integrated_loudness(out); import warnings; warnings.filterwarnings('ignore')
out=pyln.normalize.loudness(out,lu,-13.6); out=np.tanh(out*1.15)/1.15
print('final LUFS', round(m.integrated_loudness(out),1), 'peak', round(float(np.max(np.abs(out))),3))
sf.write('mix.wav',out[:int(DUR*SR)],SR); print('mix ok', round(lu,1),'->-14')
