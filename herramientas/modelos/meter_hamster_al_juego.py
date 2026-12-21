# Mete el hámster nuevo (mascota) al juego: python3 meter_hamster_al_juego.py juego.html out/piel.json hamster_huesos_anim.json
# HA_PIEL guarda la piel empacada (un color por punto); petHamsterGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.hamster: sus huesitos (cuerpo, cabeza, orejas, 4 patitas y colita) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Si ya estaba, solo cambia la piel y los huesitos.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const HA_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.hamster=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
if 'const HA_PIEL=' in s:
  a=s.index('const HA_PIEL='); b=s.index(';\n',a); s=s[:a]+PIEL+s[b+1:]
  a=s.index('ANI_HUESOS.hamster='); b=s.index(';\n',a); s=s[:a]+HUE+s[b+1:]
  a=s.index('const HA_EYE='); b=s.index(';',a); s=s[:a]+'const HA_EYE='+EYE+s[b:]
  open(HTML,'w').write(s); print('listo: piel y huesitos cambiados'); sys.exit()
NEW='''// v315: el hámster nuevo (mascota), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_hamster.py): una bolita suave
// color durazno sin cuello, con cachetotes y hocico crema, naricita rosita, orejitas redondas con su rosita adentro, pancita crema, patitas cortitas rositas
// y colita de pompón crema. Costura al centro de la cabeza y del lomo. Sus huesitos en ANI_HUESOS.hamster
%s
%s
const HA_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let HA_GEO=null;
function petHamsterGeo(){ if(HA_GEO) return HA_GEO; const D=HA_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#e0a866','#f6ead0','#f6ead0','#f2a7b5','#ee8fa3','#f2b3bd'].map(h=>new THREE.Color(h));   // durazno, crema, colita, adentro de las orejas, naricita, patitas
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#b07a42']);
  return HA_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
''' % (PIEL,HUE,EYE)
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_raton:'raton',", NEW+"const PET_NUEVO={pt_hamster:'hamster', pt_raton:'raton',")
rep("||kind==='raton'){\n      const J=kind==='raton'?","||kind==='raton'||kind==='hamster'){\n      const J=kind==='hamster'?jiSkin(fig,'hamster',petHamsterGeo(),DES_FVC,HA_EYE)   // v315: el hámster nuevo (ver petHamsterGeo)\n        : kind==='raton'?")
rep("  if(N.kind==='perro'||N.kind==='zorro'||N.kind==='raton'){ const s=","  if(N.kind==='perro'||N.kind==='zorro'||N.kind==='raton'||N.kind==='hamster'){ const s=")
rep("const s=Math.sin(pet.ph)*k, s2=Math.sin(2*pet.ph)*k","const hm=N.kind==='hamster', s=Math.sin(pet.ph*(hm?1.4:1))*k*(hm?.6:1), s2=Math.sin(2*pet.ph)*k")   # (el hámster: pasitos más cortos y más seguidos)
rep("    if(N.kind==='raton') R('cola',","    if(N.kind==='hamster'){ const rb=Math.abs(Math.sin(pet.ph))*k; B.cuerpo.position.y=(B.cuerpo.userData.y0??=B.cuerpo.position.y)+rb*.03; R('cola',0,Math.sin(t*(k>.15?9:3))*.25,0); }   // pasitos cortos con un rebotito y la colita que se menea\n    else if(N.kind==='raton') R('cola',")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
