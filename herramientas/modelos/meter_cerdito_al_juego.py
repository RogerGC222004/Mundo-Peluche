# Ejemplo (cerdito, v313): mete out/piel.json al juego como CE_PIEL (usa pielBase/pielParts). Parte de una copia del juego de antes
# (aquí /tmp/cer/bk_antes.html) y escribe /home/claude/mundo-peluche.html.
import json,re
s=open('/tmp/cer/bk_antes.html',encoding='utf-8').read()
D=json.load(open('/tmp/cer/out/piel.json'))
def rep(old,new,count=1):
  global s
  assert s.count(old)==count,(old[:90],s.count(old)); s=s.replace(old,new)
a=s.index("  const osBase=pielBase(OS_PIEL), osParts=(A,B)=>"); b=s.index("\n",s.index("return pielParts('osito'",a))+1
od=json.dumps(D['costura'],separators=(',',':'))
s=s[:b]+("  // v313: el cerdito también es UNA sola piel suave, hecha con su mapa de partes (cabeza, hocico, orejitas dobladas, cuerpo, patitas y pezuñas).\n"
"  // El hocico, adentro de las orejitas y las pezuñas van del rosa fuerte. Las 2 naricitas y la colita de resorte (de una sola pieza) van aparte, con la misma tela\n"
f"  const CE_PIEL={{n:{D['n']},f:{D['f']},q:{D['q']},eyes:{json.dumps(D['eyes'])},nariz:{json.dumps(D['nariz'])},cola:{json.dumps(D['cola'])},costura:{od},b:'{D['b']}'}};\n"
"  const ceBase=pielBase(CE_PIEL), ceParts=(A,B)=>{ const [nx,ny,nz,rx,ry]=CE_PIEL.nariz, [,ty,tz,tk]=CE_PIEL.cola, nar=shadeHex(B,.62);\n"
"    return pielParts('cerdito',ceBase,[A,B],shadeHex(A,.8),[[sphereG,nar,[nx,ny,nz-.004,rx*1.1,ry*1.1,.014,0,0,0]],[sphereG,nar,[-nx,ny,nz-.004,rx*1.1,ry*1.1,.014,0,0,0]],[G.r,A,[0,ty,tz+.01,tk,tk,tk,.7,0,0]]]); };\n")+s[b:]
a=s.index("    cerdito:{speed:.9,"); b=s.index("colors:[['#f7b6c2','#f08aa0']",a); b=s.index("\n",b)+1
old=s[a:b]; cols=re.search(r"colors:\[\[.*?\]\]\}",old).group(0)
s=s[:a]+f"    cerdito:{{speed:.9, eyes:CE_PIEL.eyes, build:(A,B)=>ceParts(A,B), {cols},\n"+s[b:]
rep("El conejito y el osito de la isla son nuevos: suavecitos y de una sola pieza.","El conejito, el osito y el cerdito de la isla son nuevos: suavecitos y de una sola pieza.",2)
rep("The island bunny and teddy bear are brand new: soft and made in one smooth piece.","The island bunny, teddy bear and piglet are brand new: soft and made in one smooth piece.")
open('/home/claude/mundo-peluche.html','w',encoding='utf-8').write(s)
print('ok',len(s))
