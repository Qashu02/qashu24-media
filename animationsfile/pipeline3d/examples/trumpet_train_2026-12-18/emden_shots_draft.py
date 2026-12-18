# ---------------- sets (Emden, 1914)
PEN=penang(); ISL=island(); OSEA=opensea(); DES=desert(); HEIM=heimat()
SMK=[smoke_layer('esmk1',3000,-1200,-1400,2.5),smoke_layer('esmk2',3000,1500,-1700,3.0)]
BURST=[sunburst("bu1",2600)]
MAP=mapbox()
def gs(k): return [GS1,GS2,GS3][k%3]
def crew(f,xs,z=1350,arm="down",expr="smug",mouth=None,cs=None,bob=0):
    cs=cs or [GS1,GS2,GS3]
    return [ch(cs[k%len(cs)],st(expr,mouth or ("wide" if (f//5+k)%3==0 else "smirk"),arm,"down",f,off=k*7,bob=bob*math.sin(f/3+k)),x,0,z+(k%2)*180) for k,x in enumerate(xs)]
def emden(x,z,y=0,s=1.0,**k): return ship_layer('em','emden',x,z,y,s,flag=k.pop('flag','none'),**k)
def zhem(x,z,y=0,s=1.0,**k): return ship_layer('zh','zhem',x,z,y,s,flag='rus',**k)
DECK=lambda: [emden(1400,2100,y=420,s=1.25)]
# ---------------- shots: (f,t) -> (layers, cam, fx)
def s_hook_ship(f,t):   # water-level slow push: the Emden glides into the harbour at dawn
    lay=PEN+[emden(400-300*t,2900,y=0,s=1.0), dict(seagull(1500,-700+400*t,-1500+40*math.sin(f/3),(f//4)%2),fg=True), dict(seagull(1300,600-300*t,-1800,(f//5)%2),fg=True)]
    return lay, mv(C(-200,-350,300),C(-100,-420,700),t,"lin"), None
def s_hook_fake(f,t):   # snap push / tilt up to the FAKE canvas funnel
    lay=PEN+[emden(-300,2600,y=0,s=1.0)]
    return lay, mv(C(-300,-500,800),C(-560,-1250,1800),min(1,t*2.2),"out"), None
def s_hook_crew(f,t):   # sailors hold the canvas funnel steady, grinning (busy deck)
    lay=PEN+DECK()+crew(f,[-1100,-350,400,1150],1300)+[railing('rail1',700),rope('rope1',-700,800),barrel('bar1',900,820)]
    return lay, mv(C(-300,-900,150),C(100,-900,300),t,"lin"), None
def s_mueller(f,t):     # OTS from a sailor to Captain von Mueller: "Four funnels..."
    lay=PEN+DECK()+[ch(MUELLER,st("smug",talk("M",f,"smirk"),"chest","down",f,gaze=(-1,0),flip=True),250,0,1200), ch(GS2,st("smug","closed","down","down",f),-560,0,760), crates('cr1',1100,900)]
    return lay, mv(C(-150,-950,200),C(80,-980,440),t,"lin"), None
def s_crane_pen(f,t):   # crane down over Penang harbour at dawn: sampans, steamers, the town
    lay=PEN+[zhem(1400,3300,s=0.9), dict(seagull(1600,-800+600*t,-2600,(f//4)%2),fg=True)]+[ship_layer('st','zhem',-2400,3600,0,0.5,flag='none')]
    return lay, mv(C(0,-3800,-1200),C(300,-700,200),t,"out"), None
def s_lookout(f,t):     # pan to the Russian deck: the lookout chair is EMPTY, a sailor snores
    lay=PEN+[zhem(-200,2200,y=420,s=1.25), ch(RS1,st("closed","o" if (f//20)%2 else "closed","down","down",f,tilt=-12),350,0,1250), barrel('bar2',-700,900), rope('rope2',800,850), railing('rail2',700,'#e8e4d8')]
    return lay, mv(C(-500,-950,220),C(300,-950,300),t,"io"), None
def s_slide(f,t):       # slow lateral dolly: the Emden slides up beside the Russian cruiser
    lay=PEN+[zhem(900,3000,s=1.0), emden(-1600+900*t,2500,s=1.0)]
    return lay, mv(C(-600,-500,200),C(300,-520,300),t,"lin"), None
def s_flag(f,t):        # the German flag snaps up: sailors cheer (only cheer beat: arms up)
    up=ease(min(1,t*2.2),"out")
    lay=PEN+DECK()+crew(f,[-900,-200,550],1300,arm="raise" if t>0.4 else "down",mouth="wide",bob=8)+[railing('rail1',700), emden(1400,2100,y=420+380*(1-up),s=1.25,flag='ger')]
    return lay, mv(C(300,-1300,500),C(350,-1400,650),t,"out"), None
def s_boom(f,t):        # BOOM: torpedo hits, flash + shake + splash
    fl=(W*0.55,H*0.5,1-t*2) if t<0.5 else None
    sx,sy=shake(f,18) if t<0.7 else (0,0)
    lay=PEN+[zhem(0,2600,s=1.0,tilt=-3*t), splash('sp',300,2550,0,1.2,min(1,t*1.5))]+SMK
    return lay, C(sx,-700+sy,600), ("flash",fl) if fl else None
def s_gone(f,t):        # ...Gone! the cruiser sinks, slow push, bubbles
    lay=PEN+[zhem(0,2600,s=1.0,tilt=-6-10*t,dy=900*ease(t,"in"))]+SMK+[dict(seagull(1400,-300+500*t,-1400,(f//4)%2),fg=True)]
    return lay, mv(C(0,-650,500),C(0,-600,800),t,"lin"), None
def s_crazy(f,t):       # "But here's the crazy part": slow creep on the hotel balcony doors, the town
    lay=PEN+[railing('rail3',800),potted_palm('pp1',-900,850),potted_palm('pp2',1000,900),tea_table('tt0',300,1000)]
    return lay, mv(C(0,-900,-200),C(0,-950,250),t,"in"), None
def s_hotel(f,t):       # the captain in his bathrobe and his wife sip tea on the hotel balcony
    lay=PEN+[ch(CHERK,st("smug","closed","chest","down",f,gaze=(-1,0)),-250,0,1250), ch(WIFE2,st("smug","closed","chest","down",f,flip=True,off=5),450,0,1300), tea_table('tt1',100,1050), potted_palm('pp3',-1100,900), railing('rail3',760)]
    return lay, mv(C(-300,-950,250),C(150,-960,380),t,"lin"), None
def s_ots_far(f,t):     # OTS from the captain: far out in the harbour, his ship explodes
    fl=(W*0.62,H*0.42,1-(t-0.2)*3) if 0.2<t<0.5 else None
    lay=PEN+[zhem(700,3400,s=0.7,tilt=-5*t,dy=300*t)]+SMK[:1]+[ch(CHERK,st("smug","closed","chest","down",f,gaze=(1,-0.2),flip=True),-450,0,700), railing('rail3',760)]
    return lay, mv(C(-150,-900,100),C(150,-900,260),t,"lin"), ("flash",fl) if fl else None
def s_wife(f,t):        # the wife, deadpan side-eye, sips
    lay=PEN+[ch(WIFE2,st("smug","closed","chest","down",f,gaze=(-1,0),flip=True),0,0,1150), potted_palm('pp4',800,900), railing('rail3',760)]
    return lay, mv(C(0,-930,450),C(0,-960,620),min(1,t*2.4),"out"), None
def s_shock(f,t):       # dutch snap push on the captain: "Wait... that's MY ship!"  (cup flies: one arm-up beat)
    sx,sy=shake(f,6)
    lay=PEN+[ch(CHERK,st("shock",talk("O",f,"o"),"raise" if t>0.55 else "chest","down",f,gaze=(1,-0.2)),0,0,1150), tea_table('tt2',700,950), railing('rail3',760)]
    return lay, mv(C(sx,-850+sy,250,1,-0.1),C(sx,-960+sy,640,1,-0.04),min(1,t*2.5),"out"), None
def s_beached(f,t):     # 12 days later: the Emden beached and burning on a reef (slow crane)
    lay=ISL[:2]+[emden(0,3200,y=-150,s=1.0,tilt=-6,burn=True)]+ISL[2:]+SMK
    return lay, mv(C(-300,-1600,0),C(-100,-900,400),t,"io"), None
def s_nope(f,t):        # "Game over? ... Nope!": snap push on Muecke grinning on the beach, palms, crew
    lay=ISL+[L('palms1',palm(-1800,2200,300)+palm(1600,2400,-250),(-2400,-2600,4600,2650),2200)]+[ch(MUECKE,st("smug","smirk" if t<0.6 else "wide","down","down",f,gaze=(-1,0),flip=True),0,0,1150)]+crew(f,[-1400,1300],1700)
    return lay, mv(C(-100,-850,250),C(0,-960,620),min(1,t*2.5),"out"), None
def s_island(f,t):      # wide: fifty sailors on a tiny island, crates, palms (busy)
    lay=ISL+[L('palms2',palm(-2600,2600,350)+palm(-1200,2300,-200)+palm(2400,2700,-300),(-3200,-3000,6400,3050),2600)]+crew(f,[-1700,-1100,-500,100,700,1300,1900],1500)+[crates('cr2',-1400,1000,3),barrel('bar3',1500,950)]
    return lay, mv(C(-400,-1000,-300),C(400,-1000,-100),t,"lin"), None
def s_schooner(f,t):    # the rotten LEAKING old sailboat Ayesha, water spurting, pan along
    lay=ISL[:2]+[schooner('ay',-200+200*t,2400,y=60,s=1.0,leak=f//3)]+[ISL[2]]+crew(f,[-1200,1100],1350,arm="bent",expr="worry",cs=[GS1,GS3])
    return lay, mv(C(-500,-1200,0),C(300,-1100,200),t,"io"), None
def s_muecke(f,t):      # low hero on Muecke at the mast: "Boys... we're going HOME!"
    lay=OSEA[:1]+[schooner('ay2',300,2000,y=400,s=1.3,leak=f//3)]+OSEA[1:]+crew(f,[-1100,1050],1500,mouth="smirk")+[ch(MUECKE,st("smug",talk("U",f,"smirk"),"down","down",f,gaze=(-1,-0.2),flip=True),0,0,1150), rope('rope3',-700,800)]
    return lay, mv(C(0,-500,200),C(0,-620,420),t,"out"), None
def s_sea(f,t):         # fast tracking speed-ramp beside the schooner on the open sea, sailors bailing
    x=-1200+ramp(t)*2400
    lay=OSEA+[schooner('ay3',x-200,2300,y=0,s=1.0,leak=f//3)]+[dict(seagull(1300,x+600,-1500,(f//3)%2),fg=True)]
    return lay, C(x,-700,400), None
def s_map(f,t):         # straight top-down map: the route draws Cocos -> Sumatra -> Arabia -> Constantinople
    return MAP, mv(C(300,400,1200),C(-200,-300,700),t,"io"), ("route",min(1,t*1.15))
def s_desert(f,t):      # slow lateral dolly: the sailors trek across the Arabian desert, sun blazing
    lay=DES[:1]+[sun_layer()]+DES[1:]+[ch(gs(k),st("worry" if k%2 else "smug","closed","hold" if k%2 else "down","down",f,off=k*5,walk=walk(f,k,2.0)),-1800+k*650+300*t,0,1400+(k%2)*200) for k in range(6)]+[ch(MUECKE,st("smug","closed","down","down",f,walk=walk(f,9,2.0)),-2300+300*t,0,1250)]
    return lay, mv(C(-1200,-900,150),C(-200,-950,250),t,"lin"), None
def s_parade(f,t):      # Germany: crowd cheering, flags, confetti (cheer beat: arms up allowed)
    lay=HEIM+[bunting('bunt1')]+[ch([CROWD_M,CROWD_W][k%2],st("smug","wide","raise" if k%2 else "down","down",f,off=k*4,bob=8*math.sin(f/3+k)),-2200+k*560,0,1800) for k in range(8)]+crew(f,[-700,0,700],1300,mouth="wide",bob=5)+[confetti('conf',f)]
    return lay, mv(C(0,-1100,-200),C(0,-1000,150),t,"lin"), None
def s_end(f,t):         # newspaper slides in, then slow zoom-out on Muecke and the crew as heroes
    n=news_hero(650); n["dx"]=766+900*(1-ease(min(1,t*2.2),"out")); n["dy"]=-110; n["s"]=0.15
    lay=HEIM+[bunting('bunt1')]+crew(f,[-800,800],1350,mouth="smirk")+[ch(MUECKE,st("smug","smirk","down","down",f),0,0,1150), confetti('conf',f), n]
    return lay, mv(C(120,-950,380),C(60,-1050,-200),t,"io"), None
def lerp(a,b,t): return a+(b-a)*t
def a(i): return int(round(LN[i][0]*FPS))
PLAN={0:[s_hook_ship,s_hook_fake,s_hook_crew],1:[s_mueller],2:[s_crane_pen,s_lookout],3:[s_slide,s_flag,s_boom,s_gone],4:[s_crazy],
 5:[s_hotel,s_ots_far,s_wife],6:[s_shock],7:[s_beached,s_nope],8:[s_island,s_schooner],9:[s_muecke],10:[s_sea,s_map,s_desert],11:[s_parade,s_end]}
WEIGHT={0:[0.36,0.32,0.32],3:[0.28,0.24,0.22,0.26],5:[0.36,0.36,0.28],7:[0.55,0.45],8:[0.5,0.5],10:[0.33,0.34,0.33],11:[0.45,0.55],2:[0.5,0.5]}
SHOTS=[]
for i,fns in PLAN.items():
    s0=0 if i==0 else a(i); s1=a(i+1) if i+1<len(LN) else TOTAL
    w=WEIGHT.get(i,[1/len(fns)]*len(fns)); acc=s0
    for k,fn in enumerate(fns):
        e=s1 if k==len(fns)-1 else acc+int(round((s1-s0)*w[k])); SHOTS.append((acc,e,fn)); acc=e
