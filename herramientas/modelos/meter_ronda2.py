# Mete las animaciones de la ronda 2 (bosque y meseta, v313): python3 meter_ronda2.py juego.html huesos_ronda2.json
# Venado, conejo del bosque, ardilla y búho: piel con huesitos (aniSkin) y sus ojitos pegados a la cabeza. Peluchito hongo y gaviota (se dibujan
# en grupo): sus puntos se mueven en la tarjeta de video (aniInstMat) con un hueso por punto además del cuerpo. Si ya estaba, solo cambia los huesitos.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ)); D.pop('gaviotaV',None); D.pop('hongo',None)
s=open(HTML).read()
if "const ANI_HUESOS=" in s:
  a=s.index("const ANI_HUESOS=")+len("const ANI_HUESOS="); b=s.index(";\nfunction aniSkin",a); s=s[:a]+json.dumps(D,separators=(',',':'))+s[b:]; open(HTML,'w').write(s); print('listo: huesitos cambiados'); sys.exit()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:90],s.count(o)); s=s.replace(o,n)
G=D['gaviota']['bones']; gp=lambda n:[q for q in G if q[0]==n][0][1:4]
rp("const FORA={list:[], t:0, geo:{}};","""// v313: animaciones con huesitos (ronda 2): huesos y bolitas del venado, el conejo del bosque, la ardilla, el búho y la gaviota (herramientas/modelos/pesos_ronda2.py).
// aniSkin(): una piel con huesitos (SkinnedMesh) que reparte cada punto con critPesos(); hp es la unión de la cabeza (para pegarle los ojitos)
const ANI_HUESOS=%s;
function aniSkin(key,g,mat){ const D=ANI_HUESOS[key]; if(!D||!g) return null;
  if(!g.attributes.skinIndex){ const W=critPesos(key,g,D); g.setAttribute('skinIndex',new THREE.BufferAttribute(W.idx,4)); g.setAttribute('skinWeight',new THREE.BufferAttribute(W.wt,4,true)); }
  const bones=D.bones.map(()=>new THREE.Bone()), by={};
  D.bones.forEach(([nm,x,y,z,p],i)=>{ const b=bones[i]; by[nm]=b; if(p<0) b.position.set(x,y,z); else { const q=D.bones[p]; b.position.set(x-q[1],y-q[2],z-q[3]); bones[p].add(b); } });
  const sm=new THREE.SkinnedMesh(g,mat); sm.add(bones[0]); sm.updateMatrixWorld(true); sm.bind(new THREE.Skeleton(bones)); const h=D.bones.find(q=>q[0]==='cabeza');
  return {m:sm, b:by, root:bones[0], hp:new THREE.Vector3(h[1],h[2],h[3])}; }
// los que se dibujan en grupo (peluchito hongo y gaviota que camina): cada punto trae su hueso y cuánto (hb) y cada copia cómo va (iw: paso, cuánto camina, picotea…).
// piv: dónde está la unión de cada hueso; ang: cuánto gira cada hueso (en x: + lleva la punta hacia atrás o la cabeza hacia abajo)
function aniInstMat(m,key,piv,ang){ const prev=m.onBeforeCompile, pk=m.customProgramCacheKey; m.customProgramCacheKey=()=>(pk?pk.call(m):'')+'|ani-'+key;
  m.onBeforeCompile=(sh,r)=>{ if(prev) prev.call(m,sh,r);
    sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nattribute vec2 hb;\\nattribute vec4 iw;\\nvec3 aniR(vec3 q,float a){ float c=cos(a), s=sin(a); return vec3(q.x,q.y*c-q.z*s,q.y*s+q.z*c); }\\nfloat aniA(int b){ '+ang+' }\\nvec3 aniP(int b){ '+piv+' }')
      .replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>\\n{ int b=int(hb.x+.5); if(b>0 && hb.y>0.) objectNormal=normalize(mix(objectNormal,aniR(objectNormal,aniA(b)),hb.y)); }')
      .replace('#include <begin_vertex>','#include <begin_vertex>\\n{ int b=int(hb.x+.5); if(b>0 && hb.y>0.){ vec3 pv=aniP(b); transformed=mix(transformed,aniR(transformed-pv,aniA(b))+pv,hb.y); } }'); };
  return m; }
function aniHb(g,key){ const D=ANI_HUESOS[key], W=critPesos(key,g,D), n=g.attributes.position.count, hb=new Float32Array(n*2);   // (el hueso que más manda en cada punto, sin contar el cuerpo)
  for(let i=0;i<n;i++){ let bi=0, bw=0; for(let q=0;q<4;q++){ const j=W.idx[i*4+q], w=W.wt[i*4+q]/255; if(j>0 && w>bw){ bw=w; bi=j; } } hb[i*2]=bi; hb[i*2+1]=bw; }
  g.setAttribute('hb',new THREE.BufferAttribute(hb,2)); }
// cómo se mueven los del bosque (k: qué tanto camina, de 0 a 1; eat: qué tanto come pasto)
function forAnim(A,k,eat,climb){ const S=A.sk; if(!S) return; const B=S.b, p=A.ph, kd=A.kind, R=(n,x,y,z)=>{ const b=B[n]; if(b) b.rotation.set(x,y,z); };
  const br=Math.sin(p*2.2); B.cuerpo.scale.set(1,1+.015*br,1+.008*br);   // respira
  const tw=Math.max(0,Math.sin(p*1.1+A.gx)*Math.sin(p*.27+A.gz)-.82)*5.5;   // de vez en cuando (una orejita)
  if(kd==='venado'){ if(A.flee){ const s=Math.sin(p*9)*k; R('pata_del_d',.55*s,0,0); R('pata_del_i',.55*s,0,0); R('pata_tras_d',-.5*s,0,0); R('pata_tras_i',-.5*s,0,0); }   // galopa: las de adelante juntas y las de atrás juntas
      else { const s=Math.sin(p*5)*k; R('pata_del_d',.36*s,0,0); R('pata_tras_i',.36*s,0,0); R('pata_del_i',-.36*s,0,0); R('pata_tras_d',-.36*s,0,0); }   // camina en cruz
    R('cuello',.75*eat,0,0); R('cabeza',.35*eat+.04*Math.sin(p*5)*k,0,0); R('oreja_d',0,0,-.3*tw); R('oreja_i',0,0,.08*Math.sin(p*3)*eat); R('cola',.45*Math.max(0,Math.sin(p*4))*(1-k)+.2*k,0,0); }   // al comer baja el cuello
  else if(kd==='conejo'){ const u=Math.sin(p*10), h=Math.abs(u)*k, up=Math.cos(p*10)*Math.sign(u)*k;   // saltitos
    R('pata_tras_d',.55*h+.15*up,0,0); R('pata_tras_i',.55*h+.15*up,0,0); R('pata_del_d',-.45*h,0,0); R('pata_del_i',-.45*h,0,0);
    R('cabeza',-.06*h+Math.sin(p*7)*.035*(1-k),0,0); R('oreja_d',-.2*up-.3*tw,0,0); R('oreja_i',-.2*up,0,0); R('cola',-.2*up,Math.sin(p*5)*.2,0); }
  else if(kd==='ardilla'){ const nb=Math.max(0,Math.sin(p*.8+A.gx)-.3)/.7*(1-k)*(climb?0:1);   // corre a saltitos, trepa alternando y a ratos mordisquea
    if(climb){ const s=Math.sin(p*12); R('brazo_d',.4*s,0,0); R('brazo_i',-.4*s,0,0); R('pata_tras_d',-.4*s,0,0); R('pata_tras_i',.4*s,0,0); }
    else { const s=Math.sin(p*14)*k; R('brazo_d',-.35*s-.55*nb,0,0); R('brazo_i',-.35*s-.55*nb,0,0); R('pata_tras_d',.4*s,0,0); R('pata_tras_i',.4*s,0,0); }
    R('cabeza',.1*nb*Math.max(0,Math.sin(p*16)),0,0); R('oreja_d',0,0,-.25*tw); R('oreja_i',0,0,0); R('cola',.12*Math.sin(p*1.5)+.15*k*Math.sin(p*14),.12*Math.sin(p*1.1),0); } }
// en el búho: el cuerpo se queda y la cabeza voltea a verte (si es mucho, el cuerpo la sigue despacito); de día la cabeza agachadita
function forOwl(A,awake,dt){ const S=A.sk, B=S.b; let d=Math.atan2(Math.sin(A.hh-A.h),Math.cos(A.hh-A.h)); if(Math.abs(d)>1.3) A.h=lerpAng(A.h,A.hh,1-Math.exp(-dt*.8)); d=Math.atan2(Math.sin(A.hh-A.h),Math.cos(A.hh-A.h));
  const p=A.ph, br=Math.sin(p*(awake?2.2:1.4)), tw=Math.max(0,Math.sin(p*.9+A.gx)*Math.sin(p*.23+A.gz)-.8)*5;
  B.cuerpo.scale.set(1,1+.02*br,1+.012*br); B.cabeza.rotation.set(awake?0:.22,awake?Math.max(-1.4,Math.min(1.4,d)):0,0);
  B.ala_d.rotation.set(0,0,.14*tw*awake); B.ala_i.rotation.set(0,0,-.14*tw*awake); if(B.cola) B.cola.rotation.set(.08*Math.sin(p*.7),0,0); }
const FORA={list:[], t:0, geo:{}};"""%json.dumps(D,separators=(',',':')))
rp("const g=new THREE.Group(), m=new THREE.Mesh(forAnimalGeo(kind),DES_FVC); m.castShadow=true; g.add(m); const E=FORA_EYE[kind], ey=new THREE.Group(); m.add(ey);",
   "const g=new THREE.Group(), sk=aniSkin(kind==='conejo'?'conejoB':kind,forAnimalGeo(kind),DES_FVC), m=sk?sk.m:new THREE.Mesh(forAnimalGeo(kind),DES_FVC); m.castShadow=true; g.add(m); const E=FORA_EYE[kind], ey=new THREE.Group(); if(sk){ sk.b.cabeza.add(ey); ey.position.copy(sk.hp).negate(); } else m.add(ey);")
rp("const A=Object.assign({kind, g, m, ey, x, z,","const A=Object.assign({kind, g, m, ey, sk, x, z,")
rp("A.g.position.set(A.x,A.y+(awake?0:Math.sin(A.ph*1.5)*.015),A.z); A.g.rotation.set(0,A.hh,awake?Math.sin(A.ph*.7)*.08:0); A.m.scale.set(1,awake?1:.93,1); continue; }",
   "A.g.position.set(A.x,A.y+(awake?0:Math.sin(A.ph*1.5)*.015),A.z); if(A.sk){ forOwl(A,awake?1:0,dt); A.g.rotation.set(0,A.h,awake?Math.sin(A.ph*.7)*.04:0); } else A.g.rotation.set(0,A.hh,awake?Math.sin(A.ph*.7)*.08:0); A.m.scale.set(1,awake?1:.93,1); continue; }   // (v313: voltea la cabeza)")
rp("      A.g.position.set(A.x,A.y,A.z); A.g.rotation.order='YXZ'; A.g.rotation.set(A.up&&A.climb>.05?-Math.PI/2*.9:0,A.h,0); A.ey.visible=dp<22; continue; }",
   "      A.g.position.set(A.x,A.y,A.z); A.g.rotation.order='YXZ'; A.g.rotation.set(A.up&&A.climb>.05?-Math.PI/2*.9:0,A.h,0); A.ey.visible=dp<22; forAnim(A,1,0,A.up&&A.t>0?1:0); continue; }")
rp("    if(A.kind==='venado'){ if(mv) y+=Math.abs(Math.sin(A.ph*(A.flee?9:5)))*(A.flee?.35:.05); else rx=Math.max(0,Math.sin(A.ph*.6))*.35; }",
   "    let eat=0; if(A.kind==='venado'){ if(mv) y+=Math.abs(Math.sin(A.ph*(A.flee?9:5)))*(A.flee?.35:.05); else { eat=Math.max(0,Math.sin(A.ph*.6)); if(!A.sk) rx=eat*.35; } }   // (v313: con huesitos, al comer baja el cuello)")
rp("    A.ey.visible=A.g.position.distanceToSquared(camera.position)<(A.kind==='venado'?30*30:22*22); } }",
   "    A.ey.visible=A.g.position.distanceToSquared(camera.position)<(A.kind==='venado'?30*30:22*22); forAnim(A,mv?1:0,eat,0); } }")
# el peluchito hongo: los piecitos y el bracito izquierdo (en la piel), el bracito derecho (otra pieza) y el sombrero que se mece
rp("const body=desMerge([[mfPieza(D.cuerpo,['#fff3e2','#ffa6bd'],0),0,0,0,1,1,1,0,0,0,'vc'],[arm,-H[0],H[1],H[2],1,1,1,0,0,-H[3],'vc'],...mfTubos(D.cuerpo.costura,'#e6d6c0')]);",
   "const bp=mfPieza(D.cuerpo,['#fff3e2','#ffa6bd'],0), body=desMerge([[bp,0,0,0,1,1,1,0,0,0,'vc'],[arm,-H[0],H[1],H[2],1,1,1,0,0,-H[3],'vc'],...mfTubos(D.cuerpo.costura,'#e6d6c0')]);\n  { const nb=bp.attributes.position.count, na=arm.attributes.position.count, P=body.attributes.position, hb=new Float32Array(P.count*2);   // v313: cada punto con su hueso: 1 y 2 los piecitos (abajo), 3 el bracito izquierdo\n    for(let i=0;i<P.count;i++){ const y=P.getY(i); if(i>=nb && i<nb+na){ hb[i*2]=3; hb[i*2+1]=1; } else if(i<nb && y<.14){ const ax=Math.abs(P.getX(i)); hb[i*2]=P.getX(i)>0?1:2; hb[i*2+1]=Math.min(1,(.14-y)/.06)*Math.min(1,Math.max(0,(ax-.03)/.06)); } }   // (en medio no se mueve: así no se rasga)\n    body.setAttribute('hb',new THREE.BufferAttribute(hb,2)); }")
rp("MF.I={body:mk(body,MES_GMAT),","body.setAttribute('iw',new THREE.InstancedBufferAttribute(new Float32Array(N*4),4));   // v313: cada hongo: su paso y cuánto camina\n  const bodyM=aniInstMat(mesGlowMat('mfcuerpo'),'hongo','if(b==1) return vec3(.124,.12,.025); if(b==2) return vec3(-.124,.12,.025); return vec3(-.238,.388,.003);','if(b==1) return .35*sin(iw.x)*iw.y; if(b==2) return -.35*sin(iw.x)*iw.y; return -.5*sin(iw.x)*iw.y;');\n  MF.I={body:mk(body,bodyM),")
rp("_mfM.copy(_mfB).multiply(_mfT.makeScale(1,hy,1)); MF.I.body.setMatrixAt(idx,_mfM);","_mfM.copy(_mfB).multiply(_mfT.makeScale(1,hy,1)); MF.I.body.setMatrixAt(idx,_mfM); { const W=MF.I.body.geometry.attributes.iw; if(W) W.setXY(idx,A.ph*5,mv*(1-A.hide)); }")
rp("_mfM.copy(_mfB).multiply(_mfT.makeTranslation(0,-MFK.d*A.hide,0)).multiply(_mfT.makeScale(1+.12*A.hide,1,1+.12*A.hide)); MF.I.cap.setMatrixAt(idx,_mfM);",
   "_mfM.copy(_mfB).multiply(_mfT.makeTranslation(0,-MFK.d*A.hide,0)).multiply(_mfT.makeScale(1+.12*A.hide,1,1+.12*A.hide)).multiply(_mfT.makeTranslation(0,.5,0)).multiply(_mfT.makeRotationZ(mv*.06*Math.sin(A.ph*5+1)+(1-mv)*.025*Math.sin(A.ph*3))).multiply(_mfT.makeTranslation(0,-.5,0)); MF.I.cap.setMatrixAt(idx,_mfM);")
rp(".multiply(_mfT.makeRotationZ(ang)); MF.I.arm.setMatrixAt(idx,_mfM); }",".multiply(_mfT.makeRotationZ(ang)).multiply(_mfT.makeRotationX(.5*Math.sin(A.ph*5)*mv*(1-wk))); MF.I.arm.setMatrixAt(idx,_mfM); }   // (v313: al caminar se balancea al revés que el izquierdo)")
rp("for(const k of ['body','cap','spots','arm']){ MF.I[k].count=n; MF.I[k].instanceMatrix.needsUpdate=true; }","for(const k of ['body','cap','spots','arm']){ MF.I[k].count=n; MF.I[k].instanceMatrix.needsUpdate=true; } if(MF.I.body.geometry.attributes.iw) MF.I.body.geometry.attributes.iw.needsUpdate=true;")
# la gaviota: la que camina mueve sus patitas y picotea con la cabeza; al volar la puntita de las alas va un poquito atrasada
H=gp('cabeza'); L1=gp('pierna_d'); L2=gp('pierna_i')
rp("GULLS.I={b:mk(body,bm), bw:mk(bodyW,bm), wr:mk(wing,bm), wl:mk(wingL,bm)};",
   ("aniHb(bodyW,'gaviota'); bodyW.setAttribute('iw',new THREE.InstancedBufferAttribute(new Float32Array(N*4),4));   // v313: la que camina: sus patitas y su cabeza (huesos 1 cabeza, 2 y 3 patitas)\n"
    "  const bmw=aniInstMat((()=>{ const m=felt('#ffffff','rgba(0,0,0,.12)'); m.vertexColors=true; m.defines={FELT_TRI:''}; return m; })(),'gaviota','if(b==1) return vec3(%s,%s,%s); if(b==2) return vec3(%s,%s,%s); return vec3(%s,%s,%s);','if(b==1) return iw.z*.9; if(b==2) return .55*sin(iw.x)*iw.y; return -.55*sin(iw.x)*iw.y;');\n"
    "  for(const g of [wing,wingL]) g.setAttribute('ifl',new THREE.InstancedBufferAttribute(new Float32Array(N),1));   // las alas abiertas: la puntita (más allá de x .2) gira un poquito atrasada\n"
    "  const bma=(()=>{ const m=felt('#ffffff','rgba(0,0,0,.12)'); m.vertexColors=true; m.defines={FELT_TRI:''}; const prev=m.onBeforeCompile, pk=m.customProgramCacheKey; m.customProgramCacheKey=()=>(pk?pk.call(m):'')+'|ani-ala';\n"
    "    m.onBeforeCompile=(sh,r)=>{ if(prev) prev.call(m,sh,r); sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nattribute float ifl;').replace('#include <begin_vertex>','#include <begin_vertex>\\n{ float sx=sign(position.x), w=smoothstep(.17,.27,abs(position.x)), a=-.7*ifl*w; vec3 q=transformed-vec3(sx*.2,0.,0.); float c=cos(a), s=sin(a); transformed=vec3(q.x*c-q.y*s,q.x*s+q.y*c,q.z)+vec3(sx*.2,0.,0.); }'); }; return m; })();\n"
    "  GULLS.I={b:mk(body,bm), bw:mk(bodyW,bmw), wr:mk(wing,bma), wl:mk(wingL,bma)};")%tuple(round(v,4) for v in H+L1+L2))
rp("I.wl.setMatrixAt(n,_gwM.copy(_gbM).multiply(_gL)); n++; };","I.wl.setMatrixAt(n,_gwM.copy(_gbM).multiply(_gL)); { const A=I.wr.geometry.attributes.ifl; if(A){ A.setX(n,flap); I.wl.geometry.attributes.ifl.setX(n,-flap); } } n++; };")
rp("_gP.set(x,terrainH(x,z),z); put(Math.atan2(tx*dir,tz*dir),peck*.45,Math.sin(t*7+g.ph)*.04,g.s,true,0); }",
   "_gP.set(x,terrainH(x,z),z); { const W=I.bw.geometry.attributes.iw; if(W) W.setXYZ(nw,t*6+g.ph*3,Math.min(1,Math.abs(Math.cos(t*g.sp+g.ph))*1.5),peck); } put(Math.atan2(tx*dir,tz*dir),W_PECK*peck,Math.sin(t*7+g.ph)*.04,g.s,true,0); }   // (v313: camina con sus patitas y picotea con la cabeza)")
s=s.replace("W_PECK*peck","(I.bw.geometry.attributes.iw ? .12 : .45)*peck",1)
rp("I.b.count=nb; I.bw.count=nw; I.wr.count=I.wl.count=n; for(const k of ['b','bw','wr','wl']) if(I[k].count) I[k].instanceMatrix.needsUpdate=true; }",
   "I.b.count=nb; I.bw.count=nw; I.wr.count=I.wl.count=n; for(const k of ['b','bw','wr','wl']) if(I[k].count) I[k].instanceMatrix.needsUpdate=true;\n  for(const [k,a] of [['bw','iw'],['wr','ifl'],['wl','ifl']]){ const A=I[k].geometry.attributes[a]; if(A && I[k].count) A.needsUpdate=true; } }")
open(HTML,'w').write(s); print('listo: ronda 2')
