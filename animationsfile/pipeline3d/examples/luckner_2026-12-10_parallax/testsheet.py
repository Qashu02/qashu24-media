import sys; sys.path.insert(0,'/home/claude/work')
from cast import *
from PIL import Image
names=sys.argv[1].split(',') if len(sys.argv)>1 else list(ALL)
sheet=Image.new('RGB',(len(names)*700,1950),'#e8c890')
for i,n in enumerate(names):
    c=ALL[n]
    b=Image.open(body_png(c,'point' if n!='police' else 'shout','hip')).convert('RGBA')
    hd=Image.open(head_png(c,'smug','grin')).convert('RGBA')
    bx,by=i*700+350+BODY_BOX[0]*SCALE, 1900+BODY_BOX[1]*SCALE
    sheet.paste(b,(int(bx),int(by)),b)
    hx=i*700+350+(HEAD_AT[0]+HEAD_BOX[0])*SCALE; hy=1900+(HEAD_AT[1]+HEAD_BOX[1])*SCALE
    sheet.paste(hd,(int(hx),int(hy)),hd)
sheet.resize((sheet.width//2,sheet.height//2)).save('qa/cast.png')
