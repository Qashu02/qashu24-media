from PIL import Image, ImageDraw
import glob, sys
fs=sorted(glob.glob('out/stills/f*.png'))
ims=[Image.open(f) for f in fs]; w,h=ims[0].size
cols=int(sys.argv[1]) if len(sys.argv)>1 else 10; rows=(len(ims)+cols-1)//cols
s=Image.new('RGB',(cols*w,rows*h),'white'); d=ImageDraw.Draw(s)
for i,(f,im) in enumerate(zip(fs,ims)):
    x,y=(i%cols)*w,(i//cols)*h; s.paste(im,(x,y)); d.rectangle([x,y,x+50,y+16],fill='black'); d.text((x+3,y+3),f[-8:-4],fill='white')
s.save('out/sheet.jpg',quality=85); print(s.size)
