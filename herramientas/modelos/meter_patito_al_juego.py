# mete la piel nueva del patito al juego: PA_PIEL (la piel empacada), paParts y el pato de SPECIES; si ya está, solo cambia los datos de PA_PIEL
import json,sys
p=sys.argv[1] if len(sys.argv)>1 else '/home/claude/mundo-peluche.html'; D=json.load(open(sys.argv[2] if len(sys.argv)>2 else 'out/piel.json'))
s=open(p,encoding='utf-8').read()
linea="  const PA_PIEL={"+",".join([f"n:{D['n']}",f"f:{D['f']}",f"q:{D['q']}",f"eyes:{json.dumps(D['eyes'])}",f"costura:{json.dumps(D['costura'],separators=(',',':'))}",f"b:'{D['b']}'"])+"};\n"
if "  const PA_PIEL={" in s:
  a=s.index("  const PA_PIEL={"); b=s.index("\n",a)+1; s=s[:a]+linea+s[b:]; print('PA_PIEL cambiado',D['n'],D['f'])
else:
  ancla="  const fm={}, feltM=h=>"; assert s.count(ancla)==1
  nuevo=("  // v313: el patito también es UNA sola piel suave, hecha con su mapa de partes: cabeza, cuerpo, alitas, colita en piquito y copetito de 3 plumitas\n"
         "  // de un color, y el pico, las piernitas y las patas palmeadas del otro. Costura al centro de la cabeza y del cuerpo\n"+linea+
         "  const paBase=pielBase(PA_PIEL), paParts=(A,B)=>pielParts('pato',paBase,[A,B],shadeHex(A,.8),[]);\n")
  s=s.replace(ancla,nuevo+ancla)
  a=s.index("    pato:{swim:1, speed:.7, eyes:[.075,.56,.33,.05], build:(A,B)=>["); b=s.index("colors:[['#ffd84d','#f39237'],['#fff4d6','#f39237']]},",a); b=s.index("\n",b)+1
  s=s[:a]+"    pato:{swim:1, speed:.7, eyes:PA_PIEL.eyes, build:(A,B)=>paParts(A,B), colors:[['#ffd84d','#f39237'],['#fff4d6','#f39237']]},\n"+s[b:]
  print('patito nuevo metido',D['n'],D['f'])
open(p,'w',encoding='utf-8').write(s)
