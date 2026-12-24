#!/bin/bash
# usage: stills.sh <workdir> <shots file> <last frame> [shot starts to redo...]   -> <workdir>/qa/NNNN.jpg + qa/sheet_XX.jpg (4 shots per sheet)
cd "$1"; F=$2; NF=$3; shift 3
python3 - "$F" "$NF" "$@" > qa_list.txt <<'P'
import re,sys
a=[int(x) for x in re.findall(r'^\[(\d+),\(f',open(sys.argv[1]).read(),re.M)]+[int(sys.argv[2])];only=set(map(int,sys.argv[3:]))
for s,e in zip(a,a[1:]):
    if not only or s in only:print(s,s+1,(s+e)//2,e-2)
P
rm -rf qa; mkdir -p qa; L=$(awk '{print $2,$3,$4}' qa_list.txt | tr '\n' ' '); set -- $L; n=$#; h=$(( (n/6)*3 ))
node render.js qa 360 ${@:1:$h} > qa0.log 2>&1 & [ $h -lt $n ] && node render.js qa 360 ${@:$((h+1))} > qa1.log 2>&1; wait
python3 - <<'P'
from PIL import Image,ImageDraw,ImageFont
R=[list(map(int,l.split())) for l in open('qa_list.txt')];f=ImageFont.truetype('Luckiest.ttf',22)
for i in range(0,len(R),4):
    g=R[i:i+4];S=Image.new('RGB',(6*360+20,2*670),'#222')
    for j,(s,*fr) in enumerate(g):
        for k,q in enumerate(fr):
            x=(j%2)*(1080+20)+k*360;y=(j//2)*670;S.paste(Image.open(f'qa/{q:04d}.jpg'),(x,y+30));ImageDraw.Draw(S).text((x+6,y+4),f'SHOT {s}  frame {q}',fill='#ffd83a',font=f)
    S.save(f'qa/sheet_{i//4:02d}.jpg',quality=88)
print((len(R)+3)//4,'sheets',len(R),'shots')
P
