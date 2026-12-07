import sys, math; sys.path.insert(0,'/home/claude/w/celkit'); sys.path.insert(0,'.')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from kit.rig import char_layers, blit, Mt, Ms
import cast_g
def spr(n, pose, sc):
    G=dict(x0=-560,x1=560,y0=-1330,y1=40); W,H=int(1120*sc),int(1700*sc)
    fr=Image.new("RGBA",(W,H),(0,0,0,0)); p=dict(pose); p.update(x=0,y=0,s=1.0)
    M=Ms(sc)@Mt(560,1660)
    for img,Mw in char_layers(n,p): blit(fr,img,M@Mw)
    return fr
W,H=1080,1920
bg=Image.open('/home/claude/w/proj/out/seq/0200.jpg').convert('RGB').resize((W,H))
bg=bg.filter(ImageFilter.GaussianBlur(3))
# warm sunburst behind the characters
burst=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(burst)
cx,cy=W//2,1150
for k in range(24):
    a0=k*2*math.pi/24; a1=a0+math.pi/24
    d.polygon([(cx,cy),(cx+2400*math.cos(a0),cy+2400*math.sin(a0)),(cx+2400*math.cos(a1),cy+2400*math.sin(a1))],fill=(255,200,80,70))
bg=Image.alpha_composite(bg.convert('RGBA'),burst)
gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).ellipse([cx-520,cy-520,cx+520,cy+520],fill=(255,230,150,120))
bg=Image.alpha_composite(bg,gl.filter(ImageFilter.GaussianBlur(120)))
jebe=spr('jebe',dict(expr='smug',mouth='smile',armF=('point',0),armB=('hip',0),head_rot=-0.06),1.25)
gen=spr('genghis',dict(expr='shock',mouth='closed',armF=('chest',0),armB=('raise',0.2),head_rot=0.08),1.3)
# Genghis right, bigger, Jebe left
bg.alpha_composite(gen,(60, 150))
bg.alpha_composite(jebe,(-430, 420))
d=ImageDraw.Draw(bg)
# text
F='/home/claude/w/fonts/Luckiest.ttf'
def txt(t,y,size,col):
    f=ImageFont.truetype(F,size); w=d.textlength(t,font=f)
    if w>1000: f=ImageFont.truetype(F,int(size*1000/w)); w=d.textlength(t,font=f)
    d.text(((W-w)/2,y),t,font=f,fill=col,stroke_width=16,stroke_fill=(23,11,8))
txt("HE SHOT",165,170,(255,243,214)); txt("KHAN'S HORSE",355,170,(255,196,48))
bg.convert('RGB').save('/home/claude/w/thumb2.jpg',quality=90)
