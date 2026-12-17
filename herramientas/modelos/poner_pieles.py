# cambia los datos de las pieles (CJ_PIEL, OS_PIEL, CE_PIEL, GA_PIEL, OV_PIEL, PA_PIEL) en el juego por los nuevos, sin tocar lo demás
import json,re
p='/home/claude/mundo-peluche.html'; s=open(p,encoding='utf-8').read()
def linea(nombre,D,orden):
  partes=[f"n:{D['n']}",f"f:{D['f']}",f"q:{D['q']}"]+[f"{k}:{json.dumps(D[k],separators=(',',':')) if k=='costura' else json.dumps(D[k])}" for k in orden]+[f"b:'{D['b']}'"]
  return f"  const {nombre}={{"+",".join(partes)+"};\n"
for nombre,path,orden,extra in [('CJ_PIEL','/tmp/cj4/out/piel.json',['eyes','nariz','costura'],'/tmp/cj4/out/costura.json'),
                                ('OS_PIEL','/tmp/os/out/piel.json',['eyes','nariz','costura'],None),
                                ('CE_PIEL','/tmp/cer/out/piel.json',['eyes','nariz','cola','costura'],None),
                                ('GA_PIEL','/tmp/gat/out/piel.json',['eyes','nariz','hocico','costura'],None),
                                ('OV_PIEL','/tmp/ove/out/piel.json',['eyes','costura'],None),
                                ('PA_PIEL','/tmp/pat/out/piel.json',['eyes','costura'],None)]:
  D=json.load(open(path))
  if extra: D['costura']=json.load(open(extra))
  a=s.index(f"  const {nombre}={{"); b=s.index("\n",a)+1
  old=s[a:b]; keys=re.findall(r"[{,]([a-z]+):",old[:old.index(",b:'")+3])
  assert keys==['n','f','q']+orden+['b'],(nombre,keys)
  s=s[:a]+linea(nombre,D,orden)+s[b:]; print(nombre,'ok',D['n'],D['f'])
open(p,'w',encoding='utf-8').write(s)
