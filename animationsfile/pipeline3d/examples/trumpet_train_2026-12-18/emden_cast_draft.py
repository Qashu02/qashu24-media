import sys, math
E='/home/claude/qashu24-media/animationsfile/pipeline3d/examples/'
sys.path[:0]=['/home/claude/work','/home/claude/work/celkit',E+'mimi_toutou_2026-12-15_parallax']
from cast import *
from cast_mt import GERMAN_OFF, GSAIL, GSAIL2, WIFE, ADMIRAL, adm_collar
def bucket(x,y,a):
    return shape([(x-60,y-90),(x+60,y-90),(x+48,y+40),(x-48,y+40)],"#8a6a3a",4,INK,0.3,1)+shape([(x-62,y-96),(x+62,y-96),(x+62,y-80),(x-62,y-80)],"#5a5a62",3,INK,0.2,1)
def binos(x,y,a):
    return shape([(x-50,y-40),(x+50,y-40),(x+50,y+20),(x-50,y+20)],"#1a1a1e",3,INK,0.2,1)+circle(x-26,y+24,20,"#3a4a5a",2)+circle(x+26,y+24,20,"#3a4a5a",2)
def teacup(x,y,a):
    return shape([(x-46,y-40),(x+46,y-40),(x+36,y+20),(x-36,y+20)],"#fbf6ea",3,INK,0.2,1)+shape([(x-64,y+20),(x+64,y+20),(x+52,y+34),(x-52,y+34)],"#fbf6ea",3,INK,0.2,1)+stroke([(x+46,y-24),(x+70,y-10),(x+44,y+6)],6,INK)
def beard(w,h,e): return shape(P([(-70,90),(-40,180),(0,205),(40,180),(70,90),(30,120),(-30,120)],w,h),"#3a2a1a",3,INK,0.5,2)
MUELLER = dict(GERMAN_OFF, name="mueller", moustache="walrus", hair_col="#3a2a1a", brow="#3a2a1a", nose="long", hh=1.16,
               hair_front=lambda w,h,e: beard(w,h,e)+sideburn_hair("#3a2a1a")(w,h,e)+cap_fn("#f4f0e6","#1a1f33")(w,h,e), props={"chest":binos,"hold":binos})
MUECKE = dict(GERMAN_OFF, name="muecke", moustache="pencil", hair_col="#c8a060", brow="#a88040", nose="bulb", hw=1.04, hh=1.1, blush="#f0806a",
              hair_front=lambda w,h,e: sideburn_hair("#c8a060")(w,h,e)+cap_fn("#1a1f33","#1a1f33")(w,h,e))
def robe_extra(sw, belly):
    return stroke([(-80,-520),(80,-520)],18,"#e8c060")+"".join(stroke([(x,-700),(x*1.1,-250)],6,"#e8c8c8",opacity=0.6) for x in (-60,-20,20,60))
CHERK = dict(ADMIRAL, name="cherkasov", moustache="curl", hair_col="#2a1a10", brow="#2a1a10", bushy=False, hw=1.04, hh=1.14, belly=30,
             coat=("#b83a4a","#8e2a38"), trousers="#b83a4a", torso_extra=robe_extra, collar_fn=None, cuff="#e8c060",
             hair_front=lambda w,h,e: sideburn_hair("#2a1a10")(w,h,e), props={"chest":teacup,"hold":teacup})
WIFE2 = dict(WIFE, props={"chest":teacup,"hold":teacup})
GS1 = dict(GSAIL, props={"bent":bucket,"hold":bucket}); GS2 = dict(GSAIL2, props={"bent":bucket,"hold":bucket})
GS3 = dict(GSAIL, name="gsailor3", nose="hook", moustache="curl", hair_col="#a87a3a", hh=1.16, props={"bent":bucket,"hold":bucket})
RS1 = dict(SAILOR, name="rsailor", coat=("#f2efe6","#d2cec2"), trousers="#f2efe6", torso_extra=None, moustache="walrus", nose="bulb")
CROWD_M = dict(SAILOR, name="citizen1", coat=("#4a3a2a","#34281c"), trousers="#3a3028", torso_extra=None, moustache="curl")
CROWD_W = dict(WIFE, name="citizen2", coat=("#3a6a5a","#2a4e42"), dress=("#3a6a5a","#2a4e42"))
