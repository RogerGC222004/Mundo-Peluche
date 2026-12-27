# qué se vuelve a mandar a la tarjeta de video en cada cuadro (y de dónde sale)
exec(open('/home/claude/trabajo/an/base.py').read())
exec(open('/home/claude/trabajo/an/esc.py').read())
Q=sys.argv[1]; L=json.loads(sys.argv[2])
J=r"""{ const P=THREE.BufferAttribute.prototype; window.__up=new Map(); window.__upOn=false; Object.defineProperty(P,'needsUpdate',{configurable:true,set(v){ if(v===true){ this.version++; if(__upOn){ const k=(__stk()||'?').split('<').slice(0,2).join('<'), ur=this.updateRange, n=ur&&ur.count>=0?ur.count*this.array.BYTES_PER_ELEMENT:this.array.byteLength; if(this.__f!==__fn){ this.__f=__fn; const e=__up.get(k)||[0,0,0]; e[0]++; e[1]+=n; e[2]=Math.max(e[2],this.array.byteLength); __up.set(k,e); } } } }}); window.__fn=0; const T=THREE.Texture.prototype; Object.defineProperty(T,'needsUpdate',{configurable:true,set(v){ if(v===true){ this.version++; this.source.needsUpdate=true; if(__upOn){ const k='TEXTURA '+(__stk()||'?').split('<').slice(0,2).join('<')+' '+(this.image&&this.image.width)+'x'+(this.image&&this.image.height); const e=__up.get(k)||[0,0,0]; e[0]++; __up.set(k,e); } } }}); }; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,Q); await ev(J)
    for n in L:
      pre,nf=E[n]; await ev("(()=>{ %s; __F(%d); })(); 1"%(pre,min(nf,40)))
      for modo,js in (('quieto','__F(1)'),('corriendo','stick.y=-1; __F(1)')):
        r=json.loads(await ev("(()=>{ __up.clear(); __upOn=true; GLC.z(); GLC.on=true; for(let i=0;i<60;i++){ __fn++; %s; } __upOn=false; GLC.on=false; stick.y=0; return JSON.stringify([Math.round(GLC.bufB/60000),Math.round(GLC.buf/60),[...__up].sort((a,b)=>b[1][1]-a[1][1]).slice(0,12).map(([k,v])=>[+(v[0]/60).toFixed(2),+(v[1]/60000).toFixed(1),Math.round(v[2]/1000),k])]); })()"%js))
        print('==',Q,n,modo,'mandado',r[0],'kB por cuadro en',r[1],'envíos'); [print('    %5.2f veces %6.1f kB/cuadro (pieza de %d kB) %s'%tuple(x)) for x in r[2] if x[1]>.4 or 'TEX' in x[3]]
    await b.close()
asyncio.run(m())
