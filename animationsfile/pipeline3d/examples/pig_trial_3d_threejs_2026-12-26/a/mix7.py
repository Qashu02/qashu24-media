import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/work/celkit')
from kit import sound as S
from scipy.signal import resample_poly
import pyloudnorm as pyln
NF=1682;DUR=NF/30;S.set_total(DUR+1);SR=S.SR;N=S.N;rng=np.random.default_rng(4)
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
def chirp(f0=3800,L=.12):t=T(L);ph=2*np.pi*np.cumsum(f0*(1+.4*np.sin(np.pi*t/L)))/SR;return fade(np.sin(ph)*np.sin(np.pi*t/L)*0.,.004,.01)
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
    return np.concatenate(o)*0
def boing(f=170,L=.55):
    t=T(L);ph=2*np.pi*np.cumsum(f*(1+.5*np.exp(-t*4)*np.sin(2*np.pi*13*t)+.6*t))/SR;return fade((np.sin(ph)+.4*np.sin(3*ph))*np.exp(-t*5)*.7,.004,.06)
def backfire():t=T(.4);return fade(np.tanh((S.lp(nz(.4),700)*np.exp(-t*20)*3+np.sin(2*np.pi*70*t)*np.exp(-t*16))*1.2),.001,.1)
def tuba(n,L=.3):t=T(L);f=S.hz(n);o=sum(np.sin(2*np.pi*f*k*t)/k**1.2 for k in range(1,9));return fade(S.lp(o,900)*.5*np.minimum(1,t*30),.02,.08)
def growl(L=.6,f=62,g=1):
    t=T(L);ph=2*np.pi*np.cumsum(f*(1+.25*np.sin(np.pi*t/L)+.05*np.sin(2*np.pi*23*t)))/SR;o=np.sign(np.sin(ph))*.5+np.sin(ph)+S.lp(nz(L),900)*.9;return fade(np.tanh(S.bp(o*(.6+.4*np.sin(2*np.pi*27*t)),70,1400)*1.6)*np.sin(np.pi*np.minimum(1,t/L*1.15))**.5*g,.03,.1)
def cub(L=.28,f=420):
    t=T(L);ph=2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/L)))/SR;return fade(S.bp(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph)+nz(L)*.1,250,3200)*np.sin(np.pi*t/L)*.6,.01,.05)
def horn(L=1.8,f=98):
    t=T(L);o=sum(np.sin(2*np.pi*f*r*k*t+r)/k for r in(1,1.5,2.01) for k in range(1,8));return fade(S.lp(o,1100)*.22*(1+.08*np.sin(2*np.pi*5*t)),.12,.35)
def burp(L=.38):t=T(L);ph=2*np.pi*np.cumsum(85+40*np.sin(np.pi*t/L)+14*np.sin(2*np.pi*31*t))/SR;return fade(S.bp(np.sign(np.sin(ph)),120,1100)*np.sin(np.pi*t/L)*.5,.01,.06)
def drum(f=95):t=T(.35);return fade(np.sin(2*np.pi*np.cumsum(f*(1+.8*np.exp(-t*30)))/SR)*np.exp(-t*11)*1.1,.001,.05)
def slam():t=T(.4);return fade(np.tanh(np.sin(2*np.pi*np.cumsum(120*np.exp(-t*14)+55)/SR)*np.exp(-t*12)*1.6+S.bp(nz(.4),400,3500)*np.exp(-t*55)*1.8),.001,.05)
def wood(g=1):t=T(.25);return fade((np.sin(2*np.pi*190*t)*np.exp(-t*26)+np.sin(2*np.pi*415*t)*np.exp(-t*34)*.6+S.bp(nz(.25),500,3000)*np.exp(-t*60)*.8)*g,.001,.04)
def slide(up=1,L=.35,a=260,b=720):t=T(L);q=t/L if up else 1-t/L;ph=2*np.pi*np.cumsum(a*(b/a)**q)/SR;return fade((np.sin(ph)+.25*np.sin(2*ph))*.45,.02,.06)
def purr(L):t=T(L);return fade(S.bp(nz(L),60,300)*(.5+.5*np.sin(2*np.pi*21*t))*.7,.1,.1)
def gulls(a,b,n):
    return
    for k in range(n):
        f=int(rng.uniform(a,b-12))
        for j in range(3):t=T(.22);ph=2*np.pi*np.cumsum(1250*(1+.35*np.sin(np.pi*t/.22)-.12*j))/SR;put((np.sin(ph)+.4*np.sin(2*ph))*np.sin(np.pi*t/.22)*.25,f+j*7,.5)
def water(L):t=T(L);return fade(S.lp(nz(L),700)*(.5+.5*np.sin(2*np.pi*.45*t))*.16,.2,.2)
def battle(a,b):
    put(wind(P(a,b),.6),a,.7)
    for f in range(a+4,b-6,13):put(boom(.9,.28),f+rng.uniform(0,8),.5)
def oink(L=.3,f=230,g=1):
    t=T(L);ph=2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/L)-.25*t/L))/SR;am=.55+.45*np.sign(np.sin(2*np.pi*(34+20*t/L)*t));return fade(np.tanh(S.bp((np.sign(np.sin(ph))*.6+np.sin(2*ph)*.4+nz(L)*.5)*am,220,2600)*1.5)*np.sin(np.pi*t/L)**.6*.8*g,.008,.04)
def grunt(L=.35,g=1):return oink(L,105,g)
def squeal(L=.4,f=900,g=1):
    t=T(L);ph=2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*t/L)+.05*np.sin(2*np.pi*38*t)))/SR;return fade(S.bp(np.sin(ph)+.4*np.sin(2*ph)+.25*nz(L),500,5000)*np.sin(np.pi*t/L)*.6*g,.01,.05)
def cluck(n=3):
    o=[]
    for k in range(n):
        L=.09 if k<n-1 else .22;t=T(L);ph=2*np.pi*np.cumsum((620+260*np.sin(np.pi*t/L))*np.ones(len(t)))/SR;o+=[S.bp(np.sign(np.sin(ph))*.5+np.sin(ph),400,3500)*np.sin(np.pi*t/L)*.6,np.zeros(int(.07*SR))]
    return np.concatenate(o)
def scratchq(L=.24):t=T(L);return fade(S.bp(nz(L),2200,7500)*(.4+.6*np.abs(np.sin(2*np.pi*9*t)))*.35,.01,.04)
def bell(f=520,L=2.0):t=T(L);return fade(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*d) for r,a,d in((.5,.5,1.2),(1,1,1.6),(1.2,.6,2),(1.5,.4,2.4),(2,.5,3),(2.74,.25,4)))*.35,.002,.4)
def snore2(L=.7):t=T(L);return fade(S.bp(nz(L)+np.sign(np.sin(2*np.pi*52*t))*.8,70,750)*(np.sin(2*np.pi*24*t)>-.2)*np.sin(np.pi*t/L)*.7,.05,.1)
def murmur(L,g=1):return cheer(L,.45*g)
def gav_(f,g=1.6):ev(slam(),f,g);ev(wood(),f,g*.9);ev(S.thud(),f,g*.5)
# beds
VI=((128,344),(940,1018),(1356,1500),(1626,1682));CO=((0,128),(344,940),(1018,1356),(1500,1626))
for a,b in VI:
    put(wind(P(a,b),.3),a,.5)
    for k in range(int(P(a,b)*1.6)):put(chirp(rng.uniform(2800,4200),.1),int(rng.uniform(a,b-6)),.14)
for a,b in CO:put(hum2(P(a,b)),a,1.0)
# hook
ev(oink(.28,210),3,.7);ev(slam(),46,.9);ev(murmur(1.0),50,.35)
for i in range(6):ev(oink(.17,330+45*(i%4)),96+i*4.4,1.15);ev(tap(.5),97+i*4.4,.5)
# village
ev(bell(430),130,.7);ev(bell(430),158,.5);ev(cluck(4),176,.4);ev(grunt(.4),160,.5)
ev(murmur(1.0),200,.5);ev(grunt(.45),236,.8);ev(oink(.25,190),247,.6)
steps(264,5,5,.5);ev(S.whoosh(.3),287,.8);ev(tap(1.0),290,.8);ev(S.thud(),290,.6);ev(oink(.2,260),294,.7)
ev(tracks(.42,14),314,.9);ev(clang(240,1.5),327,1.7);ev(S.thud(),327,1.0);ev(clang(250,.5),333,.5);ev(grunt(.5),337,.7)
# court
ev(slam(),350,.6);ev(S.rustle(.3),381,.5);ev(cluck(3),418,1.0)
for f in(435,441,447):gav_(f,1.5)
ev(creak(.55),488,1.0);ev(S.thud(),501,.9);ev(grunt(.35),509,.8);steps(496,5,7,.5)
ev(S.rustle(.5),540,1.2);ev(drum(110),556,.8);ev(oink(.25,220),572,.7)
for i in range(13):ev(tap(.35),603+i*4.3,.6)
for i in range(6):ev(oink(.15,340+50*(i%3)),610+i*7.6,.75)
ev(slam(),667,1.0)
for f in(674,690):ev(S.crack(),f,.45)
# silence, crickets, OINK
for f in(744,749):ev(chirp(4600,.07),f,.22)
ev(oink(.42,300),757,1.9)
for k in range(4):ev(scratchq(),788+k*8.5,1.3)
ev(S.tick(True),822,.7)
for i,h in enumerate((840,852,864,878,889)):ev(boing(210+45*i,.28),h,.7);ev(oink(.13,360+40*i),h+2,.7)
ev(oink(.2,520),929,1.1);ev(boing(330,.3),918,.5)
ev(S.whoosh(.4),966,.7);ev(tap(1.0),984,.8);ev(oink(.2,300),1001,.8);ev(cluck(2),1012,.5)
ev(squeal(.3,700),1024,.5);ev(cub(.5,430),1060,.9)
for f in range(1096,1128,8):ev(S.tick((f//8)%2==0),f,.55)
ev(snore2(.75),1132,1.4);ev(slide(1,.25,300,500),1147,.35);ev(snore2(.3),1155,1.0);ev(S.pop(),1161,1.0)
gav_(1193,2.0);ev(boom(1.0,.35),1193,.8);ev(grunt(.55),1200,1.0)
for i in range(5):ev(squeal(.16,620+60*i),1224+i*5,.35)
gav_(1284,1.9);ev(cheer(1.6),1285,1.4);ev(S.applause(1.3),1286,.9)
for i in range(9):ev(oink(.14,330+35*(i%5)),1288+i*5.5,.6)
for i in range(8):ev(oink(.12,360+40*(i%4)),1310+i*5.6,.35)
# falaise
ev(bell(520),1358,.6);steps(1416,7,6.5,.5);ev(murmur(1.2),1430,.6);ev(oink(.25,200),1455,.7)
ev(slide(1,.3,260,700),1467,.7);ev(boing(150,.5),1482,1.2);laugh(1484,4,190,.35);ev(S.clink(),1482,.5)
# the hat
ev(snore2(.35),1501,.6);ev(S.whoosh(.35),1503,.7);ev(S.pop(),1512,1.6);ev(squeal(.35,1000),1514,.9);ev(S.thud(),1528,.6)
for i in range(9):ev(tap(.5),1530+i*4.3,.8)
ev(slam(),1521,.6)
for k in range(4):ev(scratchq(),1588+k*9,1.3)
for i in range(4):ev(tap(.5),1633+i*3.5,.8)
ev(oink(.35,330),1648,1.7);ev(S.pop(),1650,1.0);ev(oink(.28,300),1662,1.3);ev(oink(.22,380),1669,1.1)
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
ost(0,94,mi,.42,[50,53,55,57]);ost(130,286,ma,.44,[50,57,55,57]);ost(305,326,mi,.40,[50,53]);ost(346,430,ma,.46,[50,57,55,57]);ost(534,740,mi,.44,[50,53,55,57]);ost(838,938,[62,66,69,74],.46,[50,57,55,57]);ost(944,1090,mi,.42,[50,53,55,57]);ost(1096,1130,[62,65,62,65],.36,None)
ost(1286,1352,ma,.55,[50,57,55,57]);ost(1360,1480,[62,66,69,74],.46,[50,57,55,57]);ost(1514,1586,[62,65,69,74],.52,[50,53,55,57]);ost(1590,1626,mi,.36,[50,53])
for k,n in enumerate([74,78,81,86]):S.add(M,S.musicbox(n,1.4),1648/30+k*.05,.4)
ost(1650,1682,ma,.5,[50,57,55,57])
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
