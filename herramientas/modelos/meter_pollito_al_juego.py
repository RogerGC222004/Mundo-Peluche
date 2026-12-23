# Mete el pollito nuevo (mascota) al juego: python3 meter_pollito_al_juego.py juego.html out/piel.json pollito_huesos_anim.json
# PO_PIEL guarda la piel empacada (un color por punto); petPollitoGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.pollito: sus huesitos (cuerpo, cabeza, 2 alitas, 2 piernitas y la colita) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Si ya estaba, solo cambia la piel y los huesitos.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const PO_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.pollito=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
if 'const PO_PIEL=' in s:
  a=s.index('const PO_PIEL='); b=s.index(';\n',a); s=s[:a]+PIEL+s[b+1:]
  a=s.index('ANI_HUESOS.pollito='); b=s.index(';\n',a); s=s[:a]+HUE+s[b+1:]
  a=s.index('const PO_EYE='); b=s.index(';',a); s=s[:a]+'const PO_EYE='+EYE+s[b:]
  open(HTML,'w').write(s); print('listo: piel y huesitos cambiados'); sys.exit()
NEW='''// v315: el pollito nuevo (mascota, de 2 patitas), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_pollito.py): una sola
// piel suave amarilla, bolita de huevo sin cuello, copetito de 3 plumitas, pico naranja, alitas con 3 puntitas onduladas, colita de 3 plumitas en abanico y
// piernitas naranjas con 3 deditos. Costura al centro, del frente a la espalda. Sus huesitos en ANI_HUESOS.pollito
%s
%s
const PO_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let PO_GEO=null;
function petPollitoGeo(){ if(PO_GEO) return PO_GEO; const D=PO_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#ffd84a','#f9c43a','#f5913a'].map(h=>new THREE.Color(h));   // amarillo, las alitas (un poquito más fuerte) y lo naranja (pico, piernitas y pies)
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#d9b23a']);
  return PO_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
''' % (PIEL,HUE,EYE)
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_koala:'koala',", NEW+"const PET_NUEVO={pt_pollito:'pollito', pt_koala:'koala',")
rep("||kind==='panda'||kind==='koala'){\n      const J=kind==='koala'?","||kind==='panda'||kind==='koala'||kind==='pollito'){\n      const J=kind==='pollito'?jiSkin(fig,'pollito',petPollitoGeo(),DES_FVC,PO_EYE)   // v315: el pollito nuevo (ver petPollitoGeo)\n        : kind==='koala'?")
rep("  if(N.kind==='rana'){ jiRanaAnim(","  if(N.kind==='pollito'){ const s=Math.sin(pet.ph)*k, fl=(hop>.05||inW)?Math.sin(t*16)*.45:0, br=Math.sin(t*2.2+pet.side), R=(n,x,y,z)=>{ const b=B[n]; if(b) b.rotation.set(x,y,z); };   // v315: camina de ladito, aletea al saltar y voltea a los lados\n    B.cuerpo.scale.set(1,1+.02*br,1+.012*br); B.cuerpo.rotation.z=.12*s; R('pierna_d',.55*s,0,0); R('pierna_i',-.55*s,0,0);\n    R('cabeza',0,walk?0:Math.sin(t*.7+pet.side)*.45,0); R('ala_d',0,0,.05+Math.abs(fl)); R('ala_i',0,0,-.05-Math.abs(fl)); R('cola',.1*Math.sin(t*1.7),Math.sin(t*(walk?10:3.5))*(walk?.25:.12),0); return; }\n  if(N.kind==='rana'){ jiRanaAnim(")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
