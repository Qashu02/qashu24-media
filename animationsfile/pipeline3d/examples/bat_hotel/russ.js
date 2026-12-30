import {THREE,clamp,lerp,rnd} from './lib.js';
import {fbm,ss,tex,plant,farHills} from './world2.js';
import {K,mat,sign,stencil,R,pick,PI,h1} from './kit.js';
import {crate,drum,scrub} from './sets.js';
import {pl,loft} from './rail.js';
import * as TW from './town.js';
const V=(...a)=>new THREE.Vector3(...a);let M;const sm=(c,r=.7,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,...o});
const starD=(g,w,h,c='#d0261c')=>{g.clearRect(0,0,w,h);const p=(r0,r1)=>{g.beginPath();for(let i=0;i<10;i++){const a=-PI/2+i*PI/5,q=i%2?r1:r0;g.lineTo(w/2+Math.cos(a)*q,h/2+Math.sin(a)*q)}g.closePath();g.fill()};g.fillStyle='#f6ecd0';p(h*.49,h*.21);g.fillStyle=c;p(h*.41,h*.165)};
export const rstar=(s,x,y,z,r=[0,0,0])=>{const m=sign(s,s,starD);m.position.set(x,y,z);m.rotation.set(...r);return m};
export function initRU(m){M=m;
 // painted olive steel with scuffs, and ribbed fabric for the wings
 M.tank=mat(1024,(u,v)=>{const n=fbm(u*6+3,v*6+3,5),f=fbm(u*50,v*50,3),d=ss(.6,.72,fbm(u*11+4,v*11+4,4));const l=.86+.3*(n-.5)+.12*(f-.5);return[lerp(122,156,d)*l,lerp(144,134,d)*l,lerp(70,86,d)*l,.5+.3*(f-.5)-.15*d,lerp(.62,.8,d)]},2,{metalness:.15});
 M.fab=mat(1024,(u,v)=>{const r=Math.abs(((u*14)%1)-.5)*2,rb=ss(.86,.98,r),n=fbm(u*7+3,v*7+3,4),f=fbm(u*90,v*90,2);const l=(.95+.18*(n-.5)+.1*(f-.5))*(1-.16*rb);return[150*l,160*l,84*l,.5+.5*rb+.12*(f-.5),.85]},2);
 M.fabL=mat(1024,(u,v)=>{const r=Math.abs(((u*14)%1)-.5)*2,rb=ss(.86,.98,r),n=fbm(u*7+3,v*7+3,4);const l=(.97+.12*(n-.5))*(1-.14*rb);return[172*l,200*l,214*l,.5+.5*rb,.85]},2);
 M.bmb=M.corr.clone();M.bmb.color.set('#8f9a62');M.bmb.metalness=.1;M.bmb.map=null;M.bmb.roughness=.95;M.bmb.metalness=0;M.bmb.bumpScale=(M.bmb.bumpScale||1)*.12;M.bmb.side=THREE.DoubleSide;
 M.fus=mat(512,(u,v)=>{const n=fbm(u*4+3,v*4+3,4);const l=.94+.16*(n-.5);return[146*l,156*l,100*l,.5,.85]},.5,{side:THREE.DoubleSide});M.yelo=sm('#f2c12e',.5);M.dirt=mat(1024,(u,v)=>{const n=fbm(u*5+3,v*5+3,5),f=fbm(u*60,v*60,3),t=ss(.55,.7,fbm(u*3,v*16,4));const l=.86+.35*(n-.5)+.25*(f-.5);return[178*l,138*l,96*l,.5+.5*(f-.5)-.25*t,.95]},4,{mir:1});return M}
// ------------ T-60 style light tank. origin on the ground, nose +x, about 4.6 long
const TP=(()=>{const P=[],arc=(cx,cy,r,a0,a1,n)=>{for(let i=0;i<=n;i++){const a=a0+(a1-a0)*i/n;P.push([cx+Math.cos(a)*r,cy+Math.sin(a)*r])}};arc(1.95,.72,.42,PI/2,-PI*.28,9);P.push([1.45,.06]);P.push([-1.5,.06]);arc(-1.95,.62,.4,-PI*.72,-PI*1.5,9);return P.concat([[P[0][0],P[0][1]]])})();
const TL=(()=>{const L=[0];for(let i=1;i<TP.length;i++)L.push(L[i-1]+Math.hypot(TP[i][0]-TP[i-1][0],TP[i][1]-TP[i-1][1]));return L})();
const at=s=>{const T=TL[TL.length-1];s=((s%T)+T)%T;let i=1;while(TL[i]<s)i++;const q=(s-TL[i-1])/(TL[i]-TL[i-1]),a=TP[i-1],b=TP[i];return[lerp(a[0],b[0],q),lerp(a[1],b[1],q),Math.atan2(b[1]-a[1],b[0]-a[0])]};
export function tank(){const G=new THREE.Group(),k=new K(),T=M.tank;
 k.ext([[-2.25,.5],[-2.25,1.02],[-1.7,1.32],[.75,1.32],[1.35,1.06],[2.2,.92],[2.25,.6],[1.8,.32],[-1.9,.32]],1.45,T,[0,0,0],[0,0,0],.03,2);
 for(const s of[-1,1]){k.ext([[-2.1,1.16],[-1.8,1.32],[.7,1.32],[1.2,1.16]],.5,T,[0,0,s*.98],[0,0,0],.03,2);k.box(4.7,.05,.56,T,[0,1.17,s*1.04],[0,0,0],2);k.box(.5,.05,.56,T,[2.45,1.05,s*1.04],[0,0,-.5],2);k.box(.4,.05,.56,T,[-2.45,1.07,s*1.04],[0,0,.5],2);
  for(let i=0;i<9;i++)k.sph(M.steel,[-2.0+i*.38,1.2,s*1.325],.025,[0,0,0],8)}
 // driver box with open hatch (right side), engine grille, tools, exhaust
 k.box(1.15,.34,.9,T,[.55,1.44,.28],[0,0,0],2);k.box(1.0,.05,.75,M.black,[.55,1.62,.28]);k.box(.06,.62,.72,T,[-.02,1.9,.28],[0,0,.16],2);for(let i=0;i<4;i++)k.box(1.0,.06,.06,T,[.55,1.64,-.1+i*.0],[0,0,0]);
 for(let i=0;i<7;i++)k.box(.05,.05,.8,M.black,[-1.55+i*.13,1.35,.35]);k.cyl(.07,.07,.42,M.iron||M.steel,[-1.95,1.36,.98],[0,0,PI/2]);k.box(1.1,.05,.09,M.wood,[-.5,1.24,1.2]);k.box(.2,.05,.24,M.steel,[.1,1.24,1.2]);k.cyl(.05,.05,1.0,M.canvas,[-1.2,1.42,-1.0],[0,0,PI/2]);
 for(let i=0;i<5;i++)for(const z of[-.6,.6])k.sph(M.steel,[-2.27,.6+i*.1,z],.022,[0,0,0],8);k.box(.12,.12,.3,M.steel,[2.3,.55,.4]);k.box(.12,.12,.3,M.steel,[2.3,.55,-.4]);
 G.add(k.build());
 // turret (left side), separate gun and headlights so they can fly off
 const tu=new THREE.Group(),q=new K();q.add(new THREE.CylinderGeometry(.56,.8,.62,8,1),T,[0,.31,0],[0,PI/8,0]);q.cyl(.36,.38,.05,T,[-.05,.64,0]);q.cyl(.1,.1,.1,T,[.2,.68,-.2]);q.box(.2,.34,.4,T,[.68,.32,0]);q.box(.05,.09,.22,M.black,[.42,.45,.45],[0,-.6,0]);tu.add(q.build());tu.position.set(-.45,1.33,-.38);
 tu.add(rstar(.42,-.1,.3,-.735,[-.36,PI,0]));tu.add(rstar(.42,-.1,.3,.735,[-.36,0,0]));
 const g=new K();g.cyl(.055,.07,1.3,M.steel,[.65,0,0],[0,0,-PI/2]);g.cyl(.085,.085,.16,M.steel,[1.3,0,0],[0,0,-PI/2]);g.cyl(.12,.13,.3,T,[.1,0,0],[0,0,-PI/2]);G.gun=g.build();G.gun.position.set(.7,.32,0);tu.add(G.gun);G.tu=tu;G.add(tu);
 G.lampG=new THREE.Group();for(const s of[-1,1]){const l=new K();l.cyl(.15,.1,.2,T,[0,0,0],[0,0,-PI/2]);l.cyl(.13,.13,.02,M.glow,[.11,0,0],[0,0,-PI/2]);l.cyl(.02,.02,.18,M.steel,[0,-.15,0]);const L=l.build();L.position.set(1.75,1.32,s*.55);G.lampG.add(L)}G.add(G.lampG);
 // wheels
 const wh=(r,t,n)=>{const w=new K();w.cyl(r,r,t,M.rubber,[0,0,0],[PI/2,0,0],34);w.cyl(r*.8,r*.8,t+.03,T,[0,0,0],[PI/2,0,0],34);w.cyl(r*.24,r*.24,t+.09,M.steel,[0,0,0],[PI/2,0,0],16);for(let i=0;i<n;i++){const a=i/n*PI*2;w.cyl(r*.12,r*.12,t+.05,M.black,[Math.cos(a)*r*.54,Math.sin(a)*r*.54,0],[PI/2,0,0],12)}return w.build()};
 G.W=[];for(const s of[-1,1]){for(const[x,y,r,n]of[[-1.25,.4,.33,6],[-.42,.4,.33,6],[.42,.4,.33,6],[1.22,.4,.33,6],[1.95,.72,.35,8],[-1.95,.62,.33,5],[-1.0,.99,.12,3],[0,.99,.12,3],[1.0,1.02,.12,3]]){const w=wh(r,.3,n);w.position.set(x,y,s*1.05);G.add(w);w.r=r;G.W.push(w)}}
 // track links
 const lg=new THREE.BoxGeometry(.115,.055,.5),n=2*Math.round(TL[TL.length-1]/.14),im=new THREE.InstancedMesh(lg,sm('#5a564e',.55,{metalness:.5}),n);im.castShadow=im.receiveShadow=true;im.frustumCulled=false;G.add(im);const pin=new THREE.InstancedMesh(new THREE.BoxGeometry(.05,.11,.14),sm('#77726a',.5,{metalness:.5}),n);pin.frustumCulled=false;G.add(pin);const O=new THREE.Object3D(),TT=TL[TL.length-1];
 G.roll=d=>{for(let i=0;i<n;i++){const s=i%2?1:-1,[x,y,a]=at(((i>>1)/(n/2))*TT+d);O.position.set(x,y,s*1.05);O.rotation.set(0,0,a);O.updateMatrix();im.setMatrixAt(i,O.matrix);pin.setMatrixAt(i,O.matrix)}im.instanceMatrix.needsUpdate=pin.instanceMatrix.needsUpdate=true;G.W.forEach(w=>w.rotation.z=-d/w.r)};G.roll(0);return G}
// ------------ biplane wings + twin booms + tail (fits on the tank)
const AF=[[-1.05,0],[-.6,.1],[0,.19],[.6,.24],[.95,.17],[1.1,.03],[.95,-.05],[.3,-.04],[-.5,-.02]];
const foil=(k,span,ch,m,p,r=[0,0,0])=>k.ext(AF.map(q=>[q[0]*ch,q[1]*ch]),span,m,p,r,.012,2);
export function wings(){const G=new THREE.Group(),k=new K(),F=M.fab;
 foil(k,17,1.12,F,[-.15,3.72,0]);for(const s of[-1,1]){foil(k,6.9,1.05,F,[-.35,1.42,s*4.85]);k.cyl(.5,.5,.12,F,[-.1,3.78,s*8.55],[PI/2,0,0]);
  for(const z of[1.5,4.6,7.7]){for(const x of[-.75,.5]){k.box(.13,2.32,.06,M.wood,[x-.05,2.6,s*z],[0,0,-.04],1.4,1)}k.box(1.3,.05,.05,M.wood,[-.1,1.62,s*z]);}
  for(const[z0,z1]of[[1.5,4.6],[4.6,7.7]])for(const q of[0,1])k.tube([[-.1,q?1.5:3.7,s*z0],[-.1,q?3.7:1.5,s*z1]],.014,M.steel,3,5);
  
  // boom: truss of two spars
  k.tube([[-.8,3.7,s*1.9],[-4,3.45,s*1.75],[-7.6,3.05,s*1.6]],.075,M.wood,14,10);k.tube([[-.8,1.55,s*1.9],[-4,2.0,s*1.75],[-7.6,2.4,s*1.6]],.075,M.wood,14,10);for(let i=0;i<5;i++){const x=-1.9-i*1.2,t=(-x-.8)/6.8;k.box(.06,lerp(2.1,.7,t),.06,M.wood,[x,lerp(2.62,2.72,t),s*lerp(1.88,1.62,t)],[0,0,0],1.4,1)}
  // fin + rudder
  k.ext([[-9.2,2.2],[-7.4,2.2],[-7.2,2.9],[-7.7,4.5],[-8.6,4.75],[-9.25,4.2]],.1,F,[0,0,s*1.6],[0,0,0],.04,2)}
 foil(k,5.4,.62,F,[-8.1,2.35,0]);foil(k,5.4,.62,F,[-8.1,3.65,0]);G.add(k.build());
 for(const s of[-1,1]){for(const q of[-1,1])G.add(rstar(.95,-8.35,3.35,s*1.6+q*.12,[0,q>0?0:PI,0]));G.add(rstar(1.35,-.1,4.03,s*6.1,[-PI/2,0,-PI/2]));G.add(rstar(1.35,-.35,1.33,s*6.1,[PI/2,0,PI/2]))}return G}
// ------------ big four-engine bomber (TB-3 style), nose +x, wheels touch y=0, axis y=3.2
export function bomber4(){const G=new THREE.Group(),k=new K(),B=M.bmb;
 {const lf=loft([[11.6,3.25,.05,.05,3],[11.4,3.25,.75,.7,3],[10.2,3.25,1.15,1.0,4],[7,3.3,1.35,1.12,5.5],[1,3.3,1.38,1.15,6],[-5,3.45,1.05,.85,5],[-11.2,3.9,.45,.3,4],[-11.5,3.9,.05,.05,4]],{nt:60,na:80}),ia=lf.index.array;for(let i=0;i<ia.length;i+=3){const t=ia[i];ia[i]=ia[i+1];ia[i+1]=t}lf.computeVertexNormals();k.add(lf,M.fus)}
 // tapered wings
 const W=(x0,z0,y0,c0,x1,z1,y1,c1,th)=>{const P=[],U=[],I=[],n=22,S=14;for(let s=0;s<=S;s++){const t=s/S,cx=lerp(x0,x1,t),z=lerp(z0,z1,t),y=lerp(y0,y1,t),c=lerp(c0,c1,t)*(t>.94?Math.sqrt(1-Math.pow((t-.94)/.065,2)):1);for(let i=0;i<=n;i++){const a=i/n*PI*2,xx=.5+.5*Math.cos(a),yy=Math.sin(a)*Math.sqrt(Math.max(0,1-xx))*(.25+xx)*1.3;P.push(cx+c*(xx-.6),y+yy*th*c,z);U.push(c*xx/3.2,z/3.2);if(s<S&&i<n){const A=s*(n+1)+i,q=A+n+1;I.push(A,A+1,q,q,A+1,q+1)}}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return g};
 G.P=[];for(const s of[-1,1]){k.add(W(3.4,s*1.0,2.75,6.6,1.6,s*17.5,3.9,2.6,.2),B);k.add(W(-10.0,s*.2,4.35,2.9,-10.4,s*4.6,4.45,1.6,.12),B);k.tube([[-9.6,3.5,s*.4],[-10,4.4,s*3]],.05,M.steel,3,6);
  for(const[z,x,y]of[[4.6,6.3,3.2],[9.4,5.3,3.5]]){k.add(loft([[-2.6,0,.1,.1,2],[-1.2,0,.42,.4,2.6],[.6,0,.55,.46,3.4],[1.5,0,.5,.42,3],[1.75,0,.2,.2,2]],{nt:24,na:40}),B,[x,y,s*z]);k.box(.5,.75,.7,B,[x+.2,y-.75,s*z]);k.box(.06,.62,.56,M.black,[x+.46,y-.75,s*z]);for(let i=0;i<5;i++)for(const q of[-1,1])k.cyl(.05,.05,.24,M.black,[x+1.0-i*.35,y+.25,s*z+q*.52],[PI/2,0,q*.4]);
   const p=new THREE.Group(),b=new K();for(let i=0;i<2;i++)b.ext([[-.03,.12],[.09,.7],[.05,1.55],[-.08,1.6],[-.1,.7]],.05,M.wood,[0,0,0],[i*PI,PI/2,0],.02);b.sph(M.redp,[.12,0,0],[.28,.2,.2]);p.add(b.build());p.position.set(x+1.85,y,s*z);G.add(p);G.P.push(p);const d=new THREE.Mesh(new THREE.CircleGeometry(1.62,40),new THREE.MeshBasicMaterial({color:'#d8d2b8',transparent:true,opacity:.09,side:THREE.DoubleSide,depthWrite:false}));d.rotation.y=PI/2;d.position.set(x+1.9,y,s*z);G.add(d);p.disc=d}
  // tandem wheels
  for(const x of[1.9,4.0]){k.cyl(.95,.95,.42,M.rubber,[x,.95,s*4.4],[PI/2,0,0],40);k.cyl(.6,.6,.46,M.olive,[x,.95,s*4.4],[PI/2,0,0],30)}k.box(3.0,.22,.2,M.steel,[2.95,1.0,s*4.4]);for(const z of[3.9,4.9])k.tube([[2.95,1.0,s*z],[3.0,2.7,s*4.4]],.09,M.steel,3,8);k.tube([[2.95,1.0,s*4.2],[3.4,2.5,s*1.1]],.08,M.steel,3,8)}
 k.ext([[-11.9,4.0],[-9.0,4.2],[-10.2,7.0],[-11.6,7.1],[-12.0,6.0]],.16,B,[0,0,0],[0,0,0],.05,3);k.cyl(.3,.3,.2,M.rubber,[-10.4,2.75+.5,0],[PI/2,0,0]);
 // open cockpit, windscreen, glazed nose, exits
 k.box(1.7,.12,1.7,M.black,[6.6,4.63,0]);for(const s of[-1,1])k.box(1.9,.3,.1,B,[6.6,4.74,s*.92]);k.box(.1,.3,1.8,B,[5.65,4.74,0]);k.box(.05,.55,1.7,M.glass,[7.65,4.95,0],[0,0,.35]);for(const z of[-.85,0,.85])k.box(.06,.58,.05,M.steel,[7.65,4.95,z],[0,0,.35]);k.cyl(.62,.62,.2,M.black,[10.0,4.38,0]);k.tor(.62,.06,M.steel,[10.0,4.48,0],[PI/2,0,0]);for(const s of[-1,1])for(const x of[8.6,3.6,2.5,-.5,-1.6])k.cyl(.22,.22,.08,M.glass,[x,3.7,s*lerp(1.16,1.0,x>9?1:0)],[PI/2,0,0]);
 G.add(k.build());for(const s of[-1,1]){G.add(rstar(1.9,-2.8,3.45,s*1.06,[0,s>0?0:PI,0]));G.add(rstar(2.5,1.4,4.3,s*13.6,[-PI/2,0,-PI/2]));G.add(rstar(2.6,1.4,3.0,s*12.8,[PI/2,0,PI/2]));G.add(rstar(1.2,-10.9,5.7,s*.16,[0,s>0?0:PI,0]))}
 G.spin=a=>G.P.forEach((p,i)=>p.rotation.x=a+i*.7);return G}
// ------------ parachute: canopy top at y=h; attach point at y=0
export function chute(c1='#f4efdf',c2='#e3dcc4',r=1.7,h=3.6,br=.44){const G=new THREE.Group(),n=16;for(let j=0;j<2;j++){const g=new THREE.SphereGeometry(1,n*4,14,0,PI*2,0,PI*.46),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),a=Math.atan2(z,x),q=Math.hypot(x,z),b=1+.055*q*Math.abs(Math.sin(a*n/2));p.setXYZ(i,x*r*b,y*r*.82-(q>.9?.1*(1-Math.abs(Math.sin(a*n/2))):0),z*r*b)}g.computeVertexNormals();const t=tex(512,64,(q,w,H)=>{for(let i=0;i<n;i++){q.fillStyle=i%2?c1:c2;q.fillRect(i*w/n,0,w/n+1,H);q.fillStyle='rgba(90,80,50,.35)';q.fillRect(i*w/n,0,2,H)}});const m=new THREE.Mesh(g,sm('#ffffff',.8,{map:t,side:THREE.DoubleSide}));m.position.y=h-r*.82;m.castShadow=true;G.add(m);break}
 const k=new K();for(let i=0;i<n;i++){const a=i/n*PI*2;k.tube([[Math.cos(a)*r*.99,h-r*.72,Math.sin(a)*r*.99],[(Math.cos(a)>=0?1:-1)*br,.05,Math.sin(a)*.06]],.009,M.paper,2,4)}for(const s of[-1,1])for(const e of[-.06,.06])k.tube([[s*br,.07,e],[s*(br-.03),-.25,e],[s*.2,-.62,e]],.02,M.canvas,8,6);G.add(k.build());return G}
// ------------ outdoor sets
const izba=(k,x,z,r,c)=>{TW.gableHouse(k,x,z,8,7,3.4,c,M.shing,r,{porch:1})};
const woods=(L,x0,x1,z0,z1,n,sd=1)=>{for(let i=0;i<n;i++)L.push([h1(i,sd+4)>.62?2:h1(i,sd+5)>.5?1:0,lerp(x0,x1,h1(i,sd)),0,lerp(z0,z1,h1(i,sd+1)),1.9+1.7*h1(i,sd+2)])};
const ground=S=>{pl(S,1800,1800,M.grass,10,0,-.03,0)};
export function field(){const S=new THREE.Group(),k=new K(),L=[];ground(S);
 for(let i=0;i<9;i++){pl(S,54,38,[M.crop,M.corn,M.dirt][i%3],9,-250+i*64,.0+.002*i,-70);pl(S,54,46,[M.corn,M.crop,M.dirt][i%3],9,-230+i*62,.0+.002*i,74);pl(S,60,60,[M.crop,M.dirt,M.corn][i%3],9,-250+i*70,.0+.002*i,-150);pl(S,60,60,[M.corn,M.crop,M.crop][i%3],9,-250+i*70,.0+.002*i,160)}
 pl(S,600,4.6,M.dirt,5,0,.012,16);// country road
 izba(k,-34,-34,.2,M.wood);izba(k,-20,-40,-.15,M.dark);izba(k,30,-36,.1,M.wood);izba(k,46,-32,-.2,M.dark);izba(k,8,-44,0,M.wood);
 for(const[x,z]of[[-9,-24],[14,-26],[-26,-22]]){k.sph(M.corn,[x,1.0,z],[1.7,1.7,1.7]);k.add(new THREE.ConeGeometry(1.5,1.7,24),M.corn,[x,2.6,z])}
 for(let i=0;i<60;i++){const x=-90+i*3;k.box(.13,1.0,.13,M.wood,[x,.5,-20],[0,0,.05*(i%3-1)],1.4,1);if(i<59)for(const y of[.4,.8])k.box(3.05,.09,.06,M.wood,[x+1.5,y,-20],[0,0,.02*(i%2?1:-1)],1.4)}
 S.add(k.build());woods(L,-170,170,-62,-50,70,2);woods(L,-250,250,-125,-100,110,9);woods(L,-250,250,104,130,90,15);woods(L,-60,-46,-30,20,9,21);woods(L,56,80,-28,10,12,27);plant(S,L);farHills(S,330,22,'#6f9358','#9db47e');scrub(S,1500,[-60,60,-17,13],['#8ea04a','#a9b05c','#7f9446','#d8b84a'],.75);return S}
// wooden hangar with a red star
const hang=(S,k,x,z,w,h,d,n,c)=>{k.box(w,h,.3,c,[x,h/2,z-d/2],[0,0,0],2);for(const s of[-1,1]){k.box(.3,h,d,c,[x+s*w/2,h/2,z],[0,0,0],2);k.box(w*.22,h*.86,.24,M.dark,[x+s*w*.39,h*.43,z+d/2+.2],[0,0,0],1.8,1);for(const y of[.12,.5,.8])k.box(w*.22,.22,.1,M.white,[x+s*w*.39,h*y,z+d/2+.36])}
 k.box(w+.3,h*.2,.34,c,[x,h*.91,z+d/2],[0,0,0],2);for(const s of[-1,1])k.box(w*.235,h,.3,c,[x+s*w*.385,h/2,z+d/2-.02],[0,0,0],2);k.box(w*.56,.3,.42,M.white,[x,h*.815,z+d/2+.05],[0,0,0],2);
 {const DK=sm('#3b2c22',.95);k.box(w-.6,h,.12,DK,[x,h/2,z-d/2+.3]);for(const s of[-1,1])k.box(.12,h,d-.6,DK,[x+s*(w/2-.3),h/2,z]);k.box(w-.6,.12,d-.6,sm('#241a15',1),[x,h-.1,z]);k.box(w-.6,.05,d,M.dirt,[x,.03,z],[0,0,0],4);k.box(4.4,1.1,1.2,M.wood,[x-1.6,.55,z-2],[0,0,0],1.6);k.box(1.4,1.4,1.4,M.wood,[x+3.0,.7,z-1],[0,.3,0],1.4);k.cyl(.42,.42,1.2,M.redp,[x+4.4,.6,z+.4]);k.cyl(.02,.02,1.4,M.black,[x,h-.9,z+2]);k.add(new THREE.ConeGeometry(.5,.35,24,1,true),M.olive,[x,h-1.7,z+2]);k.sph(M.glow,[x,h-1.8,z+2],.16)}const rx=w/2+.5,ry=3.2,P=[],U=[],I=[],m=30;for(let i=0;i<=m;i++){const a=i/m*PI;for(const q of[-d/2-.4,d/2+.6]){P.push(x-Math.cos(a)*rx,h+Math.sin(a)*ry,z+q);U.push(q/3.2,i/m*7)}if(i<m){const A=i*2;I.push(A,A+1,A+2,A+2,A+1,A+3)}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();const ds=M.corr.clone();ds.side=THREE.DoubleSide;k.add(g,ds,[0,0,0],[0,0,0],1,(a,b)=>[a,b]);
 const s=new THREE.Shape();s.moveTo(-rx,0);for(let i=0;i<=30;i++){const a=PI-i/30*PI;s.lineTo(Math.cos(a)*rx,Math.sin(a)*ry)}s.closePath();k.add(new THREE.ShapeGeometry(s),c,[x,h-.02,z+d/2+.1],[0,0,0],1,(a,b)=>[a/2,b/2]);k.add(new THREE.ShapeGeometry(s),c,[x,h-.02,z-d/2-.1],[0,PI,0],1,(a,b)=>[a/2,b/2]);S.add(rstar(2.4,x,h+1.35,z+d/2+.2));const t=sign(w*.5,.95,stencil(n,'#f6ecd0',300));t.position.set(x,h*.915,z+d/2+.2);S.add(t)};
export const AIR={};
export function airbase(){const S=new THREE.Group(),k=new K(),L=[];ground(S);pl(S,420,20,M.dirt,5,30,.0,0);pl(S,70,26,M.dirt,5,-6,.006,-19);
 hang(S,k,-20,-34,22,6.4,16,'HANGAR 1',M.wood);hang(S,k,8,-36,22,6.4,16,'HANGAR 2',M.red);hang(S,k,37,-35,22,6.4,16,'HANGAR 3',M.wood);
 // control hut on stilts, windsock, tents, poles
 {const x=56,z=-24;for(const a of[-1,1])for(const b of[-1,1])k.box(.3,6,.3,M.dark,[x+a*1.8,3,z+b*1.8],[0,0,0],2,1);for(const b of[-1,1])for(const s of[-1,1])k.box(.14,4.8,.1,M.dark,[x,3,z+b*1.85],[0,0,s*.75],2,1);k.box(4.8,.25,4.8,M.wood,[x,6.1,z],[0,0,0],2);k.box(4,2.4,4,M.white,[x,7.4,z],[0,0,0],2);for(const b of[-1,1])k.box(3.2,1.1,.08,M.glass,[x,7.7,z+b*2.03]);for(const s of[-1,1])k.box(2.9,.14,5.2,M.red,[x+s*1.25,9.3,z],[0,0,-s*.5],2)}
 k.cyl(.07,.1,7,M.whitep,[20,3.5,-13]);{const c=new K();for(let i=0;i<5;i++)c.cyl(.42-.06*i,.36-.06*i,.62,i%2?M.whitep:M.redp,[.35+i*.6,0,0],[0,0,-PI/2-.05*i],24,1,1,true);const g=c.build();g.position.set(20,6.7,-13);S.add(g);AIR.sock=g}
 for(let i=0;i<3;i++){const x=-46-i*8,z=-20;for(const s of[-1,1])k.box(3.7,.06,6,M.canvas,[x+s*1.35,1.55,z],[0,0,-s*.86],1.2);k.box(.12,3.1,.12,M.wood,[x,1.5,z+3],[0,0,0],1.4,1)}
 for(const[x,z,s,r,m]of[[-9,-13,1.2,.2,M.wood],[-10.4,-12.4,1,.5,M.dark],[-9.5,-14.6,1.1,.1,M.wood],[25,-12,1.2,-.3,M.wood],[26.5,-11.6,1,.2,M.dark],[-32,-11,1.2,.4,M.wood],[-33.4,-10.6,1.1,0,M.wood]])crate(k,x,0,z,s,r,m);crate(k,-9.6,1.2,-13.4,.9,.6,M.wood);for(const[x,z,m]of[[-6.8,-13.6,M.red],[-5.8,-13.2,M.olive],[23,-13.4,M.red],[22,-13.8,M.olive],[-30,-12.4,M.red]])drum(k,x,z,m);
 for(let i=0;i<46;i++){const x=-100+i*5;if(Math.abs(x)>22)k.cyl(.06,.06,.6,M.whitep,[x,.3,10.6]);k.cyl(.06,.06,.6,M.whitep,[x,.3,-10.6])}
 S.add(k.build());const fl=new THREE.Group();for(let i=0;i<9;i++){const m=sign(.9,.6,(g,w,h)=>{g.fillStyle=i%2?'#f2c12e':'#d0261c';g.fillRect(0,0,w,h)},{tr:false,ds:1});m.position.set(-12+i*1.15,3.3-.25*Math.sin(i/8*PI),-12.3);fl.add(m)}S.add(fl);const q=new K();q.cyl(.05,.05,3.6,M.whitep,[-12.7,1.8,-12.3]);q.cyl(.05,.05,3.6,M.whitep,[-2.2,1.8,-12.3]);S.add(q.build());
 woods(L,-190,210,-74,-52,110,2);woods(L,-250,250,40,60,60,9);plant(S,L);farHills(S,320,20,'#6f9358','#9db47e');scrub(S,900,[-60,60,10.8,22],['#8ea04a','#a9b05c','#7f9446','#d8b84a'],.7,(x,z)=>x>-32&&x<24&&z<20);return S}
// ------------ design office
export function bureau(){const S=new THREE.Group(),k=new K(),W=11,H=5.0,D=9;const wt=tex(256,256,(g,w,h)=>{g.fillStyle='#5f9c94';g.fillRect(0,0,w,h);for(let i=0;i<2600;i++){g.fillStyle=`rgba(20,50,50,${rnd()*.07})`;g.fillRect(rnd()*w,rnd()*h,3,3)}});wt.wrapS=wt.wrapT=THREE.RepeatWrapping;const WM=sm('#ffffff',.9,{map:wt});
 {const m=new THREE.Mesh(new THREE.PlaneGeometry(W,D),M.white);m.rotation.x=PI/2;m.position.y=H;S.add(m)}k.box(W,.1,D,M.floor,[0,-.05,0],[0,0,0],2);
 // back wall with two real window openings
 const wz=-D/2;k.box(W,1.4,.2,WM,[0,.7,wz],[0,0,0],3);k.box(W,1.0,.2,WM,[0,4.5,wz],[0,0,0],3);k.box(5.4,2.6,.2,WM,[0,2.7,wz],[0,0,0],3);for(const s of[-1,1]){k.box(.6,2.6,.2,WM,[s*5.2,2.7,wz],[0,0,0],3);const x=s*3.8;for(const q of[-1.1,0,1.1])k.box(.1,2.6,.14,M.white,[x+q,2.7,wz]);for(const y of[1.42,2.7,3.98])k.box(2.3,.1,.14,M.white,[x,y,wz]);k.box(2.6,.12,.5,M.white,[x,1.38,wz+.2]);k.box(.12,H,D,WM,[s*W/2,H/2,0],[0,0,0],3);k.box(.1,1.1,D,M.dark,[s*(W/2-.1),.55,0],[0,0,0],2)}
 k.box(W,1.1,.1,M.dark,[0,.55,wz+.14],[0,0,0],2);k.box(W,.1,.16,M.white,[0,1.13,wz+.16]);
 // blueprint wall
 k.box(3.5,2.2,.08,M.dark,[0,2.95,wz+.16]);const bp=sign(3.3,2.0,(g,w,h)=>{g.fillStyle='#24568c';g.fillRect(0,0,w,h);g.strokeStyle='rgba(255,255,255,.13)';g.lineWidth=2;for(let i=0;i<26;i++){g.beginPath();g.moveTo(i*w/26,0);g.lineTo(i*w/26,h);g.moveTo(0,i*w/26);g.lineTo(w,i*w/26);g.stroke()}g.strokeStyle='#f4f8ff';g.lineWidth=6;const X=w*.5,Y=h*.62;g.strokeRect(X-w*.16,Y,w*.32,h*.13);g.strokeRect(X-w*.07,Y-h*.13,w*.12,h*.13);g.beginPath();g.moveTo(X+w*.05,Y-h*.07);g.lineTo(X+w*.16,Y-h*.07);g.stroke();for(let i=0;i<4;i++){g.beginPath();g.arc(X-w*.12+i*w*.08,Y+h*.18,h*.055,0,7);g.stroke()}g.fillStyle='#ffd25a';g.textAlign='center';g.font=`${h*.17}px Luckiest`;g.fillText('HOW TO DROP',X,h*.2,w*.86);g.fillText('A TANK?',X,h*.38,w*.86)},{tr:false});bp.position.set(0,2.95,wz+.22);S.add(bp);
 // big table with paper, lamp, tools; stool; shelf with model planes; radiator, plant
 k.box(4.6,.14,1.7,M.wood,[0,.98,-1.2],[0,0,0],1.6);for(const x of[-2.1,2.1])for(const z of[-1.9,-.5])k.box(.16,.95,.16,M.dark,[x,.47,z],[0,0,0],1.6,1);k.box(1.9,.012,1.2,M.paper,[.2,1.057,-1.1],[0,.06,0]);k.box(.9,.012,.6,M.paper,[-1.5,1.06,-.9],[0,-.3,0]);k.cyl(.05,.12,.55,M.brass,[-1.95,1.3,-1.65]);k.add(new THREE.ConeGeometry(.34,.3,30,1,true),M.olive,[-1.95,1.7,-1.65]);k.sph(M.glow,[-1.95,1.6,-1.65],.1);for(let i=0;i<4;i++)k.box(.46,.08,.62,[M.redp,M.olive,M.dark,M.wood][i],[1.95,1.09+i*.082,-1.6],[0,.15*i,0]);k.cyl(.1,.09,.2,M.whitep,[1.4,1.15,-.7]);for(let i=0;i<4;i++)k.cyl(.012,.012,.36,[M.redp,M.yelo,M.steel,M.wood][i],[1.38+.03*i,1.3,-.7+.02*i],[.12*(i-1.5),0,.1*(i-1.5)]);
 for(const s of[-1,1]){k.box(1.0,.08,2.8,M.wood,[s*4.9,2.0,-.6],[0,0,0],1.6);k.box(1.0,.08,2.8,M.wood,[s*4.9,3.1,-.6],[0,0,0],1.6);k.box(.9,.95,2.7,M.dark,[s*4.9,.5,-.6],[0,0,0],1.6);let z=-1.9;while(z<.6){const w=R(.09,.17);k.box(.5,R(.55,.8),w,pick([M.redp,M.olive,M.dark,M.cloth,M.white]),[s*4.95,2.42,z]);z+=w+.02}for(let i=0;i<4;i++)k.cyl(.09,.09,.7,M.paper,[s*4.8,3.25+.16*(i%2),-1.6+i*.5],[0,0,PI/2])}
 k.cyl(.35,.28,.6,M.redp,[4.3,.3,-3.8]);for(let i=0;i<10;i++){const a=i*.7;k.sph(sm('#3f8a3a',.7),[4.3+Math.cos(a)*.4,1.2+.15*(i%3),-3.8+Math.sin(a)*.3],[.1,.5,.18],[Math.sin(a)*.8,0,-Math.cos(a)*.8])}
 S.add(k.build());
 // outside: grass, hangar, trees (real 3D, seen through the windows)
 {const g=new K();const p=new THREE.Mesh(new THREE.PlaneGeometry(120,60),M.grass);p.rotation.x=-PI/2;p.position.set(0,-1.2,-36);S.add(p);TW.gableHouse(g,-12,-24,10,8,4,M.wood,M.shing,.2,{});TW.gableHouse(g,13,-26,10,8,4,M.red,M.shing,-.2,{});S.add(g.build());const L=[];for(let i=0;i<26;i++)L.push([i%3,-32+i*2.6,-1.2,-32-6*h1(i,2),2.4+h1(i,3)]);L.push([1,-6.5,-1.2,-13,1.7],[0,7.6,-1.2,-14,1.8]);plant(S,L)}
 return S}
