# Mete el unicornio nuevo (mascota) al juego: python3 meter_unicornio_al_juego.py juego.html out/piel.json unicornio_huesos_anim.json
# UN_PIEL guarda la piel empacada (un color por punto); petUnicornioGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.unicornio: sus huesitos (cuerpo, cabeza, orejas, 4 patitas y la cola) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Si ya estaba, solo cambia la piel y los huesitos.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const UN_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.unicornio=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
if 'const UN_PIEL=' in s:
  a=s.index('const UN_PIEL='); b=s.index(';\n',a); s=s[:a]+PIEL+s[b+1:]
  a=s.index('ANI_HUESOS.unicornio='); b=s.index(';\n',a); s=s[:a]+HUE+s[b+1:]
  a=s.index('const UN_EYE='); b=s.index(';',a); s=s[:a]+'const UN_EYE='+EYE+s[b:]
  open(HTML,'w').write(s); print('listo: piel y huesitos cambiados'); sys.exit()
NEW='''// v315: el unicornio nuevo (mascota), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_unicornio.py): una sola piel
// suave blanca con hocico rosa y 2 naricitas, cuerno dorado en espiral, orejitas en pico con su rosa adentro, melena y cola de mechones arcoíris pastel
// y pezuñas doradas clarito. Costura al centro de la cabeza y del lomo. Sus huesitos en ANI_HUESOS.unicornio
%s
%s
const UN_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let UN_GEO=null;
function petUnicornioGeo(){ if(UN_GEO) return UN_GEO; const D=UN_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#fbf8f4','#f6c6c8','#f6c0c8','#7a4a3a','#e7c56a','#c9a04a','#e9d39a','#f7b8cc','#f9e3a0','#bfe8cf','#b9d6f2','#cdb8ea'].map(h=>new THREE.Color(h));   // blanco, hocico rosa, adentro de las orejas, naricitas, cuerno, su rayita, pezuñas y el arcoíris (rosa, amarillo, menta, azul y lila)
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#e6dcd2']);
  return UN_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
''' % (PIEL,HUE,EYE)
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_tortuga:'cuco',", NEW+"const PET_NUEVO={pt_unicornio:'unicornio', pt_tortuga:'cuco',")
rep("||kind==='pollito'||kind==='abeja'){\n      const J=kind==='abeja'?","||kind==='pollito'||kind==='abeja'||kind==='unicornio'){\n      const J=kind==='unicornio'?jiSkin(fig,'unicornio',petUnicornioGeo(),DES_FVC,UN_EYE)   // v315: el unicornio nuevo (ver petUnicornioGeo)\n        : kind==='abeja'?")
rep("||N.kind==='panda'||N.kind==='koala'){ const ","||N.kind==='panda'||N.kind==='koala'||N.kind==='unicornio'){ const ")
rep("    else if(N.kind==='raton') R('cola',","    else if(N.kind==='unicornio') R('cola',.08*Math.sin(t*1.5),Math.sin(t*(k>.15?7:2.4))*(k>.15?.3:.15),0);   // (la cola de mechones se mece)\n    else if(N.kind==='raton') R('cola',")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
