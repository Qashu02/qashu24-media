import {THREE,clamp,lerp,rnd,B,smoothP,toon2} from './lib.js';
import * as WD from './world2.js';
import {K,sign,R,pick,PI,h1,mat,T as TT} from './kit.js';
const {fbm,ss,landM,tex}=WD;
let M,MUD,LEAF,BARK;
export const A2={};
let GRD,LEAFT,NEEDT,GRT,LITT;
const cards=(w,h,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const leafS=(g,x,y,r,a,c)=>{g.save();g.translate(x,y);g.rotate(a);g.fillStyle=c;g.beginPath();g.moveTo(-r,0);g.quadraticCurveTo(0,-r*.75,r,0);g.quadraticCurveTo(0,r*.75,-r,0);g.fill();g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=1.5;g.beginPath();g.moveTo(-r,0);g.lineTo(r,0);g.stroke();g.restore()};
const oneSide=m=>{m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>',THREE.ShaderChunk.normal_fragment_begin.replace('gl_FrontFacing ? 1.0 : - 1.0','1.0'))};return m};
export function initF(m){M=m;
 GRD=mat(1024,(u,v)=>{const b=TT(u,v,6,6,5,3),s=TT(u,v,34,34,4,9),p=Math.pow(TT(u,v,70,70,3,21),2),cr=ss(.05,0,Math.abs(TT(u,v,9,9,4,33)-.5)),st=ss(.66,.72,TT(u,v,40,40,2,55));const l=.72+.75*(b-.5)+.75*(s-.5)-.30*cr+.25*st;return[245*l,232*l,220*l,clamp(.35+.9*(s-.5)+.6*(b-.5)-.45*cr+.4*st+.2*p),.8+.2*b]},9);GRD.vertexColors=true;
 LEAFT=cards(256,256,(g,w)=>{for(let i=0;i<150;i++){const a=rnd()*6.28,r=Math.sqrt(rnd())*w*.42,l=120+rnd()*135|0;leafS(g,w/2+Math.cos(a)*r,w/2+Math.sin(a)*r,w*(.05+.04*rnd()),rnd()*6.28,`rgb(${l},${l},${l})`)}});
 NEEDT=cards(256,256,(g,w)=>{g.lineCap='round';for(let b=0;b<9;b++){const x0=w*(.1+.1*b);for(let i=0;i<70;i++){const y=w*.04+i/70*w*(.55+.38*Math.sin(b*2.1+1)*.5+.2),l=90+rnd()*150|0;g.strokeStyle=`rgb(${l},${l},${l})`;g.lineWidth=3;g.beginPath();g.moveTo(x0,y);g.lineTo(x0+(rnd()-.5)*w*.17,y+w*.07);g.stroke()}}});
 GRT=cards(256,128,(g,w,h)=>{for(let i=0;i<70;i++){const x=rnd()*w,l=110+rnd()*140|0;g.fillStyle=`rgb(${l},${l},${l})`;const t=x+(rnd()-.5)*50,y=h*(.05+.55*rnd());g.beginPath();g.moveTo(x-4,h);g.quadraticCurveTo(x,h*.6,t,y);g.quadraticCurveTo(x+4,h*.6,x+4,h);g.fill()}});
 LITT=cards(64,64,(g,w)=>leafS(g,w/2,w/2,w*.46,.3,'#fff'));
 MUD=mat(512,(u,v)=>{const b=TT(u,v,6,6,5,13),s=TT(u,v,40,40,4,19);const l=.75+.8*(b-.5)+.7*(s-.5);return[112*l,76*l,54*l,clamp(.4+.9*(s-.5)+.5*(b-.5)),.7+.3*b]},8);LEAF=new THREE.MeshStandardMaterial({color:'#8a5a2a',roughness:1});BARK=mat(512,(u,v)=>{const r=Math.abs(TT(u,v,14,3,4,5)-.5)*2,s=TT(u,v,50,18,4,8);const l=.55+.6*r+.5*(s-.5);return[118*l,88*l,72*l,clamp(.25+.9*r+.3*(s-.5)),.92]},10)}
// ravine along x; flat camps at |x|>60
export const hgt=(x,z)=>{const c=1-ss(55,70,Math.abs(x));const v=c*(ss(7,34,-z)*9.5+ss(9,36,z)*7)+(1-c)*0;const n=fbm(x*.05+3,z*.05+7,4);return v+(n-.45)*(.6+v*.25)*(Math.abs(x)<26&&Math.abs(z)<7?.15:1)};
function ground(S,cx,size,seg){const g=new THREE.PlaneGeometry(size,size,seg,seg);g.rotateX(-PI/2);const p=g.attributes.position,col=[],k=new THREE.Color(),a=new THREE.Color('#4a4340'),b=new THREE.Color('#7d6a4c'),c=new THREE.Color('#5d6a34'),d=new THREE.Color('#b0783c');for(let i=0;i<p.count;i++){const x=p.getX(i)+cx,z=p.getZ(i);const y=hgt(x,z);p.setXYZ(i,x,y,z);const n=fbm(x*.13+1,z*.13+2,5),m=fbm(x*.6,z*.6,3);k.copy(a).lerp(b,ss(.35,.65,n));k.lerp(c,ss(.55,.75,fbm(x*.07+9,z*.07,4))*.6);k.lerp(d,ss(.62,.8,m)*.5);if(Math.abs(x)>62)k.lerp(new THREE.Color('#6f8a3c'),.75*ss(62,72,Math.abs(x)));col.push(k.r,k.g,k.b)}g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.computeVertexNormals();{const u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,p.getX(i)/4.2,p.getZ(i)/4.2)}const m=new THREE.Mesh(g,GRD);m.receiveShadow=true;S.add(m)}

// leafy trees: bark trunk + leaf-card crown with outward normals
const treeG=(pine,sd)=>{const P=[],N=[],U=[],C=[];const v=new THREE.Vector3(),n=new THREE.Vector3(),q=new THREE.Quaternion(),e=new THREE.Euler();const card=(c,s,rot,nn,sh)=>{const cs=[[-1,-1,0,0],[1,-1,1,0],[1,1,1,1],[-1,-1,0,0],[1,1,1,1],[-1,1,0,1]];q.setFromEuler(e.set(...rot));for(const[a,b,x,y]of cs){v.set(a*s[0],b*s[1],0).applyQuaternion(q).add(c);P.push(v.x,v.y,v.z);N.push(nn.x,nn.y,nn.z);U.push(x,y);C.push(sh,sh,sh)}};
 if(pine){for(let l=0;l<9;l++){const y=.7+l*.42,r=1.25*(1-l/9.6),m=9-(l/2|0);for(let i=0;i<m;i++){const a=i/m*6.283+l*.7;n.set(Math.sin(a),.45,Math.cos(a)).normalize();card(new THREE.Vector3(Math.sin(a)*r*.52,y,Math.cos(a)*r*.52),[r*.62,.42],[-.75,a,0,'YXZ'],n,.55+.45*l/9)}}}
 else for(let i=0;i<78;i++){const a=i*2.399+sd,t=1-2*(i+.5)/78,r=Math.sqrt(1-t*t),k=.62+.38*h1(i,sd);n.set(Math.cos(a)*r,t,Math.sin(a)*r);const c=n.clone().multiply(new THREE.Vector3(1.12*k,1.05*k,1.12*k));c.y+=2.35;card(c,[.5,.5],[h1(i,sd+1)*3,h1(i,sd+2)*6.3,h1(i,sd+3)*6.3],n.clone().add(new THREE.Vector3(0,.25,0)).normalize(),.42+.58*k*(.55+.45*(t*.5+.5)))}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));return g};
function forest(S,T){const o=new THREE.Object3D(),col=new THREE.Color();const kinds=[[0,1],[0,5],[1,2]];const LM=oneSide(new THREE.MeshStandardMaterial({map:LEAFT,alphaTest:.5,vertexColors:true,side:THREE.DoubleSide,roughness:.8})),NM=oneSide(new THREE.MeshStandardMaterial({map:NEEDT,alphaTest:.4,vertexColors:true,side:THREE.DoubleSide,roughness:.85}));
 const tg=new THREE.CylinderGeometry(.06,.17,2.6,9);tg.translate(0,1.25,0);const tm=new THREE.InstancedMesh(tg,BARK,T.length);tm.castShadow=tm.receiveShadow=true;
 T.forEach((q,i)=>{o.position.set(q[1],q[2]-.12,q[3]);o.rotation.set(0,i*1.7,0);o.scale.setScalar(q[4]);o.updateMatrix();tm.setMatrixAt(i,o.matrix)});tm.frustumCulled=false;S.add(tm);
 kinds.forEach(([pine,sd],k)=>{const L=T.filter((q,i)=>k===2?q[0]===2:q[0]!==2&&i%2===k);const m=new THREE.InstancedMesh(treeG(pine,sd),pine?NM:LM,L.length);L.forEach((q,i)=>{o.position.set(q[1],q[2]-.12,q[3]);o.rotation.set(0,i*1.7,0);o.scale.setScalar(q[4]);o.updateMatrix();m.setMatrixAt(i,o.matrix);col.set(pine?pick(['#1f5a4c','#2a6a50','#1c4f52']):q[0]===3?pick(['#ff8a24','#f2641c','#ffae34','#d8431f']):pick(['#7f9a2e','#c79a2a','#5a8434','#e0862a']));m.setColorAt(i,col)});m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.userData.noAO=1;S.add(m)})}
function grass(S,n){const g=new THREE.BufferGeometry(),P=[],N=[],U=[];for(const a of[0,1.05,2.1])for(const[x,y]of[[-1,0],[1,0],[1,1],[-1,0],[1,1],[-1,1]]){P.push(Math.cos(a)*x*.5,y*.42,Math.sin(a)*x*.5);N.push(0,1,0);U.push((x+1)/2,y)}g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));const m=new THREE.InstancedMesh(g,oneSide(new THREE.MeshStandardMaterial({map:GRT,alphaTest:.45,side:THREE.DoubleSide,roughness:.9})),n),o=new THREE.Object3D(),c=new THREE.Color();for(let i=0;i<n;i++){const z0=i%5;let x,z;if(z0<2){x=R(-32,32);z=R(-17,15)}else{x=(z0%2?1:-1)*R(66,114);z=R(-26,24)}const y=hgt(x,z);o.position.set(x,y-.03,z);o.rotation.set(0,R(0,6),0);o.scale.setScalar(R(.5,1.25));o.updateMatrix();m.setMatrixAt(i,o.matrix);m.setColorAt(i,c.set(z0<2?pick(['#8a6a2c','#6d7a30','#a0702c']):pick(['#4f7a2c','#6d8a30','#8f9a3a','#3f6a34'])))}m.receiveShadow=true;m.frustumCulled=false;m.userData.noAO=1;S.add(m)}
function mountains(S){const NA=420,NT=30,p=[],col=[],ix=[],k=new THREE.Color();for(let i=0;i<=NA;i++){const a=i/NA*PI*2,cx=Math.cos(a)*5+20,cz=Math.sin(a)*5+20;const H=26+105*Math.pow(fbm(cx*1.3,cz*1.3,3)*1.25,2.2);for(let j=0;j<NT;j++){const t=j/(NT-1),r=290+t*150,rd=1-Math.abs(2*fbm(cx*7+t*1.6,cz*7+t*1.1,5)-1);const y=H*t*(.62+.55*rd*rd)-6;p.push(Math.sin(a)*r,y,Math.cos(a)*r);k.set('#33406e').lerp(new THREE.Color('#5d5a86'),rd*.8);if(y>H*.62)k.lerp(new THREE.Color('#e8dbe6'),ss(.5,.75,rd));col.push(k.r,k.g,k.b);if(i<NA&&j<NT-1){const A=i*NT+j,C=A+NT;ix.push(A,C,A+1,A+1,C,C+1)}}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.setIndex(ix);g.computeVertexNormals();const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({vertexColors:true,roughness:1,side:THREE.DoubleSide}));S.add(m)}
function village(k,x,z,s=1){const y=hgt(x,z)-.6;const bx=(w,h,d,m,X,Y,Z,r)=>k.box(w*s,h*s,d*s,m,[x+X*s,y+Y*s,z+Z*s],r||[0,0,0],2);bx(3.4,11,3.4,M.rock,0,5.5,0);k.cyl(.01,2.7*s,6*s,M.dark,[x,y+13.6*s,z],[0,PI/4,0],4);bx(5,5.4,9,M.rock,-5,2.7,-1);k.ext([[-2.9*s,0],[2.9*s,0],[0,2.6*s]],9.4*s,M.redp2,[x-5*s,y+5.3*s,z-s],[0,0,0],.02,2);for(const q of[3,6.5,9])bx(.8,1.5,.1,M.glow,0,q,1.75);for(const q of[-6,-4])bx(.7,1.6,.1,M.glow,q,2.6,3.55);
 for(const[X,Z,w]of[[6,1,3.6],[11,-2,4.2],[-13,0,4],[16,1,3.4]]){bx(w,3.2,4,M.plaster2,X,1.6,Z);k.ext([[-w*.6*s,0],[w*.6*s,0],[0,1.9*s]],4.4*s,M.redp2,[x+X*s,y+3.15*s,z+Z*s],[0,0,0],.02,2);bx(.8,1,.1,M.glow,X-.8,1.7,Z+2.03);bx(.8,1,.1,M.glow,X+.8,1.7,Z+2.03)}}
export function front(){const S=new THREE.Group(),k=new K(),b=new B();
 ground(S,0,420,260);
 // trees: autumn Argonne; keep clearings at ravine centre and the camps
 const T=[];for(let i=0;i<820;i++){const x=R(-150,150),z=R(-120,120);if(z<-30&&z>-52&&(Math.abs(x+7)<19||Math.abs(x+96)<22||Math.abs(x-96)<18))continue;if(Math.abs(x)<24&&Math.abs(z)<6.5)continue;if(Math.abs(x)>58&&Math.abs(z)<26)continue;if(Math.abs(x)<10&&Math.abs(z)<9)continue;if(z<-8&&z>-27&&Math.abs(x-2)<7)continue;if([[-4,-22],[2,-24],[7,-21]].some(([a,c])=>Math.hypot(x-a,z-c)<3))continue;const t=pick([0,1,2,3,3,0,2]);T.push([t,x,hgt(x,z),z,R(1.5,2.6)])}
 forest(S,T);grass(S,5200);mountains(S);
 M.redp2=M.red;M.plaster2=mat(512,(u,v)=>{const n=TT(u,v,5,5,5,3),f=TT(u,v,60,60,3,5),c=ss(.03,0,Math.abs(TT(u,v,6,6,4,9)-.5));const l=.85+.4*(n-.5)+.2*(f-.5)-.35*c;return[226*l,192*l,148*l,.5+.4*(f-.5)-.4*c,.9]},4);village(k,-7,-41,.9);village(k,-96,-34,1);village(k,96,-36,.8);
 // shelled trunks + logs + stumps in the ravine
 for(let i=0;i<70;i++){const x=R(-34,34),z=R(-14,14);if(Math.abs(x)<5&&Math.abs(z)<4)continue;if(Math.abs(x)<13&&z>-2.5)continue;if(z<-8&&Math.abs(x-2)<5)continue;const y=hgt(x,z),h=R(2,7);k.cyl(R(.12,.2),R(.18,.3),h,BARK,[x,y+h/2-.1,z],[R(-.08,.08),0,R(-.08,.08)],9);if(h1(i,3)>.5)k.cyl(.06,.1,R(.8,1.6),BARK,[x+.3,y+h*.8,z],[0,0,R(.6,1.1)],7)}
 for(let i=0;i<30;i++){const x=R(-28,28),z=R(-9,9);if(Math.abs(x)<4&&Math.abs(z)<3)continue;if(Math.abs(x)<13&&z>-2.5)continue;const y=hgt(x,z);k.cyl(R(.15,.24),R(.15,.24),R(2,5),BARK,[x,y+.15,z],[PI/2,R(0,PI),0],10)}
 // foxholes (mud rings) and sandbags around the soldiers' line
 const FH=[[-7,1.5],[7,1.2],[-10.5,-.5],[10.5,-.2],[-14,1.8],[14,1.6],[-6.4,-5],[6.4,-5]];for(let r=0;r<3;r++)for(let x=-9+(r%2)*.33;x<9;x+=.66){if(r==2&&h1(x,5)>.72)continue;const z=-3.7+.25*Math.sin(x*.7);k.sph(M.canvas,[x,hgt(x,z)+.13+r*.23,z],[.37,.15,.24],[0,.12*Math.sin(x*9),0],14)}A2.fh=FH;
 for(const[x,z]of FH){const y=hgt(x,z);k.tor(1.05,.32,MUD,[x,y+.02,z-.0],[PI/2,0,0],22);for(let j=0;j<7;j++){const a=-PI*.15-j*.42;k.sph(M.canvas,[x+Math.cos(a)*1.25,y+.22,z+Math.sin(a)*1.25-.0],[.34,.16,.22],[0,-a,0],12)}}
 // barbed wire + posts along the north edge
 for(let x=-22;x<22;x+=2.4){const z=-7.5+Math.sin(x)*.4,y=hgt(x,z);k.cyl(.04,.05,1.3,M.dark,[x,y+.55,z],[.1,0,.06],6);k.tube([[x,y+.9,z],[x+.6,y+.6,z+.2],[x+1.2,y+.95,z-.1],[x+1.8,y+.55,z+.15],[x+2.4,y+.9,z]],.012,M.steel,24,4);k.tube([[x,y+.45,z],[x+.8,y+.3,z+.1],[x+1.6,y+.5,z-.1],[x+2.4,y+.4,z]],.012,M.steel,20,4)}
 // crates, rifles, helmets, a stretcher
 for(let i=0;i<10;i++){const x=pick([-1,1])*R(4,18),z=R(-3,5),y=hgt(x,z);k.box(.7,.5,.5,M.wood,[x,y+.24,z],[0,R(0,PI),0],1.2)}
 for(let i=0;i<14;i++){const x=R(-15,15),z=R(-4,5.5);if(Math.abs(x)<4)continue;const y=hgt(x,z);k.sph(M.olive,[x,y+.06,z],[.3,.12,.3],[0,0,0],14)}
 for(let i=0;i<10;i++){const x=R(-13,13),z=R(-4,4.5),y=hgt(x,z);k.cyl(.025,.025,1.4,M.dark,[x,y+.05,z],[PI/2,R(0,PI),0],6)}
 for(const[x,z]of[[-1.5,-3.1],[2.2,-3.15],[-5.2,-3],[5.4,-3]]){const y=hgt(x,z);k.cyl(.04,.05,1.9,M.dark,[x,y+.95,z],[0,0,.04],7);k.box(.5,.05,.05,M.dark,[x+.2,y+1.85,z]);k.box(.2,.04,.2,M.black,[x+.42,y+1.78,z]);k.cyl(.075,.085,.24,M.glow,[x+.42,y+1.63,z],[0,0,0],12);k.box(.2,.04,.2,M.black,[x+.42,y+1.49,z])}
 // rocks
 for(let i=0;i<60;i++){const x=R(-40,40),z=R(-20,20),y=hgt(x,z);WD.rock(b,[x,y,z],R(.2,.7),pick(['#8a7c6c','#6f6458','#9a8a74']),i)}
 // fallen leaves near the lens (instanced flat bits)
 {const g=new THREE.PlaneGeometry(.17,.17);g.rotateX(-PI/2);const n=4000,m=new THREE.InstancedMesh(g,new THREE.MeshStandardMaterial({map:LITT,alphaTest:.5,roughness:.8,side:THREE.DoubleSide}),n),o=new THREE.Object3D(),c=new THREE.Color();for(let i=0;i<n;i++){const x=R(-26,26),z=R(-9,9);o.position.set(x,hgt(x,z)+.03,z);o.rotation.set(R(-.3,.3),R(0,7),R(-.3,.3));o.scale.setScalar(R(.7,1.6));o.updateMatrix();m.setMatrixAt(i,o.matrix);m.setColorAt(i,c.set(pick(['#c8742a','#9a4a22','#e0a040','#7a5a2a','#b85a2a'])))}m.receiveShadow=true;S.add(m)}
 // --- artillery battery (x 90)
 A2.guns=[];for(let i=0;i<3;i++){const g=howitzer();g.position.set(84+i*7,0,-4+i*1.5);g.rotation.y=-PI*.5;S.add(g);A2.guns.push(g)}
 for(let i=0;i<16;i++){k.cyl(.11,.11,.6,M.brass,[80+(i%4)*.28,.3,5+((i/4)|0)*.28],[0,0,0],12);k.sph(M.steel,[80+(i%4)*.28,.66,5+((i/4)|0)*.28],[.11,.16,.11],[0,0,0],10)}
 for(let i=0;i<8;i++)k.box(.9,.55,.6,M.olive,[78+(i%3)*1.0,.28+((i/3)|0)*.56,8.5],[0,.1*i,0],1.2);
 tent(k,[100,0,6],1.4,0);tent(k,[74,0,-8],1.2,.4);
 // camo net on poles over the middle gun
 {const g=new THREE.PlaneGeometry(9,7,30,24),p=g.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,-.4*Math.sin(p.getX(i)*.8)*Math.cos(p.getY(i)*.9)-.6*(1-Math.abs(p.getX(i))/4.5));g.rotateX(-PI/2);g.computeVertexNormals();const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:'#6a6a3a',roughness:1,side:THREE.DoubleSide,transparent:true,opacity:.92}));m.position.set(91,3.9,-2.5);S.add(m);for(const[x,z]of[[87,-6],[95,-6],[87,1],[95,1]])k.cyl(.06,.06,3.6,M.wood,[x,1.8,z],[0,0,0],6)}
 // --- pigeon camp (x -90): mobile loft, medic tent, fence, flag
 {const L=loft();L.position.set(-90,0,-3);S.add(L);A2.loft=L}
 tent(k,[-100,0,4],1.6,.2,1);tent(k,[-80,0,-9],1.2,-.3);
 for(let x=-104;x<-76;x+=2.2){k.cyl(.05,.06,1.1,M.wood,[x,.5,12],[0,0,0],6);k.box(2.3,.08,.05,M.wood,[x+1.1,.85,12]);k.box(2.3,.08,.05,M.wood,[x+1.1,.45,12])}
 for(let i=0;i<8;i++)k.box(.8,.5,.6,M.wood,[-84+i*.9,.25,8.5],[0,.2*i,0],1.2);
 k.cyl(.05,.05,7,M.white,[-96,3.5,-6],[0,0,0],8);A2.flagP=[-96,6.6,-6];
 // medic table inside the open tent front
 k.box(2.2,.08,1.1,M.wood,[-100,1.0,8.0],[0,0,0],1.2);for(const s of[-1,1])for(const q of[-1,1])k.box(.08,1,.08,M.wood,[-100+s*1,.5,8.0+q*.45]);k.box(.6,.02,.4,M.paper,[-99.3,1.05,7.9]);
 S.add(k.build());S.add(b.mesh());return S}
export function tent(k,p,s,ry,cross){const[x,y,z]=p,c=Math.cos(ry),n=Math.sin(ry);const P=(X,Y,Z)=>[x+(X*c+Z*n)*s,y+Y*s,z+(-X*n+Z*c)*s];k.ext([[-1.6,0],[1.6,0],[0,2.1]],3.6,M.canvas,P(0,0,0),[0,ry,0],.02,2);k.cyl(.04,.04,2.4,M.wood,P(0,1.1,1.9),[0,0,0],6);if(cross){const q=sign(.8,.8,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#d0312a';g.fillRect(w*.38,h*.12,w*.24,h*.76);g.fillRect(w*.12,h*.38,w*.76,h*.24)},{tr:false});}}
export function howitzer(){const G=new THREE.Group(),k=new K();
 for(const s of[-1,1]){k.tor(.62,.07,M.dark,[s*.9,.65,0],[0,PI/2,0],24);for(let i=0;i<12;i++)k.box(.04,1.2,.06,M.dark,[s*.9,.65,0],[i*PI/12,0,0]);k.cyl(.1,.1,.2,M.steel,[s*.9,.65,0],[0,0,PI/2],12)}
 k.cyl(.07,.07,1.9,M.steel,[0,.65,0],[0,0,PI/2],10);k.box(1.5,1.1,.05,M.olive,[0,1.25,.25],[-.08,0,0],1.2);
 k.cyl(.12,.15,2.6,M.olive,[0,1.25,1.3],[PI/2-.32,0,0],18);k.cyl(.17,.17,.9,M.olive,[0,1.05,.4],[PI/2-.32,0,0],18);
 k.box(.25,.2,3.0,M.olive,[0,.45,-1.5],[.14,0,0],1.2);k.box(.6,.12,.3,M.dark,[0,.08,-2.9]);
 G.add(k.build());G.muzzle=[0,1.65,2.55];return G}
export function loft(){const G=new THREE.Group(),k=new K();
 k.box(5.2,2.4,2.5,M.white,[0,2.2,0],[0,0,0],1.6);k.box(5.4,.14,2.7,M.dark,[0,1.0,0]);
 k.ext([[-1.45,0],[1.45,0],[0,1.0]],5.5,M.redp,[0,3.4,0],[0,PI/2,0],.02,2);
 for(const x of[-1.8,1.8])for(const z of[-1,1]){k.tor(.42,.06,M.dark,[x,.45,z*1.3],[0,0,0],20);for(let i=0;i<8;i++)k.box(.04,.8,.04,M.dark,[x,.45,z*1.3],[0,0,i*PI/8])}
 for(let i=0;i<4;i++){const x=-1.9+i*1.25;k.box(.9,.7,.04,M.dark,[x,2.5,1.27]);for(let j=0;j<5;j++)k.box(.02,.7,.05,M.steel,[x-.36+j*.18,2.5,1.29])}
 k.box(5.0,.06,.6,M.wood,[0,1.95,1.52]);k.box(.5,1.6,.05,M.dark,[2.2,1.95,1.26]);
 G.add(k.build());const s=sign(2.8,.5,(g,w,h)=>{g.fillStyle='#1f3a6a';g.fillRect(0,0,w,h);g.fillStyle='#fff';g.font=`${h*.62}px Luckiest`;g.textAlign='center';g.fillText('PIGEON LOFT',w/2,h*.75)},{tr:false});s.position.set(-.4,3.15,1.28);G.add(s);return G}
// ---- pigeon (grey rock dove with green-purple neck)
export function pigeon(o={}){const G=new THREE.Group(),b=new B(),PIq=Math.PI;
 b.lathe(smoothP([[0,-.44],[.06,-.38],[.125,-.2],[.182,0],[.18,.14],[.128,.28],[.09,.36],[.1,.42],[.106,.475],[.075,.545],[0,.575]],26),'#ffffff',[0,0,0],[PIq/2,0,0],[1,1.05,.95]);
 b.lathe([[0,0],[.024,0],[.016,.07],[0,.1]],'#2a2628',[0,-.0,.575],[PIq/2+.15,0,0],[.9,1,1]);b.sph('#e8e2d8',[0,.025,.565],[.022,.016,.02]);
 for(const s of[-1,1]){b.sph('#ece6da',[s*.082,.03,.488],[.022,.038,.038],[0,0,0],16);b.sph('#f07a1e',[s*.090,.031,.490],[.020,.031,.031],[0,0,0],16);b.sph('#120d0c',[s*.099,.032,.492],[.014,.019,.019],[0,0,0],14);b.sph('#fefefd',[s*.109,.041,.500],[.006,.007,.007],[0,0,0],8)}
 if(o.band)b.tor(.17,.03,'#f4f0e6',[0,-.02,.05],[0,0,0]);
 {const p=[],ix=[];for(let i=0;i<=8;i++){const a=(i/8-.5)*.9;p.push(Math.sin(a)*.1,0,-.42,Math.sin(a)*.24,-.02,-.42-Math.cos(a)*.28)}for(let i=0;i<8;i++){const A=i*2;ix.push(A,A+1,A+2,A+1,A+3,A+2)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setIndex(ix);g.computeVertexNormals();b.add(g,'#5a5e68')}
 // legs: pink; left can be wooden or missing
 const b2=b,LG=new B();const leg=(s,c)=>{const b=LG;b.cyl(.012,.012,.16,c,[s*.06,-.2,-.02],[0,0,0],8);for(const a of[-.5,0,.5])b.cyl(.008,.006,.08,c,[s*.06+Math.sin(a)*.03,-.28,.02+Math.cos(a)*.03],[PIq/2,a,0],6)};
 leg(1,'#d8746a');if(o.wood)LG.cyl(.016,.012,.17,'#a8683f',[-.06,-.2,-.02],[0,0,0],8);else if(!o.oneleg)leg(-1,'#d8746a');
 if(o.can)LG.cyl(.025,.025,.06,'#c8ccd2',[.06,-.18,-.02],[0,0,0],10);
 const m=b.mesh({ds:true}),ge=m.children[0].geometry,P=ge.attributes.position,C=ge.attributes.color,k=new THREE.Color();
 for(let i=0;i<P.count;i++){if(C.getX(i)>.99&&C.getY(i)>.99&&C.getZ(i)>.99){const z=P.getZ(i),y=P.getY(i);if(z>.4)k.set('#6e7886');else if(z>.24)k.set(y>0?'#4f8a72':'#7a5a8e').lerp(new THREE.Color('#5a7f80'),.4+.3*Math.sin(P.getX(i)*30));else if(z>.05&&y<0)k.set('#8a8698');else k.set('#a3abb6');if(z<-.3)k.set('#7f8794');C.setXYZ(i,k.r,k.g,k.b)}}C.needsUpdate=true;
 G.add(m);G.lg=LG.mesh();G.add(G.lg);G.w=[];G.w2=[];
 const wing=(s,x0,L,c0,c1,tip,sw)=>{const N=tip?30:16,Mm=6,p=[],cc=[],ix=[],k=new THREE.Color(),A=new THREE.Color('#a3abb6'),K2=new THREE.Color('#2a2c33'),Bn=new THREE.Color('#3a3d46');for(let i=0;i<=N;i++){const t=i/N,ch=lerp(c0,c1,t)*(tip?Math.sqrt(Math.max(.02,1-Math.pow(t,3)))*(1-.13*Math.abs(Math.sin(t*PIq*5))):1);for(let j=0;j<=Mm;j++){const v=j/Mm;p.push(s*(x0+L*t),.03*Math.sin(v*PIq)*(1-t*.5),.12-ch*v+sw(t));k.copy(A);if(!tip&&(Math.abs(v-.55)<.07||Math.abs(v-.78)<.07))k.copy(Bn);if(tip&&t>.45)k.lerp(K2,ss(.45,.7,t));cc.push(k.r,k.g,k.b)}}for(let i=0;i<N;i++)for(let j=0;j<Mm;j++){const a=i*(Mm+1)+j,c=a+Mm+1;ix.push(a,c,a+1,a+1,c,c+1)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(cc,3));g.setIndex(ix);g.computeVertexNormals();const mm=new THREE.Mesh(g,toon2);mm.castShadow=true;return mm};
 for(const s of[-1,1]){const A=new THREE.Group();A.position.set(s*.08,.06,.1);A.add(wing(s,0,.34,.3,.28,0,t=>t*.06));const T=new THREE.Group();T.position.set(s*.325,.004,.06);T.add(wing(s,0,.42,.28,.1,1,t=>-.22*t*t));A.add(T);G.add(A);G.w.push([A,s]);G.w2.push([T,s])}
 // flap(ph,amp) ph in radians; fold=1 folds wings on the back
 G.flap=(ph,amp=1,fold=0)=>{for(const[A,s]of G.w){A.rotation.set(0,s*fold*1.5,s*(amp*.9*Math.sin(ph))-s*fold*.32);A.scale.setScalar(1-.28*fold);}for(const[T,s]of G.w2){T.rotation.set(0,s*fold*.12,s*amp*.55*Math.sin(ph-.6))}};
 G.flap(0,0,1);return G}
