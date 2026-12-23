# Mete el zorrito nuevo (mascota) al juego: python3 meter_zorrito_al_juego.py juego.html out/piel.json zorrito_huesos_anim.json
# ZO_PIEL guarda la piel empacada (un color por punto); petZorroGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.zorro: sus huesitos (cuerpo, cabeza, orejas, 4 patitas y colita) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Si ya estaba, solo cambia la piel y los huesitos.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const ZO_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.zorro=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
if 'const ZO_PIEL=' in s:
  a=s.index('const ZO_PIEL='); b=s.index(';\n',a); s=s[:a]+PIEL+s[b+1:]
  a=s.index('ANI_HUESOS.zorro='); b=s.index(';\n',a); s=s[:a]+HUE+s[b+1:]
  a=s.index('const ZO_EYE='); b=s.index(';',a); s=s[:a]+'const ZO_EYE='+EYE+s[b:]
  open(HTML,'w').write(s); print('listo: piel y huesitos cambiados'); sys.exit()
NEW='''// v315: el zorrito nuevo (mascota), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_zorrito.py): una sola piel suave
// naranja con cachetes esponjados, hocico, pecho y pancita blancos, orejas en pico con su blanco adentro, naricita negra, calcetines café en las 4 patitas
// y la cola esponjada con la puntita blanca en piquitos. Costura al centro de la cabeza y del lomo. Sus huesitos en ANI_HUESOS.zorro
%s
%s
const ZO_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let ZO_GEO=null;
function petZorroGeo(){ if(ZO_GEO) return ZO_GEO; const D=ZO_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#e8772e','#f6efe4','#f8f3ea','#f6efe4','#1d1a1a','#5a3420'].map(h=>new THREE.Color(h));   // naranja, blanco, puntita de la cola, adentro de las orejas, naricita, calcetines
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#b35a22']);
  return ZO_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
''' % (PIEL,HUE,EYE)
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_perro:'perro',", NEW+"const PET_NUEVO={pt_zorro:'zorro', pt_perro:'perro',")
rep("    if(kind==='ping'||kind==='rana'||kind==='buho'||kind==='perro'){\n      const J=kind==='perro'?","    if(kind==='ping'||kind==='rana'||kind==='buho'||kind==='perro'||kind==='zorro'){\n      const J=kind==='zorro'?jiSkin(fig,'zorro',petZorroGeo(),DES_FVC,ZO_EYE)   // v315: el zorrito nuevo (ver petZorroGeo)\n        : kind==='perro'?")
rep("  if(N.kind==='perro'){ const s=","  if(N.kind==='perro'||N.kind==='zorro'){ const s=")
rep("    R('cola',-.15,Math.sin(t*(k>.15?16:7))*(k>.15?.55:.3),0); return; }","    if(N.kind==='zorro') R('cola',.06*Math.sin(t*1.6),Math.sin(t*(k>.15?6:2.2))*(k>.15?.3:.18),0); else R('cola',-.15,Math.sin(t*(k>.15?16:7))*(k>.15?.55:.3),0); return; }   // (la colota del zorrito se mece despacito)")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
