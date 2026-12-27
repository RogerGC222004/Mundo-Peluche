# ¿las figuras del taller (árboles, adornos de planetas y de lagos) salen idénticas en dos versiones?
exec(open('/home/claude/trabajo/an/base.py').read())
async def una(p):
    b,pg,ev=await abrir(p,'high')
    r=json.loads(await ev(r"""(()=>{ const H=a=>{ let h=2166136261; const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength); for(let i=0;i<u.length;i++){ h^=u[i]; h=Math.imul(h,16777619); } return (h>>>0).toString(36); }; const G=g=>g.isBufferGeometry?Object.keys(g.attributes).sort().filter(k=>k!=='iT').map(k=>k+g.attributes[k].count+H(g.attributes[k].array)).join('|')+'|i'+g.index.count+H(g.index.array):['P','N'].map(k=>k+H(g[k])).join('|')+[g.C,g.X,g.I].map(a=>H(new Float32Array(a))).join('|');
      const o={}, e=[]; const T=(k,f)=>{ try{ o[k]=f(); }catch(x){ o[k]='ERR '+x.message; e.push(k+' '+x.message); } }; for(const k in ARB) for(const l of [0,1,2]) for(const ni of [0,1]) T('arb.'+k+l+ni,()=>G(arGeo(k,l,ni))); for(const t in AD) for(const k in AD[t].m) for(const q of [0,1]) T('ad.'+t+'.'+k+q,()=>{ const m=adMolde(t,k,q); return G(m.G[q])+'#'+JSON.stringify(m.S&&m.S.length)+m.r.toFixed(5)+'/'+m.h.toFixed(5); });
      for(const t in ADM) for(const k in ADM[t].m) for(const q of [0,1]) T('adm.'+t+'.'+k+q,()=>G(adMolde(t,k,q).G[q])); for(const t in MO_T) for(const k in MO_F) for(const l of [0,1]) T('mo.'+t+'.'+k+l,()=>G(moGeo(t,k,l).g)); return JSON.stringify([o,e]); })()""")); await b.close(); return r
async def m():
  async with async_playwright() as p: json.dump(await una(p),open(sys.argv[1],'w'))
if len(sys.argv)==2: asyncio.run(m())
else:
  R=[json.load(open(f)) for f in sys.argv[1:3]]; A,B=R[0][0],R[1][0]; d=[k for k in A if A[k]!=B.get(k)]; print(len(A),len(B),'figuras ·',len(d),'distintas',d[:10],'errores',R[0][1][:3],R[1][1][:5])
  for k in d[:3]: print(k,A[k][:300],'\n   ',B.get(k,'')[:300])
