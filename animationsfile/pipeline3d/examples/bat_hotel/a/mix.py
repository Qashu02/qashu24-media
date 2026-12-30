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
room(0,NF)
night=lambda a,b,g=1:ev(wind((b-a)/30,.5*g),max(1,a),.7)
I={k:i for i,k in enumerate('door slats mozz nose think hunt build ham rooms top day night snow open spar air stink attic crank wide full ears lead leave thou lobby net arrest stage photo prob sci moth ewww beach end last'.split())}
assert len(I)==len(CUT)-1,(len(I),len(CUT)-1);q=lambda k,o=0:max(1,CUT[I[k]]+o);D=lambda k,j=1:(CUT[I[k]+j]-CUT[I[k]])/30
night(1,q('mozz'));ev(wings(D('door')),1,.7);ev(S.pop(),q('slats',3),.9);ev(S.pop(),q('slats',7),.9);ev(S.pop(),q('slats',11),.9);ev(ting(2300),q('slats',14),.5);ev(wings(D('slats')),q('slats'),.6)
for k,f in enumerate((430,515,610)):ev(moz(D('mozz')+.05,f),q('mozz'),1.0)
ev(moz(.35,480,1.4),q('nose'),1.0);ev(boing(420,.3),q('nose',10),.7);ev(creak(.4),q('nose',14),.4)
ev(ting(2500),q('think',19),.7);ev(S.musicbox(74,.7),q('think',19),.4)
ev(wings(D('hunt'),6,9),q('hunt'),.9);ev(moz(D('hunt'),520,1.2),q('hunt'),1.0)
for k in range(4):ev(wood(1.0) if 'wood' in globals() else tap(1),q('build',4+k*7.5),1.0)
ev(rope_(.3) if 'rope_' in globals() else creak(.3),q('ham',5),.5);ev(rubber(.18,240),q('ham',14),.7)
ev(wings(.5,3),q('rooms',20),.3);ev(rubber(.15,300),q('top',10),.5)
for k in range(4):ev(tap(.7),q('day',3+k*6),.8)
for k in range(1):ev(snorez(.6),q('night',2),1.2)
ev(wind(D('night'),.6),q('night'),.8);ev(wind(D('snow'),1.0),q('snow'),1.3);ev(ting(3200,.6),q('snow',5),.4)
ev(creak(.55),q('open',2),1.0)
[ev(S.pop(),q('spar',1+4*i),.9) for i in range(3)];ev(ting(1500,.4),q('spar',15),.4)
ev(S.whoosh(.6),q('air'),.45);ev(bell(392,1.6),q('air',2),.2)
for k in range(4):ev(S.pop()*.5,q('stink',3+k*6),.6)
ev(bubbles(.7),q('stink',4),1.0);ev(clang(1500,.15)*.4,q('stink',2),.4)
ev(snorez(.6),q('attic',3),1.2);ev(snorez(.5),q('attic',22),1.1)
for k in range(5):ev(S.scratch(.12) if hasattr(S,'scratch') else tap(.8),q('crank',1+k*4),.5)
w0=q('crank',6)
ev(waltz(w0,q('full'),.55),w0,1.0);ev(waltz(q('full'),q('ears'),1.0,220,4600),q('full'),1.15);ev(rattle(1.0) if 'rattle' in globals() else creak(.6),q('full'),.5)
for k in range(2):ev(S.thud(),q('full',2+k*14),.8)
ev(waltz(q('ears'),q('leave'),.42,200,1500),q('ears'),1.0);ev(waltz(q('leave'),q('thou'),.55),q('leave'),1.0)
ev(S.whoosh(.4),q('leave',2),1.1);ev(wings(D('leave'),14,9),q('leave'),1.1);ev(slide(1,.4,300,900),q('leave',3),.5)
ev(wings(D('thou'),16,9),q('thou'),1.2);night(q('thou'),q('lobby'),.6)
ev(slide(0,.5,900,300),q('lobby',3),.6);ev(ting(2100),q('lobby',18),.7);ev(cheer(.7,.4),q('lobby',16),.5)
steps(q('net',2),3,7,.8);ev(wings(D('net'),2,8),q('net'),.6);ev(S.whoosh(.3),q('net',24),.8)
ev(clang(1700,.2)*.5,q('arrest',2),.8);ev(clang(1900,.2)*.5,q('arrest',5),.8);ev(S.pop(),q('arrest',4),.7)
ev(cheer(D('stage',2),.6),q('stage'),.9);ev(ting(1900),q('stage',5),.5)
for h in(4,14):ev(S.hp(nz(.25),1800)*np.exp(-T(.25)*16)*.9,q('photo',h),.8)
ev(slide(0,.8,500,140),q('prob',4),.8)
ev(ting(2700,.5),q('sci',8),.4);ev(S.musicbox(69,.7),q('sci',12),.35);ev(ting(2200),q('moth',1),.45);ev(S.whoosh(.25),q('moth',1),.35);ev(wings(.7,3,11),q('moth',8),.6)
ev(moz(D('ewww'),500,.8),q('ewww'),.9);ev(rubber(.2,260),q('ewww',20),.7);ev(moz(D('beach'),440,.5),q('beach'),.8);ev(ting(2600),q('beach',5),.6)
night(q('end'),q('last'));ev(wings(D('end'),9),q('end'),.7);ev(creak(.5),q('last',4),.6);ev(ting(2300),q('last',16),.7);ev(snorez(.5),q('last',20),.6)
A=lambda k:CUT[I[k]]
ost(0,A('mozz')-1,ma,.42,[50,57,55,57]);ost(A('mozz'),A('think')-1,mi,.36,[50,53]);ost(A('think'),A('build')-1,ma,.40,[50,57]);ost(A('build'),A('day')-1,br,.46,[50,57,55,57]);ost(A('day'),A('open')-1,mi,.26,[50,53]);ost(A('spar'),A('air')-1,ma,.38,[50,57]);ost(A('air'),A('attic')-1,ma,.42,[50,57,55,57])
ost(A('thou'),A('lobby')-1,br,.50,[50,57,55,57]);ost(A('lobby'),A('net')-1,ma,.44,[50,57,55,57]);ost(A('net'),A('stage')-1,mi,.42,[50,53,55,57]);ost(A('stage'),A('prob')-2,br,.48,[50,57,55,57]);ost(A('sci'),A('moth')-1,mi,.30,[50,53]);ost(A('moth')+6,A('end')-1,ma,.40,[50,57,55,57]);ost(A('end'),NF-6,ma,.44,[50,57])
finish()
