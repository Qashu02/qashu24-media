import sys,glob
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+'/*.jpg'));ims=[Image.open(f) for f in fs];w,h=ims[0].size;n=int(sys.argv[3]) if len(sys.argv)>3 else 8
rows=(len(ims)+n-1)//n;S=Image.new('RGB',(w*n,h*rows))
for i,im in enumerate(ims):S.paste(im,((i%n)*w,(i//n)*h))
S.save(sys.argv[2])
