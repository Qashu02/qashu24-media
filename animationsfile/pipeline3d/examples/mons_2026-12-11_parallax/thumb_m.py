import sys; sys.path.insert(0,'/home/claude/mons'); sys.path.insert(1,'/home/claude/work')
from shots_m import *
from PIL import ImageDraw, ImageFont
lay=NFIELD+[ch(ANGEL, dict(expr='happy',mouth='closed',armF='raise',armB='raise'), 0, -950, 2300, 1.15, ghost=True),
     ch(TOMMY, dict(expr='shock',mouth='closed',armF='down',armB='down',gaze=(0.4,-1)), -420, 0, 1000),
     ch(MACHEN, dict(expr='smug',mouth='smirk',armF='chin',armB='down',gaze=(-1,0),flip=True), 480, 0, 1050)]
im=render(lay, C(0,-1150,150,1.0)).convert('RGB')
d=ImageDraw.Draw(im)
def txt(s,y,size,col):
    f=ImageFont.truetype('/root/.fonts/Luckiest.ttf',size); w=d.textlength(s,font=f)
    d.text(((1440-w)/2+8,y+12),s,font=f,fill='#1a0d08',stroke_width=22,stroke_fill='#1a0d08')
    d.text(((1440-w)/2,y),s,font=f,fill=col,stroke_width=18,stroke_fill='#1a0d08')
txt("FAKE",170,210,'#fbf1d0'); txt("ANGELS?",400,190,'#f6c43a')
im.resize((1080,1920),Image.LANCZOS).save('/home/claude/mons/thumb.jpg',quality=90); print('ok')
