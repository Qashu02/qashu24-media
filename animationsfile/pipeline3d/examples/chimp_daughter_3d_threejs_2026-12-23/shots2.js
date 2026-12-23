// ---------------- chimp helpers
const sh=(f,t0,a=.06)=>S3(f,shk((f-t0)/30,a));
IN.home=()=>{mood(V(.3,.8,.5).normalize(),'#ffe2b8',3.2,'#fff2dc','#8a6248',1.0,.5,.98,[0,0,-1],11);lamp(0,'#ffc070',9,[0,3.3,-1.2]);lamp(1,'#ffe8c0',10,[-3.4,2.6,-4.6]);lamp(2,'#ffe8c0',8,[3.4,2.6,-4.6])};
IN.night=()=>{ST.home.visible=true;mood(V(.3,.8,.5).normalize(),'#9fb4ff',.7,'#6a7ab8','#3a2a30',.55,.25,1.0,[4.9,0,-3.9],7);lamp(0,'#ffa850',11,[6.2,1.6,-2.4]);lamp(1,'#ffb860',5,[4.9,2.6,-2.6])};
const HOME=()=>{inn('home');DOOR.g.rotation.y=0;sky.visible=true;const U=skyM.uniforms;U.c0.value.set(1.25,1.12,.95);U.c1.value.set(.8,.92,1.05);U.c2.value.set(.38,.6,1.0);U.c3.value.set(.16,.36,.85);U.cl.value.set(1,1,1);U.sr.value=0;U.st.value=0;U.sd.value=V(.5,.5,-.7).normalize()},NIGHT=()=>{DOOR.g.rotation.y=0;ST.home.visible=true;sc.background=new THREE.Color('#1a1412');sc.fog.near=400;sc.fog.far=900;IN.night()};
const KD={f:0,sit:1,open:.72,brow:.2,mouth:0,l:[-.2,1.05,.55],r:[.2,1.05,.55]};
const GU=(f,o={},x=-.55,y=.65,z=-2.5,ry=0)=>put('gua',x,y,z,ry,{...KD,f,...o});
const DO=(f,o={},x=.55,y=.65,z=-2.5,ry=0)=>put('don',x,y,z,ry,{...KD,f:f+20,open:.82,...o});
const KE=(f,o={},x=-2.5,z=-1.9,ry=.9)=>put('kel',x,0,z,ry,{f,open:.75,brow:.2,l:'down',r:'hip',...o});
const LU=(f,o={},x=2.5,z=-1.9,ry=-.9)=>put('lu',x,0,z,ry,{f:f+9,open:.75,brow:.2,l:'hip',r:'down',...o});
const TK=[885,897,909];
const ticks=(f,bx=0,by=2.75,bz=-5.4)=>{TK.forEach((t,i)=>{if(f>=t){const s=Math.min(1,(f-t+1)/5);obj('tk'+i,bx+.06,by+.11-i*.34,bz+.07,[0,0,0],s*1.0);obj('x'+i,bx+1.05,by+.11-i*.34,bz+.07,[0,0,0],s*1.0)}})};
const SCH=f=>{window.BX=[35.3,44.7,-3.7,3.7,3.6];DOOR.g.rotation.y=0;ST.school.visible=true;sc.background=new THREE.Color('#1a1412');sc.fog.near=400;sc.fog.far=900;mood(V(.3,.8,.5).normalize(),'#ffe8c8',3.0,'#fff2dc','#7a6a48',1.0,.5,.98,[40,0,-1],8);lamp(0,'#ffd090',8,[40,3.2,-1]);lamp(1,'#ffe8c0',7,[36.2,2.2,-3.4]);ticks(f,40,2.15,-3.9)};
const KS=(n,x,f,o={})=>put(n,40+x,0,-1.12,0,{...KD,f:f+(n=='don'?20:0),open:n=='don'?.82:.72,l:[-.2,1.16,.55],r:[.2,1.16,.55],...o});
const GAR=()=>{window.BX=[-60,60,0,120,30];window.ZK=1.2;DOOR.g.rotation.y=0;ST.garden.visible=true;sky.visible=true;sc.background=null;const U=skyM.uniforms;U.c0.value.set(1.25,1.12,.95);U.c1.value.set(.8,.92,1.05);U.c2.value.set(.38,.6,1.0);U.c3.value.set(.16,.36,.85);U.cl.value.set(1,1,1);U.sr.value=0;U.st.value=0;U.sd.value=V(.5,.5,-.7).normalize();sc.fog.color.set('#cfe2f0');sc.fog.near=40;sc.fog.far=260;mood(V(.45,.75,.5).normalize(),'#fff0d6',4.6,'#bcd8ff','#6a8a4a',1.2,.7,.95,[0,0,61],9)};
const GS=(n,x,z,ry,f,o={})=>put(n,x,-.3,60+z,ry,{...KD,f:f+(n=='don'?20:0),open:.8,l:[-.2,.85,.45],r:[.2,.85,.45],...o});

const DIN=(f,o={})=>{HOME();GU(f,o.g);DO(f,o.d);if(o.k!==0)KE(f,o.k);if(o.l!==0)LU(f,o.l);ticks(f)};
const crawl=(f,x,z,ry)=>{const g=put('don',x,.18,z,ry,{f,open:.85,brow:.4,mouth:0,l:[-.235,1.05+.08*Math.sin(f*.35),.665],r:[.235,1.05-.08*Math.sin(f*.35),.665],nod:-1.0});g.rotation.set(1.25,ry,0,'YXZ');g.children[2].rotation.x=-1.25+.25*Math.sin(f*.35);g.children[3].rotation.x=-1.25-.25*Math.sin(f*.35);g.updateMatrixWorld();return g};
const bark=(f,a)=>{const t=f-a;return t>=0&&t<9?Math.sin(t/9*PI):0};
const spoonAt=(n,who,p,r=[0,0,0])=>hold(n,who,p,r,1);
const SH=[
// HOOK: this scientist raised a baby chimp as his own daughter
[0,(f,u)=>{HOME();GU(f,{open:.75,brow:.3,gx:.15,l:[-.2,1.05,.55],r:[.08,1.5,.5]});spoonAt('sp1','gua',[.1,1.48,.6],[-.6,0,0]);put('kel',-1.45,0,-2.85,.5,{f,open:.9,brow:.6,l:'down',r:[.3,1.25,.55],gx:.5,gy:-.2,nod:.1});C(L3([-.5,1.35,-.95],[-.55,1.4,-1.2],u),[-.9,1.6,-2.6],50,.04)}],
[50,(f,u)=>{HOME();GU(f,{open:.7,gx:-.3,gy:.4,l:[-.2,1.05,.55],r:[.08,1.5,.5]});spoonAt('sp1','gua',[.1,1.48,.6],[-.6,0,0]);put('kel',-.95,0,-3.25,.25,{f,open:.9,brow:.6,l:[-.25,1.0,.4],r:[.3,1.25,.55],gx:.3,gy:-.4,nod:.15,mouth:0});PAN([-1.9,1.75,-1.4],[-1.0,1.95,-3.2],[-1.2,1.5,-1.0],[-.6,1.55,-2.5],u,48)}],
// and before the year was over, one of his kids was...
[106,(f,u)=>{DIN(f,{g:{gx:.3},d:{gx:-.3},k:{open:.8,brow:.4},l:{open:.8}});C(L3([0,1.55,2.7],[0,1.5,2.1],u),[0,1.3,-2.2],52,-.03)}],
[150,(f,u)=>{DIN(f,{g:{gx:.2,gy:-.2},d:{gx:-.2,gy:-.2},k:0,l:0});PAN([-.95,1.42,-1.15],[-.55,1.62,-2.5],[.15,1.42,-1.0],[.55,1.6,-2.5],u,46)}],
// BARKING!
[190,(f,u)=>{DIN(f,{k:{open:1,brow:1,mouth:.35,frown:1,gx:.5,l:'down',r:'down',turn:.25},g:{gx:-.6},d:{gx:-.8}});C(add(L3([-1.6,1.85,-.8],[-1.75,1.88,-1.05],io(u)),sh(f,197,.03)),[-2.45,1.85,-1.85],48,-.06)}],
// You see, in 1931, Winthrop Kellogg had one wild question.
[216,(f,u)=>{HOME();put('kel',5.6,0,3.15,PI,{f,open:.7,brow:.3,gy:.6,nod:.3,l:[-.2,.95,.45],r:[.15,.9,.5]});obj('page',5.5,.845,2.3,[-PI/2,0,PI],1);C(L3([4.3,1.55,.9],[4.45,1.5,1.15],u),[5.7,1.35,2.8],50,.03)}],
[258,(f,u)=>{window.ZK=1.4;HOME();put('kel',5.6,0,3.15,PI,{f,open:.7,brow:.3,gy:.6,nod:.3,l:[-.2,.95,.45],r:[.15,.9,.5]});obj('page',5.5,.845,2.3,[-PI/2,0,PI],1);C(L3([5.5,1.75,1.75],[5.5,1.62,1.9],u),[5.5,.84,2.32],46)}],
[300,(f,u)=>{HOME();put('kel',5.6,0,3.15,PI,{f,open:.85,brow:.7,gy:-.5,gx:.3,l:[-.2,.95,.45],r:'chin',nod:-.1});obj('page',5.5,.845,2.3,[-PI/2,0,PI],1);C(L3([5.0,1.05,1.55],[5.05,1.1,1.75],u),[5.6,1.9,3.15],50,-.05)}],
[340,(f,u)=>{HOME();const x=lerp(4.6,2.2,u);put('kel',x,0,lerp(2.6,2.0,u),-PI/2-.2,{f,open:.8,brow:.5,walk:f*.3,l:'down',r:'down'});C(L3([3.8,1.5,-.4],[2.6,1.5,-.4],u),[x,1.4,2.1],52,.03)}],
// So he brings home baby Gua!
[389,(f,u)=>{HOME();DOOR.g.rotation.y=-1.3;put('kel',-5.6,0,2.05,PI/2,{f,open:.9,brow:.6,l:'down',r:[.25,.72,.35]});put('gua',-5.45,0,1.2,PI/2+.2,{f,open:.85,brow:.5,l:[-.3,1.6,.15],r:'down',gx:.3});window.ZK=1.1;C(L3([-2.9,1.1,1.75],[-3.2,1.12,1.65],u),[-5.5,1.1,1.6],50,-.04)}],
// puts her in little shoes
[436,(f,u)=>{window.ZK=1.15;HOME();put('gua',-1.6,0,2.0,.35,{f,open:.8,brow:.4,gy:.5,l:'down',r:'down'});C(L3([-1.2,.3,2.95],[-1.22,.36,2.85],u),[-1.6,lerp(.12,1.0,io(u)),2.0],44,.03)}],
// sits her right next to his baby son Donald
[474,(f,u)=>{DIN(f,{l:0,g:{gx:.5},d:{gx:-.5,open:.9},k:{open:.85,brow:.5,l:'down',r:[.3,1.1,.55],gx:.4}});PAN([-1.6,1.5,-.9],[-.55,1.6,-2.5],[.0,1.5,-.85],[.55,1.6,-2.5],u,48)}],
[515,(f,u)=>{DIN(f,{k:0,l:0,d:{gy:-.1,gx:-.1,open:.85},g:{gx:.6}});C(L3([.95,1.25,-1.45],[.85,1.3,-1.6],u),[.5,1.62,-2.5],46,-.05)}],
// and kisses them both good night!
[550,(f,u)=>{NIGHT();put('gua',4.1,.62,-3.85,0,{f,open:.45,brow:.1,l:[-.3,1.1,.4],r:[.3,1.1,.4]});put('don',5.75,.62,-3.85,0,{f,open:.4,brow:.1,l:[-.3,1.1,.4],r:[.3,1.1,.4]});const k=u<.5?.5:-.5;put('kel',4.92,0,-4.8,0,{f,open:.5,brow:.3,nod:.35,turn:k,l:[-.25,1.0,.45],r:[.25,1.0,.45]});C(L3([4.9,1.75,-1.3],[4.9,1.7,-1.6],u),[4.92,1.15,-4.0],52,.03)}],
// his wife? NOT happy!
[593,(f,u)=>{HOME();put('lu',1.2,0,1.2,-.4,{f,open:.75,brow:-.2,angry:1,frown:1,l:'fold',r:'fold',gx:.1});C(L3([.6,1.25,3.4],[.7,1.3,3.0],u),[1.2,1.75,1.2],48,-.05)}],
// "A chimp?! In OUR house?!"
[632,(f,u)=>{HOME();put('lu',1.2,0,1.2,-1.07,{f,open:.95,brow:.8,angry:.6,frown:1,mouth:talk('W',f),l:'fold',r:'fold'});put('kel',-.4,0,1.6,1.07,{f,open:.75,brow:.2});C(L3([.2,1.75,2.65],[.3,1.72,2.5],u),[1.25,1.9,1.15],46,.04)}],
[668,(f,u)=>{HOME();put('lu',1.2,0,1.2,-1.07,{f,open:.95,brow:.8,angry:.6,frown:1,mouth:talk('W',f),l:'fold',r:'fold'});put('kel',-.4,0,1.6,1.07,{f,open:.75,brow:.4,gx:.2});PAN([.4,1.8,3.2],[1.2,1.8,1.2],[.9,1.85,3.0],[-.4,1.8,1.6],u,48)}],
// "It's for science."
[698,(f,u)=>{HOME();put('lu',1.2,0,1.2,-1.07,{f,open:.9,brow:.6,angry:.6,frown:1,l:'fold',r:'fold'});put('kel',-.4,0,1.6,1.07,{f,open:.48,brow:-.1,mouth:talk('K',f),l:'hip',r:'down'});C(L3([1.9,1.85,2.0],[1.8,1.85,1.9],u),[-.4,1.85,1.6],44,-.03)}],
// and it works!
[734,(f,u)=>{SCH(f);const c=.03*Math.abs(Math.sin(f*.6));KS('gua',-.6,f,{open:.95,brow:.6,l:[-.03,1.2+c,.42],r:[.03,1.2+c,.42]});KS('don',.6,f,{open:.9,gx:-.6});put('kel',41.9,0,-2.9,-.5,{f,open:.9,brow:.5,l:'hip',r:'down'});C(L3([40.1,1.25,2.2],[40.05,1.3,1.9],u),[40,1.3,-2.5],54,.04)}],
// SPOON? Gua wins!
[761,(f,u)=>{SCH(f);KS('gua',-.6,f,{open:.6,brow:.1,r:[.08,1.5,.5]});const dy=.15*Math.sin(f*.5);KS('don',.6,f,{open:.95,brow:.7,r:[.25,1.35+dy,.5]});spoonAt('sp1','gua',[.1,1.48,.6],[-.6,0,0]);const t=(f-780)/30;if(t<0)spoonAt('sp2','don',[.25,1.35+dy,.62],[f*.3,0,0]);else{const p=rel('don',[.25,1.5,.62]);obj('sp2',p.x+.5*t,Math.max(.01,p.y+1.6*t-4.9*t*t),p.z+.4*t,[t*14,t*5,0])}window.ZK=1;C(L3([40.0,1.55,3.0],[40.0,1.5,2.7],u),[40,1.05,-1.1],50,.03)}],
// CUP? Gua!
[804,(f,u)=>{SCH(f);KS('gua',-.6,f,{open:.55,r:[.06,1.52,.5]});KS('don',.6,f,{open:.9,brow:.6,sad:.5,frown:1,r:[.22,1.16,.55]});spoonAt('cup1','gua',[.06,1.42,.62],[-.9,0,0]);obj('cup2',40.75,.6,-.62,[0,0,1.5]);window.ZK=1;C(L3([38.3,1.5,1.9],[38.4,1.48,1.7],u),[40.0,1.0,-1.1],50,-.04)}],
// DOORS? Gua again!
[837,(f,u)=>{HOME();DOOR.g.rotation.y=-lerp(0,1.35,io(clamp((u-.1)/.45)));put('gua',-6.45,0,1.75,-PI/2+.3,{f,open:.9,brow:.4,l:'down',r:[-.1,1.95,.25],gx:-.2});C(L3([-4.3,.75,2.9],[-4.5,.8,2.7],u),[-6.4,1.0,1.7],50,.05)}],
// haha, the chimp is beating his own son
[880,(f,u)=>{SCH(f);KS('gua',-.6,f,{open:.6,gy:.4});KS('don',.6,f,{open:.85,gy:.4});put('kel',41.6,0,-3.2,-.3,{f,open:.9,brow:.6,l:'hip',r:[.3,1.6,.45]});C(L3([40.5,1.9,-.6],[40.5,1.95,-.9],u),[40.5,2.15,-3.9],50,-.03)}],
[925,(f,u)=>{SCH(f);KS('gua',-.6,f,{gx:.4,open:.55});KS('don',.6,f,{open:.9,brow:.7,sad:.6,frown:1,gx:-.5});put('kel',41.5,0,-2.0,-.4,{f,open:.6,brow:.6,mouth:.35+.1*Math.sin(f*.8),l:'hip',r:'hip',bob:.02*Math.abs(Math.sin(f*.5))});C(L3([40.45,1.15,.4],[40.5,1.2,.2],u),[40.9,1.2,-1.6],50,.05)}],
// then one day... at the table...
[972,(f,u)=>{DIN(f,{g:{open:.6},d:{open:.7}});obj('or1',.62,1.23,-2.15);spoonAt('sp1','gua',[.2,1.05,.62],[0,0,0]);C(L3([-1.2,1.9,1.6],[-.9,1.8,1.0],u),[0,1.2,-2.2],50,-.03)}],
// somebody barks.
[1021,(f,u)=>{const s=f>=1056;DIN(f,{l:{open:s?1:.75,brow:s?1:.2,gx:-.5},k:{open:s?1:.75,brow:s?1:.2,gx:.6},g:{open:.6},d:{open:.7,mouth:bark(f,1056)}});obj('or1',.62,1.23,-2.15);spoonAt('sp1','gua',[.2,1.05,.62],[0,0,0]);C(L3([3.2,1.95,-.6],[3.0,1.9,-.75],u),[.2,1.45,-2.4],50,.04)}],
// Kellogg looks at Gua. Nope!
[1065,(f,u)=>{DIN(f,{k:{open:.5,brow:-.2,angry:.4,gx:.8,gy:.2,turn:.3},g:{open:.6},d:{open:.7}});obj('or1',.62,1.23,-2.15);spoonAt('sp1','gua',[.2,1.05,.62],[0,0,0]);C(L3([-1.45,1.8,-.35],[-1.5,1.82,-.5],u),[-2.5,1.85,-1.9],46,.05)}],
[1090,(f,u)=>{DIN(f,{g:{open:.5,gx:-.4},d:{open:.7}});obj('or1',.62,1.23,-2.15);spoonAt('sp1','gua',[.2,1.05,.62],[0,0,0]);window.ZK=1;C(L3([-1.35,1.75,-1.3],[-1.3,1.72,-1.4],u),[-.55,1.55,-2.5],46,-.04)}],
// she's just sitting there, eating with her spoon
[1112,(f,u)=>{DIN(f,{k:0,l:0,g:{open:.42,brow:-.1,gx:.25,r:[.08,lerp(1.2,1.5,.5+.5*Math.sin(f*.2)),.5]},d:{open:.7}});spoonAt('sp1','gua',[.1,lerp(1.18,1.48,.5+.5*Math.sin(f*.2)),.6],[-.6,0,0]);obj('or1',.62,1.23,-2.15);C(L3([-.8,1.4,-1.35],[-.75,1.45,-1.55],u),[-.55,1.6,-2.5],44,-.04)}],
// so... who barked?  (silent pan Gua -> Donald)
[1170,(f,u)=>{DIN(f,{k:0,l:0,g:{open:.5},d:{open:.7}});obj('or1',.62,1.23,-2.15);spoonAt('sp1','gua',[.2,1.05,.62],[0,0,0]);PAN([-.55,1.5,-1.05],[-.55,1.62,-2.5],[.55,1.48,-1.05],[.55,1.6,-2.5],io(u),44)}],
// DONALD! (barking at the orange)
[1220,(f,u)=>{const m=Math.max(bark(f,1223),bark(f,1238));DIN(f,{k:0,l:0,g:{gx:.6,open:.6},d:{open:1,brow:.9,mouth:m,gy:.5,l:[-.12,1.05,.5],r:[.12,1.05,.5],nod:.1}});obj('or1',.6,1.23,-2.12);C(add(L3([.75,1.42,-1.35],[.7,1.45,-1.6],u),sh(f,1223,.02)),[.55,1.55,-2.5],46,.06)}],
// at an orange!
[1251,(f,u)=>{window.ZK=1.45;const m=Math.max(bark(f,1256),bark(f,1270));DIN(f,{k:0,l:0,g:{gx:.6},d:{open:1,brow:.9,mouth:m,gy:.6,nod:.15}});obj('or1',.6,1.23,-2.12);C(L3([.62,1.3,-1.75],[.62,1.31,-1.85],u),[.58,1.45,-2.3],50,-.05)}],
// You see, babies copy whoever they play with...
[1288,(f,u)=>{GAR();GS('gua',-2.1,2.0,PI/2-.2,f,{open:.75,mouth:.45*bark(f,1300)+.4*bark(f,1318)});GS('don',-1.2,2.1,-PI/2-.2,f,{open:.85,brow:.5,mouth:.6*bark(f,1309)+.5*bark(f,1324)});C(L3([-1.5,.75,64.4],[-1.55,.8,64.0],u),[-1.65,.5,62.05],50,.04)}],
[1330,(f,u)=>{GAR();GS('gua',-2.1,2.0,PI/2-.2,f,{open:.8,r:'chin',gx:.3});GS('don',-1.2,2.1,-PI/2-.2,f,{open:.85,brow:.5,r:'chin',gx:-.3});PAN([-3.3,.7,63.4],[-2.1,.5,62.0],[0,.7,63.6],[-1.2,.5,62.1],u,46)}],
// ...and nobody told Donald who the human was!
[1375,(f,u)=>{GAR();put('lu',1.0,0,59.0,-.6,{f,open:1,brow:.9,mouth:.25,l:'fold',r:'chin',gy:.3,gx:-.3});put('kel',.1,0,58.7,-.4,{f:f+5,open:1,brow:.9,mouth:.3,l:'down',r:'down',gy:.3,gx:-.2});GS('gua',-2.1,2.0,PI/2-.2,f,{open:.7});GS('don',-1.2,2.1,-PI/2-.2,f,{open:.8});PAN([2.0,1.4,62.8],[1.0,1.75,59.0],[1.4,1.45,63.1],[.1,1.8,58.7],u,52)}],
// so he crawled more
[1426,(f,u)=>{GAR();const x=lerp(-3.4,-1.6,u);crawl(f,x,62.6,PI/2);GS('gua',-1.0,1.5,-1.9,f,{open:.5,gx:-.3});window.ZK=1;C(L3([-3.6,.5,64.0],[-2.0,.5,64.0],u),[x+.4,.3,62.6],52,.03)}],
// he chewed up a shoe!
[1464,(f,u)=>{GAR();GS('don',-1.3,2.3,.3,f,{open:.75,brow:.3,l:[-.06,1.46,.45],r:[.06,1.46,.45]});hold('shoe','don',[0,1.47,.62+.02*Math.sin(f*.9)],[0,PI/2,.3],.55);GS('gua',-2.3,1.8,.6,f,{open:.5,gx:.5});C(L3([-.9,.65,63.6],[-.95,.66,63.4],u),[-1.5,.6,62.2],46,-.05)}],
// and one of his very first words?
[1494,(f,u)=>{HOME();window.ZK=1.15;put('kel',-1.7,0,-.4,PI-.6,{f,open:.95,brow:.8,l:[-.15,1.15,.38],r:[.15,1.15,.38],nod:.25,gy:.5});hold('clip','kel',[0,1.17,.43],[-.9,0,0],1);DO(f,{open:.8,gx:.2});GU(f,{open:.5,gx:.3});C(L3([.35,1.35,-.95],[.3,1.4,-1.0],u),[-1.5,1.6,-.5],48,.05)}],
// his sister's name...
[1535,(f,u)=>{DIN(f,{k:0,l:0,g:{open:.5,gx:.5},d:{open:.85,brow:.4}});C(L3([.6,1.6,-1.2],[.58,1.6,-1.5],io(u)),[.55,1.63,-2.5],44,-.03)}],
// GUA!
[1582,(f,u)=>{DIN(f,{k:0,l:0,g:{open:.8,brow:.6,gx:.6},d:{open:1,brow:.8,mouth:talk('D',f),l:[-.03,1.15,.42],r:[.03,1.15,.42]}});C(add(L3([.62,1.55,-1.6],[.6,1.56,-1.7],u),sh(f,1586,.015)),[.55,1.62,-2.5],44,.05)}],
// gag: clipboard drops, Gua waves smugly
[1612,(f,u)=>{window.ZK=1.15;HOME();ticks(2000);const t=(f-1616)/30;GU(f,{open:.5});DO(f,{open:.9,brow:.5,gx:-.5});put('kel',-1.7,0,-.4,PI-.6,{f,open:1,brow:1,mouth:.45,l:'down',r:'down',gy:.3});if(t<0)hold('clip','kel',[0,1.17,.43],[-.9,0,0],1);else{const p=rel('kel',[0,1.17,.43]);obj('clip',p.x,Math.max(.03,p.y-4.9*t*t),p.z+.3*Math.min(t,.45),[-.9-Math.min(t,.45)*1.5,0,0],1)}C(add(L3([.35,1.35,-.95],[.3,1.4,-1.0],u),sh(f,1628,.02)),[-1.7,1.5,-.4],50,.05)}],
[1633,(f,u)=>{HOME();ticks(2000);GU(f,{open:.48,brow:-.15,gx:.0,gy:-.05,r:[.35,1.85+.08*Math.sin(f*.7),.2]});DO(f,{open:.9,brow:.5,gx:-.5});C(L3([-.5,1.5,-1.15],[-.5,1.52,-1.25],u),[-.5,1.62,-2.5],46,-.05)}],
];
