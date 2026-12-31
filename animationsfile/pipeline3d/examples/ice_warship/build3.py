o=open('main_jet.js').read().split('\n')
g=lambda a,b:'\n'.join(o[a-1:b])
i=next(k for k,l in enumerate(o,1) if l.startswith(' flk=new'))
j=next(k for k,l in enumerate(o,1) if l.startswith('// ---- train helpers'))
e=next(k for k,l in enumerate(o,1) if l.startswith('const obj2='))
t=next(k for k,l in enumerate(o,1) if l.startswith('window.thumb'))
head=g(1,31).replace('const wt=f=>f<F0?f:f<F0+8?F0+(u=>8*(u-u*u/2))((f-F0)/8)*1.5:f<F1?FZ:FZ+(f-F1);','const wt=f=>f;')
h=head.split('\n');h.insert(6,"import * as RU from './russ.js';import * as WJ from './wojtek.js';import * as GA from './ghost.js';import * as MD from './med.js';import * as PJ from './pij.js';import * as DG from './dog.js';import * as AN from './ants.js';import * as LI from './lion.js';import * as WL from './worlds.js';import * as RN from './rain.js';import * as RL from './roll.js';import * as PA from './paris.js';import * as BT from './bats.js';import * as SP from './spid.js';import * as SE from './sea.js';import * as IC from './ice.js';import * as CC from './cowcity.js';import * as SV from './savigny.js';import * as J7 from './jet7.js';")
extra='''const sh=(f,t0,a=.06)=>S3(f,shk((f-t0)/30,a));
'''
tail=g(e,t-1).replace('flagWave(w);','').replace('A.ban.visible=false;RW_.fast(false);RW_.castW(ST.cty,true);A.board.visible=true;A.plate.visible=true','')
i0=tail.index('const one=(i,f)');i1=tail.index('window.frame=')
tail=tail[:i0]+open('trans3.js').read()+tail[i1:]
tail=tail.replace("s=t<5?.72+.28*back((t+1)/5):1","s=t<4?.9+.1*eo((t+1)/4):1")
open('main.js','w').write('\n'.join(h)+'\n'+open('body3.js').read()+g(i,j-1)+'\n'+extra+open('helpers3.js').read()+open('shots3.js').read()+tail+'\n'+open('thumb3.js').read())

z=open('main.js').read()
def r(a,b):
    global z
    assert z.count(a)==1,(z.count(a),a);z=z.replace(a,b)
r("comp.addPass(MBP);","comp.addPass(MBP);comp.addPass(RN.fogPass(SW,SH2));")
r("(SW,SH2),.26,.6,.95)","(SW,SH2),(window.LV??6)<4?0:.40,.70,.92)")
r("comp.addPass(grade);","comp.addPass(grade);comp.addPass(RN.gradePass());comp.addPass(chInit());")
r("grade.uniforms.fz.value=0;comp.render()};\nconst draw","grade.uniforms.fz.value=0;RN.pre(ren,sc,cam,f);chPre();comp.render()};\nconst draw")
open('main.js','w').write(z)

z=open('main.js').read()
assert z.count("H*(c[3]||.775)")==1
z=z.replace("H*(c[3]||.775)","H*(c[3]||.205)")
open('main.js','w').write(z)
