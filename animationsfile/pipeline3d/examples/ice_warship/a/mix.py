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
I={k:i for i,k in enumerate('hook bear yard steel pyke free test brk dust slb bath duck hey lord hide bul hit pants giant match lake flo bill ship sun melt last'.split())}
assert len(I)==len(CUT)-1,(len(I),len(CUT)-1);q=lambda k,o=0:max(1,CUT[I[k]]+o);D=lambda k,j=1:(CUT[I[k]+j]-CUT[I[k]])/30
MK=json.load(open('../mk.json')) if 0 else None
def icecr(L=.7,g=1):
    n=int(L*SR);o=np.zeros(n+4000)
    for _ in range(26):
        i=int(abs(rng.standard_normal())*.22*L*SR)%n;x=S.hp(nz(.05),2200)*np.exp(-T(.05)*rng.uniform(60,160))*rng.uniform(.3,1);e=min(len(o)-i,len(x));o[i:i+e]+=x[:e]
    for f in(2900,3700,4600):o[:n]+=np.sin(2*np.pi*f*T(L))[:n]*np.exp(-T(L)[:n]*9)*.12
    return fade(o[:n]*.7*g,.001,.05)
def drip(f=1300):t=T(.09);return fade(np.sin(2*np.pi*np.cumsum(f*(1+.7*t/.09))/SR)*np.exp(-t*30)*.4,.002,.02)
def shot_():return boom(.7,.9)
def rico(L=.7):t=T(L);return fade(np.sin(2*np.pi*np.cumsum(3000*np.exp(-t*1.8)+140*np.sin(2*np.pi*23*t))/SR)*np.exp(-t*4)*.35,.002,.1)
ev(sea(D('hook',2)+.1),1,.9);ev(prop_(D('hook',2),96),1,1.1);ev(ting(2500),q('hook',4),.5);ev(S.whoosh(.6),q('bear',-3),.6);ev(icecr(.6),q('bear',12),.7)
ev(wind(D('yard',2)),q('yard'),1.1);ev(clang(240,1.2)*.8,q('yard',6),.7);ev(creak(.6),q('yard',14),.5);ev(clang(420,.5)*.6,q('steel',5),.6);ev(clang(380,.4)*.6,q('steel',14),.5);ev(slide(0,.6,520,190),q('steel',18),.5)
for k in('pyke','free','test','brk','dust','slb'):ev(wind(D(k),.6),q(k),.5)
ev(creak(.5),q('pyke',2),.5);ev(S.pop(),q('pyke',14),.7);ev(S.whoosh(.4),q('free',8),.7);ev(icecr(.35),q('free',12),.6);ev(ting(2700),q('free',14),.7)
ev(S.whoosh(.35),q('brk',-7),.9);ev(S.thud(),q('brk'),1.2);ev(icecr(1.0,1.6),q('brk'),1.6);[ev(ting(2300+260*k,.4),q('brk',3+k*4),.4) for k in range(5)]
[ev(paperS(.35),q('dust',8+k*7),.8) for k in range(4)];ev(S.pop(),q('dust',8),.6)
ev(S.whoosh(.35),q('slb',11),.9);ev(clang(300,.5),q('slb',18),1.0);ev(S.thud(),q('slb',18),1.1);ev(creak(.3),q('slb',19),.9);ev(slide(0,.5,500,1200),q('slb',21),.5);ev(clang(220,.7)*.7,q('slb',38),.6)
[ev(drip(1100+140*(k%4)),q('bath',4+k*11),.7) for k in range(7)];[ev(tap(1),q('bath',3+k*8),.6) for k in range(3)]
ev(water(1.1),q('bath',45),1.6);ev(S.thud(),q('bath',45),.7);ev(bubbles(D('duck'),6),q('duck'),.7);ev(rubber(.16,640),q('duck',12),.7);ev(water(D('hey')),q('hey'),1.2)
ev(clang(900,.2)*.5,q('lord',18),.7);ev(click(),q('lord',22),.9);[ev(S.whoosh(.25),q('hide',4+k*3),.5) for k in range(4)];ev(creak(.3),q('hide',18),.5)
ev(shot_(),q('bul',2),1.0);ev(clang(620,.5),q('bul',17),.9);ev(rico(.8),q('bul',17),1.0);ev(icecr(.3),q('bul',17),.6)
ev(rico(.5),q('hit',0),.6);ev(paperS(.4),q('hit',18),1.4);ev(S.pop(),q('hit',18),.8);ev(slide(0,.7,900,200),q('pants',1),.7);[laugh(q('pants',6+k*7),4,170+45*k,.55) for k in range(3)]
ev(S.whoosh(.6),q('giant',10),.8);ev(ting(2100),q('giant',24),.7);ev(S.thud(),q('giant',24),.8)
ev(cheer(D('match'),1.0),q('match'),1.0);ev(sea(D('match')),q('match'),.6);[ev(tap(1),q('match',4+k*8),.8) for k in range(5)]
ev(wind(D('lake',2)),q('lake'),1.0);[ev(tap(1),q('lake',3+k*6),.6) for k in range(6)];ev(water(.8),q('flo',2),1.0);ev(cheer(D('flo'),.7),q('flo',4),.9);ev(ting(2400),q('flo',10),.6)
ev(paperS(.5),q('bill',7),1.3);[ev(clang(1900+130*(k%4),.18)*.4,q('bill',14+k*4),.7) for k in range(5)];ev(sea(D('ship')),q('ship'),.9);ev(prop_(D('ship'),60),q('ship'),.7)
ev(water(D('sun',2)),q('sun'),.5);ev(creak(.4),q('sun',4),.4);ev(rubber(.14,420),q('sun',7),.4);[ev(paperS(.22),q('melt',14+k*9),1.0) for k in range(4)];[ev(drip(1000+170*(k%3)),q('melt',4+k*8),.8) for k in range(6)]
ev(sea(D('last')+.1),q('last'),.9);ev(prop_(D('last'),96),q('last'),1.0);ev(ting(2300),q('last',4),.5)
A=lambda k:CUT[I[k]]
ost(0,A('yard')-1,br,.46,[50,57,55,57]);ost(A('yard'),A('pyke')-1,mi,.42,[50,53,55,57]);ost(A('pyke'),A('brk')-6,ma,.42,[50,57]);ost(A('brk')+8,A('dust')-1,mi,.30,[50,53]);ost(A('dust'),A('bath')-1,ma,.44,[50,57,55,57]);ost(A('bath'),A('hey')-1,mi,.36,[50,53,55,57]);ost(A('hey'),A('lord')-1,br,.40,[50,57])
ost(A('lord'),A('bul')-1,mi,.40,[50,53,55,57]);ost(A('hit')+20,A('giant')-1,ma,.42,[50,57,55,57]);ost(A('giant'),A('lake')-1,br,.48,[50,57,55,57]);ost(A('lake'),A('bill')-1,ma,.44,[50,57,55,57]);ost(A('bill'),A('sun')-1,mi,.42,[50,53,55,57]);ost(A('sun'),A('last')-1,ma,.40,[50,57]);ost(A('last'),NF-2,br,.46,[50,57,55,57])
finish()
