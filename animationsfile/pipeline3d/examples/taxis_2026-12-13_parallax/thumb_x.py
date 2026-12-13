import sys; sys.path.insert(0,'/home/claude/taxi'); sys.path.insert(1,'/home/claude/work')
from shots_x import *
from PIL import ImageFont
lay = PN + cab_people(0, 1250, 5, who=(POILU2, POILU, POILU3, POILU2), pexpr="shock", dexpr="smug", dm="smirk", doff=40)
m = meter_big("70 012", 900, "th"); m["dx"] = 980; m["dy"] = 900; m["s"] = 0.3; lay.append(m)
im = render(lay, C(-120, -1000, 330, 1.0)).convert("RGB"); d = ImageDraw.Draw(im)
def txt(s, y, size, col):
    f = ImageFont.truetype('/root/.fonts/Luckiest.ttf', size); w = d.textlength(s, font=f)
    d.text(((1440-w)/2+8, y+12), s, font=f, fill='#1a0d08', stroke_width=22, stroke_fill='#1a0d08')
    d.text(((1440-w)/2, y), s, font=f, fill=col, stroke_width=18, stroke_fill='#1a0d08')
txt("THE METER", 230, 200, '#fbf1d0'); txt("WAS RUNNING", 450, 175, '#f6c43a')
im.resize((1080, 1920), Image.LANCZOS).save('/home/claude/taxi/thumb.jpg', quality=90); print('ok')
