# Mete al caracol de galleta con queso fundido (Luna de queso) al juego: python3 meter_rcaracol_al_juego.py juego.html carpeta_out
# Cambia el caracol de lcMake() (cuerpo de queso con huesitos; las galletas quedan igual, con queso entre cada una y arriba), su parte de lcTick() (se encoge y
# estira, gotitas y rastro) y su dibujito de lcThumb(). Se puede correr otra vez.
import sys,json
HTML,O=sys.argv[1:3]; J=lambda n:json.dumps(json.load(open(f'{O}/{n}.json')),separators=(',',':')); s=open(HTML).read()
T='// v315: el caracol de galleta con queso fundido (Luna de queso, idea de Roger)'
GEO=T+''': el cuerpo del caracol mascota sin concha, hecho queso derretido
// (herramientas/modelos/piel_rcaracol.py), y sus 4 galletas de siempre con queso entre cada una y arriba, escurriendo. Le caen gotitas y deja un rastro
// que se va secando. Sus huesitos en ANI_HUESOS.rcaracol
const QC_PIEL=@C, QC_CONCHA=@Q;
ANI_HUESOS.rcaracol=@H;
const QC_ALTO=1.15;
let QC_GEO=null, QC_GEO2=null;
function qcPiel(D,COL){ const s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%2,D.f*3));
  const C=COL.map(h=>new THREE.Color(h).convertSRGBToLinear()), pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=C[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1)); return g; }
function qcCuerpoGeo(){ return QC_GEO||(QC_GEO=qcPiel(QC_PIEL,['#f5ae2e','#ffd258'])); }   // queso calientito, y lo derretido más clarito
// el queso de la concha, con los hoyitos de la galleta de arriba (dots: los que no tapó el queso; su café ya va en lineal, como los colores de qcPiel: sin la textura de fieltro, si no, salía todo pálido)
function qcConchaGeo(){ return QC_GEO2||(QC_GEO2=desMerge([[qcPiel(QC_CONCHA,['#ffc846']),0,0,0,1,1,1,0,0,0,'vc'], ...[-1,0,1].flatMap(a=>[-1,0,1].filter(b=>a||b).map(b=>{ const x=a*.18, z=b*.18, r=.07; return [sphereG,x*Math.cos(r)+z*Math.sin(r),.461,-x*Math.sin(r)+z*Math.cos(r),.028,.011,.028,0,0,0,'#642b07']; }))])); }
function qcMat(){ return LC_MAT.queso||(LC_MAT.queso=new THREE.MeshStandardMaterial({vertexColors:true, roughness:.24, metalness:0, emissive:'#3a1c00', emissiveIntensity:.35})); }   // brillosito, como derretido
// gotitas y rastro de todos los caracoles: 2 dibujos en total. LC.qg = gotas {c, l (de dónde cae, en sus medidas), t, p, w}; LC.qr = manchitas {p, q, w, t}
const QC_VIDA=8, QC_MAXR=260, QC_MAXG=48, QC_BROTES=[[.0,.36,.66],[.05,.33,.67],[-.16,.42,.52],[.17,.4,.5],[.25,.14,-.2],[-.25,.14,-.05],[.22,.13,-.5],[-.2,.13,-.45]];
function qcMalla(){ if(LC.qR) return; const m=new THREE.MeshStandardMaterial({color:new THREE.Color('#ffc846').convertSRGBToLinear(), roughness:.2, metalness:0, emissive:'#3a1c00', emissiveIntensity:.35});
  const mk=(g,n)=>{ const im=new THREE.InstancedMesh(g,m,n); im.count=0; im.frustumCulled=false; im.castShadow=false; spaceScene.add(im); return im; };
  LC.qR=mk(new THREE.SphereGeometry(1,12,5,0,Math.PI*2,0,Math.PI/2),QC_MAXR); LC.qG=mk(new THREE.SphereGeometry(1,10,8),QC_MAXG); LC.qr=[]; LC.qg=[]; }
function qcMancha(S,d,w,vida){ if(LC.qr.length>=QC_MAXR) LC.qr.shift(); LC.qr.push({p:new THREE.Vector3().copy(S.c).addScaledVector(d,surfSR(S,d)-.004), q:new THREE.Quaternion().setFromUnitVectors(_y1,d), w, t:0, v:vida||QC_VIDA}); }
function qcCaracol(S,c,dt,pd){ if(pd>45){ c.qx=null; return; } qcMalla(); const s=c.s, min=settings.quality==='min';
  if(c.st==='walk'){ const p=_lcA.set((Math.random()-.5)*.16,0,-.55*QC_ALTO); c.o.localToWorld(p); if(!c.qx) c.qx=p.clone(); if(c.qx.distanceTo(p)>(min?.42:.21)*s){ c.qx.copy(p); qcMancha(S,_lcB.copy(p).sub(S.c).normalize(),s*(.2+Math.random()*.08)); } }
  if(min || c.hide>.25) return; c.qt=(c.qt===undefined?Math.random()*1.2:c.qt)-dt; if(c.qt>0) return; c.qt=.5+Math.random()*.9;
  if(LC.qg.length<QC_MAXG){ const b=QC_BROTES[(Math.random()*QC_BROTES.length)|0]; LC.qg.push({c, B:c.B, l:new THREE.Vector3(b[0],b[1],b[2]).multiplyScalar(QC_ALTO), t:0, p:new THREE.Vector3(), w:(.026+Math.random()*.014)*s, vy:0}); } }
function qcTick(S,dt){ if(!LC.qR) return; let n=0; const R=LC.qR, G=LC.qG;
  for(let i=LC.qg.length-1;i>=0;i--){ const g=LC.qg[i]; g.t+=dt; const F=.75;   // se forma, se estira y cae
    if(g.t<F){ if(g.c.B!==g.B || !g.B.o.visible || g.c.hide>.4){ LC.qg.splice(i,1); continue; } g.p.copy(g.l); g.c.o.localToWorld(g.p); g.up=(g.up||new THREE.Vector3()).copy(g.c.d); g.p.addScaledVector(g.up,-g.w*1.2*(g.t/F)); continue; }
    g.vy+=5*dt; g.p.addScaledVector(g.up,-g.vy*dt); const d=_lcA.copy(g.p).sub(S.c), r=d.length(); d.divideScalar(r); if(r<=surfSR(S,d)+g.w*.4 || g.t>4){ qcMancha(S,d,g.w*2.6,3.5); LC.qg.splice(i,1); } }
  for(const g of LC.qg){ const k=Math.min(1,g.t/.75), e=1+Math.min(.7,g.t<.75?k*.6:.35+g.vy*.2); _lcO.position.copy(g.p); _lcO.quaternion.setFromUnitVectors(_y1,g.up); _lcO.scale.set(g.w*k/Math.sqrt(e),g.w*k*e,g.w*k/Math.sqrt(e)); _lcO.updateMatrix(); G.setMatrixAt(n++,_lcO.matrix); }
  G.count=n; G.instanceMatrix.needsUpdate=true; n=0;
  for(let i=LC.qr.length-1;i>=0;i--){ const m=LC.qr[i]; m.t+=dt; if(m.t>=m.v){ LC.qr.splice(i,1); continue; } const k=Math.min(1,m.t/.3)*Math.min(1,(m.v-m.t)/(m.v*.4)), w=m.w*k; _lcO.position.copy(m.p); _lcO.quaternion.copy(m.q); _lcO.scale.set(w,m.w*.13*Math.sqrt(k)+.001,w); _lcO.updateMatrix(); R.setMatrixAt(n++,_lcO.matrix); }
  R.count=n; R.instanceMatrix.needsUpdate=true; }
function qcLimpia(){ if(LC.qR){ LC.qr.length=0; LC.qg.length=0; LC.qR.count=LC.qG.count=0; } }
'''.replace('@C',J('cuerpo')).replace('@Q',J('concha')).replace('@H',J('huesos_anim'))
BR='''  else if(k==='caracol'){ const sh=lcShell(), CS=1.25, s=new THREE.Group(); s.scale.setScalar(CS); s.position.set(0,.4,-.23);   // v315: con queso fundido (ver qcCuerpoGeo). (v298, idea de Roger: 4 galletas saladas acostadas, una sobre otra, casi un cubo)
    for(let j=0;j<4;j++){ const m=lcPart(s,boxG,sh,.56,.11,.56,0,j*.135,0); m.rotation.y=(j%2?1:-1)*.07; } mergeStatic(s); s.add(new THREE.Mesh(qcConchaGeo(),qcMat())); o.add(s); P.shell=s;
    const soft=new THREE.Group(), sk=aniSkin('rcaracol',qcCuerpoGeo(),qcMat()), ey=new THREE.Group(); o.add(soft); sk.m.scale.setScalar(QC_ALTO); soft.add(sk.m); sk.b.cabeza.add(ey); ey.position.copy(sk.hp).negate(); B.eyes=lcGoogly(ey,ey,QC_PIEL.eyes,1); P.soft=soft; P.head=sk.b.cabeza; P.hz=P.head.position.z; P.ey=ey; }
'''
def cambia(s,ini,fin,nuevo,desde=0): a=s.index(ini,desde); b=s.index(fin,a+len(ini)); return s[:a]+nuevo+s[b:]
mk="function lcMake(k){"; C="  else if(k==='caracol'){"
s=cambia(s,T,mk,GEO) if T in s else s.replace(mk,GEO+mk,1)
s=cambia(s,C,"  else if(k==='medusa'){",BR,s.index(mk))
TK="P.soft.scale.set(1,Math.max(.02,1-c.hide),Math.max(.02,1-c.hide*.85)); }"
NT="""const w=1-c.hide, on=Math.sin(c.t*2.4);   // v315: camina estirándose y encogiéndose; al esconderse se derrite: queda un charquito y la concha baja
      P.soft.scale.set(1+c.hide*.38-on*.02*w, Math.max(.1,w)*(1-on*.025), 1-c.hide*.12+on*.05*w); P.head.rotation.set(.07*Math.sin(c.t*2.4+.8),.16*Math.sin(c.t*.9)*w,.05*Math.sin(c.t*1.7)*w); P.head.scale.setScalar(1-c.hide*.45); P.head.position.z=P.hz-c.hide*.12; P.ey.visible=c.hide<.75;   // (la cabeza se mete entre las galletas)
      P.shell.position.y=.4-c.hide*.27; P.shell.rotation.z=.035*Math.sin(c.t*2.4+1.2)*w; qcCaracol(S,c,dt,pd); }"""
if TK in s: s=s.replace(TK,NT,1)
assert "qcCaracol(S,c,dt,pd); }" in s
a="  LC.qT-=dt; if(LC.qT<=0){ LC.qT=.4; lcQuery(S); }\n"
if "qcTick(S,dt);" not in s: assert s.count(a)==1; s=s.replace(a,a+"  qcTick(S,dt);   // v315: gotitas y rastro de los caracoles de queso\n")
a="function lcFree(){ "
if "function lcFree(){ qcLimpia();" not in s: s=s.replace(a,a+"qcLimpia(); ",1)
s=cambia(s,C,"  else if(k==='medusa'){",'''  else if(k==='caracol'){ const Q='#f4b53c', D='#ffd76a';   // v315: con queso fundido
    E(.5,.87,.4,.05,D); E(.52,.8,.36,.1,Q); E(.78,.66,.09,.16,Q); g.strokeStyle=C(Q); g.lineWidth=X(.035); for(const x of [.74,.86]){ g.beginPath(); g.moveTo(X(.79),X(.5)); g.lineTo(X(x),X(.3)); g.stroke(); }
    E(.79,.5,.12,.11,Q); if(!sil){ E(.79,.43,.1,.045,D); for(const [x,h] of [[.72,.1],[.79,.05],[.86,.12]]) E(x,.45+h*.5,.018,h*.6,D); }
    for(let j=0;j<4;j++) R(.2+(j%2)*.02,.7-j*.105,.42,.085,'#e8c27a'); if(!sil){ for(let j=0;j<3;j++) R(.2,.68-j*.105,.44,.022,D); R(.25,.365,.33,.03,D); for(const [x,y,h] of [[.27,.45,.07],[.42,.44,.05],[.55,.47,.09],[.33,.6,.05],[.5,.7,.05]]) E(x,y,.017,h,D); }
    eye(.74,.28,.055); eye(.87,.28,.055); }
''',s.index("function lcThumb("))
s=s.replace("desc:'Concha de galleta salada: se esconde en ella', main:'#e8c27a', acc:'#f3e2c0'","desc:'Concha de galleta salada: se esconde en ella', main:'#e8c27a', acc:'#f4b53c'")
open(HTML,'w').write(s); print('listo, caracol de queso fundido',len(GEO)//1024,'KB')
