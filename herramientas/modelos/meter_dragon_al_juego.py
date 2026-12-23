# Mete el dragoncito nuevo (mascota) al juego: python3 meter_dragon_al_juego.py juego.html out/piel.json dragon_huesos_anim.json
# DR_PIEL guarda la piel empacada (un color por punto); petDragonGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.dragon: sus huesitos (cuerpo, cabeza, 4 patitas, la cola y las 2 alas) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Las alas de murciélago van aparte (petDragonAlas): fieltro verde oscuro con sus varillas cosidas, pegadas a su huesito para aletear.
# Si ya estaba, cambia todo su bloque (piel, huesitos, ojitos, colores y alas) y se asegura de que las alas se pongan y de que se mueva.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const DR_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.dragon=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
NEW='''// v315: el dragoncito nuevo (mascota), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_dragon.py): una sola piel
// suave verde con hocico amarillo clarito y 2 naricitas, 2 cuernitos crema, pancita amarilla con rayitas cosidas (también por abajo de la cola), una hilera
// de picos naranjas de la cabeza a la cola y la puntita de corazón naranja. Costura al centro de la cabeza y del lomo. Las alas van aparte (petDragonAlas)
%s
%s
const DR_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let DR_GEO=null, DR_ALAS=null;
function petDragonGeo(){ if(DR_GEO) return DR_GEO; const D=DR_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#8aa656','#f0e2aa','#6a4a36','#efe6cc','#ead9a0','#c4a862','#e08a55'].map(h=>new THREE.Color(h));   // verde, hocico, naricitas, cuernitos, pancita, sus rayitas y lo naranja (picos y corazón)
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#6f8b45']);
  return DR_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
// las alas de murciélago: la forma de la hoja de Roger (de frente), de fieltro verde oscuro gruesito con sus varillas cosidas de los dos lados (de la raíz a
// cada puntita de abajo), giradas y recostadas hacia atrás desde la raíz (así se ven de frente, de lado y de arriba). Cada una pegada a su huesito (aletean). Las dos en una sola pieza (1 dibujo)
function petDragonAlas(J,G){ const A=DR_PIEL.ala, sk=J.sk; if(!sk||!A) return;
  if(!DR_ALAS){ const sx=A.sx||1, sh=new THREE.Shape(A.pts.map(([x,y])=>new THREE.Vector2(x<.01?0:x*sx+.05,y)));   // (la raíz se mete un poquito en el cuerpo)
    const ex=new THREE.ExtrudeGeometry(sh,{depth:.01,bevelEnabled:true,bevelThickness:.006,bevelSize:.005,bevelSegments:2,curveSegments:2}); ex.translate(0,0,-.005);
    const parts=[[ex,0,0,0,1,1,1,0,0,0,'#4a7d42']];
    for(const [x,y] of A.var) for(const z of [.0115,-.0115]){ const a=new THREE.Vector3(.07,-.01,z), b=new THREE.Vector3(.05+x*sx*.93,y*.93+.006,z), m=a.clone().lerp(b,.5); m.y+=.012;
      parts.push([new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(a,m,b),10,.0038,4,false),0,0,0,1,1,1,0,0,0,'#2f5a2c']); }   // las varillas (curvitas hacia arriba)
    const base=desMerge(parts), M=new THREE.Matrix4().makeRotationY(A.th).multiply(new THREE.Matrix4().makeRotationX(-(A.lean||0))).setPosition(...A.raiz), names=ANI_HUESOS.dragon.bones.map(b=>b[0]);
    const gs=[[1,'ala_d'],[-1,'ala_i']].map(([sx,bn])=>{ const g=base.clone(); g.applyMatrix4(new THREE.Matrix4().makeScale(sx,1,1).multiply(M)); const n=g.attributes.position.count, si=new Uint16Array(n*4), sw=new Float32Array(n*4), bi=names.indexOf(bn);
      for(let i=0;i<n;i++){ si[i*4]=bi; sw[i*4]=1; } g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(si,4)); g.setAttribute('skinWeight',new THREE.Float32BufferAttribute(sw,4)); return g; });
    const cat=(k,T)=>{ const a=gs[0].attributes[k].array, b=gs[1].attributes[k].array, o=new T(a.length+b.length); o.set(a); o.set(b,a.length); return o; }, g=new THREE.BufferGeometry();
    for(const [k,n] of [['position',3],['normal',3],['uv',2],['color',3],['skinWeight',4]]) g.setAttribute(k,new THREE.BufferAttribute(cat(k,Float32Array),n)); g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(cat('skinIndex',Uint16Array),4));
    const n0=gs[0].attributes.position.count, i0=gs[0].index.array, i1=gs[1].index.array, I=new Uint32Array(i0.length+i1.length); I.set(i0);
    for(let i=0;i<i1.length;i+=3){ const o=i0.length+i; I[o]=i1[i]+n0; I[o+1]=i1[i+2]+n0; I[o+2]=i1[i+1]+n0; }   // (la del otro lado es espejo: sus triangulitos al revés, para que la luz le dé igual)
    g.setIndex(new THREE.BufferAttribute(I,1)); g.computeBoundingSphere(); DR_ALAS=g; }
  const m=new THREE.SkinnedMesh(DR_ALAS,DES_FVC); m.bind(sk.m.skeleton,sk.m.bindMatrix); m.castShadow=true; G.add(m); }
''' % (PIEL,HUE,EYE)
HOOK="      if(kind==='dragon') petDragonAlas(J,fig);   // las alas del dragoncito van aparte (aletean)\n"
ANIM='''  if(N.kind==='dragon'){ const fl=Math.sin(t*9+pet.side), s=Math.sin(pet.ph)*k*.3, br=Math.sin(t*2.2+pet.side), R=(n,x,y,z)=>{ const b=B[n]; if(b) b.rotation.set(x,y,z); };   // v315: vuela aleteando, las patitas cuelgan y patalean poquito, la cola se mece y voltea a verte
    B.cuerpo.scale.set(1,1+.015*br,1+.01*br); R('ala_d',0,.15*fl,.5*fl); R('ala_i',0,-.15*fl,-.5*fl);
    R('pata_del_d',.15+s+.05*br,0,0); R('pata_del_i',.15-s+.05*br,0,0); R('pata_tras_d',.25-s,0,0); R('pata_tras_i',.25+s,0,0);
    R('cabeza',.05*Math.sin(t*1.3),walk?0:Math.sin(t*.7+pet.side)*.35,0); R('cola',.1*Math.sin(t*1.8)-.05,Math.sin(t*(walk?6:2.4))*(walk?.3:.2),0); return; }
'''
if 'const DR_PIEL=' in s:   # ya estaba: cambia todo su bloque (de su comentario hasta el bloque siguiente o PET_NUEVO)
  a=s.index('// v315: el dragoncito nuevo (mascota'); b=s.index('const PET_NUEVO=',a); c_=s.find('\n// v315: ',a+10)
  if 0<c_<b: b=c_+1
  s=s[:a]+NEW+s[b:]
  if HOOK not in s: s=s.replace("      if(kind==='unicornio') petUnicornioMechones(J,fig);",HOOK+"      if(kind==='unicornio') petUnicornioMechones(J,fig);",1)
  if "if(N.kind==='dragon'){" not in s: s=s.replace("  if(N.kind==='abeja'){",ANIM+"  if(N.kind==='abeja'){",1)
  open(HTML,'w').write(s); print('listo: bloque del dragoncito cambiado'); sys.exit()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_unicornio:'unicornio',", NEW+"const PET_NUEVO={pt_dragon:'dragon', pt_unicornio:'unicornio',")
rep("      if(kind==='unicornio') petUnicornioMechones(J,fig);",HOOK+"      if(kind==='unicornio') petUnicornioMechones(J,fig);")
rep("||kind==='abeja'||kind==='unicornio'){\n      const J=kind==='unicornio'?","||kind==='abeja'||kind==='unicornio'||kind==='dragon'){\n      const J=kind==='dragon'?jiSkin(fig,'dragon',petDragonGeo(),DES_FVC,DR_EYE)   // v315: el dragoncito nuevo (ver petDragonGeo)\n        : kind==='unicornio'?")
rep("  if(N.kind==='abeja'){",ANIM+"  if(N.kind==='abeja'){")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
