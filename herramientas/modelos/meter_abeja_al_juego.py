# Mete la abejita nueva (mascota) al juego: python3 meter_abeja_al_juego.py juego.html out/piel.json abeja_huesos_anim.json
# AB_PIEL guarda la piel empacada (un color por punto); petAbejaGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.abeja: sus huesitos (cuerpo, cabeza, 2 antenitas y 2 alas) para moverla con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Si ya estaba, solo cambia la piel y los huesitos.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const AB_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.abeja=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
if 'const AB_PIEL=' in s:
  a=s.index('const AB_PIEL='); b=s.index(';\n',a); s=s[:a]+PIEL+s[b+1:]
  a=s.index('ANI_HUESOS.abeja='); b=s.index(';\n',a); s=s[:a]+HUE+s[b+1:]
  a=s.index('const AB_EYE='); b=s.index(';',a); s=s[:a]+'const AB_EYE='+EYE+s[b:]
  open(HTML,'w').write(s); print('listo: piel y huesitos cambiados'); sys.exit()
NEW='''// v315: la abejita nueva (mascota, vuela), hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_abeja.py): una sola piel
// suave amarilla con cabeza redonda, cuerpo de huevito con 2 rayas gris oscuro que le dan la vuelta, 2 alas de fieltro blanco, 2 antenitas con su bolita
// y el aguijón chiquito. Costura al centro de la cabeza y del cuerpo. Sus huesitos en ANI_HUESOS.abeja
%s
%s
const AB_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let AB_GEO=null;
function petAbejaGeo(){ if(AB_GEO) return AB_GEO; const D=AB_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#ffd24a','#f6f4ee','#3b3a3e','#3b3a3e'].map(h=>new THREE.Color(h));   // amarillo, las alas blancas, las rayas gris oscuro y las antenitas y el aguijón (del mismo gris)
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#d9b23a']);
  return AB_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
''' % (PIEL,HUE,EYE)
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_pollito:'pollito',", NEW+"const PET_NUEVO={pt_abeja:'abeja', pt_pollito:'pollito',")
rep("||kind==='koala'||kind==='pollito'){\n      const J=kind==='pollito'?","||kind==='koala'||kind==='pollito'||kind==='abeja'){\n      const J=kind==='abeja'?jiSkin(fig,'abeja',petAbejaGeo(),DES_FVC,AB_EYE)   // v315: la abejita nueva (ver petAbejaGeo)\n        : kind==='pollito'?")
rep("  if(N.kind==='pollito'){ const s=","  if(N.kind==='abeja'){ const fl=Math.sin(t*30), R=(n,x,y,z)=>{ const b=B[n]; if(b) b.rotation.set(x,y,z); };   // v315: aletea rapidito siempre, las antenitas se mecen como resortito y flota\n    R('ala_d',0,0,.45*fl); R('ala_i',0,0,-.45*fl); R('antena_d',.18*Math.sin(t*3.1),0,.1*Math.sin(t*2.3)); R('antena_i',.18*Math.sin(t*3.1+.8),0,-.1*Math.sin(t*2.3+.5));\n    R('cabeza',.05*Math.sin(t*1.3),walk?0:Math.sin(t*.7+pet.side)*.3,0); B.cuerpo.rotation.x=.06*Math.sin(t*2.4); return; }\n  if(N.kind==='pollito'){ const s=")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
