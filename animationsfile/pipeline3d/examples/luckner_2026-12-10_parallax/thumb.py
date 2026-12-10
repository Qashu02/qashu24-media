import sys; sys.path.insert(0,'/home/claude/work')
from shots import *
from PIL import ImageDraw, ImageFont
lay=[sunburst('tburst',2600,'#f6c84a','#e8862e'),
     char_layer(LUCKNER, dict(expr='smug',mouth='smirk',armF='chin',armB='down',gaze=(-1,0),flip=True), 380, 0, 1250),
     char_layer(SCHMIDT, dict(expr='smug',mouth='smirk',armF='chin',armB='down',tilt=8,gaze=(1,0.1)), -330, 0, 1000)]
im=render(lay, C(0,-1020,330,1.0)).convert('RGB')
d=ImageDraw.Draw(im)
def txt(s,y,size,col):
    f=ImageFont.truetype('/root/.fonts/Luckiest.ttf',size); w=d.textlength(s,font=f)
    d.text(((1440-w)/2+8,y+12),s,font=f,fill='#1a0d08',stroke_width=22,stroke_fill='#1a0d08')
    d.text(((1440-w)/2,y),s,font=f,fill=col,stroke_width=18,stroke_fill='#1a0d08')
txt("HIS 'WIFE'",230,210,'#fbf1d0'); txt("WAS A SAILOR",470,170,'#f6c43a')
im.resize((1080,1920),Image.LANCZOS).save('thumb.jpg',quality=90)
print('ok')
