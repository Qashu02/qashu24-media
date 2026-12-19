import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/work/kit')
from kit import sound as S
from scipy.signal import resample_poly
import pyloudnorm as pyln
NF=1339;DUR=NF/30;S.set_total(DUR+1);SR=S.SR;N=S.N;rng=np.random.default_rng(4)
X=S.z();M=S.z();nz=lambda L:rng.standard_normal(int(L*SR)).astype('f4')
def fade(x,a=.05,b=.1):
    x=np.array(x,'f4');n,m=int(a*SR),int(b*SR);x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
T=lambda L:np.arange(int(L*SR))/SR
def put(x,f,g=1):S.add(X,np.asarray(x,'f4'),f/30,g)
def sea(L):t=T(L);return fade(S.bp(nz(L),180,1500)*.13*(.45+.55*np.sin(2*np.pi*t/2.3)**2)+S.lp(nz(L),250)*.12,.08,.12)
def gull(L=.5,f=1500):
    t=T(L);o=np.zeros(len(t))
    for k in range(2):
        a=k*.24;u=np.clip((t-a)/.2,0,1);fr=f*(1+.35*np.sin(np.pi*u));ph=2*np.pi*np.cumsum(fr)/SR;o+=(np.sin(ph)+.5*np.sin(2*ph)+.25*np.sin(3*ph))*np.sin(np.pi*u)
    return (o*.16).astype('f4')
def bark(f0=230,L=.22):
    t=T(L);fr=f0*(1+.5*np.sin(np.pi*t/L));ph=2*np.pi*np.cumsum(fr)/SR;x=np.sign(np.sin(ph))*.5+np.sin(2*ph)*.5+nz(L)*.35
    return fade(S.bp(x,350,2200)*np.sin(np.pi*t/L)**.6*.9,.01,.05)
def barks(f,n=2,g=.5,f0=230):
    for k in range(n):put(bark(f0*(1+.05*(k%2))),f+k*8,g)
def splash(L=.8):t=T(L);return (S.bp(nz(L),400,5000)*np.exp(-t*5)*np.minimum(1,t/.02)*.8+S.lp(nz(L),300)*np.exp(-t*8)*.8).astype('f4')
def steps(f,n,d=9,g=.5):
    for k in range(n):t=T(.09);put(S.lp(nz(.09),900)*np.exp(-t*50),f+k*d,g)
def clang(L=1.2):t=T(L);return (sum(np.sin(2*np.pi*q*t)*np.exp(-t*d)/(i+1)for i,(q,d)in enumerate(((410,4),(987,6),(1630,8),(2710,11))))*.7+S.bp(nz(L),300,4000)*np.exp(-t*35)).astype('f4')
def under(L):t=T(L);return fade(S.lp(nz(L),240)*.5*(.7+.3*np.sin(2*np.pi*.7*t)),.06,.1)
def bubs(f,n,g=.3):
    for k in range(n):
        t=T(.08);q=rng.uniform(400,1100);put(np.sin(2*np.pi*(q+3500*t)*t)*np.exp(-t*40),f+rng.uniform(0,30),g*rng.uniform(.4,1))
def ping(L=1.3):t=T(L);return S.reverb((np.sin(2*np.pi*980*t)*np.exp(-t*5)*.6).astype('f4'),1.5,2.5)
def engine(L,r=8):t=T(L);return fade(S.lp(nz(L),200)*(np.sin(2*np.pi*r*t)>0)*.7,.05,.1)
def crowd(L,g=1):
    t=T(L);o=S.bp(nz(L),250,1800)*.25
    for q in(140,190,230,300,170):o+=S.bp(nz(L),q*2,q*9)*(np.sin(2*np.pi*rng.uniform(3,5)*t+rng.uniform(0,6))>.1)*.12
    return fade(S.reverb(o.astype('f4'),1,2.2)[:len(t)]*g,.1,.3)
def whistle(L=.35):t=T(L);return fade(np.sin(2*np.pi*(2300+120*np.sign(np.sin(2*np.pi*28*t)))*t)*.4,.01,.05)
def horn(L=1.1):t=T(L);return fade(S.lp(sum(np.sin(2*np.pi*q*k*t)/k for q in(110,138)for k in range(1,9)),900)*.3,.08,.3)
# ambience
for a,b in((0,156),(238,334),(571,596),(662,790),(850,892),(923,973)):put(sea((b-a)/30),a,1.0)
for f in(4,40,70,100,262,690,735,855,876,930):put(gull(.5,rng.uniform(1300,1700)),f,.4)
for a,b in((156,238),(354,503),(973,1091)):put(fade(S.bp(nz((b-a)/30),200,1200)*.05,.1,.1),a);put(gull(.5),a+12,.16)
for a,b in((503,571),(789,850),(892,923)):put(under((b-a)/30),a,.9);bubs(a,14)
put(horn(),0,.5);put(splash(),13,.7);barks(20,2,.35);put(splash(),50,.6);barks(68,2,.5);put(engine(1,11),95,.7);barks(134,2,.55,260)
put(S.thud(),157,.6);steps(186,2,6,.3)
put(S.heartbeat(),216,.7);put(S.heartbeat(),228,.8)
for f in(242,256):put(splash(.4),f,.3)
put(S.drip(),268,.4);put(clang(),319,1.1);put(splash(),320,.8);put(S.crack(),319,.6)
steps(355,5,10.7,.6);put(S.pop(),434,.6);barks(438,2,.5,260);put(S.clink(),470,.2)
put(engine(.6,6),503,.5);put(ping(),520,.6);put(ping(),533,.4);put(engine(.9,9),545,.7)
put(S.rustle(.3),572,.4);put(S.gulp(),584,.8);barks(589,1,.4,260)
put(S.reverb(sea(2.2),1.6,2),596,.9);put(S.reverb(crowd(2.1,.6),1.5,2)[:int(2.1*SR)],598,.5);put(S.reverb(splash(),1.2,2.5),634,.9);barks(644,1,.5,260)
put(horn(),664,.5);put(engine(.8,11),706,.7);put(S.tick(True),732,.7);put(S.tick(False),748,.7);put(whistle(),764,.8);barks(766,2,.4)
for f in(783,785,787):put(splash(),f,.6)
for f in(814,820,828):put(fade(S.bp(nz(.5),200,900)*np.sin(np.pi*T(.5)/.5)*.6),f,.6)
for f in(895,901,908,914):put(S.gulp(),f,.6)
for k in range(5):put(S.tick(k%2==0),925+k*8,.5)
t=T(.8)
for f in(948,962):put(fade(S.bp(nz(.6),90,700)*(np.sin(2*np.pi*24*T(.6))>0)*np.sin(np.pi*T(.6)/.6)*.6),f,.5) # snore
put(S.thud(),998,.9);put(S.thud(),1021,.5);put(S.hit(50,.8),1040,.5);barks(1056,1,.3,170);put(S.pop(),1070,.5)
put(S.applause(1.9),1091,.6);put(crowd(1.7),1119,.6);put(S.applause(1.2),1207,.8);put(crowd(1.3),1207,.6);barks(1210,3,.35,250);put(S.applause(2.0),1280,1.0);put(crowd(2.0),1280,.7);barks(1284,2,.55,260)
put(S.clink(),1291,.4)
# curiosity music (plucks, ticks, pads)
b=60/112;e8=b/2
def ost(f0,f1,n,g=.4,bass=None):
    t=f0/30;k=0
    while t<f1/30-.05:
        S.add(M,S.pluck(n[k%len(n)],.4),t,g)
        if bass and k%2==0:S.add(M,S.pluck(bass[(k//2)%len(bass)]-12,.6),t,g*1.15)
        if k%2:S.add(M,S.tick(k%4==1),t,.12)
        t+=e8;k+=1
mi=[62,69,65,69,64,69,65,70];ma=[62,66,69,74,69,66,71,69]
ost(0,155,mi,.42,[50,50,53,55]);ost(156,232,[62,65,61,65],.3,[50,49]);ost(240,312,mi,.4,[50,53,55,57])
ost(354,503,ma,.38,[50,57,55,57]);S.add(M,S.pad([50,57,62,66],5,800),354/30,.15);ost(503,596,[64,67,71,67,66,71,69,71],.38,[52,52,55,57]);ost(596,660,ma,.38,[55,50])
ost(662,730,mi,.42,[50,50,53,55])
for k in range(4):S.add(M,S.heartbeat(),(730+k*9)/30,.6)
ost(777,846,[62,65,69,74],.5,[50,53,55,57]);ost(892,970,[67,71,74,71],.36,[55,50]);
for k,n in enumerate([62,61,60,59]):S.add(M,S.pluck(n-12,.6),(999+k*5)/30,.5)
ost(1064,1140,[62,65,69,65],.34,[50,49,48,47]);S.add(M,S.sting(57),1147/30,.25)
ost(1147,1320,ma,.45,[50,57,55,57]);S.add(M,S.pad([50,57,62,66],5.6,1000),1147/30,.2)
for k,n in enumerate([74,78,81,86]):S.add(M,S.musicbox(n,1.4),1314/30+k*.11,.45)
M=S.lp(M,8000)
v,vs=sf.read('voice.wav');v=resample_poly(v,SR,vs);v=np.pad(v,(0,max(0,N-len(v))))[:N]
me=pyln.Meter(SR);L=me.integrated_loudness
def to(x,l):return x*10**((l-L(x))/20)
X=np.tanh(X*.8)/.8
v=to(v,-15);X=to(X,-24);M=to(M,-27)
k=int(.12*SR);en=np.convolve(abs(v),np.ones(k)/k,'same');d=1-.5*np.clip(en/.07,0,1)
m=v+(X+M)*d;m=to(m,-14);m=m/max(1,1);m=np.where(abs(m)>.8,np.sign(m)*(.8+.18*np.tanh((abs(m)-.8)/.18)),m)
m=m[:int(DUR*SR)];m[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))
sf.write('mix.wav',np.stack([m,m],1),SR);print(L(m),abs(m).max(),len(m)/SR,'voice vs bed',L(v),L(X*d),L(M*d))
