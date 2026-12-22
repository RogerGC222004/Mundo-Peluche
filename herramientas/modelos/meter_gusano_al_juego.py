# Mete al gusanito de queso nuevo (Luna de queso) al juego: python3 meter_gusano_al_juego.py juego.html out/piel.json out/huesos_anim.json
# Cambia lo del gusanito en lcMake() por la piel suave con huesitos, su movimiento en lcTick() (la ola pasa por los huesitos) y su dibujito del libro
# (lcThumb). Los ojos son los saltones de siempre (lcGoogly, del ratoncito de queso), pegados al huesito de la cabeza. Se puede correr otra vez.
import sys,json
HTML,PJ,HJ=sys.argv[1:4]; D=json.load(open(PJ)); HU=json.load(open(HJ)); s=open(HTML).read(); ALTO=1.93   # (del mismo largo que el de antes: 2.5)
T='// v315: el gusanito de queso nuevo (Luna de queso)'
GEO=T+'''; hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_gusano.py): una sola piel suave,
// cabeza levantada, 4 pancitas alternadas de queso amarillo y anaranjado, hoyitos hundiditos y 2 antenitas. Ojos saltones aparte (lcGoogly). Cada pancita
// tiene su huesito (ANI_HUESOS.gusano) y la ola del caminar pasa por todas
const GQ_PIEL=@P;
ANI_HUESOS.gusano=@H;
const GQ_ALTO=@A;
let GQ_GEO=null;
function gquesoGeo(){ if(GQ_GEO) return GQ_GEO; const D=GQ_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%2,D.f*3));
  const COL=['#f2c24e','#ee8038','#e0a02c','#f08a3c'].map(h=>new THREE.Color(h));   // queso, queso anaranjado, adentro de los hoyitos y las bolitas de las antenas
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y,z))),S.length,.0032,3,false),0,0,0,1,1,1,0,0,0,'#cf8a2e']);
  return GQ_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
// c.t: su reloj; h: qué tan metido va en el suelo (0 a 1). La ola pasa de la cabeza a la colita; al meterse, la colita es la última en hundirse
function gquesoMueve(P,t,h){ const w=1-h; P.head.rotation.set(.1*Math.sin(t*2.5)+h*.5,.14*Math.sin(t*5+.6)*w,.05*Math.sin(t*5)*w);
  P.ant.forEach((b,j)=>{ b.rotation.z=.09*Math.sin(t*5+j*1.3); b.rotation.x=.08*Math.sin(t*5.7+j); });
  P.seg.forEach((b,j)=>{ const a=t*5-(j+1)*.9, q=b.userData.p0; b.position.set(q.x+Math.sin(a)*.042*(j+1)*w, q.y+Math.max(0,Math.sin(a*1.2))*.035*w+Math.sin(Math.PI*Math.min(1,h))*.06*(j+1), q.z); b.rotation.y=-Math.cos(a)*.16*w; }); }
'''.replace('@P',json.dumps(D,separators=(',',':'))).replace('@H',json.dumps(HU,separators=(',',':'))).replace('@A',str(ALTO))
BR='''  else if(k==='gusano'){ const sk=aniSkin('gusano',gquesoGeo(),DES_FVC), E=GQ_PIEL.eyes, b=sk.b; sk.m.scale.setScalar(GQ_ALTO); o.add(sk.m);   // v315: el gusanito de queso nuevo (ver gquesoGeo). Va en o, no en st: al final st se funde en una pieza fija y se perderían los huesitos
    const ey=new THREE.Group(); b.cabeza.add(ey); ey.position.copy(sk.hp).negate(); B.eyes=lcGoogly(ey,ey,E,1); P.head=b.cabeza; P.ant=[b.antena_d,b.antena_i]; P.seg=[b.seg2,b.seg3,b.seg4]; for(const m of P.seg) m.userData.p0=m.position.clone(); }
'''
def cambia(s,ini,fin,nuevo,desde=0): a=s.index(ini,desde); b=s.index(fin,a+len(ini)); return s[:a]+nuevo+s[b:]
mk="function lcMake(k){"
s=cambia(s,T,mk,GEO) if T in s else s.replace(mk,GEO+mk,1)
s=cambia(s,"  else if(k==='gusano'){","  else if(k==='caracol'){",BR,s.index(mk))
viejo="hop=-c.hide*1.1*s; P.seg.forEach((m,j)=>{ m.position.x=Math.sin(c.t*5-j*.9)*.12; m.position.y=(.32-(j+1)*.035)-Math.max(0,c.hide*1.4-(4-j)*.25)*.6; }); }"
if viejo in s: s=s.replace(viejo,"hop=-c.hide*2.1*s; gquesoMueve(P,c.t,c.hide); }")
assert "gquesoMueve(P,c.t,c.hide); }" in s
m0="const w=.38*c.s; _lcO.scale.set(w,w*.45,w)"
if m0 in s: s=s.replace(m0,"const w=.62*c.s; _lcO.scale.set(w,w*.45,w)")   # el montoncito, a su medida
s=cambia(s,"  else if(k==='gusano'){","  else if(k==='caracol'){",'''  else if(k==='gusano'){ const Q='#f2c24e', O='#ee8038', H='#d8932a';   // v315: como el nuevo
    g.strokeStyle=C(Q); g.lineWidth=X(.03); for(const [x,y] of [[.62,.14],[.84,.14]]){ g.beginPath(); g.moveTo(X(.73+(x-.73)*.4),X(.34)); g.lineTo(X(x),X(y)); g.stroke(); E(x,y,.04,.04,O); }
    E(.13,.8,.08,.085,O); E(.27,.76,.11,.125,Q); E(.42,.74,.12,.145,O); E(.6,.73,.15,.155,Q); E(.73,.45,.2,.18,Q);
    if(!sil) for(const [x,y,r] of [[.12,.78,.02],[.25,.72,.022],[.3,.8,.02],[.4,.69,.028],[.46,.78,.022],[.57,.76,.034],[.67,.82,.02],[.6,.4,.024]]) E(x,y,r,r,H);
    eye(.71,.44,.055); eye(.85,.44,.05); }
''',s.index("function lcThumb("))
s=s.replace("{k:'gusano', n:'Gusanito de queso', desc:'Bolitas de queso: se mete bajo el suelo', main:'#ffd04d', acc:'#f2a93a'}","{k:'gusano', n:'Gusanito de queso', desc:'Bolitas de queso: se mete bajo el suelo', main:'#f2c24e', acc:'#ee8038'}")
open(HTML,'w').write(s); print('listo, gusanito de queso nuevo',len(GEO)//1024,'KB')
