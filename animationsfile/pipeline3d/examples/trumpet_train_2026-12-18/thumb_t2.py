import sys; sys.path.insert(0,'/home/claude/train')
from shots_t2 import *
X0=4300; f=3
lay=JUN+[TRK(1700),trn(X0,1700,0.4),puff(X0,1700,f),puff(X0,1700,f,1)]+onboard(X0,1700,f)+[ch(BUYS,st("smug","smirk","down","down",f,gaze=(-1,0),flip=True),X0-960*TS,-520*TS,1680)]
cam=C(X0-4350,-1500,450)
back=[l for l in lay if not ("char" in l or l.get("fg"))]; front=[l for l in lay if ("char" in l or l.get("fg"))]
base=RL.group(back,cam,"#2a2a3a"); fr=outline(render(front,cam,bg=(0,0,0,0))); base=base*(1-0.38*RL.shadow(fr))
img=Image.fromarray((np.clip(base,0,1)*255).astype(np.uint8)).convert("RGBA"); img.alpha_composite(fr)
im=RL.grade(np.asarray(img.convert("RGB")).astype(np.float32)/255,7)
d=ImageDraw.Draw(im); F=ImageFont.truetype('/root/.fonts/Luckiest.ttf',210)
for i,(txt,col) in enumerate((("TRUMPET","#fbf1d0"),("TRAIN?!","#f6c43a"))):
    y=230+i*235; w=d.textlength(txt,font=F); x=(1440-w)/2
    d.text((x+8,y+12),txt,font=F,fill='#1a0d08',stroke_width=18,stroke_fill='#1a0d08')
    d.text((x,y),txt,font=F,fill=col,stroke_width=16,stroke_fill='#1a0d08')
im.resize((1080,1920),Image.LANCZOS).save('/home/claude/train/trumpet_train_doppler_thumb.jpg',quality=90)
