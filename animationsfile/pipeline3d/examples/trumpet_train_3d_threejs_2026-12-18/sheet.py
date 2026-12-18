import sys
from PIL import Image,ImageDraw
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]; h=w*16//9
n=len(fs); im=Image.new('RGB',(cols*w,-(-n//cols)*h))
for i,f in enumerate(fs):
    a=Image.open(f).resize((w,h),Image.LANCZOS); ImageDraw.Draw(a).text((6,4),f[-8:-4],fill='red'); im.paste(a,((i%cols)*w,i//cols*h))
im.save(out,quality=88)
