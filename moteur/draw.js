const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');
GlobalFonts.registerFromPath('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf','Pop');
const W=1080,H=1920,INK='#150e22';const cv=createCanvas(W,H),g=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const hash=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const mix=(a,b,k)=>'#'+[1,3,5].map(i=>Math.round(lerp(parseInt(a.substr(i,2),16),parseInt(b.substr(i,2),16),cl(k))).toString(16).padStart(2,'0')).join('');
const path=(p,sm=true,closed=true)=>{g.beginPath();const n=p.length;if(!sm){p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));if(closed)g.closePath();return}
 const P=i=>closed?p[(i+n)%n]:p[cl(i,0,n-1)];g.moveTo(...p[0]);for(let i=0;i<(closed?n:n-1);i++){const a=P(i-1),b=P(i),c=P(i+1),d=P(i+2);g.bezierCurveTo(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,c[0],c[1])}if(closed)g.closePath()};
const fin=(o)=>{if(o.f){g.fillStyle=o.f;g.fill()}if(o.sh){g.save();g.clip();o.sh();g.restore()}};
const S=(p,o={})=>{path(p,o.sm!==false);fin(o);if(o.w!==0){path(p,o.sm!==false);g.lineWidth=o.w||9;g.strokeStyle=o.s||INK;g.lineJoin='round';g.stroke()}};
const L=(p,o={})=>{path(p,o.sm!==false,false);g.lineWidth=o.w||8;g.strokeStyle=o.s||INK;g.lineCap='round';g.lineJoin='round';g.stroke()};
const E=(x,y,a,b,o={})=>{const d=()=>{g.beginPath();g.ellipse(x,y,Math.max(.1,a),Math.max(.1,b),o.r||0,0,7)};d();fin(o);if(o.w!==0){d();g.lineWidth=o.w||9;g.strokeStyle=o.s||INK;g.stroke()}};
const R=(x,y,w,h,o={})=>S([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],{sm:false,...o});
const lg=(y0,y1,...c)=>{const q=g.createLinearGradient(0,y0,0,y1);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q};
const glow=(x,y,r,c,a=1)=>{g.save();g.globalAlpha=cl(a);g.globalCompositeOperation='lighter';const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()};
const at=(x,y,s,r,f)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);f();g.restore()};
const limb=(p,w,c)=>{L(p,{w:w+16});L(p,{w,s:c})};
module.exports={cv,g,W,H,INK,cl,lerp,ss,hash,back,mix,S,L,E,R,lg,glow,at,limb,path};
