// Larmes 3D : deux filets qui coulent sur les joues en suivant la peau (meme bouche ouverte), gouttes qui tombent du menton, flaque aux pieds.
// const la=larmes(S.scene); puis a chaque image, APRES jouer(), tete() et mimique() : la.anime(perso,t,force)   force : 0 = rien, .4 = une larme fine, 1 = gros chagrin
// options de anime : {avance:0..1 (le filet descend de l'oeil au menton), flaque:0..1.5 (rayon en metres, 0 = aucune), sol:0 (hauteur du sol)}
import {THREE,cl,hasard as H} from '/m/lib.js';
const V3=THREE.Vector3,LI=34,CO=9;
// triangles de la peau devant le visage, dans le repere de la tete (y haut, z devant)
function peau(q,inv){const F=[];for(const m of q.maillages){if(!m.morphTargetDictionary)continue;const g=m.geometry,ix=g.index?.array,n=ix?ix.length:g.attributes.position.count,ms=Array.isArray(m.material)?m.material:[m.material],v=new V3(),vu=new Map();
    const P=i=>{if(!vu.has(i)){m.getVertexPosition(i,v).applyMatrix4(m.matrixWorld).applyMatrix4(inv);vu.set(i,[v.x,v.y,v.z])}return vu.get(i)};
    const gr=g.groups.length?g.groups:[{start:0,count:n,materialIndex:0}];
    for(const G of gr){if(/opacity|helmet/i.test(ms[G.materialIndex]?.name||''))continue;for(let i=G.start;i<Math.min(n,G.start+G.count);i+=3){const t=[0,1,2].map(k=>ix?ix[i+k]:i+k);if(t.every(k=>{const p=P(k);return p[2]>.0&&Math.abs(p[0])<.09&&p[1]>-.12&&p[1]<.12}))F.push([m,...t])}}}
  return F}
// coin de l'oeil : os Bip01 LEye / REye si presents, sinon place moyenne
function oeil(q,c,inv){const b=Object.entries(q.os).find(([n])=>(c>0?/L_?Eye$/i:/R_?Eye$/i).test(n))?.[1];if(!b)return[.034,.075];const v=b.getWorldPosition(new V3()).applyMatrix4(inv);return[Math.abs(v.x),v.y-.0125]}
export function larmes(scene){
  const R=new THREE.Group();scene.add(R);const eau=new THREE.MeshPhysicalMaterial({color:0x8fd8ff,roughness:.04,metalness:0,clearcoat:1,transparent:true,opacity:.8,emissive:0x2f8fd0,emissiveIntensity:.35,side:THREE.DoubleSide});
  const rep=new THREE.Object3D(),filets=[-1,1].map(c=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(LI*CO*3),3));const ix=[];for(let i=0;i<LI-1;i++)for(let j=0;j<CO-1;j++){const a=i*CO+j;ix.push(a,a+CO,a+1,a+1,a+CO,a+CO+1)}g.setIndex(ix);const m=new THREE.Mesh(g,eau);m.frustumCulled=false;m.userData.c=c;R.add(m);return m});
  const N=26,go=new THREE.InstancedMesh(new THREE.LatheGeometry([...Array(15)].map((_,i)=>{const u=i/14;return new THREE.Vector2(Math.sin(Math.PI*u)*Math.pow(1-u,.6)*1.15,u*3.2-1)}),12),eau,N);go.frustumCulled=false;R.add(go);
  const fl=new THREE.Mesh(new THREE.CircleGeometry(1,64),new THREE.MeshPhysicalMaterial({color:0x7cc8ee,roughness:.03,clearcoat:1,transparent:true,opacity:.62,emissive:0x2a7fb0,emissiveIntensity:.18}));fl.rotation.x=-Math.PI/2;{const p=fl.geometry.attributes.position;for(let i=1;i<p.count;i++){const a=Math.atan2(p.getY(i),p.getX(i)),k=1+.1*Math.sin(a*3+1)+.06*Math.sin(a*5+2);p.setXY(i,p.getX(i)*k,p.getY(i)*k*.8)}}fl.receiveShadow=true;R.add(fl);
  const cache=new WeakMap(),o=new THREE.Object3D();
  R.anime=(q,t,force=1,{avance=1,flaque=0,sol=0}={})=>{R.visible=force>0;if(!R.visible)return;force=cl(force,0,1.3);
    q.surTete(rep,0,0);rep.updateMatrixWorld(true);const inv=rep.matrixWorld.clone().invert();
    if(!cache.has(q))cache.set(q,peau(q,inv));const F=cache.get(q),v=new V3(),vu=new Map();
    const P=(m,i)=>{const k=m.id*1e6+i;let r=vu.get(k);if(!r){m.getVertexPosition(i,v).applyMatrix4(m.matrixWorld).applyMatrix4(inv);vu.set(k,r=[v.x,v.y,v.z])}return r};
    const T=F.map(([m,a,b,c])=>[P(m,a),P(m,b),P(m,c)]);
    const z=(x,y)=>{let best=-1;for(const [a,b,c] of T){if(x<Math.min(a[0],b[0],c[0])||x>Math.max(a[0],b[0],c[0])||y<Math.min(a[1],b[1],c[1])||y>Math.max(a[1],b[1],c[1]))continue;const d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1]);if(Math.abs(d)<1e-12)continue;const u=((b[1]-c[1])*(x-c[0])+(c[0]-b[0])*(y-c[1]))/d,w=((c[1]-a[1])*(x-c[0])+(a[0]-c[0])*(y-c[1]))/d;if(u<-1e-4||w<-1e-4||u+w>1.0001)continue;best=Math.max(best,u*a[2]+w*b[2]+(1-u-w)*c[2])}return best};
    const bouts=[];
    for(const f of filets){const c=f.userData.c,p=f.geometry.attributes.position,[ex,y0]=oeil(q,c,inv),X=(k,b)=>c*(ex+.004+.006*b*Math.sin(k*1.9)+.0012*Math.sin(k*13-t*5+c));
      // la machoire : la ou la peau recule d'un coup (sinon le filet saute sur le cou)
      let y1=y0-.092,mx=.003,zp=z(X(.6,1),y0-.068);for(let y=y0-.07;y>y0-.112;y-=.002){const h=z(X((y0-y)/.11,1),y),d=h<0?1:zp-h;if(d>mx){mx=d;y1=y}if(h<0)break;zp=h}y1+=.004;let av=Math.max(.05,z(X(0,1),y0));
      for(let i=0;i<LI;i++){const k=i/(LI-1)*cl(avance,.02,1),y=y0+(y1-y0)*k,xc=X((y0-y)/.11,1);
        const vague=.78+.3*Math.sin(k*17-t*13+c*1.3),bord=Math.min(1,k/.07)*Math.min(1,(1-i/(LI-1))/.05+.35),l=(.0034+.0022*k)*(.45+.65*force)*vague*bord;
        for(let j=0;j<CO;j++){const s=j/(CO-1)*2-1,x=xc+s*l;let h=z(x,y);if(h<av-.012)h=av;else if(j==CO>>1)av=h;p.setXYZ(i*CO+j,x,y,h+.0004+.0042*(.5+.5*force)*vague*bord*Math.sqrt(Math.max(0,1-s*s)))}
        if(i==LI-1)bouts.push(new V3(xc,y,av+.003).applyMatrix4(rep.matrixWorld))}
      p.needsUpdate=true;f.geometry.computeVertexNormals();f.position.copy(rep.position);f.quaternion.copy(rep.quaternion)}
    const n=avance>=1?Math.round(N*cl(force)):0,D=.62;for(let i=0;i<N;i++){const u=((t/D+i/N+H(i))%1)*D,b=bouts[i%2],y=b.y-4.9*u*u*.8;o.position.set(b.x+(H(i,2)-.5)*.012,y,b.z+(H(i,3)-.5)*.01);o.scale.setScalar(i<n&&y>sol+.01?(.0036+.0022*H(i,4))*(.7+.4*force):0);o.updateMatrix();go.setMatrixAt(i,o.matrix)}go.instanceMatrix.needsUpdate=true;
    fl.visible=flaque>0;if(flaque>0){fl.scale.setScalar(flaque*(1+.012*Math.sin(t*9)));fl.position.set(q.g.position.x,sol+.012,q.g.position.z+.12)}};
  return R}
