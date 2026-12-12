import json, re, os, sys
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool
LF=json.load(open('lines_f.json')); lines=[l.rstrip('\n').split('\t')[2] for l in open('script.tsv') if l.strip()]
SUBS={'sixteen':'16','Nineteen':'1916','sixteen.':'','two':'2,000'}
font=ImageFont.truetype('/root/.fonts/Luckiest.ttf',112)
chunks=[]  # (f0,f1,[words],[(wf0,wf1)])
for (a,b,_),txt in zip(LF,lines):
    for a_,b_ in (('Eight thousand','8,000'),('three hundred','300'),('six hundred thousand','600,000'),('sixteen','16')): txt=txt.replace(a_,b_)
    words=txt.replace('...',' ').split()
    # merge "Nineteen sixteen." -> 1916
    out=[]; i=0
    while i<len(words):
        w=words[i]
        if w.lower()=='nineteen' and i+1<len(words):
            nx=words[i+1]; core=nx.rstrip(',.!?')
            yr={'fourteen':'1914','sixteen':'1916'}.get(core.lower())
            if yr: out.append(yr+nx[len(core):]); i+=2; continue
        out.append(w); i+=1
    words=out
    tot=sum(len(w)+2 for w in words); t=a; wt=[]
    for w in words:
        d=(b-a)*(len(w)+2)/tot; wt.append((t,t+d)); t+=d
    cur=[];ct=[]
    for w,tt in zip(words,wt):
        cur.append(w); ct.append(tt)
        if len(cur)==3 or w[-1] in '.,?!' or (len(cur)==2 and len(''.join(cur))>12):
            chunks.append((ct[0][0],ct[-1][1],cur,ct)); cur=[];ct=[]
    if cur: chunks.append((ct[0][0],ct[-1][1],cur,ct))
def draw(f):
    im=Image.open(f'/home/claude/tanga/frames/{f:04d}.jpg').convert('RGB')
    for c0,c1,ws,ts in chunks:
        if c0<=f<min(c1+4,9e9):
            d=ImageDraw.Draw(im)
            up=[w.upper().strip('"') for w in ws]
            widths=[d.textlength(w,font=font) for w in up]; sp=26
            total=sum(widths)+sp*(len(up)-1)
            sc=min(1.0,1250/total) if total>0 else 1
            fnt=font if sc>=1 else ImageFont.truetype('/root/.fonts/Luckiest.ttf',int(112*sc))
            widths=[d.textlength(w,font=fnt) for w in up]; total=sum(widths)+sp*(len(up)-1)
            x=(1440-total)/2; y=1640
            # pop-in scale on chunk start
            for w,wd,(a,b) in zip(up,widths,ts):
                col='#f6c43a' if a<=f<b+2 else '#fbf1d0'
                d.text((x+6,y+10),w,font=fnt,fill='#1a0d08',stroke_width=14,stroke_fill='#1a0d08')
                d.text((x,y),w,font=fnt,fill=col,stroke_width=12,stroke_fill='#1a0d08')
                x+=wd+sp
            break
    im.save(f'/home/claude/tanga/fin/{f:04d}.jpg',quality=93)
if __name__=='__main__':
    os.makedirs('/home/claude/tanga/fin',exist_ok=True)
    N=json.load(open('dur.json'))['frames']
    fr=[int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 else range(N)
    with Pool(2) as p: p.map(draw,fr)
