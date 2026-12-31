# v323 (videos de Roger, 30 dic): volar sin tirones, volar encima de un lago no es estar adentro, hundirse entero mancha todo y la orilla de la mancha ya no parpadea.
import json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
LAGO=r"""(()=>{ let P0=null, d=null; for(let i=-6;i<7&&!d;i++) for(let j=-6;j<7&&!d;j++) for(let k=-6;k<7&&!d;k++){ const P=planetAt(i,j,k); if(!P||P.home||!(P.sty&&/malteada/i.test(P.sty.liqN||''))) continue; const R=rngOf(5); for(let q=0;q<1500;q++){ const u=rdirOf(R); if(liquidR(P,u)-surfBase(P,u)>3.6){ d=u; P0=P; break; } } }
  const S=pon(P0,d); SP.pos.copy(S.c).addScaledVector(d,liquidR(S,d)); SP.hv=0; paso(40); return JSON.stringify({liq:P0.sty.liqN, mud:SP.mud, swim:SP.swim, wd:+SP.wd.toFixed(2)}); })()"""
ALTO="(window.__av9=0, (()=>{ const F=flashNote; flashNote=(t,...a)=>{ if(/lago|bucea/i.test(t)) window.__av9++; return F(t,...a); }; return 1; })())"
# el joystick de golpe de un lado al otro (como en el video), y una vuelta de 90° contada en segundos
VUELA=r"""(()=>{ keys.Space=true; paso(110); keys.Space=false; paso(60); const r=new THREE.Vector3(), o={}, rol=q=>{ r.set(1,0,0).applyQuaternion(q.quaternion); return Math.asin(Math.max(-1,Math.min(1,r.dot(SP.up))))*57.3; };
  stick.y=-.9; paso(120); __av9=0; let ad=0, mx=0, sa=0, a=rol(plush), da=0, ac=0; for(let i=0;i<360;i++){ SURF.swimNote=-1e9; stick.x=Math.floor(i/14)%2?.95:-.95; stick.y=-.3; paso(1,1/58); const b=rol(plush), e=b-a; sa=Math.max(sa,Math.abs(e)); if(i) ac=Math.max(ac,Math.abs(e-da)); da=e; a=b; mx=Math.max(mx,Math.abs(b)); if(SP.swim||SP.mud||SP.wd>0) ad++; }
  stick.x=0; stick.y=-.9; paso(150); const f0=SP.face.clone(); let n=0; stick.x=.95; stick.y=0; while(n<240 && SP.face.angleTo(f0)<1.35){ paso(1,1/60); n++; } let me=0; for(let i=0;i<60;i++){ paso(1,1/60); me=Math.max(me,Math.abs(rol(plush))); } stick.x=stick.y=0;
  o.salto=+sa.toFixed(1); o.jalon=+ac.toFixed(1); o.maximo=+mx.toFixed(0); o.vuelta=+(n/60).toFixed(2); o.adentro=ad; o.avisos=__av9; o.alto=+SP.hv.toFixed(1); o.mnt=AMG.mnt; return JSON.stringify(o); })()"""
BAJA=r"""(()=>{ const o={}; keys.KeyQ=true; paso(400); keys.KeyQ=false; o.rozando=[SP.swim,SP.mud,+SP.hv.toFixed(2)]; __av9=0; SURF.swimNote=-1e9; amgBajar(1); paso(90); o.pie=[SP.swim,SP.mud,+SP.hv.toFixed(2)]; o.avisos=__av9;
  keys.Space=true; paso(3); keys.Space=false; let arriba=0; for(let i=0;i<20;i++){ paso(1); if(SP.hv>SP.mk+.1 && !SP.mud) arriba++; } o.salta=arriba; paso(80); o.otra=[SP.mud,+SP.hv.toFixed(2)]; return JSON.stringify(o); })()"""
MANCHA=r"""(()=>{ const o={}, H=stHgt(plush); stClear(myStn); paso(60); o.pie=+(myStn.L[5]/H).toFixed(2); keys.KeyQ=true; for(let i=0;i<260 && !(SP.sw && SP.wy<LV.top-H-.3);i++) paso(1); paso(20); keys.KeyQ=false; o.hondo=+(LV.top-SP.wy).toFixed(1); o.sw=!!SP.sw;
  let y=0; const v=new THREE.Vector3(); plush.updateMatrixWorld(true); const inv=plush.matrixWorld.clone().invert(); for(const a of plush.userData.arms) y=Math.max(y,stTip(a,v).applyMatrix4(inv).y); o.todo=[+myStn.L[5].toFixed(2),+Math.max(H,y).toFixed(2)]; o.pk=stPack(myStn); return JSON.stringify(o); })()"""
# la misma foto del peluche solo, moviéndolo unos 10 cm por cuadro (como caminando) junto con la cámara: debe salir igual
FOTO=r"""(()=>{ const S=myStn, H=stHgt(plush); paso(2); stClear(S); stTouch(S,5,H*.6,0,0,0xff40c0); S.scanT=0; GXT.foto=1; const pa=plush.parent, q0=plush.position.clone(), sc=new THREE.Scene(); sc.add(new THREE.AmbientLight(0xffffff,.55)); sc.add(plush); const cam=new THREE.PerspectiveCamera(40,1,.1,50); cam.up.copy(SP.up); cam.position.copy(q0).addScaledVector(SP.up,.9).addScaledVector(SP.face,4); const L=q0.clone().addScaledVector(SP.up,.9); cam.lookAt(L); const N=192, rt=new THREE.WebGLRenderTarget(N,N), c0=cam.position.clone(), A=[]; stApply(plush,S,0);
  const ft=new THREE.Vector3(.037,.071,.059); for(let i=0;i<8;i++){ plush.position.copy(q0).addScaledVector(ft,i); cam.position.copy(c0).addScaledVector(ft,i); plush.updateMatrixWorld(true); cam.updateMatrixWorld(true); renderer.setRenderTarget(rt); renderer.setClearColor(0x204060,1); renderer.clear(); renderer.render(sc,cam); const b=new Uint8Array(N*N*4); renderer.readRenderTargetPixels(rt,0,0,N,N,b); A.push(b); }
  renderer.setRenderTarget(null); plush.position.copy(q0); pa.add(plush); let mal=0, cu=0; const B=A[0]; for(let k=0;k<N*N;k++){ if(B[k*4]!==B[0]||B[k*4+1]!==B[1]) cu++; for(let i=1;i<8;i++) if(Math.abs(A[i][k*4]-A[i-1][k*4])+Math.abs(A[i][k*4+1]-A[i-1][k*4+1])+Math.abs(A[i][k*4+2]-A[i-1][k*4+2])>45) mal++; }
  let rosa=0, am=0; for(let k=0;k<N*N;k++) if(B[k*4]!==B[0]||B[k*4+1]!==B[1]){ if(B[k*4+2]>B[k*4+1]) rosa++; else am++; }
  return JSON.stringify({pixeles:cu, rosa, limpio:am, brincan:+(mal/7).toFixed(1), lejos:Math.round(q0.length())}); })()"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low'); J=lambda t: json.loads(t)
    l=J(await ev(LAGO)); ok(l['mud'] and l['swim'],'en el lago de malteada, a pie, estás adentro',l)
    await ev(ALTO); await ev("(()=>{ AMG.eq=''; AMG.L.push({id:'0',k:ESP3['0'].key,n:'Sake',s:amgTalla(ESP3['0'],ESP3['0'].size),t:1}); amgLlama('0'); paso(3); poco(1500); return 1; })()")
    for _ in range(20):
      if await ev("(()=>{ paso(2); poco(1200); return !!(AMG.A&&AMG.A.listo); })()"): break
    await ev("(()=>{ paso(12); amgSubir(); return 1; })()")
    for _ in range(30):
      if await ev("(()=>{ paso(3); poco(1200); return !!mtaDe(AMG.A,plush); })()"): break
    v=J(await ev(VUELA)); ok(v['mnt'] and v['alto']>5,'vas volando',v)
    ok(v['salto']<4,'al cambiar de lado de golpe, de un cuadro a otro te ladeas menos de 4°',v['salto'])
    ok(v['jalon']<1.5,'y sin jalones (el cambio de rapidez del ladeo es parejo)',v['jalon'])
    ok(10<v['maximo']<=36,'se ladea en las curvas, pero no más de 36°',v['maximo'])
    ok(v['vuelta']<1.15,'dar la vuelta sigue siendo rápido',v['vuelta'])
    ok(v['adentro']==0 and v['avisos']==0,'volando arriba del lago no estás adentro ni sale el aviso',(v['adentro'],v['avisos']))
    a=J(await ev(BAJA)); ok(a['pie'][0] and a['pie'][1] and a['avisos']>=1,'al bajarte y caer sí estás adentro y sale el aviso',a)
    ok(a['salta']>0 and a['otra'][0],'al brincar sales del líquido y vuelves a caer adentro',a)
    k=J(await ev(MANCHA)); ok(k['sw'] and k['todo'][0]>=k['todo'][1]+.1,'hundido entero te manchas entero: cabeza y manos',k)
    ok(0<k['pie']<.75,'caminando adentro solo te manchas hasta donde llega',k['pie'])
    f=J(await ev(FOTO)); ok(f['rosa']>300 and f['limpio']>300,'la mancha a media altura se dibuja',f)
    ok(f['brincan']<=f['pixeles']*.004,'la orilla de la mancha no parpadea en un planeta lejano',f['brincan'])
    ok(not er,'sin errores',er[:4]); await b.close()
  print('RESULTADO',sum(RES),'de',len(RES))
asyncio.run(m())
