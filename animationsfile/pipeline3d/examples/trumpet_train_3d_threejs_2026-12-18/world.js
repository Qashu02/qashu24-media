import {THREE,B,rnd,ink,glow,toon} from './lib.js';
const R=(a,b)=>a+(b-a)*rnd(); const pick=a=>a[(rnd()*a.length)|0];
const spins=[]; export {spins};
const PAL={june:{grass:'#7cc04f',grass2:'#69ad42',path:'#e2c48c',water:'#4fb3df',tree:['#3f9a4a','#57ad4c','#2f8650'],rows:['#f2425a','#ffcf3a','#ff8fb3','#f97a2e','#b05ad6','#fff3e0'],roof:['#d1553b','#b8452f','#e07a3c'],wall:['#f6dcae','#e9b48a','#fff1d6','#b9583f'],bal:'#a08d7c'},
 winter:{grass:'#eef4fa',grass2:'#dbe7f2',path:'#cfdbe8',water:'#a9d3e8',tree:['#e8f1f8','#d3e2ee','#b8cddd'],rows:['#e2ebf4','#f6fafd','#d5e1ec','#eef4fa','#dfe8f1','#f6fafd'],roof:['#f4f8fc','#e8eff7','#f4f8fc'],wall:['#c98d6f','#d7b594','#b56a52','#e0c9ac'],bal:'#b9c5d2'}};
function tree(b,x,y,z,P,s=1,bare){ b.cyl(.14*s,.2*s,1.6*s,'#7a4f35',[x,y+.8*s,z],[0,0,0],8); const c=pick(P.tree);
 if(rnd()<.45){b.sph(c,[x,y+3.6*s,z],[.85*s,2.6*s,.85*s],[0,0,0],10)} else {b.sph(c,[x,y+2.8*s,z],1.35*s,[0,0,0],10);b.sph(c,[x+.9*s,y+2.3*s,z+.3],.95*s,[0,0,0],9);b.sph(c,[x-.9*s,y+2.4*s,z-.2],1*s,[0,0,0],9);b.sph(c,[x,y+3.8*s,z],.9*s,[0,0,0],9)}}
function house(b,x,z,ry,P,s=1){ const w=5*s,h=3.6*s,d=6*s,wc=pick(P.wall),rc=pick(P.roof); const c=Math.cos(ry),n=Math.sin(ry); const p=(lx,ly,lz)=>[x+lx*c+lz*n,ly,z-lx*n+lz*c];
 b.box(w,h,d,wc,p(0,h/2,0),[0,ry,0]); b.prism([[-w/2-.3,0],[w/2+.3,0],[0,w*.62]],d+.5,rc,p(0,h,0),[0,ry,0]);
 b.prism([[-w/2-.1,0],[w/2+.1,0],[w/2+.1,.6],[w*.33,.8],[w*.33,1.5],[w*.16,1.8],[w*.16,w*.68],[-w*.16,w*.68],[-w*.16,1.8],[-w*.33,1.5],[-w*.33,.8],[-w/2-.1,.6]],.3,wc,p(0,h-.1,d/2+.15),[0,ry,0]);
 b.box(1.1*s,2*s,.14,'#2f6e54',p(0,1*s,d/2+.1),[0,ry,0]); for(const k of[-1,1]){b.box(1.05*s,1.2*s,.14,'#fff',p(k*1.6*s,1.8*s,d/2+.1),[0,ry,0]);b.box(.8*s,.95*s,.2,'#7fc6e6',p(k*1.6*s,1.8*s,d/2+.12),[0,ry,0]);b.box(.28*s,1.2*s,.2,'#2f6e54',p(k*(1.6*s)+.72*s,1.8*s,d/2+.1),[0,ry,0])}
 b.box(.8*s,.95*s,.2,'#7fc6e6',p(0,h+.7*s,d/2+.3),[0,ry,0]); b.box(.6,1.6,.6,'#a5452f',p(w*.25,h+w*.5,-d*.2),[0,ry,0])}
function mill(scene,b,x,z,ry,P,s=1){ b.cyl(2.5*s,3.1*s,3*s,'#b5573c',[x,1.5*s,z],[0,0,0],8); b.cyl(1.55*s,2.35*s,5.5*s,P===PAL.june?'#7d5a41':'#8a6f5c',[x,5.6*s,z],[0,0,0],8); b.cyl(3.3*s,3.3*s,.18*s,'#f3ead6',[x,3*s,z],[0,0,0],16); b.sph('#39705c',[x,8.5*s,z],[1.7*s,1.25*s,1.8*s]); b.box(1*s,1.9*s,.2*s,'#2f6e54',[x+Math.sin(ry)*3.02*s,.95*s,z+Math.cos(ry)*3.02*s],[0,ry,0]); for(const h of[4.6,6.4])b.box(.55*s,.75*s,.3*s,'#fff3c9',[x+Math.sin(ry)*(3.45-h*.2)*.95*s,h*s,z+Math.cos(ry)*(3.45-h*.2)*.95*s],[0,ry,0]);
 const g=new THREE.Group();const bl=new B(); bl.cyl(.28*s,.28*s,1*s,'#4a3227',[0,0,-.3*s],[Math.PI/2,0,0],10); for(let i=0;i<4;i++){const a=i*Math.PI/2,c=Math.cos(a),n=Math.sin(a);const p=(u,v)=>[u*c-v*n,u*n+v*c,.15*s]; bl.box(6.2*s,.17*s,.14*s,'#4a3227',p(3.1*s,0),[0,0,a]); bl.box(4.6*s,1.15*s,.05*s,'#fff6e4',p(3.7*s,.62*s),[0,0,a]); for(let k=0;k<5;k++)bl.box(.09*s,1.2*s,.12*s,'#c9402f',p((1.5+k*1.1)*s,.62*s),[0,0,a])}
 g.add(bl.mesh({ds:true}));g.position.set(x+Math.sin(ry)*2.1*s,8.4*s,z+Math.cos(ry)*2.1*s);g.rotation.y=ry;scene.add(g);spins.push([g,.05+.02*rnd(),rnd()*6]);}
function cow(b,x,z,ry){const c=Math.cos(ry),n=Math.sin(ry),p=(lx,ly,lz)=>[x+lx*c+lz*n,ly,z-lx*n+lz*c];b.sph('#fff',p(0,1.15,0),[1,.52,.48],[0,ry,0]);b.sph('#2a2226',p(.25,1.3,.12),[.4,.42,.42],[0,ry,0],10);b.sph('#2a2226',p(-.6,1.2,0),[.3,.4,.46],[0,ry,0],10);b.sph('#fff',p(1.15,1.45,0),[.36,.28,.25],[0,ry,0]);b.sph('#f5a9a0',p(1.42,1.35,0),[.16,.18,.2],[0,ry,0]);for(const k of[-1,1]){b.sph('#2a2226',p(1.0,1.65,k*.28),[.07,.08,.2],[0,ry,0],8);b.sph('#15101a',p(1.28,1.55,k*.17),.045,[0,0,0],8);for(const l of[-.6,.6])b.cyl(.1,.1,.9,'#fff',p(l,.45,k*.25),[0,0,0],8)}}
function clouds(scene,x0,x1,col){const b=new B();for(let x=x0;x<x1;x+=26)for(const sd of[-1,1]){const cx=x+R(-8,8),y=R(26,58),z=sd*R(85,120),s=R(1,1.9);for(let i=0;i<6;i++)b.sph(col,[cx+(i-2.5)*4.2*s,y+Math.sin(i*1.9)*1.2*s,z+R(-2,2)],[4.2*s*R(.8,1.1),2.9*s*(1-Math.abs(i-2.5)*.22),3*s],[0,0,0],12)} scene.add(b.mesh({mat:new THREE.MeshToonMaterial({vertexColors:true,gradientMap:toon.gradientMap,fog:false,emissive:col,emissiveIntensity:.35}),ink:false,cast:false,recv:false}))}
export function country(kind,x0,x1,station){ const S=new THREE.Group(),P=PAL[kind],jun=kind==='june';
 const base=new B(); base.box(900,.2,500,P.grass,[(x0+x1)/2,-.2,0]); for(const s of[-1,1]){base.box(900,.06,6,P.water,[(x0+x1)/2,-.04,s*17]);base.box(900,.12,.8,P.grass2,[(x0+x1)/2,-.02,s*13.7]);base.box(900,.12,.8,P.grass2,[(x0+x1)/2,-.02,s*20.3]);}
 base.box(900,.05,2.2,P.path,[(x0+x1)/2,-.05,7.4]); base.box(900,.22,3.4,P.bal,[(x0+x1)/2,-.0,0]); S.add(base.mesh({ink:false,cast:false}));
 const rb=new B(); for(const z of[-.75,.75]){rb.box(x1-x0+300,.14,.1,'#8d97a5',[(x0+x1)/2,.33,z]);rb.box(x1-x0+300,.05,.2,'#5b6470',[(x0+x1)/2,.25,z])} S.add(rb.mesh());
 for(let cx=x0;cx<x1;cx+=40){ const b=new B(),n=new B(),r=new B(); const inSt=x=>station&&Math.abs(x)<47;
  for(let x=cx;x<cx+40;x+=1.15) b.box(.36,.14,2.5,jun?'#7a5238':'#93806f',[x,.17,0]);
  for(const s of[-1,1]){ for(let i=0;i<16;i++){const col=P.rows[i%6];r.add(new THREE.CylinderGeometry(1,1,42,8,1,false,-Math.PI/2,Math.PI),col,[cx+i*2.5+1.2,-.02,s*43],[-Math.PI/2*1,0,0],[.95,1,.55]);
    if(jun)for(let k=0;k<22;k++)n.sph(col,[cx+i*2.5+1.2+R(-.8,.8),.62+R(-.1,.12),s*(22.4+k*.55)],[.17,.23,.17],[0,0,0],6)}
   for(let i=0;i<3;i++)tree(b,cx+R(0,40),0,s*R(66,75),P,R(1.4,2.2));
   if(s<0&&!inSt(cx+20)) for(let i=0;i<4;i++)tree(b,cx+i*10+R(0,4),0,s*R(12,13.2),P,R(.7,1.1));
   if(!(s<0&&inSt(cx+20))){for(let x=cx;x<cx+40;x+=2.5)b.box(.16,1.15,.16,jun?'#fff8ea':'#a98f7a',[x,.55,s*4.6]);for(const y of[.5,.9])b.box(40,.12,.07,jun?'#fff8ea':'#a98f7a',[cx+20,y,s*4.6])}
   const mm=jun?1.15:1.1; mill(S,b,cx+(s<0?11:29),s*30,s<0?.25:Math.PI-.2,P,mm); house(b,cx+(s<0?25:8),s*27,s<0?0:Math.PI,P,1.15); house(b,cx+(s<0?34:16),s*32,s<0?.3:Math.PI-.3,P,1.3);
   if(jun){cow(b,cx+R(5,14),s*10.6,R(-.5,.5));cow(b,cx+R(20,36),s*10.2,Math.PI+R(-.5,.5))}
   else for(let i=0;i<3;i++){b.sph('#fff',[cx+R(0,40),0,s*R(5.5,12)],[1.6,.5,1])}
  }
  if(!jun){const sx=cx+18;b.sph('#fff',[sx,.6,6.2],.75);b.sph('#fff',[sx,1.65,6.2],.52);b.sph('#fff',[sx,2.35,6.2],.36);b.cone(.07,.4,'#f5862e',[sx,2.35,6.65],[Math.PI/2,0,0]);b.cyl(.3,.3,.4,'#262230',[sx,2.8,6.2]);b.cyl(.42,.42,.05,'#262230',[sx,2.6,6.2])}
  const cols=jun?['#f2425a','#ffcf3a','#fff','#f97a2e','#b05ad6']:['#fff','#e8f1f8'];
  for(let i=0;i<(jun?150:70);i++){const s=rnd()<.5?-1:1,x=cx+R(0,40);if(s<0&&inSt(x))continue;const z=s*R(2.2,12.5);if(z>6&&z<8.8)continue; if(rnd()<.5&&jun){n.cyl(.02,.02,.36,'#4c9a3c',[x,.12,z],[0,0,0],4);n.sph(pick(cols),[x,.36,z],[.1,.12,.1],[0,0,0],6)}else for(let k=0;k<3;k++)n.cone(.07,.42,jun?P.grass2:'#c9b98f',[x+k*.09,.16,z],[0,0,(k-1)*.35],4)}
  S.add(b.mesh(),n.mesh({ink:false,cast:false}),r.mesh({cast:false})); }
 clouds(S,x0-60,x1+60,jun?'#ffffff':'#c3ccd8');
 if(station) S.add(stationB()); return S}
function stationB(){const b=new B(),r=new THREE.Group(); b.box(92,.75,8,'#d8b48a',[0,.24,-6.2]); b.box(92.2,.16,.7,'#fff3dd',[0,.66,-2.5]); for(let x=-45;x<45;x+=2)for(let z=-3.6;z>-10;z-=1.6)if(((x/2+z/1.6)|0)%2)b.box(1.9,.04,1.5,'#cda376',[x,.625,z-.6]);
 const top=.62; b.box(26,5.2,6,'#f3cf9b',[0,top+2.6,-13.2]); b.box(26.4,.9,6.3,'#b5573c',[0,top+.45,-13.2]); b.prism([[-3.9,0],[3.9,0],[0,3.6]],27,'#d1553b',[0,top+5.2,-13.2],[0,Math.PI/2,0]);
 b.box(6,7.6,6.6,'#ffe2b4',[0,top+3.8,-13.1]); b.prism([[-3.6,0],[3.6,0],[0,3.4]],7,'#b8452f',[0,top+7.6,-13.1]); b.cyl(1.15,1.15,.2,'#fffef4',[0,top+6.6,-9.75],[Math.PI/2,0,0],28);b.tor(1.15,.11,'#8c2f3c',[0,top+6.6,-9.65]);b.box(.1,.8,.06,'#1c0f14',[0,top+6.95,-9.6]);b.box(.6,.1,.06,'#1c0f14',[.25,top+6.6,-9.6]);
 for(let i=0;i<9;i++){const x=-12+i*3; if(Math.abs(x)<1)b.box(2,3.4,.3,'#2f6e54',[x,top+1.7,-9.75]);else{b.box(1.7,2.7,.2,'#fff',[x,top+2.2,-10.1]);b.box(1.4,2.4,.28,'#8fd0ea',[x,top+2.2,-10.1]);b.box(.09,2.4,.34,'#fff',[x,top+2.2,-10.1]);b.box(1.8,.35,.5,'#2f6e54',[x,top+.75,-9.9]);for(let k=0;k<5;k++)b.sph(['#f2425a','#ffcf3a','#ff8fb3'][k%3],[x-.7+k*.35,top+1.05,-9.85],.18,[0,0,0],7)}}
 // canopy
 b.box(30,.18,3.6,'#2f8a73',[0,top+4.7,-8.1],[.12,0,0]); for(let x=-14;x<=14;x+=1)b.prism([[-.5,0],[.5,0],[0,-.55]],.1,((x+14)%2)?'#fff':'#e0524a',[x,top+4.45,-6.25]); for(let x=-14;x<=14;x+=7){b.cyl(.11,.14,4.5,'#2f6e54',[x,top+2.2,-6.7]);b.tor(.5,.05,'#2f6e54',[x+.5,top+3.9,-6.7])}
 // lamps, benches, luggage, barrels
 for(const x of[-30,-20,20,30,11,-11]){b.cyl(.07,.11,3.4,'#2b3b4d',[x,top+1.7,-4.6]);b.box(.45,.6,.45,'#ffe28a',[x,top+3.6,-4.6]);b.cone(.42,.35,'#2b3b4d',[x,top+4.05,-4.6],[0,Math.PI/4,0],4);b.cyl(.35,.28,.3,'#b5573c',[x,top+2.6,-4.2]);for(let k=0;k<4;k++)b.sph(['#f2425a','#ffcf3a'][k%2],[x-.25+k*.16,top+2.85,-4.2],.15,[0,0,0],7)}
 for(const x of[-8,8,-17,17]){b.box(2.4,.12,.6,'#a8683f',[x,top+.6,-8.6]);b.box(2.4,.6,.1,'#a8683f',[x,top+1.1,-8.9]);for(const k of[-1,1])b.box(.1,.6,.5,'#2b3b4d',[x+k,top+.3,-8.6])}
 for(const[x,z]of[[-4.6,-7.4],[5.4,-7.6],[-14,-5.6],[13.5,-7],[-23,-6]]){b.box(1.2,.75,.8,'#a8683f',[x,top+.38,z]);b.box(.9,.5,.6,'#c9402f',[x+.05,top+1,z]);b.box(.12,.8,.84,'#f5c542',[x-.3,top+.38,z]);b.cyl(.4,.4,1,'#8a5a3a',[x+1.25,top+.5,z]);b.tor(.41,.035,'#2b3b4d',[x+1.25,top+.75,z],[Math.PI/2,0,0]);b.tor(.41,.035,'#2b3b4d',[x+1.25,top+.25,z],[Math.PI/2,0,0])}
 // bunting
 for(const[a,c]of[[-30,-20],[-20,-11],[11,20],[20,30]])for(let k=0;k<=12;k++){const t=k/12,x=a+(c-a)*t,y=top+3.5-Math.sin(t*Math.PI)*.7;b.prism([[-.3,0],[.3,0],[0,-.5]],.04,['#e0524a','#fff','#3268b8'][k%3],[x,y,-4.6])}
 b.box(4.6,.95,.14,'#1f4f86',[0,top+3.65,-6.1]); b.box(4.75,1.1,.1,'#fff',[0,top+3.65,-6.15]); r.add(b.mesh());
 const c=document.createElement('canvas');c.width=1024;c.height=200;const g=c.getContext('2d');g.fillStyle='#1f4f86';g.fillRect(0,0,1024,200);g.fillStyle='#fff';g.font='150px Luckiest';g.textAlign='center';g.fillText('MAARSSEN',512,155);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;const m=new THREE.Mesh(new THREE.PlaneGeometry(4.5,.88),new THREE.MeshBasicMaterial({map:t}));m.position.set(0,top+3.65,-6.02);r.add(m);return r}
// --------- train
export function train(){ const T=new THREE.Group(),wheels=[]; const gr='#1f8a57',gd='#136a41',red='#d8382f',gold='#f7c331',dk='#26222c';
 const wheel=(x,r,c)=>{for(const z of[-.8,.8]){const w=new THREE.Group(),b=new B();b.tor(r-.05,.07,dk,[0,0,0],[0,0,0],26);b.tor(r-.14,.05,c,[0,0,0],[0,0,0],26);b.cyl(.14,.14,.2,gold,[0,0,0],[Math.PI/2,0,0],12);for(let i=0;i<8;i++){const a=i*Math.PI/4;b.box(.07,r-.15,.07,c,[Math.cos(a+Math.PI/2)*(r-.15)/2,Math.sin(a+Math.PI/2)*(r-.15)/2,0],[0,0,a])}w.add(b.mesh());w.position.set(x,r+.4,z*1.02);T.add(w);wheels.push([w,r])}};
 const L=new B(); L.box(8,.3,1.5,red,[2,1.05,0]); L.box(.25,.5,2.2,red,[6.05,1.05,0]); for(const z of[-.7,.7]){L.cyl(.1,.1,.45,dk,[6.35,1.1,z],[0,0,Math.PI/2]);L.cyl(.26,.26,.09,gold,[6.6,1.1,z],[0,0,Math.PI/2])}
 L.cyl(.92,.92,4.6,gr,[3,2.35,0],[0,0,Math.PI/2],26); for(let i=0;i<5;i++)L.cyl(.95,.95,.13,gold,[.8+i*1.05,2.35,0],[0,0,Math.PI/2],26); L.cyl(.98,.98,.7,dk,[5.4,2.35,0],[0,0,Math.PI/2],26); L.cyl(.75,.75,.08,'#4a4452',[5.78,2.35,0],[0,0,Math.PI/2],24);L.sph(gold,[5.85,2.35,0],[.08,.14,.14]);
 L.lathe([[.24,0],[.26,1.5],[.5,2.05],[.5,2.2],[.36,2.22]],dk,[5.3,3.15,0]); L.tor(.5,.06,gold,[5.3,5.2,0],[Math.PI/2,0,0]); L.lathe([[.42,0],[.42,.45],[.3,.75],[0,.85]],gold,[3.1,3.15,0]); L.cyl(.12,.16,.7,gold,[1.6,3.5,0]);L.sph(gold,[1.6,3.9,0],.17);
 L.box(1.1,2.0,1.9,gd,[.55,2.3,0]); L.box(1.12,.1,1.95,gold,[.55,3.3,0]); L.box(2.1,.14,2.3,'#8a5a3a',[-1,1.2,0]); for(const z of[-1.1,1.1]){for(const x of[-1.9,-.1])L.cyl(.04,.04,1.05,gold,[x,1.75,z]);L.cyl(.04,.04,1.85,gold,[-1,2.25,z],[0,0,Math.PI/2]);L.cyl(.035,.035,1.85,gold,[-1,1.75,z],[0,0,Math.PI/2])}
 L.box(.5,.55,.5,'#ffe28a',[6.1,1.75,0]);L.cyl(.2,.2,.1,'#fffbe0',[6.38,1.75,0],[0,0,Math.PI/2]);
 for(const z of[-1.05,1.05]){L.box(1.3,.5,.4,dk,[5,1.1,z]);L.cyl(.05,.05,3,'#d5dbe4',[3.4,1.3,z*1.1],[0,0,Math.PI/2]);L.tor(1.2,.07,gd,[2.4,1.5,z],[0,0,0],30)}
 // tender
 L.box(2.6,1.15,2,gr,[-3.4,1.85,0]); L.box(2.65,.1,2.06,gold,[-3.4,2.4,0]);L.box(2.65,.1,2.06,gold,[-3.4,1.4,0]);L.box(2.8,.25,1.7,red,[-3.4,1.15,0]); for(let i=0;i<24;i++)L.add(new THREE.DodecahedronGeometry(.26),'#2c2830',[-4.4+(i%8)*.29,2.5+(i%3)*.08,-.65+((i/8)|0)*.6],[i,i*2,0]);
 // music wagon
 const wg=(c,x0,x1)=>{const w=x1-x0,m=(x0+x1)/2;L.box(w,.3,2.5,c,[m,1.2,0]);L.box(w+.1,.12,2.6,gold,[m,1.38,0]);L.box(w,.25,1.5,dk,[m,.98,0])};
 wg('#b5652f',-12.4,-5); for(const z of[-1.24,1.24]){for(let x=-12.3;x<=-5;x+=1.46)L.cyl(.05,.05,.75,'#fff3dd',[x,1.8,z]);L.cyl(.045,.045,7.3,'#fff3dd',[-8.7,2.18,z],[0,0,Math.PI/2]);for(let k=0;k<19;k++)L.prism([[-.18,0],[.18,0],[0,-.34]],.04,['#e0524a','#fff','#3268b8','#ffcf3a'][k%4],[-12.1+k*.38,2.14,z*1.03])}
 for(const x of[-5.05,-12.35]){L.cyl(.05,.05,3.2,'#fff3dd',[x,2.9,-1.15]);for(let k=0;k<3;k++)L.box(.9,.22,.04,['#d8382f','#fff','#3268b8'][k],[x-.5,4.3-k*.22,-1.15])}
 // coaches
 for(const[x0,c]of[[-19.6,'#ffc83d'],[-27,'#3f8fd0']]){L.box(6.6,.3,2.1,dk,[x0+3.3,1.1,0]);L.box(6.6,1.9,2.3,c,[x0+3.3,2.2,0]);L.box(6.7,.14,2.4,'#fff3dd',[x0+3.3,2.1,0]);L.add(new THREE.CylinderGeometry(1.35,1.35,6.9,16,1,false,0,Math.PI),'#8c2f3c',[x0+3.3,3.12,0],[Math.PI/2*0,0,Math.PI/2],[.45,1,1]);for(let i=0;i<4;i++)for(const z of[-1.17,1.17]){L.box(1.05,.95,.05,'#fff3dd',[x0+.95+i*1.57,2.66,z]);L.box(.85,.75,.09,'#8fd0ea',[x0+.95+i*1.57,2.66,z])}}
 T.add(L.mesh()); wheel(.9,.5,red);wheel(2.4,1.05,red);wheel(4.9,.55,red); for(const x of[-2.6,-4.2,-6.3,-11,-14.2,-18.4,-21.6,-25.8])wheel(x,.48,'#c9402f');
 const rods=[];for(const z of[-1.0,1.0]){const r=new B().cap(.06,2.3,'#e6ebf2',[1.2,0,0],[0,0,Math.PI/2]).mesh();T.add(r);rods.push([r,z])}
 const sn=new B();sn.sph('#fff',[3,3.2,0],[2.3,.22,.7]);sn.sph('#fff',[-3.4,2.65,0],[1.2,.25,.85]);sn.box(7.2,.1,.5,'#fff',[-8.7,1.47,-.9]);sn.sph('#fff',[-16.3,3.75,0],[3.3,.22,1]);sn.tor(.46,.12,'#fff',[5.3,5.35,0],[Math.PI/2,0,0]);for(let i=0;i<14;i++)sn.cone(.06,.3+.2*(i%3),'#bfeaff',[-12+i*.52,1.0-.1*(i%3),1.3],[Math.PI,0,0],6);T.snow=sn.mesh();T.add(T.snow);
 T.drive=x=>{T.position.x=x;for(const[w,r]of wheels)w.rotation.z=-x/r;const a=-x/1.05;for(const[r,z]of rods)r.position.set(2.4+Math.cos(a)*.55,1.45+Math.sin(a)*.55,z*1.16)};T.drive(0);return T}
// ---------- modern
export function modern(){const S=new THREE.Group(),b=new B(),n=new B(); n.box(700,.2,300,'#8fce5c',[0,-.2,0]);n.box(700,.06,11,'#4a4f5e',[0,-.06,0]);for(const z of[-5,5])n.box(700,.03,.18,'#fff',[0,-.02,z]);for(let x=-200;x<200;x+=6)n.box(3,.03,.2,'#ffe14d',[x,-.02,0]);n.box(700,.1,2.4,'#d9d2c4',[0,-.04,7.2]);n.box(700,.1,2.4,'#d9d2c4',[0,-.04,-7.2]);
 for(let x=-120;x<120;x+=3){for(const z of[-5.8]){b.box(.14,.8,.14,'#c9d2dd',[x,.4,z])}}b.box(240,.32,.1,'#e8eef5',[0,.75,-5.75]);
 const P=PAL.june;for(let x=-120;x<120;x+=9){tree(b,x+R(-2,2),0,-R(10,14),P,R(.9,1.4));tree(b,x+R(-2,2),0,R(12,17),P,R(.9,1.4))}
 for(let i=0;i<26;i++){const x=-125+i*10,h=R(12,38),c=pick(['#7fb6e0','#f2a65e','#e4e9f2','#f4cf6a','#b9a2e0','#ef8d7f']);for(const s of[-1,1]){const z=s*R(42,58),w=R(6,9);b.box(w,h,7,c,[x,h/2,z]);for(let y=2;y<h-1;y+=2.6)b.box(w*.86,1.1,7.1,'#dff3ff',[x,y,z])}}
 for(const x of[-60,-25,10,45]){mill(S,b,x,-28,.2,P,1.0)}
 const sg=(x,z)=>{b.cyl(.06,.06,2.6,'#aab4c2',[x,1.3,z]);b.cyl(.62,.62,.07,'#fff',[x,2.9,z],[0,0,Math.PI/2+.0],26);b.tor(.56,.09,'#e0302a',[x-.04,2.9,z],[0,Math.PI/2,0])};
 S.add(n.mesh({ink:false,cast:false}),b.mesh()); clouds(S,-150,150,'#fff');
 const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');g.fillStyle='#e0302a';g.beginPath();g.arc(128,128,126,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(128,128,94,0,7);g.fill();g.fillStyle='#17131c';g.font='140px Luckiest';g.textAlign='center';g.fillText('50',128,182);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;for(const[x,z,ry]of[[9,-6.6,.2],[-14,6.6,1.2],[-20,-6.6,1.2]]){const m=new THREE.Mesh(new THREE.CircleGeometry(.7,30),new THREE.MeshBasicMaterial({map:t,side:THREE.DoubleSide}));m.position.set(x,3,z);m.rotation.y=ry;S.add(m);const p=new B();p.cyl(.06,.06,3,'#aab4c2',[x-.06,1.5,z-.08]);S.add(p.mesh())}
 return S}
export function car(col,police){const G=new THREE.Group(),b=new B(),prof=[[-2.3,.35],[2.35,.35],[2.45,.7],[2.2,1.0],[.95,1.15],[-2.2,1.2],[-2.4,.9]];b.prism(prof,1.95,col,[0,0,0]);b.box(4.7,.18,2.0,'#2a2630',[0,.4,0]);
 if(police){b.prism([[-1.5,1.1],[1.1,1.1],[.5,1.85],[-1.1,1.85]],1.7,'#f4f7fb');b.prism([[-1.3,1.2],[.95,1.2],[.45,1.75],[-1.02,1.75]],1.76,'#7fc6e6');b.box(3.6,.28,2.0,'#2356c4',[0,.82,0]);b.box(.5,.2,.6,'#ff3b30',[-.3,1.97,.4]);b.box(.5,.2,.6,'#2f6bff',[-.3,1.97,-.4])}
 else {b.box(2.5,.1,1.6,'#5b2b2b',[-.75,1.2,0]);b.box(.3,.75,1.6,'#8c3a2f',[-2,1.45,0]);b.box(.22,.7,1.5,'#8c3a2f',[-.55,1.4,0]);b.add(new THREE.BoxGeometry(.06,.7,1.7),'#bfe9fb',[.85,1.45,0],[0,0,.5]);b.box(.6,.05,.3,'#fff',[1.6,1.12,0])}
 for(const z of[-.62,.62]){b.sph('#fffbe0',[2.38,.78,z],[.1,.17,.24]);b.box(.08,.2,.4,'#ff3b30',[-2.36,.85,z])} b.box(.1,.22,1.0,'#17131c',[2.42,.5,0]);b.box(.14,.14,2.0,'#e8eef5',[2.44,.36,0]);G.add(b.mesh());
 G.w=[];for(const x of[-1.45,1.45])for(const z of[-.98,.98]){const w=new THREE.Group();w.add(new B().cyl(.42,.42,.26,'#201c26',[0,0,0],[Math.PI/2,0,0],20).cyl(.24,.24,.3,'#e8eef5',[0,0,0],[Math.PI/2,0,0],5).mesh());w.position.set(x,.42,z);G.add(w);G.w.push(w)} return G}
