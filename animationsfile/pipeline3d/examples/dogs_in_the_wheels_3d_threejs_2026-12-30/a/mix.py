import sys;sys.path.insert(0,'/home/claude/work/common');exec(open('/home/claude/work/common/mixlib.py').read())
import re
CUT=[int(x) for x in re.findall(r'^\[(\d+),\(f',open('../shots3.js').read(),re.M)]+[NF];c=lambda i:CUT[i];LN=lambda a,b:(CUT[b]-CUT[a])/30
def woof(f=330,L=.20,g=1):
    t=T(L);q=f*(1+.9*np.sin(np.pi*np.minimum(1,t/L*1.4))*np.exp(-t*3));ph=2*np.pi*np.cumsum(q*(1+.03*np.sin(2*np.pi*70*t)))/SR;o=sum(np.sin(ph*h)/h**.7 for h in range(1,10));return fade(np.tanh((S.bp(o,350,3200)*.8+S.bp(nz(L),500,3500)*.5)*1.4)*np.sin(np.pi*np.minimum(1,t/L*1.05))**.6*g,.004,.04)
def whine(L=.45,f=700):t=T(L);ph=2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/L)))/SR;return fade((np.sin(ph)+.3*np.sin(2*ph))*np.sin(np.pi*t/L)*.35,.02,.06)
def meow(L=.55,f=560,g=1):t=T(L);q=t/L;ph=2*np.pi*np.cumsum(f*(1+.45*np.sin(np.pi*q**.7))*(1+.01*np.sin(2*np.pi*22*t)))/SR;s=sum(np.sin(ph*k)/k**.8 for k in range(1,10));return fade((S.bp(s,600,1500)+S.bp(s,1800,3400)*.6)*np.sin(np.pi*q)**.6*.6*g,.02,.08)
def hiss2(L=.4):t=T(L);return fade(S.hp(nz(L),1800)*np.sin(np.pi*t/L)*.5,.02,.08)
def ting(f=2600,L=1.0):t=T(L);return fade(sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*d)/(i+1) for i,(r,d) in enumerate(((1,4),(1.51,6),(2.3,9))))*.45,.001,.2)
def clop(g=1):t=T(.07);return fade(S.bp(nz(.07),700,2600)*np.exp(-t*70)*g,.001,.02)
def pant(L=.2):t=T(L);return fade(S.bp(nz(L),900,3600)*np.sin(np.pi*t/L)**2*.4,.02,.04)
def cart(a,b,r=11,g=1):# wooden wheel on stones with paws running
    n=int((b-a)/30*r)
    for k in range(n):
        f=a+k*30/r+rng.uniform(-.3,.3)
        if f>1:ev(clop(rng.uniform(.4,1)*g),f,.7)
        if k%3==0:ev(wood(.35*g),max(1,f),.4)
        if k%5==0:ev(pant()*g,max(1,f),.5)
room(0,NF)
cart(0,c(4)-4,11);ev(woof(330),c(1)+4,1.3);ev(woof(350),c(1)+12,1.3);ev(woof(255),c(2)+6,1.2);ev(honk(330,.18),6,.6);ev(honk(330,.22),14,.6)
ev(S.whoosh(.9),c(3)-3,.7);ev(bell(392,1.8),c(3)+6,.5);ev(bell(523,1.8),c(3)+22,.4)
# workshop
for k in range(3):ev(clang(520,.5),c(4)+4+k*13,.35)
ev(S.scratch(.4) if hasattr(S,'scratch') else scratchq(.3),c(5)+6,.6);ev(scratchq(.3),c(5)+18,.6)
ev(S.musicbox(74,.8),c(6)+12,.5);ev(ting(2400),c(6)+20,.7);ev(whine(.45,760),c(7)+8,1.1);ev(rubber(.15,500),c(7)+7,.4)
ev(woof(300),c(8)+27,.8);ev(whine(.4,620),c(9)+18,1.0)
# running
cart(c(10),c(13),12,1.1);ev(woof(330),c(10)+9,1.3);ev(woof(260),c(11)+8,1.2);ev(rcreak_(.5) if 'rcreak_' in globals() else creak(.4),c(11)+2,.4)
for k in range(9):ev(tap(.8),c(12)+4+k*3.5,.5)
cart(c(13),c(14)+10,8,.8);ev(S.pop(),e_(8,1),.9);ev(S.pop(),e_(8,4),.9);ev(boing(330,.35),e_(8,2),.8);ev(ting(2900),s_(8,24),.7);ev(woof(380),s_(8,27),1.4);ev(woof(300),s_(8,31),1.4)
ev(slide(1,.6,200,1100),c(15)-2,.9);ev(S.whoosh(.6),c(15)+10,1.2);cart(c(15),c(18),18,.8)
ev(honk(330,.2),c(16)+8,.6);ev(rattle(1.8) if 'rattle' in globals() else creak(.6),c(16),.6);ev(cheer(.6,.4),c(17)+4,.5);ev(honk(300,.3),c(17)+10,.8)
# cat
ev(rubber(.15,600),s_(10,8),.7);ev(rubber(.15,640),s_(10,10),.7);ev(meow(.5),e_(10,2),1.3);ev(sting_ if False else S.musicbox(69,.8),c(19)+4,.4);ev(hiss2(),c(19)+25,.8)
cart(c(20),c(22),20,.75)
for k in range(5):ev(woof(rng.uniform(260,370)),c(20)+3+k*17,.6)
ev(meow(.4,720),e_(11,2),1.0);ev(crash(1.9)*.4,c(21)+30,.6);ev(cheer(.6,.4),c(21)+10,.5)
# nap
cart(c(22),c(22)+24,8,.8);ev(slide(0,.8,600,150),s_(12,10),.7);ev(creak(.5),s_(12,22),.6)
for k in range(3):ev(snore2(.6),c(23)+2+k*17,.9)
ev(slide(1,.7,200,900),c(24)+1,.7);ev(S.whoosh(.35),c(24)+8,.9);ev(S.whoosh(.3),c(24)+15,.9);ev(S.whoosh(.3),c(25)+3,.9);ev(S.whoosh(.3),c(25)+10,.9)
for k in range(4):ev(ting(2200+200*k,.4),c(25)+2+k*4,.4)
h=s_(13,17);ev(slam(),h,1.6);ev(S.thud(),h,1.0);ev(cheer(1.0,.4),h+3,.6);ev(woof(330),h+6,1.0);ev(woof(260),h+11,1.0)
# fair
fanfare(c(27)+2,.8);ev(cheer(LN(27,29),.55),c(27),.8);cart(c(28),c(29),9,.6)
ev(S.musicbox(62,1.0),c(29)+3,.5);ev(grrr_ if False else rubber(.2,240),c(29)+9,.5);ev(ting(1900,.5),c(29)+18,.5)
# swap
cart(c(30),c(33),9,1.0);ev(woof(340),c(30)+16,1.4);ev(woof(260),c(30)+21,1.3);ev(honk(330,.2),c(30)+12,.8);ev(honk(330,.25),c(32)+20,.8)
for k in range(10):ev(pant(.24),c(31)+k*6,.7)
ev(woof(330),e_(17,2),1.4);ev(woof(260),e_(17,7),1.3);ev(meow(.6,600),c(34)+9,1.4);ev(ting(2600),c(34)+16,.6)
ost(0,c(3)-3,ma,.44,[50,57,55,57]);ost(c(3),c(6),ma,.40,[50,57]);ost(c(6),c(8),mi,.30,[50,53]);ost(c(8),c(13),ma,.44,[50,57,55,57]);ost(c(13),c(15)-2,ma,.36,[50,57]);ost(c(15),c(18)-2,br,.50,[50,57,55,57]);ost(c(20),c(22)-1,br,.54,[50,57,55,57]);ost(c(24),c(26)-1,mi,.44,[50,53,55,57]);ost(c(27),c(29)-1,br,.50,[50,57,55,57]);ost(c(30),c(33)+4,ma,.48,[50,57,55,57]);ost(e_(17,2),NF-6,ma,.44,[50,57])
finish()
