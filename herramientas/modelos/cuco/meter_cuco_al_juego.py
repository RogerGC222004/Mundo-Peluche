# Mete el Cuco nuevo al juego: python3 meter_cuco_al_juego.py juego.html
# Cambia makeTurtle (caparazón, panza y una sola piel con huesos), las medidas de CU, los asientos, la boca y lo que mueve las patas, la colita y la cabeza.
import sys,json,base64,pickle,re,numpy as np
HTML=sys.argv[1]
P=pickle.load(open('/tmp/cuco/out/piezas.pkl','rb')); K=np.load('/tmp/cuco/out/cuco_piel.npz'); I=json.load(open('/tmp/cuco/out/cuco_info.json'))
sys.path.insert(0,'/tmp/cuco'); from formas import Ye_s, YE0
BASE=round(float(YE0),3)
def pack(v,n,uv,f,bi=None,bw=None):
  n_=len(v); q=float(np.abs(v).max())*1.001
  b=bytearray(); b+=np.round(v/q*32767).astype('<i2').tobytes(); b+=np.round(np.clip(n,-1,1)*127).astype('i1').tobytes()
  if len(b)%2: b+=b'\0'
  b+=np.round(np.clip(uv,0,1.999)*32767).astype('<u2').tobytes(); b+=f.astype('<u2').tobytes()
  d=dict(n=n_,f=len(f),q=round(q,5))
  if bi is not None:
    b+=bi[:,0].astype('u1').tobytes(); b+=bi[:,1].astype('u1').tobytes(); b+=np.round(np.clip(bw,0,1)*255).astype('u1').tobytes(); d['sk']=1
  d['b']=base64.b64encode(bytes(b)).decode(); return d
cap=P['caparazon']; pan=P['panza']
capv=cap['v']-[0,BASE,0]
D=dict(cap=pack(capv,cap['n'],cap['uv'],cap['f']),pan=pack(pan['v'],pan['n'],pan['uv'],pan['f']),piel=pack(K['v'],K['n'],K['uv'],K['f'],K['bi'],K['bw']))
# asientos: la altura de la tela del caparazón en cada lugar (rayo desde arriba)
V,F=cap['v'],cap['f']
def alto(x,z):
  best=-1e9
  for t in F:
    a,b,c=V[t]
    d=np.array([[b[0]-a[0],c[0]-a[0]],[b[2]-a[2],c[2]-a[2]]]);
    try: s,r=np.linalg.solve(d,[x-a[0],z-a[2]])
    except np.linalg.LinAlgError: continue
    if s>=-1e-6 and r>=-1e-6 and s+r<=1+1e-6: best=max(best,a[1]+s*(b[1]-a[1])+r*(c[1]-a[1]))
  return best
SEATS=[[0,2.5],[-2.05,.35],[2.05,.35],[-1.45,-2.25],[1.45,-2.25]]
seats=[[x,z,round(alto(x,z),3)] for x,z in SEATS]
TOP=round(float(V[:,1].max()),3)
info=dict(base=BASE,top=TOP,cuello=[round(x,3) for x in I['piv']['cuello']],cabeza=[round(x,3) for x in I['piv']['cabeza']],
  pata_del=[round(x,3) for x in I['piv']['pata_del']],pata_tras=[round(x,3) for x in I['piv']['pata_tras']],cola=[round(x,3) for x in I['piv']['cola']],
  ojo=[I['ojo']['x'],I['ojo']['y'],I['ojo']['z'],I['ojo']['r'],I['ojo']['ang']],mancha=[round(I['mancha_px'][k],2) for k in ('cx','cy','a','b','ang')])
BOCA=[0,4.1,11.95]; hd=I['piv']['cabeza']; boca=[round(BOCA[i]-hd[i],3) for i in range(3)]
print('asientos',seats,'arriba',TOP,'base',BASE,'boca (cabeza)',boca)
js_data='const CU_PIEL='+json.dumps(dict(**D,info=info),separators=(',',':'))+';'

s=open(HTML).read()
a=s.index('// ---------- Cuco: tortuga de orejas rojas gigante')
b=s.index('{ const T=makeTurtle(); scene.add(T.g); CU.g=T.g; CU.parts=T.parts;')
old=s[a:b]
NEW=r'''// ---------- Cuco: tortuga de orejas rojas gigante (camina en tierra y nada en el agua; caben 5 encima) ----------
// Mide como 3 coches de largo, de ancho y de alto. Quien se sube primero la guía; los demás van sentados en el caparazón.
// v313: Cuco nuevo, hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/cuco_*.py). El caparazón, la panza y la piel son suavecitos;
// la piel (cuello, cabeza, patas, colita, garritas, naricitas y la sonrisa de hilo) es UNA sola pieza que se dobla con huesos (cuello, cabeza, cada pata y la colita).
// Conserva sus texturas de IA (caparazón, piel con la mancha roja y panza cosida), sus ojitos que parpadean y su sonrisa.
%DATA%
const CU=(()=>{ const a=5.5, rc=coastAtA(a);
  const r=rc-16, x=Math.cos(a)*r, z=Math.sin(a)*r;
  return {x, z, h:Math.atan2(-Math.cos(a),-Math.sin(a)), y:terrainH(x,z), v:0, w:0, t:0, pitch:0, roll:0, walk:0, swim:0, wet:false,
    A:5.5, B:7.0, BASE:CU_PIEL.info.base, H:CU_PIEL.info.top-CU_PIEL.info.base, R:5.8, net:null, drv:null, look:new THREE.Vector2(), blinkT:3, blink:0, g:null, parts:null, obs:null}; })();
const CU_SEATS=%SEATS%;   // [x, z, alto de la tela del caparazón ahí]
// el modelo de la tortuga (lo usan Cuco y el mini Cuco de la pecera). Las texturas y las piezas se hacen una sola vez
const TURTLE_M={};
function cuGeo(D){ const s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), o=n*9+(n*9)%2, U=new Uint16Array(u.buffer,o,n*2), I=Uint16Array.from(new Uint16Array(u.buffer,o+n*4,D.f*3));
  const g=new THREE.BufferGeometry(), pos=new Float32Array(n*3), nor=new Float32Array(n*3), uv=new Float32Array(n*2);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n*2;i++) uv[i]=U[i]/32767;
  g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('uv',new THREE.BufferAttribute(uv,2)); g.setIndex(new THREE.BufferAttribute(I,1));
  if(D.sk){ const k=o+n*4+D.f*6, si=new Uint16Array(n*4), sw=new Float32Array(n*4);
    for(let i=0;i<n;i++){ const w=u[k+2*n+i]/255; si[i*4]=u[k+i]; si[i*4+1]=u[k+n+i]; sw[i*4]=1-w; sw[i*4+1]=w; }   // cada punto sigue a 2 huesos (el 2o con su peso)
    g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(si,4)); g.setAttribute('skinWeight',new THREE.Float32BufferAttribute(sw,4)); }
  g.computeBoundingSphere(); return g; }
function makeTurtle(){
  const g=new THREE.Group(); g.userData.noBatch=true; const I=CU_PIEL.info;
  const tex=(w,h,draw)=>{ const c=document.createElement('canvas'); c.width=w; c.height=h; const x=c.getContext('2d',{willReadFrequently:true}); draw(x,w,h);
    // pelusita de peluche encima de todo
    const im=x.getImageData(0,0,w,h), d=im.data; for(let i=0;i<d.length;i+=4){ const n=(Math.random()-.5)*22; d[i]+=n; d[i+1]+=n; d[i+2]+=n; } x.putImageData(im,0,0);
    const t=new THREE.CanvasTexture(c); t.encoding=THREE.sRGBEncoding; t.anisotropy=4; return t; };
  const mat=(map,extra)=>new THREE.MeshStandardMaterial(Object.assign({map, roughness:.92, metalness:0}, extra||{}));
  // caparazón: escudos (placas) con costuras oscuras y rayitas amarillas, orilla con borde amarillo (v313: acomodado como la imagen de IA: el centro un poquito abajo y la orillita amarilla en 0.44)
  const shellTex=TURTLE_M.shellTex||(TURTLE_M.shellTex=tex(512,512,(x,w,h)=>{
    x.fillStyle='#46562c'; x.fillRect(0,0,w,h); x.translate(w/2,h*.528); x.scale(.88,.91); x.translate(-w/2,-h/2);
    const P=(u,v)=>[u*w,v*h];
    // rayas amarillas onduladas dentro de cada placa
    const rnd=(()=>{ let s=7; return ()=>((s=(s*16807)%2147483647)/2147483647); })();
    x.lineCap='round';
    for(let k=0;k<90;k++){ const cx=.12+rnd()*.76, cy=.12+rnd()*.76; if(Math.hypot(cx-.5,cy-.5)>.43) continue;
      x.strokeStyle=rnd()<.5?'rgba(205,196,90,.85)':'rgba(170,168,74,.8)'; x.lineWidth=1.6+rnd()*1.8; x.beginPath(); const L=.05+rnd()*.07, an=rnd()*6.28;
      x.moveTo(...P(cx,cy)); x.quadraticCurveTo(...P(cx+Math.cos(an)*L*.5+(rnd()-.5)*.04, cy+Math.sin(an)*L*.5+(rnd()-.5)*.04), ...P(cx+Math.cos(an)*L, cy+Math.sin(an)*L)); x.stroke(); }
    // costuras entre placas (líneas oscuras): fila del centro, costados y orilla
    x.strokeStyle='#26331a'; x.lineWidth=7; x.lineJoin='round';
    const ring=(r)=>{ x.beginPath(); x.ellipse(w/2,h/2,r*w,r*h,0,0,6.283); x.stroke(); };
    ring(.40); ring(.485);
    // fila del centro (vertebrales): 5 placas a lo largo
    const vz=[.14,.29,.43,.57,.71,.86];
    x.beginPath(); vz.forEach(v=>{ const half=.085; x.moveTo(...P(.5-half,v)); x.lineTo(...P(.5+half,v)); }); x.stroke();
    x.beginPath(); for(let i=0;i<vz.length;i++){ const v=vz[i], hw=.085+.015*Math.sin(i); x.lineTo(...P(.5-hw,v)); } x.stroke();
    x.beginPath(); for(let i=0;i<vz.length;i++){ const v=vz[i], hw=.085+.015*Math.sin(i); x.lineTo(...P(.5+hw,v)); } x.stroke();
    // costales: líneas del centro hacia la orilla
    x.beginPath(); [.25,.42,.58,.75].forEach(v=>{ [[.415,.12],[.585,.88]].forEach(([u0,u1])=>{ x.moveTo(...P(u0,v)); const dx=u1-.5, dv=v-.5; x.lineTo(...P(.5+dx*.86, .5+dv*1.02)); }); }); x.stroke();
    // marginales: rayitas cortas en la orilla
    x.lineWidth=5; x.beginPath(); for(let k=0;k<26;k++){ const an=k/26*6.283; x.moveTo(w/2+Math.cos(an)*.40*w, h/2+Math.sin(an)*.40*h); x.lineTo(w/2+Math.cos(an)*.5*w, h/2+Math.sin(an)*.5*h); } x.stroke();
    // borde amarillo de la orilla
    x.strokeStyle='#e0b43c'; x.lineWidth=14; ring(.497);
    // costuras de peluche (puntadas claras) a lo largo de las placas del centro
    x.setLineDash([9,8]); x.strokeStyle='rgba(235,225,170,.55)'; x.lineWidth=2.5; ring(.385); ring(.47); x.setLineDash([]);
  }));
  if(!TURTLE_M.shellReg){ TURTLE_M.shellReg=1; texIAReg(shellTex,'shell',texIARaw('shell',512,512)); }   // v296: caparazón de Cuco de IA (estilo «Peluche mejorado»)
  const shellMat=TURTLE_M.shell||(TURTLE_M.shell=mat(shellTex));
  // panza: amarilla con las placas cosidas (la misma imagen de IA que la panza del disfraz de Tortu)
  const bellyMat=TURTLE_M.belly||(TURTLE_M.belly=mat((()=>{ const T=tex(384,576,(x,w,h)=>{ x.fillStyle='#e2c25e'; x.fillRect(0,0,w,h);
    x.strokeStyle='#8a6a26'; x.lineWidth=5; x.setLineDash([12,9]); x.beginPath(); x.moveTo(w/2,0); x.lineTo(w/2,h); for(const y of [.32,.5,.675]){ x.moveTo(0,y*h); x.lineTo(w,y*h); } x.stroke(); x.setLineDash([]); });
    texIAReg(T,'is_panza',texIARaw('is_panza',384,576)); return T; })(),{roughness:.95}));
  // piel: una sola imagen de 512 x 1024. Arriba la cabeza (con la mancha roja y la nariz lisita), en medio el cuello, las patas y la colita (rayitas a lo largo),
  // abajo los pies lisitos y una franjita para las garritas (beige) y el hilo de la sonrisa y las naricitas (café oscuro)
  const skinMat=TURTLE_M.skin||(TURTLE_M.skin=mat((()=>{ const M=I.mancha;
    const fin=(x,c)=>{ let gr=x.createLinearGradient(0,120,0,215); gr.addColorStop(0,'rgba('+c+',.94)'); gr.addColorStop(1,'rgba('+c+',0)'); x.fillStyle=gr; x.fillRect(0,0,512,215);
      gr=x.createLinearGradient(0,860,0,921); gr.addColorStop(0,'rgba('+c+',0)'); gr.addColorStop(1,'rgba('+c+',.92)'); x.fillStyle=gr; x.fillRect(0,860,512,100);
      x.fillStyle='#d9cfa6'; x.fillRect(0,960,256,64); x.fillStyle='#2a1c10'; x.fillRect(256,960,256,64); };
    const lado=sd=>[sd>0?M[0]:512-M[0], (sd>0?M[4]:180-M[4])*Math.PI/180];   // la mancha de un lado y la del otro (en espejo)
    const T=tex(512,1024,(x,w,h)=>{ x.fillStyle='#3a4927'; x.fillRect(0,0,w,h);
      for(let k=0;k<26;k++){ const u=(k+.5)/26; x.strokeStyle=k%3===0?'rgba(222,212,96,.95)':'rgba(190,196,84,.8)'; x.lineWidth=k%3===0?5:3.2; x.beginPath();
        for(let v=0;v<=1.001;v+=.02){ const xx=(u+.008*Math.sin(v*22+k*1.7))*w; if(v===0) x.moveTo(xx,v*h); else x.lineTo(xx,v*h); } x.stroke(); }
      for(const sd of [1,-1]){ const [cx,an]=lado(sd); x.fillStyle='#d9402b'; x.beginPath(); x.ellipse(cx,M[1],M[2]*1.1,M[3]*1.1,an,0,6.283); x.fill();
        x.fillStyle='rgba(255,130,100,.35)'; x.beginPath(); x.ellipse(cx,M[1],M[2]*.5,M[3]*.45,an,0,6.283); x.fill(); }
      fin(x,'58,73,39'); });
    T.wrapS=THREE.RepeatWrapping;   // (la costura de abajo del cuello y de las patas pasa de 1 a 0)
    texIAReg(T,'tortu_piel',texIASkinPatch(T,512,1024,(x,sk,pt)=>{ x.drawImage(sk,0,0,512,1024);
      if(pt) for(const sd of [1,-1]){ const [cx,an]=lado(sd); x.save(); x.translate(cx,M[1]); x.rotate(an-Math.PI/2); texIADecal(x,pt,0,0,2*M[3]*1.15/.31,2*M[2]*1.15/.71); x.restore(); }
      fin(x,'77,86,40'); }));   // v304: la piel de tortuga de IA de Roger y su mancha roja (la misma del disfraz de Tortu)
    return T; })()));
  const G=TURTLE_M.geo||(TURTLE_M.geo={cap:cuGeo(CU_PIEL.cap), pan:cuGeo(CU_PIEL.pan), piel:cuGeo(CU_PIEL.piel)});
  const shell=new THREE.Mesh(G.cap,shellMat); shell.position.y=I.base; shell.castShadow=true; shell.receiveShadow=true; g.add(shell);   // (respira desde la orilla)
  const belly=new THREE.Mesh(G.pan,bellyMat); belly.castShadow=true; g.add(belly);
  // huesos: el cuello gira para mirarte y la cabeza se inclina, cada pata camina o rema y la colita se menea
  const bone=(p,par)=>{ const b=new THREE.Bone(); b.position.set(p[0],p[1],p[2]); par.add(b); return b; };
  const root=bone([0,0,0],g), neckP=bone(I.cuello,root), headP=bone([I.cabeza[0]-I.cuello[0],I.cabeza[1]-I.cuello[1],I.cabeza[2]-I.cuello[2]],neckP);
  const legs=[];
  [[-1,1],[1,1],[-1,-1],[1,-1]].forEach(([sx,sz],k)=>{ const P=sz>0?I.pata_del:I.pata_tras, p=bone([sx*P[0],P[1],P[2]],root);
    legs.push({p, sx, sz, ph:k===0||k===3?0:Math.PI, y0:P[1]}); });
  const tail=bone(I.cola,root);
  const skin=new THREE.SkinnedMesh(G.piel,skinMat); skin.castShadow=true; g.add(skin);
  g.updateMatrixWorld(true); skin.bind(new THREE.Skeleton([root,neckP,headP,...legs.map(L=>L.p),tail]));
  // ojos amables: cafés con aro amarillo y brillito; párpados que parpadean
  const eyeM=TURTLE_M.eyeM||(TURTLE_M.eyeM=[new THREE.MeshStandardMaterial({color:0x2a1a0e, roughness:.35}), new THREE.MeshStandardMaterial({color:0xd9c64a, roughness:.6}), new THREE.MeshBasicMaterial({color:0xffffff})]);
  const lids=[], O=I.ojo;
  [-1,1].forEach(sd=>{ const e=new THREE.Group(); e.position.set(sd*O[0]-I.cabeza[0],O[1]-I.cabeza[1],O[2]-I.cabeza[2]); e.rotation.y=sd*O[4]*Math.PI/180; e.scale.setScalar(O[3]/.42); headP.add(e);
    const ball=new THREE.Mesh(new THREE.SphereGeometry(.42,16,12),eyeM[0]); e.add(ball);
    const ring=new THREE.Mesh(new THREE.TorusGeometry(.33,.07,6,20),eyeM[1]); ring.position.z=.27; e.add(ring);
    const sh=new THREE.Mesh(new THREE.SphereGeometry(.1,8,6),eyeM[2]); sh.position.set(.12*sd,.15,.38); e.add(sh);
    lids.push(e); });
  return {g, parts:{neckP,headP,headZ0:headP.position.z,lids,legs,shell,tail}};
}
'''
NEW=NEW.replace('%DATA%',js_data).replace('%SEATS%',json.dumps(seats))
s=s[:a]+NEW+s[b:]
def rep(o,n,cnt=1):
  global s
  k=s.count(o); assert k==cnt,(o[:80],k); s=s.replace(o,n)
rep("CU.obs={x:CU.x, z:CU.z, r:5.2, top:CU.y+CU.BASE+CU.H, walk:false}; CU.obs2={x:CU.x, z:CU.z, r:5.2, top:CU.y+CU.BASE+CU.H, walk:false};",
    "CU.obs={x:CU.x, z:CU.z, r:5.5, top:CU.y+CU.BASE+CU.H, walk:false}; CU.obs2={x:CU.x, z:CU.z, r:5.5, top:CU.y+CU.BASE+CU.H, walk:false};")
rep("function cuGround(x,z){ const t=terrainH(x,z), wl=waterLevelAt(x,z); return {t, wl, y:Math.max(t, wl-2.55)}; }",
    "function cuGround(x,z){ const t=terrainH(x,z), wl=waterLevelAt(x,z); return {t, wl, y:Math.max(t, wl-3.05)}; }   // v313: en el agua la orilla del caparazón queda un poquito abajo (como antes)")
rep("    L.p.position.y=1.95+Math.max(0,Math.cos(ph))*.25*mv*(1-C.swim); });","    L.p.position.y=L.y0+Math.max(0,Math.cos(ph))*.25*mv*(1-C.swim); });")
rep("  P.tail.rotation.z=Math.sin(t*1.3)*.15;\n  P.shell.scale.y=C.H*(1+Math.sin(t*1.1)*.006);","  P.tail.rotation.y=Math.sin(t*1.3)*.15;\n  P.shell.scale.y=1+Math.sin(t*1.1)*.006;")
rep("function cucoSeatPose(i){ const S=CU_SEATS[i]; if(!S) return null; const v=new THREE.Vector3(S[0], cuShellY(S[0],S[1])-.415+.12, S[1]); CU.g.localToWorld(v);",
    "function cucoSeatPose(i){ const S=CU_SEATS[i]; if(!S) return null; const v=new THREE.Vector3(S[0], S[2]-.415+.12, S[1]); CU.g.localToWorld(v);")
rep("function cucoMouth(){ return CU.parts.headP.localToWorld(_cuMouth.set(0,-.25,2.75)); }","function cucoMouth(){ return CU.parts.headP.localToWorld(_cuMouth.set(%s)); }" % ','.join(str(x) for x in boca))
rep("  P.headP.position.z=3.2+(Fd.t>.95&&Fd.t<1.35?.7*Math.sin((Fd.t-.95)/.4*Math.PI):0);","  P.headP.position.z=P.headZ0+(Fd.t>.95&&Fd.t<1.35?.7*Math.sin((Fd.t-.95)/.4*Math.PI):0);")
rep("  if(Fd.t>2.3){ CU.feed=null; P.headP.position.z=3.2; } }","  if(Fd.t>2.3){ CU.feed=null; P.headP.position.z=P.headZ0; } }")
assert 'cuShellY' not in s, 'cuShellY aún se usa'
# la novedad de la 313 también nombra a Cuco
oe="los patitos del lago y las gaviotas de la playa son nuevos: suavecitos y de una sola pieza. El conejito anda en 4 patitas y tiene una oreja doblada, y la ovejita tiene lana de bolitas como nube."
ne="los patitos del lago, las gaviotas de la playa y Cuco son nuevos: suavecitos y de una sola pieza. El conejito anda en 4 patitas y tiene una oreja doblada, la ovejita tiene lana de bolitas como nube y Cuco dobla el cuello y las patitas."
oi="the lake ducklings and the beach seagulls are brand new: soft and made in one smooth piece. The bunny walks on 4 paws and has one folded ear, and the lamb has fluffy cloud-like wool."
ni="the lake ducklings, the beach seagulls and Cuco are brand new: soft and made in one smooth piece. The bunny walks on 4 paws and has one folded ear, the lamb has fluffy cloud-like wool and Cuco bends his neck and legs."
if s.count(oe)==2 and s.count(oi)==1: s=s.replace(oe,ne).replace(oi,ni)
open(HTML,'w').write(s)
print('listo', len(js_data)//1024,'KB de datos')
