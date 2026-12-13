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
def rumble_far(sec):
    t=np.arange(int(sec*SR))/SR
    return fade(S.lp(noise(sec),120)*0.6*(0.6+0.4*np.sin(2*np.pi*t/2.3)**2),0.4,0.4)
def boom():
    t=np.arange(int(1.6*SR))/SR
    return (S.lp(noise(1.6),180)*np.exp(-t*3)*0.9).astype(np.float32)
def crickets(sec):
    t=np.arange(int(sec*SR))/SR
    return fade(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*14*t)>0.6)*(np.sin(2*np.pi*0.8*t)>0)*0.03,0.5,0.5).astype(np.float32)
def type_click():
    t=np.arange(int(0.05*SR))/SR
    return (S.bp(noise(0.05),1500,6000)*np.exp(-t*120)*0.6).astype(np.float32)
def ding():
    t=np.arange(int(0.8*SR))/SR
    return (np.sin(2*np.pi*2400*t)*np.exp(-t*5)*0.25).astype(np.float32)
def organ(notes,sec):
    t=np.arange(int(sec*SR))/SR; o=np.zeros_like(t)
    for n in notes:
        f=440*2**((n-69)/12); o+=np.sin(2*np.pi*f*t)+0.5*np.sin(4*np.pi*f*t)+0.25*np.sin(6*np.pi*f*t)
    return fade((o/len(notes)*0.18).astype(np.float32),0.3,0.6)
def crowd(sec,ex=0.3):
    x=S.bp(noise(sec),250,2000)*0.22; m=1+ex*np.sin(np.arange(len(x))/SR*3.1)
    return fade(x*m,0.3,0.4)
def angry(sec):
    out=np.zeros(int(sec*SR),np.float32)
    for k in range(7):
        t=np.arange(len(out))/SR; f=rng.uniform(150,300)*(1+0.2*np.sin(2*np.pi*rng.uniform(3,6)*t))
        v=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.25*(np.sin(2*np.pi*rng.uniform(0.7,1.5)*t+rng.uniform(0,6))>0)
        out+=S.bp(v.astype(np.float32),300,2200)*0.2
    return fade(out,0.2,0.5)
def twang():
    t=np.arange(int(0.5*SR))/SR
    return (np.sin(2*np.pi*120*t)*np.exp(-t*9)*0.5+np.sin(2*np.pi*240*t)*np.exp(-t*14)*0.25).astype(np.float32)
def whistle(L0=0.9):
    t=np.arange(int(L0*SR))/SR; f=1800-700*t
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*S.env(L0,0.1,0.5,0.5,0.3)*0.08).astype(np.float32)
def shimmer(L0=2.0):
    return (S.choir([69,73,76],L0)*0.35).astype(np.float32)
D=DUR
LS=[x[0] for x in LF]; LE=[x[1] for x in LF]
def swarmbuzz(sec, n=6, f0=210, g=0.25):
    t=np.arange(int(sec*SR))/SR; o=np.zeros_like(t)
    for k in range(n):
        f=f0*rng.uniform(0.85,1.25)*(1+0.03*np.sin(2*np.pi*rng.uniform(4,9)*t+rng.uniform(0,6)))
        ph=2*np.pi*np.cumsum(f)/SR; o+=(((ph/(2*np.pi))%1)*2-1)*(0.6+0.4*np.sin(2*np.pi*rng.uniform(0.5,2)*t+k))
    return fade(S.bp((o/n).astype(np.float32),180,3200)*g,0.3,0.4)
def gun():
    t=np.arange(int(0.6*SR))/SR
    return (S.bp(noise(0.6),200,6000)*np.exp(-t*14)*0.9+S.lp(noise(0.6),150)*np.exp(-t*6)*0.8).astype(np.float32)
def birds(sec):
    o=np.zeros(int(sec*SR),np.float32)
    for k in range(int(sec*1.5)):
        L0=0.25; t=np.arange(int(L0*SR))/SR; f=rng.uniform(2500,4200)+900*np.sin(2*np.pi*rng.uniform(8,16)*t)
        x=np.sin(2*np.pi*np.cumsum(f)/SR)*S.env(L0,0.02,0.1,0.4,0.1)*0.05; i=int(rng.uniform(0,sec-0.3)*SR); o[i:i+len(x)]+=x.astype(np.float32)
    return o
def run_steps(t0,t1,dt=0.16,g=0.6):
    t=t0
    while t<t1: put(step(),t,g,rng.uniform(-0.4,0.4)); t+=dt*rng.uniform(0.85,1.15)
def drop_clatter(t):
    for k in range(5): put(S.clink(),t+k*0.09,0.35,rng.uniform(-0.5,0.5)); put(S.thud(),t+k*0.11,0.3)

def engine_(sec, f0=17, g=0.4):
    t=np.arange(int(sec*SR))/SR
    pulse=(np.sin(2*np.pi*f0*t)>0.3).astype(np.float32)
    x=S.lp(noise(sec),260)*(0.35+0.65*pulse)+S.lp((np.sign(np.sin(2*np.pi*f0*2*t))*0.2).astype(np.float32),200)
    return fade(x*g,0.15,0.3)
def honk(L0=0.5,f0=330):
    t=np.arange(int(L0*SR))/SR; f=f0*(1-0.25*t/L0)
    x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.25
    return (S.bp(x.astype(np.float32),300,2500)*S.env(L0,0.02,0.2,0.7,0.1)*0.7).astype(np.float32)
def mtick(t0,t1,dt,g=0.35):
    t=t0
    while t<t1: put(chess(),t,g,0.2); t+=dt
def clock(t0,t1,g=0.3):
    t=t0
    while t<t1: put(type_click(),t,g); t+=0.5
LS=[x[0] for x in LF]; LE=[x[1] for x in LF]
sh=dict((n,(a/30,b/30)) for a,b,n in __import__('json').load(open('shots.json')))
# hook: cabs rumble past at night + honk; meter ticks
a_,b_=sh['hook_convoy']; put(engine_(b_-a_+0.6,16,0.5),a_,1.0,0.3); put(engine_(b_-a_,14,0.35),a_+0.3,1.0,-0.3); put(honk(),0.5,0.6)
put(engine_(sh['hook_cu'][1]-sh['hook_cu'][0],18,0.35),sh['hook_cu'][0],1.0)
mtick(*sh['meter_in'],0.25,0.45); put(engine_(sh['meter_in'][1]-sh['meter_in'][0],12,0.2),sh['meter_in'][0],1.0)
put(S.rustle(0.8),sh['topmap'][0]+0.1,0.6); put(boom(),sh['topmap'][0]+1.0,0.25)
a_,b_=sh['germans']; run_steps(a_,sh['german_cu'][1],0.42,0.5); put(rumble_far(sh['german_cu'][1]-a_),a_,0.5)
a_,b_=sh['off_pan']; clock(a_,sh['gal_order'][1]); put(crickets(sh['gal_tonight'][1]-a_),a_,0.6)
put(S.thud(),sh['gal_order'][0]+0.15,0.5)
a_,b_=sh['lineup']; put(engine_(sh['squeeze'][1]-a_,15,0.35),a_,1.0); run_steps(a_,b_,0.3,0.5); put(crowd(sh['squeeze'][1]-a_,0.4),a_,0.25)
for k in range(4): put(S.thud(),sh['squeeze'][0]+0.2+k*0.3,0.35,rng.uniform(-0.4,0.4))
put(creak(0.7),sh['squeeze'][0]+0.4,0.4)
put(engine_(sh['driver2'][1]-sh['pan_driver'][0],13,0.3),sh['pan_driver'][0],1.0)
a_,b_=sh['race']; put(engine_(b_-a_,20,0.55),a_,1.0,0.4); put(engine_(b_-a_,22,0.5),a_,1.0,-0.4); put(honk(0.4,360),a_+0.4,0.7); put(honk(0.5,300),a_+1.2,0.6,-0.3)
a_,b_=sh['paid']; mtick(a_,b_,0.1,0.5); put(ding(),b_-0.4,0.5); put(engine_(b_-a_,18,0.3),a_,1.0)
a_,b_=sh['silh']; put(crickets(sh['pov'][1]-a_),a_,0.9); put(engine_(b_-a_,10,0.2),a_,1.0)
a_,b_=sh['pov']; put(engine_(b_-a_,15,0.4),a_,1.0)
a_,b_=sh['marne']; put(boom(),a_+0.1,0.6); put(boom(),a_+0.9,0.45,0.4); run_steps(a_,b_,0.18,0.6); put(crowd(b_-a_,0.6),a_,0.35)
a_,b_=sh['miracle']; put(slide(0.8),a_+0.1,0.5); put(crowd(b_-a_,0.8),a_,0.55); put(bells(b_-a_) if 'bells' in globals() else crowdlaugh(b_-a_),a_+0.3,0.3)
a_,b_=sh['remember']; put(birds(sh['divein'][1]-a_),a_,0.6)
a_,b_=sh['memory']; mtick(a_,b_,0.12,0.5); mtick(a_+(b_-a_)*0.5,b_,0.05,0.35); put(engine_(b_-a_,14,0.3),a_,1.0); put(ding(),b_-0.3,0.6)
a_,b_=sh['diveout']; put(birds(b_-a_+0.3),a_,0.6)
a_,b_=sh['bill_ots']; clock(a_,sh['gal_shock'][1]); put(S.rustle(0.7),a_+0.3,0.6)
a_,b_=sh['payout']
for k in range(7): put(S.thud(),a_+0.2+k*0.22,0.45,rng.uniform(-0.5,0.5)); put(S.clink(),a_+0.3+k*0.17,0.4,rng.uniform(-0.6,0.6))
put(birds(D-a_),a_,0.7); put(crowdlaugh(1.4),a_+0.8,0.4)
mix=np.stack([L,R],1); sfx=mix/(np.max(np.abs(mix))+1e-9)*0.9

# ---------------- music: curious tick bed -> build -> silence before the twist -> sting -> playful resolve
M=S.z(); BPM=112; b=60/BPM; e8=b/2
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
ost(0,fs(LS[2]),[64,71,67,71,66,71,67,71],0.32); tk(0,fs(LS[2]),0.14); pad(0,fs(LS[3]),[52,59,64],0.2,700)
for k,n in enumerate([64,67,71,74]): S.add(M,S.musicbox(n+12,0.9),fs(LS[1])+k*0.12,0.3)
bass(fs(LS[2]),fs(LS[6]),[52,52,55,57],0.42); ost(fs(LS[4]),fs(LS[6]),[76,71,74,71],0.2)
pad(fs(LS[6]),fs(LS[10]),[52,59,64,67],0.18,900); bass(fs(LS[6]),fs(LS[10]),[52,57,55,57],0.36); ost(fs(LS[8]),fs(LS[10]),[76,79,76,74],0.2)
tk(fs(LS[10]),fs(LS[11]),0.2,2)
for k in range(int((fs(LS[11])-fs(LS[10]))/0.55)): S.add(M,S.heartbeat(),fs(LS[10])+k*0.55,0.4)
ost(fs(LS[11]),fs(LS[12]),[64,68,71,76],0.26); bass(fs(LS[11]),fs(LS[12]),[52,57,59,52],0.4)
S.add(M,S.sting(57),fs(LS[13]),0.4)
pad(fs(LS[13]),fs(LS[14]),[52,55,59],0.18,700); tk(fs(LS[13]),fs(LS[14]),0.16,2)
ost(fs(LS[14]),D-0.2,[64,68,71,76],0.26); bass(fs(LS[14]),D-0.2,[52,57,59,52],0.4)
for k,n in enumerate([76,80,83,88]): S.add(M,S.musicbox(n,1.6),fs(LE[15])-0.4+k*0.12,0.35)
M=S.lp(M,8000); M=M/(np.max(np.abs(M))+1e-9)
# ---------------- voice (megaphone colour on the police line) + ducking
v,vsr=sf.read('voice.wav'); v=v.astype(np.float32)
if vsr!=SR:
    import scipy.signal as ss; v=ss.resample_poly(v,SR,vsr).astype(np.float32)
V=np.zeros(N,np.float32); V[:min(N,len(v))]=v[:N]
envv=np.convolve(np.abs(V),np.ones(int(0.25*SR))/(0.25*SR),'same')
duck=np.clip(1-envv/ (np.percentile(envv,90)+1e-9),0.0,1.0)
mg=0.05+0.10*duck
# drop to silence before the reveal and before 'there was no gun'
for t0,t1 in ((fs(LF[12][1]),fs(LF[13][0])),):
    mg[int(t0*SR):int(t1*SR)]*=0.0
mus=M*mg
out=np.stack([V*0.95+mus+sfx[:,0]*0.22, V*0.95+mus+sfx[:,1]*0.22],1)
import pyloudnorm as pyln
m=pyln.Meter(SR); lu=m.integrated_loudness(out); import warnings; warnings.filterwarnings('ignore')
out=pyln.normalize.loudness(out,lu,-13.6); out=np.tanh(out*1.15)/1.15
print('final LUFS', round(m.integrated_loudness(out),1), 'peak', round(float(np.max(np.abs(out))),3))
sf.write('mix.wav',out[:int(DUR*SR)],SR); print('mix ok', round(lu,1),'->-14')
