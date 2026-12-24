import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/work/celkit')
from kit import sound as S
from scipy.signal import resample_poly
import pyloudnorm as pyln
NF=1292;DUR=NF/30;S.set_total(DUR+1);SR=S.SR;N=S.N;rng=np.random.default_rng(4)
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
# air beds
for a,b in((0,104),(903,1021)):put(wind(P(a,b),1.5),a,1.0)
put(wind(P(137,225),1.0),137,.8);put(wind(P(1199,1223),1.4),1199,.9)
for a,b in((225,304),(439,678),(1021,1152)):
    put(wind(P(a,b),.35),a,.6)
    for k in range(int(P(a,b)*1.2)):put(chirp(rng.uniform(3000,4400),.1),int(rng.uniform(a,b-6)),.14)
put(hum2(P(304,439)),304,1.0)
# hook
put(creak(.35),6,.22);put(creak(.4),30,.25);put(flapc(.4),47,.6);put(creak(.3),66,.18)
for f in(80,94):put(chirp(1500,.22),f,.45)
# 1942 bomber + jump
put(eng(P(104,172),46),104,1.0);put(eng(P(172,205),46,.35),172,.6)
for f in(140,148,156):put(flapc(.45),f,.9);
put(S.rustle(.5),172,.4);put(flapc(.5),204,.7);put(creak(.3),212,.3)
put(boom(.9,.5),236,.9);put(S.thud(),236,1.3);put(clank(.6),237,.9);put(clank(.3),243,.4)
steps(255,2,7,.35);put(S.rustle(.4),268,.35)
for k,n in enumerate([62,57]):S.add(M,S.pluck(n-12,.7),(291+k*6)/30,.7)
# office
steps(305,5,7.5,.45);put(S.tick(True),345,.3);put(S.tick(False),356,.3);put(S.thud(),371,1.0);put(S.clink(),372,.35)
put(creak(.3),400,.35);put(S.thud(),414,.6);put(tap(.8),414,.8);steps(424,2,6,.35)
# wings on
put(strain(.6),439,.5);put(S.thud(),457,1.5);put(clank(.5),457,.8);put(creak(.5),460,.6);put(creak(.4),484,.3)
put(creak(.6),499,.7);put(S.thud(),500,.8);put(strain(.6),503,.45)
# out goes everything
put(snap(),529,.45);put(clank(.5),552,1.2);put(S.thud(),552,.6);put(clank(.3),556,.4)
put(S.thud(),568,1.1);put(clank(.3),569,.5)
for k in range(3):put(S.clink(),570+k*2.2,.5)
put(S.clink(),590,.6);put(S.crack(),590,.35);put(S.clink(),593,.4)
steps(597,4,6,.45)
for f in(600,608,616):put(S.gulp(),f,.35)
put(creak(.3),640,.3);put(tap(.9),652,.8);put(S.rustle(.3),652,.6);laugh(665,4,150,.25)
# test day
put(eng(P(678,781),44),678,1.15);put(eng(P(696,781),58,.5),696,.6);put(tracks(P(729,760),13),729,.8);put(strain(.7),731,.8);put(cheer(1.0),753,.8);put(creak(.4),757,.4)
put(eng(P(781,888),52,1.0),781,1.1);put(hiss(P(781,853),1.2),781,.8)
for f in(784,793,806,822,838,858):put(boom(.35,.35),f,.45)
for f in(803,808,813):put(beep(1300,.06),f,.35)
put(strain(1.1),853,.7)
put(snap(),890,1.6);put(S.clink(),891,.3)
# alone in the sky
for k,n in enumerate([69,68,67,66,65]):S.add(M,S.pluck(n-12,.5),(905+k*5)/30,.45)
put(creak(.5),906,.4);put(S.gulp(),940,.7);put(chirp(1500,.25),952,.5);put(chirp(1300,.2),960,.4)
put(clank(.3),970,.5);put(tracks(P(971,1021),16),971,1.0);put(tracks(P(1021,1044),14),1021,1.1)
put(S.thud(),1026,1.5);put(boom(.8,.4),1026,.8);put(clank(.4),1027,.6);put(S.thud(),1031,.7);put(S.rustle(.8),1030,.8)
S.add(M,S.musicbox(81,1.2),1046/30,.5);S.add(M,S.musicbox(86,1.2),1050/30,.5)
put(creak(.4),1064,.7);put(S.thud(),1079,1.5);put(clank(.5),1080,.7);put(S.crack(),1080,.5);put(tracks(P(1068,1119),11,.8),1068,.7);laugh(1107,4,170,.22)
# today
put(eng(P(1152,1199),40,1.0),1152,1.1);put(strain(1.4),1153,.9);put(hiss(1.4),1152,.7)
for f in(1158,1170,1183,1192):put(boom(.35,.35),f,.45)
put(eng(P(1223,1262),26,.45),1223,.5);put(tracks(P(1223,1257),11,.8),1223,.8);put(hiss(2.2,1.0),1223,.7);put(beep(420,.12),1240,.5);put(beep(420,.16),1245,.5)
laugh(1257,3,170,.2);put(creak(.4),1258,.7);put(clank(.4),1262,.5);put(S.thud(),1280,1.6);put(clank(.7),1280,1.2);put(clank(.3),1285,.6);put(clank(.2),1289,.4)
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
ost(0,104,ma,.45,[50,57,55,57]);ost(104,225,mi,.38,[50,53,55,57]);ost(304,370,mi,.34,[50,53]);ost(384,525,ma,.42,[50,57,55,57]);ost(525,621,[62,65,69,74],.45,[50,53,55,57]);ost(621,665,mi,.34,[50,53])
ost(678,781,[62,66,69,74],.46,[50,57,55,57]);ost(781,888,[62,65,68,71],.44,[50,53,56,59]);ost(970,1026,[62,65,69,74],.46,[50,53,55,57]);ost(1062,1119,ma,.44,[50,57,55,57]);ost(1119,1199,mi,.34,[50,53,55,57]);ost(1199,1257,ma,.46,[50,57,55,57])
for k,n in enumerate([74,78,81,86]):S.add(M,S.musicbox(n,1.4),1282/30+k*.06,.4)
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
from scipy.signal import resample_poly as rp
def tp(x):return abs(rp(x,4,1)).max()
lim=10**(-1.5/20);e=np.abs(rp(m,4,1));e=np.pad(e,(0,(-len(e))%4)).reshape(-1,4).max(1)[:len(m)]
gn=np.minimum(1,lim/np.maximum(e,1e-6));w=int(.004*SR);from scipy.ndimage import minimum_filter1d,uniform_filter1d
m=m*uniform_filter1d(minimum_filter1d(gn,2*w+1),w);print('true peak dB',20*np.log10(tp(m)))
sf.write('mix.wav',np.stack([m,m],1),SR);print(L(m),abs(m).max(),len(m)/SR,'voice vs bed',L(v),L(X*d),L(M*d))
