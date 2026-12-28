import sys;sys.path.insert(0,'/home/claude/work/common');exec(open('/home/claude/work/common/mixlib.py').read())
def moo(L=1.0,f=105,g=1,op=1.0):
    t=T(L);q=t/L;ph=2*np.pi*np.cumsum(f*(.86+.22*np.sin(np.pi*np.minimum(1,q*1.1))-.10*q)*(1+.012*np.sin(2*np.pi*5.5*t)))/SR
    s=sum(np.sin(ph*k)/k**.9 for k in range(1,22));m=np.minimum(1,q*5)
    a=S.bp(s,120,420)*1.0;b=S.bp(s,500,1000)*.9*m*op;c=S.bp(s,1900,2700)*.18*m
    return fade((a+b+c)*np.minimum(1,(1-q)*6)*.35*g,.06,.12)
def crowd(L,n=26,lo=120,hi=330):
    o=np.zeros(int((L+.3)*SR))
    for k in range(n):
        x=moo(L*rng.uniform(.8,1),rng.uniform(lo,hi),rng.uniform(.4,1));i=int(rng.uniform(0,.2)*SR);o[i:i+len(x)]+=x[:len(o)-i]
    return o/np.sqrt(n)*1.6
def ach():return np.concatenate([S.bp(nz(.18),500,2500)*np.linspace(0,.6,int(.18*SR))**1.5,fade(np.tanh((S.bp(nz(.9),300,5000)*np.exp(-T(.9)*4.5)*2.4+sum(np.sin(2*np.pi*150*k*T(.9))/k for k in range(1,7))*np.exp(-T(.9)*6))*1.3),.002,.2)])
def squirt(L=.16):t=T(L);return fade(S.bp(nz(L),900,5200)*np.sin(np.pi*t/L)*.8,.01,.04)
# realistic giant sounds
def gstep(g=1,L=2.4,debris=1):
    t=T(L);sub=np.sin(2*np.pi*np.cumsum(30+46*np.exp(-t*16))/SR)*np.exp(-t*3.6)*1.5;body=S.lp(nz(L),150)*np.exp(-t*4.5)*5.0;hit=S.bp(nz(L),90,900)*np.exp(-t*24)*2.2;rum=S.lp(nz(L),70)*np.exp(-t*1.5)*np.minimum(1,t*9)*4.0
    dirt=S.bp(nz(L),700,3800)*np.exp(-t*4.2)*np.minimum(1,t*30)*(rng.random(len(t))>.985).astype('f4');dirt=np.convolve(dirt,np.exp(-np.arange(240)/50),'same')*.9*debris
    o=sub+body+hit+rum+dirt;d=int(.27*SR);o[d:]+=S.lp(o[:-d].copy(),260)*.30;return fade(np.tanh(o*.9*g),.002,.5)
def gmove(L=.9,g=1,creakg=.3):# a huge arm moving through the air, cloth and joints
    t=T(L);q=t/L;e=np.sin(np.pi*q)**1.3;o=S.lp(nz(L),260)*e*2.6+S.bp(nz(L),180,700)*e**2*.55;c=S.bp(np.sign(np.sin(2*np.pi*np.cumsum(38+16*np.sin(2*np.pi*1.3*t))/SR)),70,520)*e*creakg*.5;return fade((o+c)*g,.05,.12)
def rattle(L=.9,g=1):# planks, windows and pots shaking
    o=np.zeros(int(L*SR))
    for k in range(int(L*26)):
        l=.07;x=S.bp(nz(l),rng.uniform(250,900),rng.uniform(1500,4200))*np.exp(-T(l)*rng.uniform(40,90));i=int(rng.uniform(0,1)**1.7*(L-l)*SR);o[i:i+len(x)]+=x*rng.uniform(.3,1)
    return fade(o*.7*g,.004,.1)
def scream(L=.6,n=16,g=1):# a crowd lifted off its feet
    o=np.zeros(int((L+.2)*SR))
    for k in range(n):
        l=L*rng.uniform(.6,1);t=T(l);f=rng.uniform(260,620);ph=2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/l)))/SR;v=S.bp(sum(np.sin(ph*h)/h for h in range(1,9)),500,3000)*np.sin(np.pi*t/l)**.7;i=int(rng.uniform(0,.12)*SR);o[i:i+len(v)]+=v[:len(o)-i]*rng.uniform(.4,1)
    return fade(o/np.sqrt(n)*.8*g,.01,.1)

def drone(f0,f1,n=38,g=1,mv=.09):# dark low pad: detuned saws, slow filter
    L=(f1-f0)/30;t=T(L);f=440*2**((n-69)/12);o=sum(np.sin(2*np.pi*f*r*t+3*np.sin(2*np.pi*mv*r*t)+i)/(1+.6*i) for i,r in enumerate((1,1.004,.5,1.498,2.003,2.99)));return fade((S.lp(o,420)*.5+S.lp(nz(L),140)*.8)*g*(.75+.25*np.sin(2*np.pi*.11*t)),.6,.6)
def strings(f0,f1,ns,g=1,trem=9):# tense tremolo strings, rising
    L=(f1-f0)/30;t=T(L);q=t/L;o=np.zeros(len(t))
    for n in ns:
        f=440*2**((n-69)/12)
        for d in(-.004,.003,.007):o+=S.bp(2*((f*(1+d)*t+.1*np.sin(2*np.pi*5*t)*.02)%1)-1,250,4200)
    return fade(o/len(ns)/3*(.45+.55*np.sin(2*np.pi*trem*t)**2)*(.12+.88*q**1.6)*g,.2,.05)
def heart(f0,f1,d=26,g=1):
    f=f0
    while f<f1:
        for dd,a in((0,1),(6,.7)):t=T(.28);ev(np.sin(2*np.pi*np.cumsum(38+34*np.exp(-t*26))/SR)*np.exp(-t*13)*1.5*g*a,f+dd,.9)
        f+=d
def sting2(L=1.8,g=1):# scare hit: low brass + screech
    t=T(L);o=sum(S.bp(2*((f*t)%1)-1,60,1400) for f in(41.2,43.6,61.7,65.4))*np.exp(-t*1.6)*.7+sum(S.bp(2*((f*(1-.02*t)*t)%1)-1,900,6000) for f in(830,879,932,988))*np.exp(-t*3.2)*.22+S.lp(nz(L),120)*np.exp(-t*3)*4;return fade(np.tanh(o*g),.004,.4)
def nwind(f0,f1,g=1):
    L=(f1-f0)/30;t=T(L);c=.5+.5*np.sin(2*np.pi*.17*t+1);return fade((S.bp(nz(L),180,700)*(.3+.7*c)+S.bp(nz(L),700,1500)*c**3*.35)*.5*g,.4,.4)
def rcreak(L=.7,f=120):t=T(L);ph=2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*t/L))*(1+.08*np.sin(2*np.pi*11*t)))/SR;return fade(S.bp(np.sign(np.sin(ph))*(np.sin(2*np.pi*27*t)>.1),240,2200)*np.sin(np.pi*t/L)*.35,.03,.08)
def paper(L=.4):return fade(S.bp(nz(L),1800,7500)*(rng.random(int(L*SR))>.5)*np.abs(np.sin(2*np.pi*7*T(L)))**2*.5,.01,.06)
def flame(f0,f1,g=.3):put(firef((f1-f0)/30)*g,f0,.8)
def breath(L=2.0,g=1):t=T(L);q=t/L;return fade(S.bp(nz(L),70,520)*np.sin(np.pi*q)**.8*(.8+.2*np.sin(2*np.pi*13*t))*2.0*g,.1,.2)
c=lambda n:s_(n,-5)
def bong(L=4.0,f=62,g=1):
    t=T(L);o=sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*d) for i,(r,a,d) in enumerate(((.5,.9,.7),(1,1,.9),(1.19,.6,1.1),(1.5,.45,1.4),(2,.55,1.7),(2.74,.4,2.4),(4.1,.25,3.5),(5.4,.18,5))));return fade(np.tanh((o*.6+S.bp(nz(L),200,2500)*np.exp(-t*40)*1.0)*g),.002,.6)
def groan(L=1.6,g=1):# the ground gets up
    t=T(L);q=t/L;ph=2*np.pi*np.cumsum(34+30*q+6*np.sin(2*np.pi*2.3*t))/SR;return fade((np.sign(np.sin(ph))*.4+np.sin(ph))*0+S.lp(np.sign(np.sin(ph)),180)*1.1*np.sin(np.pi*np.minimum(1,q*1.05))**.6*g+S.lp(nz(L),110)*2.2*q,.1,.1)
def runs(f0,f1,n=60,g=1):# many feet on planks
    for k in range(n):t=T(.08);ev(S.bp(nz(.08),180,1500)*np.exp(-t*60)*g*rng.uniform(.4,1),f0+(f1-f0)*rng.uniform(0,1)**.9,.8)
def doors(f0,f1,n=7):
    for k in range(n):ev(np.concatenate([slam()*.9]),f0+(f1-f0)*(k/n)+rng.uniform(0,3),.5+.5*rng.uniform())
put(nwind(0,NF,1.0),0,1.0)
S.add(M,drone(0,c(2),33),0,.9)
ev(S.whoosh(1.2),2,.7);ev(bell(196,3.0),s_(0,-6),.35)
flame(c(1),c(2));ev(paper(.5),s_(1,-3),.8);ev(sting2(1.0,.5),e_(1,-14),.35)
# strange life: a crooked music box over the drone
S.add(M,drone(c(2),c(8)-20,38,.55),c(2)/30,.7)
for k,n in enumerate((69,72,76,75,72,69,68,71,74,72,69,64)*3):
    f=c(2)+4+k*9
    if f<c(8)-34:S.add(M,S.musicbox(n,.7),f/30,.55)
ev(glug(4,5,300),s_(2,4),.6);ev(S.clink(),s_(2,18),.7);ev(S.clink(),s_(2,34),.6)
ev(groan(1.5,1.2),s_(3,0),1.3);ev(rcreak(.8,60),s_(3,8),.9);ev(gstep(1.6,2.6),e_(3,-5),2.4);ev(rattle(1.0),e_(3,-4),1.0);ev(scream(.7,18),e_(3,-3),.9)
ev(rcreak(1.4,52),s_(4,6),1.4);ev(groan(1.6,.7),s_(4,4),.7);ev(murmur(1.2,.6),s_(4,6),.5);ev(slam(),e_(4,9),1.4);ev(boom(1.0,.6),e_(4,9),.9)
ev(bell(660,1.0),s_(5,6),.2);ev(sting2(1.1,.7),e_(5,-9),.7);ev(gulp(),e_(5,-6),.5)
for k in range(12):ev(S.pop(),s_(6,-3)+k*4.2+rng.uniform(0,2),.45)
ev(bubbles(1.7,18,.8),s_(6,-4),.9);ev(gmove(1.6,.9,.1),s_(6,0),1.0);ev(cheer(1.2,.4),s_(6,6),.6)
for k in range(4):ev(wood(.9),s_(7,2)+k*8,.6);ev(rcreak(.25,150),s_(7,5)+k*8,.6)
T7=s_(7,46)
for k in range(3):ev(S.whoosh(.75),T7+k*20.6,1.5);ev(gmove(.7,1.0,0),T7+k*20.6-2,1.4)
ev(scream(.5,14,.6),T7+4,.5);ev(rattle(1.4,.6),T7+6,.6)
# the bell
h=s_(8,-20)
for k,g in((0,1.0),(30,.8),(60,.9)):ev(bong(3.6,62,1.1*g),h+k,2.2)
ev(scream(.6,22,.9),h+1,1.0);ev(rattle(.8),h+2,.7)
ev(scream(1.3,26,.8),s_(8,42),1.0);runs(s_(8,40),e_(8,22),110,1.3);doors(s_(8,52),e_(8,28),9)
S.add(M,drone(c(8)-20,c(12),31,1.0),(c(8)-20)/30,1.0);S.add(M,strings(h+10,e_(8,8),[57,58,63],.9),(h+10)/30,.8)
ev(bong(3.4,62,.5),s_(9,-2),.9)
for k in range(9):ev(tap(1.2),s_(9,-2)+k*7.4,.8)
heart(s_(9,0),c(10),24,.6);ev(breath(1.6,.5),s_(9,16),.5)
ev(creak(.5),s_(10,-2),.6)
for k in range(5):ev(rcreak(.6,92+9*(k%3)),s_(10,32)+k*9,.9)
ev(rcreak(.8,90),c(11)+4,.8);S.add(M,strings(c(11),e_(11,4),[57,58],.6),c(11)/30,.5);ev(breath(1.0,.4),e_(11,3),.4)
S.add(M,drone(c(12),c(16),31),c(12)/30,1.0)
for k in range(3):ev(rcreak(.5,140+20*k),e_(12,-14)+k*13,1.6);ev(wood(.8),e_(12,-13)+k*13,.7)
heart(e_(12,-12),c(14),18,.9);S.add(M,strings(e_(12,-14),c(13),[62,63],.7),e_(12,-14)/30,.6)
ev(paper(.6),s_(13,-4),1.1);ev(paper(.4),s_(14,-4),.8);flame(c(13),c(15))
for k in range(4):ev(rcreak(.5,80+9*(k%3)),c(15)+6+k*14,.9)
ev(breath(2.0,.6),c(15)+8,.6)
heart(c(16),e_(16,-20),16,1.0);S.add(M,strings(c(16),e_(16,-18),[57,58,63],1.0),c(16)/30,.9);ev(breath(1.3,1.0),c(16)+4,1.0)
S.add(M,drone(c(16),c(18),30),c(16)/30,1.1)
ev(gmove(.7,1.0,.6),e_(16,-24),1.2);ev(sting2(2.0,1.0),e_(16,-20),1.5)
ev(bong(2.6,62,.9),s_(17,-3),1.6);ev(S.whoosh(.6),s_(17,17),1.4);ev(gmove(.6,1.0,0),s_(17,16),1.2);ev(rcreak(.9,52),s_(17,38),1.2);ev(slam(),s_(17,40),.9)
S.add(M,strings(s_(17,-3),s_(18,-2),[57,60,64,69],1.0),s_(17,-3)/30,.9)
ev(S.whoosh(.7),s_(18,-8),.6);ev(gstep(1.0),s_(18,0),1.4);ev(moo(1.15,72,1.6),e_(18,2),1.7);ev(horn(1.2,58),e_(18,2),.5);ev(gstep(.9),e_(18,14),1.3)
S.add(M,drone(c(18),c(20),33),c(18)/30,1.0)
for h,a in((s_(19,5),1.9),(e_(19,4),2.4),(e_(19,20),2.8)):ev(gstep(1.6,2.8),h,a);ev(rattle(.9,.6),h+1,.7)
heart(c(19),c(20),14,1.0);S.add(M,strings(c(19),c(20)+2,[56,57,62,63],1.1),c(19)/30,1.0)
S.add(M,drone(c(20),c(23),36,.9),c(20)/30,.9)
ev(breath(1.4,1.0),c(20)+2,.8);ev(gmove(1.5,1.6,.8),s_(20,6),1.8);ev(wind(1.0,1.2),s_(20,18),.7)
for k,n in enumerate((57,60,64,69)):S.add(M,S.pluck(n,1.4),(c(21)+4+k*7)/30,.6)
ev(murmur(1.6,.7),c(21),.7);ev(cheer(.8,.3),e_(21,-10),.4)
flame(c(22),c(23));ev(paper(.5),s_(22,4),.7);ev(sting2(1.2,.5),e_(22,-22),.4)
S.add(M,drone(c(23),NF,31,1.1),c(23)/30,1.1);S.add(M,strings(s_(23,-3),e_(23,14),[50,57,58],.9),s_(23,-3)/30,.8)
ev(gstep(2.2,3.0),e_(23,14),3.4);ev(rattle(1.2),e_(23,15),1.2);ev(scream(.9,24),e_(23,16),.8);ev(sting2(1.4,.8),e_(23,14),.8)
finish()
