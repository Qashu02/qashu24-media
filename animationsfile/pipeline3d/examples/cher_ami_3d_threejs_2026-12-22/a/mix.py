import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/work/kit')
from kit import sound as S
from scipy.signal import resample_poly
import pyloudnorm as pyln
NF=1407;DUR=NF/30;S.set_total(DUR+1);SR=S.SR;N=S.N;rng=np.random.default_rng(4)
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
for a,b in((0,62),(726,752),(897,1000),(1309,1407)):put(wind((b-a)/30,1.2),a)
for a,b in((62,192),(238,726),(752,897),(1000,1130)):put(wind((b-a)/30,.6),a)
put(hum(1.4),192,.5);put(hum((1309-1130)/30),1130,.5)
put(flap(2.0,2,8.5),0,.9);put(boom(1.4,.5),6,.6);put(boom(1.8,.9),20,1.1);put(S.rustle(.6),23,.6);put(flap(.9,2,11),34,.9);put(boom(1.2,.4),48,.6)
put(S.rustle(.4),64,.5);put(creak(.4),76,.35)
put(cheer(2.9),95,.9);steps(97,10,8,.35);put(S.clink(),194,.25)
put(S.rumble(2.0),240,.35);steps(274,3,9,.3);put(clank(.3),300,.2);put(S.rustle(.5),326,.4);put(clank(.35),334,.35);put(clank(.3),346,.25)
t=T(1.1);put(fade(np.sin(2*np.pi*np.cumsum(1500-800*t)/SR)*.12*(t/1.1)**2,.05,.02),363,1.0)
put(boom(2.4),396,1.7);put(S.thud(),406,.7);put(boom(2.2),416,1.6);put(S.thud(),424,.6);put(boom(1.4,.4),452,.4);put(boom(1.4,.4),484,.35)
for f in(516,534,552,562):put(boom(1.8,1.1),f,1.4);put(clank(.4),f+5,.35)
put(boom(1.6,.5),604,.6);put(scratch(.6),634,.7);put(scratch(.5),654,.5);put(S.rustle(.4),650,.5)
put(creak(.4),668,.5);put(S.rustle(.5),674,.5)
put(boom(2.6),703,1.8);put(S.thud(),716,.6);put(flap(2.0,2,10),705,.9);put(S.rustle(.7),752,.6);put(S.rustle(.9),780,.7)
put(creak(.6),823,.5);put(flap(.4,2,11),836,.4);put(S.rustle(.4),853,.4)
for k in range(2):put(chirp(520,.35),860+k*13,.25)
put(rifle(),884,1.3);put(S.thud(),900,.5);put(S.rustle(.6),900,.8);put(flap(3.4,2,9),899,.9)
put(flap(.5,2,11),1000,.8);put(S.thud(),1014,.6);put(creak(.3),1015,.3)
for k in range(6):put(chirp(rng.uniform(3200,4400)),1028+k*5+rng.uniform(0,3),.35)
put(carve(1.25),1056,.9)
for f in(1096,1105,1115,1125):put(S.tick(True),f,.35)
steps(1164,5,7,.4);put(S.clink(),1203,.3);put(S.drip(),1214,.35);put(S.rustle(.4),1226,.4)
put(S.thud(),1282,1.3);put(clank(.25),1282,.3);laugh(1295,4,190,.3);laugh(1297,3,260,.22)
put(flap(3.2,2,8.5),1309,.8)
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
ost(0,192,mi,.42,[50,50,53,55]);ost(192,238,[64,67,71,67],.3,[52,55]);ost(238,390,mi,.4,[50,53,55,57])
ost(434,501,mi,.36,[50,50,53,55]);ost(501,580,[62,65,69,74],.42,[50,53,55,57]);ost(634,702,ma,.4,[50,57,55,57]);ost(726,820,[62,65,69,74],.45,[50,53,55,57])
for k in range(3):S.add(M,S.heartbeat(),(824+k*18)/30,.45)
ost(914,1000,[62,65,69,74],.45,[50,53]);S.add(M,S.pad([50,57,62,66],1.4,900),1026/30,.18);ost(1056,1130,ma,.42,[50,57,55,57])
for k,n in enumerate([62,61,60,59]):S.add(M,S.pluck(n-12,.6),(1137+k*7)/30,.55)
ost(1166,1242,mi,.36,[50,50,53,55]);S.add(M,S.sting(57),1282/30,.22);ost(1309,1407,ma,.45,[50,57,55,57])
for k,n in enumerate([74,78,81,86]):S.add(M,S.musicbox(n,1.4),1290/30+k*.11,.45)
M=S.lp(M,8000)
X=X+F
v,vs=sf.read('voice.wav');v=resample_poly(v,SR,vs);v=np.pad(v,(0,max(0,N-len(v))))[:N]
me=pyln.Meter(SR);L=me.integrated_loudness
def to(x,l):return x*10**((l-L(x))/20)
X=np.tanh(X*.8)/.8
v=to(v,-15);X=to(X,-22.5);M=to(M,-27)
k=int(.12*SR);en=np.convolve(abs(v),np.ones(k)/k,'same');d=1-.5*np.clip(en/.07,0,1)
m=v+(X+M)*d;m=to(m,-14);m=np.where(abs(m)>.8,np.sign(m)*(.8+.18*np.tanh((abs(m)-.8)/.18)),m)
m=m[:int(DUR*SR)];m[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))
sf.write('mix.wav',np.stack([m,m],1),SR);print(L(m),abs(m).max(),len(m)/SR,'voice vs bed',L(v),L(X*d),L(M*d))
