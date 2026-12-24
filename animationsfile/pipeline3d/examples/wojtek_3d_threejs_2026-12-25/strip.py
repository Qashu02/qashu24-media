import sys,glob
from PIL import Image,ImageDraw,ImageFont
a,b,st,o=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
import os;F=[i for i in range(a,b,st) if os.path.exists(f'out/{i:04d}.jpg')];f=ImageFont.truetype('Luckiest.ttf',20)
c=9;S=Image.new('RGB',(c*240,((len(F)+c-1)//c)*427))
for k,i in enumerate(F):
    S.paste(Image.open(f'out/{i:04d}.jpg').resize((240,427),Image.LANCZOS),((k%c)*240,(k//c)*427));ImageDraw.Draw(S).text(((k%c)*240+4,(k//c)*427+2),str(i),fill='#f0f',font=f)
S.save(o,quality=88)
