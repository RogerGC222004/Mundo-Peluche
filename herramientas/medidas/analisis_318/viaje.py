# tirones: recorre el juego como un jugador y apunta los cuadros lentos y qué función los frenó
exec(open('/home/claude/trabajo/an/base.py').read())
exec(open('/home/claude/trabajo/an/esc.py').read())
import re
Q=sys.argv[1]; src=open(JUEGO).read(); i=src.index('function update(dt,t){'); j=src.index('function frame(){',i); u=src[i:j]; k=src.index('\nshow(\'menu\')',j); u+=src[j:k]
FN=sorted({f for f in re.findall(r'(?<![\w.$])([a-zA-Z_]\w+)\(',u) if re.search(r'\nfunction\*? '+f+r'\(',src)}-{'update','frame','ui','groundAt','terrainH','shopOpen','smooth','requestAnimationFrame','isTouch','iconOf','flashNote','fpsCapNow','miraYa','libEmpieza','libTermina'})
WR="window.__tt={}; window.__ex=[];"+''.join("try{ const o=%s; if(typeof o==='function'&&!/^function\\*/.test(String(o))) %s=function(){ const a=performance.now(); try{ return o.apply(this,arguments); }finally{ __tt['%s']=(__tt['%s']||0)+performance.now()-a; } }; }catch(e){ __ex.push('%s'); }\n"%(f,f,f,f,f) for f in FN)
WALK=r"""window.__va2=(n,fn,seg)=>{ const R=renderer, L=[]; let prog=R.info.programs.length, tx=R.info.memory.textures, ge=R.info.memory.geometries; for(let i=0;i<seg;i++){ if(fn) fn(i); for(const k in __tt) delete __tt[k]; let d=0; const r0=R.render; R.render=function(){ const a=performance.now(); r0.apply(this,arguments); d+=performance.now()-a; }; capLast=0; const t=performance.now(); frame(); const T=performance.now()-t; R.render=r0; const p2=R.info.programs.length, t2=R.info.memory.textures, g2=R.info.memory.geometries; L.push(T); if(T>__lim) __lentoT.push([t,T,i]); if(T>__lim){ const top=Object.entries(__tt).sort((a,b)=>b[1]-a[1]).slice(0,4).filter(x=>x[1]>1).map(x=>x[0]+' '+x[1].toFixed(0)).join(', '); __lento.push([n,i,Math.round(T),'dibujo '+Math.round(d)+(p2-prog?' (+'+(p2-prog)+' programas)':'')+(t2-tx?' (+'+(t2-tx)+' imágenes)':'')+(g2-ge?' (+'+(g2-ge)+' figuras)':''),top]); } prog=p2; tx=t2; ge=g2; } L.sort((a,b)=>a-b); return [n,seg,+L[seg>>1].toFixed(1),+L[Math.floor(seg*.99)].toFixed(1),+L[seg-1].toFixed(1)]; }; window.__lento=[]; window.__lentoT=[]; window.__lim=%s; 1"""
MUDO="window.__mudo=window.__mudo||(()=>{ const g=renderer.getContext(), N=['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','clear'], P=WebGL2RenderingContext.prototype, o=N.map(n=>P[n]); return v=>N.forEach((n,i)=>{ if(v) g[n]=function(){}; else delete g[n]; }); })(); __mudo(1); 1"
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,Q); print('envueltas',len(FN)); await ev(WR+'1'); print('no se pudo',await ev("JSON.stringify(__ex)")); await ev(MUDO); await ev(WALK.replace('%s',sys.argv[2] if len(sys.argv)>2 else '14'))
    C=await pg.context.new_cdp_session(pg); await C.send('Profiler.enable'); await C.send('Profiler.setSamplingInterval',{'interval':500}); await ev("window.__MARCA=()=>{ const a=performance.now(); while(performance.now()-a<4); return a; }; 1")
    SOLO=re.compile(sys.argv[3]) if len(sys.argv)>3 else None
    async def v(n,pre,fn,seg):
      if SOLO and not SOLO.search(n):
        try: await ev("(()=>{ %s; __F(3); })(); 1"%pre)
        except Exception as e: print('ERR',n,str(e)[:100])
        return
      await C.send('Profiler.start'); m0=await ev("__MARCA()")
      try: r=await ev("(()=>{ %s; return JSON.stringify(__va2('%s',%s,%d)); })()"%(pre,n,fn or 'null',seg)); print('%-26s cuadros %d  medio %s  99%% %s  peor %s ms'%tuple(json.loads(r)),flush=True); 
      except Exception as e: print(n,'ERR',str(e)[:200])
      for x in json.loads(await ev("JSON.stringify(__lento.splice(0))"))[:14]: print('      cuadro',x[1],x[2],'ms ·',x[3],'·',x[4])
      P=(await C.send('Profiler.stop'))['profile']; N={x['id']:x for x in P['nodes']}; par={}; [par.__setitem__(c,x['id']) for x in P['nodes'] for c in x.get('children',[])]; t=P['startTime']; ts=[]
      for d in P['timeDeltas']: t+=d; ts.append(t/1000)
      k0=next((ts[i] for i,q in enumerate(P['samples']) if N[q]['callFrame']['functionName'].endswith('__MARCA') or N[q]['callFrame']['functionName']=='now' and N[par[q]]['callFrame']['functionName'].endswith('__MARCA')),None)
      if k0 is not None and 'OFF' not in globals(): globals()['OFF']=k0-m0
      if 'OFF' in globals(): k0=OFF+m0
      LT=json.loads(await ev("JSON.stringify(__lentoT.splice(0))"))
      if k0 is not None:
        for a,T,i in sorted(LT,key=lambda x:-x[1])[:4]:
          lo=a-m0+k0; I=collections.Counter()
          for q,tt,dd in zip(P['samples'],ts,P['timeDeltas']):
            if lo<=tt<=lo+T:
              w=set(); x=q
              while x is not None: f=N[x]['callFrame']; w.add(f['functionName'] or 'anon:%d'%(f['lineNumber']+1)); x=par.get(x)
              for g in w: I[g]+=dd/1000
          print('      >>> cuadro',i,round(T),'ms:',' · '.join('%s %.0f'%(g,z) for g,z in I.most_common(40) if z>=max(3,T*.12) and g not in('window.__va2','frame','(anonymous)','evaluate','(root)','anon:1','window.__T.ev','ev'))[:420])
      await pg.wait_for_timeout(120)
    await v('inicio quieto','','',200); await v('inicio girando','','()=>{ yaw+=.05; }',160)
    # correr por la isla en línea (6 m por cuadro ~ volando rápido; y a paso de corredor)
    for a,(x0,z0) in (('este',(60,0)),('norte',(0,-60)),('oeste',(-60,0)),('sur',(0,60))):
      await v('correr al '+a,"__lugar(%d,%d)"%(x0,z0),"i=>{ yaw=%s; stick.y=-1; }"%{'este':'-Math.PI/2','norte':'0','oeste':'Math.PI/2','sur':'Math.PI'}[a],360)
    await v('volar rápido al bosque',"stick.y=0; __lugar(0,0)","i=>{ const k=i/300; player.pos.set(-1600*k,0,-1520*k); player.pos.y=terrainH(player.pos.x,player.pos.z)+25; player.vy=0; yaw=.8; }",300)
    await v('volar rápido al desierto',"","i=>{ const k=i/300, t=TELEPORTS.find(q=>q.id==='desierto'); player.pos.set(-1600+(t.x+1600)*k,0,-1520+(t.z+1520)*k); player.pos.y=terrainH(player.pos.x,player.pos.z)+25; player.vy=0; yaw+=.004; }",300)
    for t in T: await v('viajar a '+t,VA%t,'i=>{ yaw+=.05; }',40)
    await v('entrar a Mundo Peluche',"__lugar(cdjX(0,195),cdjZ(0,195),0)","i=>{ player.pos.set(cdjX(0,195-i*.33),CDJ.y,cdjZ(0,195-i*.33)); yaw=CDJ.ry; }",300)
    for n,u0,v0,u1,v1 in [('Trampolines',-60,106,-110,106),('Pelotas',60,106,110,106),('Arcade',-60,18,-110,18),('Laberinto',60,18,110,18),('Boliche',-60,-48,-110,-48),('Descanso',60,-48,110,-48),('Hielo',-35,-60,-35,-110),('Baile',35,-60,35,-110)]:
      await v('entrar a '+n,"","i=>{ const k=Math.min(1,i/90); player.pos.set(cdjX(%d+(%d)*k,%d+(%d)*k),CDJ.y+.1,cdjZ(%d+(%d)*k,%d+(%d)*k)); player.vy=0; }"%(u0,u1-u0,v0,v1-v0,u0,u1-u0,v0,v1-v0),130)
    await v('abrir mapa',"__lugar(START.x,START.z); __F(20); openMapBtn()",'',40); await v('cerrar mapa',"closeMap()",'',20); await v('abrir tienda',"openShop()",'',30); await v('cerrar tienda',"ui('shopBack').click(); state='play'; show('play')",'',30)
    await v('sumergirse',"const [x,z]=pW(5,140); player.pos.set(x,SEA_Y-8,z); player.swim=true",'',60); await v('mina',"const t=TELEPORTS.find(q=>q.id==='mina'); player.swim=false; __lugar(t.x,t.z); __F(5); caveEnter()",'',60)
    await v('subir al espacio',"try{ caveExit(); }catch(e){} __lugar(START.x,START.z); __F(120); enterSpace('fly')",'',120)
    for t in ['bosque','desierto','pantano','flores','oceano','cristal']: await v('planeta '+t,"(P=>{ if(SP.on) exitSpace(true); enterSpace('walk',{P,d:new THREE.Vector3(.3,.5,.8).normalize()}); })(__tipo('%s'))"%t,"i=>{ if(i>80) stick.y=-1; }",260)
    await v('estación',"stick.y=0; exitSpace(true); stnGo()",'',60); await v('regresar a la isla',"__lugar(START.x,START.z)",'',60); await v('Modo libre',"freeEnter()",'',80)
    await b.close()
asyncio.run(m())
