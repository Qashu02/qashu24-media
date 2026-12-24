"""usage: flicker.py <frames dir> <last frame> [shots.js]  -> frames that differ most from the mean of their two neighbours (transitions listed apart)"""
import sys,re,os,numpy as np
from PIL import Image
d,n=sys.argv[1],int(sys.argv[2]);cut=[int(x) for x in re.findall(r'^\[(\d+),\(f',open(sys.argv[3]).read(),re.M)] if len(sys.argv)>3 else []
g=lambda i:np.asarray(Image.open(f'{d}/{i:04d}.jpg').convert('L').resize((270,480),Image.BOX),'f4') if os.path.exists(f'{d}/{i:04d}.jpg') else None
a,b,R=g(0),g(1),[]
for i in range(1,n):
    c=g(i+1) if i+1<n else None
    if a is not None and b is not None and c is not None:
        q=abs(b-(a+c)/2);R.append((float(q.mean()),float(abs(b.mean()-(a.mean()+c.mean())/2)),i,any(-6<=i-k<=5 for k in cut)))
    a,b=b,c
m=[r for r in R if not r[3]];print('checked',len(R),'median',round(float(np.median([r[0] for r in m])),2),'max',round(max(r[0] for r in m),2),'max brightness jump',round(max(r[1] for r in m),2))
for r in sorted(m,reverse=True)[:14]:print('frame',r[2],'flicker',round(r[0],2),'brightness',round(r[1],2))
