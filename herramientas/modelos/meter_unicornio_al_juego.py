# Mete el unicornio nuevo (mascota) al juego: python3 meter_unicornio_al_juego.py juego.html out/piel.json unicornio_huesos_anim.json
# UN_PIEL guarda la piel empacada (un color por punto); petUnicornioGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.unicornio: sus huesitos (cuerpo, cabeza, orejas, 4 patitas y la cola) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# La melena y la cola van aparte (petUnicornioMechones): mechones de fieltro curvos, de un color cada uno, pegados a su huesito.
# Si ya estaba, cambia todo su bloque (piel, huesitos, ojitos, colores y mechones) y se asegura de que los mechones se pongan.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const UN_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.unicornio=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
NEW='''// v315: el unicornio nuevo (mascota), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_unicornio.py): una sola piel
// suave blanca con hocico rosa y 2 naricitas, cuerno dorado en espiral, orejitas en pico con su rosa adentro y pezuñas doradas clarito. Costura al centro
// de la cabeza y del lomo. La melena y la cola de mechones arcoíris van aparte (petUnicornioMechones). Sus huesitos en ANI_HUESOS.unicornio
%s
%s
const UN_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let UN_GEO=null;
function petUnicornioGeo(){ if(UN_GEO) return UN_GEO; const D=UN_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#fbf8f4','#f6c6c8','#f6c0c8','#7a4a3a','#e7c56a','#c9a04a','#e9d39a'].map(h=>new THREE.Color(h));   // blanco, hocico rosa, adentro de las orejas, naricitas, cuerno, su rayita y pezuñas
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#e6dcd2']);
  return UN_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
// la melena y la cola: mechones de fieltro aparte (Roger: con la piel salían bloquecitos con picos, en columna y con el color cortado a media pieza). Cada
// mechón es un rollito curvo que se adelgaza hasta la punta, un poquito aplanado y de un solo color; la melena va en zigzag. Cada uno pegado a su huesito
let UN_MECH=null;
function petUnicornioMechones(J,G){ const L=UN_PIEL.mech, sk=J.sk; if(!sk||!L) return;
  if(!UN_MECH){ const names=ANI_HUESOS.unicornio.bones.map(b=>b[0]), COL=['#f7b8cc','#f9e3a0','#bfe8cf','#b9d6f2','#cdb8ea'].map(h=>new THREE.Color(h)), N=20, M=12, pos=[], uv=[], col=[], si=[], sw=[], idx=[];   // rosa, amarillo, menta, azul y lila
    const T=new THREE.Vector3(), W=new THREE.Vector3(), V=new THREE.Vector3(), f=new THREE.Vector3(), p=new THREE.Vector3(), q=new THREE.Vector3();
    for(const m of L){ const cu=new THREE.CatmullRomCurve3(m.p.map(a=>new THREE.Vector3(...a))), c=COL[m.c], bi=Math.max(0,names.indexOf(m.b)), o=pos.length/3; f.set(...m.f);
      const add=(x,y,z,u,v)=>{ pos.push(x,y,z); uv.push(u,v); col.push(c.r,c.g,c.b); si.push(bi,0,0,0); sw.push(1,0,0,0); };
      for(let i=0;i<=N;i++){ const t=i/N, g0=m.g==null?1:m.g, r=m.r0*(g0+(1-g0)*Math.sin(Math.PI*Math.min(1,t*1.8)))*(1+.3*Math.sin(Math.PI*t))*Math.sqrt(Math.max(0,1-Math.pow(t,2.2)))+m.r1*t; cu.getPointAt(t,p); cu.getTangentAt(t,T);   // ancho a la mitad y redondito hasta la punta (como llama). g: delgadito en la raíz (la cola)
        W.copy(f).addScaledVector(T,-T.dot(f)).normalize(); V.crossVectors(T,W);   // W: hacia lo delgadito, V: hacia lo ancho
        for(let j=0;j<M;j++){ const a=j/M*Math.PI*2; q.copy(p).addScaledVector(V,Math.cos(a)*r).addScaledVector(W,Math.sin(a)*r*m.a); add(q.x,q.y,q.z,t,j/M); } }
      cu.getPointAt(0,p); add(p.x,p.y,p.z,0,0); cu.getPointAt(1,p); add(p.x,p.y,p.z,1,0); const r0=o+(N+1)*M, r1=r0+1;   // las dos puntitas
      for(let i=0;i<N;i++) for(let j=0;j<M;j++){ const a=o+i*M+j, b=o+i*M+(j+1)%%M; idx.push(a,a+M,b, b,a+M,b+M); }
      for(let j=0;j<M;j++){ idx.push(r0,o+j,o+(j+1)%%M); idx.push(r1,o+N*M+(j+1)%%M,o+N*M+j); } }
    const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3)); g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2)); g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));
    g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(si,4)); g.setAttribute('skinWeight',new THREE.Float32BufferAttribute(sw,4)); g.setIndex(idx); g.computeVertexNormals(); g.computeBoundingSphere(); UN_MECH=g; }
  const m=new THREE.SkinnedMesh(UN_MECH,DES_FVC); m.bind(sk.m.skeleton,sk.m.bindMatrix); m.castShadow=true; G.add(m); }
''' % (PIEL,HUE,EYE)
HOOK="      if(kind==='unicornio') petUnicornioMechones(J,fig);   // la melena y la cola del unicornio van aparte (mechones de fieltro)\n"
if 'const UN_PIEL=' in s:   # ya estaba: cambia todo su bloque (de su comentario hasta el bloque siguiente o PET_NUEVO)
  a=s.index('// v315: el unicornio nuevo (mascota'); b=s.index('const PET_NUEVO=',a); c_=s.find('\n// v315: ',a+10)
  if 0<c_<b: b=c_+1
  s=s[:a]+NEW+s[b:]
  if HOOK not in s: s=s.replace("      if(kind==='abeja') petAbejaAlas(J,fig);",HOOK+"      if(kind==='abeja') petAbejaAlas(J,fig);",1)
  open(HTML,'w').write(s); print('listo: bloque del unicornio cambiado'); sys.exit()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_tortuga:'cuco',", NEW+"const PET_NUEVO={pt_unicornio:'unicornio', pt_tortuga:'cuco',")
rep("      if(kind==='abeja') petAbejaAlas(J,fig);",HOOK+"      if(kind==='abeja') petAbejaAlas(J,fig);")
rep("||kind==='pollito'||kind==='abeja'){\n      const J=kind==='abeja'?","||kind==='pollito'||kind==='abeja'||kind==='unicornio'){\n      const J=kind==='unicornio'?jiSkin(fig,'unicornio',petUnicornioGeo(),DES_FVC,UN_EYE)   // v315: el unicornio nuevo (ver petUnicornioGeo)\n        : kind==='abeja'?")
rep("||N.kind==='panda'||N.kind==='koala'){ const ","||N.kind==='panda'||N.kind==='koala'||N.kind==='unicornio'){ const ")
rep("    else if(N.kind==='raton') R('cola',","    else if(N.kind==='unicornio') R('cola',.08*Math.sin(t*1.5),Math.sin(t*(k>.15?7:2.4))*(k>.15?.3:.15),0);   // (la cola de mechones se mece)\n    else if(N.kind==='raton') R('cola',")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
