// Personnages, decors et effets reutilisables. T (temps global en s) est fourni par rendu.js.
const D=require('./draw.js');const {g,INK,cl,lerp,ss,hash,back,mix,S,L,E,R,lg,glow,at,limb}=D;
const d3=require('d3-geo'),topo=require('topojson-client');const rd=n=>JSON.parse(require('fs').readFileSync(require('path').join(__dirname,'../node_modules/world-atlas',n)));
const wl=rd('countries-110m.json'),wd=rd('countries-50m.json');const lo=topo.feature(wl,wl.objects.land),hi=topo.feature(wd,wd.objects.land),bo=topo.mesh(wl,wl.objects.countries,(a,b)=>a!==b);
globalThis.T=0;const SK='#d79a72',SH='rgba(60,20,70,.34)';
const cam=(z,x=540,y=860,r=0)=>{g.translate(540,860);g.rotate(r);g.scale(z,z);g.translate(-x,-y)};
const shake=a=>g.translate((hash(Math.floor(T*30))-.5)*2*a,(hash(Math.floor(T*30)+77)-.5)*2*a);
const bg=c=>{g.fillStyle=c;g.fillRect(-900,-900,2900,3700)};
const txt=(s,x,y,z,c,w=20)=>{g.font=`${z}px Pop`;g.textAlign='center';g.lineJoin='round';g.lineWidth=w;g.strokeStyle=INK;g.strokeText(s,x,y);g.fillStyle=c;g.fillText(s,x,y)};
function sky(k,red=0){bg(lg(0,1250,mix(mix('#3f8fd0','#17121f',k),'#3a0b14',red),mix(mix('#8cc9e6','#2a1d2c',k),'#8c1f1a',red),mix(mix('#ffe3ad','#6b3330',k),'#ff6a2a',red)));if(k<.5){const q=g.createRadialGradient(860,260,0,860,260,420);q.addColorStop(0,'rgba(255,246,205,.95)');q.addColorStop(.25,'rgba(255,240,185,.55)');q.addColorStop(1,'rgba(255,236,170,0)');g.save();g.globalAlpha=1-2*k;g.fillStyle=q;g.fillRect(400,-200,900,900);E(860,260,82,82,{f:'#fff3c4',w:0});g.restore()}}
// nuage en boules
function puffs(list,c1,c2,c3){for(const p of list){g.fillStyle=INK;g.beginPath();g.arc(p[0],p[1],p[2]+9,0,7);g.fill()}for(const p of list){g.fillStyle=c1;g.beginPath();g.arc(p[0],p[1],p[2],0,7);g.fill()}
 for(const p of list){g.fillStyle=c2;g.beginPath();g.arc(p[0]-p[2]*.12,p[1]-p[2]*.16,p[2]*.78,0,7);g.fill()}for(const p of list){g.fillStyle=c3;g.beginPath();g.arc(p[0]-p[2]*.25,p[1]-p[2]*.32,p[2]*.42,0,7);g.fill()}}
function column(x,y,h,s){// h 0..1
 const l=[];const n=26;for(let i=0;i<n;i++){const u=i/n;if(u>h)break;l.push([x+(hash(i)-.5)*70*s+Math.sin(T*2+i)*10,y-u*760*s,(70+u*60+hash(i+9)*40)*s])}
 const m=ss(.55,1,h);if(m>0)for(let i=0;i<34;i++){const a=(hash(i*3)-.5)*2;l.push([x+a*760*s*m,y-(700+hash(i*7)*240-Math.abs(a)*110)*s+Math.sin(T*1.7+i)*9,(110+hash(i*5)*90)*s*(.4+.6*m)])}
 puffs(l,'#241a2a','#4a3a48','#7a6268');}
function vesuve(x,y,s,o={}){at(x,y,s,0,()=>{const k=o.k||0;
 if(o.col){glow(0,-520,520,'#ff5a1e',.8);column(0,-520,o.col,1)}
 S([[-760,60],[-470,-120],[-230,-380],[-70,-560],[70,-560],[240,-370],[480,-110],[780,60]],{f:lg(-560,60,mix('#5d7f52','#2b1f2e',k),mix('#86a85a','#3a2a33',k)),w:10,sh(){S([[60,-600],[900,-600],[900,100],[160,100],[210,-140],[110,-330]],{f:'rgba(20,20,70,.3)',w:0});for(let i=0;i<34;i++)E(-520+hash(i)*1000,-20-hash(i+40)*230,24+hash(i+4)*20,16,{f:mix('#4b7046','#241a28',k),w:5});
  for(const q of [[-300,-250,-420,-60],[30,-480,-20,-240],[260,-250,330,-40]])L([[q[0],q[1]],[q[0]+20,(q[1]+q[3])/2],[q[2],q[3]]],{w:6,s:'rgba(20,15,40,.4)'});
  if(o.magma){g.globalAlpha=o.magma;S([[-46,-600],[46,-600],[60,-300],[110,-120],[300,20],[340,200],[-340,200],[-300,20],[-110,-120],[-60,-300]],{f:lg(-560,100,'#ffe06a','#ff7a1e','#c4161a'),w:12});for(let i=0;i<10;i++){const q=(T*.6+hash(i))%1;E((hash(i*3)-.5)*220*(1-q)+0,60-q*600,16-8*q,16-8*q,{f:'#fff0a0',w:0})}g.globalAlpha=1}
  if(0)for(const q of [-1,1])L([[q*30,-560],[q*70,-430],[q*50,-300],[q*170,-150]],{w:34,s:'#ff6a1e'})}});
 E(0,-560,72,18,{f:o.col||o.magma?'#ffb040':mix('#6d6a55','#241a28',k),w:9});
 if(o.col)for(let i=0;i<26;i++){const q=(T*.9+hash(i))%1,a=(hash(i*5)-.5)*2;const px=a*620*q,py=-560-900*q*(1.1-q)*(1+hash(i));L([[px-a*26,py+30],[px,py]],{w:12,s:'#ffb040'});E(px,py,11,11,{f:'#3a1a1e',w:0})}
})}
function house(x,y,w,h,c,k,o={}){const t=q=>mix(q,'#231828',k*.75);R(x,y-h,w,h,{f:lg(y-h,y,t(c),t(mix(c,'#7a3a3a',.35))),sh(){R(x,y-h*.32,w,h*.32,{f:t('#8e2f2a'),w:6});R(x+w*.68,y-h,w*.4,h,{f:SH,w:0});for(let i=0;i<4;i++)L([[x+w*hash(i+x),y-h*.9+i*h*.13],[x+w*hash(i+x)+26,y-h*.9+i*h*.13]],{w:4,s:'rgba(40,20,40,.3)'})}});
 S([[x-34,y-h+6],[x+26,y-h-w*.2],[x+w-26,y-h-w*.2],[x+w+34,y-h+6]],{f:t('#c65a35'),sm:false,sh(){for(let i=-1;i<w/30+2;i++)L([[x-20+i*32,y-h+14],[x+10+i*30,y-h-w*.2]],{w:5,s:'rgba(80,20,30,.55)'})}});
 if(o.door!==0){R(x+w*.3,y-h*.55,w*.3,h*.55,{f:o.lit?'#ffb347':t('#3a2030'),w:8})}if(h>300)R(x+w*.14,y-h*.84,w*.16,h*.13,{f:o.lit?'#ffce6a':t('#3a2030'),w:7})}
function street(k,o={}){sky(k,o.red||0);if(o.col&&k<.98){}vesuve(540,900,.72,{k,col:o.col,lava:o.col});
 house(-60,1010,250,330,'#e8b765',k);house(900,1010,260,350,'#e2a05a',k);house(170,980,170,220,'#f0d8a8',k);house(745,980,170,230,'#d98a62',k);
 const t=q=>mix(q,'#1d1524',k*.7);S([[330,980],[750,980],[1700,2100],[-620,2100]],{f:lg(980,1920,t('#b9a48c'),t('#8a7468')),sm:false,sh(){for(let r=0;r<9;r++){const y=990+r*r*13+r*12,h=26+r*26,w=74+r*46;for(let i=-9;i<10;i++)S([[540+i*w+(r%2)*w/2+6,y+4],[540+(i+1)*w+(r%2)*w/2-6,y+2],[540+(i+1)*w+(r%2)*w/2-2,y+h],[540+i*w+(r%2)*w/2+2,y+h+2]],{f:hash(i*7+r*31)>.5?t('#c8b59c'):t('#a8937e'),w:5})}}});
 house(-330,1500,480,820,'#d9593c',k,{lit:o.lit});house(935,1500,480,860,'#e9b25a',k,{lit:o.lit});}
function eye(x,y,o){const w=o.sc?46:40,h=(o.sc?48:33)*(1-(o.lid||0));E(x,y,w,Math.max(4,h),{f:'#fbf6ee',w:8,sh(){const l=o.look||[0,0];E(x+l[0]*15,y+l[1]*12,o.sc?15:21,o.sc?16:23,{f:'#5a3420',w:5});E(x+l[0]*15,y+l[1]*12,o.sc?7:11,o.sc?7:12,{f:'#0c0612',w:0});E(x+l[0]*15-6,y+l[1]*12-8,6,6,{f:'#fff',w:0});R(x-60,y-h-6,120,h*.45,{f:'rgba(60,20,70,.25)',w:0})}})}
function man(x,y,s,o={}){at(x,y,s,o.rot||0,()=>{const tu=o.tunic||'#efe6d2',hc=o.hair||'#3a2118',sk=o.skin||SK;
 if(o.body!==0){S([[-64,150],[-190,208],[-262,300],[-300,760],[300,760],[262,300],[190,208],[64,150]],{f:tu,w:11,sh(){R(80,100,400,800,{f:SH,w:0});for(const q of [-150,-60,50,150])L([[q,300],[q*1.15,520],[q*1.3,800]],{w:6,s:'rgba(70,40,80,.35)'});if(o.sash)L([[-230,240],[0,420],[260,800]],{w:90,s:o.sash});if(o.apron)R(-150,400,300,500,{f:'#c79a62',w:9});}});S([[-62,90],[62,90],[76,180],[0,226],[-76,180]],{f:sk,w:10,sh(){R(-90,80,180,60,{f:SH,w:0})}})}
 for(const k of [-1,1])E(k*150,14,30,42,{f:sk,w:9});
 S([[-146,-30],[-128,-130],[0,-172],[128,-130],[146,-30],[132,78],[74,154],[0,176],[-74,154],[-132,78]],{f:sk,w:11,sh(){
   S([[60,-200],[260,-200],[260,240],[30,240],[96,120],[112,-40]],{f:SH,w:0});for(const k of [-1,1])E(k*88,70,34,20,{f:'rgba(215,70,60,.28)',w:0});
   if(o.beard)S([[-170,10],[-122,34],[-96,84],[-40,72],[0,80],[40,72],[96,84],[122,34],[170,10],[160,230],[-160,230]],{f:hc,w:7});if(o.flour)for(let i=0;i<9;i++)E(-90+hash(i)*170,-80+hash(i+5)*170,9+hash(i)*9,7,{f:'rgba(255,255,255,.65)',w:0})}});
 if(o.hat){S([[-150,-96],[-138,-250],[0,-286],[138,-250],[150,-96]],{f:'#2c2434',w:11,sh(){R(-200,-140,400,40,{f:'#7a2430',w:0});R(60,-300,200,300,{f:'rgba(0,0,0,.3)',w:0})}});S([[-230,-92],[0,-128],[230,-92],[210,-62],[0,-84],[-210,-62]],{f:'#362c40',w:10})}
 else if(o.bald){for(const k of [-1,1])E(k*142,-34,24,52,{f:hc,w:9})}
 else{const c=[];for(let i=0;i<13;i++){const a=Math.PI*(1.0+i/12);c.push([Math.cos(a)*142,-46+Math.sin(a)*118,40+hash(i)*12])}for(let i=0;i<7;i++)c.push([-92+i*31,-128-hash(i)*22,42]);puffs(c,mix(hc,'#0c0612',.35),hc,mix(hc,'#a8643c',.35))}
 for(const k of [-1,1]){eye(k*60,0,{sc:o.sc,look:o.look,lid:o.lid});const u=o.sc?-74:-50;L(o.sc?[[k*20,u-6],[k*60,u-10],[k*104,u+16]]:o.angry?[[k*18,u+18],[k*60,u],[k*102,u-6]]:[[k*20,u+4],[k*60,u-8],[k*102,u+8]],{w:15,s:mix(hc,'#0c0612',.4)})}
 S([[-12,20],[-26,58],[0,70],[26,58],[12,20]],{f:sk,w:0});L([[8,14],[24,56],[-4,68],[-22,58]],{w:7});
 const m=o.mouth||'smile';if(o.stache)S([[0,84],[-70,78],[-110,104],[-60,116],[0,102],[60,116],[110,104],[70,78]],{f:hc,w:8});
 if(m=='smile')S([[-50,106],[0,116],[50,106],[24,142],[-24,142]],{f:'#fbf2e6',w:8});if(m=='flat')L([[-36,118],[36,114]],{w:10});if(m=='o')E(0,122,30,34,{f:'#3a0a18',w:9});
 if(m=='scream')S([[-52,96],[0,86],[52,96],[44,160],[0,174],[-44,160]],{f:'#3a0a18',w:9,sh(){R(-60,80,120,26,{f:'#fbf2e6',w:5});E(0,170,34,22,{f:'#d0485a',w:0})}});
 if(m=='talk')E(0,120,34,8+20*Math.abs(Math.sin(T*13)),{f:'#3a0a18',w:8});
})}
const arm=(p,c,sl)=>{limb(p,52,c);if(sl){limb(p.slice(0,2),84,sl)}E(p[p.length-1][0],p[p.length-1][1],36,34,{f:c,w:9})};
// pain rond a 8 parts, vu de dessus
function loaf(x,y,r,c='#d08a3c',sq=1){at(x,y,1,0,()=>{g.scale(1,sq);E(0,0,r,r,{f:c,w:Math.max(5,r*.11),sh(){E(-r*.2,-r*.25,r*.72,r*.66,{f:mix(c,'#ffe0a0',.35),w:0})}});for(let i=0;i<4;i++){const a=i*Math.PI/4+.2;L([[Math.cos(a)*r*.86,Math.sin(a)*r*.86],[-Math.cos(a)*r*.86,-Math.sin(a)*r*.86]],{w:Math.max(4,r*.09),s:mix(c,INK,.72)})}E(0,0,r*.17,r*.17,{f:mix(c,INK,.5),w:0})})}
function oven(k,o={}){const t=q=>mix(q,'#120c1c',k);bg(lg(0,1900,t('#7a4a3c'),t('#4a2c34')));for(let r=0;r<17;r++)for(let i=-1;i<8;i++)if(hash(r*17+i)>.45)R(i*170+(r%2)*80,r*118-40,150,96,{f:t(hash(r+i*9)>.5?'#8f5a46':'#6f4238'),w:5,s:t('#3a2028')});
 S([[90,1300],[90,700],[230,380],[540,250],[850,380],[990,700],[990,1300]],{f:t('#b8694a'),w:14,sm:false,sh(){for(let r=0;r<10;r++)for(let i=0;i<9;i++)R(60+i*120+(r%2)*60,240+r*106,112,98,{f:t(hash(r*7+i*3)>.5?'#c4785a':'#a45c42'),w:6,s:t('#5a2c2c')})}});
 const a=[[230,1130],[230,790],[330,610],[540,540],[750,610],[850,790],[850,1130]];S(a.map(([x,y])=>[540+(x-540)*1.16,840+(y-840)*1.13]),{f:t('#8a7a78'),w:12,sm:false});
 S(a,{f:o.fire?lg(560,1130,'#5a1414','#e2571c','#ffc04a'):lg(560,1130,'#08050e','#1c1220'),w:12,sm:false,sh(){if(o.fire)for(let i=0;i<9;i++){const x=250+i*72,h=(210+90*Math.sin(T*9+i*2)+hash(i)*110)*o.fire;S([[x-62,1000],[x-34,1000-h*.55],[x+12*Math.sin(T*11+i),1000-h],[x+36,1000-h*.5],[x+62,1000]],{f:i%2?'#ff9a2a':'#ffd65a',w:0})}
  const c=o.cold?'#2c2430':'#d08a3c';for(let r=0;r<3;r++)for(let i=0;i<5+r;i++){const id=r*7+i;if(o.n!=null&&id>=o.n)continue;loaf(540+(i-(4+r)/2)*(112+r*8),930+r*76,58+r*6,c,.55)}}});
 S([[60,1130],[1020,1130],[1060,1220],[20,1220]],{f:t('#a08f88'),sm:false,w:12});if(o.fire)glow(540,850,760,'#ff8a2a',.5*o.fire)}
function stones(n,sp,big=1){for(let i=0;i<n;i++){const z=.5+hash(i*3)*1.1*big,y=((hash(i)*2300+T*sp*z)%2300)-200,x=hash(i*7)*1300-110-(y*.1);L([[x+8*z,y-90*z],[x,y-14]],{w:5*z,s:'rgba(220,180,170,.35)'});S([[x-17*z,y],[x-6*z,y-16*z],[x+14*z,y-10*z],[x+18*z,y+8*z],[x-2*z,y+17*z]],{f:'#b7a49c',w:5*z})}}
function runner(x,y,s,p){at(x,y,s,.14,()=>{const leg=q=>{const a=Math.sin(p+q),b=Math.cos(p+q);const kx=a*95,ky=150-Math.max(0,b)*46;return [[0,0],[kx+18,ky],[kx+(a<0?-120:10)-20,ky+(a<0?86:150)-Math.max(0,b)*60]]};const ar=q=>{const a=Math.sin(p+q);return [[0,-250],[a*92-20,-150],[a*92+76,-190+a*-20]]};
 const l1=leg(Math.PI);limb(l1,46,mix(SK,INK,.3));limb(ar(0),38,mix(SK,INK,.3));
 S([[-70,-280],[60,-290],[84,-120],[110,40],[-120,50],[-90,-120]],{f:'#efe6d2',w:11,sh(){S([[-140,-300],[-20,-300],[-40,60],[-160,60]],{f:SH,w:0});R(-120,-110,260,26,{f:'#8a4a2a',w:6})}});
 const l2=leg(0);limb(l2,50,SK);for(const l of [l2]){E(l[2][0]+18,l[2][1]+8,40,20,{f:'#7a4526',w:9})}limb(ar(Math.PI),42,SK);man(26,-400,.72,{body:0,beard:1,sc:1,mouth:'scream',look:[-.9,-.2],rot:0,flour:1})})}
// globe(t,{stop,tours,zoom,lon,lat,nom,date,dateA}) ou globe(t,{libre:1}) pour un globe qui tourne sans s'arreter
function globe(t,o={}){const {stop=.45,tours=.8,zoom=.45,lon=0,lat=20,nom='',date='',dateA=99,libre:dir}=o;const u=cl(t/stop),turn=dir?-t*260:(1-u)*(1-u)*(1-u*.15)*tours*360,z=dir?0:ss(stop+.02,stop+zoom,t),R0=430*(1+z*3.2),hit=!dir&&t>stop?Math.max(0,1-(t-stop)*3.2):0;
 bg(lg(0,1900,'#0b0b26','#26194a','#0d0a20'));for(let i=0;i<90;i++){g.fillStyle=`rgba(235,230,255,${.25+.6*Math.abs(Math.sin(T*1.5+i))})`;const q=3+hash(i)*5;g.fillRect(hash(i+3)*1080,hash(i+70)*1920,q,q)}shake(hit*16);const cy=760;glow(540,cy,R0*1.5,'#5f9be0',.5);
 const pr=d3.geoOrthographic().scale(R0).translate([540,cy]).rotate([-lon+turn,-(dir?25:lerp(lat*.6,lat,ss(.3,1,u))),0]).clipAngle(90).precision(.5),pa=d3.geoPath(pr,g);
 g.save();g.beginPath();g.arc(540,cy,R0,0,7);const q=g.createRadialGradient(540-R0*.35,cy-R0*.4,R0*.1,540,cy,R0*1.05);q.addColorStop(0,'#4a92cf');q.addColorStop(.6,'#24568f');q.addColorStop(1,'#12295a');g.fillStyle=q;g.fill();g.clip();
 g.beginPath();pa(d3.geoGraticule10());g.strokeStyle='rgba(170,210,255,.13)';g.lineWidth=4;g.stroke();const la=u<.8||dir?lo:hi;g.lineJoin='round';g.beginPath();pa(la);g.fillStyle='#d9b878';g.fill();g.strokeStyle=INK;g.lineWidth=8;g.stroke();if(z<.3){g.beginPath();pa(bo);g.strokeStyle='rgba(90,50,40,.35)';g.lineWidth=3;g.stroke()}
 const q2=g.createRadialGradient(540-R0*.2,cy-R0*.22,R0*.45,540,cy,R0*1.02);q2.addColorStop(0,'rgba(0,0,0,0)');q2.addColorStop(1,'rgba(8,4,40,.6)');g.fillStyle=q2;g.fillRect(0,-200,1080,2300);g.restore();g.beginPath();g.arc(540,cy,R0,0,7);g.strokeStyle=INK;g.lineWidth=12;g.stroke();
 if(!dir&&t>stop){const b=back((t-stop)*4),pu=(T*1.4)%1;glow(540,cy,260,'#ff4a2a',.8);g.globalAlpha=1-pu;E(540,cy,40+pu*150,40+pu*150,{w:10,s:'#ff5a3a'});g.globalAlpha=1;S([[540,cy],[540-52*b,cy-100*b],[540,cy-168*b],[540+52*b,cy-100*b]],{f:'#e8352a',w:11});E(540,cy-104*b,18*b,18*b,{f:'#fff',w:6});at(540,430,b,-.04,()=>txt(nom,0,0,Math.min(190,1150/Math.max(1,nom.length)),'#ffd23f',34))}
 if(!dir&&t>dateA)at(540,1150,back((t-dateA)*4),.03,()=>txt(date,0,0,130,'#fff',28))}
module.exports={...D,cam,shake,bg,txt,sky,puffs,column,vesuve,house,street,eye,man,arm,loaf,oven,stones,runner,globe,SK,SH};
