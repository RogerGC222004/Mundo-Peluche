# mete las pieles nuevas de la gaviota de la isla al juego (GV_PIEL: camina, vuela y el ala); si ya están, solo cambia los datos
import json,sys
p=sys.argv[1] if len(sys.argv)>1 else '/home/claude/mundo-peluche.html'; D=json.load(open(sys.argv[2] if len(sys.argv)>2 else 'out/gaviota.json'))
s=open(p,encoding='utf-8').read()
pz=lambda k:"{"+f"n:{D[k]['n']},f:{D[k]['f']},q:{D[k]['q']},b:'{D[k]['b']}'"+"}"
linea="const GV_PIEL={camina:"+pz('camina')+",vuela:"+pz('vuela')+",ala:"+pz('ala')+",hombro:"+json.dumps(D['hombro'])+"};\n"
if "const GV_PIEL={" in s:
  a=s.index("const GV_PIEL={"); b=s.index("\n",a)+1; s=s[:a]+linea+s[b:]; print('GV_PIEL cambiado')
else:
  ancla="const GULLS={walk:[], fly:[], I:null, t:0};\n"; assert s.count(ancla)==1
  s=s.replace(ancla,"// v313: la gaviota nueva, hecha con su hoja de referencia y su mapa de partes: 3 pieles ligeras de una sola pieza (la que camina con las alas dobladas\n// pegadas y sus patitas, la que vuela con las patitas recogidas, y el ala abierta que aletea), cada punto con su color y ojitos saltones incluidos\n"+linea+ancla)
  a=s.index("  const body=vegMerge([[S.clone(),'#f7f8fa',M(0,0,0,.2,.18,.55)]"); b=s.index("texIAMapHook([bm,GULLS.I.wr.material],texIAOwnMap('is_plumas'));",a); b=s.index("\n",b)+1
  nuevo=("  const GC=['#f7f8fa','#a9b2bc','#2b2f36','#f2c23a','#f2a03d','#ffffff','#111111'].map(h=>new THREE.Color(h));   // blanco, gris, negro, pico, patitas, ojito, negrito del ojito\n"
         "  const gv=(D,flip)=>{ const s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);\n"
         "    const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), Nn=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10,D.f*3));\n"
         "    const g=new THREE.BufferGeometry(), pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);\n"
         "    for(let i=0;i<n;i++){ for(let k=0;k<3;k++){ const f=flip&&k===0?-1:1; pos[i*3+k]=P[i*3+k]*q*f; nor[i*3+k]=Nn[i*3+k]/127*f; } const c=GC[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }\n"
         "    if(flip) for(let i=0;i<I.length;i+=3){ const t=I[i+1]; I[i+1]=I[i+2]; I[i+2]=t; }   // el ala izquierda es la derecha en espejo\n"
         "    g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1)); return g; };\n"
         "  const body=gv(GV_PIEL.vuela), bodyW=gv(GV_PIEL.camina), wing=gv(GV_PIEL.ala), wingL=gv(GV_PIEL.ala,true), N=NW+NF;\n"
         "  const mk=(g,m)=>{ const im=new THREE.InstancedMesh(g,m,N); im.count=0; im.frustumCulled=false; im.castShadow=false; im.userData.noBatch=true; im.userData.noCol=true; scene.add(im); return im; };\n"
         "  const bm=felt('#ffffff','rgba(0,0,0,.12)'); bm.vertexColors=true; bm.defines={FELT_TRI:''};   // la misma tela de fieltro de los animalitos (cada punto trae su color)\n"
         "  GULLS.I={b:mk(body,bm), bw:mk(bodyW,bm), wr:mk(wing,bm), wl:mk(wingL,bm)};\n")
  s=s[:a]+nuevo+s[b:]
  old="""  const put=(yaw,pitch,roll,s,fold,flap)=>{ _gE.set(pitch,yaw,roll); _gQ.setFromEuler(_gE); _gbM.compose(_gP,_gQ,_gS.setScalar(s)); if(fold) I.bw.setMatrixAt(nw++,_gbM); else I.b.setMatrixAt(nb++,_gbM);
    if(fold){ _gL.compose(_gS.set(.17,.06,-.05),_gQ.setFromEuler(_gE.set(0,1.35,-.15)),_gP.set(.4,1,1)); } else _gL.makeRotationZ(flap).premultiply(_gwM.makeTranslation(.15,.03,0));
    I.wr.setMatrixAt(n,_gwM.copy(_gbM).multiply(_gL));
    if(fold){ _gL.compose(_gS.set(-.17,.06,-.05),_gQ.setFromEuler(_gE.set(0,-1.35,.15)),_gP.set(-.4,1,1)); } else _gL.makeRotationZ(-flap).premultiply(_gwM.makeTranslation(-.15,.03,0)).multiply(_gwM.makeScale(-1,1,1));
    I.wl.setMatrixAt(n,_gwM.copy(_gbM).multiply(_gL)); n++; };"""
  new="""  const H=GV_PIEL.hombro, put=(yaw,pitch,roll,s,fold,flap)=>{ _gE.set(pitch,yaw,roll); _gQ.setFromEuler(_gE); _gbM.compose(_gP,_gQ,_gS.setScalar(s)); if(fold){ I.bw.setMatrixAt(nw++,_gbM); return; } I.b.setMatrixAt(nb++,_gbM);   // v313: la que camina ya trae sus alas dobladas
    _gL.makeRotationZ(flap).premultiply(_gwM.makeTranslation(H[0],H[1],H[2])); I.wr.setMatrixAt(n,_gwM.copy(_gbM).multiply(_gL));   // las alas abiertas giran desde el hombro
    _gL.makeRotationZ(-flap).premultiply(_gwM.makeTranslation(-H[0],H[1],H[2])); I.wl.setMatrixAt(n,_gwM.copy(_gbM).multiply(_gL)); n++; };"""
  assert s.count(old)==1; s=s.replace(old,new)
  old="    _gP.set(x,terrainH(x,z)+.41*g.s,z); put("
  assert s.count(old)==1; s=s.replace(old,"    _gP.set(x,terrainH(x,z),z); put(")
  old="put(Math.atan2(tx*dir,tz*dir),-.22+peck*.7,Math.sin(t*7+g.ph)*.04,g.s,true,0); }   // (paradita: la cabeza un poco arriba)"
  assert s.count(old)==1; s=s.replace(old,"put(Math.atan2(tx*dir,tz*dir),peck*.45,Math.sin(t*7+g.ph)*.04,g.s,true,0); }   // (v313: ya está paradita, gira desde las patitas y se agacha a picotear)")
  old="    try{ desFlyInit(); }catch(e){}   // v278: los brillitos del desierto se arman antes, así su dibujo también se prepara aquí\n"
  assert s.count(old)==1; s=s.replace(old,old+"    try{ if(!GULLS.I) gullInit(); }catch(e){}   // v313: las gaviotas nuevas (con su tela de fieltro) también se arman aquí: si no, se preparaban al llegar al mar\n")
  print('gaviota nueva metida')
open(p,'w',encoding='utf-8').write(s)
