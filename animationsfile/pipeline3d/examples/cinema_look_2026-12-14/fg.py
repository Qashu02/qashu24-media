# render only the taxi + people (no set) on a transparent canvas, same camera as the convoy shot
import sys; sys.path.insert(0,'/home/claude/taxi'); sys.path.insert(1,'/home/claude/work')
import shots_x as S, engine
f=30; t=(f-0)/51
lay,cam,_=S.hook_convoy(f,t)
ids={id(l) for l in S.PN}
fg=[l for l in lay if id(l) not in ids]
im=engine.render(fg,cam,bg=(0,0,0,0)); im.save('/home/claude/look/fg_convoy.png'); print(im.size, cam)
