# Mete la mariquita nueva (mascota) al juego: python3 meter_mari_al_juego.py juego.html out/piel.json mari_huesos_anim.json
# MA_PIEL guarda la piel empacada (un color por punto); petMariGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.mari: sus huesitos (cuerpo, cabeza, 2 antenitas, 6 patitas y 2 alitas) para moverla con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Las alitas van aparte (petMariAlas): una hojita lisita de fieltro blanco con su costurita, pegada entera a su huesito (como las de la abejita).
# Si ya estaba, cambia todo su bloque (piel, huesitos, ojitos, colores y alitas) y se asegura de que las alitas se pongan y de que se mueva.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const MA_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.mari=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
NEW='''// v315: la mariquita nueva (mascota, vuela), hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_mari.py): una sola piel
// suave con el caparazón rojo en domo, 6 puntitos negros y su costura al centro, la cabeza negra con 2 antenitas de bolita, la panza negra y 6 patitas
// gorditas. Las 2 alitas blancas se asoman por abajo del caparazón y van aparte (petMariAlas). Sus huesitos en ANI_HUESOS.mari
%s
%s
const MA_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let MA_GEO=null, MA_ALAS=null, MA_ALA_MAT=null;
function petMariGeo(){ if(MA_GEO) return MA_GEO; const D=MA_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#e0332b','#29272b','#1f1d21'].map(h=>new THREE.Color(h));   // rojo, lo negro (cabeza, panza, patitas y antenitas) y los puntitos del caparazón
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#a8221c']);
  return MA_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
// las alas: una hojita lisita (angosta en la raíz y ancha y redondita en la punta) que nace arriba de la espalda y sube inclinada hacia atrás, blanca un
// poquito transparente y con su costurita (Roger: las redondas de lado se veían peor que las de antes). Cada una va pegada entera a su huesito, que gira desde la raíz
function petMariAlas(J,G){ const A=MA_PIEL.ala, sk=J.sk; if(!sk||!A) return;
  if(!MA_ALAS){ const L=A.len, c=L-A.r;
    const hoja=(r1,r0)=>{ const th=Math.acos((r0-r1)/c), sh=new THREE.Shape(); sh.moveTo(r0*Math.cos(th),r0*Math.sin(th)); sh.lineTo(c+r1*Math.cos(th),r1*Math.sin(th)); sh.absarc(c,0,r1,th,-th,true); sh.lineTo(r0*Math.cos(th),-r0*Math.sin(th)); sh.absarc(0,0,r0,-th,th,true); return sh; };
    const ex=new THREE.ExtrudeGeometry(hoja(A.r-.008,A.w0-.008),{depth:.012,bevelEnabled:true,bevelThickness:.007,bevelSize:.008,bevelSegments:2,curveSegments:20}); ex.translate(0,0,-.006);
    const pts=hoja(A.r-.03,A.w0*.6).getPoints(24).filter(p=>p.x>.1), parts=[[ex,0,0,0,1,1,1,0,0,0,'#fbfaf6']];
    for(const z of [.0135,-.0135]) parts.push([new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(p.x,p.y,z))),pts.length*2,.0035,3,false),0,0,0,1,1,1,0,0,0,'#d8d4ca']);   // la costurita, de los dos lados
    const base=desMerge(parts), M=new THREE.Matrix4().makeBasis(new THREE.Vector3(...A.u),new THREE.Vector3(...A.v),new THREE.Vector3(...A.n)).setPosition(...A.raiz), names=ANI_HUESOS.mari.bones.map(b=>b[0]);
    const gs=[[1,'ala_d'],[-1,'ala_i']].map(([sx,bn])=>{ const g=base.clone(); g.applyMatrix4(new THREE.Matrix4().makeScale(sx,1,1).multiply(M)); const n=g.attributes.position.count, si=new Uint16Array(n*4), sw=new Float32Array(n*4), bi=names.indexOf(bn);
      for(let i=0;i<n;i++){ si[i*4]=bi; sw[i*4]=1; } g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(si,4)); g.setAttribute('skinWeight',new THREE.Float32BufferAttribute(sw,4)); return g; });
    const cat=(k,T)=>{ const a=gs[0].attributes[k].array, b=gs[1].attributes[k].array, o=new T(a.length+b.length); o.set(a); o.set(b,a.length); return o; }, g=new THREE.BufferGeometry();   // las dos alas en una sola pieza (1 dibujo)
    for(const [k,n] of [['position',3],['normal',3],['uv',2],['color',3],['skinWeight',4]]) g.setAttribute(k,new THREE.BufferAttribute(cat(k,Float32Array),n)); g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(cat('skinIndex',Uint16Array),4));
    const n0=gs[0].attributes.position.count, i0=gs[0].index.array, i1=gs[1].index.array, I=new Uint32Array(i0.length+i1.length); I.set(i0);
    for(let i=0;i<i1.length;i+=3){ const o=i0.length+i; I[o]=i1[i]+n0; I[o+1]=i1[i+2]+n0; I[o+2]=i1[i+1]+n0; }   // (la del otro lado es espejo: sus triangulitos al revés, para que la luz le dé igual)
    g.setIndex(new THREE.BufferAttribute(I,1)); g.computeBoundingSphere(); MA_ALAS=g;
    MA_ALA_MAT=felt('#ffffff'); MA_ALA_MAT.vertexColors=true; MA_ALA_MAT.side=THREE.DoubleSide; }   // (de fieltro blanco, sin transparencia, como la hoja)
  const m=new THREE.SkinnedMesh(MA_ALAS,MA_ALA_MAT); m.bind(sk.m.skeleton,sk.m.bindMatrix); G.add(m); }
''' % (PIEL,HUE,EYE)
HOOK="      if(kind==='mari') petMariAlas(J,fig);   // las alitas de la mariquita van aparte\n"
ANIM="""  if(N.kind==='mari'){ const fl=Math.sin(t*28), s=Math.sin(pet.ph)*k, R=(n,x,y,z)=>{ const b=B[n]; if(b) b.rotation.set(x,y,z); };   // v315: vuela: las alitas aletean rapidito, las patitas se mueven poquito, las antenitas se mecen y voltea a verte
    R('ala_d',0,.2*fl,.25*fl); R('ala_i',0,-.2*fl,-.25*fl); for(let i=1;i<=3;i++){ const a=.22*Math.sin(t*4+i*2.1)+.35*s*(i%%2?1:-1); R('pata'+i+'_d',a,0,0); R('pata'+i+'_i',-a,0,0); }
    R('antena_d',.15*Math.sin(t*3.1),0,.1*Math.sin(t*2.3)); R('antena_i',.15*Math.sin(t*3.1+.8),0,-.1*Math.sin(t*2.3+.5));
    R('cabeza',.05*Math.sin(t*1.3),walk?0:Math.sin(t*.7+pet.side)*.3,0); B.cuerpo.rotation.x=.05*Math.sin(t*2.4); return; }
""".replace('%%','%')
if 'const MA_PIEL=' in s:   # ya estaba: cambia todo su bloque (está justo antes de PET_NUEVO o de otro bloque más nuevo)
  a=s.index('// v315: la mariquita nueva (mascota'); b=s.index('const PET_NUEVO=',a); c_=s.find('\n// v315: ',a+10)
  if 0<c_<b: b=c_+1
  s=s[:a]+NEW+s[b:]
  if HOOK not in s: s=s.replace("      if(kind==='dragon') petDragonAlas(J,fig);",HOOK+"      if(kind==='dragon') petDragonAlas(J,fig);",1)
  if "if(N.kind==='mari'){" not in s: s=s.replace("  if(N.kind==='rana'){ jiRanaAnim(",ANIM+"  if(N.kind==='rana'){ jiRanaAnim(",1)
  open(HTML,'w').write(s); print('listo: bloque de la mariquita cambiado'); sys.exit()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_loro:'loro',", NEW+"const PET_NUEVO={pt_mariquita:'mari', pt_loro:'loro',")
rep("      if(kind==='dragon') petDragonAlas(J,fig);",HOOK+"      if(kind==='dragon') petDragonAlas(J,fig);")
rep("||kind==='dragon'||kind==='loro'){\n      const J=kind==='loro'?","||kind==='dragon'||kind==='loro'||kind==='mari'){\n      const J=kind==='mari'?jiSkin(fig,'mari',petMariGeo(),DES_FVC,MA_EYE)   // v315: la mariquita nueva (ver petMariGeo)\n        : kind==='loro'?")
rep("  if(N.kind==='rana'){ jiRanaAnim(",ANIM+"  if(N.kind==='rana'){ jiRanaAnim(")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
