import sys; sys.path.insert(0,'/home/claude/beast3'); sys.path.insert(1,'/home/claude/look')
from shots3 import *
from grade_mod import grade
lay=[ch(DRAGOON, st("shock","closed","hold","down",3,gaze=(-1,-0.6),flip=True), 650,0,1300,1.0),
     ch(DRAG2, st("shock","closed","down","down",9,gaze=(-1,-0.6),flip=True), 1100,0,1500,1.0),
     B(-450,1600,0,"lunge",1.0,1.8,sp=0.0)]
im=comp(bg('mistforest',None,0,cy=0.6),lay,cam(150,2380,1400,-450))
im=grade(im,0,H,seed=3)
d=ImageDraw.Draw(im); F=ImageFont.truetype('/root/.fonts/Luckiest.ttf',190)
for i,(txt,col) in enumerate((("IT BEAT","#fbf1d0"),("AN ARMY","#f6c43a"))):
    y=250+i*215; w=d.textlength(txt,font=F); x=(1440-w)/2
    d.text((x+8,y+12),txt,font=F,fill='#1a0d08',stroke_width=18,stroke_fill='#1a0d08')
    d.text((x,y),txt,font=F,fill=col,stroke_width=16,stroke_fill='#1a0d08')
im.resize((1080,1920),Image.LANCZOS).save('/home/claude/beast3/beast_of_gevaudan_v3_thumb.jpg',quality=90)
