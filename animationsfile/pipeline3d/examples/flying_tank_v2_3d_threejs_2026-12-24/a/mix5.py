import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/work/celkit')
from kit import sound as S
from scipy.signal import resample_poly
import pyloudnorm as pyln
NF=1765;DUR=NF/30;S.set_total(DUR+1);SR=S.SR;N=S.N;rng=np.random.default_rng(4)
X=S.z();F=S.z();M=S.z();nz=lambda L:rng.standard_normal(int(L*SR)).astype('f4')
def fade(x,a=.05,b=.1):
    x=np.array(x,'f4');n,m=min(len(x)//2,int(a*SR)),min(len(x)//2,int(b*SR));x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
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

def eng(L,f=48,g=1):
    t=T(L);o=sum(np.sin(2*np.pi*f*k*(1+.006*j)*t+j*k)/k for k in range(1,10) for j in(0,1,2));return fade((S.lp(o,900)*.10*(1+.35*np.sin(2*np.pi*11*t))+S.bp(nz(L),120,900)*.14)*g,.12,.18)
def tracks(L,r=15,g=1):
    t=T(L);o=S.bp(nz(L),600,3200)*np.maximum(0,np.sin(2*np.pi*r*t))**6*.55+S.lp(nz(L),260)*.35+S.bp(np.sign(np.sin(2*np.pi*38*t)),60,500)*.10;return fade(o*g,.05,.12)
def tap(g=.4):t=T(.06);return S.bp(nz(.06),600,3000)*np.exp(-t*90)*g
def snap():t=T(.35);return fade((S.hp(nz(.35),1500)*np.exp(-t*60)*2.2+np.sin(2*np.pi*np.cumsum(900*np.exp(-t*9)+120)/SR)*np.exp(-t*12)*.8),.001,.05)
def strain(L):t=T(L);ph=2*np.pi*np.cumsum(95+40*t/L+6*np.sin(2*np.pi*9*t))/SR;return fade(S.bp(np.sign(np.sin(ph))*(np.sin(2*np.pi*23*t)>-.4),180,1500)*.22,.08,.1)
def hiss(L,g=1):return fade(S.hp(nz(L),2200)*.12*g,.08,.2)
def flapc(L=.35):t=T(L);return fade(S.bp(nz(L),180,1200)*np.exp(-t*7)*(1+.8*np.sin(2*np.pi*17*t))*.9,.004,.05)
def hum2(L):return fade(S.lp(nz(L),300)*.05+S.bp(nz(L),80,200)*.03,.2,.2)

P=lambda a,b:(b-a)/30
E=S.z()
def ev(x,f,g=1):S.add(E,np.asarray(x,'f4'),f/30,g)
def clang(f0=310,L=1.3,b=1.0):
    t=T(L);o=sum(a*np.sin(2*np.pi*f0*r*t+i)*np.exp(-t*d) for i,(r,a,d) in enumerate(((1,.9,3.5),(1.51,.7,4.2),(2.32,.8,5),(2.94,.5,6),(3.71,.5,7.5),(5.2,.35,10),(6.8,.25,14))))
    return fade(np.tanh((o*.55+S.bp(nz(L),800,7000)*np.exp(-t*60)*1.6*b+S.lp(nz(L),220)*np.exp(-t*22)*2.2*b)*.9),.001,.2)
def whistle(L,f0=2100,f1=420):
    t=T(L);q=t/L;f=f0*(f1/f0)**(q**1.15)*(1+.012*np.sin(2*np.pi*7*t));ph=2*np.pi*np.cumsum(f)/SR
    return fade((np.sin(ph)+.18*np.sin(2*ph)+S.bp(nz(L),900,2600)*.10)*(.25+.75*q)*.55,.05,.02)
def crash(L=2.6):
    t=T(L);o=boom(L,1.25)+S.lp(nz(L),90)*np.exp(-t*3)*3
    o[:len(clang(190,1.8))]+=clang(190,1.8)*.9
    for k in range(9):
        c=clang(rng.uniform(380,1300),.5,.5)*rng.uniform(.15,.5)*np.exp(-k*.12);i=int(rng.uniform(.08,1.2)*SR);o[i:i+len(c)]+=c[:max(0,len(o)-i)]
    for k in range(40):
        c=S.bp(nz(.05),1500,6000)*np.exp(-T(.05)*80);i=int((.1+rng.uniform(0,1)**1.4*1.5)*SR);o[i:i+len(c)]+=c*rng.uniform(.1,.4)
    return fade(np.tanh(o*1.1),.001,.4)
def honk(f=233,L=.32):
    t=T(L);o=sum(np.sin(2*np.pi*f*r*k*t)/k for r in(1,1.26) for k in range(1,9));return fade(np.tanh(S.bp(o,200,3000)*.7)*.8,.012,.05)
def tweet(n=2,f0=3300):
    o=[]
    for k in range(n):
        L=.10;t=T(L);ph=2*np.pi*np.cumsum(f0*(1+.35*np.sin(np.pi*t/L)-.1*k))/SR;o+=[np.sin(ph)*np.sin(np.pi*t/L)*.5,np.zeros(int(.05*SR))]
    return np.concatenate(o)
def boing(f=170,L=.55):
    t=T(L);ph=2*np.pi*np.cumsum(f*(1+.5*np.exp(-t*4)*np.sin(2*np.pi*13*t)+.6*t))/SR;return fade((np.sin(ph)+.4*np.sin(3*ph))*np.exp(-t*5)*.7,.004,.06)
def backfire():t=T(.4);return fade(np.tanh((S.lp(nz(.4),700)*np.exp(-t*20)*3+np.sin(2*np.pi*70*t)*np.exp(-t*16))*1.2),.001,.1)
def tuba(n,L=.3):t=T(L);f=S.hz(n);o=sum(np.sin(2*np.pi*f*k*t)/k**1.2 for k in range(1,9));return fade(S.lp(o,900)*.5*np.minimum(1,t*30),.02,.08)
CUT=[47,118,190,242,278,317,347,435,482,556,608,661,700,740,796,831,900,939,990,1042,1098,1144,1207,1243,1303,1339,1374,1425,1470,1500,1533,1570,1606,1643,1692]
for i,c in enumerate(CUT):
    if c not in(242,1144):put(S.whoosh(.36),c-6,.42+.08*(i%2))
# air beds
for a,b in((0,190),(317,347),(1042,1425)):put(wind(P(a,b),1.3),a,.9)
for a,b in((190,236),(262,317),(347,482),(661,939),(1470,1692)):
    put(wind(P(a,b),.3),a,.5)
    for k in range(int(P(a,b)*1.1)):put(chirp(rng.uniform(3000,4400),.1),int(rng.uniform(a,b-6)),.13)
put(hum2(P(482,661)),482,1.0)
# 0 hook: wood creaks, bird, then it drops
ev(creak(.35),6,.3);ev(creak(.45),30,.35);ev(flapc(.4),40,.5);ev(tweet(2),56,.55);ev(flapc(.25),66,.3);ev(tweet(1),80,.5)
ev(whistle(.75,1700,500),101,.75);ev(tweet(3,2700),108,.6)
# 1942
put(eng(P(118,192),46),118,1.0)
for f in(137,142,147):ev(flapc(.45),f,1.1)
# the tank falls ... CRASH
ev(whistle(P(197,237)),197,1.0);ev(crash(),236,1.45);ev(S.thud(),236,1.4);ev(clang(520,.6,.4),252,.35);ev(clang(700,.5,.3),262,.25)
for k in range(8):ev(clang(420+20*(k%3),.18,.4),279+k*3.2,.22)
ev(clang(380,.9),312,.6);ev(clang(430,.4,.5),317,.3)
# parachutes, landing, crew
put(S.rustle(.8),318,.6);ev(flapc(.6),320,1.0)
ev(S.thud(),358,1.5);ev(clang(260,.7),358,.65);ev(S.rustle(.6),362,.6);put(S.whoosh(.9),384,.8);ev(S.thud(),408,.6);ev(S.rustle(.5),412,.5)
for k,n in enumerate([62,57]):S.add(M,tuba(n-14,.3),(474+k*7)/30,.55)
# office: ticking clock, idea ding, wings land on the model
for k in range(7):put(S.tick(k%2==0),486+k*8,.35)
S.add(E,S.musicbox(88,1.4),538/30,.9);S.add(E,S.musicbox(93,1.4),541/30,.7)
ev(creak(.5),574,.45);ev(S.thud(),590,1.0);ev(tap(1.0),590,1.2);ev(clang(900,.4,.3),590,.25)
ev(boing(150,.45),652,.45)
# too heavy
ev(strain(.8),664,.8);ev(creak(.7),668,.8);ev(strain(.5),688,.6)
# out goes everything: CLANG, clatter, glass
ev(S.whoosh(.4),715,.8);ev(clang(300,1.3),731,1.35);ev(S.thud(),731,.9);ev(clang(340,.5),737,.5)
ev(S.whoosh(.35),744,.7);ev(S.thud(),757,1.0);ev(clang(240,.5),757,.6)
for k in range(5):ev(clang(1150+130*(k%3),.35,.4),758+k*2.6,.5)
ev(S.whoosh(.35),772,.7);ev(S.crack(),786,1.0);ev(S.clink(),786,1.2);ev(S.crack(),789,.8);ev(S.clink(),790,1.0);ev(S.clink(),794,.6)
steps(797,4,8,.5)
for f in(800,807,814,821):ev(S.gulp(),f,.8)
ev(boing(120,.6),826,.35)
for k,n in enumerate([50,49]):S.add(M,tuba(n,.35),(886+k*9)/30,.6)
# test day
put(eng(P(939,1044),44),939,1.3);put(eng(P(952,1044),60,.5),952,.8);ev(backfire(),941,.8);ev(backfire(),947,.6)
put(tracks(P(990,1018),13),990,.9);ev(strain(1.0),988,.8);ev(cheer(1.4),1015,1.1);ev(S.applause(1.0),1018,.7);ev(creak(.4),1018,.4)
# engines cooking
put(eng(P(1042,1150),52,1.0),1042,1.2);put(S.sizzle(P(1044,1144)),1044,1.0);put(hiss(P(1044,1144),1.2),1044,.8)
for f in(1044,1053,1062,1078,1093,1112,1132):ev(backfire(),f,.85)
# SNAP
ev(strain(.25),1142,.8);ev(rifle(),1149,.9);ev(snap(),1149,1.8);ev(S.whoosh(.5),1151,.9);put(eng(P(1150,1200),52,.35),1150,.6)
ev(creak(.4),1209,.5);ev(tweet(2),1216,.6);ev(flapc(.25),1220,.35);ev(tweet(1),1240,.55)
put(eng(1,40,0),1243,0);ev(whistle(P(1283,1339),1500,520),1283,.45);ev(tweet(3,2900),1291,.6);ev(flapc(.3),1306,.5);ev(tweet(1),1330,.5)
S.add(E,S.musicbox(84,1.2),1351/30,.8);S.add(E,S.musicbox(91,1.2),1354/30,.6)
# tracks in the air
ev(backfire(),1376,1.0);ev(clang(330,.5),1378,.7);put(tracks(P(1379,1470),16),1379,1.5);put(eng(P(1379,1470),36,.6),1379,1.0)
for f,g in((1438,1.6),(1450,1.0),(1459,.6)):ev(S.thud(),f,g);ev(boom(.7,.4),f,g*.7);ev(clang(270,.5),f+1,g*.45);ev(boing(130+(f-1438)*3,.4),f+2,.35)
ev(creak(.5),1461,.6);put(tracks(P(1470,1486),8,.6),1468,.6)
ev(flapc(.3),1479,.6);ev(boing(260,.3),1488,.45);ev(tweet(2),1491,.8)
# wings off
ev(creak(.4),1502,.9);ev(S.crack(),1510,.8);ev(S.thud(),1519,1.2);ev(S.crack(),1520,1.0);ev(clang(210,.7),1520,.6);ev(S.rustle(.5),1521,.7)
put(tracks(P(1512,1570),11,.9),1512,1.0);put(eng(P(1512,1570),34,.45),1512,.7);ev(tweet(1),1546,.6);ev(honk(262,.18),1556,.5);ev(honk(262,.25),1562,.5)
for k,n in enumerate([57,56,55,54]):S.add(M,tuba(n-5,.28),(1574+k*7.5)/30,.55)
for k,n in enumerate([74,78,81,86]):S.add(E,S.musicbox(n,1.4),1619/30+k*.05,.55)
# the plane gives up
put(eng(P(1643,1676),24,.7),1643,1.0);put(S.sizzle(P(1643,1692)),1643,.7)
for f in(1645,1654,1662,1671):ev(backfire(),f,.7)
ev(creak(.35),1670,.9);ev(whistle(.3,1200,600),1674,.4);ev(clang(260,1.6),1684,1.6);ev(S.thud(),1684,1.4);ev(clang(300,.7),1690,.8);ev(clang(330,.5),1695,.5);ev(clang(350,.4),1698,.3)
put(tracks(P(1692,1712),9,.8),1692,.8);put(eng(P(1692,1765),30,.35),1692,.7)
ev(honk(233,.16),1737,.9);ev(honk(233,.34),1743,1.0);ev(tweet(2),1753,.8)
# music
b=60/120;e8=b/2
def ost(f0,f1,n,g=.4,bass=None):
    t=f0/30;k=0
    while t<f1/30-.05:
        S.add(M,S.pluck(n[k%len(n)],.4),t,g)
        if bass and k%2==0:S.add(M,S.pluck(bass[(k//2)%len(bass)]-12,.6),t,g*1.15);S.add(M,tuba(bass[(k//2)%len(bass)]-12,.2),t,g*.45)
        if k%2:S.add(M,S.tick(k%4==1),t,.12)
        t+=e8;k+=1
mi=[62,69,65,69,64,69,65,70];ma=[62,66,69,74,69,66,71,69]
ost(0,100,ma,.45,[50,57,55,57]);ost(118,196,mi,.40,[50,53,55,57]);ost(278,435,mi,.36,[50,53,55,57]);ost(482,536,mi,.34,[50,53]);ost(558,606,ma,.44,[50,57,55,57]);ost(661,828,[62,65,69,74],.45,[50,53,55,57]);ost(831,884,mi,.34,[50,53]);ost(902,1042,[62,66,69,74],.48,[50,57,55,57])
ost(1042,1142,[62,65,68,71],.46,[50,53,56,59]);ost(1355,1438,[62,65,69,74],.50,[50,53,55,57]);ost(1474,1570,ma,.46,[50,57,55,57]);ost(1606,1672,ma,.46,[50,57,55,57])
for k,n in enumerate([74,78,81,86]):S.add(M,S.musicbox(n,1.4),1754/30+k*.05,.4)
M=S.lp(M,8000)
X=X+F
v,vs=sf.read('voice.wav');v=resample_poly(v,SR,vs);v=np.pad(v,(0,max(0,N-len(v))))[:N]
me=pyln.Meter(SR);L=me.integrated_loudness
def to(x,l):return x*10**((l-L(x))/20)
X=np.tanh(X*.8)/.8
E=np.tanh(E*.9)/.9
def pk(x,l):return x*10**((l-L(x))/20)
v=to(v,-15);X=to(X,-26);E=to(E,-19.5);M=to(M,-28)
k=int(.10*SR);en=np.convolve(abs(v),np.ones(k)/k,'same');d=1-.5*np.clip(en/.07,0,1);d2=1-.35*np.clip(en/.07,0,1)
m=v+(X+M)*d+E*d2;m=to(m,-14);m=np.where(abs(m)>.8,np.sign(m)*(.8+.18*np.tanh((abs(m)-.8)/.18)),m)
m=m[:int(DUR*SR)];m[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))
from scipy.signal import resample_poly as rp
def tp(x):return abs(rp(x,4,1)).max()
lim=10**(-1.5/20);e=np.abs(rp(m,4,1));e=np.pad(e,(0,(-len(e))%4)).reshape(-1,4).max(1)[:len(m)]
gn=np.minimum(1,lim/np.maximum(e,1e-6));w=int(.004*SR);from scipy.ndimage import minimum_filter1d,uniform_filter1d
m=m*uniform_filter1d(minimum_filter1d(gn,2*w+1),w);print('true peak dB',20*np.log10(tp(m)))
sf.write('mix.wav',np.stack([m,m],1),SR);print(L(m),abs(m).max(),len(m)/SR,'voice vs bed',L(v),L(X*d),L(M*d))
