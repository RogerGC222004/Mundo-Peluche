# Los arreglos del reporte de revisión (1 ene 2027): ajolote en el espacio, banderas adentro de un planeta, subirte al ajolote en el aire, pausa en su escena, código de progreso (nave y fiestas),
# la silvestre que se separa de su familia, la cueva armada en pedacitos y salir al menú mientras te tapan las nubes.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")].replace("(amigas|","(relleno|amigas|"),globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_secreto_relleno.py','IN2=r"""','async def '+'m():'),globals()); exec(parte('test_secreto_cueva.py','PRE=r"""','async def '+'m():'),globals()); exec(parte('test_secreto_ajolote.py','AJ=r"""','async def '+'m():'),globals())
TR=parte('test_secreto_cielo.py','window.truco=','window.sube=')
EX=r"""window.crudo=(n,dt=1/30)=>{ for(let i=0;i<n;i++){ update(dt,clock.elapsedTime+=dt); cueTick(dt,clock.elapsedTime); ajoGrupo(dt,clock.elapsedTime); } };
window.ERR=[]; { const w=console.warn; console.warn=(...a)=>{ ERR.push(a.map(String).join(' ').slice(0,200)); w(...a); }; }
window.ajo=()=>{ if(AMG.mnt) amgBajar(1); if(!AMG.L.some(r=>r.id==='ajolote')) AMG.L.push({id:'ajolote',k:AJO_K,n:'Dormilón',s:1,t:1}); AMG.E=[]; amgLlama('ajolote'); return nac(); }; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'min')
    async def j(q):
      try: return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
      except Exception as e: return ['FALLA',str(e)[:200]]+[None]*12
    def si(f):
      try: return bool(f())
      except Exception: return False
    await ev(PRE); await ev(AJ); await ev(IN2); await ev(TR+'1'); await ev(EX)
    # 3. la isla: bajarte y subirte en el aire
    r=await j("const X0=TR.x+70, Z=TR.z+30; player.swim=false; player.pos.set(X0,groundAt(X0,Z,50),Z); pas(2); const l=ajo(); amgSubir(AMG.V[0]); pas(5); const s0=alt(); keys.Space=true; for(let i=0;i<1500&&alt()<56;i++) pas(1); keys.Space=false; const a=alt(); amgBajar(); pas(4); const b=alt(); amgSubir(); const c=alt(); pas(3); return [l,s0,a,b,c,alt(),AMG.mnt];")
    ok(si(lambda: r[0] and r[1]<.4 and r[2]>=55 and r[4]>r[3]-3 and r[5]>50 and r[6]),'3: en la isla te vuelves a subir al ajolote en el aire y sigues arriba',r)
    r=await j("amgBajar(1); pas(120); const g=alt(), A=AMG.V[0]; amgSubir(A); pas(3); return [g,alt(),AMG.mnt];"); ok(si(lambda: r[1]<.5 and r[2]),'3: en el suelo te subes como siempre, pegado al piso',r)
    r=await j("keys.Space=true; for(let i=0;i<1800&&alt()<59;i++) pas(1); const t=truco(.25,60); for(let i=0;i<60;i++){ pas(1); } return [t,SP.on,SP.mode,AMG.mnt];"); ok(si(lambda: r[0][0] and r[1] and r[2]=='monta' and r[3]),'3: con el ajolote también se puede salir al espacio desde la isla',r)
    # 1. montado en él en el espacio
    Q="for(let i=0;i<300;i++){ pas(1); poco(300); if(AMG.A.listo&&!AMG.A.oc&&i>20) break; } const A=AMG.A, e0=ERR.length; let m=0; keys.KeyW=true; for(let i=0;i<60;i++){ pas(1); m=Math.max(m,pieS()); } keys.KeyW=false; return [m,A.o.visible,A.o.position.distanceTo(SP.pos),A.qv,plush.visible,ERR.slice(e0,e0+2)];"
    r=await j(Q); ok(si(lambda: r[0]<1.5 and r[1] and r[2]<12 and r[3]>.9 and r[4] and not r[5]),'1: en el espacio el ajolote va contigo, volando, y tú en su cristal',r)
    r=await j("keys.KeyQ=true; let n=0; while(SP.on&&n++<1500) pas(1); keys.KeyQ=false; pas(20); return [SP.on,AMG.mnt,alt()];"); ok(si(lambda: not r[0] and r[1] and r[2]>25),'1: y regresas a la isla volando en él',r)
    r=await j("amgBajar(1); X.S=pon(tipos('galleta',8)[1],D0); poco(2500); paso(20); const l=ajo(); amgSubir(AMG.V[0]); keys.Space=true; for(let i=0;i<1500;i++) pas(1); const t=truco(.25,60); pas(60); return [l,t[0],SP.mode];"); r2=await j(Q); ok(si(lambda: r[1] and r[2]=='monta' and r2[0]<1.5 and r2[1] and r2[2]<12 and not r2[5]),'1: lo mismo saliendo desde un planeta',[r,r2])
    await ev("if(AMG.mnt) amgBajar(1); exitSpace(true); pas(10); AMG.E=[]; amgJunta&&amgJunta(); 1")
    # 2. banderas
    r=await j("const P=X.P=sand(), S=entra(P); const f0=flags.length, v0=Object.keys(visitedPl).length, c0=coins; mano('flag'); paso(2); plantFlag(); const o=[S.dentro===P,flags.length-f0]; markVisited(S,D0); o.push(Object.keys(visitedPl).length-v0); return o;"); ok(si(lambda: r[:3]==[True,0,0]),'2: adentro de un planeta no se planta la bandera ni cuenta como otro planeta',r)
    r=await j("const P=X.P, d=SP.pos.clone().sub(SURF.S.c).normalize(); exitSpace(true); paso(5); const n0=Object.keys(visitedPl).length; flags.push({n:P.name,w:P.key+'/d',dx:-d.x,dy:-d.y,dz:-d.z,c:'#e5534b'}); goFlag(flags.length-1); for(let k=0;k<900&&ATM.ph==='hold';k++) paso(1,.02); paso(60); const R=SP.rocketAt, o=[SURF.P===P,!!SP.planet.dentro,!!R,R?Math.round(SP.pos.distanceTo(myRocket.g.position)):-1,Object.keys(visitedPl).filter(k=>k.endsWith('/d')).length]; flags.pop(); exitSpace(true); return o;"); ok(si(lambda: r[0] and not r[1] and r[2] and 0<r[3]<40 and r[4]==0),'2: viajar a una bandera que ya estaba adentro te lleva a la superficie, con tu cohete a un lado',r)
    r=await j("mp.remotes.set('zz',{id:'zz',name:'Ana',fl:[{n:'Sandía',w:X.P.key+'/d',dx:0,dy:1,dz:0,c:'#e5534b'}]}); const f=roomFlags().map(f=>f.w); mp.remotes.delete('zz'); return [f,X.P.key];"); ok(si(lambda: r[0]==[r[1]]),'2: la bandera de un amigo que quedó adentro cuenta como del planeta',r)
    # 4. pausa a media escena
    r=await j("LG.x.ajo=0; irC(-14,0); cueYa(); pas(4); for(let i=0;i<6;i++) pisa(i); for(let i=0;i<400&&AJC.t<4;i++) pas(1); const t=AJC.t, a=camera.position.clone(); state='pause'; crudo(90); const o=[t,AJC.t,player.busy,+camera.position.distanceTo(a).toFixed(2),LG.x.ajo|0]; state='play'; for(let i=0;i<600&&AJC.t>=0;i++) pas(1); o.push(AJC.t,LG.x.ajo|0,player.busy); return o;")
    ok(si(lambda: 3.9<r[0]<4.2 and abs(r[1]-r[0])<.01 and r[2]=='ajo' and r[3]<.6 and r[4]==0 and r[5:8]==[-1,1,False]),'4: la pausa congela la escena del ajolote; al volver sigue y te da el logro',r)
    r=await j("LG.x.ajo=0; pas(40); for(let i=0;i<6;i++) pisa(i); for(let i=0;i<400&&AJC.t<3;i++) pas(1); state='menu'; crudo(3); const o=[AJC.t,player.busy,document.body.classList.contains('cine-ajo'),LG.x.ajo|0]; state='play'; pas(5); return o;"); ok(si(lambda: r[:4]==[-1,False,False,0]),'4: si sales al menú sí se termina, sin dejarte atorado',r)
    # 6. código de progreso
    r=await j("const a={Ropa:JSON.stringify({own:['veh_ovni'],eq:{},pfw:1,veh:'ovni'})}, b={Ropa:JSON.stringify({own:[],eq:{},pfw:2})}, V={Ropa:JSON.stringify({own:[],eq:{}})}, R=(x,y)=>{ const q=JSON.parse(mergeSaves(x,y).Ropa); return [q.veh||'',q.pfw||0]; }; return [R(a,b),R(V,a),R(V,V)];"); ok(si(lambda: r==[['ovni',2],['ovni',1],['',0]]),'6: tu progreso lleva la nave elegida y las fiestas ganadas',r)
    # 7. la silvestre y su familia
    r=await j("""let n=0, S=null, c=null; for(const ty of ['galleta','queso','pasto','luna']){ for(const P of tipos(ty,5)){ S=pon(P,D0); for(let i=0;i<400&&S.crCola&&S.crCola.length;i++) paso(1); c=(S.critters||[]).find(c=>c.jefe&&!c.sp.fly); if(c) break; } if(c) break; } if(!c) return ['sin familia'];
      const J=c.jefe, lej=m=>{ const q=new THREE.Vector3().crossVectors(J.d,J.hd).normalize(); c.d.copy(J.d).multiplyScalar(Math.cos(m/S.R)).addScaledVector(q,Math.sin(m/S.R)).normalize(); c.hd.copy(q).addScaledVector(c.d,-q.dot(c.d)).normalize(); c.esq=0; c.chqM=0; c.hq=c.hd.clone(); }, sep=()=>J.d.angleTo(c.d)*S.R;
      lej(50); _scw.copy(c.d); const o=[]; let t='bien'; try{ c.amT=3; crPiensa(S,c,.03,true); }catch(e){ t=String(e).slice(0,80); } o.push(t,+sep().toFixed(0),!!c.hq); c.amT=0; c.cu=false; c.hq=c.hd.clone(); try{ crFamilia(S,c,.03,10); }catch(e){} o.push(c.hq?+crAng(c.d,c.hq,J.d.clone().addScaledVector(c.d,-J.d.dot(c.d)).normalize()).toFixed(2):9); lej(50); try{ crPiensa(S,c,.03,false); }catch(e){ o.push(String(e)); } o.push(+sep().toFixed(0),!!c.hq); return o;""")
    ok(si(lambda: r[0]=='bien' and r[1]>45 and r[2] and abs(r[3])<.05 and r[4]<20 and r[5]),'7: la silvestre que se separó no falla ni desaparece a tu lado: regresa caminando (y si estás lejos, aparece con su familia)',r)
    # 10. el menú en el medio segundo de las nubes
    r=await j("exitSpace(true); pas(5); const X0=TR.x+70, Z=TR.z+30; player.swim=false; player.pos.set(X0,groundAt(X0,Z,50),Z); AMG.L.push({id:'v',k:ESP3[0].key,n:'V',s:1,t:1}); amgLlama('v'); let A=null; for(let i=0;i<300;i++){ pas(1); poco(300); A=AMG.V.find(q=>q.id==='v'||q.cl===0); if(A&&A.listo&&!A.oc) break; } amgSubir(A); MAC.sal=.6; cloudFade(true,10); crudo(3); state='menu'; crudo(40); const o=[AMG.mnt,SP.on,MAC.sal]; state='play'; pas(40); o.push(SP.on); MAC.sal=.6; state='pause'; crudo(40); o.push(SP.on,MAC.sal>0); state='play'; pas(40); o.push(SP.on); return o;"); ok(si(lambda: r[1:]==[False,0,False,False,True,True]),'10: si sales al menú mientras te tapan las nubes, no apareces en el espacio; en la pausa espera',r)
    # 8. la cueva, en pedacitos
    r=await j("if(SP.on) exitSpace(true); const C=CanvasRenderingContext2D.prototype, s0=C.stroke; let n=0, mx=0, tot=0; if(CUV.tx){ CUV.tx.dispose(); CUV.tx=null; } C.stroke=function(){ n++; return s0.apply(this,arguments); }; const g=cuTelaG(); while(true){ n=0; const q=g.next(); mx=Math.max(mx,n); tot+=n; if(q.done) break; } C.stroke=s0; return [mx,tot];"); ok(si(lambda: 0<r[0]<700),'8: la tela de la cueva se pinta en pedacitos',r)
    # Novedades
    await ev("I18N.set('en'); 1"); r=await j("const N=NEWS['323'], L=[...N.add,...N.fix]; return [L.includes('El castillo fue mejorado.'),L.includes('El castillo está completo.'),L.includes('Tus criaturas ya no te tapan.'),L.filter(t=>I18N.t(t)===t)];"); await ev("I18N.set('es'); 1")
    ok(si(lambda: r==[True,False,True,[]]),'Novedades: los textos aprobados, también en inglés',r)
    ok(not er,'sin errores',er[:3]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
