# Mete el koala nuevo (mascota) al juego: python3 meter_koala_al_juego.py juego.html out/piel.json koala_huesos_anim.json
# KO_PIEL guarda la piel empacada (un color por punto); petKoalaGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.koala: sus huesitos (cuerpo, cabeza, orejas y 4 patitas: no tiene cola) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Si ya estaba, solo cambia la piel y los huesitos.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const KO_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.koala=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
if 'const KO_PIEL=' in s:
  a=s.index('const KO_PIEL='); b=s.index(';\n',a); s=s[:a]+PIEL+s[b+1:]
  a=s.index('ANI_HUESOS.koala='); b=s.index(';\n',a); s=s[:a]+HUE+s[b+1:]
  a=s.index('const KO_EYE='); b=s.index(';',a); s=s[:a]+'const KO_EYE='+EYE+s[b:]
  open(HTML,'w').write(s); print('listo: piel y huesitos cambiados'); sys.exit()
NEW='''// v315: el koala nuevo (mascota), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_koala.py): una sola piel suave
// gris azulado con orejotas redondas y su blanco esponjado adentro, la nariz grande gris oscuro, la barbilla, el pecho y la pancita blancos, y las huellitas
// gris oscuro en las plantas. Sin cola. Costura al centro de la cabeza y del lomo. Sus huesitos en ANI_HUESOS.koala
%s
%s
const KO_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let KO_GEO=null;
function petKoalaGeo(){ if(KO_GEO) return KO_GEO; const D=KO_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#9ba5b2','#efede6','#efede6','#48484e','#5a5c63'].map(h=>new THREE.Color(h));   // gris azulado, lo blanco (barbilla, pecho y pancita), adentro de las orejas, la nariz y las huellitas
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#7c8592']);
  return KO_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
''' % (PIEL,HUE,EYE)
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_panda:'panda',", NEW+"const PET_NUEVO={pt_koala:'koala', pt_panda:'panda',")
rep("||kind==='hamster'||kind==='panda'){\n      const J=kind==='panda'?","||kind==='hamster'||kind==='panda'||kind==='koala'){\n      const J=kind==='koala'?jiSkin(fig,'koala',petKoalaGeo(),DES_FVC,KO_EYE)   // v315: el koala nuevo (ver petKoalaGeo)\n        : kind==='panda'?")
rep("||N.kind==='hamster'||N.kind==='panda'){ const ","||N.kind==='hamster'||N.kind==='panda'||N.kind==='koala'){ const ")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
