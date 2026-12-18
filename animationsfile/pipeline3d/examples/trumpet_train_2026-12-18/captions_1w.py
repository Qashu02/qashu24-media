import json, os, sys
from PIL import Image, ImageDraw, ImageFont
LN=json.load(open('/home/claude/train/lines.json')); FPS=30
TOT=len([1 for _ in range(int(__import__('math').ceil((LN[-1][1]+0.8)*30)))])
lines=[l.rstrip('\n').split('\t')[2] for l in open('/home/claude/train/script.tsv') if l.strip()]
REP=[('nineteen fifteen','1915'),('nineteen eighteen','1918'),('Boom!!','Boom!'),(' ... ',' '),('...',' ')]
font=ImageFont.truetype('/root/.fonts/Luckiest.ttf',170)
CAP_Y=int(os.environ.get('CAP_Y','1900'))   # 74% of 2560: just above the bottom 25%; per-shot override via CAP_Y_SHOT
CAP_Y_SHOT=json.loads(os.environ.get('CAP_Y_SHOT','{}'))   # {"start_frame": y} to move the word off a face
chunks=[]
for (a,b),txt in zip(LN,lines):
    for x,y in REP: txt=txt.replace(x,y)
    words=txt.split(); a*=FPS; b*=FPS
    tot=sum(len(w)+2 for w in words); t=a; wt=[]
    for w in words: d=(b-a)*(len(w)+2)/tot; wt.append((t,t+d)); t+=d
    cur=[];ct=[]
    for w,tt in zip(words,wt):
        cur.append(w); ct.append(tt)
        if True:   # 2026-12-18: ONE word per caption
            chunks.append((ct[0][0],ct[-1][1],cur,ct)); cur=[];ct=[]
    if cur: chunks.append((ct[0][0],ct[-1][1],cur,ct))
CUTS=[]   # v3: clean cuts to a new angle (no smear)
import numpy as np
def smear(f):
    # whip-pan motion smear across a cut: blend neighbours shifted sideways (fast camera whip)
    for c in CUTS:
        if c-3<=f<=c+2:
            acc=None; d=1 if (c//2)%2 else -1
            for k,w in zip(range(-2,3),(0.1,0.2,0.4,0.2,0.1)):
                g=min(max(0,f+k),TOT-1); a=np.asarray(Image.open(f'/home/claude/train/frames2/{g:04d}.jpg').convert('RGB'),np.float32)
                a=np.roll(a,int(d*k*90),axis=1); acc=a*w if acc is None else acc+a*w
            return Image.fromarray(np.clip(acc,0,255).astype(np.uint8))
    return None
def draw(f, src, dst):
    im=smear(f) or Image.open(src).convert('RGB')
    for c0,c1,ws,ts in chunks:
        if c0<=f<c1+1:
            d=ImageDraw.Draw(im); up=[w.upper() for w in ws]; sp=26
            widths=[d.textlength(w,font=font) for w in up]; total=sum(widths)+sp*(len(up)-1)
            fnt=font if total<=1250 else ImageFont.truetype('/root/.fonts/Luckiest.ttf',int(170*1250/total))
            widths=[d.textlength(w,font=fnt) for w in up]; total=sum(widths)+sp*(len(up)-1)
            x=(1440-total)/2; y=CAP_Y
            for k0,yy in sorted(CAP_Y_SHOT.items(),key=lambda kv:int(kv[0])):
                if f>=int(k0): y=yy
            for w,wd,(a,b) in zip(up,widths,ts):
                col='#f6c43a' if a<=f<b+2 else '#fbf1d0'
                d.text((x+6,y+10),w,font=fnt,fill='#1a0d08',stroke_width=14,stroke_fill='#1a0d08')
                d.text((x,y),w,font=fnt,fill=col,stroke_width=12,stroke_fill='#1a0d08'); x+=wd+sp
            break
    im.save(dst,quality=93)
if __name__=='__main__':
    os.makedirs('/home/claude/train/fin',exist_ok=True)
    k,n=int(sys.argv[1]),int(sys.argv[2])
    for f in range(TOT):
        if f%n==k: draw(f,f'/home/claude/train/frames2/{f:04d}.jpg',f'/home/claude/train/fin/{f:04d}.jpg')
