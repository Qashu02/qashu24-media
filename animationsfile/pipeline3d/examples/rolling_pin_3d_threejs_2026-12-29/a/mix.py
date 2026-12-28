import sys;sys.path.insert(0,'/home/claude/work/common');exec(open('/home/claude/work/common/mixlib.py').read())
import re
CUT=[int(x) for x in re.findall(r'^\[(\d+),\(f',open('../shots3.js').read(),re.M)]+[NF]
def quack(L=.20,f=330,g=1):t=T(L);q=t/L;ph=2*np.pi*np.cumsum(f*(1.12-.30*q)*(1+.03*np.sin(2*np.pi*43*t)))/SR;s=sum(np.sin(ph*k)/k**.35 for k in range(1,18));return fade((S.bp(s,900,1500)*1.2+S.bp(s,2300,3300)*.8+S.bp(s,350,700)*.35)*np.minimum(1,(1-q)*4)*.35*g,.006,.05)
def sea(L,g=1,sp=.35):t=T(L);a=.45+.55*np.sin(2*np.pi*sp*t+rng.uniform(0,6))**2;return fade((S.bp(nz(L),180,1100)*a*.42+S.bp(nz(L),1200,4200)*a**2*.12)*g,.15,.2)
def paddles(L,r=3,g=1):# boards hitting the water, wheel rumble, iron creak
    t=T(L);o=S.lp(nz(L),110)*1.6*g+S.lp(np.sign(np.sin(2*np.pi*31*t)),160)*.12*g
    for k in range(int(L*r)):
        l=.42;x=(S.bp(nz(l),250,2600)*np.exp(-T(l)*11)*1.1+S.lp(nz(l),200)*np.exp(-T(l)*16)*2);i=int((k/r+rng.uniform(0,.03))*SR);o[i:i+len(x)]+=x[:max(0,len(o)-i)]*g*rng.uniform(.6,1)
    return fade(o*.7,.08,.15)
def splash(L=1.0,g=1):t=T(L);return fade((S.bp(nz(L),300,5200)*np.exp(-t*4.2)*np.minimum(1,t*40)*1.4+S.lp(nz(L),180)*np.exp(-t*9)*3)*g,.003,.25)
def thunder(L=3.0,g=1):
    t=T(L);o=S.bp(nz(L),400,6000)*np.exp(-t*13)*2.0+S.lp(nz(L),190)*np.exp(-t*1.4)*(1+.7*np.sin(2*np.pi*3.1*t)+.4*np.sin(2*np.pi*7.3*t))*5;return fade(np.tanh(o*g),.002,.8)
def rainS(L,g=1):return fade((S.hp(nz(L),2600)*.16+S.bp(nz(L),500,2400)*.16)*g,.12,.2)
def gale(L,g=1):t=T(L);f=420+200*np.sin(2*np.pi*.7*t)+90*np.sin(2*np.pi*1.7*t+1);ph=2*np.pi*np.cumsum(f)/SR;return fade((S.bp(nz(L),250,1300)*(.6+.4*np.sin(2*np.pi*.7*t))*.8+np.sin(ph)*.05)*g,.12,.2)
def toot(L=.7,g=1):t=T(L);return fade((sum(np.sin(2*np.pi*f*t*(1+.004*np.sin(2*np.pi*6*t)))for f in(392,494,587))*.16+S.bp(nz(L),1200,5000)*.10)*np.minimum(1,t*18)*g,.02,.12)
def rcreak(L=.7,f=120):t=T(L);ph=2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*t/L))*(1+.08*np.sin(2*np.pi*11*t)))/SR;return fade(S.bp(np.sign(np.sin(ph))*(np.sin(2*np.pi*27*t)>.1),240,2200)*np.sin(np.pi*t/L)*.35,.03,.08)
def ting(f=2600,L=1.2):t=T(L);return fade(sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*d)/(i+1) for i,(r,d) in enumerate(((1,4),(1.51,6),(2.3,9))))*.45,.001,.2)
def fire(L,g=1):return fade((S.lp(nz(L),260)*1.4+S.bp(nz(L),900,4200)*(rng.random(int(L*SR))>.996)*2.6)*g,.1,.15)
def die(L=1.3):t=T(L);ph=2*np.pi*np.cumsum(150*np.exp(-t*1.7)+22)/SR;return fade(S.lp(np.sign(np.sin(ph)),500)*np.exp(-t*1.1)*.6,.02,.3)
def shiver(L=.5):t=T(L);return fade(S.bp(nz(L),2500,6000)*(np.sin(2*np.pi*13*t)>.3)*.35,.01,.05)
c=lambda i:CUT[i];LN=lambda a,b:(CUT[b]-CUT[a])/30
def gstep(g=1,L=2.4,debris=1):
    t=T(L);sub=np.sin(2*np.pi*np.cumsum(30+46*np.exp(-t*16))/SR)*np.exp(-t*3.6)*1.5;body=S.lp(nz(L),150)*np.exp(-t*4.5)*5.0;hit=S.bp(nz(L),90,900)*np.exp(-t*24)*2.2;rum=S.lp(nz(L),70)*np.exp(-t*1.5)*np.minimum(1,t*9)*4.0
    dirt=S.bp(nz(L),700,3800)*np.exp(-t*4.2)*np.minimum(1,t*30)*(rng.random(len(t))>.985).astype('f4');dirt=np.convolve(dirt,np.exp(-np.arange(240)/50),'same')*.9*debris
    o=sub+body+hit+rum+dirt;d=int(.27*SR);o[d:]+=S.lp(o[:-d].copy(),260)*.30;return fade(np.tanh(o*.9*g),.002,.5)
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

room(0,NF)
# 0-1 night, the ship comes
put(sea(LN(0,2),1),0,1.0);ev(paddles(LN(0,1),3.4),0,.75);ev(toot(.8),4,.55);ev(S.pop(),c(1)+4,.8);ev(S.pop(),c(1)+8,.8);ev(S.pop(),c(1)+12,.8)
# 2-3 sick
put(sea(LN(2,4),1.6,.6),c(2),1.0);ev(splash(.9),c(2)+6,.7);ev(rcreak(.8,95),c(2)+10,.8);ev(rcreak(.8,120),c(3)+4,.7);ev(tummy(.8),c(3)+3,.9);ev(burp(.35),c(3)+18,.8)
# 4-5 kitchen
for k in range(4):ev(wood(.7),c(4)+8+k*15,.45);ev(rubber(.12,300),c(4)+14+k*15,.25)
ev(ting(2300,1.1),c(5)+2,1.0);ev(S.musicbox(79,.9),c(5)+4,.6);ev(S.musicbox(84,.9),c(5)+8,.6)
# 6-7 spin / still
ev(paddles(LN(6,7),7,1.2),c(6),1.0);ev(splash(.9),c(6)+4,.5)
put(hum2(LN(7,8)),c(7),2.0);ev(paddles(LN(7,8),7,.35),c(7),.5);ev(S.clink(),c(7)+8,.6);ev(S.clink(),c(7)+24,.6);ev(S.musicbox(74,1.1),c(7)+4,.4)
# 8-9 promise + crowd
fanfare(c(8)+1,.75);ev(cheer(LN(8,10)+.2,.45),c(8)+4,.7);ev(slam(),c(8)+8,.7)
put(sea(LN(9,14),1),c(9),.8);ev(paddles(LN(9,10),3,.6),c(9),.5)
# 10 about five
ev(paddles(LN(10,12),1.1,.8),c(10),.8);ev(rcreak(1.2,60),c(10)+14,.8)
for k in range(4):ev(S.bp(nz(.12),500,2500)*np.exp(-T(.12)*30)*.6,s_(8,14)+k*7,.8)
# 11 duck
for h in(0,9):ev(quack(.22,330),e_(8,20)+h,1.6)
ev(flap(.5,8,12),e_(8,35),.8);ev(splash(.8),e_(8,36),.8);ev(S.whoosh(.35),e_(8,37),.7)
# 12 success
ev(cheer(.7,.2),s_(9,2),.35)
for k in range(9):ev(tap(1.0),c(12)+3+k*3.4,.7)
for k in range(3):ev(ting(2000+300*k,.5),s_(9,3)+k*3,.5)
# 13 big trip
ev(toot(.9),c(13)+2,.75);ev(paddles(LN(13,14),4),c(13),.8)
# 14 no coal
ev(fire(LN(14,15)),c(14),.8);ev(S.crack(),c(14)+8,.5);ev(clang(420,.5),c(14)+10,.5);ev(die(1.2),e_(10,-12),1.0);ev(steam(.8),e_(10,-6),.8)
# 15-16 rowing
put(sea(LN(15,17),1.0),c(15),1.0)
for k in range(3):f=c(15)+4+k*26;ev(rcreak(.4,170),f,.55);ev(splash(.6,.7),f+9,.55)
ev(quack(.16,360),c(15)+16,.9);ev(quack(.16,350),c(16)+12,.9)
# 17 again
ev(fire(1.4),c(17),.9);ev(wood(1),c(17)+10,.5);ev(S.whoosh(.4),s_(12,2),.8);ev(die(1.1),s_(12,18),1.1);ev(pffft(.5,420,1.0),s_(12,30),1.1);ev(steam(.6),s_(12,32),.7)
# 18 tree
put(sea(LN(18,19),.9),c(18),.9);ev(rcreak(1.0,70),s_(14,14),1.3);ev(rcreak(.9,110),s_(14,30),1.1);ev(rubber(.3,160),s_(14,34),.7);ev(S.rustle(.6),s_(14,20),.8)
# 19-21 storm
L=LN(19,22);put(rainS(L,1.3),c(19),1.2);put(gale(L,1.2),c(19),1.1);ev(thunder(3.2),s_(15,14),1.5);ev(sea(L,2.0,.7),c(19),.8);ev(splash(1.2,1.3),c(19)+8,1.0);ev(splash(1.2,1.2),c(21)+4,.9)
ev(rattle(LN(20,21),1.1),c(20),.9);ev(slide(0,.5,900,250),c(20)+4,.6);ev(slide(1,.5,250,900),c(20)+17,.6);ev(clang(700,.5),c(20)+15,.5);ev(crash(1.9)*.4,c(20)+20,.6);ev(quack(.15,340),c(20)+26,.8);ev(scream(.7,4),c(20)+6,.5)
ev(scream(.6,1),c(21)+2,.8);ev(flapc(.4),c(21)+3,.6)
# 22-23 ice
put(gale(LN(22,24),.45),c(22),.9);ev(slam(),c(22)+3,1.2);ev(S.crack(),c(22)+4,1.2);ev(S.crack(),c(22)+13,.8);ev(die(1.0),c(22)+4,.7);ev(shiver(.5),c(22)+30,.6)
for k in range(5):ev(shiver(.22),c(23)+2+k*9,.7)
ev(quack(.18,340),e_(17,2),1.2);ev(ting(3100,.7),s_(17,5),.5)
# 24 escape
put(sea(LN(24,28),1.0),c(24),.9);ev(rcreak(.8,140),c(24)+4,1.1);ev(S.crack(),s_(18,17),1.6);ev(boing(230,.4),s_(18,17),.9);ev(paddles(1.0,6,1.1),s_(18,20),1.0);ev(slide(0,.6,700,200),s_(18,24),.5)
# 25 crash
ev(paddles(LN(25,26),6,1.0),c(25),.8);h=e_(18,-6);ev(crash(2.0),h,1.7);ev(clang(210,1.4),h,1.3);ev(splash(1.3,1.4),h+1,1.2);ev(toot(.35),h-14,.5);ev(slide(1,.5,300,1100),h+2,.6)
# 26 Toronto
put(rainS(LN(26,27)*.55,.9),c(26),1.0);ev(honk(294,.28),c(26)+4,.7);ev(honk(262,.22),c(26)+14,.6);ev(S.whoosh(.8),s_(19,14),.9);ev(gstep(.5,1.2),s_(19,30),.6)
q=c(27)+7
for f in(q-19,q-10):ev(quack(.20,320),f,1.5)
# 27 question
put(sea(LN(27,28),1),c(27),.9);ev(paddles(LN(27,28),3.4,.7),c(27),.6);ev(quack(.2,335),e_(20,8),1.5);ev(flap(.5,8,12),e_(20,6),.5);ev(toot(.5),e_(20,14),.4)
ost(0,c(2)-2,br,.46,[50,57,55,57]);ost(c(2),c(4)-2,mi,.36,[50,53]);ost(c(4),c(6)-2,ma,.42,[50,57,55,57]);ost(c(6),c(10),br,.48,[50,57,55,57]);ost(c(10),e_(8,14),mi,.34,[50,53]);ost(c(12),c(14)+22,br,.46,[50,57,55,57]);ost(c(15),c(17)+18,ma,.42,[50,57]);ost(c(18),c(19)-3,ma,.36,[50,57]);ost(c(19),c(22)-1,mi,.52,[50,53,55,57]);ost(c(24),e_(18,-8),mi,.44,[50,53,55,57]);ost(c(26),NF-8,br,.44,[50,57,55,57])
finish()
