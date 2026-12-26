import sys;sys.path.insert(0,'/home/claude/work/common');exec(open('/home/claude/work/common/mixlib.py').read())
def scr(L=.35,f=420,g=1):# bad violin note
    t=T(L);ph=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*6.5*t)+.02*S.lp(nz(L),30)))/SR;o=sum(np.sin(ph*k)/k for k in range(1,9));return fade((S.bp(o,350,3200)*.42+S.bp(nz(L),1500,5200)*.10)*g,.02,.05)
def foot(g=1):t=T(.10);return fade((np.sin(2*np.pi*210*t)*np.exp(-t*60)*.9+S.bp(nz(.10),700,2600)*np.exp(-t*85)*.6)*g,.001,.02)
def toot(f=620,L=.4):t=T(L);o=np.sin(2*np.pi*f*t+.4*np.sin(2*np.pi*6*t))+.3*np.sin(4*np.pi*f*t);return fade(S.lp(o,3000)*.4,.02,.06)
def dogwh(L=.42):t=T(L);return fade(np.sin(2*np.pi*np.cumsum(2300+60*np.sin(2*np.pi*24*t))/SR)*.16+S.bp(nz(L),1800,4000)*.05,.02,.06)
def bark(f=330,L=.16):t=T(L);ph=2*np.pi*np.cumsum(f*(1+.6*np.sin(np.pi*t/L)))/SR;return fade(S.bp(np.sign(np.sin(ph))+nz(L)*.5,250,1900)*np.sin(np.pi*t/L)*1.0,.004,.03)
def march(a,b,d=6,g=.5,b0=None):
    k=0
    while a+k*d<b:put(foot(1),a+k*d,g*(1 if k%2 else .8));k+=1
def click():return tap(1.2)
NS=lambda a,b:put(hum2(P(a,b))*1.3,a,1)
for a,b in((0,NF),):NS(a,b)
# hook
march(0,12,3,.8);ev(boing(190,.45),11,.9);ev(clang(420,.9),12,.35);ev(S.pop(),11,.8);ev(S.whoosh(.35),22,.5);ev(slide(0,.5,300,520),40,.45)
ev(S.whoosh(.3),s_(1,-3),.4);ev(S.clink(),s_(1,10),.3)
ev(S.thud(),s_(1,34),.6);ev(hum(.9),s_(1,34),.8);ev(beep(900,.08),s_(1,44),.25);ev(beep(900,.08),s_(1,54),.25)
ev(S.musicbox(74,.7),s_(2),.6);ev(S.pop(),s_(2,6),.5);steps(s_(2,32),2,6,.5);ev(S.clink(),s_(2,50),.35);ev(rubber(.2,300),s_(2,62),.3)
ev(S.whoosh(.8),s_(3,4),.8);ev(creak(.4),s_(3,18),.4)
ev(boom(1.1,.35),s_(4),.7);put(wind(1.2,2.2),s_(4),1.6)
for k in range(5):ev(foot(1),s_(4)+k*6,.5)
for k in range(5):ev(S.bp(nz(.09),1200,5200)*np.exp(-T(.09)*40)*.9,e_(4,5)+k*5.7,.9)
# pipe, whistle, dog
ev(S.whoosh(.25),s_(6,-3),.4);ev(toot(620,.42),e_(6,1),1.0);ev(S.whoosh(.25),s_(7,-3),.4);ev(dogwh(.5),e_(7,-2),.9)
for k in range(3):ev(bark(320+30*k),e_(7,8)+k*6,1.1)
steps(e_(7,0),3,3,.6);ev(S.whoosh(.3),e_(7,-1),.5)
ev(growl(.6,95,.35),s_(8,1),.5)
# violin
ev(S.whoosh(.3),s_(9,-2),.4);ev(S.musicbox(76,.5),s_(9,14),.4)
for k,(f,L) in enumerate(((440,.30),(466,.26),(392,.34),(554,.42))):ev(scr(L,f),e_(9,-2)+k*9.2,1.15)
march(e_(9,9),s_(10,-6),6,.5)
for k in range(2):ev(snore2(.45),s_(10,-4)+k*13,.35)
# phone, Bell
for k in range(2):ev(bell(1250,.32),s_(11,-2)+k*9,.35)
ev(click(),s_(11,14),.5);ev(fanfare(s_(11,38),.55) if False else S.whoosh(.4),s_(11,36),.7);fanfare(s_(11,40),.55);ev(S.thud(),s_(11,46),.5)
for k in range(6):ev(creak(.16),s_(12,2)+k*7,.30)
ev(boing(150,.5),s_(12,45),.8);ev(S.rustle(.4),s_(12,43),.8);ev(S.pop(),s_(12,46),.7)
ev(beep(700,.1),s_(13,2),.2);ev(hum(.7),s_(13),.6)
# the tiny footsteps
for k in range(14):ev(foot(1.2),e_(13,4)+k*2.7,1.25 if k%2 else 1.0)
ev(slide(1,.25,300,900),s_(14,-2),.5);ev(S.pop(),s_(14),.6)
for k in range(17):ev(foot(1),s_(15,-2)+k*3,.55 if k%2 else .42)
ev(S.crack(),s_(15,49),.4);ev(rubber(.25,240),s_(15,51),.3)
ev(S.whoosh(.25),s_(16,-3),.4);ev(S.tick(True),s_(16,20),.4)
ev(S.musicbox(79,.8),s_(17,2),.5)
for k in range(7):ev(chip(1300+260*(k%3),.10,1.3),s_(17,20)+k*6,.28)
# night
ev(S.whoosh(.3),s_(18,-3),.4);ev(S.bp(nz(.35),500,3000)*np.exp(-T(.35)*9)*.8,e_(18,3),.6);ev(wood(1.1),e_(18,4),.9)
for k in range(3):ev(S.tick(k%2==0),e_(18,12)+k*6,.5)
ev(rubber(.12,500),e_(18,14),.35);ev(rubber(.12,520),e_(18,18),.35)
ev(S.tick(True),s_(19,-3),.4);ev(S.tick(False),s_(19,16),.4)
# party: own little dance band
a0=s_(20,-3);z0=s_(21,-2)
ev(boom(.9,.3),a0,.8);ev(cheer(2.2,1.0),a0,1.2);yay(a0+4,9);yay(a0+34,7)
bt=.25;t0=a0/30;k=0;BS=[38,38,45,43];ML=[74,78,81,78,83,81,78,74,76,79,83,79,81,78,74,78]
while t0+k*bt/2<z0/30-.03:
    t=t0+k*bt/2
    if k%2==0:S.add(E,drum(70),t,.95)
    if k%4==2:S.add(E,S.bp(nz(.14),900,6000)*np.exp(-T(.14)*28)*.9,t,.6)
    S.add(E,S.hp(nz(.05),5000)*np.exp(-T(.05)*70)*.35,t,.5)
    if k%2==0:S.add(E,tuba(BS[(k//4)%4],.2),t,.75)
    S.add(E,S.pluck(ML[k%16],.25),t,.85)
    if k%2==1:S.add(E,S.pluck(ML[k%16]-12,.25),t,.5)
    k+=1
# freeze: record scratch, silence, one cricket-free blink
ev(scratchq(.35),z0,1.6);ev(slide(0,.35,200,900),z0,.8);ev(wood(1.2),z0+3,.7)
ev(rubber(.12,520),e_(21,4),.45);ev(rubber(.12,470),e_(21,11),.45);ev(S.pop(),e_(21,17),.35)
ost(0,e_(2),ma,.40,[50,57,55,57]);ost(s_(3),s_(4,-3),mi,.42,[50,53]);ost(s_(6),e_(7),ma,.38,[50,57,55,57]);ost(s_(9),e_(9,-4),ma,.36,[50,57])
ost(s_(11),s_(13,-2),br,.46,[50,57,55,57]);ost(s_(15),s_(16,-3),mi,.44,[50,53,55,57]);ost(s_(17),s_(18,-3),ma,.34,[50,57,55,57])
finish()
