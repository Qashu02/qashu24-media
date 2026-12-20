import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/work/kit')
from kit import sound as S
import pyloudnorm as pyln
DUR=5.0;S.set_total(DUR+1);SR=S.SR;N=S.N;rng=np.random.default_rng(3)
A=S.z();B=S.z();nz=lambda L:rng.standard_normal(int(L*SR)).astype('f4');T=lambda L:np.arange(int(L*SR))/SR
def fade(x,a=.02,b=.1):
    x=np.array(x,'f4');n,m=int(a*SR),int(b*SR);x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
def put(b,x,f,g=1):S.add(b,np.asarray(x,'f4'),f/30,g)
def gull(f0=1500):
    t=T(.5);o=np.zeros(len(t))
    for k in range(2):
        u=np.clip((t-k*.24)/.2,0,1);ph=2*np.pi*np.cumsum(f0*(1+.35*np.sin(np.pi*u)))/SR;o+=(np.sin(ph)+.5*np.sin(2*ph)+.25*np.sin(3*ph))*np.sin(np.pi*u)
    return o*.12
t=T(5);sea=S.bp(nz(5),180,1500)*.1*(.45+.55*np.sin(2*np.pi*t/2.3)**2)+S.lp(nz(5),250)*.1
put(A,fade(sea,.1,.1),0);put(A,gull(),5);put(A,gull(1700),126);put(A,gull(1350),138)
# falling whistle, crash, planks, splat
u=T(1.0);put(A,fade(np.sin(2*np.pi*np.cumsum(1500-900*u)/SR)*.16*u,.05,.02),1)
c=T(.9);crash=S.bp(nz(.9),150,3500)*np.exp(-c*9)*1.3+S.lp(nz(.9),140)*np.exp(-c*6)*2.2;put(A,crash,31)
for i in range(9):
    q=T(.12);put(A,np.sin(2*np.pi*rng.uniform(300,900)*q)*np.exp(-q*45)+S.bp(nz(.12),500,3000)*np.exp(-q*50),31+rng.uniform(0,10),.35)
e=np.ones(N);a,b=int(44/30*SR),int(54/30*SR);e[a:b]=np.linspace(1,0,b-a)**2;e[b:int(116/30*SR)]=0;A=A*e
# time stop: downward sweep, low hum, ticks, own steps stay
d=T(.55);put(B,fade(np.sin(2*np.pi*np.cumsum(420*np.exp(-d*5)+40)/SR)*.8*np.exp(-d*2.5)),45)
L=(116-50)/30;h=T(L);hum=(np.sin(2*np.pi*55*h)+.6*np.sin(2*np.pi*82.5*h)+.25*np.sin(2*np.pi*220*h+2*np.sin(2*np.pi*.8*h)))*.22+S.lp(nz(L),300)*.12;put(B,fade(hum,.3,.06),50)
for f in range(56,114,15):put(B,S.reverb(np.pad(S.tick(f%2==0),(0,SR))*.8,1,3),f,.6)
for k in range(1,9):
    f=k*np.pi*5.8;q=T(.1)
    if f<150:put(B,S.lp(nz(.1),900)*np.exp(-q*45),f,.75)
r=T(.35);put(B,S.bp(nz(.35),300,5000)*(r/.35)**4*.5,105.5)
# resume hit, fish slaps
put(B,S.hit(48,1.0),116,.9);put(B,crash*.5,116,.6)
for i in range(22):
    q=T(.09);put(B,S.lp(nz(.09),1400)*np.exp(-q*55),rng.uniform(121,141),.55*rng.uniform(.5,1))
x=(A+B)[:int(DUR*SR)];x[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))
m=pyln.Meter(SR);x*=10**((-15-m.integrated_loudness(x))/20);x=np.tanh(x*1.0)*.95;sf.write('s.wav',np.stack([x,x],1),SR);print(m.integrated_loudness(x),abs(x).max())
