// ---------------- shots: Gerald Bull's space gun
const SH=[
// THIS CANNON IS AIMING...   up along the barrel
[@0-2,(f,u)=>{SHO(f,[0,3,-12],20);GUN(f,null);const k=io(u);C([lerp(7.0,3.4,k),lerp(1.0,1.6,k),lerp(4,-1,k)],[lerp(0,0,k),lerp(4.5,15,k),lerp(-15,-20,k)],58,lerp(-.06,.05,k))}],
// AT SPACE!   from the muzzle down to the beach
[@0+37,(f,u)=>{SHO(f,[0,4,-14],26);const g=GUN(f,null);const m=g.mz();EAT(f,0,3,{});const k=io(u);C([m.x+lerp(4.6,-1.8,k),m.y+lerp(2.2,3.4,k),m.z+lerp(-4.4,-5.6,k)],[0,lerp(16,12,k),lerp(-17,-14,k)],58,lerp(.10,-.06,k))},'u'],
// AND THE NEIGHBORS...   soup time
[@1-3,(f,u)=>{SHO(f,[0,1,1],9);GUN(f,null);EAT(f,0,.2,{sip:.5+.5*Math.sin(f*.16)},{open:.45,brow:.5});PALLN(f,null,{r:[.12,1.45,.42]});const k=io(u);C([lerp(-3.4,1.2,k),lerp(1.7,1.9,k),lerp(7.4,6.6,k)],[lerp(-.2,.1,k),lerp(1.5,1.9,k),0],54,lerp(.03,-.03,k))},'d'],
// ARE NOT READY!   (BOOM) houses jump
[@1+33,(f,u)=>{const h=@1e+5;SHO(f,[0,1,-3],15);GUN(f,h);HOUS(f,h);EAT(f,0,.2,{sip:.5+.5*Math.sin(f*.16),h},{open:f>h?1:.4,brow:f>h?1:.5,mouth:f>h?.8:0});PALLN(f,h,{r:[.12,1.45,.42]});const k=io(u);C(add([lerp(1.8,-1.0,k),lerp(2.0,1.6,k),lerp(10.6,11.6,k)],SHOT(f,h,.22)),[0,lerp(2.6,6.2,k),-4],62,lerp(-.03,.04,k))},'l'],
// (soup face)
[@1e+27,(f,u)=>{const h=@1e+10;SHO(f,[0,1,0],7);GUN(f,null);EAT(f,0,.2,{h,sp:1},{open:f<h+22?1:((f>h+27&&f<h+30)?.1:.9),brow:f<h+20?1:-.2,frown:1,nod:0});C([lerp(1.0,-.4,io(u)),lerp(1.5,1.7,u),lerp(5.4,4.6,u)],[0,1.75,.2],50,lerp(.04,-.03,u))},'z'],
// IT'S THE 1960S! ROCKETS COST A FORTUNE!   the pile of money grows
[@2-2,(f,u)=>{OFF([0,1,0],8);obj('dsk',.2,0,.2,[0,0,0],1);obj('mar0',.55,2.72,.0,[0,f*.03,0],.95);put('bul',-1.15,0,1.1,.6,{f:9,open:1,brow:.6,l:'hip',r:'chin',nod:-.08});MBG(f,@2-4,3.6);const k=io(u);C([lerp(-2.4,.4,k),lerp(2.6,2.0,k),lerp(9.0,7.8,k)],[lerp(.1,.15,k),lerp(1.9,1.8,k),0],52,lerp(-.04,.02,k))},'d'],
[@2+38,(f,u)=>{OFF([0,1.6,0],7);obj('dsk',.2,0,.2,[0,0,0],1);obj('mar0',.55,2.72,.0,[0,f*.03,0],.95);MBG(f,@2-4,3.6);put('bul',-1.15,0,1.1,.6,{f:9,open:1,brow:1,mouth:.55,frown:1,l:'up',r:'up',nod:-.2});OR([.2,1.75,.5],[7.0,.4,.9],[6.4,-.2,.3],io(u),52,lerp(.04,-.04,u))},'l'],
// SO ENGINEER GERALD BULL SAYS...   circle
[@3-2,(f,u)=>{OFF([0,1,1],7);put('bul',0,0,1.0,.05,{f:9,open:.9,brow:.5*Math.sin(f*.12),l:'fold',r:'chin',nod:-.05,tilt:.05});obj('dsk',.2,0,-.9,[0,0,0],1);OR([0,1.65,1.0],[4.8,.75,.1],[3.6,-.2,.05],io(u),48,lerp(.05,-.04,u))},'r'],
// WHY USE A ROCKET?   he flips the model over his shoulder
[@3+48,(f,u)=>{OFF([0,1,1],8);const h=@3+62,t=(f-h)/30;put('bul',-.2,0,1.0,.15,{f:9,open:1,brow:.7,mouth:t<0?0:.3,l:'hip',r:t<0?[.40,1.35,.45]:[.42,2.0,-.10],tilt:t<0?0:-.05});obj('dsk',.2,0,-1.2,[0,0,0],1);if(t<0)HELD('mar0','bul',[.44,1.78,.52],[.1,0,-.1],.55);else{const y=1.8+4.4*t-7.4*t*t;if(y>-.5)obj('mar0',.35+1.4*t,Math.max(.2,y),1.4-4.2*t,[-t*9,0,t*4],.55)}C([lerp(1.8,-.3,io(u)),1.8,lerp(5.8,5.2,u)],[.1,1.65,.6],50,lerp(-.03,.03,u))},'l'],
// JUST SHOOT IT UP THERE!
[@4-3,(f,u)=>{OFF([0,1,1],7);const m=talk('B',f),e=io(seg(f,@4+4,@4+12));put('bul',0,0,1.0,0,{f:9,open:1,brow:.8,mouth:m,nod:-.10*m-.06,l:'hip',r:L3([.4,1.2,.4],[.30,1.97,.22],e),bob:.03*m});obj('dsk',.2,0,-1.2,[0,0,0],1);C([lerp(-1.2,.4,io(u)),lerp(1.1,1.5,u),lerp(4.8,4.0,u)],[-.1,1.85,.8],50,lerp(.06,-.03,u))},'z'],
// HE TAKES TWO GIANT NAVY GUNS...   they come in on chains
[@5-3,(f,u)=>{SHP([0,1.5,0],14);const h=@5+44;NAV(f,h);put('bul',0,0,2.4,.0,{f:9,open:1,brow:.7,gx:.6*Math.sin(f*.2),l:[-.55,1.75,.2],r:[.55,1.75,.2]});put('e1',-3.6,0,1.6,.7,{f:9,open:1,l:'hip',r:'up'});put('e2',3.6,0,1.6,-.7,{f:9,open:1,l:'up',r:'hip'});const k=io(u);C(add([lerp(-5.0,.6,k),lerp(4.4,2.6,k),lerp(13.5,11.0,k)],sh(f,h,.10)),[lerp(.4,0,k),2.3,0],54,lerp(.04,-.03,k))},'d'],
// ...AND WELDS THEM TOGETHER!   sparks
[@5+53,(f,u)=>{SHP([0,1.5,0],9);NAV(f,-99);put('bul',-.42,0,1.27,PI-.75,{f:9,open:.2,brow:-.3,mouth:.35,l:'hip',r:[.30,1.62,.62],nod:-.1,turn:.9});{const g=HELD('wel','bul',[.30,1.68,.72],[1.25,0,0],1),q=g.localToWorld(V(0,.42,0));SPRK(f,q.x,q.y,q.z-.25,1)};const k=io(u);C([lerp(4.2,2.2,k),lerp(1.8,2.3,k),lerp(6.2,5.2,k)],[lerp(.1,-.1,k),1.95,.6],50,lerp(-.04,.04,k))},'l'],
// ONE HUNDRED NINETEEN FEET LONG!   tape measure, truck along the barrel
[@6-4,(f,u)=>{SHP([lerp(-5,5,u),1.5,0],11);NAV(f,-99);const k=io(clamp(u*1.05)),x=lerp(-6.2,6.3,k);put('e2',-7.4,0,1.7,.6,{f:9,open:1,l:'hip',r:[.30,1.25,.55]});put('e1',x,0,1.75,PI/2-.25,{f:9,walk:f*.75,open:1,brow:.5,turn:-.4,l:[-.52,1.10,.05],r:'down'});put('bul',7.6,0,1.5,-.7,{f:9,open:1,brow:.9,mouth:.4,l:'up',r:'up'});const a=rel('e2',[.3,1.25,.6]),b=rel('e1',[-.55,1.08,.05]);P.RP.material.color.set('#ffd83a');rope([a.x,a.y,a.z],[b.x,b.y,b.z],.12);C([x+lerp(.8,-1.6,k),lerp(1.8,2.0,k),lerp(8.6,8.0,k)],[x+lerp(.4,-.6,k),1.75,0],50,lerp(-.03,.03,k))},'r'],
// AND HE PUTS IT ON A BEACH...   it lands from the sky
[@7-4,(f,u)=>{const h=@7+16,t=(f-h)/30,y=t<0?(@7+16-f)*(@7+16-f)*.06:0;SHO(f,[0,2,-8],22);const g=GUN(f,null);g.position.y=.35+y;HOUS(f,t<0?null:h);if(t>=0)for(let i=0;i<34;i++){const a=i*.185,r=4+8*(1-Math.exp(-t*3));spr(Math.cos(a)*r,.6+1.4*h1(i,1)*t*2,GU.GZ+Math.sin(a)*r,1.2+2*t,[.98,.88,.68],.7*clamp(1.3-t),i)}PALLN(f,h,{x:[-4.4,4.2]});EAT(f,0,.2,{sip:0},{open:1,brow:1,turn:0});const k=io(u);C(add([lerp(10,3.0,k),lerp(15,6.4,k),lerp(20,16,k)],sh(f,h,.14)),[0,lerp(5,6.0,k),lerp(-13,-10,k)],58,lerp(.05,-.03,k))},'d'],
// IN BARBADOS!   he slowly looks back at it
[@7+38,(f,u)=>{SHO(f,[0,1,0],8);GUN(f,null);const e=io(seg(f,@7+44,@7+58));EAT(f,.4,.2,{sip:.0},{open:1,brow:lerp(.3,1,e),turn:-.9*e+.9*io(seg(f,@7+66,@7+72)),frown:e>.5?1:0,gy:.3*e});const k=io(u);C([lerp(-2.6,-1.2,k),lerp(1.6,1.5,k),lerp(6.2,6.8,k)],[lerp(.1,0,k),lerp(1.7,2.6,k),0],54,lerp(-.04,.03,k))},'l'],
// THREE! TWO!   the finger
[@8-5,(f,u)=>{SHO(f,[-.2,1,-1],7);GUN(f,null);BTN(f,.55,-1.6,-.1);const e=io(seg(f,@8,@8+20));put('bul',.0,0,-2.02,.55,{f:9,open:1,brow:-.1,angry:.3,l:'hip',r:L3([.4,1.8,.3],[.27,1.70,.60],e),nod:.15,gx:.5,gy:-.3});C([lerp(2.6,1.0,io(u)),lerp(2.1,2.0,u),lerp(3.4,2.4,u)],[.2,1.6,-1.9],50,lerp(.05,-.03,u))},'d'],
// ONE!   he eats as fast as he can... BOOM
[@8+18,(f,u)=>{const h=@8e+5;SHO(f,[0,1,-3],14);GUN(f,h);HOUS(f,h);EAT(f,0,.2,{sip:f<h?(.5+.5*Math.sin(f*1.5)):0,h},{open:1,brow:1,mouth:f<h?.5+.5*Math.sin(f*1.5):.8});PALLN(f,h,{l:'ear',r:'ear'});const k=io(u);C(add([lerp(-1.6,1.0,k),lerp(1.6,1.8,k),lerp(6.4,11.4,seg(f,h-4,h+8))],SHOT(f,h,.24)),[0,lerp(1.7,6.0,seg(f,h-2,h+10)),-3],60,lerp(.03,-.04,k))},'z'],
// (bowl lands)
[@8e+25,(f,u)=>{const h=@8e+8;SHO(f,[0,1,0],7);GUN(f,null);EAT(f,0,.2,{h},{open:f<h+20?1:.6,brow:f<h+20?1:-.6,angry:f<h+20?0:.9,frown:1});OR([0,1.7,.4],[5.4,-.4,.0],[4.4,.1,.0],io(u),50,lerp(-.04,.02,u))},'l'],
// MY SOUP!
[@9-3,(f,u)=>{SHO(f,[0,1,0],7);GUN(f,null);const m=talk('H',f);put('nei',0,0,.6,.05,{f:9,open:1,brow:-.4,angry:1,frown:1,mouth:m,nod:-.14*m,l:[-.52,1.55+.25*m,.25],r:[.52,1.55+.25*m,.25],bob:.05*m});SPL(f,'nei',1,0,1);PIGF(f);C([lerp(.8,-.2,io(u)),lerp(1.3,1.5,u),lerp(5.0,4.2,u)],[0,1.85,.6],50,lerp(.05,-.04,u))},'z'],
// TWENTY SIX KILOMETERS!   up through the clouds
[@10-3,(f,u)=>{SKYG(f,0);const y=0;obj('mar0',.1*Math.sin(f*.7),y,0,[0,f*.14,.05*Math.sin(f*.4)],1.0);STREAK(0,-1.5,0,f,18,1.6);const b=obj('kmb',.25,3.0,-1.0,[0,-.05,.03*Math.sin(f*.2)],.86);b.set(0);OR([0,.2,0],[8.4,.9,-3.2],[7.4,.1,-1.2],io(u),52,lerp(-.10,.05,u),[.25,.7,0])},'u'],
// A HUNDRED!   the sky goes dark
[@10+36,(f,u)=>{SPC(f,[0,0,0],8);obj('mar0',.1*Math.sin(f*.7),.4,0,[0,f*.14,.05*Math.sin(f*.4)],1.0);STREAK(0,-1.1,0,f,12,1.2);const b=obj('kmb',.25,3.35,-1.0,[0,-.05,.03*Math.sin(f*.2)],.86);b.set(1);OR([0,.4,0],[7.6,-.7,-.6],[7.2,.1,.8],io(u),54,lerp(.08,-.05,u),[.2,.7,0])},'u'],
// AND THE SISTER GUN IN ARIZONA?   chili time in the desert
[@11-2,(f,u)=>{YUM(f,[0,1,-1],12);GUN(f,null,1.18);EAT(f,-.2,.2,{n:'cow',sip:.5+.5*Math.sin(f*.2)},{open:.5,brow:.4});const k=io(u);C([lerp(6.5,.6,k),lerp(4.8,1.8,k),lerp(14,8.6,k)],[lerp(.6,.6,k),lerp(4.6,2.6,k),-2],56,lerp(.04,-.02,k))},'d'],
// (BOOM)
[@11+40,(f,u)=>{const h=@11+44;YUM(f,[0,1,-3],14);GUN(f,h,1.18);EAT(f,-.2,.2,{n:'cow',h},{open:1,brow:1,mouth:.8});const k=io(u);C(add([lerp(1.6,-.4,k),1.7,lerp(9.6,10.6,k)],SHOT(f,h,.22)),[.2,lerp(3.4,5.2,k),-4],60,lerp(-.04,.03,k))},'l'],
// ONE HUNDRED EIGHTY!
[@11+62,(f,u)=>{SPC(f,[0,0,0],8);obj('mar1',0,.5,0,[.25,f*.12,.25],1.0);const b=obj('kmb',.2,3.2,-1.0,[0,.1,.03*Math.sin(f*.2)],.92);b.set(2);OR([0,.5,0],[8.2,.7,1.4],[6.8,-.1,.9],io(u),54,lerp(-.08,.04,u),[.15,.9,0])},'u'],
// THAT'S SPACE! FROM A GUN!   floating over the Earth
[@12-2,(f,u)=>{SPC(f,[0,0,0],8);obj('mar1',lerp(-.7,.35,u),.6+.3*Math.sin(u*PI),0,[0,f*.05,-PI/2+lerp(.5,-.3,u)],1.15);OR([0,.4,0],[9.2,-.55,2.6],[8.6,.35,1.8],io(u),54,lerp(.10,-.06,u),[lerp(-.6,.5,u),.0,0])},'l'],
// AND NOBODY HAS EVER BEATEN IT!   the trophy; the neighbours clap, covered in soup
[@12+46,(f,u)=>{SHO(f,[0,1,0],10);GUN(f,null);const j=.10*Math.abs(Math.sin(f*.35));put('bul',0,j,.8,0,{f:9,open:.9,brow:.8,mouth:.5,l:[-.36,1.30,.44],r:[.36,1.30,.44]});HELD('tro','bul',[0,.74,.46],[0,0,0],.62);CONF(f,0,2.2,.6,3);const c=.10+.10*Math.sin(f*.55);['nei','n2','n3'].forEach((n,i)=>{const x=[-1.75,1.8,3.1][i];put(n,x,0,-.1-.4*(i>1),-x*.14,{f:9+i*9,open:.45,brow:-.3,frown:1,l:[-.05-c,1.25,.55],r:[.05+c,1.25,.55]});if(i<2)SPL(f+i*7,n,1,i,1)});const k=io(u);C([lerp(-2.4,.9,k),lerp(1.2,1.9,k),lerp(7.0,8.4,k)],[lerp(-.1,.1,k),lerp(1.9,1.95,k),0],54,lerp(-.04,.03,k))},'d'],
// NEXT PLAN? SHOOT A SATELLITE...   he flies the model round his head
[@13-2,(f,u)=>{OFF([0,1,1],7);const a=f*.17;put('bul',0,0,1.0,.1*Math.sin(a),{f:9,open:1,brow:.8,mouth:.25+.2*Math.sin(f*.5),gx:.7*Math.sin(a),gy:.4,l:'hip',r:[.30,1.98,.12]});obj('sat',1.15*Math.sin(a),2.80+.10*Math.sin(a*2),1.0+.95*Math.cos(a),[.2,a,.2],.52);obj('dsk',.2,0,-1.2,[0,0,0],1);OR([0,1.95,1.0],[6.0,-.6,-.2],[5.4,.3,.1],io(u),50,lerp(.05,-.04,u))},'r'],
// ...INTO ORBIT!
[@13+38,(f,u)=>{SPC(f,[0,0,0],8);obj('sat',lerp(-1.6,1.3,io(u)),.7,0,[.2,f*.03,.25+.1*Math.sin(f*.08)],1.5);OR([0,.6,0],[8.4,.6,.2],[7.6,-.25,1.2],io(u),54,lerp(-.08,.06,u))},'u'],
// HE'S SO CLOSE!   the finger again
[@14-2,(f,u)=>{SHO(f,[0,1.4,-1],5);GUN(f,null);BTN(f,.55,-1.6,-.1);const e=io(clamp(u*.92));put('bul',.0,0,-2.02,.55,{f:9,open:1,brow:.5,mouth:.4,l:'hip',r:L3([.4,1.95,.3],[.27,1.66,.60],e),nod:.18,gx:.5,gy:-.4});for(let i=0;i<4;i++){const q=((f*.05+i/4)%1),p=rel('bul',[(i%2?1:-1)*.36,2.1-.4*q,.3]);spr(p.x,p.y,p.z,.05,[.8,1.4,1.8],1-q,0)}OR([.22,1.7,-1.8],[4.2,.15,.2],[3.2,.45,.2],io(u),48,lerp(-.04,.05,u))},'z'],
// AND THEN...   DING. the drawer
[@14+29,(f,u)=>{OFF([0,1.3,0],6);obj('dsk',0,0,0,[0,0,0],1);const g=obj('til',0,1.19,.05,[0,0,0],1.05),e=back(seg(f,@14+36,@14+43));g.D.position.z=.06+.48*Math.max(0,e);g.position.y=1.19+.06*Math.max(0,Math.sin(seg(f,@14+36,@14+44)*PI));if(f>@14+44)MOT(f,.05+.25*Math.sin(f*.21),1.75+.022*(f-@14-44),.75);OR([0,1.6,.2],[4.0,-.35,.9],[3.1,.12,.75],io(u),48,lerp(.03,-.03,u))},'l'],
// THE MONEY RUNS OUT!   pockets inside out, the moth sits on his nose
[@15-4,(f,u)=>{OFF([0,1,1],7);put('bul',0,0,1.0,.05,{f:9,open:1,brow:.9,sad:1,frown:1,gx:0,gy:.1,l:[-.52,.70,.14],r:[.52,.70,.14],nod:-.02});POCK();const e=io(seg(f,@15,@15+16)),n=ch.bul.H.localToWorld(V(0,.30,.52));MOT(f,lerp(1.2,n.x,e)+.2*(1-e)*Math.sin(f*.5),lerp(2.8,n.y,e),lerp(2.0,n.z,e),e>=1?.25:1);obj('dsk',.2,0,-1.2,[0,0,0],1);C([lerp(-1.0,.3,io(u)),lerp(1.5,1.6,u),lerp(5.8,4.4,u)],[0,1.65,1.0],50,lerp(-.04,.03,u))},'r'],
// FINALLY! SOUP!
[@16-9,(f,u)=>{SHO(f,[0,1,0],8);GUN(f,null);const m=talk('H',f);EAT(f,0,.2,{sip:f>@16e?io(seg(f,@16e,@16e+7)):.15},{open:.9,brow:.8,mouth:Math.max(m,f>@16e+4?.4:0),nod:-.06*m});gul(0,-6+.10*(f-@16),7,-9,1.3,f,1);const k=io(u);C([lerp(-2.6,.4,k),lerp(1.9,1.7,k),lerp(6.6,5.2,k)],[0,lerp(1.8,1.7,k),.2],52,lerp(.03,-.03,k))},'d'],
// BUT ONE MAN STILL WANTS A GIANT CANNON!   he packs his things
[@17-4,(f,u)=>{OFFN([0,1,0],8);obj('dsk',.2,0,-.4,[0,0,0],1);RING(f,1.0,1.19,-.2,0);put('bul',-1.0,0,1.2,.55,{f:9,open:.45,brow:-.1,sad:1,frown:1,nod:.25,l:'down',r:'down'});const k=io(u);C([lerp(3.4,1.2,k),lerp(3.2,2.0,k),lerp(8.0,6.6,k)],[lerp(0,-.1,k),lerp(1.4,1.6,k),.2],52,lerp(-.03,.03,k))},'d'],
// (RING RING)
[@17+44,(f,u)=>{OFFN([.6,1.3,0],6);obj('dsk',.2,0,-.4,[0,0,0],1);const on=((f-@17-46)%30)<20&&f>@17+45;RING(f,.9,1.19,-.1,on);put('bul',-.75,0,.9,.95,{f:9,open:1,brow:1,gx:.4,turn:.25,l:'down',r:'down',bob:on&&f<@17+56?.10:0});const k=io(u);C([lerp(2.2,.9,k),lerp(1.7,1.8,k),lerp(5.2,6.2,k)],[lerp(.2,.1,k),1.6,.2],50,lerp(.05,-.03,k))},'l'],
// SADDAM HUSSEIN! UH OH!   his face
[@18-3,(f,u)=>{OFFN([0,1,1],6);const e=seg(f,@18+18,@18+26);put('bul',0,0,1.0,.05,{f:9,open:1,brow:lerp(.4,1,e),sad:e,frown:e>.4?1:0,mouth:e>.4?.5:0,gx:0,l:e>.5?[-.30,1.80,.20]:'hip',r:[.49,1.64,.08]});const p=rel('bul',[.42,1.72,.06]);const g=obj('hsk',p.x,p.y,p.z,[0,-PI/2,0],.95);for(let i=0;i<5;i++){const q=((f*.05+i/5)%1),d=rel('bul',[(i%2?1:-1)*(.36),2.15-.45*q,.32]);spr(d.x,d.y,d.z,.055,[.8,1.4,1.8],e*(1-q),0)}obj('dsk',.2,0,-1.2,[0,0,0],1);OR([.05,1.75,1.0],[4.6,.35,.1],[2.9,-.05,.1],io(u),48,lerp(-.03,.05,u))},'z'],
// AND THE SPACE CANNON TODAY? STILL ON THAT BEACH!   crane over the rust
[@19-10,(f,u)=>{SHO(f,[0,3,-12],22);GUN(f,null,1.16,'rst');for(let i=0;i<3;i++)gul(i,3*Math.cos(f*.03+i*2.1),14+2*i,-19+4*Math.sin(f*.03+i*2.1),-f*.03-i*2.1,f+i*9,1.4);const k=io(u);C([lerp(-13,5.0,k),lerp(16,2.0,k),lerp(6,2.6,k)],[0,lerp(9,8.5,k),lerp(-17,-16,k)],60,lerp(-.05,.04,k))},'d'],
// RUSTING!   a bolt falls off
[@19+66,(f,u)=>{SHO(f,[0,3,-13],10);const g=GUN(f,null,1.16,'rst');const h=@19+76,t=(f-h)/30;const y=t<0?2.55:Math.max(1.02,2.55-9*t*t);const B=obj('blt',1.42+(t>0?.9*Math.min(.5,t):0),y,GU.GZ+.95+(t>0?1.2*Math.min(.55,t):0),[t>0?Math.min(.45,t)*14:0,0,-PI/2],.62);for(let i=0;i<8;i++){const q=((f*.04+h1(i,1))%1);spr(1.0+(h1(i,2)-.5)*1.4,4.6-3.8*q,-12.9+(h1(i,3)-.5),.05,[.62,.30,.12],1-q,0)}C([lerp(5.2,4.6,io(u)),lerp(2.6,2.2,u),lerp(-6.4,-7.2,u)],[lerp(.6,.9,u),lerp(3.4,2.6,u),-14],52,lerp(.06,-.03,u))},'l'],
// WAITING FOR SOMEBODY...   the old button, the old neighbour with his soup
[@20-3,(f,u)=>{SHO(f,[.4,1,0],8);GUN(f,null,1.16,'rst');BTN(f,1.6,1.0,-.25);EAT(f,-.5,-.6,{n:'old',sip:.5+.5*Math.sin(f*.12)},{open:.45,brow:.4});const e=u;PIGF2(f,lerp(5,2.3,e),lerp(5.4,3.1,e),lerp(-2,1.1,e));const k=io(u);C([lerp(-2.6,1.0,k),lerp(1.8,1.8,k),lerp(7.8,7.2,k)],[lerp(.1,.65,k),lerp(1.7,1.75,k),0],54,lerp(-.03,.03,k))},'r'],
// TO PUSH THE BUTTON!   somebody lands
[@20+42,(f,u)=>{SHO(f,[1.4,1,1],6);GUN(f,null,1.16,'rst');BTN(f,1.9,1.4,-.25);EAT(f,-.5,-.6,{n:'old',sip:0},{open:1,brow:1,turn:.45,frown:1});const e=io(seg(f,@20+40,@20+56));PIGB(f,lerp(3.4,1.9,e),lerp(3.2,1.90,e),lerp(.6,1.32,e),e<1?1:0,{gx:-.3});const k=io(u);C([lerp(3.4,2.4,k),lerp(2.2,2.1,k),lerp(5.0,4.4,k)],[lerp(1.35,1.25,k),1.75,.6],50,lerp(.04,-.03,k))},'l'],
// NO! NO NO NO!
[@21-6,(f,u)=>{SHO(f,[0,1,0],6);GUN(f,null,1.16,'rst');const m=talk('H',f);EAT(f,-.5,-.6,{n:'old',sp:0},{open:1,brow:1,sad:.6,frown:1,mouth:m,turn:.25,nod:-.06*m,tilt:.10*Math.sin(f*.9),l:[-.45,1.6,.45],r:[.40,1.55,.60]});C([lerp(1.4,.5,io(u)),lerp(1.8,1.7,u),lerp(4.4,3.6,u)],[-.4,1.75,-.5],48,lerp(-.04,.04,u))},'z'],
// (the pigeon looks at him... looks at the button... sits)
[@21e+3,(f,u)=>{SHO(f,[1.9,1.5,1],4);GUN(f,null,1.16,'rst');const s=io(seg(f,@21e+17,@21e+21));BTN(f,1.9,1.4,-.25,s);PIGB(f,1.9,1.90-.07*s,1.32,0,{hy:f<@21e+9?-1.0:0,sit:s});OR([1.9,2.0,1.4],[3.0,-.2,.25],[2.3,.15,.2],io(u),46,lerp(.04,-.03,u))},'l'],
// (BOOM)   the soup goes up, up, up
[@21e+24,(f,u)=>{const h=@21e+26,t=(f-h)/30;SHO(f,[0,1,-3],15);GUN(f,h,1.16,'rst',1.3);HOUS(f,h);EAT(f,-.5,-.6,{n:'old',on:1,sp:0,tab:1},{open:1,brow:1,mouth:.8,l:'up',r:'up'});P.bow0.visible=false;BWU(t);BTN(f,1.9,1.4,-.25,1);const k=io(u);C(add([lerp(1.2,-.4,k),1.6,lerp(10.4,11.4,k)],SHOT(f,h,.26)),[0,lerp(2.6,8.5,k),-4],62,lerp(.03,-.05,k))},'z'],
// (beep... beep...)   the first soup in orbit
[@21e+58,(f,u)=>{SPC(f,[0,0,0],8);ORB(f,u);OR([0,.6,0],[9.0,-.6,1.8],[6.0,.15,.7],io(u),52,lerp(.10,-.05,u))},'u'],
// (he looks up with an empty spoon)
[@21e+98,(f,u)=>{SHO(f,[0,1,0],7);GUN(f,null,1.16,'rst');EAT(f,0,.2,{n:'old',on:1,sip:.0},{open:1,brow:.6,sad:.8,frown:1,nod:-.42,gy:.8,tilt:.05*Math.sin(f*.1)});P.bow0.visible=false;BTN(f,1.5,.5,-.25,1);PIGB(f,1.5,1.83,.42,0,{sit:1,up:1});C([lerp(.9,.3,io(u)),lerp(1.5,1.6,u),lerp(7.0,6.4,u)],[.6,lerp(1.9,2.1,u),0],52,lerp(-.03,.03,u))},'d'],
];
