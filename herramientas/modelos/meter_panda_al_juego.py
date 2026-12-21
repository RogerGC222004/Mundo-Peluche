# Mete el osito panda nuevo (mascota) al juego: python3 meter_panda_al_juego.py juego.html out/piel.json panda_huesos_anim.json
# PA2_PIEL guarda la piel empacada (un color por punto); petPandaGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.panda: sus huesitos (cuerpo, cabeza, orejas, 4 patitas y colita) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Si ya estaba, solo cambia la piel y los huesitos.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const PA2_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.panda=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
if 'const PA2_PIEL=' in s:
  a=s.index('const PA2_PIEL='); b=s.index(';\n',a); s=s[:a]+PIEL+s[b+1:]
  a=s.index('ANI_HUESOS.panda='); b=s.index(';\n',a); s=s[:a]+HUE+s[b+1:]
  a=s.index('const PA2_EYE='); b=s.index(';',a); s=s[:a]+'const PA2_EYE='+EYE+s[b:]
  open(HTML,'w').write(s); print('listo: piel y huesitos cambiados'); sys.exit()
NEW='''// v315: el osito panda nuevo (mascota), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_panda.py): una sola piel suave
// blanca con parches negros inclinados en los ojos, orejitas negras, hocico blanco con naricita negra, la banda negra de los hombros, las 4 patitas negras
// y la colita de pompón blanco. Costura al centro de la cabeza y del lomo. Sus huesitos en ANI_HUESOS.panda (PA2_: PA_ ya es del patito)
%s
%s
const PA2_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let PA2_GEO=null;
function petPandaGeo(){ if(PA2_GEO) return PA2_GEO; const D=PA2_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#f4f1ea','#f6f3ee','#f4f1ea','#2b2b31','#1e1e22','#2b2b31','#2b2b31'].map(h=>new THREE.Color(h));   // blanco, hocico, colita, orejitas, naricita, patitas y banda, parches
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#b9b5ad']);
  return PA2_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
''' % (PIEL,HUE,EYE)
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_hamster:'hamster',", NEW+"const PET_NUEVO={pt_panda:'panda', pt_hamster:'hamster',")
rep("||kind==='hamster'){\n      const J=kind==='hamster'?","||kind==='hamster'||kind==='panda'){\n      const J=kind==='panda'?jiSkin(fig,'panda',petPandaGeo(),DES_FVC,PA2_EYE)   // v315: el osito panda nuevo (ver petPandaGeo)\n        : kind==='hamster'?")
rep("||N.kind==='raton'||N.kind==='hamster'){ const ","||N.kind==='raton'||N.kind==='hamster'||N.kind==='panda'){ const ")
rep("    if(N.kind==='hamster'){","    if(N.kind==='panda') R('cola',0,Math.sin(t*(k>.15?8:2.5))*.2,0);   // (la colita de pompón se menea poquito)\n    else if(N.kind==='hamster'){")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
