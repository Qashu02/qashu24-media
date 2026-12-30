# thumb.sh wN frame "TEXT" y(0..1) -> wN/th.jpg (1080x1920, no caption)
cd /home/claude/work/$1; mkdir -p th; cp bundle.js index.html render.js Luckiest.ttf th/; sed 's/window.CAP=\[.*\]\];window.ENV/window.CAP=[];window.ENV/' data.js > th/data.js; echo ';window.SSF=1.08;' >> th/data.js; ln -sfn /home/claude/work/v/node_modules th/node_modules; cd th; rm -rf t; node render.js t 1080 $2 | tail -1
python3 - "$3" "$4" $2 <<'P'
import sys;from PIL import Image,ImageDraw,ImageFont
im=Image.open('t/%04d.jpg'%int(sys.argv[3])).convert('RGB').resize((1080,1920),Image.LANCZOS);d=ImageDraw.Draw(im);y=float(sys.argv[2])*1920
for ln in sys.argv[1].split('|'):
    z=230
    while d.textlength(ln,font=ImageFont.truetype('Luckiest.ttf',z))>930:z-=4
    F=ImageFont.truetype('Luckiest.ttf',z);d.text((540,y+10),ln,font=F,fill='#1d1014',anchor='mm',stroke_width=22,stroke_fill='#1d1014');d.text((540,y),ln,font=F,fill='#ffd83a',anchor='mm',stroke_width=16,stroke_fill='#1d1014');y+=z*1.05
im.save('../th.jpg',quality=93)
P
