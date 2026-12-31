# v323 (idea de Roger, 30 dic): REVISOR DE JINETES. Monta a los 4 avatares en todas las formas de criatura (quieto, a media velocidad, rápido y en curva) y mide con sus figuras de verdad (jinetes_rev.js):
# que las manos toquen y no queden dentro de tu propio cuerpo, que no vayas flotando ni hundido, que la cara no se meta en ella y que, en las que traen hélice, cuelgues de abajo sin tocar las hojas.
# Con TODAS=1 revisa 6 especies por forma (unos 25 minutos); si no, una de tamaño mediano.
import json, os
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
IS=range(6) if os.environ.get('TODAS') else [2]
def fallas(r):
  o={}
  def ve(n,v,lim):
    if v>=lim: o[n]=max(round(v,2),o.get(n,0))
  for ph,f in r['F'].items():
    ve('mano lejos',max(f['mx']),.1); ve('hundido',f['cu'],.25); ve('cara adentro',f['ca'],.2); ve('flotando',f['as'],.2)
    h=r['H'][ph]; ve('mano dentro de ti',max(h[0],h[2]),.5)
    if r['cu'] and f.get('ho',9)<.04: o['toca las hojas']=f['ho']
  return o
# jugando de verdad: te subes a una semillita en un planeta y en la isla, vuelas, te ve un amigo y te bajas
JUEGA=r"""((donde)=>{ const o={}, A=AMG.A, O=()=>donde==='isla'?player.pos:SP.pos, U=()=>donde==='isla'?new THREE.Vector3(0,1,0):SP.up, v=new THREE.Vector3(), box=new THREE.Box3(); for(let i=0;i<300&&!MTA.V.size;i++) paso(1); o.antes=!!MTA.V.size; amgSubir(); paso(20); for(let i=0;i<60&&!A.mta;i++) paso(1); paso(30);
  const alto=p=>+v.copy(p).sub(O()).dot(U()).toFixed(2); o.mnt=AMG.mnt; o.pies=alto(plush.position); o.ella=alto(A.o.position); o.alto=+AMG.alto.toFixed(2);
  const suelo=()=>donde==='isla'?player.pos.y-player.groundY:SP.hv; o.vuela0=+suelo().toFixed(1); keys.Space=true; paso(90); keys.Space=false; keys.KeyW=true; paso(60); keys.KeyW=false; o.vuela=+suelo().toFixed(1); o.pies2=alto(plush.position); if(window.zzFoto) o.foto=zzFoto();
  amgBajar(); paso(3); o.baja=[AMG.mnt,plush.userData.arms.every(a=>a.userData.joint.scale.y===1)]; paso(60); return JSON.stringify(o); })('%s')"""
async def m():
  async with async_playwright() as p:
    T=[]; er=[]
    for av in 'fcak':
      b,pg,ev,er1=await abre(p,'low'); await ev(open('jinetes_rev.js').read()); F=json.loads(await ev("zzMuestra(6)")); await ev("zzAv('%s')"%av); L=[]
      for f in F:
        for i in IS:
          r=json.loads(await ev("JSON.stringify((()=>{ const sp=zzS['%s'][%d], r=zzMide(sp,'%s'); r.H=zzManos(sp,'%s').F; return r; })())"%(f,i,av,av))); L.append((f,i,r,fallas(r)))
      T+=L; er+=er1; await b.close(); mal=[(f,i,o) for f,i,r,o in L if o]
      ok(len(L)>=33 and len(mal)<=len(L)*.1,'%s: bien sentado y agarrado en casi todas (%d de %d)'%({'f':'Frijolito','c':'Chibi','a':'Amigurumi','k':'Cubito'}[av],len(L)-len(mal),len(L)),mal)
      ok(not [1 for f,i,r,o in L if o.get('mano lejos',0)>.3 or o.get('hundido',0)>.4],'%s: ninguna mano a más de 30 cm ni nadie hundido hasta el cuello'%av)
      cu=[(f,i,r['cu'],o) for f,i,r,o in L if f in ('semilla','globoH')]; ok(all(c for f,i,c,o in cu) and not [1 for q in cu if q[3]],'%s: en la semillita y el globito con hélice cuelga de abajo, con las dos manos y sin tocar las hojas'%av,cu)
    b,pg,ev,er1=await abre(p,'low'); await ev(open('jinetes_rev.js').read()); await ev("zzMuestra(6)")
    async def espera():
      for _ in range(20):
        if await ev("(()=>{ paso(2); poco(1200); return !!(AMG.A&&AMG.A.listo&&AMG.A.o.visible); })()"): return True
        await pg.wait_for_timeout(150)
      return False
    await ev("ESP3.s=zzS.semilla[2]; X.S=pon(tipos('galleta',8)[0],D0); 1"); await ev(llama('s')); ok(await espera(),'viene la semillita')
    for donde in ('planeta','isla'):
      if donde=='isla': await ev("(()=>{ exitSpace(true); player.pos.set(20,groundAt(20,60,50),60); yaw=2.4; paso(12); return 1; })()"); await espera()
      o=json.loads(await ev(JUEGA%donde)); ok(o['mnt'] and -.1<o['pies']<.6 and -.1<o['pies2']<.9 and o['ella']>.8,'%s: tus pies quedan arriba del suelo y ella arriba de ti'%donde,o); ok(o['vuela']>o['vuela0']+3 and o['baja']==[False,True],'%s: vuelas y te bajas bien'%donde,(o['vuela'],o['baja'])); ok(o['antes'],'%s: tu lugar ya estaba medido antes de subirte'%donde)
    er+=er1; await b.close()
    ok(not any(r['cu'] for f,i,r,o in T if f not in ('semilla','globoH')),'en las demás vas arriba o a la espalda')
    ok(not er,'sin errores',er[:4])
  print('RESULTADO',sum(RES),'de',len(RES)); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
