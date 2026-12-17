# Ejemplo (gatito, v313): mete out/piel.json al juego como GA_PIEL (usa pielBase/pielParts). Parte de una copia del juego de antes
# (aquí /tmp/gat/bk_antes.html) y escribe /home/claude/mundo-peluche.html.
import json,re
s=open('/tmp/gat/bk_antes.html',encoding='utf-8').read()
D=json.load(open('/tmp/gat/out/piel.json'))
def rep(old,new,count=1):
  global s
  assert s.count(old)==count,(old[:90],s.count(old)); s=s.replace(old,new)
a=s.index("  const ceBase=pielBase(CE_PIEL), ceParts=(A,B)=>"); b=s.index("\n",s.index("return pielParts('cerdito'",a))+1
od=json.dumps(D['costura'],separators=(',',':'))
s=s[:b]+("  // v313: el gatito también es UNA sola piel suave, hecha con su mapa de partes y la foto de referencia: hocico, pechito y pancita blancos, adentro de las orejitas rosa\n"
"  // y rayitas de un tono más oscuro de su color. La colita es un tubito en S de la misma piel. La naricita y los bigotes van aparte, con la misma tela\n"
f"  const GA_PIEL={{n:{D['n']},f:{D['f']},q:{D['q']},eyes:{json.dumps(D['eyes'])},nariz:{json.dumps(D['nariz'])},hocico:{json.dumps(D['hocico'])},costura:{od},b:'{D['b']}'}};\n"
"  const gaBase=pielBase(GA_PIEL), gaParts=(A,B)=>{ const [nx,ny,nz,rx,ry]=GA_PIEL.nariz, [hx,hy,hz]=GA_PIEL.hocico, W='#fff8f0';\n"
"    const bigotes=[1,-1].flatMap(sd=>[.15,-.12].map(a=>[G.y,W,[sd*(hx+.07),hy+a*.12,hz-.015,.006,.2,.006,0,sd*.3,Math.PI/2+sd*a]]));\n"
"    return pielParts('gatito',gaBase,[A,B,W,shadeHex(A,.72)],shadeHex(A,.8),[[coneG,'#ff8fab',[nx,ny,nz-.006,rx*.9,ry*1.25,.018,Math.PI,0,0]],...bigotes]); };\n")+s[b:]
a=s.index("    gatito:{speed:1.2,"); b=s.index("colors:[['#f2a65a','#ffd1b0']",a); b=s.index("\n",b)+1
old=s[a:b]; cols=re.search(r"colors:\[\[.*?\]\]\}",old).group(0)
s=s[:a]+f"    gatito:{{speed:1.2, eyes:GA_PIEL.eyes, build:(A,B)=>gaParts(A,B), {cols},\n"+s[b:]
rep("El conejito, el osito y el cerdito de la isla son nuevos: suavecitos y de una sola pieza.","El conejito, el osito, el cerdito y el gatito de la isla son nuevos: suavecitos y de una sola pieza.",2)
rep("The island bunny, teddy bear and piglet are brand new: soft and made in one smooth piece.","The island bunny, teddy bear, piglet and kitten are brand new: soft and made in one smooth piece.")
open('/home/claude/mundo-peluche.html','w',encoding='utf-8').write(s)
print('ok',len(s))
