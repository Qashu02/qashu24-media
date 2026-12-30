import sys;sys.path.insert(0,'/home/claude/work/common');exec(open('/home/claude/work/common/mixlib.py').read())
import re
def tuba(n,L=.3):t=T(L);return np.zeros(len(t))
CUT=[int(x) for x in re.findall(r'^\[(\d+),\(f',open('../shots3.js').read(),re.M)]+[NF];c=lambda i:CUT[i];LN=lambda a,b:(CUT[b]-CUT[a])/30
def ting(f=2600,L=1.0):t=T(L);return fade(sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*d)/(i+1) for i,(r,d) in enumerate(((1,4),(1.51,6),(2.3,9))))*.45,.001,.2)
def moz(L,f=430,g=1):t=T(L);ph=2*np.pi*np.cumsum(f*(1+.10*np.sin(2*np.pi*.9*t+f)+.03*np.sin(2*np.pi*5.3*t)))/SR;return fade((np.sin(ph)+.6*np.sin(2*ph)+.35*np.sin(3*ph)+.15*np.sin(4*ph))*(.55+.45*np.sin(2*np.pi*.7*t+f*.1))*.16*g,.12,.18)
def wings(L,n=10,r=8,g=1):return flap(L,n,r)*g
def cricket(L):t=T(L);return fade(np.sin(2*np.pi*3100*t)*np.maximum(0,np.sin(2*np.pi*19*t))**2*(np.sin(2*np.pi*1.25*t)>.35)*.10,.1,.2)
def frog(f=150,L=.26):t=T(L);return fade(S.bp(sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,14))*(.5+.5*np.sin(2*np.pi*38*t)),250,1500)*np.sin(np.pi*t/L)**.6*.45,.01,.05)
def snorez(L=.55):t=T(L);return fade(S.bp(nz(L),300,1400)*np.sin(np.pi*t/L)**2*.35+np.sin(2*np.pi*np.cumsum(520+160*t/L)/SR)*np.sin(np.pi*t/L)**2*.12,.03,.08)
# own waltz: clarinet-like reed, flute, plucked bass and chords. no brass
def reed(m,L,g=1):f=440*2**((m-69)/12);t=T(L);v=1+.004*np.sin(2*np.pi*5.2*t);ph=2*np.pi*np.cumsum(f*v)/SR;return fade((np.sin(ph)+.42*np.sin(3*ph)+.18*np.sin(5*ph)+.07*np.sin(7*ph))*.32*g,.025,.07)
def flute(m,L,g=1):f=440*2**((m-69)/12);t=T(L);v=1+.006*np.sin(2*np.pi*5.6*t);ph=2*np.pi*np.cumsum(f*v)/SR;return fade((np.sin(ph)+.18*np.sin(2*ph))*.30*g+S.bp(nz(L),f*.9,min(9000,f*2.2))*.03*g,.03,.08)
def pl_(m,L=.35,g=1):f=440*2**((m-69)/12);t=T(L);return fade(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(6+2.5*k))/k for k in range(1,7))*.5*g,.002,.05)
def waltz(a,b,g=1,lo=350,hi=3600,cr=1):
    n=int((b-a)/30*SR);o=np.zeros(n+SR);bt=9.2/30;mel=[(76,2),(79,1),(84,3),(83,1),(81,1),(79,1),(77,3),(74,2),(77,1),(83,3),(81,1),(79,1),(77,1),(76,3)];ch_=[(48,60,64,67),(48,60,64,67),(43,59,62,65),(41,57,60,65),(43,59,62,65),(43,59,62,65),(43,59,62,65),(48,60,64,67)]
    def add(x,t):
        i=int(t*SR);
        if i<n:e=min(len(o)-i,len(x));o[i:i+e]+=x[:e]
    t=0;k=0
    while t<n/SR:
        m,l=mel[k%len(mel)];add(reed(m-12,l*bt*.8,.4),t);add(pl_(m,.4,.8),t);add(flute(m,l*bt*.95,.8),t);t+=l*bt;k+=1
    q=0;t=0
    while t<n/SR:
        C_=ch_[q%8];add(pl_(C_[0],.5,1.5),t)
        for j in(1,2):
            for z in C_[1:]:add(pl_(z,.22,.55),t+j*bt)
        add(S.hp(nz(.05),5000)*np.exp(-T(.05)*60)*.12,t+bt);add(S.hp(nz(.05),5000)*np.exp(-T(.05)*60)*.12,t+2*bt);t+=3*bt;q+=1
    o=S.bp(o[:n],lo,hi)
    if cr:
        o=np.tanh(o*1.6)*.8+S.hp(nz(n/SR),2500)[:n]*.012
        for _ in range(int(n/SR*14)):i=rng.integers(0,n-60);o[i:i+40]+=rng.standard_normal(40)*np.exp(-np.arange(40)/8)*rng.uniform(.05,.22)
    return fade(o*g,.05,.12)
def buzz(L,f=230,g=1):return moz(L,f,g*1.3)
def click(g=1):t=T(.05);return fade(S.bp(nz(.05),1400,5200)*np.exp(-t*110)*.9*g,.001,.02)
def web(m,L=.6):return pl_(m,L,1.1)
def yarn(L=.3):t=T(L);return fade(S.bp(nz(L),1500,5000)*np.sin(np.pi*t/L)**2*.25,.02,.05)
def prop_(L,f=88,g=1,k0=1,k1=1):# small piston engine, slows from k0 to k1
    t=T(L);q=np.linspace(k0,k1,len(t));ph=2*np.pi*np.cumsum(f*q)/SR;o=sum(np.sin(ph*h+h)/h**.9 for h in range(1,9));return fade((S.lp(o,900)*.12+S.bp(nz(L),180,1100)*.12*(1+.7*np.sin(ph*.5)))*g,.08,.12)
def sea(L,g=1):t=T(L);return fade((S.lp(nz(L),650)*(.55+.45*np.sin(2*np.pi*t/3.1))*.30+S.bp(nz(L),900,3800)*np.maximum(0,np.sin(2*np.pi*t/2.3+1))**2*.05)*g,.08,.12)
def deep(L):t=T(L);return fade(S.lp(nz(L),240)*.35+S.lp(nz(L),900)*.03,.1,.15)
def cough():return fade(np.concatenate([backfire()*.7,np.zeros(int(.05*SR)),backfire()*.5]),.001,.05)
def paperS(L=.3):t=T(L);return fade(S.hp(nz(L),2200)*(np.sin(2*np.pi*13*t)>-.2)*np.sin(np.pi*t/L)*.35,.01,.04)
room(0,NF)
I={k:i for i,k in enumerate('fly up air dry gas idea put table match whale storm tea hotel anchor road laugh tub flip calm pay news crash sad old new over bye guest bed last'.split())}
assert len(I)==len(CUT)-1,(len(I),len(CUT)-1);q=lambda k,o=0:max(1,CUT[I[k]]+o);D=lambda k,j=1:(CUT[I[k]+j]-CUT[I[k]])/30
for k in('fly','up','table','match','road','new','over','bye','bed','last'):ev(sea(D(k)+.1),q(k),.9)
ev(prop_(D('fly',2)),1,.9);ev(prop_(D('air')),q('air'),1.1);ev(prop_(D('dry'),88,1,1,.35),q('dry'),1.1);ev(cough(),q('dry',8),.8);ev(cough(),q('dry',20),.7);ev(S.whoosh(.6),q('up'),.6)
ev(wind(D('gas'),1.3),q('gas'),1.6);ev(creak(.4),q('gas',6),.4)
ev(bubbles(D('idea',2),9),q('idea'),.9);ev(S.pop(),q('idea',21),1.0);ev(ting(2500),q('idea',23),.7);ev(water(.9),q('idea',20),1.2);ev(water(.9),q('put',14),1.4);ev(rubber(.14,420),q('put',18),.6)
ev(S.whoosh(.8),q('table'),.6);ev(S.thud(),q('table',4),1.0);ev(cheer(D('match'),.9),q('match'),1.0);[ev(tap(1),q('match',4+k*8),.8) for k in range(5)]
ev(deep(D('whale')),q('whale'),1.6);ev(bubbles(D('whale'),7),q('whale'),1.0);ev(clang(260,.7)*.7,q('whale',3),.9)
for k in('storm','tea'):ev(sea(D(k)+.1,2.4),q(k),1.2)
ev(boom(1.6,.5),q('storm',3),.5);ev(creak(.8),q('storm',8),.6);ev(ting(2200),q('tea',4),.6);ev(ting(2500),q('tea',14),.5);ev(S.musicbox(74,.8),q('tea',6),.4)
ev(cheer(D('hotel'),.35),q('hotel'),.7);ev(ting(1900),q('hotel',4),.6);ev(bell(660,1.2),q('hotel',16),.4)
ev(deep(D('anchor')),q('anchor'),1.6);ev(clang(210,1.2),q('anchor',3),1.0);[ev(clang(700+90*k,.3)*.5,q('anchor',8+k*4),.6) for k in range(4)]
ev(prop_(D('road'),96),q('road'),1.0);[ev(ting(1700+160*k,.5),q('road',4+k*6),.5) for k in range(8)]
[laugh(q('laugh',2+k*7),4,170+45*k,.55) for k in range(3)]
ev(water(.7),q('tub',6),1.0);ev(prop_(D('tub')*.55,60,.7,.3,1.4),q('tub',D('tub')*30*.42),.9)
ev(wind(D('flip',2),1.6),q('flip'),1.5);ev(water(1.0),q('flip',10),1.6);ev(slide(0,.4,900,240),q('flip',10),.8);ev(bubbles(.8),q('flip',22),1.0);ev(water(D('calm')),q('calm'),1.1);ev(ting(2100),q('calm',4),.7);ev(cheer(.8,.5),q('calm',14),.6)
ev(cheer(D('pay'),.9),q('pay'),1.0);[ev(clang(1900+130*(k%4),.18)*.4,q('pay',3+k*4),.7) for k in range(8)]
ev(paperS(.4),q('news',2),1.2);ev(slide(0,.8,700,130),q('news',26),.9);ev(paperS(.5),q('news',34),.8)
ev(crash(2.2)*.6,q('crash',3),.8);ev(cheer(D('crash'),.7),q('crash'),.8);ev(wind(D('crash',2)),q('crash'),1.2);[ev(paperS(.25),q('crash',5+k*7),.6) for k in range(9)];ev(pl_(57,.9,1.2),q('sad',6),.5);ev(pl_(53,1.2,1.2),q('sad',16),.5)
ev(water(.6),q('old',2),.8);ev(ting(2300),q('old',10),.5)
ev(eng(D('new',2)+.1,62,1.3),q('new'),1.6);ev(S.whoosh(1.0),q('over',2),1.5);ev(prop_(D('bye'),92),q('bye'),.9)
ev(S.thud(),q('guest',2),1.2);ev(rubber(.2,170),q('guest',4),.7);ev(bell(784,1.4),q('guest',8),.5);ev(water(.6),q('guest',1),.8)
ev(creak(.4),q('bed',4),.4);ev(ting(2300),q('last',4),.6);ev(water(.8),q('last',8),1.0)
A=lambda k:CUT[I[k]]
ost(0,A('air')-1,br,.44,[50,57,55,57]);ost(A('air'),A('dry')+8,ma,.42,[50,57]);ost(A('gas'),A('idea')-1,mi,.30,[50,53]);ost(A('idea'),A('whale')-1,ma,.44,[50,57,55,57]);ost(A('whale')+4,A('hotel')-1,mi,.40,[50,53,55,57]);ost(A('hotel'),A('laugh')-1,br,.46,[50,57,55,57]);ost(A('laugh'),A('news')-1,ma,.42,[50,57,55,57]);ost(A('news'),A('news')+24,mi,.30,[50,53]);ost(A('crash'),A('sad')-1,mi,.44,[50,53,55,57])
ost(A('old'),A('new')-1,ma,.36,[50,57]);ost(A('new'),A('guest')-1,br,.48,[50,57,55,57]);ost(A('guest'),NF-6,ma,.44,[50,57,55,57])
finish()
