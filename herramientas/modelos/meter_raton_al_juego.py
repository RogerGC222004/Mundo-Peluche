# Mete el ratoncito nuevo (mascota) al juego: python3 meter_raton_al_juego.py juego.html out/piel.json raton_huesos_anim.json
# RA_PIEL guarda la piel empacada (un color por punto); petRatonGeo() la arma con su costura (desMerge, la misma tela DES_FVC de los animalitos del bosque).
# ANI_HUESOS.raton: sus huesitos (cuerpo, cabeza, orejas, 4 patitas y colita) para moverlo con aniSkin. Medidas del ajuste (la mascota se escala a su alto).
# Si ya estaba, solo cambia la piel y los huesitos.
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); D['k']=1; HU=json.load(open(HJ))
s=open(HTML).read()
PIEL='const RA_PIEL=%s;' % json.dumps(D,separators=(',',':')); HUE='ANI_HUESOS.raton=%s;' % json.dumps(HU,separators=(',',':'))
e=D['eyes']; EYE='[%s,[%s]]' % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]))
if 'const RA_PIEL=' in s:
  a=s.index('const RA_PIEL='); b=s.index(';\n',a); s=s[:a]+PIEL+s[b+1:]
  a=s.index('ANI_HUESOS.raton='); b=s.index(';\n',a); s=s[:a]+HUE+s[b+1:]
  a=s.index('const RA_EYE='); b=s.index(';',a); s=s[:a]+'const RA_EYE='+EYE+s[b:]
  open(HTML,'w').write(s); print('listo: piel y huesitos cambiados'); sys.exit()
NEW='''// v315: el ratoncito nuevo (mascota), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_raton.py): una sola piel suave
// gris con cachetes gorditos, hocico crema con naricita rosita, orejotas redondas con su rosita adentro, pancita crema, patitas rositas y la cola larga rosita.
// Sus bigotitos 3D (petRatonBig, cordoncito blanco) van pegados al huesito de la cabeza y se esconden de lejos. Sus huesitos en ANI_HUESOS.raton
%s
%s
const RA_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
let RA_GEO=null;
function petRatonGeo(){ if(RA_GEO) return RA_GEO; const D=RA_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#b9bcc4','#f3ead6','#f2b3bd','#f5b8c4','#ef9aab','#f2b3bd'].map(h=>new THREE.Color(h));   // gris, crema, cola, adentro de las orejas, naricita, patitas
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#8f939c']);
  return RA_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
let RA_BGEO=null;
function petRatonBig(){ if(!RA_BGEO) RA_BGEO=desMerge(RA_PIEL.bigotes.flatMap(b=>[1,-1].map(s=>[new THREE.TubeGeometry(new THREE.LineCurve3(new THREE.Vector3(b[0]*s,b[1],b[2]),new THREE.Vector3(b[3]*s,b[4],b[5])),1,.0065,5,false),0,0,0,1,1,1,0,0,0,'#f4f0e8'])));   // 3 bigotitos de cada lado, de cordoncito
  const m=new THREE.Mesh(RA_BGEO,DES_FVC); m.castShadow=false; return m; }
''' % (PIEL,HUE,EYE)
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const PET_NUEVO={pt_zorro:'zorro',", NEW+"const PET_NUEVO={pt_raton:'raton', pt_zorro:'zorro',")
rep("    if(kind==='ping'||kind==='rana'||kind==='buho'||kind==='perro'||kind==='zorro'){\n      const J=kind==='zorro'?","    if(kind==='ping'||kind==='rana'||kind==='buho'||kind==='perro'||kind==='zorro'||kind==='raton'){\n      const J=kind==='raton'?jiSkin(fig,'raton',petRatonGeo(),DES_FVC,RA_EYE)   // v315: el ratoncito nuevo (ver petRatonGeo)\n        : kind==='zorro'?")
rep("      if(!J.sk) return false; N={kind, sk:J.sk, fl:[]};","      if(!J.sk) return false; N={kind, sk:J.sk, fl:[]};\n      if(kind==='raton'){ const b=petRatonBig(); J.sk.b.cabeza.add(b); b.position.copy(J.sk.hp).negate(); N.bi=b; }   // los bigotitos van con la cabeza (como los ojitos)")
rep("  if(N.kind==='perro'||N.kind==='zorro'){ const s=","  if(N.bi){ P.root.getWorldPosition(_pnV); N.bi.visible=pet===N.st || camera.position.distanceToSquared(_pnV)<64; }   // los bigotitos se esconden de lejos (más de 8 m): ahí ya no se distinguen y parpadeaban\n  if(N.kind==='perro'||N.kind==='zorro'||N.kind==='raton'){ const s=")
rep("function petNuevoAnim(pet,P,t,dt,mv,hop,inW){","const _pnV=new THREE.Vector3();\nfunction petNuevoAnim(pet,P,t,dt,mv,hop,inW){")
rep("    if(N.kind==='zorro') R('cola',","    if(N.kind==='raton') R('cola',.1*Math.sin(t*1.9),Math.sin(t*(k>.15?7:2.6))*(k>.15?.35:.22),0); else if(N.kind==='zorro') R('cola',")
open(HTML,'w').write(s); print('listo, ojos',EYE,len(NEW)//1024,'KB')
