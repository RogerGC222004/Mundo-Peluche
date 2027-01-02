# v323 (idea de Roger, 1 ene 2027): TUS CRIATURAS NO TE TAPAN. Una a cada lado, la tercera atrás, las que vuelan arriba de ti. Cuenta hacia dónde caminaste, no hacia dónde volteas; quietas se quedan donde están. El ajolote, más atrás y con su contorno.
import asyncio, re, os, json
T=open('test_v321_tres.py').read(); exec(T[:T.index('LIS=r"""')])
LU=r"""window.gu=()=>{ const f=camMode==='first'?(SP.on?SP.camFwd.clone():new THREE.Vector3(-Math.sin(yaw),0,-Math.cos(yaw))):(SP.on?SP.face.clone():new THREE.Vector3(Math.sin(player.facing),0,Math.cos(player.facing))); return f.addScaledVector(arr(),-f.dot(arr())).normalize(); };
window.rel=(c,g)=>{ const l=new THREE.Vector3().crossVectors(arr(),g), d=c.p.clone().sub(yo()); return [+d.dot(l).toFixed(2),+d.dot(g).toFixed(2),+d.dot(arr()).toFixed(2)]; };
// ¿te tapa? cualquier parte de su cuerpo que quede al frente, cerca y a la altura de tus ojos (45 grados para cada lado)
window.tapa=(c,g)=>{ if(c.lug&&c.lug.ai&&camMode!=='first') return false; /* (en 3ª persona la que vuela sí se ve, arriba de ti) */ const l=new THREE.Vector3().crossVectors(arr(),g), m=acoMide(c), sx=new THREE.Vector3().crossVectors(arr(),c.hd); for(const [x,z] of [[0,1],[0,-1],[1,0],[-1,0],[0,0],[.7,.7],[-.7,.7]]){ const q=c.p.clone().addScaledVector(c.hd,m.c+z*m.z).addScaledVector(sx,x*m.x).sub(yo()), f=q.dot(g), s=q.dot(l), h=q.dot(arr()); if(f>.5 && f<14 && Math.abs(s)<f && h-1.5<f*(c.lug&&c.lug.ai?.35:.6)) return true; } return false; };
window.alg=g=>AMG.V.some(c=>tapa(c,g||gu())); window.cua=(n,a=0)=>{ let k=0; for(let i=0;i<n;i++){ yaw+=a/n; paso(1); if(alg() && (SP.on?SP.vel:player.vel).length()>3) k++; /* (si topas con algo y te frenas de golpe, se adelantan tantito) */ } return k; };
window.vel=(n)=>{ let v=0, fr=0, mv=0; const g=gu(), P0=AMG.V.map(c=>c.p.clone()); for(let i=0;i<n;i++){ const a=AMG.V.map(c=>c.p.clone()); paso(1); AMG.V.forEach((c,k)=>{ const d=c.p.clone().sub(a[k]); d.addScaledVector(arr(),-d.dot(arr())); v=Math.max(v,d.length()*30); mv=Math.max(mv,c.p.distanceTo(P0[k])); }); if(alg(g)) fr++; } return [+v.toFixed(2),fr,+mv.toFixed(2)]; }; window.nj=()=>{ ACO.jt=999; }; 1"""
AND=r"""(()=>{ const o={}; nj(); setCam('first'); pitch=0; keys.KeyW=keys.ShiftLeft=true; paso(120); o.lu=AMG.V.map(c=>[c.nom,...rel(c,gu())]); o.recto=cua(60); o.curva=cua(90,2.5); paso(40); yaw+=Math.PI; paso(45); o.regresa=cua(60); setCam('third'); o.ter=cua(60); yaw+=Math.PI; paso(60); o.ter2=cua(40); sin(); paso(60); return JSON.stringify(o); })()"""
QUI=r"""(()=>{ const o={}; nj(); setCam('first'); keys.KeyW=true; paso(90); sin(); paso(75); nj(); const g=gu(), A=AMG.V.map(c=>c.p.clone()); for(let i=0;i<60;i++){ yaw+=.05; paso(1); } paso(40); o.volteas=+Math.max(...AMG.V.map((c,i)=>c.p.distanceTo(A[i]))).toFixed(2); yaw-=3; paso(3); nj(); o.rato=vel(900); nj(); // si una queda enfrente, se quita despacito
  const c=AMG.V.find(c=>!(c.lug&&c.lug.ai))||AMG.V[0], R=acoMide(c).r; c.p.copy(yo()).addScaledVector(g,R+1.6); c.y=undefined; paso(1); let v=0; for(let i=0;i<240;i++){ const a=c.p.clone(); paso(1); if(i>40) v=Math.max(v,a.distanceTo(c.p)*30); } o.quita=[tapa(c,gu()),+v.toFixed(1),c.nom]; return JSON.stringify(o); })()"""
JUE=r"""(()=>{ const o={}; setCam('first'); sin(); paso(60); const g=gu(); let fr=0, v=0, enc=9, cor=0; ACO.jt=.1; for(let i=0;i<260;i++){ const a=AMG.V.map(c=>c.p.clone()); paso(1); if(alg(g)) fr++; AMG.V.forEach((c,k)=>{ { const m=c.p.clone().sub(a[k]); m.addScaledVector(arr(),-m.dot(arr())); v=Math.max(v,m.length()*30); } const q=rel(c,g); if(q[2]<1.9) enc=Math.min(enc,Math.hypot(q[0],q[1])); }); cor=Math.max(cor,AMG.br.length); if(ACO.j<=0 && i>20) ACO.jt=999; } return JSON.stringify({fr,v:+v.toFixed(1),enc:+enc.toFixed(2),cor}); })()"""
AJ=r"""(()=>{ const o={}, c=AMG.V[0]; nj(); setCam('first'); pitch=0; keys.KeyW=keys.ShiftLeft=true; paso(150); o.lu=rel(c,gu()); o.cara=+(rel(c,gu())[1]+acoMide(c).c+acoMide(c).z).toFixed(1); o.recto=cua(60); o.curva=cua(90,1.5); sin(); paso(60); const A=c.p.clone(); for(let i=0;i<50;i++){ yaw+=.04; paso(1); } paso(200); o.quieto=+c.p.distanceTo(A).toFixed(2); o.si=mira(c); paso(2); const L=c.cto||[]; o.cont=[L.length,L.filter(q=>q.visible).length]; o.bot=bot().some(x=>/^Montar a/.test(x)); yaw+=Math.PI; paso(6); SP.on?0:player.pos.addScaledVector(gu(),30); paso(1); AMG.ap=null; ctoTick(); o.sin=L.filter(q=>q.visible).length; return JSON.stringify(o); })()"""
TEC=r"""(()=>{ const o={}; nj(); paso(40); const c=AMG.V.find(c=>c.cl===0); o.arriba=rel(c,gu())[2]; const f=roofTopAt; ACO.H.tt=9; ACO.H.te=true; paso(70); o.techo=rel(c,gu())[2]; ACO.H.tt=0; paso(70); o.sale=rel(c,gu())[2]; amgSubir(AMG.V.find(q=>q!==c&&amgMonta(q.sp))); paso(40); o.mont=[AMG.mnt,c.lug.ai]; amgBajar(); paso(40); return JSON.stringify(o); })()"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low'); await ev(PRE); await ev(LU)
    async def esp():
      for _ in range(25):
        if await ev("listas()"): return True
        await pg.wait_for_timeout(120)
      return False
    isla="if(SP.on) exitSpace(true); player.pos.set(20,groundAt(20,60,50),60); player.vel.set(0,0,0); player.vy=0; yaw=2.4; 1"
    for donde in ('la isla','un planeta'):
      await ev(isla if donde=='la isla' else "pon(tipos('galleta',1)[0],D0); 1")
      for n,S in [('3 del suelo',('dino','huevo','cubo')),('2 y una que vuela',('dino','huevo','abeja')),('3 que vuelan',('murcielago','abeja','dragon'))]:
        await ev("alta(%s); AMG.E=AMG.L.map(r=>r.id); 1"%','.join("'%s'"%x for x in S)); ok(await esp(),f'{donde}, {n}: aparecen'); o=json.loads(await ev(AND)); L=o['lu']; su=[x for x in L if x[3]<1.9]; ai=[x for x in L if x[3]>=1.9]
        ok(len(ai)==(0 if 'suelo' in n else 1 if '2 y' in n else 3),'  las que vuelan van arriba de ti y las demás en el suelo',L)
        if len(su)>1: ok(min(x[1] for x in su)<-.9 and max(x[1] for x in su)>.9 and (len(su)<3 or min(x[2] for x in su)<-1.2),'  una a cada lado'+(' y la otra atrás' if len(su)>2 else ''),su)
        ok(o['recto']==0 and o['regresa']==0 and o['curva']<=8 and o['ter']<=8 and o['ter2']<=8,'  caminando no te tapan (derecho, en curva y al regresarte)',[o[k] for k in('recto','curva','regresa','ter','ter2')])
        q=json.loads(await ev(QUI)); ok(q['volteas']<.3,'  quieto y volteas: se quedan donde están',q['volteas']); ok(q['rato'][0]<2.5 and q['rato'][1]<=15 and q['rato'][2]<2.6,'  medio minuto quieto: solo se acomodan despacito, nunca enfrente',q['rato'])
        if 'vuelan' not in n: ok(not q['quita'][0] and q['quita'][1]<4,'  si una queda enfrente, se quita sin correr',q['quita'])
        j=json.loads(await ev(JUE)); ok(j['fr']==0 and j['v']<6 and j['enc']>.5 and (j['cor']>0 or 'vuelan' in n),'  juegan entre ellas sin ponerse enfrente ni pasar encima de ti',j)
        if '2 y' in n and donde=='la isla': t=json.loads(await ev(TEC)); ok(t['arriba']>1.9 and t['techo']<1.9 and t['sale']>1.9 and t['mont'][0] and not t['mont'][1],'  bajo techo, o si vas montado, la que vuela va bajito',t)
      await ev("alta(); AMG.L=[{id:'ajolote',k:AJO_K,n:'Dormilon',s:1,t:1}]; AMG.E=['ajolote']; 1"); ok(await esp(),f'{donde}: el ajolote'); o=json.loads(await ev(AJ))
      ok(o['cara']<-.8 and o['recto']==0 and o['curva']<=10,'  va más atrás y no te tapa',[o['lu'],o['cara'],o['recto'],o['curva']]); ok(o['quieto']<.6,'  quieto: no se mueve aunque voltees',o['quieto']); ok(o['si'] and o['bot'] and o['cont'][0]==4 and o['cont'][1]>0 and o['sin']==0,'  al apuntarle sale su botón y su contorno, y se quita',[o['cont'],o['sin'],o['bot']])
    ok(not er,'sin errores',er[:4]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
