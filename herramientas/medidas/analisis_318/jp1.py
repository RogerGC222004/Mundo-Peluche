exec(open('/home/claude/trabajo/an/base.py').read())
import base64,io
from PIL import Image
Q=sys.argv[1] if len(sys.argv)>1 else 'low'
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,Q,560,300)
    await ev(r"""(()=>{ window.__inf=()=>{ const R=JP.R.get(plush); return JSON.stringify({on:JP.on,H:!!(R&&R.H&&R.H.parent),g:!!(R&&R.g),P:R&&R.P&&R.P.length,F:R&&R.F&&R.F.map(f=>[f.material.type,f.geometry.attributes.position.count,f.geometry.index.count/3,[f.jpD.cer,f.jpD.lej,f.jpD.som].join('/')]),sueltas:jpPiezas(plush).length}); };
      window.__fo=()=>{ const g=renderer.getContext(); return renderer.domElement.toDataURL('image/png'); };
      window.__cu=()=>{ __F(1); let c=0,t=0; const R=renderer.info.render; __F(1); return [R.calls,R.triangles]; }; const T=TELEPORTS.find(q=>q.id==='inicio'); __lugar(T.x,T.z,T.yHint); __F(30); return 1; })()""")
    print(await ev("__inf()"))
    ims=[]; 
    for nom,pre in [('normal',''),('ropa',"wardrobe.eq=Object.assign({},wardrobe.eq,{top:'sd_roja',hat:'go_azul',gloves:'gu_rojos',socks:'ca_azules',shoes:'zt_verdes',glasses:'ga_sol'}); applyOutfit(plush,wardrobe.eq);"),('chibi',"wardrobe.eq={body:'av_chibi',ctop:'ra_rayas',cbot:'rb_mezclilla',cshoe:'rz_tenis',chat:'rg_gorra',cacb:'rc_mochila'}; applyOutfit(plush,wardrobe.eq);"),('amigu',"wardrobe.eq={body:'av_amigu',ahat:'arg_gorra',aacn:'arc_bufanda'}; applyOutfit(plush,wardrobe.eq);"),('cubo',"wardrobe.eq={body:'av_cubo',ktop:'kt_roja_c',kbot:'kb_azul_l',kshoe:'ks_verde'}; applyOutfit(plush,wardrobe.eq);")]:
      r=await ev(r"""(()=>{ %s; __F(30); const D=Date.now; const inf=__inf(); const S={}; const fija=()=>{}; const a=[]; frame(); const f=__fo; 
        // misma pose: se dibuja dos veces sin avanzar el juego
        const R=JP.R.get(plush); camera.updateMatrixWorld(); const dib=()=>{ for(let k=0;k<400;k++){ jpTick(); if(!JP.on || (JP.R.get(plush)&&JP.R.get(plush).H&&JP.R.get(plush).H.parent) || jpPiezas(plush).length<2) break; const t=performance.now(); while(performance.now()-t<4); } renderer.info.reset(); renderer.render(scene,camera); const r=[renderer.info.render.calls,renderer.info.render.triangles]; return [r,renderer.domElement.toDataURL('image/png')]; };
        const x=dib(); const inf2=__inf(); JP.on=false; const y=dib(); JP.on=true; return JSON.stringify([inf2,x,y]); })()"""%pre)
      inf,x,y=json.loads(r); I=[Image.open(io.BytesIO(base64.b64decode(q[1].split(',')[1]))).convert('RGB') for q in (x,y)]
      from PIL import ImageChops
      d=ImageChops.difference(*I); h=d.convert('L').histogram(); n=sum(h[9:]); mx=max(i for i,v in enumerate(h) if v)
      print(nom,'dibujos',y[0],'→',x[0],'| puntos distintos %.2f%% máx %d'%(100*n/(I[0].size[0]*I[0].size[1]),mx),'|',inf[:700]); 
      o=Image.new('RGB',(I[0].size[0]*3,I[0].size[1])); o.paste(I[1],(0,0)); o.paste(I[0],(I[0].size[0],0)); o.paste(d.point(lambda v:min(255,v*4)),(I[0].size[0]*2,0)); ims.append(o)
    w,h=ims[0].size; O=Image.new('RGB',(w,h*len(ims))); [O.paste(i,(0,k*h)) for k,i in enumerate(ims)]; O.save('jp1_%s.png'%Q); await b.close()
asyncio.run(m())
