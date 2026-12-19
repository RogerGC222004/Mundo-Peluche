# Novedades de la v313 al día (todos los animalitos nuevos, sus animaciones y el arreglo de los delfines), en español e inglés. Uso: python3 meter_novedades.py juego.html
import sys
F=sys.argv[1]; s=open(F).read()
L=s.split('\n')
i=[k for k,l in enumerate(L) if l.startswith('I18N.add({"El conejito, el osito, el cerdito')]; assert len(i)==1
A="¡Todos los animalitos de la isla son nuevos! Suavecitos, de una sola pieza y con ojitos saltones: los de la granja, el bosque, la meseta, el desierto, la selva, la nieve y el mar, y también las mariposas, los pajaritos que vuelan en bandada y la serpiente de gomita."
B="Ahora se mueven como de verdad: estiran las patitas, mueven la colita y la cabeza, los peces doblan el cuerpo al nadar, la tortuga marina da brazadas, el pulpo da brinquitos y el cangrejo abre y cierra las pinzas."
C="Los delfines que nadan en grupito ya no se enciman."
AE="All the island's little animals are new! Soft, made in one piece and with googly eyes: the ones on the farm, in the forest, the plateau, the desert, the jungle, the snow and the sea, plus the butterflies, the little birds that fly in flocks and the gummy snake."
BE="Now they move like the real thing: they stretch their legs, wag their tails and turn their heads, fish bend their bodies as they swim, the sea turtle takes big strokes, the octopus does little hops and the crab opens and closes its claws."
CE="Dolphins swimming in a group no longer overlap each other."
L[i[0]]='I18N.add({"%s": "%s", "%s": "%s", "%s": "%s"});   // v313'%(A,AE,B,BE,C,CE)
s='\n'.join(L)
a=s.index("  '313':{add:["); b=s.index("\n",a)
old=s[a:b]; ads=old.split('add:["',1)[1].split('", "',1)[0]
assert ads.startswith("En la app de Android"), ads[:40]
s=s[:a]+"  '313':{add:[\"%s\", \"%s\", \"%s\"], fix:[\"%s\"]},"%(ads,A,B,C)+s[b:]
open(F,'w').write(s); print('ok')
