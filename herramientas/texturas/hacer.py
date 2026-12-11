import sys, base64, io, html, os, shutil
sys.path.insert(0,'/home/claude/trabajo/catalogo'); from datos import E, NO
from PIL import Image
CAT='/tmp/r1/cat'; TX='/home/claude/trabajo/texturas'; REPO='/home/claude/mundo-peluche/herramientas/texturas'
os.makedirs(f'{REPO}/actuales',exist_ok=True)
def img(e):
  if e['k']=='fieltro': im=Image.open(f'{TX}/fieltro_juego.jpg').convert('RGB')
  elif e['k']=='suelo': im=Image.open(f'{TX}/suelo_juego.jpg').convert('RGB')
  else:
    t=Image.open(f"{CAT}/t{e['t']}.png" if isinstance(e['t'],int) else f"{CAT}/{e['t']}.png").convert('RGBA'); bg=Image.new('RGBA',t.size,(255,255,255,255)); bg.alpha_composite(t); im=bg.convert('RGB')
  im.save(f"{REPO}/actuales/{e['k']}.png"); b=io.BytesIO()
  if True: im.thumbnail((512,512)); im.save(b,'JPEG',quality=88); mt='jpeg'
  else: im.save(b,'PNG'); mt='png'
  return f'data:image/{mt};base64,'+base64.b64encode(b.getvalue()).decode(), im.size
P={'planeta':('Planetas','#6a5acd'),'hecha':('Hecha','#2e8b57'),'alta':('Prioridad alta','#d9534f'),'media':('Prioridad media','#e8912d'),'baja':('Prioridad baja','#8a8f98')}
cards=[]; md=['# Catálogo de texturas de Mundo Peluche','','Lista de las texturas del juego para pedir versiones mejores a otra IA de imágenes (v296, 8 dic 2026; actualizado el 11 dic). Las imágenes de ahora están en `actuales/`.','']
for i,e in enumerate(E):
  u,(w,h)=img(e); lab,col=P[e['p']]; esc=html.escape
  pr=f'''<div class="pr"><div class="prh"><span>Texto para la otra IA (en inglés)</span><button onclick="cp(this)">Copiar</button></div><pre>{esc(e['pr'])}</pre></div>''' if e.get('pr') else ''
  cards.append(f'''<article class="c" data-p="{e['p']}" data-pr="{1 if e.get('pr') else 0}"><div class="im"><img src="{u}" alt="{esc(e['n'])}" style="aspect-ratio:{w}/{h}"><span class="h">Mantén presionada la imagen (o clic derecho) para guardarla</span></div>
<div class="tx"><span class="b" style="background:{col}">{lab}</span><h2>{esc(e['n'])}</h2>
<dl><dt>Dónde se usa</dt><dd>{esc(e['donde'])}</dd><dt>Dónde verla</dt><dd>{esc(e['ver'])}</dd><dt>Cuántas piezas</dt><dd>{esc(e['piezas'])}</dd><dt>Tamaño en el juego</dt><dd>{esc(e['tam'])}</dd><dt>Color</dt><dd>{esc(e['color'])}</dd><dt>Pídela de</dt><dd>{esc(e['out'])}</dd></dl>
{f'<p class="n">{esc(e["nota"])}</p>' if e.get('nota') else ''}{pr}</div></article>''')
  md+= [f"## {e['n']} — {lab}", '', f"![]({'actuales/'+e['k']+'.png'})", '', f"- **Dónde se usa:** {e['donde']}", f"- **Dónde verla:** {e['ver']}", f"- **Piezas:** {e['piezas']}", f"- **Tamaño en el juego:** {e['tam']}", f"- **Color:** {e['color']}", f"- **Pídela de:** {e['out']}"]+([f"- **Nota:** {e['nota']}"] if e.get('nota') else [])+([ '', '```', e['pr'], '```'] if e.get('pr') else [])+['']
no=''.join(f'<li><b>{html.escape(a)}:</b> {html.escape(b)}</li>' for a,b in NO)
md+=['## No conviene cambiar','']+[f'- **{a}:** {b}' for a,b in NO]
open(f'{REPO}/CATALOGO.md','w',encoding='utf-8').write('\n'.join(md)+'\n')
n={p:sum(1 for e in E if e['p']==p) for p in P}
page=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Catálogo de texturas · Mundo Peluche</title><meta name="claude:search" content="Catálogo de las texturas de un juego 3D de peluches: cada tarjeta muestra la imagen actual, dónde se usa, su tamaño y color, y un texto en inglés listo para copiar y pedir una versión mejor a una IA de imágenes. Se filtra por prioridad.">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fbf6ec,#1d1916);--card:light-dark(#fffdf8,#2a2420);--ink:light-dark(#3b2f2a,#f3ebe4);--mut:light-dark(#7a6d66,#b9aca3);--line:light-dark(#eadfcf,#40362f);--acc:light-dark(#c0567a,#e886a8);--soft:light-dark(#f4ece0,#352d27);--note:light-dark(#fff4e0,#3a2f22);--pre:light-dark(#fff,#221d1a)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
header{{padding:28px 20px 8px;max-width:1100px;margin:auto}} h1{{margin:0 0 6px;font-size:26px}} header p{{margin:4px 0;color:var(--mut)}}
.how{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin:14px 0}} .how ol{{margin:6px 0 0;padding-left:20px}}
.f{{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}} .f button{{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:6px 14px;font:inherit;cursor:pointer;color:var(--ink)}} .f button.on{{background:var(--ink);color:var(--bg);border-color:var(--ink)}} .f button{{min-height:40px}}
main{{max-width:1100px;margin:auto;padding:0 20px 40px;display:grid;gap:14px}}
.c{{display:grid;grid-template-columns:200px 1fr;gap:18px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px}}
.im img{{width:100%;max-height:300px;object-fit:contain;border-radius:10px;border:1px solid var(--line);background:#fff;display:block}} .h{{display:block;margin-top:8px;font-size:13px;color:var(--mut)}}
.b{{display:inline-block;color:#fff;font-size:12px;font-weight:600;border-radius:999px;padding:2px 10px}} h2{{margin:6px 0 8px;font-size:19px}}
dl{{display:grid;grid-template-columns:150px 1fr;gap:3px 12px;margin:0}} dt{{color:var(--mut)}} dd{{margin:0}} .n{{background:var(--note);border-radius:8px;padding:6px 10px;margin:10px 0 0}}
.pr{{margin-top:12px;border:1px solid var(--line);border-radius:10px;overflow:hidden}} .prh{{display:flex;justify-content:space-between;align-items:center;background:var(--soft);padding:6px 10px;font-size:13px;color:var(--mut)}}
.prh button{{border:0;background:var(--acc);color:#fff;border-radius:8px;padding:5px 12px;font:inherit;font-size:13px;cursor:pointer}} pre{{margin:0;padding:10px;white-space:pre-wrap;font:13px/1.45 ui-monospace,Menlo,Consolas,monospace;background:var(--pre)}}
.no{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 20px}} .no h2{{margin-top:0}}
@media (max-width:640px){{.c{{grid-template-columns:1fr}} dl{{grid-template-columns:1fr}} dt{{margin-top:4px}}}}
</style></head><body>
<header><h1>Catálogo de texturas · Mundo Peluche</h1><p>Las texturas del juego que vale la pena mejorar con la otra IA, ordenadas por cuánto se ven. Versión 296 · 8 dic 2026 · textos revisados (v3). <b>Nuevo (11 dic):</b> 4 texturas que el robot encontró todavía sin mejorar (la calle de los coches, la pista arcoíris, el brillo de la lava y el piso del hangar) y 6 del fondo del mar que no tenían ninguna textura (corales, algas, conchas, esponjas, escamas de pez y piel de delfín). Al abrir se ven solo las que faltan.</p>
<div class="how"><b>Cómo usarlo</b><ol><li>Elige una textura (empieza por las de prioridad alta).</li><li>Copia el texto en inglés y pégalo en la otra IA. Activa «seamless / tileable» si la IA lo tiene.</li><li>La imagen de ahora es opcional: pásala solo si la IA no entiende la forma. Si se la pasas, muchas IA la copian casi igual.</li><li>Mándame lo que salga (2 o 3 versiones si puedes): yo la pruebo en el juego y te mando fotos de antes y ahora.</li></ol>
<p style="margin:8px 0 0"><b>Si no sale bien:</b> casi igual a la de ahora → quítale la imagen de referencia · se ve plana → agrega «more depth, stronger cracks and details» · sale con color y debía ser gris → «make it grayscale» · se ve una raya al repetirla → «fix the seams so it tiles perfectly» · muy caricatura → «more realistic, photographic detail».</p><p style="margin:8px 0 0">«Gris» quiere decir que el juego le pone el color encima: pídela sin color. «Color real» quiere decir que se ve tal cual.</p></div>
<div class="f"><button class="on" data-f="falta">Faltan ({sum(1 for e in E if e["p"]!="hecha" and e.get("pr"))})</button><button data-f="all">Todas ({len(E)})</button><button data-f="planeta">Planetas ({n['planeta']})</button><button data-f="alta">Alta ({n['alta']})</button><button data-f="media">Media ({n['media']})</button><button data-f="baja">Baja ({n['baja']})</button><button data-f="hecha">Hechas ({n['hecha']})</button></div></header>
<main>{''.join(cards)}<section class="no"><h2>No conviene cambiar</h2><ul>{no}</ul></section></main>
<script>
function cp(b){{const t=b.closest('.pr').querySelector('pre').textContent;const ok=()=>{{b.textContent='¡Copiado!';setTimeout(()=>b.textContent='Copiar',1500)}};
try{{navigator.clipboard.writeText(t).then(ok,()=>sel(b))}}catch(e){{sel(b)}}}}
function sel(b){{const r=document.createRange();r.selectNodeContents(b.closest('.pr').querySelector('pre'));const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Seleccionado: copia'}}
document.querySelectorAll('.f button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.f button').forEach(x=>x.classList.toggle('on',x===b));const f=b.dataset.f;document.querySelectorAll('.c').forEach(c=>c.style.display=(f==='all'||c.dataset.p===f||(f==='falta'&&c.dataset.p!=='hecha'&&c.dataset.pr==='1'))?'':'none')}});
document.querySelector('.f button.on').click();
</script></body></html>'''
open('/home/claude/trabajo/catalogo/index.html','w',encoding='utf-8').write(page); print('ok', len(page)//1024,'KB')
