# Mete la abejita nueva (mascota) al juego: python3 meter_abeja_al_juego.py juego.html out/piel.json abeja_huesos_anim.json
# AB_PIEL guarda la piel empacada (un color por punto); petAbejaGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.abeja: sus huesitos (cuerpo, cabeza, 2 antenitas y 2 alas) para moverla con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Las alas van aparte (petAbejaAlas): una hojita lisita, blanca un poquito transparente y con su costurita, pegada entera a su huesito.
# Si ya estaba, cambia todo su bloque (piel, huesitos, ojitos, colores y alas) y se asegura de que las alas se pongan.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const AB_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.abeja=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
NEW='''// v315: la abejita nueva (mascota, vuela), hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_abeja.py): una sola piel
// suave amarilla con cabeza redonda, cuerpo de huevito con 2 rayas gris oscuro que le dan la vuelta, 2 antenitas con su bolita y el aguijón chiquito.
// Costura al centro de la cabeza y del cuerpo. Las 2 alas van aparte (petAbejaAlas). Sus huesitos en ANI_HUESOS.abeja
%s
%s
const AB_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let AB_GEO=null, AB_ALAS=null, AB_ALA_MAT=null;
function petAbejaGeo(){ if(AB_GEO) return AB_GEO; const D=AB_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#ffd24a','#3b3a3e','#3b3a3e'].map(h=>new THREE.Color(h));   // amarillo, las rayas gris oscuro y las antenitas y el aguijón (del mismo gris)
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#d9b23a']);
  return AB_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
// las alas: una hojita lisita (angosta en la raíz y ancha y redondita en la punta) que nace arriba de la espalda y sube inclinada hacia atrás, blanca un
// poquito transparente y con su costurita (Roger: las redondas de lado se veían peor que las de antes). Cada una va pegada entera a su huesito, que gira desde la raíz
function petAbejaAlas(J,G){ const A=AB_PIEL.ala, sk=J.sk; if(!sk||!A) return;
  if(!AB_ALAS){ const L=A.len, c=L-A.r;
    const hoja=(r1,r0)=>{ const th=Math.acos((r0-r1)/c), sh=new THREE.Shape(); sh.moveTo(r0*Math.cos(th),r0*Math.sin(th)); sh.lineTo(c+r1*Math.cos(th),r1*Math.sin(th)); sh.absarc(c,0,r1,th,-th,true); sh.lineTo(r0*Math.cos(th),-r0*Math.sin(th)); sh.absarc(0,0,r0,-th,th,true); return sh; };
    const ex=new THREE.ExtrudeGeometry(hoja(A.r-.008,A.w0-.008),{depth:.012,bevelEnabled:true,bevelThickness:.007,bevelSize:.008,bevelSegments:2,curveSegments:20}); ex.translate(0,0,-.006);
    const pts=hoja(A.r-.03,A.w0*.6).getPoints(24).filter(p=>p.x>.1), parts=[[ex,0,0,0,1,1,1,0,0,0,'#fbfaf6']];
    for(const z of [.0135,-.0135]) parts.push([new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(p.x,p.y,z))),pts.length*2,.0035,3,false),0,0,0,1,1,1,0,0,0,'#d8d4ca']);   // la costurita, de los dos lados
    const base=desMerge(parts), M=new THREE.Matrix4().makeBasis(new THREE.Vector3(...A.u),new THREE.Vector3(...A.v),new THREE.Vector3(...A.n)).setPosition(...A.raiz), names=ANI_HUESOS.abeja.bones.map(b=>b[0]);
    const gs=[[1,'ala_d'],[-1,'ala_i']].map(([sx,bn])=>{ const g=base.clone(); g.applyMatrix4(new THREE.Matrix4().makeScale(sx,1,1).multiply(M)); const n=g.attributes.position.count, si=new Uint16Array(n*4), sw=new Float32Array(n*4), bi=names.indexOf(bn);
      for(let i=0;i<n;i++){ si[i*4]=bi; sw[i*4]=1; } g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(si,4)); g.setAttribute('skinWeight',new THREE.Float32BufferAttribute(sw,4)); return g; });
    const cat=(k,T)=>{ const a=gs[0].attributes[k].array, b=gs[1].attributes[k].array, o=new T(a.length+b.length); o.set(a); o.set(b,a.length); return o; }, g=new THREE.BufferGeometry();   // las dos alas en una sola pieza (1 dibujo)
    for(const [k,n] of [['position',3],['normal',3],['uv',2],['color',3],['skinWeight',4]]) g.setAttribute(k,new THREE.BufferAttribute(cat(k,Float32Array),n)); g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(cat('skinIndex',Uint16Array),4));
    const n0=gs[0].attributes.position.count, i0=gs[0].index.array, i1=gs[1].index.array, I=new Uint32Array(i0.length+i1.length); I.set(i0);
    for(let i=0;i<i1.length;i+=3){ const o=i0.length+i; I[o]=i1[i]+n0; I[o+1]=i1[i+2]+n0; I[o+2]=i1[i+1]+n0; }   // (la del otro lado es espejo: sus triangulitos al revés, para que la luz le dé igual)
    g.setIndex(new THREE.BufferAttribute(I,1)); g.computeBoundingSphere(); AB_ALAS=g;
    AB_ALA_MAT=felt('#ffffff'); AB_ALA_MAT.vertexColors=true; AB_ALA_MAT.transparent=true; AB_ALA_MAT.opacity=.82; AB_ALA_MAT.depthWrite=false; AB_ALA_MAT.side=THREE.DoubleSide; }
  const m=new THREE.SkinnedMesh(AB_ALAS,AB_ALA_MAT); m.bind(sk.m.skeleton,sk.m.bindMatrix); G.add(m); }
''' % (PIEL,HUE,EYE)
HOOK="      if(kind==='abeja') petAbejaAlas(J,fig);   // las alas de la abejita van aparte (un poquito transparentes)\n"
if 'const AB_PIEL=' in s:   # ya estaba: cambia todo su bloque (está justo antes de PET_NUEVO o de otro bloque más nuevo)
  a=s.index('// v315: la abejita nueva (mascota'); b=s.index('const PET_NUEVO=',a); c_=s.find('\n// v315: ',a+10)
  if 0<c_<b: b=c_+1
  s=s[:a]+NEW+s[b:]
  if HOOK not in s: s=s.replace("      if(kind==='raton'){ const b=petRatonBig();",HOOK+"      if(kind==='raton'){ const b=petRatonBig();",1)
  open(HTML,'w').write(s); print('listo: bloque de la abejita cambiado'); sys.exit()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_pollito:'pollito',", NEW+"const PET_NUEVO={pt_abeja:'abeja', pt_pollito:'pollito',")
rep("      if(kind==='raton'){ const b=petRatonBig();",HOOK+"      if(kind==='raton'){ const b=petRatonBig();")
rep("||kind==='koala'||kind==='pollito'){\n      const J=kind==='pollito'?","||kind==='koala'||kind==='pollito'||kind==='abeja'){\n      const J=kind==='abeja'?jiSkin(fig,'abeja',petAbejaGeo(),DES_FVC,AB_EYE)   // v315: la abejita nueva (ver petAbejaGeo)\n        : kind==='pollito'?")
rep("  if(N.kind==='pollito'){ const s=","  if(N.kind==='abeja'){ const fl=Math.sin(t*30), R=(n,x,y,z)=>{ const b=B[n]; if(b) b.rotation.set(x,y,z); };   // v315: aletea rapidito siempre, las antenitas se mecen como resortito y flota\n    R('ala_d',0,0,.45*fl); R('ala_i',0,0,-.45*fl); R('antena_d',.18*Math.sin(t*3.1),0,.1*Math.sin(t*2.3)); R('antena_i',.18*Math.sin(t*3.1+.8),0,-.1*Math.sin(t*2.3+.5));\n    R('cabeza',.05*Math.sin(t*1.3),walk?0:Math.sin(t*.7+pet.side)*.3,0); B.cuerpo.rotation.x=.06*Math.sin(t*2.4); return; }\n  if(N.kind==='pollito'){ const s=")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
