# Mete el perrito nuevo (mascota) al juego: python3 meter_perrito_al_juego.py juego.html out/piel.json perrito_huesos_anim.json
# PE_PIEL guarda la piel empacada (un color por punto); petPerroGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.perro: sus huesitos (cuerpo, cabeza, orejas, 4 patitas y colita) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Si ya estaba, solo cambia la piel y los huesitos.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const PE_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.perro=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
if 'const PE_PIEL=' in s:
  a=s.index('const PE_PIEL='); b=s.index(';\n',a); s=s[:a]+PIEL+s[b+1:]
  a=s.index('ANI_HUESOS.perro='); b=s.index(';\n',a); s=s[:a]+HUE+s[b+1:]
  a=s.index('const PE_EYE='); b=s.index(';',a); s=s[:a]+'const PE_EYE='+EYE+s[b:]
  open(HTML,'w').write(s); print('listo: piel y huesitos cambiados'); sys.exit()
NEW='''// v315: el perrito nuevo (mascota), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_perrito.py): una sola piel suave
// caramelo con hocico, pecho, pancita y plantitas crema, orejas largas café oscuro que cuelgan, parche en el ojo izquierdo, nariz café oscuro, collar rojo
// un poquito levantado y colita parada. Costura al centro de la cabeza y del lomo. Sus huesitos en ANI_HUESOS.perro
%s
%s
const PE_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let PE_GEO=null;
function petPerroGeo(){ if(PE_GEO) return PE_GEO; const D=PE_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#c98b4f','#f3e2c4','#7a4a2a','#6e4126','#3a2420','#d8302f','#f3e2c4'].map(h=>new THREE.Color(h));   // caramelo, crema, orejas, parche, nariz, collar, plantitas
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#8a5a32']);
  return PE_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
''' % (PIEL,HUE,EYE)
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_conejo:'conejo',", NEW+"const PET_NUEVO={pt_perro:'perro', pt_conejo:'conejo',")
rep("    if(kind==='ping'||kind==='rana'||kind==='buho'){\n      const J=kind==='ping'?","    if(kind==='ping'||kind==='rana'||kind==='buho'||kind==='perro'){\n      const J=kind==='perro'?jiSkin(fig,'perro',petPerroGeo(),DES_FVC,PE_EYE)   // v315: el perrito nuevo (ver petPerroGeo)\n        : kind==='ping'?")
rep("  if(N.kind==='rana'){ jiRanaAnim(","""  if(N.kind==='perro'){ const s=Math.sin(pet.ph)*k, s2=Math.sin(2*pet.ph)*k, idle=1-k, R=(n,x,y,z)=>{ const b=B[n]; if(b) b.rotation.set(x,y,z); };   // v315: camina en cruz, las orejas se mecen y mueve la colita (más rápido si camina)
    const br=Math.sin(t*2.2+pet.side); B.cuerpo.scale.set(1,1+.018*br,1+.01*br);
    R('pata_del_d',.42*s,0,0); R('pata_tras_i',.42*s,0,0); R('pata_del_i',-.42*s,0,0); R('pata_tras_d',-.42*s,0,0);
    R('cabeza',.05*s2,idle*Math.sin(t*.6+pet.side)*.35,0); R('oreja_d',.12*s2,0,.1*Math.abs(s)+.04*Math.sin(t*1.3)); R('oreja_i',.12*s2,0,-.1*Math.abs(s)-.04*Math.sin(t*1.3+1));
    R('cola',-.15,Math.sin(t*(k>.15?16:7))*(k>.15?.55:.3),0); return; }
  if(N.kind==='rana'){ jiRanaAnim(""")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
