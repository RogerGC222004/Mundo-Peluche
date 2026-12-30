# (El margen es de ~20 %: los animales y la gente se mueven al azar y la cuenta cambia de una vez a otra.)
# Límite de dibujos y triángulos por zona (v323). Mide cada lugar en 4 direcciones, siempre a la misma hora del juego, y avisa si algo pesa de más.
#   python3 limites_zonas.py          compara con limites_zonas.json (sale MAL si pasa el límite)
#   python3 limites_zonas.py --guarda vuelve a medir y guarda los límites nuevos (solo si Roger ya aceptó el peso)
# (lodTick: los árboles lejanos cambian a su figura sencilla cada 0.33 s; se pide el cambio antes de medir para no agarrarlo a medias)
import asyncio, json, os, sys
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
AR='limites_zonas.json'; G='--guarda' in sys.argv; CALS=['min','low']
L=['inicio','terraza','frente','pista','aero','parque','feria','muelle','mina','cohete','invierno','selva','dulce','desierto','meseta','bosque','valle','patitos','mundo','futbol','beisbol']
MI=r"""window.LUGAR=(id)=>{ const T=TELEPORTS.find(t=>t.id===id); return id==='terraza'?[10.5,CAKE.H+.1,0]:id==='frente'?[36,.3,0]:T?[T.x,T.y!==undefined?T.y:groundAt(T.x,T.z,T.top||60)+.1,T.z]:null; };
window.PESA=(id)=>{ const q=LUGAR(id); if(!q) return null; let c=0,t=0; player.pos.set(...q); player.vy=0; paso(20,1/20); let n=0; while(POCO.q.length && n++<400) pocoTick(200);
  for(let k=0;k<4;k++){ player.pos.set(...q); player.vy=0; yaw=k*Math.PI/2; player.facing=yaw+Math.PI; pitch=-.15; paso(8,1/20); for(let j=0;j<6;j++){ paso(1); icullTick(); CNC.n=0; cncTick(); } try{ lodT=0; _lodP.x=1e9; lodTick(); jpTick(); lejosVe(); }catch(e){} scene.updateMatrixWorld(); renderer.shadowMap.needsUpdate=true; renderer.info.autoReset=false; renderer.info.reset(); renderer.render(scene,camera); c=Math.max(c,renderer.info.render.calls); t=Math.max(t,renderer.info.render.triangles); renderer.info.autoReset=true; }
  return [c,t]; }; GXT.foto=1; for(let i=0;i<5;i++) updateSky(.05); 1"""
async def m():
  lim=json.load(open(AR)) if os.path.exists(AR) and not G else {}; new={}; mal=0
  async with async_playwright() as p:
    for q in CALS:
      b,pg,ev,er=await abre(p,q); await ev(MI); new[q]={}
      for z in L:
        r=await ev("PESA('%s')"%z)
        if not r: print('?',z,'no existe'); mal+=1; continue
        new[q][z]=r; M=lim.get(q,{}).get(z); bad=bool(M) and (r[0]>M[0] or r[1]>M[1]); mal+=bad
        print('MAL ' if bad else 'BIEN' if M else '    ',q,z,r[0],'dibujos',round(r[1]/1000),'mil triángulos',('· límite %d y %d mil'%(M[0],M[1]/1000)) if M else '· sin límite',flush=True)
      if er: print('errores',er[:3]); mal+=1
      await b.close()
  if G: json.dump({q:{z:[int(c*1.18)+8,int(t*1.2/1000+15)*1000] for z,(c,t) in D.items()} for q,D in new.items()},open(AR,'w'),indent=1); print('límites guardados')
  print('zonas pasadas del límite:',mal); raise SystemExit(1 if mal else 0)
asyncio.run(m())
