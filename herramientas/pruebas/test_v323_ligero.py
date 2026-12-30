# v323: circulito de sombra en Mínima, la nota de la música con 1 sonido en vez de 3, y el código sin comentarios al publicar.
import asyncio, json, subprocess, os
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'min')
    r=json.loads(await ev("""(()=>{ const v=()=>{ lejosVe(); return CIR.m&&CIR.m.visible?CIR.n:0; }, M=new THREE.Matrix4(), q=new THREE.Vector3(); player.pos.set(60,groundAt(60,60,50),60); paso(30); const o=[v()]; CIR.m.getMatrixAt(0,M); q.setFromMatrixPosition(M); o.push(+Math.hypot(q.x-player.pos.x,q.z-player.pos.z).toFixed(2),+(q.y-player.pos.y).toFixed(2)); const e0=M.elements[0]; jump(); paso(9); v(); CIR.m.getMatrixAt(0,M); q.setFromMatrixPosition(M); o.push(player.pos.y-q.y>.5,M.elements[0]<e0-.02); paso(60); player.swim=true; o.push(v()); player.swim=false; setCam('first'); paso(2); o.push(v()); setCam('third'); paso(2);
      onPeers({peers:[{peer:'R',presence:{p:[player.pos.x+3,player.pos.y,player.pos.z+3],n:'Remo',id:'remo99',f:0,m:0}}]}); for(let i=0;i<10;i++) paso(1); o.push(v()); set('quality','low'); o.push(v()); set('quality','min'); o.push(v()); return JSON.stringify(o); })()"""))
    ok(r[0]==1 and r[1]<.1 and 0<r[2]<.2,'en Mínima sale bajo tus pies',r[:3]); ok(r[3] and r[4],'al saltar se queda en el suelo y se hace chico',r[3:5]); ok(r[5]==0 and r[6]==0,'nadando o en 1ª persona no',r[5:7]); ok(r[7]==2,'tus amigos también lo llevan',r[7]); ok(r[8]==0 and r[9]==2,'en Baja no (ahí hay sombra de verdad)',r[8:])
    await pg.mouse.click(4,4); await ev("audio.unlock(); 1"); await pg.wait_for_timeout(500)
    await ev("window.NOx=0; window.NBx=0; { const A=audio.raw().ctx, o=A.createOscillator.bind(A), c=A.createBufferSource.bind(A); A.createOscillator=()=>{ NOx++; return o(); }; A.createBufferSource=()=>{ NBx++; return c(); }; } settings.muted=false; settings.master=80; settings.music=70; audio.bgQuiet=false; 1"); await pg.wait_for_timeout(9000)
    r=json.loads(await ev("JSON.stringify([NOx,NBx])")); ok(r[1]>=8 and r[0]<r[1]/2,'la música suena con muchos menos sonidos (tonos, notas ya hechas)',r)
    ok(not er,'sin errores',er[:4]); await b.close()
  js="const {sinComentarios:f,limpiaPagina:g}=require('../limpia.js'); const s='let a=\"// no\", b=`/* tampoco */ // ${1/* si */+2}`; // adios\\nconst r=/\\\\/\\\\*x/g; /* a\\nb */ let c=a/*x*/in{}\\nreturn/*z*/c'; const o=f(s); console.log(JSON.stringify([o.includes('// no'),o.includes('/* tampoco */ // '),/adios|si \\*|x\\*\\/in|z\\*/.test(o),o.split('\\n').length,g('<script src=\"a.js\"></script><script>1 // x\\n</script>').includes('// x')]))"
  r=json.loads(subprocess.check_output(['node','-e',js]).decode()); ok(r[0] and r[1] and not r[2] and r[3]==4 and not r[4],'quitar comentarios no toca textos ni expresiones',r)
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
