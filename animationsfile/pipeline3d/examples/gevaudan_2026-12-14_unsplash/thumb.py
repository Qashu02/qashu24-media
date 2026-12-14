import sys; sys.path.insert(0,'/home/claude/beast'); sys.path.insert(1,'/home/claude/look')
from shots_b import *
from grade_mod import grade
lay=[ch(DRAGOON, st("shock","closed","hold","down",3,gaze=(-1,-0.6),flip=True), 700,0,1300,1.0),
     ch(DRAG2, st("shock","closed","down","down",9,gaze=(-1,-0.6),flip=True), 1150,0,1500,1.0),
     B(-500,1600,0,"lunge",0.9,1.8,sp=0.0)]
im=comp(view(MEAD(),1.0,0.5,0.62),lay,cam(150,2350,1400,-450))
im=grade(im,900,2400,seed=3)
d=ImageDraw.Draw(im); F=ImageFont.truetype('/root/.fonts/Luckiest.ttf',190)
for i,(txt,col) in enumerate((("IT BEAT","#fbf1d0"),("AN ARMY","#f6c43a"))):
    y=260+i*215; w=d.textlength(txt,font=F); x=(1440-w)/2
    d.text((x+8,y+12),txt,font=F,fill='#1a0d08',stroke_width=18,stroke_fill='#1a0d08')
    d.text((x,y),txt,font=F,fill=col,stroke_width=16,stroke_fill='#1a0d08')
im.resize((1080,1920),Image.LANCZOS).save('/home/claude/beast/beast_of_gevaudan_thumb.jpg',quality=90)
