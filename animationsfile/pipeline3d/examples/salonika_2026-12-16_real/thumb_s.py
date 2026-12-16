import sys; sys.path.insert(0,'/home/claude/today')
from shots_s import *
lay=FRONT+[stakes(1900), ch(GARD,st("worry","closed","fist","down",3,gaze=(1,-0.6)),-150,0,1150), dict(L("mosqflip",'<g transform="scale(-1,1)">'+mosquito(1,0.6)+"</g>",(-300,-200,600,400),900,dx=330,dy=-1180),fg=True)]
cam=C(0,-880,330)
back=[l for l in lay if not ("char" in l or l.get("fg"))]; front=[l for l in lay if ("char" in l or l.get("fg"))]
base=RL.group(back,cam,"#2a2a3a"); fr=outline(render(front,cam,bg=(0,0,0,0))); base=base*(1-0.38*RL.shadow(fr))
img=Image.fromarray((np.clip(base,0,1)*255).astype(np.uint8)).convert("RGBA"); img.alpha_composite(fr)
im=RL.grade(np.asarray(img.convert("RGB")).astype(np.float32)/255,7)
d=ImageDraw.Draw(im); F=ImageFont.truetype('/root/.fonts/Luckiest.ttf',190)
for i,(txt,col) in enumerate((("GARDENERS","#fbf1d0"),("WON WW1?","#f6c43a"))):
    y=230+i*215; w=d.textlength(txt,font=F); x=(1440-w)/2
    d.text((x+8,y+12),txt,font=F,fill='#1a0d08',stroke_width=18,stroke_fill='#1a0d08')
    d.text((x,y),txt,font=F,fill=col,stroke_width=16,stroke_fill='#1a0d08')
im.resize((1080,1920),Image.LANCZOS).save('/home/claude/today/gardeners_of_salonika_thumb.jpg',quality=90)
