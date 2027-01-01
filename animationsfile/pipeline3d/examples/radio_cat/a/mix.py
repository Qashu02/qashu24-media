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
I={k:i for i,k in enumerate('hook cat bush secr gate walk mic ant test purr face hungry away cost mill van bench door go serious fish no dinner story taxi gadg out home rep short stare'.split())}
assert len(I)==len(CUT)-1,(len(I),len(CUT)-1);q=lambda k,o=0:max(1,CUT[I[k]]+o);D=lambda k,j=1:(CUT[I[k]+j]-CUT[I[k]])/30
def beep(f=1500,L=.09):t=T(L);return fade(np.sin(2*np.pi*f*t)*.35,.004,.02)
def tape(L,g=1):t=T(L);return fade(S.bp(nz(L),500,2600)*(.6+.4*np.sin(2*np.pi*7*t))*.10*g,.05,.08)
def purrS(L,g=1):t=T(L);a=.55+.45*np.sin(2*np.pi*1.1*t);p=np.maximum(0,np.sin(2*np.pi*25*t))**3;return fade((S.bp(nz(L),60,420)*1.5+S.bp(nz(L),500,1500)*.25+np.sin(2*np.pi*50*t)*.35)*p*a*g,.06,.12)
import soundfile as _sf
_mw,_ms=_sf.read('m.wav');_mw=_mw/abs(_mw).max()
def meow(f=620,L=.55,g=1):
    a,b,r=(10.5,12.0,1.30) if f<600 else (14.50,14.80,1.25) if f>720 else (.0,.92,1.35)
    x=_mw[int(a*_ms):int(b*_ms)];n=int(len(x)/r*SR/_ms);y=np.interp(np.arange(n)*r*_ms/SR,np.arange(len(x)),x);return fade(y/max(1e-6,abs(y).max())*.42*g,.008,.05)
def street(L,g=1):return fade(S.lp(nz(L),380)*.22*g+S.bp(nz(L),900,2600)*.018*g,.08,.12)
def park(L,g=1):return fade((S.bp(nz(L),1200,5200)*.05*(.7+.3*np.sin(2*np.pi*.6*T(L))))*g,.08,.12)
def screech(L=.55):t=T(L);f=1500-420*t/L+60*np.sin(2*np.pi*31*t);ph=2*np.pi*np.cumsum(f)/SR;return fade((np.sin(ph)*.25+S.bp(nz(L),1100,3600)*.5)*(1-t/L)**.6*.7,.01,.08)
LABS='hook cat mic ant test purr face hungry away cost mill gadg out rep short'.split()
for k in LABS:ev(tape(D(k)),q(k),.8)
for k in('bush','secr','gate','walk','bench'):ev(park(D(k)),q(k),1.0)
for k in('van','door','go','serious','fish','no','dinner','story','taxi'):ev(street(D(k)),q(k),1.0)
ev(beep(1700),3,.9);ev(beep(1700),14,.8);ev(beep(1700),25,.7);ev(meow(640,.5),q('cat',4),1.3);ev(S.pop(),q('cat',0),.7);[ev(beep(2100,.06),q('cat',8+k*6),.5) for k in range(4)]
ev(S.hp(nz(.3),2500)*np.exp(-T(.3)*9)*.5,q('bush',3),.9);ev(S.pop(),q('bush',6),.8);ev(S.pop(),q('bush',14),.7);ev(S.hp(nz(.25),2500)*np.exp(-T(.25)*9)*.5,q('bush',11),.8)
ev(S.whoosh(.5),q('secr',0),.5);ev(S.thud(),q('gate',5),.8);ev(S.whoosh(.3),q('gate',3),.7);[ev(tap(1),q('walk',3+k*6),.5) for k in range(7)];ev(meow(700,.35,.8),q('walk',20),.8)
ev(click(),q('mic',6),1.0);ev(ting(2600,.6),q('mic',16),.6);ev(clang(900,.2)*.4,q('mic',10),.6)
[ev(click(1.1),q('ant',5+k*3),1.0) for k in range(5)];ev(slide(0,.45,420,1500),q('ant',5),.7);ev(ting(2900,.8),q('ant',19),.8);[ev(beep(1700),q('ant',22+k*6),.6) for k in range(3)]
ev(click(),q('test',4),.9);ev(slide(0,.4,300,700),q('test',5),.3)
ev(purrS(D('purr')+D('face')*.5,2.2),q('purr'),2.2);ev(clang(300,.3)*.3,q('purr',5),.5);ev(clang(340,.3)*.3,q('purr',14),.5);ev(clang(280,.3)*.3,q('purr',23),.5)
ev(S.pop(),q('hungry',24),.9);ev(bubbles(.6,5),q('hungry',22),.6);ev(meow(560,.6),q('hungry',32),1.0);[ev(tap(1),q('away',2+k*5),.7) for k in range(8)];ev(slide(0,.7,700,240),q('away',14),.6)
[ev(S.thud(),q('cost',3+k*8),.5) for k in range(4)];[ev(clang(1900+130*(k%4),.18)*.4,q('mill',2+k*4),.7) for k in range(9)];ev(cheer(D('mill'),.3),q('mill'),.5)
ev(prop_(D('van'),58,1.2,1.3,.7),q('van'),1.3);ev(S.whoosh(.7),q('van'),.6);ev(creak(.5),q('door',5),1.1);ev(S.hp(nz(.8),1500)*np.exp(-T(.8)*4)*.3,q('door',9),.9);ev(ting(2100),q('door',20),.6)
ev(S.whoosh(.3),q('go',3),.5);[ev(tap(1),q('serious',2+k*6),.6) for k in range(4)];[ev(tap(1),q('fish',1+k*3),.9) for k in range(8)];ev(slide(0,.5,500,1500),q('fish',1),.5);ev(S.whoosh(.5),q('fish',1),.9)
ev(ting(2400),q('dinner',3),.6);ev(rubber(.14,420),q('dinner',8),.6);ev(rubber(.14,380),q('dinner',16),.6);ev(purrS(D('dinner'),1.2),q('dinner'),1.2)
ev(prop_(D('story'),64,1.0,.8,1.3),q('story'),1.1);ev(screech(.7),q('taxi',1),1.5);ev(S.thud(),q('taxi',13),.9);ev(meow(760,.35),q('taxi',13),.9)
ev(S.pop(),q('gadg',0),.9);[ev(S.whoosh(.22),q('gadg',38+k*6),.5) for k in range(2)];ev(S.pop(),q('out',8),1.0);ev(slide(0,.4,1400,500),q('out',6),.5);ev(ting(2500),q('out',12),.6)
ev(purrS(D('home'),1.4),q('home'),1.3);ev(S.musicbox(76,.8),q('home',6),.5);ev(S.musicbox(79,.8),q('home',16),.5);ev(S.musicbox(84,.8),q('home',26),.5)
ev(paperS(.4),q('rep',4),1.1);ev(S.thud(),q('rep',14),.7);[ev(tap(1),q('short',4+k*4),.8) for k in range(5)];ev(cheer(D('short')-.8,1.1),q('short',24),1.1);ev(ting(2600),q('short',24),.8)
ev(click(1.1),q('stare',22),.9);ev(slide(0,.5,420,1500),q('stare',23),.45);[ev(beep(1700),q('stare',38+k*4),.6) for k in range(2)]
A=lambda k:CUT[I[k]]
ost(0,A('bush')-1,br,.44,[50,57,55,57]);ost(A('bush'),A('mic')-1,mi,.42,[50,53,55,57]);ost(A('mic'),A('test')-1,ma,.42,[50,57,55,57]);ost(A('test'),A('purr')-1,mi,.28,[50,53]);ost(A('face')+6,A('away')-1,ma,.38,[50,57]);ost(A('away'),A('cost')-1,br,.42,[50,57,55,57]);ost(A('cost'),A('van')-1,ma,.46,[50,57,55,57])
ost(A('van'),A('fish')-1,mi,.44,[50,53,55,57]);ost(A('fish'),A('story')-1,br,.48,[50,57,55,57]);ost(A('story'),A('taxi')+2,mi,.40,[50,53]);ost(A('gadg'),A('home')-1,ma,.42,[50,57,55,57]);ost(A('home'),A('rep')-1,ma,.34,[50,57]);ost(A('rep'),A('stare')-1,br,.46,[50,57,55,57]);ost(A('stare'),NF-2,mi,.44,[50,53,55,57])
finish()
