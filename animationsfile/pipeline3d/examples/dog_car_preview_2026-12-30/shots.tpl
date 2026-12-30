const SH=[
[0,(f,u)=>{const z=-30+f*.135;PAR(f,z);CYN(f,z,1,{x:-1.9,wave:f>60&&f<120,p:{turn:lerp(.05,.35,io(u))}});const LOOK=(n,x,zz,o)=>{const a=Math.atan2(-x,z-zz);put(n,x,.17,zz,a,{f:9,open:1,brow:.9,mouth:.35,...o})};LOOK('c0',-5.7,-15.5,{l:'chin',r:'chin'});LOOK('kd',-5.3,-13.6,{r:[.45,1.7,.5],l:'down',mouth:.6});LOOK('c2',-5.5,-19.5,{l:'hip',r:'chin'});LOOK('c5',-5.8,-9.0,{l:'up',r:'up'});const k=io(u),a=lerp(.30,.80,k),r=lerp(9.8,10.6,k);C([-1.9+Math.sin(a)*r,lerp(1.0,1.75,k),z+.7+Math.cos(a)*r],[lerp(-1.85,-1.72,k),lerp(2.15,2.05,k),z+lerp(.2,.75,k)],49,lerp(-.03,.02,u))},'c'],
];
