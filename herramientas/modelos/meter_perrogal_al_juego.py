# Mete el perrito galáctico nuevo (mascota) al juego: python3 meter_perrogal_al_juego.py juego.html out/piel.json perrogal_huesos_anim.json
# PGAL_PIEL guarda la piel empacada (un color por punto); petPerroGalGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.perrogal: sus huesitos (cuerpo, cabeza, orejas, antenitas, 4 patitas y colita) para moverlo con aniSkin. Medidas del ajuste (la mascota se
# escala a su alto). Camina como los otros perritos (en petNuevoAnim) y además le tiemblan las antenitas.
# Si ya estaba, cambia todo su bloque (piel, huesitos, ojitos y colores) y se asegura de que se mueva.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const PGAL_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.perrogal=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
NEW='''// v315: el perrito galáctico nuevo (mascota), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_perrogal.py): una sola
// piel suave verde limón con hocico, pecho y pancita verde clarito, nariz verde oscuro, orejas largas verde oscuro que cuelgan, 2 antenitas de bolita, colita
// y 3 estrellitas amarillas en fila sobre el lomo. Costura al centro de la cabeza y del lomo. Sus huesitos en ANI_HUESOS.perrogal
%s
%s
const PGAL_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let PGAL_GEO=null;
function petPerroGalGeo(){ if(PGAL_GEO) return PGAL_GEO; const D=PGAL_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#8cc84b','#d3ebae','#4f9a3c','#1f6b33','#f3df7c'].map(h=>new THREE.Color(h));   // verde limón, verde clarito (hocico, pecho y pancita), orejas, nariz y estrellitas
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#6aa43a']);
  return PGAL_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
''' % (PIEL,HUE,EYE)
ANIM="    if(N.kind==='perrogal'){ R('antena_d',.08*Math.sin(t*5.3),0,.06*Math.sin(t*3.7)); R('antena_i',.08*Math.sin(t*5.3+1.1),0,-.06*Math.sin(t*3.7+.6)); }   // (le tiemblan las antenitas)\n"
ANYK="||N.kind==='koala'||N.kind==='unicornio'){ const "

if 'const PGAL_PIEL=' in s:   # ya estaba: cambia todo su bloque (de su comentario hasta el bloque siguiente o PET_NUEVO)
  a=s.index('// v315: el perrito galáctico nuevo (mascota'); b=s.index('const PET_NUEVO=',a); c_=s.find('\n// v315: ',a+10)
  if 0<c_<b: b=c_+1
  s=s[:a]+NEW+s[b:]
  if "if(N.kind==='perrogal'){ R('antena_d'" not in s: s=s.replace("    if(N.kind==='panda') R('cola',",ANIM+"    if(N.kind==='panda') R('cola',",1)
  if "N.kind==='perrogal'){ const " not in s: s=s.replace(ANYK,ANYK.replace("'unicornio'){","'unicornio'||N.kind==='perrogal'){"),1)
  open(HTML,'w').write(s); print('listo: bloque del perrito galáctico cambiado'); sys.exit()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_caracol:'caracol',", NEW+"const PET_NUEVO={pt_perrogal:'perrogal', pt_caracol:'caracol',")
rep("||kind==='mari'||kind==='caracol'){\n      const J=kind==='caracol'?","||kind==='mari'||kind==='caracol'||kind==='perrogal'){\n      const J=kind==='perrogal'?jiSkin(fig,'perrogal',petPerroGalGeo(),DES_FVC,PGAL_EYE)   // v315: el perrito galáctico nuevo (ver petPerroGalGeo)\n        : kind==='caracol'?")
rep("    if(N.kind==='panda') R('cola',",ANIM+"    if(N.kind==='panda') R('cola',")
rep(ANYK,ANYK.replace("'unicornio'){","'unicornio'||N.kind==='perrogal'){"))
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
