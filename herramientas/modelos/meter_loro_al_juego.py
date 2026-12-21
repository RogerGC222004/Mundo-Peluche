# Mete el lorito nuevo (mascota) al juego: python3 meter_loro_al_juego.py juego.html out/piel.json loro_huesos_anim.json
# LO_PIEL guarda la piel empacada (un color por punto); petLoroGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.loro: sus huesitos (cuerpo, cabeza, 2 alas, 2 piernitas y la cola) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Si ya estaba, cambia todo su bloque (piel, huesitos, ojitos y colores) y se asegura de que se mueva.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const LO_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.loro=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
NEW='''// v315: el lorito nuevo (mascota, de 2 patitas), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_loro.py): una sola
// piel suave con la cabeza roja y su copetito de 3 plumitas, pico amarillo ganchudo (cerradito), cuerpo verde con la pancita amarilla, alas verdes pegadas a
// los lados con su banda de plumitas amarillas, cola larga de 3 plumas verdes con la puntita amarilla y piernitas amarillas con 2 deditos adelante y uno
// atrás. Costura al centro, del frente a la espalda. Sus huesitos en ANI_HUESOS.loro
%s
%s
const LO_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let LO_GEO=null;
function petLoroGeo(){ if(LO_GEO) return LO_GEO; const D=LO_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#5cbf4c','#e8392d','#f7d84e','#45a83e','#f7d84e','#f4b93c'].map(h=>new THREE.Color(h));   // verde, cabeza roja, pancita amarilla, alas y cola (verde un poquito más fuerte), sus plumitas amarillas y lo de pico y patitas
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#3f8f36']);
  return LO_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
''' % (PIEL,HUE,EYE)
ANIM='''  if(N.kind==='loro'){ const s=Math.sin(pet.ph)*k, fl=(hop>.05||inW)?Math.sin(t*15)*.5:0, br=Math.sin(t*2.2+pet.side), R=(n,x,y,z)=>{ const b=B[n]; if(b) b.rotation.set(x,y,z); };   // v315: camina de ladito, aletea al saltar, voltea a los lados y asiente con la cabeza
    B.cuerpo.scale.set(1,1+.018*br,1+.01*br); B.cuerpo.rotation.z=.1*s; R('pierna_d',.5*s,0,0); R('pierna_i',-.5*s,0,0);
    R('cabeza',walk?0:Math.max(0,Math.sin(t*1.9+pet.side))*.18,walk?0:Math.sin(t*.7+pet.side)*.5,0); R('ala_d',0,0,.04+Math.abs(fl)); R('ala_i',0,0,-.04-Math.abs(fl)); R('cola',.08*Math.sin(t*1.6)+(walk?.06:0),Math.sin(t*(walk?8:2.6))*(walk?.14:.08),0); return; }
'''
if 'const LO_PIEL=' in s:   # ya estaba: cambia todo su bloque (de su comentario hasta el bloque siguiente o PET_NUEVO)
  a=s.index('// v315: el lorito nuevo (mascota'); b=s.index('const PET_NUEVO=',a); c_=s.find('\n// v315: ',a+10)
  if 0<c_<b: b=c_+1
  s=s[:a]+NEW+s[b:]
  if "if(N.kind==='loro'){" not in s: s=s.replace("  if(N.kind==='rana'){ jiRanaAnim(",ANIM+"  if(N.kind==='rana'){ jiRanaAnim(",1)
  open(HTML,'w').write(s); print('listo: bloque del lorito cambiado'); sys.exit()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_dragon:'dragon',", NEW+"const PET_NUEVO={pt_loro:'loro', pt_dragon:'dragon',")
rep("||kind==='unicornio'||kind==='dragon'){\n      const J=kind==='dragon'?","||kind==='unicornio'||kind==='dragon'||kind==='loro'){\n      const J=kind==='loro'?jiSkin(fig,'loro',petLoroGeo(),DES_FVC,LO_EYE)   // v315: el lorito nuevo (ver petLoroGeo)\n        : kind==='dragon'?")
rep("  if(N.kind==='rana'){ jiRanaAnim(",ANIM+"  if(N.kind==='rana'){ jiRanaAnim(")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
