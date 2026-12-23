# Mete el caracol nuevo (mascota) al juego: python3 meter_caracol_al_juego.py juego.html out/piel.json caracol_huesos_anim.json
# CA_PIEL guarda la piel empacada (un color por punto); petCaracolGeo() la arma con su costura y la espiral cosida de la concha (cordoncitos café, de los dos
# lados), en desMerge con la misma tela DES_FVC de los animalitos del bosque.
# ANI_HUESOS.caracol: sus huesitos (cuerpo con la concha, cabeza y colita) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Si ya estaba, cambia todo su bloque (piel, huesitos, ojitos y colores) y se asegura de que se mueva.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const CA_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.caracol=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
NEW='''// v315: el caracol nuevo (mascota), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_caracol.py): una sola piel suave
// verde clarito, cuerpo largo y bajito con su faldita en la planta, cabeza redonda levantada con 2 palitos de bolita (ahí van los ojitos saltones) y la concha
// redonda naranja con su espiral café cosida (cordoncitos, de los dos lados). Costura al centro de la cabeza y del cuerpo. Sus huesitos en ANI_HUESOS.caracol
%s
%s
const CA_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let CA_GEO=null;
function petCaracolGeo(){ if(CA_GEO) return CA_GEO; const D=CA_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#bcd98a','#e08a3e','#a9c977'].map(h=>new THREE.Color(h));   // verde clarito, la concha naranja y la planta (un verde un poquito más fuerte)
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#93b062']);
  const esp=(D.espiral||[]).length>3?[1,-1].map(sx=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(D.espiral.map(([x,y,z])=>new THREE.Vector3(sx*x*D.k,y*D.k,z*D.k))),D.espiral.length*2,.0055*D.k,4,false),0,0,0,1,1,1,0,0,0,'#6e3f1f']):[];   // la espiral cosida de la concha, de los dos lados
  return CA_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams, ...esp]); }
''' % (PIEL,HUE,EYE)
ANIM='''  if(N.kind==='caracol'){ const s=Math.sin(pet.ph*.7), R=(n,x,y,z)=>{ const b=B[n]; if(b) b.rotation.set(x,y,z); };   // v315: se arrastra despacito: el cuerpo se estira y se encoge, la colita hace una onda, voltea a verte y se le mecen los palitos de los ojos (con la cabeza)
    B.cuerpo.scale.set(1,1-.025*s*k,1+.04*s*k); R('cola',0,Math.sin(pet.ph*.7+1.2)*.12*k+Math.sin(t*.9+pet.side)*.05,0);
    R('cabeza',.05*Math.sin(t*1.1)+.04*s*k,walk?0:Math.sin(t*.6+pet.side)*.35,.06*Math.sin(t*1.7)); return; }
'''
if 'const CA_PIEL=' in s:   # ya estaba: cambia todo su bloque (de su comentario hasta el bloque siguiente o PET_NUEVO)
  a=s.index('// v315: el caracol nuevo (mascota'); b=s.index('const PET_NUEVO=',a); c_=s.find('\n// v315: ',a+10)
  if 0<c_<b: b=c_+1
  s=s[:a]+NEW+s[b:]
  if "if(N.kind==='caracol'){" not in s: s=s.replace("  if(N.kind==='rana'){ jiRanaAnim(",ANIM+"  if(N.kind==='rana'){ jiRanaAnim(",1)
  open(HTML,'w').write(s); print('listo: bloque del caracol cambiado'); sys.exit()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_mariquita:'mari',", NEW+"const PET_NUEVO={pt_caracol:'caracol', pt_mariquita:'mari',")
rep("||kind==='loro'||kind==='mari'){\n      const J=kind==='mari'?","||kind==='loro'||kind==='mari'||kind==='caracol'){\n      const J=kind==='caracol'?jiSkin(fig,'caracol',petCaracolGeo(),DES_FVC,CA_EYE)   // v315: el caracol nuevo (ver petCaracolGeo)\n        : kind==='mari'?")
rep("  if(N.kind==='rana'){ jiRanaAnim(",ANIM+"  if(N.kind==='rana'){ jiRanaAnim(")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
