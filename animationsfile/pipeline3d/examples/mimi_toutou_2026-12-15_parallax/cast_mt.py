import sys, math
sys.path.insert(0,'/home/claude/work')
from cast import *          # toon helpers + naval cast (cap_fn, SAILOR, BRIT, LUCKNER...)
KHAKI=("#c8b07a","#a08a58")
def kilt(sw, belly):   # Spicer-Simson's khaki drill skirt over bare knees
    o = shape([(-80,-470),(80,-470),(92,-330),(100,-250),(0,-238),(-100,-250),(-92,-330)], KHAKI[0], 4, INK, 0.2, 2)
    for x in (-50,-15,20,55): o += stroke([(x,-460),(x*1.15,-252)], 3, "#8a7448", opacity=0.8)
    o += stroke([(-82,-470),(82,-470)], 16, "#5a3a20") + shape([(-14,-482),(14,-482),(14,-458),(-14,-458)], GOLD, 2, INK, 0.3, 1)
    return o
def spicer_collar(sw):
    o = shape([(-62,-712),(0,-650),(62,-712),(40,-728),(0,-700),(-40,-728)], "#f2ead6", 3, INK, 0.3, 1)
    for y in (-640,-570,-500):
        for x in (-30,30): o += circle(x*sw, y, 9, GOLD, 2.2)
    return o
def spicer_head(w,h,e):
    o = shape(P([(-40,110),(-10,190),(20,215),(44,180),(56,120),(20,140),(-10,130)], w, h), "#4a2e1a", 3, INK, 0.6, 2)   # pointed beard
    return o + sideburn_hair("#4a2e1a")(w,h,e) + cap_fn("#f4f0e6", "#1a1f33")(w,h,e)
SPICER = dict(name="spicer", skin=("#f2ac88","#c47a5e"), hw=1.0, hh=1.18, nose="hook", moustache="curl", hair_col="#4a2e1a",
              brow="#3a2414", coat=("#1d2440","#121730"), trousers="#f2ac88", shoes="#2a1a10", sw=1.12, belly=12, cuff=GOLD,
              collar_fn=spicer_collar, torso_extra=kilt, hair_front=spicer_head, blush="#e8806a")
def adm_collar(sw):
    o = shape([(-60,-712),(0,-640),(60,-712)], "#f2ead6", 3, INK, 0.3, 1) + stroke([(0,-690),(0,-640)], 10, INK)
    for y in (-620,-560,-500):
        for x in (-26,26): o += circle(x*sw, y, 9, GOLD, 2)
    o += stroke([(-70,-520),(70,-520)], 8, GOLD) + stroke([(-70,-505),(70,-505)], 5, GOLD)
    return o
def adm_head(w,h,e): return sideburn_hair("#e8e4dc")(w,h,e) + cap_fn("#141a30", GOLD, tall=1.15)(w,h,e)
ADMIRAL = dict(name="admiral", skin=("#f0b498","#c8846a"), hw=1.08, hh=1.1, nose="bulb", moustache="walrus", hair_col="#e8e4dc",
               brow="#e8e4dc", bushy=True, coat=("#141a30","#0c1020"), trousers="#141a30", sw=1.2, belly=40, cuff=GOLD,
               glove="#fbf6ea", collar_fn=adm_collar, hair_front=adm_head, blush="#e07a6a")
GERMAN_OFF = dict(LUCKNER, name="kingani_off", moustache="curl", hw=1.0, hh=1.2, nose="long", belly=0, sw=1.08, chin=False,
                  hair_front=lambda w,h,e: sideburn_hair("#7a5a32")(w,h,e)+cap_fn("#f4f0e6","#1a1f33")(w,h,e))
GSAIL = dict(SAILOR, name="gsailor")
GSAIL2 = dict(SAILOR, name="gsailor2", nose="bulb", hw=1.08, hh=1.02, stubble=None, moustache="walrus")
BSAIL = dict(SAILOR, name="bsailor", coat=("#e8e0cc","#c8bea8"), trousers="#c8b07a", torso_extra=None, moustache="pencil", nose="hook")
BSAIL2 = dict(SAILOR, name="bsailor2", coat=("#e8e0cc","#c8bea8"), trousers="#c8b07a", torso_extra=None, skin=("#8a5a3a","#5e3a24"), hair_col="#1c120c", brow="#1c120c", stubble=None)
WIFE = dict(SCHMIDT_LADY, name="wife", stubble=None, hair_front=lambda w,h,e: shape(P([(-104,-110),(-70,-180),(0,-196),(70,-176),(98,-120),(60,-138),(20,-120),(-20,-140),(-60,-110),(-90,-60)],w,h),"#7a4a2a",3.4,INK,0.5,2),
            hair_back=lambda w,h: shape(P([(-120,-60),(-116,-150),(-60,-196),(40,-198),(100,-160),(116,-80),(110,40),(-110,40)],w,h),"#6a3e22",3.6,INK,0.6,2),
            coat=("#7a3a5a","#5a2a42"), dress=("#7a3a5a","#5a2a42"), nose="long")
# ---- the little motorboat (Mimi / Toutou): world coords, bow to +x, waterline y=0
def boat_svg(name="MIMI", hull="#3a4a5e", flag="#d83a2a", deck="#c9a46a", mir=False):
    o = shape([(-1100,-260),(1150,-260),(1350,-330),(1200,40),(-1050,40),(-1150,-120)], hull, 6, INK, 0.3, 2)
    o += fill([(-1100,-200),(1250,-200),(1200,40),(-1050,40)], "#000", 0.3, opacity=0.18)
    o += stroke([(-1120,-250),(1300,-250)], 18, "#e8e0cc")
    o += shape([(-500,-520),(300,-520),(360,-260),(-560,-260)], deck, 5, INK, 0.3, 1)   # cabin
    for x in (-380,-160,60): o += shape([(x,-470),(x+150,-470),(x+150,-360),(x,-360)], "#9fc4e0", 3, INK, 0.2, 1)
    o += shape([(420,-560),(470,-560),(470,-260),(420,-260)], "#5a5a5a", 4, INK, 0.2, 1)   # gun post
    o += shape([(380,-620),(760,-600),(760,-560),(380,-560)], "#4a4a4a", 4, INK, 0.2, 1)    # 3-pounder barrel
    o += stroke([(-900,-260),(-900,-760)], 14, "#6a4a2a") + shape([(-900,-760),(-700,-720),(-900,-680)], flag, 3, INK, 0.2, 1)  # flag
    if mir: o = '<g transform="scale(-1,1)">'+o+'</g>'
    o += f'<text x="{350 if mir else -950}" y="-60" font-family="Luckiest Guy" font-size="150" fill="#fbf1d0" stroke="{INK}" stroke-width="6">{name}</text>'
    return o
def cradle_svg():
    o = shape([(-1250,40),(1250,40),(1250,140),(-1250,140)], "#7a5a3a", 5, INK, 0.3, 1)
    for x in (-900,-300,300,900): o += circle(x, 230, 110, "#3a3a3a", 5) + circle(x, 230, 40, "#8a8a8a", 3)
    return o
