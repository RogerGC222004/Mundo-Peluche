# Mete a Topo nuevo (el que atiende la mina) al juego: python3 meter_topo_al_juego.py juego.html out/piel.json topo_huesos_anim.json
# Cambia makeTopo() completa (la de piezas sueltas, o la nueva si ya estaba) por la piel suave con huesitos. Conserva lo que usa la mina: userData.arm (el brazo
# que saluda: ahora su huesito), eyes (parpadean), lens (el vidrio de la lámpara, brilla de noche) y glow (su resplandor).
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); HU=json.load(open(HJ))
s=open(HTML).read()
NEW='''// v315: Topo nuevo (el que atiende la mina), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_topo.py): una sola piel
// suave café con el hocico y lo del pecho clarito, nariz rosa, casco amarillo con su ala y la cajita de la lamparita, overol azul de mezclilla, manitas, pies
// y colita rosas. Aparte: ojitos de frijolito (parpadean), bigotitos de hilo (en la misma pieza), el vidrio de la lámpara (brilla de noche) y la pala en la
// mano de -x. Saluda con el brazo de +x (userData.arm es su huesito) cuando te acercas. Sus huesitos en ANI_HUESOS.topo
const TP_PIEL=%s;
ANI_HUESOS.topo=%s;
const TP_ALTO=1.55;   // su alto en el mundo, con el casco (como el de antes)
let TP_GEO=null, TP_PALA=null;
function topoGeo(){ if(TP_GEO) return TP_GEO; const D=TP_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#8a5f43','#dcc3a6','#f4a3b4','#4f78b5','#f2c64a','#f3b2bd','#6d727c'].map(h=>new THREE.Color(h));   // café, clarito (hocico y pecho), nariz, overol, casco, rosa (manitas, pies y colita) y la cajita de la lámpara
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y,z))),S.length,.0042,3,false),0,0,0,1,1,1,0,0,0,'#6e4a33']);
  const big=D.bigotitos.flatMap(S=>[1,-1].map(sx=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([x,y,z])=>new THREE.Vector3(sx*x,y,z))),8,.0035,3,false),0,0,0,1,1,1,0,0,0,'#3a2a20']));   // los bigotitos de hilo
  return TP_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams, ...big]); }
function makeTopo(){ const g=new THREE.Group(), S=new THREE.Group(), D=TP_PIEL, E=D.eyes, BH=ANI_HUESOS.topo.bones; S.scale.setScalar(TP_ALTO); g.add(S);
  const sk=aniSkin('topo',topoGeo(),DES_FVC); sk.m.castShadow=true; sk.m.receiveShadow=true; S.add(sk.m); const B=sk.b;
  const at=(nm,o,x,y,z)=>{ const q=BH.find(b=>b[0]===nm); B[nm].add(o); o.position.set(x-q[1],y-q[2],z-q[3]); return o; };   // pega algo a un huesito (en las medidas de la piel)
  // ojitos de frijolito (como los que atienden), mirando hacia donde mira la tela
  const ry=Math.atan2(E[4],E[6]), r=E[3], eyes=at('cabeza',new THREE.Mesh(desMerge([-1,1].flatMap(sd=>[[sphereG,sd*E[0],0,E[2],r,r*1.5,r*.6,0,sd*ry,0,'#151210'],[sphereG,sd*(E[0]-r*.25),r*.55,E[2]+r*.5,r*.3,r*.36,r*.2,0,sd*ry,0,'#ffffff']])),DES_FVC),0,E[1],0);
  // el vidrio de la lámpara y su resplandor (se prenden de noche)
  const L=D.lampara, lm=new THREE.MeshStandardMaterial({color:'#fff3c4', emissive:'#fff3c4', emissiveIntensity:1, roughness:.3}); at('cabeza',new THREE.Mesh(new THREE.CircleGeometry(L.r,20),lm),0,L.c[1],L.c[2]);
  const gc=document.createElement('canvas'); gc.width=gc.height=64; { const c=gc.getContext('2d'), gr=c.createRadialGradient(32,32,2,32,32,32); gr.addColorStop(0,'rgba(255,240,180,1)'); gr.addColorStop(.25,'rgba(255,220,130,.55)'); gr.addColorStop(.6,'rgba(255,200,90,.15)'); gr.addColorStop(1,'rgba(255,190,80,0)'); c.fillStyle=gr; c.fillRect(0,0,64,64); }
  const glow=at('cabeza',new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(gc), transparent:true, depthWrite:false, blending:THREE.AdditiveBlending, opacity:0})),0,L.c[1],L.c[2]+.03); glow.scale.setScalar(.74/TP_ALTO); glow.visible=false;
  // la pala en la mano de -x: agarradera, mango de madera hasta abajo y la pala de metal en el piso
  if(!TP_PALA){ const [hx,hy,hz]=D.pala.mano, top=hy-.04, y0=.17;
    TP_PALA=desMerge([[new THREE.TorusGeometry(1,.3,6,14),hx,hy,hz,.04,.04,.04,0,Math.PI/2,0,'#8a5a30'],[fCyl,hx,(top+y0)/2,hz,.018,top-y0,.018,0,0,0,'#b07a45'],
      [fBox,hx,y0-.005,hz,.075,.03,.03,0,0,0,'#7d838d'],[fBox,hx,.085,hz,.11,.15,.018,0,0,0,'#a9afb8'],[sphereG,hx,.012,hz,.055,.02,.009,0,0,0,'#a9afb8']]); }
  const pala=at('brazo_i',new THREE.Mesh(TP_PALA,DES_FVC),0,0,0); pala.castShadow=true;
  g.userData={arm:B.brazo_d, eyes, lens:lm, glow, blinkT:2, blink:0}; return g; }
'''% (json.dumps(D,separators=(',',':')),json.dumps(HU,separators=(',',':')))
if '// v315: Topo nuevo (el que atiende la mina)' in s: a=s.index('// v315: Topo nuevo (el que atiende la mina)')
else: a=s.index('function makeTopo(){')
b=s.index('(function mineOutside(){',a)
s=s[:a]+NEW+s[b:]
open(HTML,'w').write(s); print('listo, Topo nuevo',len(NEW)//1024,'KB')
