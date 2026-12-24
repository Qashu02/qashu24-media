#!/bin/bash
# stills.sh <project> <step s> [t0 t1] : numbered contact sheets (with a stand-in subtitle) -> <project>/out/qa/sheet_N.jpg
P=$(realpath $1); D=$(python3 -c "import json;print(json.load(open('$P/audio/timing.json'))['segments'][-1]['end']+2.1)"); rm -rf $P/out/qa; mkdir -p $P/out/qa
TS=$(python3 -c "
a=float('${3:-0.3}');b=min($D,float('${4:-999}'));r=[]
while a<b: r.append(f'{a:.2f}'); a+=$2
print(','.join(r))")
export PYTHONPATH=$(dirname $(realpath $0)); python3 $P/scene.py --size 540x960 --subs --stills $TS --out $P/out/qa/f 2>&1 | grep -v -i fontconfig
python3 - $P <<'PY'
import sys,glob
from PIL import Image,ImageDraw,ImageFont
p=sys.argv[1]; fs=sorted(glob.glob(p+"/out/qa/f/*.png")); F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",22)
for k in range(0,len(fs),21):
    g=fs[k:k+21]; W=Image.new("RGB",(284*7,505*((len(g)+6)//7)))
    for j,f in enumerate(g):
        im=Image.open(f).resize((282,503)); d=ImageDraw.Draw(im); s=f.split("/s")[-1][:-4]; d.rectangle((0,0,92,28),fill="black"); d.text((4,1),s,font=F,fill="yellow"); W.paste(im,((j%7)*284,(j//7)*505))
    W.save(f"{p}/out/qa/sheet_{k//21}.jpg",quality=88); print(f"{p}/out/qa/sheet_{k//21}.jpg")
PY
