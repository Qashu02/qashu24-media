import sys, math
E='/home/claude/qashu24-media/animationsfile/pipeline3d/examples/'
sys.path[:0]=['/home/claude/work','/home/claude/work/celkit',E+'mons_2026-12-11_parallax',E+'taxis_2026-12-13_parallax',E+'tanga_2026-12-12_parallax']
from toon import *
from cast import cap_fn, GOLD
from cast_m import TOMMY, TOMMY2, GERMAN, pickel, rifle, bowler, webbing, KHAKI
from cast_x import POILU, POILU2, telegram
from cast_t import AITKEN
def hoe(x,y,a):     # shovel held across the body
    ca,sa=math.cos(a),math.sin(a)
    def R(px,py): return (x+px*ca-py*sa, y+px*sa+py*ca)
    return stroke([R(-200,0),R(300,0)],22,INK)+stroke([R(-200,0),R(300,0)],13,"#8a5a2a")+shape([R(300,-55),R(430,-50),R(450,0),R(430,50),R(300,55)],"#9aa0a8",4,INK,0.3,1)
def cabbage(x,y,a):
    return shape(ellipse_pts(x+20,y-30,95,85,14),"#6ab84a",4,INK,0.4,1)+shape(ellipse_pts(x+30,y-40,55,50,12),"#a8e07a",3,INK,0.3,1)+stroke([(x-30,y-60),(x+60,y-10)],4,"#3a7a2a")
GARD=dict(TOMMY,name="gardener",props={"hold":hoe,"bent":hoe,"chest":cabbage,"raise":cabbage,"fist":cabbage})
GARD2=dict(TOMMY2,name="gardener2",props={"hold":hoe,"bent":hoe,"chest":cabbage})
OFFICER=dict(AITKEN,name="bofficer")
def clem_collar(sw):
    return shape([(-60,-712),(0,-640),(60,-712)],"#fbf6ea",3,INK,0.3,1)+shape([(-26,-690),(26,-690),(0,-620)],"#2a2a2a",2,INK,0.2,1)
def gloves(x,y,a): return circle(x,y,34,"#9a9a9a",3)
def paper(x,y,a):
    return shape([(x-20,y-170),(x+170,y-180),(x+180,y+20),(x-10,y+30)],"#f2ead2",3,INK,0.3,1)+text(x+80,y-120,"GARDENERS",26,"#8a1e1e",font="Luckiest Guy")+"".join(stroke([(x+10,y-90+k*22),(x+160,y-96+k*22)],3,"#6a6458") for k in range(5))
# Georges Clemenceau: round bald head, huge white walrus moustache, bushy white brows, black frock coat, grey gloves, bowler
CLEM=dict(name="clem",skin=("#f0b494","#c8866a"),hw=1.14,hh=1.02,round=True,chin=True,nose="bulb",moustache="walrus",hair_col="#e8e4dc",
          brow="#e8e4dc",bushy=True,coat=("#26262e","#16161c"),trousers="#2a2a32",sw=1.1,belly=30,collar_fn=clem_collar,hair_front=bowler,
          props={"point":gloves,"hold":paper,"chest":paper,"raise":gloves,"down":gloves},shoes="#1a1010",lid="#b8a8b8",blush="#e8806a")
def bcap(w,h,e): return cap_fn("#5a6650","#8a2a2a",tall=1.0)(w,h,e)
BULG=dict(GERMAN,name="bulg",hair_front=bcap,moustache="walrus",coat=("#6a7058","#50563f"),trousers="#50563f")
BULG2=dict(BULG,name="bulg2",moustache="curl",nose="bulb",hw=1.08,hh=1.04)
def lud_collar(sw):
    o=shape([(-70,-712),(0,-660),(70,-712)],"#c0242a",3,INK,0.3,1)
    for y in (-640,-580,-520): o+=circle(0,y,8,GOLD,2)
    return o+shape([(10,-620),(60,-640),(64,-590),(16,-575)],"#2a2a2a",2,INK,0.2,1)+circle(37,-608,10,"#fbf6ea",1.5)
def gold_pickel(w,h,e):
    o=shape(P([(-108,-110),(-110,-170),(-60,-214),(40,-216),(100,-180),(110,-110)],w,h),"#1a1a1e",4,INK,0.4,2)
    o+=shape(P([(-16,-214),(16,-214),(4,-310),(-4,-310)],w,h),GOLD,3,INK,0.3,1)+shape(P([(-30,-180),(30,-180),(0,-140)],w,h),GOLD,2,INK,0.2,1)
    return o+shape(P([(20,-112),(150,-96),(150,-84),(20,-94)],w,h),"#1a1a1e",3,INK,0.3,1)
LUD=dict(GERMAN,name="ludendorff",hw=1.16,hh=1.04,chin=True,nose="bulb",moustache="pencil",belly=40,sw=1.12,coat=("#6a7060","#4e5446"),
         trousers="#3a3e34",hair_front=gold_pickel,collar_fn=lud_collar,props={"hold":telegram,"chest":telegram,"point":telegram},blush="#e8705a")
KAISER=dict(GERMAN,name="kaiser",hw=0.98,hh=1.2,nose="long",moustache="curl",coat=("#4a5060","#363a48"),trousers="#2a2e38",hair_front=gold_pickel,collar_fn=lud_collar,props={})
