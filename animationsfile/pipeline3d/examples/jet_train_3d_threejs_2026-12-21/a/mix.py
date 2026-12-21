import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/work/kit')
from kit import sound as S
from scipy.signal import resample_poly
import pyloudnorm as pyln
NF=1366;DUR=NF/30;S.set_total(DUR+1);SR=S.SR;N=S.N;rng=np.random.default_rng(4)
X=S.z();F=S.z();M=S.z();nz=lambda L:rng.standard_normal(int(L*SR)).astype('f4')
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

def jet(L,g=1,p0=1,p1=1,f=2300):
    t=T(L);p=p0+(p1-p0)*t/L;ph=2*np.pi*np.cumsum(f*p)/SR
    x=S.lp(nz(L),260)*1.5+S.bp(nz(L),260,1800)*.55+S.hp(nz(L),2500)*.10;w=(np.sin(ph)+.5*np.sin(1.503*ph)+.3*np.sin(2.01*ph))*.035
    return fade((x*(.35+.65*p)*(1+.12*S.lp(nz(L),9)*6)+w)*.42*g,.06,.14)
def clack(L,rate):# wheels over rail joints: da-dum
    o=np.zeros(int(L*SR));k=0.05
    while k<L-.2:
        for d,g in((0,1),(.07,.75)):
            t=T(.12);x=(np.sin(2*np.pi*190*t)*np.exp(-t*45)+S.bp(nz(.12),500,2600)*np.exp(-t*70)*.8)*g;i=int((k+d)*SR);o[i:i+len(x)]+=x[:len(o)-i]
        k+=rate
    return o*.7
def rockhit(g=1,f=900):t=T(.12);return (np.sin(2*np.pi*f*t)*np.exp(-t*60)+S.bp(nz(.12),500,4200)*np.exp(-t*80))*g
def footgravel(f,n,d=9,g=.35):
    for k in range(n):t=T(.13);put(S.bp(nz(.13),900,5000)*np.exp(-t*26)*(.6+.4*rng.random()),f+k*d,g)
def ratchet(L,r=16):
    o=np.zeros(int(L*SR))
    for k in range(int(L*r)):x=S.tick(True);i=int(k/r*SR);o[i:i+len(x)]+=x[:len(o)-i]*.5
    return o
def crowd(L,g=1):
    t=T(L);o=np.zeros(len(t))
    for k in range(14):
        f=rng.uniform(170,420);v=2*np.pi*np.cumsum(f*(1+.06*np.sin(2*np.pi*rng.uniform(1,4)*t+k)))/SR;o+=S.bp(sum(np.sin(v*h)/h for h in range(1,9)),500,2600)*(.5+.5*np.sin(2*np.pi*rng.uniform(.6,2)*t+k))
    return fade((o/14*1.6+S.bp(nz(L),700,3000)*.10)*g,.1,.3)
def pencil():t=T(.055);return S.bp(nz(.055),2500,7500)*np.sin(np.pi*t/.055)*.5
def horn(L=.7):
    t=T(L);return fade(S.lp(sum(np.sign(np.sin(2*np.pi*f*t))for f in(311,370,466,554))*.09,2400),.04,.12)
def bonk():t=T(.3);return np.sin(2*np.pi*(520*np.exp(-t*9)+210)*t)*np.exp(-t*16)*.9+S.bp(nz(.3),300,2500)*np.exp(-t*60)*.5
# outdoor air
for a,b in((131,207),(398,484),(758,777),(1030,1149)):put(wind((b-a)/30,.7),a)
put(wind((1366-1149)/30,1.15),1149)
# 0 hook: the jet train
put(jet(1.42,1.0,.8,1),0,1.15);put(clack(1.4,.17),0,.6);put(horn(.6),1,.35);put(jet(1.5,.9,1,1.05,2700),41,1.1);put(clack(1.45,.17),41,.45)
put(plane(1.55,74),85,.9);put(jet(1.55,.45),85,.5)
# station
for f in(136,151,166):put(S.tick(False),f,.3)
put(S.drip(),158,.12);t_=T(1.3);put(jet(1.25,.8,.7,1.1,1500),170,.8);steps(173,9,3.9,.4);put(S.rustle(.4),176,.3)
# boss
put(S.rustle(.35),209,.45);put(S.tick(False),222,.3);put(S.thud(),251,.9);put(clank(.2),252,.18);put(creak(.3),256,.25)
put(S.thud(),306,1.2);put(clank(.45),306,.45);put(S.clink(),310,.25);steps(333,2,8,.35);put(S.gulp(),353,.8)
for k in range(24):put(pencil(),368+k,.45)
put(S.rustle(.3),394,.35)
# yard
footgravel(399,2,8);put(clank(.5),420,.4);put(ratchet(.35),424,.4);put(S.rustle(.35),454,.6);put(S.clink(),463,.35);put(clank(.3),470,.2)
# studio
put(clank(.25),486,.25);put(S.tick(False),498,.3);steps(518,2,10,.25);put(S.bp(nz(.35),1800,5500)*np.sin(np.pi*T(.35)/.35)*.25,528,.6);put(S.clink(),546,.18)
put(S.bp(nz(.66),500,2600)*np.sin(np.pi*T(.66)/.66)*.35,622,.6);put(clank(.2),642,.35);put(S.pop(),652,.6);put(S.musicbox(86,1.0),653,.3)
# wind tunnel
L=(758-672)/30;t=T(L);put(fade((S.bp(nz(L),180,1100)*.5+S.lp(nz(L),160)*.6)*(.75+.25*np.sin(2*np.pi*11*t)),.12,.12),672,.55);put(S.rustle(.5),700,.3);put(S.musicbox(81,1.0),738,.25)
# race
put(crowd(.95),757,.9);put(horn(.45),760,.45);put(ratchet(.2),788,.5);put(clank(.35),795,.75)
put(jet(.95,1,.25,.9,2100),788,1.1);put(jet(1.0,1.1,.85,1.1),815,1.15);put(clack(.85,.15),815,.6)
put(jet(.75,.6,1,1),840,.7);put(clack(.72,.11),840,.8);put(jet(1.1,.65,1.0,1.15),861,.7);put(clack(1.05,.10),861,.6)
for k in range(8):put(S.tick(True),862+k*2.4,.2)
put(jet(.9,1.35,.7,1.25),893,1.4);put(crowd(.8),893,.5)
# time stop: only a low hum, then everything moves again
d=T(.5);put(fade(np.sin(2*np.pi*np.cumsum(420*np.exp(-d*5)+40)/SR)*.7*np.exp(-d*2.5)),919,.8,F)
L=(970-924)/30;h=T(L);put(fade((np.sin(2*np.pi*55*h)+.6*np.sin(2*np.pi*82.5*h))*.2+S.lp(nz(L),300)*.12,.25,.06),924,.75,F)
put(jet(.32,1.2,1.1,.8),970,1.2)
# slowing down
put(jet(1.7,.5,.9,.3),978,.7);put(clank(.3),986,.7);put(clack(1.65,.2),980,.5);put(S.hp(nz(.8),2600)*np.exp(-T(.8)*3)*.35,990,.5)
# jets off
footgravel(1031,1);put(S.tick(False),1044,.2);put(ratchet(.75,14),1071,.55);put(clank(.6),1072,.7);put(creak(.7),1074,.35);put(clank(.4),1088,.25)
steps(1094,6,4,.4);put(horn(.5),1096,.22);put(crowd(.95,.6),1093,.35);put(fade(S.hp(nz(.5),2200)*.25,.02,.3),1106,.5);put(S.rustle(.5),1122,.55);put(S.pop(),1139,.25)
# snow blower
footgravel(1150,2,10,.25);put(S.rustle(.6),1182,1.0);put(flap(.6,3,7),1184,.7);put(jet(1.3,1,.2,1.0,1900),1186,.9);put(jet(1.25,.85,1,1),1216,.75)
put(jet(1.25,1.2,1,1.1),1251,1.0);put(S.hp(nz(1.2),1500)*.22*fade(np.ones(int(1.2*SR)),.1,.2),1251,.9)
put(jet(1.15,.9,1.1,.9),1288,.75)
for k in range(30):put(rockhit(rng.uniform(.3,.9),rng.uniform(500,1700)),1290+k*1.05+rng.uniform(0,.8),.42)
put(clank(.3),1299,.45);put(S.clink(),1309,.45);put(S.crack()[:int(.4*SR)],1305,.35)
put(jet(.6,.5,.8,.1),1321,.5);put(bonk(),1344,1.0);put(rockhit(.8),1353,.4);put(rockhit(.5),1359,.3);laugh(1348,4,330,.22)
# light curiosity music
b=60/116;e8=b/2
def ost(f0,f1,n,g=.4,bass=None):
    t=f0/30;k=0
    while t<f1/30-.05:
        S.add(M,S.pluck(n[k%len(n)],.4),t,g)
        if bass and k%2==0:S.add(M,S.pluck(bass[(k//2)%len(bass)]-12,.6),t,g*1.15)
        if k%2:S.add(M,S.tick(k%4==1),t,.12)
        t+=e8;k+=1
mi=[62,69,65,69,64,69,65,70];ma=[62,66,69,74,69,66,71,69]
ost(0,130,ma,.42,[50,50,57,55]);ost(131,246,mi,.36,[50,53,55,49]);ost(250,330,ma,.4,[50,57,55,57]);ost(331,484,ma,.38,[50,50,55,57]);ost(484,570,[64,67,71,67],.34,[52,55]);ost(571,672,ma,.34,[50,55]);ost(672,722,mi,.42,[50,49]);S.add(M,S.pad([50,57,62,66],1.6,1000),728/30,.22)
ost(758,912,[62,65,69,74],.48,[50,53,55,57]);ost(972,1028,ma,.4,[50,55]);ost(1030,1092,mi,.36,[50,49]);ost(1093,1148,ma,.34,[50,55]);S.add(M,S.pad([49,52,58],1.2,700),1149/30,.14);ost(1186,1288,[62,66,69,74],.46,[50,57,55,57]);ost(1288,1342,[62,65,69,74],.42,[50,53])
for k,n in enumerate([74,78,81,86]):S.add(M,S.musicbox(n,1.4),1348/30+k*.1,.4)
M=S.lp(M,8000)
e=np.ones(N);a,c,q=int(917/30*SR),int(925/30*SR),int(970/30*SR);e[a:c]=np.linspace(1,0,c-a)**2;e[c:q]=0
st=S.z()
X=X*e+F+st;M=M*(.15+.85*e)
v,vs=sf.read('voice.wav');v=resample_poly(v,SR,vs);v=np.pad(v,(0,max(0,N-len(v))))[:N]
me=pyln.Meter(SR);L=me.integrated_loudness
def to(x,l):return x*10**((l-L(x))/20)
X=np.tanh(X*.8)/.8
v=to(v,-15);X=to(X,-20);M=to(M,-27)
k=int(.12*SR);en=np.convolve(abs(v),np.ones(k)/k,'same');d=1-.5*np.clip(en/.07,0,1)
m=v+(X+M)*d;m=to(m,-14);m=np.where(abs(m)>.8,np.sign(m)*(.8+.18*np.tanh((abs(m)-.8)/.18)),m)
m=m[:int(DUR*SR)];m[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))
sf.write('mix.wav',np.stack([m,m],1),SR);print(L(m),abs(m).max(),len(m)/SR,'voice vs bed',L(v),L(X*d),L(M*d))
