import sys; sys.path.insert(0,'/home/claude/taxi'); sys.path.insert(1,'/home/claude/work')
import shots_x as S, engine, numpy as np
from PIL import Image
f=400
G=S.ch(S.GALLIENI, S.st("anger","closed","point","down",f,gaze=(-1,0),flip=True), 330, 0, 1150)
P=S.ch(S.POILU, S.st("shock","closed","down","down",f,gaze=(1,0)), -400, 0, 1300)
cam=S.C(0,-760,150,1.0)
im=engine.render([G,P],cam,bg=(0,0,0,0)); im.save('/home/claude/look/fg_office.png')
a=np.asarray(im)[...,3]; ys,xs=np.where(a>0); print(engine.F, ys.min(), ys.max(), xs.min(), xs.max())
for z in (1150,1300): print('feet y at z',z, (0-cam['y'])*engine.F/(z-cam['z'])+1280)
bb=Image.new('RGB',im.size,(0,160,0)); bb.paste(im,(0,0),im); bb.resize((360,640)).save('/home/claude/look/chk3.jpg')
