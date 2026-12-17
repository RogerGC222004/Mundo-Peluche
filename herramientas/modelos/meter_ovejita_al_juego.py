# mete la piel nueva de la ovejita al juego: OV_PIEL (la piel empacada), ovParts y la ovejita de SPECIES; si ya está, solo cambia los datos de OV_PIEL
import json,sys
p=sys.argv[1] if len(sys.argv)>1 else '/home/claude/mundo-peluche.html'; D=json.load(open(sys.argv[2] if len(sys.argv)>2 else 'out/piel.json'))
s=open(p,encoding='utf-8').read()
linea="  const OV_PIEL={"+",".join([f"n:{D['n']}",f"f:{D['f']}",f"q:{D['q']}",f"eyes:{json.dumps(D['eyes'])}",f"costura:{json.dumps(D['costura'],separators=(',',':'))}",f"b:'{D['b']}'"])+"};\n"
if "  const OV_PIEL={" in s:
  a=s.index("  const OV_PIEL={"); b=s.index("\n",a)+1; s=s[:a]+linea+s[b:]; print('OV_PIEL cambiado',D['n'],D['f'])
else:
  ancla="  const fm={}, feltM=h=>"; assert s.count(ancla)==1
  nuevo=("  // v313: la ovejita también es UNA sola piel suave, hecha con su mapa de partes: la lana con bolitas (como nube) de un color y la carita, el hocico,\n"
         "  // las orejitas y las patitas del otro, con las pezuñas y la naricita más oscuras. Costura al centro de la carita\n"+linea+
         "  const ovBase=pielBase(OV_PIEL), ovParts=(A,B)=>pielParts('ovejita',ovBase,[A,B,shadeHex(B,.6)],shadeHex(B,.7),[]);\n")
  s=s.replace(ancla,nuevo+ancla)
  a=s.index("    ovejita:{speed:.8, eyes:[.085,.68,.595,.06], build:(A,B)=>{"); b=s.index("colors:[['#fbf8f1','#3a3236'],['#f2eadf','#6b5a4e']]},",a); b=s.index("\n",b)+1
  s=s[:a]+"    ovejita:{speed:.8, eyes:OV_PIEL.eyes, build:(A,B)=>ovParts(A,B), colors:[['#fbf8f1','#3a3236'],['#f2eadf','#6b5a4e']]},\n"+s[b:]
  print('ovejita nueva metida',D['n'],D['f'])
open(p,'w',encoding='utf-8').write(s)
