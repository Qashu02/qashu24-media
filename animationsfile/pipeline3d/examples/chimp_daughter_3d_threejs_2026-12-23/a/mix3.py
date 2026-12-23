import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/work/celkit')
from kit import sound as S
from scipy.signal import resample_poly
import pyloudnorm as pyln
NF=1429;DUR=NF/30;S.set_total(DUR+1);SR=S.SR;N=S.N;rng=np.random.default_rng(4)
import json,re
_W=json.loads(re.search(r'window.WARP=(\[.*?\]\]);',open('/home/claude/work/v/data.js').read()).group(1))
def _inv(o):
    for i in range(1,len(_W)):
        a,b=_W[i-1],_W[i]
        if o<=b[1]:return a[0]+(b[0]-a[0])*((o-a[1])/(b[1]-a[1]) if b[1]>a[1] else 0)
    return _W[-1][0]
_add=S.add
def _wadd(buf,x,t,g=1):return _add(buf,x,_inv(t*30)/30,g)
X=S.z();F=S.z();M=S.z();S.add=_wadd;nz=lambda L:rng.standard_normal(int(L*SR)).astype('f4')
def fade(x,a=.05,b=.1):
    x=np.array(x,'f4');n,m=int(a*SR),int(b*SR);x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
T=lambda L:np.arange(int(L*SR))/SR
def put(x,f,g=1,b=None):S.add(X if b is None else b,np.asarray(x,'f4'),f/30,g)
def wind(L,g=1):t=T(L);return fade((S.bp(nz(L),200,900)*.10*(.6+.4*np.sin(2*np.pi*t/1.7))+S.lp(nz(L),220)*.09)*g,.06,.1)
def flap(L,n=12,r=9):# many leathery wings
    t=T(L);o=np.zeros(len(t))
    for k in range(n):
        f=r*rng.uniform(.8,1.3);e=np.maximum(0,np.sin(2*np.pi*f*t+rng.uniform(0,6)))**4;o+=S.bp(nz(L),rng.uniform(200,500),rng.uniform(1200,2600))*e*rng.uniform(.4,1)
    return fade(o/np.sqrt(n)*.8,.05,.1)
def squeak(f0=4200,L=.07):t=T(L);ph=2*np.pi*np.cumsum(f0*(1-.35*t/L))/SR;return fade((np.sin(ph)+.3*np.sin(2*ph))*np.sin(np.pi*t/L)*.35,.004,.01)
def squeaks(f,n=3,g=.4,d=4,f0=3600):
    for k in range(n):put(squeak(f0*rng.uniform(.85,1.2)),f+k*d+rng.uniform(0,2),g)
def steps(f,n,d=9,g=.4):
    for k in range(n):t=T(.09);put(S.lp(nz(.09),900)*np.exp(-t*50),f+k*d,g)
def plane(L,f=62):
    t=T(L);o=sum(np.sin(2*np.pi*f*k*t*(1+.004*j)+j)/k for k in range(1,9)for j in(0,1));return fade((S.lp(o,700)*.12*(1+.4*np.sin(2*np.pi*13*t))+S.bp(nz(L),150,800)*.12),.1,.15)
def boom(L=2.2,g=1):
    t=T(L);a=S.lp(nz(L),180)*np.exp(-t*2.2)*3.2+S.bp(nz(L),150,2500)*np.exp(-t*5)*1.0+np.sin(2*np.pi*np.cumsum(70*np.exp(-t*3)+28)/SR)*np.exp(-t*2.6)*1.0+S.hp(nz(L),2500)*np.exp(-t*18)*.5
    return fade(np.tanh(a*1.1)*g,.002,.3)
def firef(L):
    t=T(L);o=S.bp(nz(L),120,900)*.16
    for k in range(int(L*16)):
        i=rng.integers(0,len(o)-900);o[i:i+700]+=rng.standard_normal(700)*np.exp(-np.arange(700)/90)*rng.uniform(.1,.5)
    return fade(o,.06,.15)
def creak(L=.6):t=T(L);ph=2*np.pi*np.cumsum(260+180*np.sin(np.pi*t/L)+40*np.sin(2*np.pi*17*t))/SR;return fade(S.bp(np.sign(np.sin(ph))*(np.sin(2*np.pi*31*t)>-.2),300,2600)*.22,.04,.1)
def snore(L=.6):t=T(L);return fade(S.bp(nz(L),90,700)*(np.sin(2*np.pi*24*t)>0)*np.sin(np.pi*t/L)*.6)
def drill(L):t=T(L);ph=2*np.pi*np.cumsum(1900+700*np.sin(2*np.pi*1.4*t))/SR;return fade((np.sin(ph)+.5*np.sign(np.sin(ph*.5)))*.12,.05,.1)
def beep(f=1500,L=.07):t=T(L);return fade(np.sin(2*np.pi*f*t)*.35,.004,.02)
def clank(L=.5):t=T(L);return sum(np.sin(2*np.pi*q*t)*np.exp(-t*d)/(i+1)for i,(q,d)in enumerate(((320,9),(790,13),(1430,16),(2330,20))))*.6+S.bp(nz(L),300,4000)*np.exp(-t*45)*.6
def laugh(f,n=5,f0=190,g=.3):
    for k in range(n):t=T(.11);fr=f0*(1-.04*k);put(S.bp(sum(np.sin(2*np.pi*fr*h*t)/h for h in range(1,12))+nz(.11)*.3,400,2600)*np.sin(np.pi*t/.11)*.6,f+k*4.4,g)
def cheer(L,g=1):
    t=T(L);o=np.zeros(len(t))
    for k in range(14):
        f=rng.uniform(170,420);o+=S.bp(nz(L),f,f*3.2)*(.6+.4*np.sin(2*np.pi*rng.uniform(2,5)*t+k))
    return fade(o/4*g,.08,.3)
def rifle():t=T(.9);return fade(np.tanh((S.hp(nz(.9),900)*np.exp(-t*40)*3+S.lp(nz(.9),400)*np.exp(-t*7)*1.5)*1.2),.001,.3)
def scratch(L):t=T(L);return fade(S.bp(nz(L),2500,7000)*(np.sin(2*np.pi*7*t)>0)*.25)
def carve(L):t=T(L);return fade(S.bp(nz(L),1500,5000)*np.maximum(0,np.sin(2*np.pi*2.6*t))**3*.5)
def chirp(f0=3800,L=.12):t=T(L);ph=2*np.pi*np.cumsum(f0*(1+.4*np.sin(np.pi*t/L)))/SR;return fade(np.sin(ph)*np.sin(np.pi*t/L)*.3,.004,.01)
def hum(L):t=T(L);return fade((np.sin(2*np.pi*60*t)*.3+S.lp(nz(L),400)*.3)*.25,.2,.2)
def tone(L,g=1):return fade(S.lp(nz(L),300)*.05*g+S.bp(nz(L),80,200)*.03*g,.3,.3)
def bark(f0=520,L=.16,g=1):
    t=T(L);pf=f0*(1.25-.5*t/L);ph=2*np.pi*np.cumsum(pf)/SR;src=np.sign(np.sin(ph))*.5+np.sin(ph)
    o=S.bp(src,500,2600)*.7+S.bp(nz(L),700,3000)*.25;e=np.minimum(1,t/.012)*np.exp(-t*14);return fade(o*e*g*1.6,.002,.03)
def tap(g=.4):t=T(.06);return S.bp(nz(.06),600,3000)*np.exp(-t*90)*g
def kiss():t=T(.12);return fade(S.bp(nz(.12),1200,5000)*np.exp(-((t-.04)/.012)**2)*.6+S.hp(nz(.12),3000)*np.exp(-t*80)*.3,.002,.02)
def clap():t=T(.08);return S.bp(nz(.08),800,4000)*np.exp(-t*70)*.8
def crick(L):t=T(L);o=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>.3)*(np.sin(2*np.pi*.9*t)>0);return fade(o*.05,.2,.2)
def chew(L):t=T(L);return fade(S.bp(nz(L),300,1800)*np.maximum(0,np.sin(2*np.pi*4.5*t))**3*.5,.02,.05)
put(tone(55),0,1.0)
for k in range(16):put(chirp(rng.uniform(2800,4600),.12),int(rng.uniform(1290,1490)),.22)
for k in range(9):put(chirp(rng.uniform(3000,4200),.1),int(rng.uniform(20,540)),.12)
for k in range(9):put(chirp(rng.uniform(3000,4200),.1),int(rng.uniform(600,1160)),.12)
put(S.clink(),18,.3);put(S.clink(),62,.25);put(S.rustle(.4),110,.3);put(S.rustle(.3),160,.3)
put(bark(470,.15),199,.55);put(bark(430,.12),206,.4)
put(scratch(1.4),222,.35);put(S.rustle(.4),258,.6);put(scratch(.8),275,.3);put(S.rustle(.3),305,.3)
steps(343,6,8,.4);put(creak(.7),389,.5);steps(393,3,9,.35)
put(tap(),447,.5);put(tap(),457,.5);put(creak(.4),480,.3);put(S.rustle(.4),500,.35)
put(crick((593-550)/30),550,1.0);put(kiss(),562,.6);put(kiss(),579,.6)
put(S.rustle(.4),596,.5);steps(605,2,10,.45);put(S.rustle(.3),700,.3)
for k in range(6):put(clap(),737+k*4,.45)
put(S.clink(),766,.35);put(S.clink(),772,.3);put(clank(.35),802,.55);put(clank(.2),808,.3)
put(S.clink(),806,.35);put(S.drip(),812,.4);put(S.drip(),820,.3);put(S.gulp(),814,.35)
put(tap(.3),843,.5);put(creak(.9),849,.6)
for f in(885,897,909):put(scratch(.2),f,.6);put(S.tick(True),f+4,.3)
laugh(928,5,170,.28);put(S.clink(),982,.25);put(S.clink(),1003,.22)
put(bark(500,.16),1056,.8);put(S.clink(),1062,.4);put(S.rustle(.4),1060,.4)
put(S.clink(),1120,.25);put(S.clink(),1140,.25)
put(bark(540,.16),1223,1.0);put(bark(520,.14),1238,.9);put(bark(560,.15),1256,.9);put(bark(520,.13),1270,.8)
put(bark(340,.15),1300,.45);put(bark(560,.13),1309,.5);put(bark(330,.14),1318,.45);put(bark(570,.13),1324,.5)
for f in range(1428,1462,6):put(tap(.25),f,.4)
put(chew(.9),1466,.6);put(S.rustle(.3),1496,.4)
put(S.rustle(.3),1612,.4);put(clank(.3),1632,.6);put(S.thud(),1632,.5);put(creak(.3),1640,.25)
# light curiosity music
b=60/112;e8=b/2
def ost(f0,f1,n,g=.4,bass=None):
    t=f0/30;k=0
    while t<f1/30-.05:
        S.add(M,S.pluck(n[k%len(n)],.4),t,g)
        if bass and k%2==0:S.add(M,S.pluck(bass[(k//2)%len(bass)]-12,.6),t,g*1.15)
        if k%2:S.add(M,S.tick(k%4==1),t,.12)
        t+=e8;k+=1
mi=[62,69,65,69,64,69,65,70];ma=[62,66,69,74,69,66,71,69]
ost(0,190,ma,.4,[50,57,55,57]);ost(216,389,mi,.38,[50,53,55,57]);ost(389,550,ma,.42,[50,57,55,57]);S.add(M,S.pad([50,57,62,66],1.4,900),552/30,.12)
ost(593,734,mi,.36,[50,50,53,55]);ost(734,972,[62,66,69,74],.45,[50,57,55,57]);ost(972,1170,mi,.36,[50,53,55,57])
for k in range(3):S.add(M,S.heartbeat(),(1172+k*16)/30,.45)
S.add(M,S.sting(57),1220/30,.22);ost(1288,1494,ma,.42,[50,57,55,57]);ost(1494,1582,mi,.34,[50,53])
for k,n in enumerate([74,78,81,86]):S.add(M,S.musicbox(n,1.4),1586/30+k*.11,.45)
M=S.lp(M,8000)
X=X+F
v,vs=sf.read('voice.wav');v=resample_poly(v,SR,vs);v=np.pad(v,(0,max(0,N-len(v))))[:N]
me=pyln.Meter(SR);L=me.integrated_loudness
def to(x,l):return x*10**((l-L(x))/20)
X=np.tanh(X*.8)/.8
v=to(v,-15);X=to(X,-22.5);M=to(M,-27)
k=int(.12*SR);en=np.convolve(abs(v),np.ones(k)/k,'same');d=1-.5*np.clip(en/.07,0,1)
m=v+(X+M)*d;m=to(m,-14);m=np.where(abs(m)>.8,np.sign(m)*(.8+.18*np.tanh((abs(m)-.8)/.18)),m)
S.add=_add;m=m[:int(DUR*SR)];m[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))
sf.write('mix.wav',np.stack([m,m],1),SR);print(L(m),abs(m).max(),len(m)/SR,'voice vs bed',L(v),L(X*d),L(M*d))
