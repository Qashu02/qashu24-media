 M=initM();TW.initT(M);TW.makeFlag();RW_.initR(M);GA.initG(M);MD.initMD(M);PJ.initP(M);JT.initJ(M);ST={hi:JT.high(),fld:JT.field(),mee:PJ.meet(),rep:JT.hall7(0),mus:JT.hall7(1)};for(const s of Object.values(ST)){s.visible=false;sc.add(s)}
 const mk=(n,o)=>{const g=makeChar(o);g.visible=false;sc.add(g);ch[n]=g;return g};
 const FS={coat:'#6f7a4a',pants:'#6f7a4a',collar:'#4f5a34',btn:'#c8ccb0',cuff:'#4f5a34',shoe:'#2a2420',hat:'jet'};mk('gar',{...FS,hair:'#7a4a2a',skin:'#f3bb98',off:5,iris:'#3f7fb0'});mk('wng',{...FS,hatC:'#d0452c',coat:'#4f6a8a',pants:'#4f6a8a',collar:'#33485f',cuff:'#33485f',hair:'#2a1c16',stache:1,skin:'#dfa076',off:23,iris:'#6b4423'});mk('gr2',{coat:'#6f7a4a',pants:'#6f7a4a',collar:'#4f5a34',btn:'#c8ccb0',cuff:'#4f5a34',shoe:'#2a2420',hr:1,hair:'#8a7a6a',skin:'#f3bb98',off:5,iris:'#3f7fb0'});
 mk('shf',{coat:'#a8784a',pants:'#5a4632',collar:'#f2e4c4',belt:'#3a281c',btn:'#f5c542',cuff:'#a8784a',hat:'slouch',hatC:'#8a5a34',hatB:'#4a2f1e',stache:1,hair:'#6a4426',skin:'#f0a888',off:41,iris:'#4f7f4a',shoe:'#4a2f1e'});
 mk('ofr',{coat:'#4a5f86',pants:'#3a4a6a',collar:'#cfe0f0',tie:'#23304a',btn:'#e8e8f0',mil:1,medals:1,hat:'police',hatC:'#4a5f86',stache:1,stacheC:'#d8d2c6',hair:'#cfcac2',skin:'#eeb08c',cuff:'#4a5f86',off:61,iris:'#3f7fb0'});
 const MC={coat:'#d8842a',pants:'#d8842a',collar:'#f2e4c4',btn:'#fff',cuff:'#d8842a',hat:'cap'};mk('m1',{...MC,hatC:'#3a5a7a',hair:'#1f1512',skin:'#a8693f',off:37});mk('m2',{...MC,hatC:'#b8302a',hair:'#c8843a',beard:1,skin:'#f5c0a0',off:71});
 mk('v1',{hr:2,lady:1,coat:'#8a4ab0',trim:'#fff',hair:'#e0b45a',skin:'#f8caa8',off:31,cuff:'#fff'});mk('v2',{hr:1,coat:'#3a9a7a',pants:'#3a4a6a',collar:'#fff',btn:'#fff',hair:'#2a1c16',glasses:1,skin:'#dfa076',cuff:'#3a9a7a',off:19});mk('v3',{hr:1,coat:'#e0452c',pants:'#3a4a6a',collar:'#fff',btn:'#fff',hair:'#d8662a',skin:'#f8c6a4',cuff:'#e0452c',off:53});ch.v3.scale.setScalar(.68);
 {const g=JT.makeCow();g.visible=false;sc.add(g);ch.cow=g}
 const prop=(n,g)=>{g.visible=false;sc.add(g);P[n]=g;return g};
 {const im=new THREE.InstancedMesh(new THREE.CylinderGeometry(.02,.02,1,8),new THREE.MeshStandardMaterial({color:'#d8c49a',roughness:.9}),48);im.frustumCulled=false;im.castShadow=true;prop('RP',im)}
 for(let i=0;i<3;i++)prop('jt'+i,JT.jet()).rotation.order='YZX';prop('jtg',JT.jet({gear:1})).rotation.order='YZX';prop('rop',JT.ropes7());prop('plq',JT.plaq());prop('alt',JT.alti(['35,000 FT','25,000 FT','15,000 FT']));prop('piz',JT.pizza());prop('clk',JT.clockS());prop('pho',JT.phone());prop('hnd',JT.handset());prop('mdr',PJ.mdoor());for(let i=0;i<3;i++)prop('gu'+i,WD.gull());
 {const g=RU.chute('#f7f3ea','#e0702c',2.2,4.4,.44);prop('cht',g)}
 {const k=new K();k.box(.16,.95,.42,M.olive,[0,.42,0],[0,0,.16]);k.box(.44,.14,.42,M.olive,[.22,.06,0]);k.box(.18,.2,.34,M.redp,[-.05,.95,0],[0,0,.16]);prop('sea',k.build())}
 {const k=new K(),c=new THREE.MeshStandardMaterial({color:'#d9855a',roughness:.7}),w=new THREE.MeshStandardMaterial({color:'#fbf3e6',roughness:.8});for(const r of[-1,1]){k.box(1.7,.05,.5,c,[0,0,0],[0,r*.6,0]);}k.box(.5,.07,.5,w,[0,0,0],[0,.6,0]);prop('bnd',k.build())}
 {const k=new K();k.cyl(.035,.04,.6,M.wood,[0,0,0]);k.box(.34,.16,.16,M.steel,[0,.32,0]);prop('ham',k.build())}
 {const k=new K();for(const s of[-1,1]){k.box(.09,3.4,.12,M.steel,[s*.32,1.7,0])}for(let i=0;i<9;i++)k.box(.6,.05,.09,M.steel,[0,.3+i*.36,0]);prop('lad',k.build())}
 {const k=new K();k.sph(M.snow,[0,0,0],[.30,.13,.28]);k.sph(M.snow,[.05,.08,.02],[.18,.1,.17]);for(let i=0;i<4;i++)prop('scp'+i,i?k.build():k.build())}
 {const k=new K();for(const s of[-1,1])for(const z of[-1.6,1.6]){k.box(.16,1.25,.16,M.yel||M.brass,[z,.62,s*.5]);k.box(.16,1.25,.16,M.yel||M.brass,[z+.5,.62,s*.5],[0,0,.35])}for(const z of[-1.6,1.6])k.box(.3,.12,1.6,M.black,[z,1.28,0]);prop('jck',k.build())}
 prop('bdg',JT.badge5());prop('cr7',(()=>{const k=new K();k.box(1.1,.55,.8,M.wood,[0,.27,0],[0,0,0],1.4);for(const s of[-1,1])k.box(.09,.58,.86,M.dark,[s*.42,.29,0]);return k.build()})());
 for(let i=0;i<5;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(1,20,14),new THREE.MeshBasicMaterial({color:'#ffd83a'}));m.scale.setScalar(.06);prop('sta'+i,m)}
 deb=[];for(let i=0;i<40;i++){const m=new THREE.Mesh(new THREE.DodecahedronGeometry(.05+.09*h1(i,1),0),M.snow);m.castShadow=true;m.visible=false;sc.add(m);deb.push(m)}
 {const ct=WD.makeCloudTex();for(let i=0;i<9;i++){const m=new THREE.Sprite(new THREE.SpriteMaterial({map:ct[i%5],transparent:true,depthWrite:false,fog:false,toneMapped:false}));prop('cl'+i,m)}}
 HB=[M.grass,M.dirt,M.snow].filter(m=>m.bumpScale).map(m=>[m,m.bumpScale]);
