# Modelos de animalitos a partir de una referencia (v313, conejito)

## Método actual: mapa de partes + una sola piel (v313, 16 dic 2026)

Idea de Roger: además de la hoja de referencia, una **segunda hoja igualita con cada parte pintada de un color plano**
(cabeza, orejas, interior de la oreja, ojos, nariz, pecho, cuerpo, patas de adelante, ancas, patas de atrás, plantitas, cola),
para que el modelo sepa **dónde empieza y dónde termina cada parte**, no solo la silueta. Y que el modelo quede **liso, de una sola pieza**:
las bolitas se quedan solo como «huesos» por dentro y la tela se estira encima.

1. `mapa_partes.py mapa.jpg carpeta` lee el mapa (colores en `PALETA`) y deja un `C_<vista>.npy` por vista (número de parte por pixel) y `partes.jpg` para revisar.
2. `pintor_partes.c` (se compila una vez a `librl.so`, ver arriba de `ajustar_huesos.py`) dibuja los huesos desde las 6 vistas, con lo de adelante tapando lo de atrás,
   y compara **cada parte con su color** del mapa. Está en C porque se llama miles de veces (7 ms por vez en vez de 50).
3. `ajustar_huesos.py 8` mueve los huesos (bolitas: cabeza, cachetes, frente, pecho, cuerpo, lomo, cola, ancas, patas, manitas, pies y 3 de orejas) hasta que cada uno
   coincida con su parte: primero con la imagen chica (rápido) y luego más grande. Tiene reglas para que ninguna bolita se escape (dentro de la caja, sin hundirse
   en el piso, cerca de donde empezó). En la vista de arriba y de abajo **no se cuentan las orejas** (la IA las dibujó acostadas y en las otras vistas están paradas).
   Con el conejito: frente 93 %, atrás 75 %, perfiles 91 %, arriba 86 %, abajo 76 % (por parte, no solo silueta). `ver_huesos.py best3.npy` hace `ver.png` para comparar.
4. `piel.py huesos.json 2200 9000` hace **una sola piel suave** que cubre todos los huesos (las bolitas se funden con orillas redonditas), la deja en ~2,200 triángulos,
   la pega exacto a la forma, y pinta los colores **cortando los triángulos justo en la orilla** de cada color (interior de las orejitas y plantitas en rosa,
   pechito un poco más claro y colita casi blanca). Saca también los ojos (de las manchas negras del mapa), la naricita y la **costura del centro**. → `out/piel.json`, `out/costura.json`.
   - Los colores se cortan en una piel **mediana** (9,000 triángulos) y luego **cada color se simplifica por separado sin mover su orilla**: así las orillas quedan finitas y sin dientes.
   - **Orejas:** cada oreja es una sola bolita estirada sobre una «columnita» (`cadena()`); una oreja doblada es **la otra oreja en espejo** con un doblez suave
     sobre su ancho (como tela): dónde se dobla, qué tan largo es el doblez, el ángulo y un giro hacia afuera (`FOLD_*`). El frente de la oreja está hundido como cucharita
     y el rosa es un óvalo parejito en ese frente, que sigue el doblez. Con solo 2 bolitas sueltas la oreja doblada salía arrugada (Roger, 16 dic).
5. `meter_al_juego.py` (ejemplo del conejito) mete todo al juego: `CJ_PIEL` guarda la piel empacada (puntos, normales, color de cada punto y triángulos).
   En el juego la piel, la naricita y la costura usan **una misma tela** (`cjMat`, fieltro con colores por punto) → **1 dibujo por conejito**.
   La tela usa `FELT_TRI`: la pelusa se pega desde 3 lados según hacia dónde mira la piel, así no hace falta «desenvolver» la piel y no se ven cortes.
6. `conejo_huesos.json`: los huesos del conejito, guardados para animarlo después (patitas, orejas).

## Método anterior (solo silueta, bolitas visibles)

Método que se usó primero con el conejito de la isla (idea de Roger, 16 dic 2026):

1. **Referencia:** Roger pide a una IA de imágenes una hoja con **6 vistas rectas** (ortográficas, sin perspectiva, mismo tamaño):
   frente, atrás, perfil derecho, perfil izquierdo, desde arriba y desde abajo, en una cuadrícula de 3 x 2, con **fondo verde de pantalla (#00FF00)**,
   sin sombras ni letreros. Así la silueta se recorta perfecto (el peluche es blanco). El prompt está en la guía (pendientes, «Mejorar los modelos… v313: método nuevo»).
2. `recortar_verde.py hoja.jpg carpeta` saca la silueta de cada vista.
3. `ajustar_bolitas.py` (antes `fit.py`): el animalito se arma con bolitas (elipsoides) y la computadora las mueve y les cambia el tamaño
   hasta que la silueta de frente, de perfil y desde arriba coincida con la referencia (con el conejito: 96 %, 95 % y 94 %).
   Las bolitas del centro (cabeza, cuerpo, pecho, cola) quedan en medio y derechas; las de los lados van en pares iguales; las orejas se ajustan aparte.
   Antes de esto se probó «esculpir» un bloque con las 3 siluetas: coincidía, pero se veía cuadrado; con bolitas se ve de peluche.
4. `a_piezas_js.py`: convierte las bolitas en las piezas del juego (`SPECIES.<animal>.build`), pone el interior rosa de las orejas,
   las plantitas, la naricita, los ojos (`eyes`) y la **costura del centro** (el contorno exacto del corte por la mitad).
5. `fotos_angulos.py prefijo` toma fotos del animalito (con ojitos) desde 7 ángulos; con `BG=#7fb0e6` las saca con fondo de color
   para medir; `encimar.py` pone la silueta de la referencia en rojo encima y dice qué tanto coincide.

Las rutas de los scripts del método anterior están fijas a `/tmp/cj*` (las del día que se hizo); hay que cambiarlas para otro animal.
Los del método actual trabajan en la carpeta donde se corren (salvo `meter_al_juego.py`, que es el ejemplo del conejito).
Necesitan `opencv-python`, `scipy`, `scikit-image`, `pyfqmr` (para dejar menos triángulos), `gcc` (para `pintor_partes.c`) y, para las fotos, Playwright con three.js **r159**.
En las fotos no hay que llamar `startGame()`: los animalitos ya están armados al cargar y así la prueba usa la mitad de memoria.
