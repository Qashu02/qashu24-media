o=open('main_jet.js').read().split('\n')
g=lambda a,b:'\n'.join(o[a-1:b])
i=next(k for k,l in enumerate(o,1) if l.startswith(' flk=new'))
j=next(k for k,l in enumerate(o,1) if l.startswith('// ---- train helpers'))
e=next(k for k,l in enumerate(o,1) if l.startswith('const obj2='))
t=next(k for k,l in enumerate(o,1) if l.startswith('window.thumb'))
head=g(1,31).replace('const wt=f=>f<F0?f:f<F0+8?F0+(u=>8*(u-u*u/2))((f-F0)/8)*1.5:f<F1?FZ:FZ+(f-F1);','const wt=f=>f;')
h=head.split('\n');h.insert(6,"import * as RU from './russ.js';")
extra='''const sh=(f,t0,a=.06)=>S3(f,shk((f-t0)/30,a));
const BUR=()=>{ST.bur.visible=sky.visible=true;sc.background=null;skyM.uniforms.sd.value=SUN0;skyM.uniforms.st.value=0;sc.fog.color.set('#e8cfae');sc.fog.near=60;sc.fog.far=430;mood(V(.45,.75,.62).normalize(),'#ffdcb0',3.2,'#fff0d8','#8a6a4c',1.0,.5,.95,[0,0,-1.2],8);lamp(0,'#ffbe70',9,[-1.95,1.8,-1.3]);lamp(1,'#ffe0b0',9,[0,4.2,.5])};
const AIRs=f=>{RU.AIR.sock.rotation.y=.25*Math.sin(f*.06)-.5};
'''
tail=g(e,t-1).replace('flagWave(w);','').replace('A.ban.visible=false;RW_.fast(false);RW_.castW(ST.cty,true);A.board.visible=true;A.plate.visible=true','')
i0=tail.index('const one=(i,f)');i1=tail.index('window.frame=')
tail=tail[:i0]+open('trans3.js').read()+tail[i1:]
tail=tail.replace("s=t<5?.72+.28*back((t+1)/5):1","s=t<4?.9+.1*eo((t+1)/4):1")
open('main.js','w').write('\n'.join(h)+'\n'+open('body3.js').read()+g(i,j-1)+'\n'+extra+open('helpers3.js').read()+open('shots3.js').read()+tail+'\n'+open('thumb3.js').read())
