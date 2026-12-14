import json, os, sys
from PIL import Image, ImageDraw, ImageFont
LN=json.load(open('/home/claude/beast/lines.json')); FPS=30
lines=[l.rstrip('\n').split('\t')[2] for l in open('/home/claude/beast/script.tsv') if l.strip()]
REP=[('seventeen sixty-four','1764'),('seventeen sixty-seven','1767'),('twelve hundred','1,200'),('Gevaudan','Gévaudan'),('Ver-sigh','Versailles'),('...',' ')]
font=ImageFont.truetype('/root/.fonts/Luckiest.ttf',112)
chunks=[]
for (a,b),txt in zip(LN,lines):
    for x,y in REP: txt=txt.replace(x,y)
    words=txt.split(); a*=FPS; b*=FPS
    tot=sum(len(w)+2 for w in words); t=a; wt=[]
    for w in words: d=(b-a)*(len(w)+2)/tot; wt.append((t,t+d)); t+=d
    cur=[];ct=[]
    for w,tt in zip(words,wt):
        cur.append(w); ct.append(tt)
        if len(cur)==3 or w[-1] in '.,?!' or (len(cur)==2 and len(''.join(cur))>12):
            chunks.append((ct[0][0],ct[-1][1],cur,ct)); cur=[];ct=[]
    if cur: chunks.append((ct[0][0],ct[-1][1],cur,ct))
def draw(f, src, dst):
    im=Image.open(src).convert('RGB')
    for c0,c1,ws,ts in chunks:
        if c0<=f<c1+4:
            d=ImageDraw.Draw(im); up=[w.upper() for w in ws]; sp=26
            widths=[d.textlength(w,font=font) for w in up]; total=sum(widths)+sp*(len(up)-1)
            fnt=font if total<=1250 else ImageFont.truetype('/root/.fonts/Luckiest.ttf',int(112*1250/total))
            widths=[d.textlength(w,font=fnt) for w in up]; total=sum(widths)+sp*(len(up)-1)
            x=(1440-total)/2; y=1600
            for w,wd,(a,b) in zip(up,widths,ts):
                col='#f6c43a' if a<=f<b+2 else '#fbf1d0'
                d.text((x+6,y+10),w,font=fnt,fill='#1a0d08',stroke_width=14,stroke_fill='#1a0d08')
                d.text((x,y),w,font=fnt,fill=col,stroke_width=12,stroke_fill='#1a0d08'); x+=wd+sp
            break
    im.save(dst,quality=93)
if __name__=='__main__':
    os.makedirs('/home/claude/beast/fin',exist_ok=True)
    k,n=int(sys.argv[1]),int(sys.argv[2])
    for f in range(1466):
        if f%n==k: draw(f,f'/home/claude/beast/frames/{f:04d}.jpg',f'/home/claude/beast/fin/{f:04d}.jpg')
