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
room(0,NF)
I={k:i for i,k in enumerate('sock drop lav cow think web bag wash knit bed three walk plan fact dorm tray where hung tower ladder net all scale corner sea back star fine sun last'.split())}
assert len(I)==len(CUT)-1,(len(I),len(CUT)-1);q=lambda k,o=0:max(1,CUT[I[k]]+o);D=lambda k,j=1:(CUT[I[k]+j]-CUT[I[k]])/30
ev(ting(2300),3,.6);ev(slide(0,.5,900,260),q('drop',2),.8);ev(web(64),q('drop',14),.9);ev(web(71),q('drop',18),.7)
ev(S.whoosh(.8),q('lav'),.6);ev(wind(D('lav'),.8),q('lav'),.9)
ev(bbell(2) if 'bbell' in globals() else bell(700,.6),q('cow',4),.6);ev(ting(1900),q('cow',10),.6)
for k,n in enumerate((60,64,67,72)):ev(web(n),q('think',4+k*6),.6)
ev(ting(2500),q('think',26),.6)
for k,n in enumerate((67,72,76,79,72,76)):ev(web(n,.4),q('web',2+k*6),.7)
ev(S.pop(),q('bag',18),1.0);ev(snorez(.6),q('bag',2),1.0);ev(yarn(),q('bag',20),.8)
ev(bubbles(D('wash'),14),q('wash'),1.3);ev(bubbles(D('knit'),4)*.5,q('knit'),.6)
for k in range(int(D('knit')*30/4)):ev(click(rng.uniform(.6,1)),q('knit',k*4),.8)
ev(slam()*.6,q('bed',1),.8);ev(rubber(.15,380),q('bed',4),.7)
for i in range(3):ev(S.pop(),q('three',7+i*7),1.0);ev(ting(1900+300*i,.7),q('three',9+i*7),.6)
ev(cheer(D('walk')+.3,.8),q('walk'),1.0);[ev(tap(.8),q('walk',4+k*8),.7) for k in range(5)]
ev(yarn(.4),q('plan',2),1.1);ev(ting(2100),q('plan',12),.5)
for k in range(int(D('fact')*30/5)):ev(click(.8),q('fact',k*5),.7);ev(wood(.3),q('fact',k*5+2),.5)
ev(creak(.7),q('dorm',4),.6);ev(S.musicbox(69,.9),q('dorm',12),.5);ev(bell(262,2.0),q('dorm',28),.4)
ev(creak(.5),q('tray',1),.9);steps(q('tray',5),4,6,.8);ev(ting(2400,.5),q('tray',14),.4)
ev(slide(1,.35,300,800),q('where',2),.7);ev(clang(1500,.4)*.6,q('where',10),.6)
ev(S.thud(),q('hung',2),1.2);ev(gulp(),q('hung',4),1.1);ev(rubber(.25,150),q('hung',32),.6)
ev(S.whoosh(.9),q('tower'),.6)
for k in range(6):ev(wood(.7),q('tower',3+k*5),.7)
for k in range(4):ev(bell(780+60*k,.5),q('ladder',3+k*7),.4);ev(wood(.5),q('ladder',5+k*7),.5)
ev(buzz(D('net')),q('net'),1.4);[ev(S.whoosh(.25),q('net',5+k*12),1.0) for k in range(4)];steps(q('net',2),7,6,.8)
ev(buzz(D('all'),260),q('all'),.45);[ev(S.whoosh(.25),q('all',3+k*8),.9) for k in range(6)];steps(q('all',1),12,4,.7);ev(cheer(D('all'),.4),q('all'),.25)
ev(creak(.6),q('scale',4),.6);ev(clang(900,.5)*.6,q('scale',10),.6)
def patter(L,n):
    o=np.zeros(int(L*SR))
    for _ in range(n):
        x=S.bp(nz(.03),900,4200)*np.exp(-T(.03)*130)*rng.uniform(.1,.5);i=rng.integers(0,len(o)-len(x));o[i:i+len(x)]+=x
    return fade(o,.15,.15)
ev(patter(D('corner',2)+.1,900),q('corner'),1.3);ev(S.thud(),q('sea',2),.9);ev(S.whoosh(.8),q('sea'),.7)
ev(cheer(D('back',2),.7),q('back'),.9);ev(ting(2100),q('star',2),.4)
ev(rubber(.16,340),q('fine',2),.6);[ev(S.pop(),q('sun',4+k*4),.7) for k in range(4)];ev(ting(2500),q('sun',22),.5)
ev(ting(2300),q('last',4),.6);ev(cheer(.8,.4),q('last',10),.5)
A=lambda k:CUT[I[k]]
ost(0,A('lav')-1,ma,.42,[50,57,55,57]);ost(A('lav'),A('think')-1,br,.44,[50,57,55,57]);ost(A('think'),A('bag')-1,ma,.36,[50,57]);ost(A('bag'),A('bed')-1,mi,.36,[50,53]);ost(A('three'),A('plan')-1,br,.48,[50,57,55,57]);ost(A('plan'),A('dorm')-1,ma,.44,[50,57,55,57])
ost(A('tower'),A('net')-1,ma,.40,[50,57]);ost(A('net'),A('scale')-1,br,.50,[50,57,55,57]);ost(A('scale'),A('corner')-1,mi,.28,[50,53]);ost(A('corner'),A('back')-1,mi,.48,[50,53,55,57]);ost(A('back'),A('fine')-1,br,.48,[50,57,55,57]);ost(A('sun'),NF-6,ma,.44,[50,57,55,57])
finish()
