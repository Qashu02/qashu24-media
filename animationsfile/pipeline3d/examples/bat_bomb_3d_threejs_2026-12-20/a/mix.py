import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/work/kit')
from kit import sound as S
from scipy.signal import resample_poly
import pyloudnorm as pyln
NF=1303;DUR=NF/30;S.set_total(DUR+1);SR=S.SR;N=S.N;rng=np.random.default_rng(4)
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
for a,b in((0,140),(512,667),(667,812),(900,926),(952,974),(1164,1303)):put(wind((b-a)/30),a)
put(flap(1.1,4),0,.5);squeaks(4,3,.35);put(fade(S.lp(nz(1.1),500)*.2+np.sin(2*np.pi*9*T(1.1))*0),34,.6);steps(36,4,7);put(clank(.3),34,.25);put(S.clink(),70,.15)
put(clank(),91,.6);put(creak(.35),91,.5);squeaks(97,7,.45,2.4);put(flap(.9,2,11),114,.9);squeaks(122,2,.5)
put(S.whoosh(),137,.5);put(drill(1.9),142,.55);put(S.sting(57),198,.18);squeaks(204,2,.35);put(S.whoosh(),222,.5)
for f in range(232,262,7):put(S.tick(False),f,.12)
squeaks(266,3,.4);put(beep(),270,.4);put(beep(),286,.4)
put(fade(S.bp(nz(.9),2500,7000)*(np.sin(2*np.pi*7*T(.9))>0)*.25),304,.6);put(S.rustle(.5),337,.5);put(S.whoosh(.2),371,.4);put(S.thud(),378,1.2);put(clank(.25),378,.25)
put(S.whoosh(),399,.5);put(S.reverb(flap(2.1,20),1,2)[:int(2.1*SR)],402,.8);squeaks(404,9,.3,4);put(S.whoosh(.25),412,.35);put(S.whoosh(.25),425,.35)
for f in(440,452,460):put(S.drip(),f,.35)
squeaks(446,3,.15,6)
put(S.reverb(wind(1.6,1.2),1,2)[:int(1.6*SR)],466,.9)
for f in range(468,488,3):put(S.tick(True),f,.16)
put(snore(),491,.5);put(S.whoosh(),509,.5)
put(plane(1.95),512,1.0);put(clank(),538,.6);t=T(1.0);put(fade(np.sin(2*np.pi*np.cumsum(1700-900*t)/SR)*.12,.05,.05),540,.9);put(S.whoosh(.45),571,.9);put(clank(.4),575,.4);put(plane(1.2),570,.25)
for f in(596,612,628,645):put(snore(),f,.5)
put(S.whoosh(),664,.5);steps(668,6,9.5,.4);put(creak(.8),692,.8);squeaks(706,4,.25,5);put(flap(2.6,8),731,.4);squeaks(745,4,.25,12)
put(S.reverb(flap(.6,24),1,2)[:int(.6*SR)],808,1.3);squeaks(809,7,.45,2)
# time stop
d=T(.55);put(fade(np.sin(2*np.pi*np.cumsum(420*np.exp(-d*5)+40)/SR)*.8*np.exp(-d*2.5)),822,.9,F)
L=(892-828)/30;h=T(L);put(fade((np.sin(2*np.pi*55*h)+.6*np.sin(2*np.pi*82.5*h)+.25*np.sin(2*np.pi*220*h+2*np.sin(2*np.pi*.8*h)))*.2+S.lp(nz(L),300)*.12,.3,.06),828,.8,F)
for f in range(832,890,15):put(S.reverb(np.pad(S.tick(f%2==0),(0,SR))*.8,1,3),f,.5,F)
for f in(847,853):steps(f,1)
for f in(875,881,887):steps(f,1)
r=T(.35);put(S.bp(nz(.35),300,5000)*(r/.35)**4*.5,881.5,1,F);put(S.hit(48,.9),892,.8,F)
put(flap(1.2,26),892,1.3);squeaks(893,9,.45,2);put(flap(.9,16),926,.5)
for k in range(6):put(beep(1500+60*k),926+k*8,.5)
for k in range(3):put(S.heartbeat(),952+k*8,.6)
put(beep(2000,.12),970,.6)
put(boom(2.6),975,1.9);put(boom(1.4,.8),981,.9);put(boom(1.2,.7),985,.7);put(firef(1.9),990,1.0)
for i in range(10):put(clank(.4),1000+rng.uniform(0,30),.2)
steps(1001,9,3,.4);put(firef(.7),1029,.4);put(flap(.4,2),1029,.6);squeaks(1038,2,.4);put(beep(1800),1043,.5);put(beep(2000),1046,.5);put(boom(2.0),1049,1.7)
for i in range(6):put(clank(.5),1058+rng.uniform(0,14),.35)
put(firef(1.2),1066,.6);put(firef(1.3),1100,.9);put(S.clink(),1104,.2);put(S.whoosh(.2),1134,.4);put(S.thud(),1141,1.3);put(clank(.25),1141,.3)
put(S.whoosh(),1161,.5);put(firef(1.2),1164,.5);put(flap(2,5),1164,.35);put(S.pop(),1214,.3);put(flap(.4,2),1232,.7);put(S.pop(),1241,.6);squeaks(1246,2,.4)
put(flap(1.3,8),1262,.4);laugh(1282,5,190,.35);laugh(1285,4,260,.22);squeaks(1288,3,.3)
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
ost(0,140,mi,.42,[50,50,53,55]);ost(141,225,[64,67,71,67],.36,[52,55]);ost(225,302,ma,.38,[50,57,55,57]);ost(303,377,mi,.4,[50,53,55,57]);S.add(M,S.pad([50,57,62,66],2.4,900),377/30,.2)
ost(402,512,mi,.4,[50,50,53,55]);ost(512,592,[62,65,69,74],.45,[50,53,55,57]);S.add(M,S.pad([52,57,60],1.2,700),594/30,.12);ost(627,667,ma,.4,[55,50]);ost(667,727,[62,65,61,65],.36,[50,49])
for k in range(4):S.add(M,S.heartbeat(),(735+k*18)/30,.45)
ost(775,818,[62,65,69,74],.45,[50,53]);ost(894,950,[62,65,69,74,69,65],.42,[50,53,55,57]);ost(1000,1064,[62,65,69,74],.45,[50,53,55,57])
for k,n in enumerate([62,61,60,59]):S.add(M,S.pluck(n-12,.6),(1106+k*7)/30,.55)
S.add(M,S.sting(57),1141/30,.2);ost(1164,1234,mi,.4,[50,50,53,55]);ost(1236,1296,ma,.45,[50,57,55,57]);S.add(M,S.pad([50,57,62,66],2.2,1000),1236/30,.2)
for k,n in enumerate([74,78,81,86]):S.add(M,S.musicbox(n,1.4),1281/30+k*.11,.45)
M=S.lp(M,8000)
e=np.ones(N);a,c,q=int(820/30*SR),int(828/30*SR),int(892/30*SR);e[a:c]=np.linspace(1,0,c-a)**2;e[c:q]=0
st=S.z();[S.add(st,(lambda t:S.lp(nz(.09),900)*np.exp(-t*50))(T(.09)),f/30,.6)for f in(848,854,875,881,887)]
X=X*e+F+st;M=M*(.15+.85*e)
v,vs=sf.read('voice.wav');v=resample_poly(v,SR,vs);v=np.pad(v,(0,max(0,N-len(v))))[:N]
me=pyln.Meter(SR);L=me.integrated_loudness
def to(x,l):return x*10**((l-L(x))/20)
X=np.tanh(X*.8)/.8
v=to(v,-15);X=to(X,-22.5);M=to(M,-27)
k=int(.12*SR);en=np.convolve(abs(v),np.ones(k)/k,'same');d=1-.5*np.clip(en/.07,0,1)
m=v+(X+M)*d;m=to(m,-14);m=np.where(abs(m)>.8,np.sign(m)*(.8+.18*np.tanh((abs(m)-.8)/.18)),m)
m=m[:int(DUR*SR)];m[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))
sf.write('mix.wav',np.stack([m,m],1),SR);print(L(m),abs(m).max(),len(m)/SR,'voice vs bed',L(v),L(X*d),L(M*d))
