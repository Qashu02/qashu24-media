import sys, math
E='/home/claude/qashu24-media/animationsfile/pipeline3d/examples/'
sys.path[:0]=['/home/claude/work','/home/claude/work/celkit',E+'mons_2026-12-11_parallax',E+'taxis_2026-12-13_parallax',E+'tanga_2026-12-12_parallax']
from scenes import *
from scenes_m import smoke
GOLD="#e8b83a"
MED=[(0,"#2a6ab8"),(0.45,"#6aaee0"),(0.8,"#f2d8a8"),(1,"#f8e8c0")]
DUSK=[(0,"#2a2c6a"),(0.35,"#a8466a"),(0.62,"#f07a4a"),(0.82,"#f8b860"),(1,"#fbe0a0")]
DAWN=[(0,"#3a5aa0"),(0.45,"#a8a0c8"),(0.75,"#f4b890"),(1,"#fbe0b0")]
def mountains(key,pal,col="#6a5a8a",snow=True):
    z=6200; o=""
    for cx,hh,c in ((-4800,2300,col),(-1500,3000,col),(2600,2500,col),(5600,2000,col)):
        o+=shape([(cx-hh*1.5,400),(cx-hh*0.3,-hh*0.8),(cx,-hh),(cx+hh*0.4,-hh*0.75),(cx+hh*1.5,400)],c,7,INK,0.3,1)
        o+=fill([(cx,-hh),(cx+hh*0.4,-hh*0.75),(cx+hh*1.5,400),(cx+hh*0.2,400)],"#2a2448",0.3,opacity=0.25)
        if snow: o+=shape([(cx-hh*0.3,-hh*0.8),(cx,-hh),(cx+hh*0.4,-hh*0.75),(cx+hh*0.2,-hh*0.68),(cx,-hh*0.78),(cx-hh*0.15,-hh*0.7)],"#f4f0f8",4,INK,0.3,1)
    return L(key,o,(-8000,-3400,16000,3900),z,dy=-1500)
def olive(x,y,s=1.0):
    o=stroke([(x,y),(x+20*s,y-260*s)],30*s,"#5a3a24")
    for dx,dy,r in ((-90,-300,120),(60,-340,130),(0,-420,110),(120,-260,90)):
        o+=shape(ellipse_pts(x+dx*s,y+dy*s,r*s,r*0.75*s,12),"#7a9a5a",4,INK,0.4,1)
    return o
def salonika(pal=MED):
    out=[sky("sal_sky",pal,9000,sun=(1600,-2600,400,"#ffe6a0"),clouds=True,horizon=-300), mountains("sal_mtn",pal)]
    z=3400; o=sshape([(-7000,-60),(7000,-60),(7000,600),(-7000,600)],"#3a7ab8",4)   # the bay
    for k in range(14): o+=stroke([(-6000+k*900,140+(k%3)*120),(-5600+k*900,140+(k%3)*120)],6,"#e8f4ff",opacity=0.6)
    seed("salt"); x=-6200
    while x<6200:
        bw=R(260,520); bh=R(300,900); o+=sshape([(x,-60),(x,-60-bh),(x+bw,-60-bh),(x+bw,-60)],["#f6f0e0","#f2e2c4","#e8d4b0"][int(R(0,3))],5)
        o+=sshape([(x-20,-60-bh),(x+bw/2,-60-bh-140),(x+bw+20,-60-bh)],"#c8643a",4)
        o+=sshape([(x+bw*0.3,-60-bh*0.6),(x+bw*0.5,-60-bh*0.6),(x+bw*0.5,-60-bh*0.6+100),(x+bw*0.3,-60-bh*0.6+100)],"#3a5a8a",2)
        x+=bw+R(40,160)
    for mx in (-3300,1400,4200):   # minarets
        o+=sshape([(mx-50,-60),(mx-50,-1900),(mx+50,-1900),(mx+50,-60)],"#f6f0e0",5)+sshape([(mx-70,-1900),(mx,-2300),(mx+70,-1900)],"#5a6a8a",4)
    o+=sshape([(-600,-60),(-600,-1500),(-150,-1500),(-150,-60)],"#f8f2e4",6)+sshape([(-650,-1500),(-100,-1500),(-100,-1620),(-650,-1620)],"#e8dcc4",5)  # White Tower
    o+=sshape([(-500,-1620),(-250,-1620),(-250,-1850),(-500,-1850)],"#f8f2e4",5)
    for k in range(4): o+=sshape([(-520+k*0,-1300+k*260),(-460,-1300+k*260),(-460,-1220+k*260),(-520,-1220+k*260)],"#3a3a4a",2)
    out.append(L("sal_town",o,(-7100,-2400,14200,3100),z,dy=-450))
    z=2200; o=""
    for k,(sx,s) in enumerate(((-2400,1.0),(900,1.3),(3000,0.9))):   # troopships in the bay
        o+=sshape([(sx-500*s,0),(sx+500*s,0),(sx+420*s,140*s),(sx-440*s,140*s)],"#4a4e58",5)+sshape([(sx-200*s,0),(sx+160*s,0),(sx+160*s,-150*s),(sx-200*s,-150*s)],"#f2ead2",4)
        o+=sshape([(sx-40*s,-150*s),(sx+40*s,-150*s),(sx+40*s,-380*s),(sx-40*s,-380*s)],"#2a2a2a",4)+f'<circle cx="{sx+20*s:.0f}" cy="{-460*s:.0f}" r="{70*s:.0f}" fill="#d8d4cc" opacity="0.6"/>'
    out.append(L("sal_ships",o,(-3200,-700,7000,900),z,dy=-150))
    z=1250; o=shape([(-3500,-10),(3500,-10),(3500,1400),(-3500,1400)],"#c8a86a",6,INK,0.3,2)
    seed("salg")
    for i in range(50): x=R(-3400,3400); y=R(20,1300); o+=stroke([(x,y),(x+R(-30,30),y-R(30,80))],4,"#6a7a3a",opacity=0.8)
    for x in (-2600,2400): o+=olive(x,0,1.6)
    out.append(L("sal_quay",o,(-3600,-900,7200,2400),z))
    return out
def front(pal=MED,key="fr",tents=True,trench=True):
    out=[sky(key+"_sky",pal,9000,sun=(-1400,-2500,420,"#ffe6a0") if pal!=DAWN else (1500,-1500,520,"#ffd8a0"),clouds=True,horizon=-300), mountains(key+"_mtn",pal,"#7a6a9a" if pal==MED else "#5a4a7a")]
    z=3200; o=shape([(-7000,-100),(-3500,-500),(-500,-250),(2500,-650),(7000,-200),(7000,1200),(-7000,1200)],"#a89a5a",6,INK,0.4,2)
    seed(key+"h")
    for i in range(14): o+=olive(R(-6000,6000),R(-300,100),R(0.7,1.1))
    if trench:
        pts=[(-6500,250)]+[(-6500+k*650,250+(-90 if k%2 else 60)) for k in range(1,21)]
        o+=stroke(pts,70,"#5a4028")+stroke(pts,40,"#3a2818")
        for k in range(0,20,3): o+=sshape([(-6200+k*650,170),(-5900+k*650,170),(-5920+k*650,240),(-6180+k*650,240)],"#c8b078",3)
    if tents:
        for tx in (-4200,-2600,3200,4800):
            o+=sshape([(tx-380,120),(tx,-380),(tx+380,120)],"#e8e0c8",5)+stroke([(tx,-380),(tx,120)],6,INK)
    out.append(L(key+"_hills",o,(-7100,-1500,14200,2800),z,dy=-350))
    z=1250; o=shape([(-3500,-10),(3500,-10),(3500,1400),(-3500,1400)],"#b89a5a",6,INK,0.3,2)
    seed(key+"g")
    for i in range(60): x=R(-3400,3400); y=R(20,1300); o+=stroke([(x,y),(x+R(-30,30),y-R(30,80))],4,"#5a6a2a",opacity=0.8)
    for i in range(10): x=R(-3000,3000); y=R(200,1200); o+=shape(ellipse_pts(x,y,R(50,120),R(20,40),10),"#8a7a4a",3,INK,0.3,1)
    out.append(L(key+"_ground",o,(-3600,-40,7200,1460),z))
    return out
def cabbages(z=850,key="cab",x0=-2600,n=12,rows=2,dy=0):
    o=""
    for r in range(rows):
        for k in range(n):
            x=x0+k*440+(220 if r%2 else 0); y=-r*170
            o+=shape(ellipse_pts(x,y-80,150,110,14),"#5aa83a",5,INK,0.4,1)+shape(ellipse_pts(x+10,y-100,90,70,12),"#a8e07a",4,INK,0.3,1)
            o+=stroke([(x-60,y-130),(x+40,y-60)],5,"#3a7a2a")
    return L(key,o,(x0-300,-rows*170-300,n*440+600,400),z,dy=dy)
def stakes(z=1700,key="stk"):
    o=""
    for k in range(10):
        x=-2700+k*600; o+=stroke([(x,0),(x,-900)],20,"#6a4a2a")+stroke([(x-200,-700),(x+400,-700)],5,"#6a4a2a",opacity=0.7)
        for j in range(3): o+=circle(x+60*(j-1),-500-j*120,48,"#d83a2a",3)+shape(ellipse_pts(x-40+70*j,-620-j*100,70,30,8),"#4a8a3a",3,INK,0.2,1)
    return L(key,o,(-3100,-1000,6400,1100),z)
def sign(z,x,y,txt,key=None,col="#f6c43a"):
    w=90*len(txt)+200
    o=stroke([(0,0),(0,600)],24,"#5a3a1e")+sshape([(-w/2,-260),(w/2,-260),(w/2,0),(-w/2,0)],"#3a1e14",8)+text(0,-70,txt,170,col,font="Luckiest Guy")
    return L(key or "sign_"+txt.replace(" ",""),o,(-w/2-50,-300,w+100,940),z,dx=x,dy=y)
def hospital(z=1900,x=0):
    o=sshape([(-1500,0),(-1500,-900),(0,-1500),(1500,-900),(1500,0)],"#f2ece0",7)+sshape([(-300,0),(-300,-700),(300,-700),(300,0)],"#4a3a2a",5)
    o+=sshape([(-140,-1200),(140,-1200),(140,-1110),(-140,-1110)],"#d82a2a",2)+sshape([(-45,-1300),(45,-1300),(45,-1010),(-45,-1010)],"#d82a2a",2)
    return L("hosp",o,(-1600,-1600,3200,1650),z,dx=x)
def mosquito(flap=0,s=1.0):
    o=""
    for side in (-1,1):   # legs
        for k,(a,b) in enumerate(((-150,220),(0,260),(150,230))):
            o+=stroke([(a*0.3*s,40*s),(a*s+side*20*s,120*s),(a*1.4*s+side*30*s,b*s)],7*s+2,INK)
    wy=-120 if flap else -40
    o+=f'<ellipse cx="{-60*s}" cy="{(wy-60)*s}" rx="{170*s}" ry="{60*s}" transform="rotate({-30 if flap else -10} {-60*s} {wy*s})" fill="#dff0ff" fill-opacity="0.75" stroke="{INK}" stroke-width="5"/>'
    o+=shape([( -40*s,0),(-200*s,-30*s),(-420*s,30*s),(-430*s,80*s),(-200*s,70*s),(-30*s,50*s)],"#5a4a3a",5,INK,0.4,1)   # abdomen
    for k in range(4): o+=stroke([(-(110+k*80)*s,-20*s),(-(130+k*80)*s,70*s)],10*s,"#e8d8b0",opacity=0.9)
    o+=shape(ellipse_pts(30*s,10*s,90*s,70*s,14),"#6a5a48",5,INK,0.4,1)   # thorax
    o+=shape(ellipse_pts(150*s,-10*s,60*s,55*s,14),"#6a5a48",5,INK,0.4,1)  # head
    o+=circle(175*s,-30*s,26*s,"#fbf6ea",3)+circle(185*s,-30*s,13*s,"#1a0d08",1)+stroke([(150*s,-75*s),(200*s,-60*s)],5,INK)   # angry eye + brow
    o+=stroke([(200*s,10*s),(420*s,60*s)],7*s,INK)   # proboscis
    o+=f'<ellipse cx="{-20*s}" cy="{(wy-50)*s}" rx="{160*s}" ry="{55*s}" transform="rotate({-50 if flap else -20} {-20*s} {wy*s})" fill="#eef8ff" fill-opacity="0.8" stroke="{INK}" stroke-width="5"/>'
    return o
def mosq_layer(z,x,y,flap,s=1.0):
    return dict(L(f"mosq{int(flap)}_{s}",mosquito(flap,s),(-480*s,-330*s,960*s,620*s),z,dx=x,dy=y),fg=True)
def germ_flag(z=1880,x=-2300,y=-3300):
    o=stroke([(0,0),(0,2300)],20,INK)
    for k,c in enumerate(("#1a1a1a","#fbf6ea","#c0242a")): o+=sshape([(0,k*300),(1000,k*300),(1000,k*300+300),(0,k*300+300)],c,4)
    return L("gflag",o,(-60,-40,1120,2400),z,dx=x,dy=y)
def bmap():
    w,h=3000,3400; o=sshape([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],"#e8d6a8",10)
    o+=shape([(-w/2,-h/2),(w/2,-h/2),(w/2,-200),(-w/2,-100)],"#d8c08a",4,INK,0.3,1)        # Bulgaria/Serbia to the north
    o+=shape([(-w/2,-100),(w/2,-200),(w/2,300),(900,600),(400,1100),(-200,900),(-w/2,1000)],"#c8d8a8",4,INK,0.3,1)  # Macedonia/Greece
    o+=shape([(-200,900),(400,1100),(900,600),(w/2,300),(w/2,h/2),(-w/2,h/2),(-w/2,1000)],"#7ab0c8",4,INK,0.3,1)  # Aegean
    o+=stroke([(-1400,-150),(-700,-60),(0,-220),(700,-110),(1400,-200)],26,"#3a3a3a",opacity=0.85)   # the front line
    o+=circle(200,1000,70,"#c0242a",5)+text(200,860,"SALONIKA",110,INK,font="Luckiest Guy")
    o+=text(0,-1200,"BULGARIA",190,"#3a3a3a",font="Luckiest Guy")+text(-500,600,"GREECE",120,"#3a5a2a",font="Luckiest Guy")
    o+=text(0,-h/2+200,"SEPTEMBER 1918",140,"#8a1e1e",font="Luckiest Guy")
    return [L("bmap",o,(-w/2-50,-h/2-50,w+100,h+100),3000)]
def mound(z=1000,x=0,key="mound"):
    o=shape([(-700,0),(-500,-220),(0,-300),(500,-220),(700,0)],"#6a4a2a",6,INK,0.4,1)
    for k in range(8): o+=circle(-500+k*140,-120-(k%3)*40,18,"#4a3018",1)
    o+=stroke([(260,-280),(330,-900)],22,INK)+stroke([(260,-280),(330,-900)],12,"#8a5a2a")+shape([(220,-200),(300,-200),(320,-360),(200,-360)],"#9aa0a8",4,INK,0.3,1)
    o+=sshape([(-460,-320),(-140,-320),(-140,-640),(-460,-640)],"#8a6a3a",5)+stroke([(-300,-320),(-300,-100)],18,"#6a4a2a")
    o+=text(-300,-540,"KAISER'S",44,INK,font="Luckiest Guy")+text(-300,-440,"WAR",70,"#8a1e1e",font="Luckiest Guy")+text(-300,-370,"1914-18",34,INK,font="Luckiest Guy")
    return L(key,o,(-760,-960,1520,1000),z,dx=x)
