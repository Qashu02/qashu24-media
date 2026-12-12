import sys; sys.path.insert(0,'/home/claude/tanga'); sys.path.insert(1,'/home/claude/work')
from shots_t import *
lay=BUSHS+[ch(SIGNAL_S, dict(expr='shock',mouth='closed',armF='up2',armB='upB',gaze=(0.6,-0.5)), -250, 0, 1050),
            ch(LETTOW, dict(expr='smug',mouth='smirk',armF='chin',armB='down',gaze=(-1,0),flip=True), 520, 0, 1250, 0.95)]
im=render(lay, C(80,-1150,150,1.0))
swarm(im, 5, 40, W*0.45, H*0.42, 600, 420, 1.0, seed_=7)
bb=BEE.resize((400,400)); im.alpha_composite(bb,(560,1080))
im=im.convert('RGB'); d=ImageDraw.Draw(im)
def txt(s,y,size,col):
    f=ImageFont.truetype('/root/.fonts/Luckiest.ttf',size); w=d.textlength(s,font=f)
    d.text(((1440-w)/2+8,y+12),s,font=f,fill='#1a0d08',stroke_width=22,stroke_fill='#1a0d08')
    d.text(((1440-w)/2,y),s,font=f,fill=col,stroke_width=18,stroke_fill='#1a0d08')
from PIL import ImageFont
txt("BEES BEAT",215,200,'#fbf1d0'); txt("AN ARMY",430,210,'#f6c43a')
im.resize((1080,1920),Image.LANCZOS).save('/home/claude/tanga/thumb.jpg',quality=90); print('ok')
