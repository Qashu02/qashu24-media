import sys,numpy as np,re
from PIL import Image
d=sys.argv[1];a,b=int(sys.argv[2]),int(sys.argv[3])
cuts=[int(x) for x in re.findall(r"\n\[(\d+),\(f,u\)",open('main.js').read())]+[1303]
L=lambda i:np.asarray(Image.open(f'{d}/{i:04d}.jpg').convert('L').resize((540,960),Image.BOX),'f4')
for s,e in zip(cuts,cuts[1:]):
    if s<a or e>b: continue
    r=list(range(s+4,e-4)); 
    if len(r)<5: continue
    f=[L(i) for i in r]; m=[x.mean() for x in f]
    H=np.mean([np.abs(f[i-1]-2*f[i]+f[i+1]) for i in range(1,len(f)-1)],0); H[700:800,100:440]=0
    g=H.reshape(12,80,9,60).mean((1,3)); k=np.unravel_index(g.argmax(),g.shape)
    print(s,'hf %.2f'%H.mean(),'max cell',k,'%.1f'%g.max(),'lum jump %.2f'%np.abs(np.diff(m,2)).max())
    if len(sys.argv)>4 and str(s) in sys.argv[4:]: Image.fromarray(np.clip(H*8,0,255).astype('u1')).save(f'h{s}.png')
