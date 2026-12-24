 M=initM();TW.initT(M);TW.makeFlag();RW_.initR(M);GA.initG(M);ST={norm:GA.norm(),camp:GA.camp(),rhine:GA.rhine(),home:GA.home()};for(const s of Object.values(ST)){s.visible=false;sc.add(s)}
 const mk=(n,o)=>{const g=makeChar(o);g.visible=false;sc.add(g);ch[n]=g;return g};
 const SO={coat:'#a48a56',pants:'#7c7350',collar:'#8a7444',belt:'#5a4a30',btn:'#d9b24a',cuff:'#a48a56',shoe:'#4a2f1e',hat:'helmet',hatC:'#5a6440'};
 const GI={hair:'#d8662a',skin:'#f8c6a4',off:5,iris:'#3f9a6a'};mk('gin',{...SO,...GI});mk('gn2',{...SO,...GI,hat:'police',hatC:'#8a7444',stache:1,stacheC:'#1f1512'});mk('gn3',{...SO,...GI,hat:'garrison',hatC:'#8a7444',hatB:'#7a6538',glasses:1});
 mk('s2',{...SO,stache:1,hair:'#2a1c16',skin:'#dfa076',off:61,iris:'#6b4423'});mk('s3',{...SO,glasses:1,hair:'#4a2c1c',skin:'#eeb08c',off:37,iris:'#4f9a5a'});mk('s4',{...SO,hair:'#e0b45a',skin:'#f5c0a0',off:23,iris:'#3f7fb0'});
 mk('s5',{...SO,hair:'#1f1512',skin:'#a8693f',off:71,iris:'#4a2c1c'});mk('s6',{...SO,hat:'garrison',hatC:'#8a7444',hatB:'#7a6538',hair:'#6a3a1e',skin:'#eeb08c',off:47});
 mk('art',{...SO,hat:'beret',hatC:'#b8302a',hatB:'#5a1a1a',glasses:1,goat:1,hair:'#4a2c1c',skin:'#eeb08c',off:37,iris:'#4f9a5a'});
 mk('col',{coat:'#8a7444',pants:'#a48a56',collar:'#e8d8b0',tie:'#5a4a30',btn:'#f5c542',belt:'#5a3a22',mil:1,medals:1,hat:'police',hatC:'#8a7444',stache:1,stacheC:'#e8e2d6',hair:'#cfcac2',skin:'#f0a888',cuff:'#8a7444',off:41,iris:'#3f7fb0'});
 mk('fr1',{coat:'#f4efe2',stripe:'#2f4f9a',pants:'#3a4a6a',collar:'#d0312a',hat:'beret',hatC:'#20283f',hatB:'#141a2c',stache:1,hair:'#2a1c16',skin:'#f0b490',cuff:'#f4efe2',off:13,iris:'#6b4423'});
 mk('fr2',{coat:'#6a8f5a',pants:'#6a5238',collar:'#f2e4c4',btn:'#f5e0a0',hat:'cap',hatC:'#8a6a44',hair:'#8a4a22',skin:'#f8caa8',cuff:'#f2e4c4',off:53,iris:'#3f7fb0'});
 const EN={coat:'#7d8a86',pants:'#65706c',collar:'#4f5a56',belt:'#2a2420',btn:'#c8ccc4',cuff:'#7d8a86',shoe:'#1f1a18',hat:'helmet',hatC:'#5f6a68'};mk('e1',{...EN,hair:'#e0c070',skin:'#f3bb98',off:19,iris:'#3f7fb0'});mk('e2',{...EN,stache:1,hair:'#6a4a2c',skin:'#eeb08c',off:67,iris:'#6b4423'});
 mk('gcv',{coat:'#4f7fae',pants:'#5a4a3a',collar:'#fff',btn:'#f2e4c4',hr:1,...GI,cuff:'#4f7fae'});mk('wif',{hr:2,lady:1,coat:'#d85a6a',trim:'#fff4e4',hair:'#3a2218',skin:'#f8caa8',off:31,iris:'#4f7f4a',cuff:'#fff4e4'});
 mk('gpa',{coat:'#4f7fae',pants:'#5a4a3a',collar:'#fff',btn:'#f2e4c4',bald:1,side:1,glasses:1,hair:'#f0ece4',skin:'#f3bb98',off:5,iris:'#3f9a6a',cuff:'#4f7fae'});mk('gma',{hr:2,lady:1,coat:'#d85a6a',trim:'#fff4e4',hair:'#e4e0dc',skin:'#f3c0a4',off:31,iris:'#4f7f4a',cuff:'#fff4e4'});
 mk('kid',{hr:1,coat:'#f2b02e',pants:'#3a4a6a',collar:'#fff',btn:'#fff',...GI,cuff:'#f2b02e',off:53});ch.kid.scale.setScalar(.68);
 const prop=(n,g)=>{g.visible=false;sc.add(g);P[n]=g;return g};
 {const im=new THREE.InstancedMesh(new THREE.CylinderGeometry(.03,.03,1,8),new THREE.MeshStandardMaterial({color:'#2a2624',roughness:.7}),48);im.frustumCulled=false;im.castShadow=true;prop('RP',im)}
 for(let i=0;i<4;i++)prop('tk'+i,GA.rtank());{const g=prop('tk4',GA.rtank(2.4));g.long=1}prop('tr0',GA.rtruck());prop('pl0',GA.rplane());for(let i=0;i<2;i++)prop('rt'+i,GA.realTank());
 {const A=[];for(let j=0;j<4;j++)for(let i=0;i<8;i++)if(Math.abs(-28+i*8+(j%2)*3)>7||j>1)A.push([-28+i*8+(j%2)*3,-1.5+j*6.5,PI/2+.12*(h1(i,j)-.5)]);prop('army',GA.army(A))}
 for(let i=0;i<4;i++)prop('pm'+i,GA.pump());prop('bk0',GA.bike('#c8452c'));prop('bk1',GA.bike('#2f7f9a'));for(let i=0;i<2;i++)prop('bn'+i,GA.binoc());prop('eas',GA.easel());prop('spk',GA.speakers());prop('med',GA.medal());prop('bru',GA.brush());prop('pal',GA.palette());prop('swb',GA.swbox());prop('msk',GA.bmask());prop('chr',GA.armchair());prop('nws',GA.news());
 for(let i=0;i<5;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(1,.035,10,60),new THREE.MeshBasicMaterial({color:'#fffbe8',transparent:true,opacity:.6,depthWrite:false}));prop('rg'+i,m)}
 {const k=new K();k.cyl(.075,.055,.14,M.wood,[0,0,0],[PI/2,0,0],24);prop('crk',k.build())}
 for(let i=0;i<3;i++)prop('cr'+i,WJ.shellCrate());
 deb=[];for(let i=0;i<40;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.03,.32,.03),new THREE.MeshStandardMaterial({color:i%3?'#e8c258':'#c99a3a',roughness:1}));m.castShadow=true;m.visible=false;sc.add(m);deb.push(m)}
 HB=[M.grass,M.dirt,M.dust].filter(m=>m.bumpScale).map(m=>[m,m.bumpScale]);
