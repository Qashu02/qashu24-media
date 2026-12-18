import sys, math
E='/home/claude/qashu24-media/animationsfile/pipeline3d/examples/'
sys.path[:0]=['/home/claude/work','/home/claude/work/celkit',E+'mimi_toutou_2026-12-15_parallax',E+'mons_2026-12-11_parallax']
from cast import *
from cast_mt import WIFE
def tophat(col="#1a1a1e", band="#5a2a2a"):
    def f(w,h,e):
        o=shape(P([(-150,-112),(-100,-120),(-96,-300),(96,-300),(100,-120),(150,-112),(110,-98),(-110,-98)],w,h),col,4,INK,0.4,2)
        return o+shape(P([(-98,-150),(98,-150),(98,-122),(-98,-122)],w,h),band,3,INK,0.2,1)
    return f
def horn(x,y,a):   # brass horn/trumpet held to the lips, bell forward
    return (stroke([(x-30,y-10),(x+170,y-30)],22,INK)+stroke([(x-30,y-10),(x+170,y-30)],12,"#e8b83a")+
            shape([(x+150,y-30),(x+290,y-110),(x+300,y+50),(x+150,y-10)],"#e8b83a",4,INK,0.3,1)+
            shape(ellipse_pts(x+296,y-30,22,82,12),"#b88a20",3,INK,0.3,1)+circle(x+60,y-24,16,"#c89a2a",3))
def radar(x,y,a):  # speed gun
    return (shape([(x-40,y-70),(x+150,y-80),(x+160,y-10),(x-30,y),(x-10,y+120),(x-60,y+120),(x-70,y)],"#2a2a32",4,INK,0.3,1)+
            circle(x+160,y-45,40,"#9aa2aa",3)+shape([(x+10,y-60),(x+80,y-62),(x+80,y-30),(x+10,y-28)],"#7ad07a",2,INK,0.2,1))
def notebook(x,y,a):
    return shape([(x-50,y-80),(x+70,y-90),(x+80,y+40),(x-40,y+50)],"#f2ead2",3,INK,0.2,1)+"".join(stroke([(x-30,y-50+k*24),(x+60,y-58+k*24)],3,"#6a6458") for k in range(4))
def sideb(col): return sideburn_hair(col)
BUYS = dict(name="buysballot", skin=("#f2b494","#c8866a"), hw=0.98, hh=1.2, nose="long", moustache=None, chin=True, hair_col="#4a2e1a", brow="#3a2414",
            coat=("#22222a","#15151c"), trousers="#3a3a44", sw=1.08, belly=10, shoes="#1a1010", blush="#e8806a", cuff="#f2ece0",
            hair_front=lambda w,h,e: sideb("#4a2e1a")(w,h,e)+tophat()(w,h,e), props={"hold":notebook,"point":notebook})
def band_cap(w,h,e): return cap_fn("#2a3a7a","#c8302a",tall=1.05)(w,h,e)
TRUMP1 = dict(name="trump1", skin=("#f0a888","#c47a5e"), hw=1.04, hh=1.08, nose="bulb", moustache="walrus", hair_col="#6a4a2a", brow="#4a3018",
              coat=("#2a3a7a","#1c2858"), trousers="#e8e0d0", sw=1.1, belly=24, shoes="#2a1a10", cuff="#e8b83a", hair_front=band_cap, props={"chest":horn,"hold":horn})
TRUMP2 = dict(TRUMP1, name="trump2", nose="long", moustache="curl", hh=1.18, hw=0.96, belly=0, skin=("#eea888","#c07a5e"))
TRUMP3 = dict(TRUMP1, name="trump3", nose="hook", moustache=None, stubble="#5a3a20", hw=1.08, hh=1.02, belly=40)
LIST1 = dict(name="listener1", skin=("#f2ac88","#c47c5e"), hw=1.05, hh=1.12, nose="hook", moustache="curl", hair_col="#3a2a1a", brow="#3a2a1a",
             coat=("#5a3a2a","#3e281c"), trousers="#3a3028", sw=1.1, belly=30, hair_front=tophat("#3a2a20","#1a1a1a"), shoes="#1a1010")
LIST2 = dict(LIST1, name="listener2", nose="bulb", moustache="walrus", hair_col="#c8c4bc", brow="#c8c4bc", coat=("#2a4a3a","#1c3428"), hh=1.04, hw=1.1)
LADY = dict(WIFE, name="ladyl", coat=("#3a6a9a","#2a4e72"), dress=("#3a6a9a","#2a4e72"))
COP = dict(POLICE, name="cop", coat=("#1c2a4a","#121c34"), trousers="#1c2a4a", collar_fn=None, hair_front=lambda w,h,e: cap_fn("#1c2a4a","#e8e0d0")(w,h,e), props={"point":radar,"hold":radar,"chest":radar})
