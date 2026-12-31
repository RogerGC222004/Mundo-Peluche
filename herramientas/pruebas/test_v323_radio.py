# v323 (ideas de Roger, 30 dic): la RADIO de la cabina tiene 3 canciones propias, suena pareja aunque el reloj del sonido del teléfono avance a brinquitos,
# es de todos los que van en el cohete, y la luz «Al ritmo» sigue a la música con cambios suaves.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_v323_grupo.py','H=r"""','async def m():'),globals())
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low')
    async def j(q): return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
    a=await j("return [0,1,2].map(k=>{ const S=rdCancion(k); return [S.ev.length, S.mel.length, S.tam.length, +S.ev[0][0].toFixed(2), +S.ev[S.ev.length-1][0].toFixed(2), S.ev.every(a=>a.every(v=>typeof v!=='number'||Number.isFinite(v))), RD.n[k]]; });")
    ok(all(x[0]>600 and x[1]>60 and x[2]>30 and x[3]<.1 and 57<x[4]<60 and x[5] for x in a) and len({x[6] for x in a})==3,'tres canciones distintas de un minuto, completas',a)
    # ritmo: reloj del sonido a brinquitos de 40 ms (como en un teléfono) y cuadros disparejos
    a=await j("""const o={}, R0=audio.raw, S0=rdSuena, H0=BA.hora, log=[]; audio.raw=()=>({mus:{},ctx:null}); rdSuena=(O,a,w)=>log.push([a[0],w]); let h=1000*180+2, real=50; BA.hora=()=>h;
      const x={currentTime:real}; RD.on={x,g:{gain:{setTargetAtTime(){}}},r:null,k:-1,a:0,i:0}; let z=1; for(let i=0;i<850;i++){ z=(z*16807)%2147483647; const dt=.016+(z%100)/100*.09; h+=dt; real+=dt; x.currentTime=Math.floor(real/.04)*.04; rdMusica(true); }
      const dif=log.map(([t,w])=>w-t), med=[...dif].sort((a,b)=>a-b)[dif.length>>1]; o.n=log.length; o.max=+Math.max(...dif.map(d=>Math.abs(d-med))).toFixed(4); const ev=rdCancion(0).ev.filter(a=>a[0]>=2-.05 && a[0]<h%180-.1); o.todas=ev.filter(a=>!log.some(l=>l[0]===a[0])).length;
      h+=20; real+=20; x.currentTime=real; log.length=0; rdMusica(true); o.salto=log.length<80; h=1000*180+61; log.length=0; rdMusica(true); o.sig=[RD.on.k,log.length>0]; rdSuena=S0; audio.raw=R0; BA.hora=H0; RD.on=null; audio.bgQuiet=false; return o;""")
    ok(a['n']>300 and a['max']<.012 and a['todas']==0,'el ritmo sale parejo y no se pierde ninguna nota',a)
    ok(a['salto'] and a['sig']==[1,True],'tras una pausa no se amontonan las notas, y al minuto sigue la otra canción',a)
    # la luz al ritmo
    a=await j("""const o={}; CBN.radio=true; cabLuz(4); let h=1000*180+10; const H0=BA.hora; BA.hora=()=>h; const col=new Set(); let salto=0, mi=9, ma=0, prev=null;
      for(let i=0;i<1800;i++){ h+=1/30; rdLuz(1/30); const c=cabHemi.color, k=[c.r,c.g,c.b]; if(prev) salto=Math.max(salto,Math.abs(cabHemi.intensity-prev[3])); prev=[...k,cabHemi.intensity]; col.add(k.map(v=>v.toFixed(1)).join()); mi=Math.min(mi,cabHemi.intensity); ma=Math.max(ma,cabHemi.intensity); }
      o.col=col.size; o.int=[+mi.toFixed(2),+ma.toFixed(2)]; o.salto=+salto.toFixed(3); CBN.radio=false; let d=0, p0=cabHemi.color.clone(); for(let i=0;i<60;i++){ const q=cabHemi.color.clone(); h+=1/30; rdLuz(1/30); if(i>30) d=Math.max(d,Math.abs(q.r-cabHemi.color.r)+Math.abs(q.g-cabHemi.color.g)+Math.abs(q.b-cabHemi.color.b)); } o.quieta=+d.toFixed(4); cabLuz(0); o.vuelve=[cabHemi.color.getHexString(),cabHemi.intensity]; o.n=CABN_LUZ.map(q=>q[5]); BA.hora=H0; return o;""")
    ok(a['col']>12 and a['int'][0]>=.9 and a['int'][1]<=1.12 and a['salto']<.08,'la luz cambia de color con la música y solo da un pulso suave',a)
    ok(a['quieta']<.03 and a['vuelve']==['fff8ee',1] and a['n'][-1]=='Al ritmo','sin radio se mueve despacito, y al cambiar de luz vuelve la de siempre',a)
    ok(not er,'sin errores',er[:4]); await b.close()
    # dos jugadores conectados en el mismo cohete
    B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); N=['Ana','Beto']; J=[]
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); print('abierto',n,flush=True)
    async def red():
      P=[json.loads(await x[2]("MANDA9()")) for x in J]
      for i,x in enumerate(J): await x[2]("OYE9(%s)"%json.dumps([{'peer':N[1-i],'presence':P[1-i]}]))
    async def da(n,k=4):
      for _ in range(max(1,n//k)):
        for x in J: await x[2]("paso(%d); 1"%k)
        await red()
    ev=lambda i,x: J[i][2](x)
    # (en la prueba nadie ha tocado la pantalla y el juego aún no tiene sonido: se le presta uno)
    for i in range(2): await ev(i,"(()=>{ const x=new AudioContext(), g=x.createGain(); audio.raw=()=>({ctx:x,mus:g,tone(){},noise(){}}); })(); 1")
    R=lambda i: ev(i,"JSON.stringify([CBN.radio,CBN.luz,!!RD.on,BOTS().join('|')])")
    async def r(i): return json.loads(await R(i))
    await da(8); await ev(0,"PADA9(0); paso(3); TOCAB('Subir')"); await da(260)
    await ev(0,"cabRadio(); cabLuz(4); TRI.luzT=triAhora()+1; 1"); await da(8)
    ok((await r(0))[:3]==[True,4,True],'quien sube primero prende la radio',await r(0))
    await ev(1,"PADA9(0); paso(3); TOCAB('Subir')"); await da(260); a=await r(1)
    ok(a[:3]==[True,4,True],'quien entra después ya la oye, con la misma luz',a)
    await ev(1,"CBN.sit>=0 && cabLevanta(); CBN.p.set(-1.5,0,2.05); paso(3); TOCAB('Apagar radio'); 1"); await da(8); a=await r(0); c=await r(1)
    ok(a[0] is False and a[2] is False and c[0] is False,'cualquiera la apaga y se apaga para los dos',[a,c])
    await ev(0,"cabRadio(); 1"); await da(8); a=await r(1); ok(a[0] and a[2],'y la prende para los dos',a)
    await ev(1,"cabSale(); player.rk=null; 1"); c=await ev(1,"JSON.stringify([CBN.radio,!!RD.on,TRI.radT])"); ok(json.loads(c)==[False,False,0],'al bajarte dejas de oírla',c)
    a=await r(0); ok(a[0],'el que sigue adentro la sigue oyendo',a)
    for x in J: ok(not x[3],'sin errores con dos jugadores',x[3][:3])
    await B.close()
asyncio.run(m())
