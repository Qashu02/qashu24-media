import sys; sys.path.insert(0,'/home/claude/look'); sys.path.insert(1,'/home/claude/taxi'); sys.path.insert(2,'/home/claude/work')
from cast_giants import *
import shots_x as S, engine, numpy as np
from PIL import Image
f=10
K=S.ch(KING,  S.st("smug","closed","point","down",f,gaze=(1,-0.8)), -330, 0, 1200, 0.92)
G=S.ch(GIANT, S.st("worry","closed","down","down",f,gaze=(-1,0.5),flip=True), 330, 0, 1200, 1.42)
cam=S.C(0,-1150,100,1.0)
im=engine.render([G,K],cam,bg=(0,0,0,0)); im.save('/home/claude/look/fg_giants.png')
a=np.asarray(im)[...,3]; ys,xs=np.where(a>0); print(ys.min(),ys.max(),xs.min(),xs.max())
bb=Image.new('RGB',im.size,(0,160,0)); bb.paste(im,(0,0),im); bb.resize((540,960)).save('/home/claude/look/chk7.jpg')
