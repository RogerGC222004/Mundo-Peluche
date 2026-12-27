import sys; sys.argv=['x']
exec(open('/home/claude/trabajo/an/base.py').read())
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,'mid',780,360)
    print(await ev(r"""(()=>{ settings.gx={mov:'fuerte'}; applySettings(); const t=TELEPORTS.find(q=>q.id==='bosque'); __lugar(t.x,t.z,t.yHint); __F(40); setCam('third'); __F(20);
      const lee=()=>{ const n=FX.w*FX.h, u=new Uint16Array(n*4); renderer.readRenderTargetPixels(FX.main,0,0,FX.w,FX.h,u); const L=[]; for(let i=0;i<n;i++) for(let k=0;k<3;k++){ const h=u[i*4+k]; if((h&0x7c00)===0x7c00 || (h&0x8000 && (h&0x7fff)>0x2c00) || h>0x4a00&&h<0x8000){ L.push([i%FX.w,Math.floor(i/FX.w),h.toString(16)]); break; } } return L; };
      const o=[]; for(let q=0;q<130;q++){ yaw+=.05; if(q===30){ setCam('first'); __F(8); } __F(1); const L=lee(); if(!L.length) continue; o.push('yaw '+q+': '+L.length+' '+JSON.stringify(L.slice(0,6)));
        // qué objeto
        const H=[]; scene.traverse(x=>{ if((x.isMesh||x.isPoints||x.isSprite||x.isLine) && x.layers.mask) H.push(x); });
        const fr=()=>{ if(renderer.info) FX.on; fxRender(scene,camera); return lee().length; }; const base=fr(); if(!base){ o.push('no repite'); continue; }
        let A=H; while(A.length>1){ const M=A.slice(0,A.length>>1), ms=M.map(x=>x.layers.mask); M.forEach(x=>x.layers.mask=0); const n=fr(); M.forEach((x,i)=>x.layers.mask=ms[i]); A=n<base?M:A.slice(A.length>>1); }
        const x=A[0]; o.push('   → '+[x.type,x.name,x.isInstancedMesh?'inst '+x.count:'',x.geometry.attributes.position.count,x.material.type,x.material.color&&x.material.color.getHexString(),JSON.stringify(Object.keys(x.userData)),x.material.customProgramCacheKey?String(x.material.customProgramCacheKey()).slice(0,120):'',Object.keys(x.geometry.attributes)].join(' | ')); if(o.length>12) break; }
      return o.join('\n'); })()""")); await b.close()
asyncio.run(m())
