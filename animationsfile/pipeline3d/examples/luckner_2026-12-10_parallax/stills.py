import sys, time; sys.path.insert(0,'/home/claude/work')
from shots import *
from PIL import Image, ImageDraw
fr=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else [ (a+b)//2 for a,b,_ in SHOTS]
ims=[]
for f in fr:
    t0=time.time(); im=frame(f); print(f, round(time.time()-t0,2), flush=True)
    im.save(f'qa/f{f:04d}.jpg', quality=85)
    sm=im.resize((288,512)); d=ImageDraw.Draw(sm); d.line([(0,512*0.75),(288,512*0.75)],fill='red'); d.text((4,4),str(f),fill='yellow'); ims.append(sm)
cols=7; rows=(len(ims)+cols-1)//cols
sh=Image.new('RGB',(cols*288,rows*512),'black')
for i,m in enumerate(ims): sh.paste(m,((i%cols)*288,(i//cols)*512))
sh.save(sys.argv[2] if len(sys.argv)>2 else 'qa/sheet.jpg', quality=85)
