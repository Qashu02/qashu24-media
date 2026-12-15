import sys; sys.path.insert(0,'/home/claude/today2')
from shots2 import *
lay=LAKE+[boat('MIMI',-900,1150), ch(SPICER,st("smug","smirk","point","down",3,gaze=(-1,0),flip=True),300,DECK,1150)]
cam=C(100,-700+DECK,380)
back=[l for l in lay if not ("char" in l or l.get("fg"))]; front=[l for l in lay if ("char" in l or l.get("fg"))]
img=render(back,cam,bg="#2a2a3a"); img.alpha_composite(outline(render(front,cam,bg=(0,0,0,0)))); im=img.convert('RGB')
d=ImageDraw.Draw(im); F=ImageFont.truetype('/root/.fonts/Luckiest.ttf',200)
for i,(txt,col) in enumerate((("MEOW","#fbf1d0"),("VS GERMANY","#f6c43a"))):
    y=250+i*225; w=d.textlength(txt,font=F); x=(1440-w)/2
    d.text((x+8,y+12),txt,font=F,fill='#1a0d08',stroke_width=18,stroke_fill='#1a0d08')
    d.text((x,y),txt,font=F,fill=col,stroke_width=16,stroke_fill='#1a0d08')
im.resize((1080,1920),Image.LANCZOS).save('/home/claude/today2/navy_boats_meow_woof_thumb.jpg',quality=90)
