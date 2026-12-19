# Mete los huesitos de los animalitos de la isla (v313, ronda 1 de animaciones): python3 meter_huesos_isla.py juego.html huesos_isla.json
# Cada animalito de la isla (conejito, osito, cerdito, gatito, ovejita, patito y ositos de gomita) se vuelve una piel con huesitos (SkinnedMesh):
# sus patitas, bracitos, alitas, orejitas, cabeza y colita giran desde sus uniones y la piel de las uniones se estira suavecito.
# Los ojitos siguen a la cabeza. De lejos se calculan uno de cada 3 cuadros. Si ya estaba, solo cambia los huesitos.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
if "const CRIT_HUESOS=" in s:
  a=s.index("const CRIT_HUESOS=")+len("const CRIT_HUESOS="); b=s.index(";\nconst CRIT_PESOS",a); s=s[:a]+json.dumps(D,separators=(',',':'))+s[b:]; open(HTML,'w').write(s); print('listo: huesitos cambiados'); sys.exit()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:80],s.count(o)); s=s.replace(o,n)
rp("const critters=[];\n","""// v313: los animalitos de la isla tienen huesitos por dentro (herramientas/modelos/pesos_isla.py): una sola piel que los sigue. Cada patita, bracito,
// alita, orejita, la cabeza y la colita se mueven completas y firmes desde su unión; solo la piel de las uniones se estira suavecito (nada se despega).
// Huesos: [nombre, x, y, z (su unión), papá]; bolitas: [hueso, centro (3), tamaño (3), giro (9)]. Al cargar, cada punto de la piel es del hueso
// de la bolita más cercana; cerca de las uniones se reparte entre los dos (la piel se estira) y nunca con poquito (menos de 12 %%): las patitas van firmes
const CRIT_HUESOS=%s;
const CRIT_PESOS=new Map();   // (los mismos pesos para todos los colores del mismo animalito)
function critPesos(kind,g,D){ const P=g.attributes.position, n=P.count, key=kind+'|'+n; let r=CRIT_PESOS.get(key); if(r) return r;
  const BL=D.blobs, NB=D.bones.length, T=D.cola, w=new Float32Array(NB), dd=new Float32Array(BL.length), idx=new Uint8Array(n*4), wt=new Uint8Array(n*4), ord=[...Array(NB).keys()];
  for(let i=0;i<n;i++){ const x=P.getX(i), y=P.getY(i), z=P.getZ(i); let dmin=1e9;
    for(let j=0;j<BL.length;j++){ const b=BL[j], vx=x-b[1], vy=y-b[2], vz=z-b[3], lx=(vx*b[7]+vy*b[10]+vz*b[13])/b[4], ly=(vx*b[8]+vy*b[11]+vz*b[14])/b[5], lz=(vx*b[9]+vy*b[12]+vz*b[15])/b[6]; dd[j]=Math.sqrt(lx*lx+ly*ly+lz*lz); if(dd[j]<dmin) dmin=dd[j]; }
    w.fill(0); for(let j=0;j<BL.length;j++) w[BL[j][0]]+=Math.exp(-(dd[j]-dmin)/.1);
    if(T && (T.z!==undefined ? z<T.z : (Math.hypot(x-T.c[0],y-T.c[1],z-T.c[2])<T.r && z<T.zmax))){ w.fill(0); w[T.b]=1; }   // (la colita sin bolita: por dónde está)
    let s=0; for(let j=0;j<NB;j++) s+=w[j]; let s2=0; for(let j=0;j<NB;j++){ w[j]/=s; if(w[j]<.12) w[j]=0; s2+=w[j]; }
    ord.sort((a,b)=>w[b]-w[a]); let acc=0;
    for(let q=0;q<4;q++){ const j=ord[q], v=q===3?255-acc:Math.round(w[j]/s2*255); idx[i*4+q]=j; wt[i*4+q]=Math.max(0,Math.min(255-acc,v)); acc+=wt[i*4+q]; } wt[i*4]+=255-acc; }
  r={idx, wt}; CRIT_PESOS.set(key,r); return r; }
function critHuesos(kind,body){ const D=CRIT_HUESOS[kind]; if(!D) return null; const m=body.children.find(o=>o.isMesh); if(!m) return null; const g=m.geometry;
  if(!g.attributes.skinIndex){ const W=critPesos(kind,g,D); g.setAttribute('skinIndex',new THREE.BufferAttribute(W.idx,4)); g.setAttribute('skinWeight',new THREE.BufferAttribute(W.wt,4,true)); }
  const bones=D.bones.map(()=>new THREE.Bone()), by={};
  D.bones.forEach(([nm,x,y,z,p],i)=>{ const b=bones[i]; by[nm]=b; if(p<0) b.position.set(x,y,z); else { const q=D.bones[p]; b.position.set(x-q[1],y-q[2],z-q[3]); bones[p].add(b); } });
  const sm=new THREE.SkinnedMesh(g,m.material); sm.castShadow=m.castShadow; sm.receiveShadow=m.receiveShadow; sm.add(bones[0]); body.remove(m); body.add(sm);
  sm.updateMatrixWorld(true); sm.bind(new THREE.Skeleton(bones)); const h=D.bones.find(q=>q[0]==='cabeza');
  return {m:sm, b:by, root:bones[0], hm:new THREE.Matrix4(), hInv:new THREE.Matrix4().makeTranslation(-h[1],-h[2],-h[3])}; }
// cómo se mueve cada uno (k: qué tanto camina, de 0 quieto a 1). Giros chiquitos: las patitas nunca se doblan feo ni se meten en el cuerpo.
// Al girar en x, + lleva la punta hacia atrás (patitas) o hacia abajo (la cabeza); en z, + lleva hacia afuera el bracito/alita derecho
function critAnim(c,t,k){ const S=c.sk, B=S.b, p=c.phase||0, ph=c.ph, kd=c.kind, idle=1-k;
  const tw=(a,b)=>Math.max(0,Math.sin(t*a+ph[2])*Math.sin(t*b+ph[3])-.82)*5.5;   // de vez en cuando (de 0 a 1)
  const br=Math.sin(t*2.2+ph[0]); B.cuerpo.scale.set(1,1+.018*br,1+.01*br);   // respira
  const look=Math.sin(t*.37+ph[1])*Math.sin(t*.13+ph[0])*.35*idle, et=tw(1.1,.27);   // mira a los lados (quieto) y mueve una orejita
  const R=(n,x,y,z)=>{ const b=B[n]; if(b) b.rotation.set(x,y,z); };
  if(kd==='conejo'){ const u=Math.sin(p*1.15), h=Math.abs(u)*k, up=Math.cos(p*1.15)*Math.sign(u)*k;   // saltitos: atrás empujan, adelante se estiran
    R('pata_tras_d',.55*h+.15*up,0,0); R('pata_tras_i',.55*h+.15*up,0,0); R('pata_del_d',-.45*h,0,0); R('pata_del_i',-.45*h,0,0);
    R('cabeza',-.06*h+Math.sin(t*7+ph[1])*.03*idle,look,0); R('oreja_d',-.2*up-.3*et,0,0); R('oreja_i',-.2*up,0,0); R('cola',-.2*up,Math.sin(t*5+ph[2])*.2,0); }
  else if(kd==='osito'||kd==='osoGoma'){ const s=Math.sin(p)*k, wv=tw(.9,.23);   // en 2 patitas, los bracitos al revés que las piernas
    R('pierna_d',.42*s,0,0); R('pierna_i',-.42*s,0,0); R('brazo_d',-.5*s,0,.06+.55*wv*idle); R('brazo_i',.5*s,0,-.06);
    R('cabeza',.04*Math.abs(s),look,.05*s); R('oreja_d',0,0,-.15*et); R('oreja_i',0,0,0); R('cola',0,.2*s,0); }
  else if(kd==='pato'){ const pd=Math.sin(t*5.5+ph[0]), fl=tw(.8,.21)*Math.abs(Math.sin(t*16));   // patalea en el agua y a veces aletea
    R('pierna_d',.5*pd,0,0); R('pierna_i',-.5*pd,0,0); R('ala_d',0,0,.06+.35*fl); R('ala_i',0,0,-.06-.35*fl);
    R('cabeza',.07*Math.sin(t*1.6+ph[1]),look,0); R('cola',0,.25*Math.sin(t*2.7+ph[2]),0); }
  else { const A=kd==='gatito'?.42:.34, s=Math.sin(p)*k, s2=Math.sin(2*p)*k;   // en 4 patas, en cruz
    R('pata_del_d',A*s,0,0); R('pata_tras_i',A*s,0,0); R('pata_del_i',-A*s,0,0); R('pata_tras_d',-A*s,0,0);
    R('cabeza',(kd==='ovejita'?.08:.04)*s2+(kd==='cerdito'?Math.sin(t*7)*.035*idle:0),look,0); R('oreja_d',0,0,-(kd==='ovejita'?.25:.15)*et-.05*s2); R('oreja_i',0,0,.05*s2);
    if(kd==='gatito') R('cola',.1*Math.sin(t*.9+ph[1]),.45*Math.sin(t*1.3+ph[2])*(.4+.6*idle),0); else if(kd==='cerdito') R('cola',.25*s2+.08*Math.sin(t*3),0,0); else R('cola',0,.3*Math.sin(t*3+ph[2]),0); }
  S.root.updateMatrix(); B.cabeza.updateMatrix(); S.hm.multiplyMatrices(S.root.matrix,B.cabeza.matrix).multiply(S.hInv); }   // (para que los ojitos sigan a la cabeza)
const critters=[];
"""%json.dumps(D,separators=(',',':')))
rp("    const {g,body}=build(def,A,B,!!def.gummy); const s=opts.scale||1; g.scale.setScalar(s);","    const {g,body}=build(def,A,B,!!def.gummy), sk=critHuesos(kind,body); const s=opts.scale||1; g.scale.setScalar(s);   // v313: con huesitos (ver critHuesos)")
rp("    critters.push({kind, def, g, body, home, R, s,","    critters.push({kind, def, g, body, sk, home, R, s,")
rp("      c.g.updateMatrix(); c.body.updateMatrix(); head=_cm.multiplyMatrices(c.g.matrix,c.body.matrix);",
   "      if(c.sk && !(c.ljFar && (CRIT_FR+ci)%3)) critAnim(c,t,Math.min(1,spd*1.2));   // v313: sus huesitos (de lejos, uno de cada 3 cuadros)\n      c.g.updateMatrix(); c.body.updateMatrix(); head=_cm.multiplyMatrices(c.g.matrix,c.body.matrix); if(c.sk) head.multiply(c.sk.hm);   // (los ojitos siguen a la cabeza)")
open(HTML,'w').write(s); print('listo:',len(D),'animalitos con huesitos')
