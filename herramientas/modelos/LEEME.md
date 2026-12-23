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

### Lo que se aprendió con el osito (#2)

- `mapa_partes.py` ya trae el color del **hocico** (azul clarito, `#80C0FF`) y quita las **rayitas grises y cafés** que salen en las orillas entre dos colores
  (magenta + verde o amarillo + azul se mezclan y dan gris: parecían colita).
- Correcciones del mapa del osito (en el ajuste): en la vista de arriba el cian es pierna (la IA lo pintó mal; lo vio Roger) y el **aro blanco de los ojos** cuenta como ojo.
- La IA dibuja **arriba y abajo** a otro tamaño y menos parejas: su escala sale del tamaño de la cabeza (ancho como de frente, largo como de perfil) y cuentan poco en el ajuste.
- La colita se pide redondita (si no, se estira para alcanzar la vista de arriba y sale como picos).
- La **costura** se pega a la piel que de verdad se dibuja (la de menos triángulos); pegada a la forma ideal quedaba flotando bajo el hocico.
- Las orejitas van un poquito más adelante que lo que da el ajuste, para que su frente clarito no quede tapado por la cabeza.
- Archivos: `ajustar_huesos_osito.py`, `piel_osito.py`, `meter_osito_al_juego.py` (en el juego, el conejito y el osito usan las mismas funciones `pielBase`/`pielParts`), `osito_huesos.json`.

### Lo que se aprendió con el cerdito (#3)

- La IA dibujó los **perfiles más chicos** que el frente: cada vista lleva su propia escala, igualando su alto **sin orejas** con el del frente
  (las orejas pueden verse más altas o más bajas según de dónde se miren). `encima6.py` hace lo mismo si se le da el mapa.
- El mapa pintó solo la **cara de enfrente del hocico** de azul (los lados, de rojo): el ajuste estira la cabeza para cubrirlos. En la piel, el hocico es un
  **cilindrito redondeado acostado** (frente plano, donde van las naricitas) con el tamaño del mapa, y la cabeza se redondea un poquito para que salga.
- Las partes de color chiquitas con forma (hocico, pezuñas) se quedaban sin triángulos al simplificar: ahora les tocan 2.5 veces más.
- La **colita de resorte** no se ajusta con bolitas (en el mapa se ignora): es el resorte de una sola pieza del juego (`G.r`), del tamaño de la mancha gris del perfil
  y pegado atrás a su altura. Las 2 naricitas también van aparte (manchas rosas del mapa).
- **Orejitas dobladas** (Roger, 16 dic): `oreja_cerdito.py` hace cada oreja como una flapita delgada con la base ancha pegada al lado de la cabeza, que sale hacia
  afuera y un poco adelante y se dobla hacia abajo cerca de la punta (mismo truco de la oreja del conejito: la oreja «enderezada» sobre su columnita). Las medidas salen del mapa
  (dónde está la base, la punta, el ancho, dónde y cuánto se dobla) y se prueban rápido con `OREJA_CERDO='{...}'`. El rosa es un óvalo en su cara de adentro.
- **Hocico de dos tonos** (Roger): el contorno del cilindrito va del rosa claro del cuerpo y solo su carita de enfrente (con las naricitas) va de rosa fuerte.
- Archivos: `ajustar_huesos_cerdito.py`, `piel_cerdito.py`, `meter_cerdito_al_juego.py`, `cerdito_huesos.json`, `oreja_cerdito.py`.

### Lo que se aprendió con el gatito (#4)

- **Colores leídos de la foto:** el blanco de la pancita no venía en el mapa; se lee directo de la foto de la IA (pixeles casi blancos, sin los ojos ni las orejas),
  porque la foto y el mapa salen acomodados igual (1 pixel de diferencia). Se pinta «proyectando»: cada punto de la piel toma el color de la vista que mejor lo ve
  y que no esté tapada por otra parte. Para arriba y abajo, la escala sale de la silueta entera sin colita ni orejitas (antes salía del cuerpo y quedaba corrida:
  desde arriba la cabeza tapa el frente del cuerpo).
- **Rayitas (primera forma, ya cambiada; ver «Rayitas dibujadas a propósito»):** proyectar las manchas tal cual salía manchado. Cada mancha café del mapa era un **trazo limpio**
  (centro, dirección, largo y ancho, afilado en las puntas): las del lomo y la colita (de perfil) dan la vuelta por arriba; las de los cachetes solo de lado; las de la frente solo de frente.
- **Colita en S:** la línea del centro de la mancha gris del perfil (con su grosor) se vuelve un tubito que es parte de la misma piel (unido suavecito al cuerpo).
- La nariz (conito rosa) y los bigotes (4 palitos blancos) van aparte, con la misma tela. Sin boca (la IA dibujó una: no se pone).
- **Segunda vuelta (Roger, 16 dic):** orejitas de **triangulito con la punta redondita** (`oreja_gatito.py`: el triángulo del mapa de frente sobre el plano de la oreja del ajuste,
  engordado un poquito para que la punta quede redonda y llegue a donde dice el mapa) con el **frente hundido** (cucharita) y el rosa en el hueco; la base va metida en la cabeza
  (si sobresale, se ve como una tabla plana a un lado de la cabeza). Rayitas con orillas lisas y puntas redondas (campo continuo), **rayitas en las patitas** (de frente, de lado y de atrás),
  la piel más fina para que no se corten (12,000 triángulos al cortar), lo blanco con orillas lisas (la mancha de la foto se suaviza) y los **ojitos un poquito metidos** en la cabeza
  (desde abajo se veían despegados). Se revisa con una foto desde abajo (`9_abajo_frente`).
- Archivos: `ajustar_huesos_gatito.py`, `piel_gatito.py`, `rayas_gatito.py`, `afinar.py`, `meter_gatito_al_juego.py`, `gatito_huesos.json`, `oreja_gatito.py`.

### Lo que se aprendió con la ovejita (#5)

- **Mapa:** el copetito de lana lleva un color nuevo (verde azulado `#008080`, parte 14). `mapa_partes.py` también quita las orillas mezcladas
  (azul + verde da verde azulado y magenta + azul da morado: parecían copete o pata de atrás). En el ajuste, el copete y la lana de la cabeza cuentan como lana.
- Arriba y abajo se acomodan con la silueta entera **sin orejas ni colita** (largo como de perfil, ancho como de frente), igual que en el gatito.
- **Lana de bolitas** (como nube): sobre la lana de una piel lisa se reparten puntos parejito (separados igual, de un lado y en espejo), cada uno es una bolita un poquito
  metida en la piel que se funde suavecito con ella (es la misma piel). La lana se encoge un poquito antes para que las bolitas no la inflen. La **colita** es una bolita
  redonda sin bolitas encima (con bolitas salía como cuernito).
- **Patitas:** cilindritos de fieltro derechitos y la **pezuña** un poquito más ancha, planita y tocando el piso (con bolitas se veían como pelotitas).
  Cada patita entra bien adentro de la lana (hasta pasar dónde empieza la lana arriba de ella) y se angosta hacia arriba, y ahí el color lo gana la lana:
  así no se ve la tapa plana como cortada (Roger, 17 dic; se notaba en las de atrás) y el color oscuro no sube por la pancita.
- **Ojitos:** la carita es redondita y los ojitos (que siempre miran al frente) se hundían: ahora van al ras de la parte más alta de la carita donde caen.
- **Orejitas:** el óvalo del ajuste tal cual, rellenito (aplastado se veía como navajita).
- Colores: lana (1er color), carita/hocico/orejitas/patitas (2o color), pezuñas y naricita (2o color más oscuro; la naricita es el óvalo del mapa). Costura solo en la carita.
- Coincide: frente 91 %, atrás 91 %, perfiles 92 %, arriba 85 %, abajo 83 % (antes 75/75/68/84/83). 1 dibujo por ovejita (antes 2) y 5,836 triángulos (antes 4,576).
- Archivos: `ajustar_huesos_ovejita.py`, `piel_ovejita.py`, `cortes.py` (cortar por colores y quedarse con la mitad), `meter_ovejita_al_juego.py`, `ovejita_huesos.json`.

### Lo que se aprendió con el patito (#6)

- Las piezas de la piel pueden ser de cualquier forma (no solo huesitos ovalados): `piel_patito.py` arma una lista de piezas con su color y qué tan suave se unen.
  **Colita en piquito** y **plumitas del copete** son palitos que se afinan (`cono`); las **patas palmeadas** son un óvalo planito con 3 deditos planitos en abanico;
  las **piernitas** son palitos que entran al cuerpo, más delgaditos en el tobillo. Las piernitas salen casi a la mitad del cuerpo (Roger: estaban muy adelante)
  y la pata palmeada sale hacia adelante desde el tobillo: óvalo planito y 3 deditos en abanico pegados con poca suavidad (si se pegan muy suave, se pierden los deditos).
- Mapa: alitas amarillas (`#FFFF00`), pico azul clarito, copete verde azulado, colita gris, patas cian. Lo rosita que sale en la orilla del pico es mezcla de colores (va con el pico).
- Ojitos: 1.25 veces el tamaño de la mancha negra del mapa (en la foto el ojito saltón incluye su orilla blanca).
- En el lago: el patito nuevo tiene patitas, así que `critterGround` lo hunde 0.07 (por su tamaño) para que la pancita quede en el agua como antes.
- Coincide: frente 92 %, atrás 92 %, perfiles 91 %, arriba 86 %, abajo 90 % (antes 68/70/53/87/85). 1 dibujo (antes 2), 4,126 triángulos (antes 2,112).
- Archivos: `ajustar_huesos_patito.py`, `piel_patito.py`, `meter_patito_al_juego.py`, `patito_huesos.json`.

### Lo que se aprendió con la gaviota (#8)

- No es un animalito de `SPECIES`: son copias (`InstancedMesh`) en `gullInit`/`gullTick`. Por eso: **3 pieles** (camina, vuela, ala) en `GV_PIEL`, cada punto con su color
  (blanco, gris, negro, pico, naranja, ojito, negrito) y los **ojitos saltones dentro de la misma pieza** (domitos con orillita gris; sin ella el blanco del ojito se pierde).
- La que camina trae sus alas dobladas (no se dibujan alas aparte); la que vuela usa el ala abierta (izquierda = derecha en espejo, con los triángulos volteados) que gira
  desde el hombro (`GV_PIEL.hombro`). El origen ahora está en las patitas: caminando va en `terrainH` y gira desde ahí.
- **Hoja volando:** `ala_gaviota.py` saca la silueta del ala abierta (lo que sale del cuerpo en la vista de arriba), su escala sale del ancho de la cabeza de frente.
  El ala es una placa con orillas redondas (más gordita en el hombro) y la puntita negra es un corte derecho un poco chueco.
- **Ligera:** son 150 gaviotas. Se probó de 900 a 6000 triángulos: con menos de ~1,800 la cabeza sale picuda. La línea del centro (donde se pega el espejo) no se simplifica,
  así que la malla de en medio va más gruesa (4,500) y las orillas se refinan una sola vez.
- **Tela nueva = preparar en la carga:** `warmUp` llama `gullInit()` antes de `renderer.compile` (si no, al meterte al mar se preparaba su tela; la prueba v306 lo detecta).
- Vistas: en `vieja.html`/`nueva.html` (armadas aparte con la misma geometría) el perfil derecho se ve desde -x, igual que `fotos6.py`.
- Coincide: frente 94 %, atrás 94 %, perfiles 91 %, arriba 86 %, abajo 86 % (antes 47/46/39/78/78).
- Archivos: `ajustar_huesos_gaviota.py`, `piel_gaviota.py`, `ala_gaviota.py`, `meter_gaviota_al_juego.py`, `gaviota_huesos.json`, `gaviota_ala2d.npz`.

### Lo que se aprendió con Cuco (#9)

- Cuco no es de bolitas: es un **caparazón**, una **panza** y una **piel** (cuello, cabeza, patas, colita). Por eso no se ajustan huesitos con el pintor en C:
  las formas se **miden directo del mapa** (`cuco/medidas.py`, `cuco/formas.py`). El caparazón mide 14 de largo y de ahí sale todo lo demás.
  - **Caparazón:** la orilla vista de arriba, la altura a lo largo (de lado) y la forma de lado a lado (de frente). La orilla de enfrente sube sola sobre el cuello.
  - **Panza:** un óvalo un poco cuadradito, plana abajo y que sube en las orillas. Adelante es más baja para que salga el cuello. Nunca más delgadita que medio (si no, la orilla sale deshilachada).
  - **Cuello y cabeza:** de lado sale lo alto y de arriba lo ancho (cada corte es un óvalo; la cabeza un poco más cuadradita). Adentro del caparazón la base del cuello se abre y llena el hueco bajo la orilla.
  - **Patas:** de frente sale lo ancho y de lado lo largo. Arriba se cierran redonditas bajo la orilla.
- Las piezas se arman con **voxeles** (`cuco/armar_util.py`): se rellena la forma, se le sacan orillas redonditas, se hace la malla y se simplifica.
  El simplificador (`fast_simplification`) usa errores fijos: con piezas grandes y lejos del 0 se detenía antes. Por eso se centra y se achica antes de simplificar.
- **Texturas de IA conservadas (Roger):** cada pieza trae su UV.
  - **Caparazón:** desde la punta, por largo de camino sobre la tela hasta la orilla, así las placas de la orilla no se aplastan. La orilla cae en la orillita amarilla de la imagen de IA (centro en 0.5, 0.528 y radio 0.44). La imagen de siempre se dibuja acomodada igual.
  - **Panza:** la imagen cosida de la panza del disfraz de Tortu, vista desde abajo.
  - **Piel:** una sola imagen de 512 x 1024. Alrededor va el ángulo (la costura queda abajo) y a lo largo el camino desde la punta de la nariz. Arriba queda la cabeza con la mancha roja (su lugar sale de la mancha del mapa vista de lado), en medio el cuello, las patas y la colita, y abajo los pies lisitos y una franjita para las garritas (beige) y el hilo (café).
  - La punta de la nariz va **lisita**, porque ahí se juntan todas las rayitas.
- **La piel se dobla con huesos** (`THREE.SkinnedMesh`): raíz, cuello, cabeza, 4 patas y colita. Cada punto sigue a 2 huesos con su peso.
  Así el cuello se dobla suave al salir del caparazón y en la nuca, y las patas en la cadera. El juego sigue moviendo las mismas partes de antes (`neckP`, `headP`, `legs`, `tail`).
- **Garritas** de la foto (las manchas claritas de las vistas de arriba/abajo y de frente/atrás), no del mapa: 3 por pata. De la foto solo sale **hacia dónde** apunta cada una: la uña va en la orilla del pie (`garra_pos`) y es una **media bolita** clarita. Detrás de cada uña hay un **dedito** acolchado (un óvalo unido al pie). Antes eran conitos largos y quedaban como picos sueltos (Roger).
- **Orilla del caparazón con cordoncito (Roger):** lo que baja por el borde de la orilla también lleva placas. Solo el último tercio de abajo cae en lo amarillo de la imagen (antes toda la orilla quedaba amarilla y rayada).
- **Panza sin estirarse:** se ve desde abajo, pero lo que sube por los lados se «desdobla» hacia afuera en la imagen, así las costuras suben derechitas. Adelante solo baja donde sale el cuello y a los lados sube hasta la orilla (si no, queda una repisa plana).
- **Colita unida:** su base se hace gordita adentro de la panza y bajo la orilla (antes la colita salía suelta, plana y con la base cortada). Las patas llevan menos rayitas: la imagen da media vuelta alrededor de la pata.
- **Sonrisa:** un hilito (tubo delgado) pegado a la cara, con las puntas hacia arriba, igual que en la foto. También lleva **2 naricitas**. Los ojitos que parpadean son los de antes.
- Coincide (silueta): frente 98 %, atrás 98 %, perfiles 96–97 %, arriba 93 %, abajo 93 % (antes 89/89/89/89/93/93). 9 dibujos (antes 21) y ~11,700 triángulos (antes ~5,900).
- `cerca_cuco.py` saca fotos de cerca (patas, uñas, orilla, colita) con `VISTAS='[[nombre, código, [az, alto, distancia, [x,y,z]]], …]'` e `IA=1` para «Peluche mejorado».
- Los scripts están en `cuco/` y se corren en `/tmp/cuco`, con `ref.jpg`, `mapa.jpg`, `seg/` (de `mapa_partes.py`) y `tex/` (las 4 imágenes de IA).
  El orden es `armar.py`, luego `piel.py` y luego `meter_cuco_al_juego.py juego.html`. Los huesos se guardan en `cuco_huesos.json`.

### Lo que se aprendió con el venado (#10)

- **Colores nuevos del mapa:** cuernitos verde olivo (`#808000`, parte 15) y manchitas azul marino (`#000080`, parte 16).
  Rojo + verde mezclados dan verde olivo y magenta + blanco dan rosita, así que `mapa_partes.py` quita esas rayitas delgadas de las orillas (cuerno y nariz).
- **Ajuste:** `ajustar_huesos_venado.py`, con 14 huesos: cabeza, hocico, oreja, cuello, pecho, panza, cadera, muslo y pata de adelante, anca y pata de atrás, 2 pezuñas y colita.
  Lo crema y las manchitas cuentan como cuerpo, y los cuernitos no se ajustan con bolitas. Las patas pueden ser largas y delgaditas (hasta 6 veces más largas que anchas).
- **Piel:** `piel_venado.py`.
  - Las patas son palitos que se afinan, y la de atrás dobla en el corvejón. Las pezuñas son cilindritos con orilla redonda que tocan el piso.
  - Las orejas son la hojita del ajuste con el frente hundido (cucharita) y un óvalo rosita.
  - Los **cuernitos** salen del **esqueleto** de la mancha verde olivo de frente: cada camino del esqueleto, de la base a cada punta, es un tubito con el grueso del dibujo. Lo de atrás o adelante sale de la vista de lado.
  - Lo crema se pinta desde cada vista con la mancha naranja del mapa suavizada, como lo blanco del gatito.
  - Las **manchitas** son circulitos sobre la piel, uno por manchita del mapa (de lado y de arriba, sin repetir la misma). Cada una lleva su tamaño.
- **Ojitos a los lados:** el juego acomoda el ojito saltón buscando la tela (`gFit`). Para un animal de hocico largo el lugar sale de la vista de lado, pegado a la tela del lado, y la dirección es la de la tela ahí, un poco hacia el frente.
  `FORA_EYE` ahora puede traer esa dirección (5.º dato).
- **Cuidado: triangulitos sin área.** Al empacar las posiciones algunos triangulitos quedan sin área. `gFit` saca entonces un número inválido y el ojito cae en el último triángulo que revisa (en el venado, junto a la nariz).
  `piel_venado.py` los quita ya empacados. Las pieles de antes también traen algunos, pero ahí el ojito se queda en su lugar de siempre (la búsqueda no pasa la última revisión).
- En el juego: `VN_PIEL` y `forDeerParts()` arman la piel (un color por punto y su costura), y se junta con `desMerge` y la misma tela `DES_FVC` de los animalitos del bosque.
  Sale con ~9,700 triángulos (antes ~10,400).
- Coincide: frente 91 %, atrás 91 %, perfiles 88 %, arriba 90 %, abajo 87 % (antes 64/65/72/72/69/71).
- Archivos: `ajustar_huesos_venado.py`, `piel_venado.py`, `meter_venado_al_juego.py juego.html out/piel.json 0.882` (el último número es lo alto de la cabeza en el ajuste) y `venado_huesos.json`.

### Lo que se aprendió con el conejo del bosque (#11)

- **Ajuste:** `ajustar_huesos_conejo_bosque.py`, con 11 huesos: cabeza, cachete, hocico, oreja, pecho, panza, cadera, pata de adelante, anca, pie de atrás y colita.
  Las almohaditas (café) cuentan como pie de atrás. Las orejas pueden ser muy largas (hasta 12 veces más largas que anchas).
- **Piel:** `piel_conejo_bosque.py` (hecho a partir de `piel_venado.py`, sin cuernitos, manchitas ni pezuñas).
  - **Orejas en diagonal:** el ajuste las dejaba gorditas porque se ven anchas de frente y de lado. Se vuelven una hoja delgada girada:
    de frente mide lo que medía de ancho y de lado lo que medía de fondo. Así lo rosita se ve desde las dos vistas, como la foto.
  - Las patitas de adelante son una columna derechita con una manita al piso (de lado ya no van inclinadas).
  - La naricita se pone un poquito delante del hocico para que asome (si no, queda adentro y no sale).
  - **Lo crema** (pechito) se pinta proyectado derechito desde la vista de frente, y la pancita desde la de abajo.
    Se va angostando donde la tela da vuelta, no toca lo que mira hacia arriba ni pasa de cierto ancho (en los hombritos salían piquitos).
    Las patitas de adelante no llevan crema. Las islitas crema sueltas se quitan.
  - Las almohaditas rosas salen del mapa visto desde abajo.
  - Costura solo de la coronilla hacia atrás (en la carita no se ve en la foto).
- **Ojitos:** de lado quedaban muy atrás y de frente muy adelante, así que van a la mitad, pegados a la tela.
  En el mapa solo viene lo negro, así que el ojito saltón (con su blanco) se hace 1.7 veces más grande.
- En el juego: `CB_PIEL` y `forBunnyParts()`, igual que el venado (`desMerge` y la tela `DES_FVC`).
  Con 4500 triángulos de meta se ve igual que con 6000: sale con 6,242 contando la costura (antes 4,032).
- Coincide: frente 95 %, atrás 95 %, perfiles 93 %, arriba 85 %, abajo 85 % (antes 63/62/65/65/88/83).
- Archivos: `ajustar_huesos_conejo_bosque.py`, `piel_conejo_bosque.py huesos.json 4500 20000`,
  `meter_conejo_bosque_al_juego.py juego.html out/piel.json 0.759` (lo alto de la cabeza en el ajuste) y `conejo_bosque_huesos.json`.

### Lo que se aprendió con la ardilla (#12)

- **Ajuste:** `ajustar_huesos_ardilla.py`, con 10 huesos: cabeza, cachete, hocico, oreja, cadera, panza y pecho (parados, de abajo hacia arriba: va sentadita), brazo, anca y pie de atrás.
  La cola (gris y su puntita azul marino) y la bellota (verde olivo) no se ajustan con bolitas: cuentan como «no importa».
  De frente los pies tampoco cuentan (la IA los dibujó con la planta hacia adelante y Roger los escogió planos).
- **Centro de cada vista:** de frente la IA puso la cola de un lado. El centro se saca sin la cola, la bellota ni los pies, igual en el ajuste y en la piel
  (si no, todo se recorre y los ojitos y la pancita quedan chuecos).
- **Piel:** `piel_ardilla.py` (hecho a partir de `piel_conejo_bosque.py`).
  - **Cola en S:** el esqueleto del dibujo de la cola visto de lado (de lo más bajo a lo más lejos), suavizado, con su grueso (×1.15, esponjadita)
    y de atrás qué tan ancha es. Son muchos palitos que se afinan, juntos en una sola pieza.
  - **Puntita de la cola:** se mide qué tan lejos de la base está cada punto, siguiendo la cola. Desde donde empieza lo azul marino es crema:
    queda un corte parejito como anillo (pintado desde la vista de lado salían manchitas).
  - **Orejitas en pico:** la hoja diagonal del conejo que se afina hacia arriba, con un mechoncito de 3 piquitos en la punta.
  - **Bellota:** de frente sale su ancho y alto, de lado qué tan adelante va. Es una bolita alargada clara, un gorrito café oscuro y un palito.
  - **Pancita:** de frente y de abajo. Lo que está detrás de la bellota también cuenta como pancita (si no, quedaba una rayita como sonrisa).
    Lo de abajo solo en la pancita, de la mitad hacia adelante (debajo de la nuca salía una rayita crema).
  - **Plantas crema:** lo que mira hacia el piso en los pies (el mapa de abajo traía los pies abiertos hacia los lados).
- En el juego: `AR_PIEL` y `forSquirrelParts()`, igual que el venado y el conejo. Un poco más grande que la de antes (la de antes se veía grande por su cola larga).
  Con 3500 triángulos de meta se ve igual que con 4500: sale con 5,682 contando la costura (antes 3,534).
- Coincide: frente 70 %, atrás 88 %, perfiles 84 %, arriba 82 %, abajo 73 % (antes 40/47/47/47/57/57).
- Archivos: `ajustar_huesos_ardilla.py`, `piel_ardilla.py huesos.json 3500 20000`,
  `meter_ardilla_al_juego.py juego.html out/piel.json 0.874` (lo alto de la cabeza en el ajuste) y `ardilla_huesos.json`.

### Lo que se aprendió con el búho (#13)

- **Ajuste:** `ajustar_huesos_buho.py`, con 9 huesos: cabeza, pico, oreja, cadera, panza y pecho (parados: va paradito), ala, pie y cola.
  El círculo de la carita (verde azulado) cuenta como cabeza y las plumitas (azul marino) como cuerpo.
- **Piel:** `piel_buho.py` (hecho a partir de `piel_ardilla.py`).
  - La cabeza se junta con el cuerpo con poca suavidad (0.05): queda un pliegue como las dos piezas de fieltro de la foto. Abajo el cuerpo es más anchito (huevo).
  - Piquito: un conito que sale de la carita y baja hacia adelante. Orejitas: hojita que se afina hacia arriba, sin hueco.
  - Alas planitas (el ajuste las deja gruesas), patitas con 3 deditos y cola de abanico cortita con 3 plumitas.
  - **Carita:** lo verde azulado de frente (con los ojitos adentro), solo en la cabeza y sin el piquito.
  - **Plumitas en V:** cada V azul marino del mapa de frente se pinta encima de la pancita. En las orillas entre colores el mapa trae
    puntitos azul marino sueltos: solo cuentan las manchas grandes, cerca del centro y arriba del piso.
  - La pancita de frente puede mirar bastante hacia arriba (si no, no llegaba hasta la carita y se comía las 3 V de arriba).
    Lo de la vista de abajo solo adelante (de lado salía un pedacito crema junto a la cola).
- **Ojitos:** van de frente en la carita (rayo desde el frente) y lo negro del mapa ya es todo el ojito saltón.
- En el juego: `BU_PIEL` y `forOwlParts()`, igual que los otros del bosque. Con 3500 triángulos de meta: 6,068 contando la costura (antes 7,875).
- Coincide: frente 87 %, atrás 86 %, perfiles 92 %, arriba 86 %, abajo 84 % (antes 74/75/65/66/73/73).
- Archivos: `ajustar_huesos_buho.py`, `piel_buho.py huesos.json 3500 20000`,
  `meter_buho_al_juego.py juego.html out/piel.json 0.967` (lo alto de la cabeza en el ajuste) y `buho_huesos.json`.

### Lo que se aprendió con el peluchito hongo (#14)

- **Ajuste:** `ajustar_huesos_hongo.py`, con 7 huesos: sombrero, laminitas, cadera, panza y pecho (parados), brazo y pie.
- **Piel en 3 piezas:** `piel_hongo.py` tiene una función `pieza()` que hace todo el camino (cubitos, mitad, colores, orillas, espejo, empacado)
  para cada pieza por separado. Así se pueden armar animalitos que el juego mueve en partes.
  - **Cuerpo:** huevo con patitas, cortado justo debajo del sombrero (no se asoma por arriba). Cachetitos dibujados a propósito (uno por cachete del mapa).
  - **Bracito:** cuelga desde el hombro. El ajuste da el largo y hacia dónde apunta, y el juego usa ese hombro y ese ángulo
    (un poco más caído que el ajuste: de frente la punta salía de la silueta). Al saludar sube hasta un poquito arriba del hombro (si sube más se mete al sombrero).
  - **Sombrero:** sale de **girar la silueta** del mapa de frente y de lado (medio ancho en cada altura), más las laminitas del ajuste por abajo.
    No usa espejo, así los **puntitos** quedan donde la IA los puso: cada puntito del mapa (sobre todo de la vista de arriba) se vuelve un circulito
    sobre la tela, con un rayo desde esa vista; los repetidos se quitan. Lo de arriba va **blanco** porque el juego lo pinta del color de cada hongo,
    y los puntitos y las laminitas van en otra pieza que no cambia de color.
  - **Costuras en 3D:** cada costura es el corte de la tela con un plano (x=0, o z=0 para la cruz del sombrero), **pegada a la tela ya ligera**
    (si no, flota donde la tela tiene caritas planas).
- **Ligerito:** en la meseta hay hasta 87 y se ven unos 12 a la vez. Con la meta de 600 triángulos sale ~3,200 por hongo contando todo (antes ~1,100).
- En el juego: `HG_PIEL`, `mfPiel()` y `MFK` (ojitos, hombro y ángulo del bracito, cuánto baja el sombrero al esconderse y cuánto sube el bracito al saludar).
- Coincide: frente 91 %, atrás 91 %, perfiles 92 %, arriba 97 %, abajo 94 % (antes 81/80/83/82/91/95).
- Archivos: `ajustar_huesos_hongo.py`, `piel_hongo.py huesos.json 600 8000`, `meter_hongo_al_juego.py juego.html out/piel.json` y `hongo_huesos.json`.

### Lo que se aprendió con el camello (#15)

- **Ajuste:** `ajustar_huesos_camello.py`, solo con 7 huesos: cabeza, hocico, oreja, cadera, panza, pecho y joroba.
  El cuello, las patas, la cola, la silla y las mantitas «no importan» en el ajuste: salen directo del dibujo del mapa en `piel_camello.py`.
- **Piel:** `piel_camello.py` (las piezas, como el hongo).
  - **Cuello y colita:** el caminito por en medio del dibujo visto de lado (de punta a punta), con su grueso. El cuello es tan ancho como de frente justo abajo de la cabeza.
    La borla de la colita es lo que sigue después de donde empieza lo azul marino, a lo largo de la cola.
  - **Silla:** la rosca es una caja redondita delgada (con el tamaño de lo naranja de frente y de lado) con una pancita amarilla inflada arriba.
    Como lo de la silla no contaba en el ajuste, la joroba quedaba bajita: se agrega un relleno de joroba que llega hasta la silla.
  - **Mantitas:** lo café de lado da la forma, y de frente qué tan afuera cuelga en cada altura: así caen lisitas por el lado
    (pegadas a la tela de la joroba se veían dobladas).
  - **Patas:** renglón por renglón, el centro y el ancho de la pata de frente (o de atrás) y de lado hacen un óvalo; todos juntos son la pata.
    Arriba, donde se junta con el cuerpo, el dibujo se adelgaza: la pata sigue derechita hacia adentro desde donde todavía tiene su ancho.
    La planta (lo que mira al piso) va más oscurita. El juego pone cada pata en su cadera y las de la izquierda son las de la derecha en espejo.
  - **Pechito clarito:** lo verde azulado de frente, solo en lo que mira al frente y no hacia arriba (de lado el cuello va del color del cuerpo, como la foto).
- La silla queda a la misma altura de antes (`DES_SEAT`, 2.55): el tamaño del camello se calcula con lo de arriba de la silla.
- En el juego: `CM_PIEL`, `CM_EYE` y `desCamelMesh()`. 15,300 triángulos (antes 4,000), los mismos 5 dibujos.
- Coincide: frente 95 %, atrás 96 %, perfiles 92 %, arriba y abajo 93 % (antes 91/91/89/89/97/97).
- Archivos: `ajustar_huesos_camello.py`, `piel_camello.py huesos.json 7000 24000`, `meter_camello_al_juego.py juego.html out/piel.json` y `camello_huesos.json`.

### Lo que se aprendió con el fénec (#16)

- **Ajuste:** `ajustar_huesos_fenec.py` (del conejo del bosque), con 11 huesos: cabeza, cachete, hocico, oreja, pecho, panza, cadera,
  pata de adelante, anca, pie de adelante y pie de atrás. La cola no se ajusta (de frente la IA la puso de un lado): el centro de cada vista se saca sin ella.
- **Piel:** `piel_fenec.py` (de `piel_ardilla.py`): orejotas como hoja en diagonal con el frente hundido, cola esponjada del esqueleto de lado
  (empieza en lo más adelante, junto al cuerpo) con la puntita crema por largo, cachetes crema con el hocico, plantitas en lo que mira al piso.
- **Animalitos del desierto:** `DESA_EYE` ahora puede traer hacia dónde miran los ojitos (6.º dato), como `FORA_EYE` en el bosque.
- En el juego: `FN_PIEL` y `desFennecParts()` en `desAnimalGeo` (misma tela `DES_FVC`). 6,656 triángulos (antes 1,580).
- Coincide: frente 89 %, atrás 92 %, perfiles 88–89 %, arriba 81 %, abajo 78 % (antes 60/61/49/49/60/60).
- Archivos: `ajustar_huesos_fenec.py`, `piel_fenec.py huesos.json 5000 24000`, `meter_fenec_al_juego.py juego.html out/piel.json 0.803` y `fenec_huesos.json`.

### Lo que se aprendió con la liebre (#17)

- **Ajuste:** `ajustar_huesos_liebre.py` (del fénec). Las puntitas de las orejas (azul marino) no se ajustan, y cada vista se mide con los percentiles 1 y 99 (en este mapa salían puntitos sueltos que movían el arranque).
- **Piel:** `piel_liebre.py` (de `piel_conejo_bosque.py`): puntita oscura de la oreja por largo, medida en el mapa de frente solo en lo de arriba y con tope de 0.22 (el mapa la pintaba más larga que la foto). Los ojitos ya no miran hacia arriba aunque la tela ahí dé vuelta hacia la coronilla.
- **Ojitos:** de lado se usa solo la mancha negra más grande (en el mapa había puntitos negros sueltos en las orejas que subían el ojito y lo echaban para atrás). Van más grandes (2.2 veces lo negro) y miran más al frente.
- **Patitas (Roger: se veían fundidas):** el ajuste ponía `pie_del` como un pie largo en diagonal que unía la manita con el pie de atrás. Ahora los pies salen de medir la foto (pie de atrás de z -0.20 a 0.10 por fuera, manita de 0.15 a 0.25 por dentro) y las patitas de adelante van **al final de la lista con poquita unión** (0.028 y 0.018), así no se funden con las ancas ni con los pies de atrás. Ojo: la unión suave va en orden, una pieza con unión grande se pega con todo lo que ya está.
- En el juego: `LB_PIEL` y `desHareParts()` en `desAnimalGeo` (misma tela `DES_FVC`). 6,898 triángulos (antes 4,820).
- Coincide: frente 93 %, atrás 94 %, perfiles 82 %, arriba 84 %, abajo 84 %.
- Archivos: `ajustar_huesos_liebre.py`, `piel_liebre.py huesos.json 5000 24000`, `meter_liebre_al_juego.py juego.html out/piel.json 0.666` y `liebre_huesos.json`.

### Lo que se aprendió con la lagartija (#18)

- **Fondo magenta para los animalitos verdes:** la hoja de referencia se pide con fondo magenta (#FF00FF) y el mapa con el verde de siempre. `encima6.py` lee ese fondo con `FONDO=magenta` (y las fotos del modelo se sacan con fondo magenta).
- **Sin ajuste de huesos:** es larga y bajita, así que `piel_lagartija.py` arma la piel directo del mapa. El cuerpo, la cabeza y la cola van **por rebanadas** (de lado sale el alto de cada rebanada y desde arriba el ancho, con forma redondita). Las **patitas** (Roger: lo que coincidía en las 3 vistas salía como tablitas con dobleces) son **tubitos** hombro → codo → muñeca: en el mapa visto desde arriba, el hombro es lo de la patita más pegado al cuerpo, la muñeca donde toca el piecito y el codo lo más lejos de la línea entre los dos. Alto: hombro a media rebanada, codo al 72 % y la muñeca en el piso. La **manita** es una palma aplanada (en lo más ancho del piecito, un poco más chica) y **cada dedito** un tubito aplanado hasta su puntita (las puntas de la orilla del piecito: `find_peaks` de la distancia a la palma, salen 4). Las patitas van en su propio color (el mismo verde) para darles más triangulitos.
- **Pancita:** lo de abajo de la orilla clarita que se ve de lado (derechita a lo largo) y todo lo que mira al piso. Así de frente no hace curva de sonrisa.
- **Manchitas:** círculos donde el mapa trae lo azul marino, desde arriba y de lado. Si una de lado queda a menos de 1.7 radios de una de arriba, es la misma (si no, se juntan en una mancha grande).
- Guarda `out/huesos.json` (columna y hombro, codo, muñeca y palma de cada patita) para animarla después: `lagartija_huesos.json`.
- En el juego: `LZ_PIEL` y `desLizardParts()` en `desAnimalGeo` (misma tela `DES_FVC`). 10,418 triángulos (antes 4,548).
- Coincide: frente 77 %, atrás 68 % (de atrás la IA la dibujó un poco desde arriba), perfiles 88 %, arriba 91 %, abajo 90 %.
- Archivos: `piel_lagartija.py 5500 30000` (en la carpeta con `seg/`), `meter_lagartija_al_juego.py juego.html out/piel.json` y `lagartija_huesos.json`.

### Lo que se aprendió con la serpiente (#19)

- **Sin espejo:** la S no es igual de los dos lados, así que `piel_serpiente.py` arma la piel entera (sin `mitad`). Desde arriba sale el centro y el ancho de cada renglón (el ancho de verdad se corrige con lo inclinado de la S) y de lado el alto. La piel son bolitas aplanadas a lo largo de la S (en la nariz y la colita se aplanan para no pasarse).
- **Rombos:** cada mancha azul marino de arriba (sin los pedacitos de la orilla, que son el lado de un rombo que da vuelta), con su largo a lo largo de la S y su ancho de lado a lado, proyectados desde arriba solo en el lomo. Orillita crema de 0.007.
- La cabeza se corre a x=0 al final (con lo que miden los dos lados a la altura de los ojitos) para que los ojitos queden iguales. La costura va en 3D (x, y, z).
- **Lengüita:** `lengua` en la piel dice dónde va (abajo de la puntita del hocico). En el juego `desTongueGeo()` y el ritmo en el bucle de los animalitos del desierto (`A.tg`, `A.tt`).
- En el juego: `SN_PIEL` y `desSnakeParts()`. 9,793 triángulos (antes 2,004). Coincide: frente 76 %, atrás 74 % (la IA la dibujó enroscada), perfiles 85–93 %, arriba 94 %, abajo 95 %.
- Archivos: `piel_serpiente.py 4000 24000`, `meter_serpiente_al_juego.py juego.html out/piel.json` y `serpiente_huesos.json` (la columna, para ondularla después).

### Lo que se aprendió con el escorpión (#20)

- **Cada parte de la vista donde mejor se ve** (`piel_escorpion.py`): cuerpo y cabeza por rebanadas (de lado y desde arriba), la **cola y el aguijón de lado** y las **patitas, bracitos y pinzas desde arriba**.
- **Bolitas a lo largo del centro** (`medial_axis`): cada punto del centro de una mancha lleva una bolita tan grande como lo gordita que es la mancha ahí. Así una silueta plana sale redondita (la cola, el aguijón, las patitas, las pinzas aplanaditas). En la cola, donde el mapa marca una costura la bolita es un poquito más chica: bolitas infladas en fila.
- **Limpiar el mapa:** las costuras azul marino de patitas y cola y los puntitos negros sueltos se van con lo de al lado. Solo quedan las rayitas del lomo (azul marino junto al cuerpo) y los dos ojitos.
- Altura: patitas del hombro (un poco abajo de media rebanada) a la rodilla (un poquito más arriba) y de ahí al piso. Bracitos y pinzas con la altura de lado. Rayitas: las que cruzan el cuerpo de lado.
- En el juego: `ES_PIEL` y `desScorpionParts()`. 11,344 triángulos (antes 8,140). Coincide: frente 80 %, atrás 82 %, perfiles 85 %, arriba 91 %, abajo 79 %.
- Archivos: `piel_escorpion.py 6000 30000`, `meter_escorpion_al_juego.py juego.html out/piel.json` y `escorpion_huesos.json` (el centro de la cola).

### Lo que se aprendió con la tortuguita (#21)

- `piel_tortuga.py`: el **caparazón** por rebanadas a lo largo, y la **forma de domo** de cada rebanada sale de la vista de atrás (qué tan ancho es a cada altura, sin cabeza ni patas). Cabeza y cuello por rebanadas aparte (el cuello entra poquito bajo el caparazón, si no se asomaba en el lomo). Patas (Roger: se veían rectas y se salían por encima del caparazón): salen de abajo de la orillita (lo de abajo de lo verde azulado de lado), metidas hacia adentro, con un codito hacia afuera y el pie anchito y aplanado. Colita con bolitas a lo largo de su centro.
- **Placas:** lo azul marino visto desde arriba, con la orilla lisita, un poquito más chico para que la costura clarita quede ancha, y solo arriba de la orillita.
- **Orilla entre caparazón y piel:** sale de qué tan cerca está cada parte (no de cuál es la más cercana): así no quedan islitas.
- **Triangulitos:** las patas son tubos lisos y con pocos triangulitos quedaban caras planas grandotas (se veían grises). La piel lleva más (×2.4).
- Es grande (de la nariz a la colita 2.45), así que el volumen va con cubitos de 0.012.
- En el juego: `TT_PIEL` y `desTortoiseParts()`. 14,608 triángulos (antes 9,664). Coincide: frente 93 %, atrás 93 %, perfiles 95 %, arriba 95 %, abajo 94 %.
- Archivos: `piel_tortuga.py 5000 30000`, `meter_tortuga_al_juego.py juego.html out/piel.json` y `tortuga_huesos.json` (las patas).

### Lo que se aprendió con el halcón (#22)

- **Hoja volando** (alas abiertas). `piel_halcon.py` hace 2 pieles: el **cuerpo** (por rebanadas, con pico, cola de abanico y patitas como bolitas a lo largo de su centro) y el **ala** (la silueta del ala derecha vista desde arriba, inflada y aplanadita, a la altura que tiene de frente). El juego pone el ala dos veces (una en espejo) en su raíz `pv` y la hace girar ahí al aletear.
- **Ancho del cuerpo desde arriba:** solo el tramo pegado al centro (en las puntas de las alas el mapa trae orillitas negras sueltas que lo ensanchaban de punta a punta).
- **Cabeza blanca:** en el lomo manda la vista de arriba, de lado y de frente lo demás (con ojitos y pico contados como cabeza, si no quedaban manchitas cafés). De frente solo cuenta adelante del babero.
- **Alto del ala de frente:** sin lo pegadito al cuerpo (ahí se encima la cola).
- El cuerpo se baja para que su centro quede en y=0 (el juego pone la altura de vuelo).
- **Arreglo (Roger: abertura en el cuello y en la raíz del ala, orilla de color dispareja):** la **cabeza es una bolita aparte** (con su tamaño de lado, de arriba y de frente) unida suavecito al cuerpo, y el cuerpo por rebanadas ya no cuenta la cabeza (salía cuadradita con escalón). El **ala** repite las bolitas de su raíz hacia adentro y termina redondita (entra bien al cuerpo aunque aletee). **Colores con una sola orilla lisita:** toda la bolita de la cabeza es blanca (la orilla queda en la nuca), de lado la cabeza y el babero con la orilla suavizada, de frente los piquitos del babero solo en el pecho, la pancita abajo de una línea derechita (no de las normales) y las **islitas de color de menos de 60 triangulitos** toman el color de alrededor (`sin_islitas`). La altura de frente se alinea con la coronilla de lado.
- En el juego: `HK_PIEL` (con `ala`), `desHawkParts()`, `desAnimalWing()` y `desPielVC()` (arma una piel con su color por punto). 8,462 triángulos el cuerpo y 2,888 cada ala (antes 984 el cuerpo).
- Archivos: `piel_halcon.py 6000 24000`, `meter_halcon_al_juego.py juego.html out/piel.json` y `halcon_huesos.json` (la raíz del ala).

### Lo que se aprendió con el tucán (#23)

- `piel_tucan.py` sale de `piel_halcon.py` (cuerpo + ala aparte). **Ligerito** (son 25): afinar una sola vez y menos triangulitos (3,954 el cuerpo, 960 cada ala).
- **Pico:** bolitas a lo largo de su centro de lado, aplanadas de lado a lado según lo ancho que se ve desde arriba. Cabeza y pico con la **mancha más grande** del mapa (traía puntitos sueltos que los hacían enormes).
- **Cuerpo:** aquí no se corta en la cabeza (el pecho va debajo de ella, si se corta queda una cara plana). Las patitas recogidas van **pegaditas a la pancita** (no a la altura del mapa, salían flotando).
- **Babero:** solo con la vista de lado, sin huequitos, un poquito por fuera de la silueta y hasta el pico por abajo. Mezclar vistas o usar las normales dejaba **rayitas negras** dentro del amarillo (y una abajo del pico parecía boquita). La rayita roja sale de lo rosa del mapa. Islitas de menos de 120 triangulitos fuera.
- En el juego: `TC_PIEL`, `jiTucanGeo()` y `jiTucanAla()` en la isla (los 25 tucanes). Las alas van en su raíz `pv` dentro de su grupo (`wl`), que es lo que aletea.
- Archivos: `piel_tucan.py 2400 12000`, `meter_tucan_al_juego.py juego.html out/piel.json` y `tucan_huesos.json`.

### Lo que se aprendió con el monito (#24)

- `piel_mono.py` (nuevo, sin huesos): cada parte sale **rebanada por rebanada de abajo hacia arriba**, con el ancho de frente y el fondo de lado (cabeza, hocico, orejitas, cuerpo, bracitos con su manita y piernitas). Las puntas de cada parte se cierran como **media bolita** (si no, quedaban cortadas planas).
- Las partes del **centro** (cabeza, hocico, cuerpo) se miden de frente solo del centro a la orilla y van centradas en x=0. Si se hacen como las de los lados y luego en espejo, salen **dos bolitas** con una rayita en medio.
- **Lo azul marino del mapa** son orillitas entre dos colores: toman el color de junto. Si se vuelven fondo, cortan el cuerpo en la orilla de la pancita (salía angostito).
- De frente los bracitos tapan las orillas del cuerpo: **lo ancho del cuerpo sale de la vista de arriba** (1.1 veces la cabeza).
- **Pies:** un frijolito ovalado con la planta plana (por rebanadas salían con piquitos). La piernita termina dentro del pie.
- **Colita:** bolitas por su centro, de lado. Se sube lo justo para que no se asome entre los pies de frente; la raíz se queda pegada.
- **Manitas:** todo lo que está debajo de lo verde olivo es manita (si no, quedaba una puntita café abajo).
- En el juego: `MN_PIEL` y `jiMonoGeo()` (los monitos de los árboles y los de la selva). Archivos: `piel_mono.py 5600 18000`, `meter_mono_al_juego.py juego.html out/piel.json` y `mono_huesos.json`.

### Lo que se aprendió con la ranita (#25)

- **Mapa con fondo magenta** (la ranita es verde): antes de `mapa_partes.py` el magenta se cambia por verde (`mapa_verde.png`). Lo azul clarito que no tiene su ojito cerca son orillas mezcladas de los pies: toma el color de junto.
- `piel_rana.py` (nuevo): el cuerpo **por rebanadas de atrás hacia adelante** (alto de lado y ancho de arriba, como el tucán). Abajo, el muslo y la patita tapan la pancita: donde la tapa la patita se rellena entre lo que sí se ve. Si la pancita se baja al piso en todo el largo, el frente queda como pared.
- Desde arriba **las bolitas de los ojos cuentan en lo ancho** de la cabeza (si no, entre ellas quedaba una zanja). Cada bolita es un óvalo con otro óvalo debajo que baja suavecito a la cabeza (si no, quedaba una rendija como boquita).
- **Muslo:** óvalo con lo ancho de arriba (de frente casi no se ve), más la **espinilla acostada** en el piso que lo une con la pata palmeada. **Manitas y patas palmeadas:** bolitas aplanadas por el centro de su forma desde abajo (así salen los 4 deditos), suavizadas.
- **Pancita:** la de frente, la de lado y la de abajo **juntas** (cambiando de una vista a otra quedaban rayitas verdes). **Manchitas:** cada mancha de arriba, de atrás y de lado se vuelve un punto en la piel, y las que caen juntas son la misma (si no, salían manchitas dobles como cacahuate).
- En el juego: `RN_PIEL` y `jiRanaGeo()`. Archivos: `piel_rana.py 6000 20000`, `meter_rana_al_juego.py juego.html out/piel.json` y `rana_huesos.json`.

### Lo que se aprendió con el pingüino (#26)

- `piel_pinguino.py` (nuevo): el cuerpo por rebanadas como el monito (de frente solo el tramo pegado al centro: las aletas van aparte). El **pico es un óvalo** (por rebanadas le quedaba una colita abajo, como boquita). Las **patitas** salen de la vista de abajo (con sus 3 deditos) y se recorren hacia adelante hasta donde llegan de lado.
- **Aleta:** paleta plana con la forma de la vista de lado (bolitas por su centro, aplanadas), alargada lo que la acorta estar abierta, y girada lo que se abre de frente (26°). Su rejilla necesita **orilla de sobra** (si la aleta la tocaba, quedaba abierta y de atrás se veía hueca), y con muy poquitos triangulitos se le abre la orillita: el script avisa si quedó cerrada.
- Lo que se pega con `desMerge` lleva sus uv: las **plumitas de «Peluche mejorado» las necesitan** (por eso la aleta también pasa por `desMerge`).
- En el juego: `PG_PIEL`, `PG_ALA`, `wiPingGeo()` y `wiPingAla()`. Las aletas aletean **hacia afuera** (`rotation.z` del lado de cada una). Archivos: `piel_pinguino.py 3000 14000`, `meter_pinguino_al_juego.py juego.html out/piel.json` y `pinguino_huesos.json`.

### Lo que se aprendió con el delfín (#27)

- `piel_delfin.py` (nuevo): el cuerpo con el hocico **por rebanadas a lo largo** (de lado arriba y abajo, de arriba el ancho, sin los ojitos: desde arriba salen del cuerpo y le hacían un bulto). Donde la aletita tapa la pancita de lado, la pancita se rellena. Las aletas son **bolitas aplanadas** por el centro de su forma: la de arriba de lado; las aletitas y la cola de arriba.
- **Las hojas no siempre coinciden en lo alto:** de frente la aletita quedaba más abajo que la pancita. De frente solo se usa su inclinación; la raíz se mete un poquito al costado del cuerpo (si no, la aletita quedaba suelta).
- **De frente lo ancho se mide con la escala de arriba** (el cuerpo mide lo mismo de ancho en las dos).
- **Pancita sin sonrisa:** empieza atrás y abajo de los ojos (de frente hacía una medialuna debajo del hocico) y termina en puntita antes de la cola (de atrás se veía una rayita curva).
- **Los del mar son distintos:** su figura va en `UWA.G` con colores **en lineal** (como `hexLin`), su atributo `aw` y sin uv (`uvBox` les pone las suyas). Los ojitos van en la tabla `EY` (no se pegan solos a la piel): para las fotos, `googlyEyes(..., {fit:false})`, si no, uno se iba a la punta del hocico.
- En el juego: `DL_PIEL` y `uwDelfinGeo()`. Archivos: `piel_delfin.py 4000 16000`, `meter_delfin_al_juego.py juego.html out/piel.json` y `delfin_huesos.json`.

### Lo que se aprendió con la ballena (#28)

- `piel_ballena.py` sale de `piel_delfin.py` (mismo método). Las **aletas largas** llegan lejos: la rejilla se hace del ancho que mide desde arriba (si no, quedaban cortadas en cuadrito).
- **Aletas que aletean:** van con sus propios colores (2 arriba y 3 abajo, clarito). En el juego, `uwBallenaGeo()` lee esos colores y les pone peso 1 en `aw` (el juego las mueve con ese peso).
- La inclinación de las aletas es un punto medio: de frente bajan poquito y de lado cuelgan mucho (las hojas no coinciden).
- **Uniones (Roger):** la cola lleva un **tronquito** (un óvalo del final del cuerpo hasta la muesca del centro de la cola): si no, entre las 2 aletas quedaba un huequito en triángulo y un escalón. Las aletas de los lados van más metidas (raíz al 70 % del costado) y unidas suavecito, y su color clarito de abajo sigue un poquito por el cuerpo junto a la raíz (si no, quedaba una rayita azul). Desde arriba los ojitos tapan la orilla del cuerpo: en esos renglones **el ancho se rellena** con los de arriba y abajo (si no, la cabeza se adelgazaba como cinturita). Además el ancho no puede bajar de golpe (se rellena con su promedio suavecito). Los **ojitos de los del mar** van como los de tierra (`gFit`): en la piel, un poquito afuera (0.14 de su tamaño) y **mirando derecho por donde mira la piel** (con su tabla quedaban hundidos a la mitad, y si miran distinto que la piel, una orilla se despega). Lo mismo en el delfín.
- En el juego: `BL_PIEL` y `uwBallenaGeo()`. Archivos: `piel_ballena.py 4000 16000`, `meter_ballena_al_juego.py juego.html out/piel.json` y `ballena_huesos.json`.

### Lo que se aprendió con la tortuga marina (#29)

- `piel_tortuga_marina.py` (nuevo): el caparazón con la pancita por rebanadas a lo largo, con **dos altos**: de la orilla para arriba es domo y para abajo es pancita (la orilla sale de dónde termina lo azul de lado). La cabeza igual, más angostita, y su **cuellito sigue 30 cm hacia adentro** del caparazón (si no, quedaba una rendija).
- Aletas y colita: bolitas aplanadas por el centro de su forma desde arriba. Las de atrás van **a la altura de la orilla**, más gorditas (0.09) y suavizadas, con una **raíz** (óvalo) que entra por debajo de la orilla y más triangulitos (con pocos salían como laminita con picos: Roger); la colita empieza un poquito adentro y se une suavecito.
- **Placas solo desde arriba**: de lado quedaban pedacitos en la orilla que parecían boquitas.
- Colores: 0 piel, 1 caparazón, 2 placas, 3 pancita, 4 aletas de adelante y 5 de atrás (las dos con el color de la piel). En el juego `uwTortugaGeo()` les pone peso 1 y 0.6 en `aw` para el aleteo.
- En el juego: `TM_PIEL` y `uwTortugaGeo()`. Archivos: `piel_tortuga_marina.py 4000 16000`, `meter_tortuga_marina_al_juego.py juego.html out/piel.json` y `tortuga_marina_huesos.json`.

### Orillas de color limpias (todos; Roger, 17 dic)

- Los colores son pedazos de la piel y la orilla entre dos colores pasaba por las esquinas de los triangulitos: se veía en zigzag («manchada»).
  `orillas.py` (lo usan todos los `piel*.py`) **endereza cada orilla**: sus puntitos se mueven a lo largo de la línea para seguir una curva suave
  (un paso que suaviza y otro que devuelve el tamaño, para que las rayitas no se encojan) y se vuelven a pegar a la piel. Los dos lados del corte comparten
  los mismos puntos, así que no se abre ningún hueco, y **no agrega triángulos**. Donde se juntan 3 colores el punto se queda quieto.
- Lo blanco que sale de la foto (pancita del gatito) se suaviza mucho antes de cortar: queda una forma suave y no la mancha de la foto.
- **Rayitas sin cortes** (gatito, Roger, 17 dic): cada grupo de rayitas vale solo en su parte (cabeza, lomo, colita, patitas) y mirando hacia su vista, pero ya no
  se corta de golpe: se va afinando hasta desaparecer (al voltear o al pasar a otra parte). Las del lomo se alargan por arriba para que **crucen la espalda**
  (antes quedaban dos pedacitos sueltos, uno de cada lado). Los pies van planitos y la pata de atrás casi derecha (inclinados se asomaban como piquito).
- **Piel igualita de los dos lados** (gatito; Roger vio una patita de atrás más corta): la piel se corta a la mitad (x=0), se pintan y simplifican solo los colores
  de la mitad derecha (la orilla del centro no se mueve) y al final la mitad izquierda es la derecha en espejo. Los 4 pies tocan el piso a la misma altura.
- **Punta de la colita:** la línea del centro de la mancha siempre acaba antes de la punta; se alarga un poquito y termina en **bolita redonda** (como la referencia).
### Rayitas dibujadas a propósito (gatito, Roger, 17 dic)

- Proyectar las rayitas desde cada vista daba pedacitos rotos (las chiquitas de las patas) o nada (nuca, caderas). Ahora `rayas_gatito.py` **dibuja cada rayita a propósito**,
  como una tira de fieltro: es la franja donde un plano corta la piel, entre dos puntas que se pegan a la piel con rayos, gordita en medio y afilada en las puntas.
  Cuántas hay, a qué altura y de dónde a dónde salen del mapa de partes (sus medidas se pasan a medidas del modelo).
  Cabeza: 3 por arriba (una en la costura) de la frente a la nuca y 2 en cada cachete. Lomo: 3 bandas que cruzan la espalda y bajan hasta media altura.
  Caderas: una curvita de cada lado junto a la colita (`trazo3d`: franja a lo largo de puntos sobre la piel). Patitas: 2 por pata (las de adelante, del frente al lado;
  las de atrás, del lado hasta atrás). Colita: 3 anillos solo por arriba y los lados (de atrás se ve lisa, como la referencia).
- **Pancita blanca:** óvalo limpio visto desde abajo que sube poquito por los lados (de perfil se ve la franjita blanca); la foto de abajo ya no se usa para el blanco (dejaba piquitos).
- **Orillas limpias con pocos triángulos** (`afinar.py`, sirve para cualquier animal): antes de cortar los colores, la piel se parte en triangulitos **solo junto a las orillas**
  (así una rayita delgada ya no se rompe ni se come entre dos puntos); después se quitan puntitos de más a lo largo de cada orilla (la orilla sigue suave y no suben los triángulos).
  Gatito: 7,174 triángulos (antes 7,150).
- **Revisión de las rayitas:** la piel se dibuja en las 6 vistas con las mismas medidas del ajuste, con el contorno de las rayitas del mapa en rojo encima; el % dice cuánto
  coinciden (con un margencito). Gatito: antes 66 % en promedio, ahora 79 % (de atrás 31 → 77 %). Las vistas de la IA no siempre cuadran entre sí
  (de lado la colita sube en S; desde arriba sale larga hacia atrás): se sigue el perfil.

- `poner_pieles.py` cambia solo los datos de las pieles en el juego (CJ_PIEL, OS_PIEL, CE_PIEL, GA_PIEL) cuando se vuelven a sacar.

### Medir qué tanto coincide (con fotos)

- `fotos_6_vistas.py salida.png especie` saca la hoja de 6 vistas rectas con fondo verde (la que se adjunta al prompt de la IA). Con `FIX=1.2` (el alto del animal)
  usa un marco fijo.
- `encima6.py referencia.jpg modelo.png salida.jpg 1.2[:medio_marco] [mapa.jpg]` pone la **orilla de la referencia en rojo** encima del modelo y dice el % de cada vista
  (frente, atrás y perfiles se acomodan igual que en el ajuste; arriba y abajo, por su tamaño). Osito: frente 97 %, atrás 97 %, perfiles 93–94 %, arriba y abajo 90 %.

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

### Lo que se aprendió con el pez volador (#30)

- `piel_volador.py` (nuevo, del delfín): cuerpo por rebanadas a lo largo; aletas de arriba y cola con `de_lado()` (planitas de lado); **alas** con `planas()` desde la vista de arriba, a la altura de la vista de frente **subida un poquito** (`YAL+RY*.3`, si no quedaban bajitas) y gruesas `GL=.06`; aletitas de abajo desde la vista de abajo.
- El final del cuerpo se cierra con un **elipsoide** pegado a la cola (si no, quedaba cortado plano con una orillita clara).
- **Pancita** desde `EZ-.3` (atrás de los ojos): con `EZ-.12` de frente se veía una medialuna blanca como sonrisa.
- Los ojitos van **horneados** en la misma pieza (bolita blanca aplastada + pupila), porque los peces voladores no llevan ojos aparte.
- En el juego: `PV_PIEL` y `uwVoladorGeo()` → `G.flyfish` (lo usa el grupito `ff` de la superficie). Archivos: `piel_volador.py 2400 12000`, `meter_volador_al_juego.py juego.html out/piel.json` y `volador_huesos.json`.

### Lo que se aprendió con la sardina (#31)

- `piel_sardina.py` (nuevo, del pez volador): para un animal **muy ligerito** (cientos a la vez) la malla base va muy gruesa (`MID` 500) y sin afinar las orillas de color (`afinar(...,0)`); si no, las orillas entre colores dejan muchos puntitos y no baja de ~1,600 triángulos.
- Con tan poquitos triángulos las **aletitas delgadas se pierden**: las de los lados, las de la panza y la de atrás se hacen **aparte** (su propia malla de `FIN` triángulos, metida en el cuerpo, sin unión suave) y su luz sale de su propia forma.
- `inclinadas()`: aletitas con la forma de arriba o abajo, en una tablita que baja con la caída de frente. La caída sale de la **raíz a la puntita de frente** (el ajuste de línea con todos los puntitos salía muy plano).
- Los puntitos son **botoncitos** de 6 triangulitos pegados a la piel (de lado dónde están y de qué tamaño).
- En el juego: `SD_PIEL` y `uwSardinaGeo()` → `UWA.G.sardine`, con su `EY.sardine`, `MAT.sardine` (la misma colita que se menea) y `school(...,'sardine')` para los bancos del mar abierto. Archivos: `piel_sardina.py 300 500 30`, `meter_sardina_al_juego.py juego.html out/piel.json` y `sardina_huesos.json`.

### Lo que se aprendió con la mantarraya (#32)

- `piel_manta.py` (nuevo): para un animal **planito** la piel sale de un **mapa de alturas**: la forma desde arriba (dónde hay piel), el alto de lado a lo largo y el de frente a lo ancho (en el cuerpo lo más bajo de los dos, en las alas lo de frente), y cerca de la orilla se adelgaza redondito (`FIL`).
- Aletitas de la cabeza y colita: `bolitas()` por el centro de la forma de arriba, a la altura y con el grosor de lado.
- El color se parte con **otro mapa de alturas** (`B`): azul arriba y blanco abajo, justo por la orilla; en la frente de la cabeza se baja para que de frente no se vea una franja blanca como sonrisa.
- Los ojitos de lado (no desde arriba): un rayo desde afuera a la altura de los ojos de lado; si no, salían encima de la cabeza.
- En el juego: `MT_PIEL` y `uwMantaGeo()` → `UWA.G.manta`, con su `EY.manta` (el aleteo es el mismo). Archivos: `piel_manta.py 3000 16000`, `meter_manta_al_juego.py juego.html out/piel.json` y `manta_huesos.json`.

### Lo que se aprendió con la medusa (#33)

- `piel_medusa.py` (nuevo): un animal **redondito** (igual por todos lados) se arma con medidas de la hoja, sin bolitas: anillos dando vueltas (la campana con la forma de frente, la orilla con olitas `cos(12θ)`, la panza) y tubitos (tentáculos de 4 lados, bracitos aplanados de 5).
- Anillos de distinto número de puntos (18 arriba, 36 en la orilla): `puente()` los une (18→36 y 36→18; al revés salían triangulotes hasta los tentáculos).
- Cada triangulito se voltea para que mire hacia afuera de su pieza (`REF`: un punto de adentro), si no la campana salía hueca por arriba.
- Los colores van por pieza aparte (puntos repetidos en las orillas), así la orilla de color es limpia; la luz se saca juntando los puntos repetidos.
- En el juego: `MD_PIEL` y `uwMedusaGeo()` → `UWA.G.jelly`, `aw=1` debajo de la campana (se mece), `EY.jelly`. Archivos: `piel_medusa.py`, `meter_medusa_al_juego.py juego.html out/piel.json` y `medusa_huesos.json`.

### Lo que se aprendió con el calamar (#34)

- **`reacomodar.py` (nuevo):** si la IA no pone las 6 vistas en su cuadrícula (una se pasa al cuadrito de junto), las encuentra en el mapa y las acomoda, igual en la foto y en el mapa, en una cuadrícula pareja. Luego `mapa_partes.py` y `encima6.py` con las `_ok.png`.
- `piel_calamar.py` (nuevo): capucha y cabeza por rebanadas a lo largo (como los peces), aletitas de diamante con `planas()` rellenando la forma **hasta el centro** (en la punta la capucha es delgadita y la aletita quedaba suelta), bracitos y tentáculos con `tubito()` (bolitas en fila de la cabeza a la puntita, abiertos de lado como de lado y de arriba como de arriba) y una bolita en medio para que no quede hueco.
- El color clarito sale de cuál pieza está más cerca (`fBrazo`). La sombrita de abajo y el `aw` (se mecen los bracitos) se ponen en el juego.
- En el juego: `CL_PIEL` y `uwCalamarGeo()` → `UWA.G.squid`, con su `EY.squid`. Archivos: `piel_calamar.py 2000 10000`, `meter_calamar_al_juego.py juego.html out/piel.json` y `calamar_huesos.json`.

### Lo que se aprendió con el pulpo (#35)

- `piel_pulpo.py` (nuevo): la cabeza **da vueltas** con el ancho de frente en cada altura (arriba se cierra con un cuartito de bolita: si no, la fila de hasta arriba ya tiene ancho y quedaba un hoyito o un piquito), y una faldita aplastada abajo.
- Los 8 tentáculos son el **mismo camino** girado cada 45° (de la faldita al piso y una espiral hacia arriba en la puntita), con `tubito()`. Así quedan iguales aunque la IA dibuje alguno chueco.
- Las ventositas: botoncitos en la parte de abajo del tentáculo; en la espiral, «abajo» es hacia afuera del centro de la curva.
- En el juego: `PU_PIEL` y `uwPulpoGeo()` → `UWA.G.octo`, `aw` de 0 en la cabeza a 1 en la puntita, `EY.octo`. Archivos: `piel_pulpo.py 3600`, `meter_pulpo_al_juego.py juego.html out/piel.json` y `pulpo_huesos.json`.

### Lo que se aprendió con el caballito de mar (#36)

- `piel_caballito.py` (nuevo): animal **paradito** por rebanadas de arriba a abajo (de lado de dónde a dónde, de frente qué tan ancho). Las partes que salen (hocico, coronita, aletita, colita) con `de_lado()` y el grueso de frente; `metida()` las crece hacia adentro del cuerpo para que queden unidas.
- Donde están los ojitos, el ancho **se mide con ellos y se les quita lo que sobresalen**: rellenar derechito dejaba la cabeza en rombo.
- **La colita** es un tubito (`tubito()`) por el **centro de la espiral de lado**: el esqueleto de la forma (`medial_axis`) se recorre de la punta del cuerpo hasta el otro extremo, con el grueso de lado y adelgazándose. Antes era la forma de lado aplanada y se veía cortada y chueca (Roger).
- Abajo de lo que se ve de frente, el cuerpo **sigue adelgazándose como de lado** (si no, quedaba cortado plano).
- Rayitas parejitas: 5 alturas entre arriba y abajo de la pancita (`fLinea`). Con pocas piezas, las orillas de las rayitas se llevan los triangulitos y el cuerpo queda en rombo: se le dan más al cuerpo (`mult` 0:2.2).
- Nombre de la piel en el juego: `HP_PIEL` (`CB_PIEL` ya existía). `uwCaballitoGeo()` lee el número de color de cada punto para que solo la aletita se mueva (`aw`). Archivos: `piel_caballito.py 2000 14000`, `meter_caballito_al_juego.py juego.html out/piel.json` y `caballito_huesos.json`.

### Lo que se aprendió con el cangrejo (#37)

- `piel_cangrejo.py` (nuevo): caparazón con dos medias bolitas estiradas (`ell`) con el **mismo ancho y hondo** (si la de abajo es más chica queda una arruga; la orillita marcada se veía de frente como rayita de sonrisa).
- Patitas: `tubito()` con 3 puntos (raíz bajo la orillita, doblez a la altura de frente, puntita en el piso donde llegan desde arriba). Pinzas: bolitas por el centro de la forma de lado (con su abertura), puestas donde van desde arriba y con el grueso de arriba.
- Los **palitos de los ojos y su copita** van como piezas aparte (`trimesh`: cilindro, media bolita atrás y aro `torus` alrededor del ojito), con sus triangulitos fijos: dentro de la piel se perdían al hacerlo ligerito (Roger vio que uno no llegaba hasta arriba). La copita va un poquito adelante del centro del ojito y el aro gordito, para que no se asome lo blanco del ojito entre los dos. La bolita va a la altura del ojito negro de frente.
- **Ojo con los comentarios a media línea:** dos veces un `# comentario` se tragó código que seguía en la misma línea (`partes.append`, `PATAS.append`): el comentario siempre al final.
- En el juego: `CG_PIEL` y `uwCangrejoGeo()` → `UWA.G.crab`; el color 2 (patitas y pinzas) es el que se mueve (`aw`). Archivos: `piel_cangrejo.py 2200 14000`, `meter_cangrejo_al_juego.py juego.html out/piel.json` y `cangrejo_huesos.json`.

### Lo que se aprendió con el pez payaso (#38)

- `piel_payaso.py` (nuevo, de la sardina): las **rayas se dibujan a propósito**: de lado, en cada fila, dónde empieza y termina lo blanco de cada raya (sin las filas que tapa la aleta o el ojito) y se ajusta una curva suave (`polyfit` de grado 4); de arriba y de abajo, cuánto se adelanta la orilla a lo ancho (`bandas_top`). La orillita negra es una franja parejita (`LIN`) por fuera de lo blanco.
- La orillita negra de las aletas: cerca de la orilla de su forma (de lado, o desde abajo las de la panza) y lejos del cuerpo.
- **Rayitas delgaditas en pocos triangulitos:** con `sin_islitas(mini=60)` se borraban, y con la malla gruesa salían en pedacitos. Quedó: `mini=8`, `LIN=.022` y afinar las orillas (`AF=1`) con la malla base de 5,000.
- Las aletas de los lados con `de_lado()` **abiertas** un ángulo (el que se ve desde arriba) desde su raíz en el costado.
- En el juego: `PY_PIEL` y `uwPayasoGeo()` → `UWA.G.clown` (colores propios, en lineal), `EY.clown`. Archivos: `piel_payaso.py 1600 5000 1`, `meter_payaso_al_juego.py juego.html out/piel.json` y `payaso_huesos.json`.

### Lo que se aprendió con el pececito (#39)

- `piel_pececito.py` (nuevo, del pez payaso): blanco con 2 rayas gris clarito (el juego lo pinta del color de cada banco). Sin orillitas negras: así queda ligerito.
- **Aletas muy abiertas se despegaban** del cuerpo y al hacerlo ligerito desaparecían (a veces sí y a veces no: el simplificador no siempre da lo mismo). Quedaron **aparte** (como en la sardina), con la **forma de arriba**, un poquito inclinadas hacia abajo y **metidas en el costado** (la forma se agranda hacia el cuerpo).
- Las orillas de las rayas con curva de **grado 2**: con grado 4, donde la aleta tapa unas filas, la raya se cerraba abajo.
- Las rayas también se pintan en la raíz de las aletas de arriba y de abajo (cerca del cuerpo, `<.04`), para que no se corten.
- En el juego: `PC_PIEL` y `uwPececitoGeo()` → `UWA.G.fish` (blanco y gris en lineal; el color del banco se le pone encima), `EY.fish`. Archivos: `piel_pececito.py 650 3000 1 60`, `meter_pececito_al_juego.py juego.html out/piel.json` y `pececito_huesos.json`.

### Lo que se aprendió con el pez linterna (#40)

- `piel_linterna.py` (nuevo, del pececito): un solo color (gris clarito) y los puntitos como botoncitos planitos de 8 triangulitos (como la sardina), donde están de lado; si la aleta tapa uno, se agrega siguiendo la fila.
- **Colita cortada de golpe:** donde el cuerpo se junta con la cola era alto y quedaba plano. Se cierra con una tapita redondita (`LC`) metida en la cola.
- Las aletas de los lados con la forma de arriba **inclinadas de adelante hacia atrás** (`cabeceadas`, 45°) y a la altura en que se ven de frente: así se ven anchas de frente, de arriba y de lado.
- En el juego: `LN_PIEL` y `uwLinternaGeo()` → `UWA.G.lantern` (sigue con su material que brilla, pintado del color del banco), `EY.lantern`. Archivos: `piel_linterna.py 1100 3000 60`, `meter_linterna_al_juego.py juego.html out/piel.json` y `linterna_huesos.json`.

### Lo que se aprendió con el pez de la lucecita (#41)

- `piel_lucecita.py` (nuevo): cuerpo de pelotita por rebanadas; pancita con su orilla de lado (en cada z) más lo que baja hacia los lados de frente.
- **Piezas aparte** con `tubo()` (bolitas seguiditas): el **labio** (derechito, pegado a la carita con `rayo`, puntas un poquito más delgaditas) y la **antena** (la línea del centro de su forma de lado, con `skeletonize`, desde la cabeza hasta el foquito). Se cortan a la mitad y salen en espejo.
- **Colmillitos**: conitos de punta redondita (como los de antes) del tamaño del mapa, **delante de la carita en todo su alto** (si la cara los tapa arriba, se ven huecos) y con sus caritas hacia afuera.
- Aletas de los lados con `de_costado()`: cada bolita sale de la piel del costado (en una pelotita, desde una sola raíz quedaban enterradas).
- Ojo con los nombres: `LZ_PIEL` ya era de la lagartija; este es `LU_PIEL`.
- En el juego: `LU_PIEL` y `uwLucecitaGeo()` → `UWA.G.angler` (labio y colmillitos con `aw=2`: se mueven despacito), `G.lure` del tamaño nuevo y en la punta nueva (`_uaL`), `EY.angler`. Archivos: `piel_lucecita.py 2400 6000 120`, `meter_lucecita_al_juego.py juego.html out/piel.json` y `lucecita_huesos.json`.

### La versión de lejos de los animalitos que son muchos (v313)

- **Para qué:** los animalitos nuevos tienen muchos triangulitos y algunos son muchísimos (unos 700 pececitos, 420 sardinas, 200 animalitos de la isla…). A más de `ANI_LJ_M` (26 m; los chiquitos un poco antes: `26*max(.7,tamaño)`) se dibuja la misma figura con unas 5 veces menos.
- **Cómo se hace** (3 pasos): `exportar_cerca.py juego.html cerca.json` saca del juego las figuras de cerca tal como quedan (puntos, colores y caritas); `lejos.py cerca.json lejos.json 0.2` junta los puntos de las orillas de color, simplifica toda la figura de una vez y cada carita de lejos toma el color de la de cerca más cercana; cada punto guarda de qué punto de cerca copia su color, su luz y lo que se mueve (`src`); `meter_lejos_al_juego.py juego.html lejos.json` lo mete (si ya estaba, solo cambia las figuras).
- **En el juego:** `ANI_LJ` (las figuras de lejos) y `aniLejosGeo(g,k)` arma la de lejos copiando todo lo de la de cerca `g`. Si la figura de cerca cambió (otro número de puntos), regresa `null` y se usa la de cerca: **si cambias un animalito, rehaz su versión de lejos**.
  - Mar: cada especie tiene un segundo grupo de copias `S.mf`; los ojitos de lejos van en `UWA.eyeWf`/`UWA.eyePf` (bolitas más sencillas, sin el vidrio) y más allá de la neblina no se ponen.
  - Selva y nieve: `jiLejos()` y `wiLejos()` cambian el cuerpo y las alitas/aletas de cada uno.
  - Isla: `critLejos()` cambia el cuerpo de cada animalito por la de lejos de **sus mismos colores** (una por cada figura de cerca, en `CRIT_LJ`).
- **Medir:** `medir_zonas.py juego.html low salida.json` (dibujos y triangulitos por zona, y cuánto es de los animalitos del mar) y `medir_animales.py juego.html low salida.json` (los de la selva, la nieve y la isla que se dibujan alrededor).

### Animaciones con huesitos (v313), ronda 1: los animalitos de la isla

- `pesos_isla.py cerca.json huesos_isla.json`: con las bolitas de cada animal (`<animal>_huesos.json`) arma sus huesos (cuerpo, cabeza, orejitas, patitas o bracitos/piernas o alitas, colita) y la **unión** de cada uno: en la orilla de su parte principal que mira hacia su papá (la patita desde el hombro o la cadera, la cabeza desde el cuello). La colita del gatito y del cerdito no tiene bolita: va por dónde está.
- `meter_huesos_isla.py juego.html huesos_isla.json` mete `CRIT_HUESOS`, `critPesos()` (al cargar, cada punto de la piel es del hueso de la bolita más cercana; cerca de las uniones se reparte entre los dos y nunca con menos de 12 %: las patitas van firmes), `critHuesos()` (cambia el cuerpo por una piel con huesitos, `SkinnedMesh`) y `critAnim()` (cómo se mueve cada uno). Los pesos se calculan en el juego porque las naricitas cambian de puntos con la calidad.
- Los ojitos siguen a la cabeza: `c.sk.hm` es cómo se movió la cabeza y se multiplica al lugar de los ojitos.
- Giros: en x, + lleva la punta hacia atrás (patitas) o hacia abajo (la cabeza); en z, + lleva hacia afuera el bracito o la alita derecha. Giros chiquitos (hasta 0.55) para que la piel no se doble.
- La versión de lejos copia los huesitos de la de cerca (`aniLejosGeo` copia todo, también `skinIndex` y `skinWeight`). Con `nb` (la piel y sus costuras) sirve aunque las naricitas cambien de puntos con la calidad.
- Fotos de revisión: cada animalito en sus 2 posturas más estiradas y de cerca en las uniones.

### Animaciones, ronda 2: bosque y meseta

- `pesos_ronda2.py cerca2.json huesos_ronda2.json` (las figuras sacadas con `exportar_cerca.py` más las del bosque, el hongo y la gaviota): igual que `pesos_isla.py`, con las bolitas por el tamaño `k` de cada piel. La colita de la ardilla va por dónde está (atrás de la cadera).
- `meter_ronda2.py juego.html huesos_ronda2.json`: `ANI_HUESOS`, `aniSkin()` (piel con huesitos para cualquier figura), `forAnim()` y `forOwl()` (cómo se mueven los del bosque). Los ojitos (`googlyEyes`) se cuelgan del hueso de la cabeza con `ey.position = -unión de la cabeza`: así quedan donde estaban y siguen a la cabeza.
- Los que se dibujan en grupo no pueden llevar huesitos: `aniInstMat(material, clave, uniones, giros)` mueve sus puntos en la tarjeta de video. Cada punto trae `hb` (su hueso y cuánto) y cada copia `iw` (su paso, cuánto camina, picotea…). El hongo: piecitos y bracito izquierdo en la piel, el bracito derecho (otra pieza) y el sombrero que se mece con su matriz. La gaviota que camina: `aniHb()` saca `hb` de sus bolitas; las alas abiertas doblan la puntita con `ifl` (cuánto gira el ala).
- **Ojo:** al meter código, nunca poner `// comentario` donde la línea sigue con más código (se lo come). Pasó con los ojitos del bosque y los puntitos del sombrero; se revisa con una búsqueda de comentarios seguidos de código.

### Lo que se aprendió con la serpiente de gomita (#42)

- **Una piel hecha en el juego:** la serpiente sigue un camino, así que no se guarda su S: `piel_serpiente_gomita.py` saca del mapa la línea del centro (desde arriba, con `skeletonize`), el ancho de cada punto (de lado a lado de la S) y el alto (de lado, sin los ojitos), y el juego arma los anillos (`sgGeo`): 16 puntos por anillo, la pancita un poco aplanada y **dos anillos en cada orilla de color** (orillas derechitas, con la misma normal). Las puntitas son cuartos de elipse. En el mapa, la rayita entre bandas salió azul marino (`mancha`): cuenta como cuerpo.
- **Huesitos:** la cabeza (firme, a la altura de los ojitos) y uno cada 12 cm. `sgPose` recorre el camino de la cabeza hacia atrás a pasitos (con lo que mide de verdad, así no se estira) y pone cada hueso a su distancia, con la ondita de lado. Cada punto de la piel es de los dos huesos más cercanos.
- La colita: de lado se encima con la vuelta de la S, así que su alto sigue al ancho. Frente y atrás de la hoja salieron enroscadas y en diagonal: solo sirven para ver el alto de la cabeza.
- `encima6.py` con `LARGO=1` iguala los perfiles por lo largo (animales largos y bajitos). Para medir, una serpiente sin verde (el verde de la gomita se confunde con el fondo).
- En el juego: `SG_PIEL`, `sgGeo()`, `sgMake()`, `sgPose()`; ojitos en `SG_EYES`. 4,032 triángulos por serpiente (antes ~6,500 de bolitas), 1 dibujo cada una. Coincide: arriba y abajo 92 %, perfiles 83–84 %, frente 48 % y atrás 45 % (la IA las dibujó enroscadas).
- Ojo con las pruebas que dibujan el juego a mano: los ojitos de los animalitos no siempre salen (también con la serpiente de antes); para verlos, jugar de verdad (`startGame()`) y sacar la foto de la página.

### Lo que se aprendió con el pájaro de las bandadas (#43)

- **Por partes y rebanadas** (`piel_pajaro.py`): la cabeza es una bola (de lado su tamaño y dónde va, de arriba qué tan ancha); el pico y el cuerpo con la colita van por rebanadas (ancho de arriba, alto de lado) y se juntan suavecito. De arriba la cabeza tapa el pecho: ahí el cuerpo toma el ancho de la orilla que sí se ve; de lado el ala tapa el lomo: ahí se toma la curva de alrededor. De frente y de atrás la IA lo dibujó paradito (no se usan).
- Pancita: lo naranja de lado (con las patitas, que la tapan) y no más de 78 % del ancho (la orillita azul de abajo). Islitas de color de menos de 14 triángulos se quedan del color de alrededor (`sin_islitas`).
- **Ala:** la silueta de la izquierda de la vista de arriba (con sus plumitas), en placa gordita en el hombro y delgadita en la punta, con la raíz metida en el cuerpo; un poquito de curva. Su origen es el hombro (`hombro`).
- En el juego: `PJ_PIEL`, `pjGeo()`, `PJ` (cuerpo, alas y sus telas). El cuerpo usa `aniInstMat` para la colita (`hb`, `iw.x`); el ala, `ifl` para la puntita atrasada (como la gaviota). Aletea desde el hombro con 0.1 hacia arriba y a ratos planea. 1,560 + 2 × 420 triángulos por pájaro, 3 dibujos para los 14 (como antes).
- Coincide: arriba 93 %, abajo 93 %, perfiles 81 %, frente 70 % y atrás 68 % (paradito en la hoja).
- Fotos de día en las pruebas: fijar el reloj (`Date.now`) a una hora de día; los pájaros solo salen de día.

### Lo que se aprendió con la mariposa (#44)

- **Fallos de la hoja** (Roger, 18 dic): alas como cojines (aquí delgaditas), manchita debajo del ala de lado (no va), la carita mirando hacia arriba desde arriba (aquí mira al frente: ojitos y antenas salen de frente y de lado), y de frente el ala de abajo más abajo: **las dos alas van a la misma altura en el cuerpo** (Roger).
- **Antenas unidas** (Roger, 18 dic): cada antena nace dentro de la bola de la cabeza (un tramito hacia abajo) y se junta suavecito; se mece desde donde sale (`antena`).
- `piel_mariposa.py`: cabeza en bola (de lado y de frente); cuerpo por rebanadas, con el lomo redondito donde las alas lo tapan de lado y **ranuritas entre segmentos** donde el cuerpo se angosta desde arriba; antenas: de frente x con la altura y de lado z con la altura, tubito con su bolita. Ala: la de arriba y la de abajo de la vista de arriba en una sola placa, con la manchita (círculo azul marino) cortada solo arriba.
- El ala es blanca (y la manchita gris): el juego le pone a cada mariposa su color con `setColorAt` y la manchita sale un tono más oscuro.
- En el juego: `MP_PIEL`, `MP` (cuerpo con las antenas que se mecen por `aniInstMat`, alas con `ifl`); `pjGeo` ahora recibe su tabla de colores. 2,180 + 2 × 608 triángulos, 3 dibujos para las 8.
- Coincide (con `ANCHO=1`: todas las vistas por lo ancho, porque las antenas cambiaron a propósito): arriba y abajo 74 %, perfiles 70 %, frente 31 % y atrás 30 % (allá las alas son cojines).

### Ronda 3 de animaciones (desierto)

- `exportar3.py` (en /tmp, igual que exportar2) saca `desAnimalGeo(k)`, el cuerpo del camello y el ala del halcón a `cerca3.json`; `pesos_ronda3.py cerca3.json huesos_ronda3.json` arma huesos y bolitas; `meter_ronda3.py juego.html huesos_ronda3.json` los mete (`DES_HUESOS`, antes del camello).
- Sin bolitas de ajuste: lagartija (bolitas a lo largo de su columna y de cada patita S→E→W→P), serpiente (bolitas por la columna, 8 tramos en cadena), escorpión (cola en cadena; pinzas y patitas: lo que sale del cuerpo a más de 0.2 de lado, cada pedazo suelto es una), tortuguita (sus patas; cabeza y colita por dónde están) y halcón (cabeza y cola).
- **La raíz va primero** en la lista de huesos (aniSkin solo cuelga el primero de la piel). Si no hay hueso `cabeza` (escorpión), los ojitos van en la raíz.
- El camello se arma al cargar, antes de que existan los pesos: su piel con huesitos se pone la primera vez que se mueve (`desCamelSkin`).
- El ala del halcón: piel con 2 huesitos (raíz y punta) dentro de un grupo con `scale.x=-1` para el lado izquierdo.
- Revisar `ver_pesos.py`/`chk_z.py`: de qué hueso es cada punto por tramos de z (en una foto de lado los puntos se enciman y engañan).

### Ronda 4 de animaciones (selva y nieve)

- `exportar4.py` saca tucán (y su ala), monito, ranita y pingüino (y su aleta) a `cerca4.json`; `pesos_ronda4.py` marca cada parte por dónde está y la cubre con bolitas (grupitos de sus puntos con k-medias); `meter_ronda4.py` lo mete (`Object.assign(DES_HUESOS, …)`, `jiSkin`, `aniWingSkin`).
- Las islas se arman poco a poco (`jiBuildGen`/`wiBuildGen`); para probar, correr el generador completo. Sus errores se tragan con `console.warn('isla selva')`: revisar la consola.
- Los monitos del piso eran copias (`clone`): una piel con huesitos no se puede copiar así; ahora cada uno se arma con `jiSkin`.
- La versión de lejos copia los pesos de la de cerca (`aniLejosGeo` copia todo): la piel de cerca debe tener sus huesitos **antes** de la primera vez que se arma la de lejos.
- Monito: los bracitos van pegados al costado; si giran mucho, la piel entre el brazo y el cuerpo se estira como ala. Giros chiquitos.

### Ronda 5 de animaciones (mar grandes)

- Son copias dibujadas de un jalón (InstancedMesh): no llevan huesitos de verdad. Las articulaciones van en la tarjeta de video: `uwAnimMat(material, 'delfín…')` con el código de `UW_BEND`; cada parte gira desde su base (de la puntita hacia la raíz, como huesitos) con `UWROT(centro, eje, ángulo)`, que también gira la normal (la luz sigue bien).
- Los pesos salen de dónde está cada punto (curvitas suaves `uwSm`), no del color: en la orilla de un color los puntos están repetidos y, si cada copia se mueve distinto, la piel se abre. Ballena y tortuga sí usan sus partes (`aw`), pero con `uwWeldMax` (los puntos repetidos toman el mismo peso).
- El tiempito de cada animal sale de dónde está (`x*.31+z*.17`), igual en la tarjeta de video y en la compu: así el brinquito del pulpo, la subida de la medusa y el cabeceo del delfín van juntos con su forma, y los ojitos (que se ponen con la compu) siguen la cabeza con `UW_EYEHEAD` (tortuga y medusa).
- Pulpo: el ángulo de cada tentáculo se redondea al más cercano y se apaga en la telita de en medio (si no, se raja); la puntita enrollada se mueve en una sola pieza.
- `exportar5.py` saca las figuras; `fotos_mar_juego.py` toma fotos con los animales del juego de verdad. Ojo: en esa foto, las copias del juego no se ven si se pasan a otra escena; el script hace copias nuevas con la misma figura, material y lugares.

### Ronda 6 de animaciones (mar chiquitos)

- Los peces usan `uwPezCode`: 3 vértebras de lado (la última es la aleta de la cola) y, si tienen, las aletitas del pecho, que en el pececito, el pez linterna y el de la lucecita son piezas aparte metidas en el cuerpo (giran desde adentro y no se despegan). `UW_SWIM` dice qué tan rápido menea cada uno; la compu mece la cabeza al revés con el mismo tiempito.
- Pez de la lucecita: su antena es su propia pieza (`uwPiezaDe` busca la pieza del punto más alto y le pone aw=3). La compu calcula dónde queda el foquito con `uwLure` (los mismos 2 giros que la tarjeta de video).
- Pez volador: la tarjeta de video sabe qué tan alto va sobre el agua (la altura de su copia menos `SEA_Y`): pegado al agua pliega las alas y menea fuerte la cola; arriba las abre.
- Cangrejo: cada patita se escoge por dónde está (de adelante, de en medio o de atrás) con curvitas suaves, para que la orillita del cuerpo entre patitas no se raje.
- El foquito del pez de la lucecita brillaba negro: su material usa el color de cada punto y la bolita no traía colores. Ojo con eso en cualquier figura nueva con `vertexColors`.

### Ojitos (v314)

- `meter_ojitos.py` y luego `meter_ojitos2.py` (en este orden) hacen los cambios de la v314 sobre el juego de la v313.
- Los ojitos saltones (`googlyEyes`) siguen teniendo sus piezas de siempre, pero en la escena del juego se apagan y se dibujan todos juntos en `googlyDraw` (en `scene.onBeforeRender`, cuando ya están puestas las posiciones). En otra escena (fotos, retratos) se ven sus piezas de siempre.
- Llevan `userData.googly`: el ahorro de piezas chiquitas (`areaSmallCull`, v305) no los toca. Ojo con cualquier pieza chiquita que deba verse de lejos: ese ahorro la esconde a radio < distancia × K.
- La lista de copias en cero (`IZERO`, v220) apaga la capa de un InstancedMesh que vio vacío; como `googlyDraw` pone la cuenta al dibujar, la vuelve a prender.
- `fotos_ojitos_lejos.py`: fotos por el camino real del juego (te paras a varias distancias, corre `update()` y se dibuja varias veces, como al jugar) con acercamiento. Así se vio el fallo: las pruebas que dibujan una sola vez o con su propia cámara no lo muestran.

### Mascotas del grupo A (v315)

- `meter_mascotas_a.py`: las 8 mascotas con animalito nuevo usan su figura: las de la granja con `CRIT_MK` + `critHuesos` (como los patitos del picnic) y se mueven con `critAnim`; pingüino, ranita y búho con `jiSkin` y se mueven con `wiPingAnim`, `jiRanaAnim` y su propio meneo.
- `fotos_mascotas.py juego.html salida.jpg [ids]`: foto de tres cuartos de cada mascota en su propia escena (MV=1: a medio paso). `pasear_mascotas.py juego.html`: pone cada una, camina con ella y revisa que sus huesitos se muevan.
- `petsUpdate` corre en `frame()`, no en `update()`: en las pruebas que avanzan a mano, llamarlo también.

### Lo que se aprendió con el perrito (mascota, grupo B)

- **Mapa:** el collar lleva un color nuevo (verde oscuro `#008000`, parte 17) y el parche del ojo usa el verde olivo (parte 15). En el ajuste el parche cuenta como cabeza y el collar como cuerpo.
- `hoja_mascota.py juego.html salida.png pt_perro`: la hoja de 6 vistas de la mascota de hoy (fondo verde), para adjuntarla al prompt.
- **Ajuste:** `ajustar_huesos_perrito.py` (del conejo del bosque). Si se corta, `exportar_best.py` (con `B=best.npy O=huesos.json`) saca los huesos de lo que lleva. Con la vuelta de 8 y la de 6 ya sale bien (la de 4 casi no cambia).
- `librl.so` no se guarda en el repo: se compila con `gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC -o librl.so pintor_partes.c`.
- **Piel:** `piel_perrito.py huesos.json 5000 22000`. Orejas: una hoja de fieltro que cuelga (sin cucharita). **Collar:** la línea de la tirita verde oscuro del perfil da un plano; dentro de esa banda, junto al cuello, la piel se levanta 1.2 cm. **Parche:** un óvalo parejito alrededor del ojito visto de frente (la mancha del mapa salía chueca y de lado la IA la puso en otro lugar). Es de un solo lado: la piel se hace por mitades en espejo, así que en el espejo el parche vuelve a ser cabeza.
- **Ojitos:** el perrito mira al frente: van donde los pone la vista de frente (no a la mitad entre frente y lado, como el conejo).
- `ver_malla.py out/malla.npz out/piel.json modelo.png 1.0 "colores"`: las 6 vistas de la piel recién hecha sin meterla al juego (para `encima6.py`).
- `pesos_perrito.py huesos.json out/malla.npz perrito_huesos_anim.json` y `meter_perrito_al_juego.py juego.html out/piel.json perrito_huesos_anim.json` (si ya estaba, solo cambia la piel y los huesitos).
- Coincide: frente 95 %, atrás 93 %, perfiles 94 %, arriba 76 %, abajo 70 %. 8,000 triángulos.

### Lo que se aprendió con el zorrito (mascota, grupo B)

- Hecho del fénec (casi el mismo animal): `ajustar_huesos_zorrito.py` (los calcetines de adelante, verde oscuro, cuentan como pie) y `piel_zorrito.py huesos.json 5000 24000`.
- **Patitas como columnitas** derechas hasta el piso con su pie un poquito más ancho (con bolitas, el calcetín salía como pelotita). **Calcetines:** de la altura del mapa hacia abajo (adelante, la del frente; atrás, la de la vista de atrás), con la orilla derecha.
- **Puntita de la cola en piquitos:** el corte a lo largo de la cola se mueve con un zigzag alrededor de ella (5 piquitos de cada lado).
- Orejas más en pico (se afinan más hacia arriba que las del fénec), cachetes más esponjados y ojitos 1.75 veces lo negro del mapa (aquí el mapa pintó solo lo negro). La cola un poquito más ancha de atrás (`KX` de 1.1 a 1.4).
- `pesos_zorrito.py`: la colita no tiene bolita, es lo de atrás de la cadera (como la ardilla). `meter_zorrito_al_juego.py`: igual que el del perrito (camina igual; la colota se mece despacito).
- Coincide: frente 92 %, atrás 92 %, perfiles 91 %, arriba 84 %, abajo 81 %. 7,148 triángulos.

### Lo que se aprendió con el ratoncito (mascota, grupo B)

- **Bigotitos en el mapa:** la IA los pintó blancos, como lo de adentro de las orejas. `bigotes_mapa.py seg` (después de `mapa_partes.py`) separa lo blanco que no toca lo magenta de la oreja: lo guarda en `seg/B_<vista>.npy` y su lugar toma la parte de junto.
- `ajustar_huesos_raton.py` (del zorrito; los cachetes son cabeza y el azul marino que sale en las orillas cuenta como cuerpo) y `piel_raton.py huesos.json 5000 24000`: orejotas redondas (sin pico), cola entera rosita, patitas rositas con la orilla a la altura del mapa.
- **Bigotitos 3D:** en la vista de frente y la de arriba se buscan las columnas donde se ven las 3 rayitas separadas (la más de adentro y la más de afuera) y se une cada una con su pareja: de frente sale su altura, de arriba qué tan atrás van. Se guardan en `piel.json` (`bigotes`, del lado derecho) y en el juego son un tubito de cordoncito (radio 6.5 mm a la medida del ajuste) pegado al huesito de la cabeza, en espejo. Se esconden a más de 8 m de la cámara (en la tienda siempre se ven).
- `ver_malla.py` ya dibuja los bigotitos. `pesos_raton.py` y `meter_raton_al_juego.py` como los del zorrito. `pasear_mascotas.py` revisa también que los bigotitos se vean de cerca y se escondan de lejos.
- Coincide: frente 96 %, atrás 95 %, perfiles 94 %, arriba 89 %, abajo 88 %. 6,876 triángulos.

### Lo que se aprendió con el hámster (mascota, grupo B)

- `ajustar_huesos_hamster.py` (del zorrito). En el mapa los cachetotes y el hocico son un solo azul clarito: el ajuste hacía un hocico enorme (como plato) que aplanaba la cara. **Arreglo:** el hocico no puede medir más de 0.1 (los cachetes se quedan con lo demás). Con `RESUME=best.npy` se siguió desde lo que ya llevaba.
- `piel_hamster.py huesos.json 5000 24000`: para que salga **bolita**, las uniones del cuerpo y la cabeza son muy suavecitas (0.12 y 0.1); cachetotes más redondos (más altos y gorditos que largos); orejitas más gorditas y con la cucharita menos honda (delgadas, de lado parecían piquito); la **colita de pompón** es una esfera donde la pone el mapa de lado (con el dibujo como cola larga salía un piquito).
- `meter_hamster_al_juego.py`: pasitos más cortos y seguidos (60 %, 1.4 veces más rápido) con un rebotito del cuerpo, y la colita se menea.
- Coincide: frente 93 %, atrás 94 %, perfiles 94 %, arriba 93 %, abajo 92 %. 6,038 triángulos.

### Lo que se aprendió con el osito panda (mascota, grupo B)

- `ajustar_huesos_panda.py` (del hámster): los parches (verde olivo) cuentan como cabeza y la banda de los hombros (azul marino) como cuerpo; los cachetes son cabeza. **Las patitas de adelante llegan al piso** (no hay pie aparte en el mapa): el pie de adelante se ajusta a lo de abajo de la pata (amarillo).
- `piel_panda.py huesos.json 5000 24000`: **parches** como el óvalo inclinado del mapa de frente (con su ángulo, 10 % más grandes) alrededor del ojito del lado derecho; el espejo hace el otro. **Lo negro del cuerpo:** las 4 patitas enteras más la **banda como un anillo parejo**: la orilla de atrás de la banda en el mapa de lado (su trozo azul marino más grande) se ajusta a una recta, y todo el cuerpo delante de ella va negro (arriba, a los lados y por abajo), con el pecho entero negro (en la foto, lo blanco entre las patitas de adelante es la pancita, que sigue más atrás: si se pinta blanco de frente queda negro-blanco-negro visto desde abajo, Roger lo notó). Así la orilla sale recta y lisa y lo negro de la pata sube hasta la banda. (Primero solo la banda venía del mapa y quedaba una cuñita blanca en el hombro; luego todo lo negro del mapa, pero mezclar vistas dejó la orilla chueca y un puntito negro junto a la pata de atrás. Roger vio las dos cosas.) Orejitas enteras negras. Los ojitos van donde los pone la vista de frente.
- En el juego son `PA2_PIEL`, `PA2_EYE`, `PA2_GEO` porque `PA_` ya es del patito.
- Coincide: frente 92 %, atrás 93 %, perfiles 91 %, arriba 88 %, abajo 88 %. 9,790 triángulos (la orilla de la banda y las patitas lleva más).

### Lo que se aprendió con el koala (mascota, grupo B)

- `ajustar_huesos_koala.py` (del panda): la **nariz grande** (rosa) y las **huellitas** (café, solo en la vista de abajo) cuentan como «cualquier parte»: la nariz va aparte, del dibujo del mapa. La barbilla blanca (azul clarito) es el «hocico». No tiene cola.
- `piel_koala.py huesos.json 5000 24000`: **nariz de frijolito**: de frente da lo ancho y lo alto, de lado qué tanto sale de la cara, y es un poquito más ancha abajo. **Orejotas** como hoja gordita (0.06) que mira un poco más al frente que el óvalo del ajuste (×0.75 del ángulo: de lado el blanco se ve como medialuna, como la hoja), con la cucharita bajita y el blanco ocupando casi toda la oreja (86 %). Lo blanco: el pecho de frente, la pancita desde abajo (de los hombros para atrás) y la barbilla entera. **Huellitas** en lo de los pies que mira al piso: una almohadita grande atrás y 3 deditos adelante. Uniones del cuerpo suavecitas (0.12): de atrás quedaba una arruguita entre la cabeza y el lomo. El ojito saltón mide 1.4 veces lo negro del mapa (`ER`).
- `pesos_koala.py` y `meter_koala_al_juego.py`: como los del panda, sin colita. En el juego son `KO_PIEL`, `KO_EYE`, `KO_GEO`.
- Coincide: frente 95 %, atrás 96 %, perfiles 94 %, arriba 86 %, abajo 85 %. 6,430 triángulos.

### Lo que se aprendió con el pollito (mascota, grupo B, de 2 patitas)

- `ajustar_huesos_pollito.py` (del panda): cabeza (rojo) y cuerpo (azul) son una bolita de huevo; alas magenta (parte 2), piernitas amarillas, pies cian, colita gris, copetito verde azulado y pico rosa. Las escalas de las vistas se igualan por el alto sin el copetito; arriba y abajo, por toda la bolita.
- `piel_pollito.py huesos.json 5000 24000`: piezas hechas a mano sobre los huesos: **pico** como conito aplanado (de frente lo ancho y lo alto, de lado hasta la punta); **copetito** de 3 hojitas desde la coronilla (se busca la tela desde arriba); **alas** como hojita delgada (0.032) **derechita** (si se inclina como el óvalo del ajuste, su parte de arriba se entierra en el cuerpo y deja una orilla recta), un poco más grande que el óvalo, con su cara de afuera donde la puso el ajuste y **3 puntitas redondas** atrás y abajo; su color solo donde el ala sale del cuerpo (lo enterrado pintaba un cuadrito encima); **colita** de 3 hojitas en abanico en el plano del disquito del ajuste, desde abajo al centro; **piernitas** de palito y pies con talón y 3 deditos aplanados. El ojito: aquí el mapa pintó el ojito entero (`ER` 1.05).
- **encima6.py sin el mapa** para este: con el mapa, la vista de atrás salía mal acomodada (cuenta las alas magenta como «orejas» al medir el alto); las 4 vistas de la hoja ya miden lo mismo.
- `pesos_pollito.py`: cuerpo, cabeza (con pico y copetito), 2 alitas que giran **desde arriba** (el hombro), 2 piernitas con su pie y la colita. La bolita del pie va más grandecita en los huesitos: si no, la puntita del dedito de adentro se iba con el cuerpo y se estiraba al caminar (el juego saca los pesos de las bolitas).
- `meter_pollito_al_juego.py`: camina de ladito (el cuerpo se mece), las piernitas se turnan, aletea al saltar, voltea a los lados quieto y menea la colita. En el juego son `PO_PIEL`, `PO_EYE`, `PO_GEO`.
- Coincide: frente 91 %, atrás 91 %, perfiles 90 %, arriba 90 %, abajo 90 %. 5,436 triángulos.

### Lo que se aprendió con la abejita (mascota, grupo B, vuela)

- `ajustar_huesos_abeja.py` (del pollito): la IA pintó lo amarillo de naranja y las rayas de azul (al revés de lo pedido): las dos cuentan como cuerpo; alas blancas (parte 2), antenitas verde azulado, aguijón gris. Cabeza y 3 óvalos de cuerpo (pecho, panza, cola). Las vistas de lado venían más chicas (×1.155): se igualan por el alto sin antenitas ni alas.
- `piel_abeja.py huesos.json 5000 24000`: **rayas como anillos**: en el mapa de lado, la orilla de adelante y la de atrás de cada mancha azul se ajustan a rectas y todo el cuerpo entre las dos va oscuro (orillas lisas). **Alas**: primero un disquito ajustado a lo blanco de las vistas, pero de lado parecían paletas redondas (Roger: se veían peores que las de antes). Ahora **no van en la piel**: la piel solo calcula dónde van (raíz arriba de la espalda detrás de la cabeza, hacia afuera, un poco arriba y atrás; su cara mira afuera y un poco al frente) y el juego arma una **hojita lisita** (ExtrudeGeometry de una forma de gotita, angosta en la raíz y redonda en la punta) con su **costurita** (cordoncito de los dos lados), **blanca un poquito transparente** (felt aparte, opacidad 0.82, DoubleSide). Las dos alas en una sola pieza (1 dibujo), cada una pegada entera a su hueso; la del otro lado es espejo con sus triangulitos al revés (si no, la luz le daba distinto). Hechas con la misma piel, las alas delgaditas salían con la orilla ondulada. **Antenitas**: la bolita es lo más gordito de la mancha (de frente y de lado), el palito baja hasta la cabeza (`out/antena.json`). Aguijón: conito desde la orilla de atrás. Antenitas y aguijón van en **su propio color** (el mismo gris): así llevan más detalle y la bolita sale redondita (con las rayas salía de picos). El ojito mide 1.85 veces lo negro del mapa (`ER`). La caja de la malla es más ancha (alas) y larga.
- `pesos_abeja.py`: cuerpo (con el aguijón), cabeza, 2 antenitas y 2 alas; las antenitas toman su óvalo de la piel (`out/antena.json`). Las alas no llevan bolitas (así ningún pedacito del cuerpo se va con ellas): solo su hueso, que gira desde la raíz (`out/ala.json`).
- `meter_abeja_al_juego.py`: aletea rapidito siempre, las antenitas se mecen como resortito, la cabeza voltea quieta y el cuerpo se mece poquito. En el juego son `AB_PIEL`, `AB_EYE`, `AB_GEO`, `AB_ALAS` y `petAbejaAlas` (se llama justo después de `jiSkin`). Si ya estaba en el juego, el script cambia **todo su bloque** (con los colores y las alas). **Ojo** con los scripts de las otras mascotas: si ya estaban, solo cambian la piel, los huesitos y los ojitos; si cambian los colores (`COL`) hay que cambiarlos a mano (una vez faltó uno y la abejita volvió a la figura vieja sin avisar).
- Coincide (con las primeras alas): frente 87 %, atrás 87 %, perfiles 82 %, arriba 83 %, abajo 84 %. Cuerpo 6,650 triángulos y las 2 alas aparte (1 dibujo más).

### Lo que se aprendió con el unicornio (mascota, grupo B)

- `ajustar_huesos_unicornio.py` (del koala): **la cola (gris) cuenta como fondo** en todas las vistas menos la de atrás (donde tapa el anca): si se ignora, el cuerpo crece hacia atrás para rellenar su lugar y hace un bulto detrás de las patas traseras. La melena (café) y el cuerno (verde azulado) **no cuentan** al ajustar (como «cualquier parte», la cabeza crecía para taparlos): van con -4, que se ignora como -3 pero sí cuenta para el alto. Las pezuñas (cian) son el pie de adelante y el de atrás.
- `piel_unicornio.py huesos.json 5000 24000`: orejitas en pico (como el zorrito). **Cuerno**: conito de lado (base y punta) con lo gordito de frente y una **rayita en espiral** (3.5 vueltas, hundidita y de un dorado más oscuro). **Mechones**: primero iban en la piel (bloquecitos con picos, en columna y color cortado: la piel es igual en espejo y no deja zigzag). Ahora **van aparte**: la piel solo calcula su curva (`mech` en piel.json: 4 puntos, gordito en la raíz y en la punta, hacia dónde es delgadito, qué tan aplanado, color y huesito) y el juego arma cada uno (`petUnicornioMechones`: un rollito por una curva Catmull-Rom, ancho a la mitad y redondito hasta la punta, en una sola pieza con su huesito). La melena: la cresta es el contorno de la tela vista de lado (en x=0) de **justo atrás del cuerno** (sin contar el cuerno) hasta donde baja la melena del dibujo, con 9 mechones (los de la coronilla, más hacia atrás para no subirse a las orejas) y un copetito de 3; cada mechón **camina pegadito por la tela** (`caminar`) hacia su lado y hacia atrás, en zigzag. La cola: 4 mechones desde arriba del anca con la caída y el largo de la cola del dibujo, empujados afuera del anca. **Ojo:** un comentario puesto a media línea se tragó `cu.getPointAt(t,p)` y los mechones salían como astillas: los comentarios, siempre al final. Naricitas: rayitas ovaladas donde el mapa de frente puso el rosa. Pezuñas: lo de las patitas abajo de donde empieza lo cian de lado. El ojito: 1.55 veces lo negro del mapa y un poquito más arriba (el hocico lo tapaba).
- `pesos_unicornio.py` (como el panda: la cola es lo de atrás de la cadera) y `meter_unicornio_al_juego.py`. En el juego son `UN_PIEL`, `UN_EYE`, `UN_GEO`.
- Coincide: atrás 93 %, perfiles 86 %, arriba 84 %, abajo 82 %, frente 69 % (de frente la cola asoma de un lado en el dibujo y el contorno sale corrido). 13,568 triángulos (los mechones de colores llevan bastante).

### Lo que se aprendió con el dragoncito (mascota, grupo B, vuela)

- `ajustar_huesos_dragon.py` (del unicornio): cabeza (rojo), cachetes, hocico (azul clarito), pecho y panza, cadera, **2 óvalos de cola** (`cola1`, `cola2`) y las patitas; lo azul, la pancita (naranja) y lo gris de abajo de la cola cuentan como cuerpo. Sin orejas. Los cuernitos (blanco) van con -4 (no cuentan, pero sí para el alto); la cresta de picos (verde azulado) y la puntita de corazón (café) cuentan como fondo, y los picos no cuentan de atrás ni de arriba (ahí tapan el lomo); las alas (magenta) cuentan como fondo y no cuentan en las vistas de lado (tapan el lomo). El cuerpo y la cola se separan por `ZR` (lo de atrás del anca). El radio de `cola2` se castiga arriba de 0.09 (si no, la punta se inflaba).
- `piel_dragon.py huesos.json 5000 24000` (hecho a partir de `piel_unicornio.py`): **cuernitos** como el cuerno del unicornio pero sin espiral (de frente la punta y la base, de lado qué tan atrás). **Picos**: conitos aplanados de lado con la puntita redonda, en hilera por el contorno de la tela vista de lado (x=0) donde mira hacia arriba o hacia atrás, de la coronilla hasta antes de la punta de la cola, cada 0.085 y más chiquitos hacia la punta. **Corazón**: el corazón 2D de Inigo Quilez con un piquito más marcado entre las bolitas, con grosor y orillas redondas, en la punta de la cola, mirando hacia atrás y arriba (de atrás lo da su ancho y alto, de lado dónde queda); con una unión dura (0.008) para que sus bolitas no se pierdan en la cola. **Rayitas de la pancita**: alrededor del centro de la panza (ángulo × 0.3), así van acostaditas en el pecho y de lado a lado por abajo; en la cola, a lo largo. Primero eran por el alto y desde abajo hacían anillos. Sin costura en la pancita. **Alas** (`ala` en piel.json): la mancha magenta de frente (lado derecho) como polígono, sus varillas a las puntitas de abajo, la raíz, cuánto **gira** hacia atrás y cuánto se **recuesta** (de las áreas de lado, de arriba y de frente, con tope de 0.6) y cuánto se estira a lo largo (`sx`, para que de frente no se vea angosta).
- `malla_con_alas.py out/malla.npz out/piel.json out/malla_alas.npz`: le pone las alas a la piel (como el juego) para `ver_malla.py` (8.º color) y `encima6.py`: así la orilla roja, que trae las alas, se compara bien (sin alas daba 80 % de frente). Necesita `shapely` (pip).
- `pesos_dragon.py`: cuerpo, cabeza, 4 patitas, la **cola** (sus 2 óvalos, gira desde la cadera) y 2 alas sin bolitas (solo su hueso, en la raíz). `meter_dragon_al_juego.py`: `petDragonAlas` arma las alas (ExtrudeGeometry de la forma, varillas de cordoncito curvito de los dos lados, las 2 en 1 pieza como las de la abejita) y `petNuevoAnim` las hace aletear. Si ya estaba, cambia todo su bloque. En el juego son `DR_PIEL`, `DR_EYE`, `DR_GEO`, `DR_ALAS`.
- **Ojo otra vez con los comentarios:** al cambiar el corazón, un `#` puesto a media línea se tragó la segunda mitad (`b=cono(...)`). Siempre al final de la línea.
- Coincide (con las alas): frente 90 %, atrás 86 %, perfiles 86 %, arriba 75 %, abajo 72 %. 13,000 triángulos (las rayitas y los picos llevan bastante) y las alas aparte (1 dibujo más).

### Lo que se aprendió con el lorito (mascota, grupo B, de 2 patitas)

- Es verde brillante: **la hoja de referencia va con fondo magenta** (el verde de la hoja se confundía con el fondo) y el mapa con el verde de siempre. Para comparar: `FONDO=magenta` en `ver_malla.py` (ahora también pinta el fondo magenta) y en `encima6.py`.
- `ajustar_huesos_loro.py` (del pollito): cabeza roja, cuerpo azul con la pancita naranja (cuenta como cuerpo), alas magenta, piernitas amarillas, pies cian, cola larga gris, copetito verde azulado y pico rosa.
- `piel_loro.py huesos.json 5000 24000` (del pollito): **pico ganchudo** hecho con la silueta rosa de lado (distancia a la orilla, con una orilla de fondo alrededor: la punta del pico tocaba la orilla de la vista y se alargaba sin fin, con astillas) y su ancho de frente a cada altura, gordito y con orillas redondas; su raíz se alarga un poquito hacia la cara. **Copetito**: 3 hojitas al centro (x=0) en abanico de adelante hacia atrás, angostas (anchas se juntaban en una bolita) y con unión suave (0.016: con 0.008 la cabeza salía con picos). **Alas** gorditas (0.05) y un poquito hacia arriba (`WNY` 0.25: derechitas, su punta de arriba salía como cuernito en el hombro), que crecen hacia la punta, **sin empujarlas hacia afuera y con unión suave (0.045)**: empujadas quedaba una rayita entre el ala y el cuerpo, de arriba a abajo (Roger; engordar el cuerpo también la tapaba, pero de perfil coincidía menos); banda amarilla con orilla de ondas por la coordenada a lo largo del ala. **Cola**: 3 hojitas en abanico (la de en medio y una de cada lado, más cortitas) a lo largo del óvalo del ajuste, con la puntita amarilla. Pies: 2 deditos adelante y uno cortito atrás. La pancita: **solo de frente** (`pintar1`): desde abajo pintaba una tira que cortaba lo verde redondito de abajo de la barriga con una orilla recta (Roger). La cabeza roja lleva más triángulos (con pocos salía con picos arriba).
- `pesos_loro.py`: como el del pollito, pero la bolita del pie va **donde la piel puso los deditos** (grandecita y derechita): con la del ajuste, la puntita de los de adentro se iba con el cuerpo. `meter_loro_al_juego.py` cambia todo su bloque si ya estaba. En el juego son `LO_PIEL`, `LO_EYE`, `LO_GEO`.
- Coincide: frente 89 %, atrás 87 %, perfiles 86 %, arriba 84 %, abajo 79 %. 9,036 triángulos.

### Lo que se aprendió con la mariquita (mascota, grupo B, vuela)

- `ajustar_huesos_mari.py` (de la abejita): cabeza (rojo), caparazón (azul; sus puntitos azul marino también son caparazón), panza de abajo (morado), alitas magenta, antenitas verde azulado y **6 patitas** amarillas (3 óvalos por lado, separados de adelante hacia atrás por lo que se ve de lado). El caparazón es más ancho que alto: el tope del tamaño de los óvalos sube a 0.65.
- `piel_mari.py huesos.json 5000 24000` (de la abejita): el **caparazón** no sale del óvalo del ajuste sino de la silueta: un **domo** (medio óvalo) con su orilla de abajo, lo alto y lo largo de lado y lo ancho de atrás, cortado en la orilla con unión redondita (`smax`). La panza, la cabeza y las patitas son los óvalos del ajuste. **Puntitos**: pintados desde cada vista salían repetidos y estirados (la IA los dibuja un poco distinto en cada vista). Ahora salen de la **vista de arriba** (ahí se ven los 6): su centro se baja derechito hasta el caparazón y su radio es lo más largo de la mancha; cada uno es un círculo sobre la tela. Las rayitas azul marino de las orillas no cuentan (muy alargadas o chiquitas). **Alitas** (aparte, en el juego, como las de la abejita): la raíz escondida bajo la orilla de atrás del caparazón y la punta de lo de afuera y abajo de atrás y lo de atrás de lado. Costura solo en el caparazón. Para ver la hoja: `ver_malla.py … 1.3` (es más ancha que alta) y `encima6.py` sin el alto.
- `pesos_mari.py` (de la abejita): cuerpo, cabeza, 2 antenitas, 6 patitas y 2 alitas sin bolitas. `meter_mari_al_juego.py`: `petMariAlas` (como `petAbejaAlas`, de fieltro blanco sin transparencia) y su movimiento en `petNuevoAnim`; si ya estaba, cambia todo su bloque. En el juego son `MA_PIEL`, `MA_EYE`, `MA_GEO`, `MA_ALAS`.
- Coincide (sin las alitas): frente 91 %, atrás 93 %, perfiles 88 %, arriba 85 %, abajo 86 %. 9,666 triángulos y las alitas aparte (1 dibujo más).

### Lo que se aprendió con el caracol (mascota, grupo B)

- `ajustar_huesos_caracol.py` (de la mariquita): cabeza (rojo), cuerpo azul en 3 óvalos largos y bajitos (cola, en medio y cuello, separados por lo largo de lado; la planta morada también es cuerpo), concha naranja (su espiral café también es concha) y los palitos de los ojos verde azulado (los ojos van con sus palitos).
- `piel_caracol.py huesos.json 5000 24000` (de la mariquita): los óvalos del ajuste más una **faldita** aplanada abajo (lo ancho del cuerpo en el piso, de frente). **Palitos de los ojos**: como las antenitas de la mariquita pero gorditos, y la bolita sale de la mancha verde azulado **junto con el ojo**. **Espiral**: la rayita café de la vista de lado (lado +x: la vista de la izquierda) se adelgaza a una línea (`skeletonize`), se ordena de punta a punta (el camino más largo) y cada punto se pone sobre la concha desde afuera; va en `espiral` de piel.json y el juego la arma como cordoncito café de los dos lados (como las costuras). Colores: la concha, y la planta (lo que queda pegadito al piso) de un verde un poquito más fuerte. Para ver la hoja: `ver_malla.py … 1.25` y `encima6.py` sin el alto.
- `pesos_caracol.py`: cuerpo (con la concha), cabeza (con el cuello y los palitos) y la colita. `meter_caracol_al_juego.py` (del lorito): si ya estaba, cambia todo su bloque. En el juego son `CA_PIEL`, `CA_EYE`, `CA_GEO`.
- Coincide: frente 88 %, atrás 74 %, perfiles 92 %, arriba 83 %, abajo 86 % (de atrás la IA lo dibujó más chico). 9,194 triángulos.

### Lo que se aprendió con el perrito galáctico (mascota, grupo B)

- `ajustar_huesos_perrogal.py` (del perrito): verde limón, así que **la hoja va con fondo magenta** (`FONDO=magenta` en `ver_malla.py` y `encima6.py`). Las antenitas (verde azulado) van con -4 (no cuentan, pero sí para el alto: hay que pasarlas a -3 al armar las vistas) y no cuentan para igualar las escalas. Los pies de adelante también son cian: tienen su propio óvalo (`pie_del`).
- `piel_perrogal.py huesos.json 5000 22000` (del perrito, sin collar ni parche): **antenitas** como las de la mariquita, del mismo verde (`out/antena.json` para sus huesitos). **Estrellitas**: de la vista de arriba (la mancha azul marino; lo azul marino junto a la cabeza son orillas), su centro bajado derechito al lomo y su tamaño; la estrella de 5 picos de Inigo Quilez vista desde arriba con una punta hacia la cabeza, solo cerca de la altura de su centro (si no, se pintaba en la nuca, que queda arriba). Sin costura sobre las estrellitas. **Ojo:** el perrito pintaba su parche de un solo lado (el color 3 se borraba en el espejo); aquí el color 3 es la nariz y salía a la mitad: se quitó.
- `pesos_perrogal.py`: como el perrito, más 2 antenitas y los pies de adelante con su patita. `meter_perrogal_al_juego.py` (del caracol): `PG_` y `GA_` ya existían en el juego, así que es `PGAL_`; si ya estaba, cambia todo su bloque. Se mueve en la rama de los perritos de `petNuevoAnim`, más las antenitas.
- Coincide: frente 94 %, atrás 91 %, perfiles 92 %, arriba 78 %, abajo 77 %. 7,304 triángulos.

### Lo que se aprendió con Topo (el que atiende la mina)

- Fotos de hoy de cualquier figura: `hoja_obj.py juego.html salida.png 'expresión JS'` (en /tmp/oj; con `NOCLONE=1` si la figura lleva huesitos: clonar una piel con huesitos la rompe).
- `ajustar_huesos_topo.py` (del lorito): cabeza (rojo, con los ojos), hocico (azul clarito, con la nariz), casco (naranja, con la lamparita; su óvalo empieza arriba de la cabeza para no contar la correa), cuerpo y overol (los dos son cuerpo), brazos, manos, pies (café) y colita (azul marino: su mancha más grande de lado; lo demás son orillas). La pala (gris) no cuenta.
- `piel_topo.py huesos.json 5000 24000` (del lorito): nariz de bolita en la punta del hocico; **casco** = la parte de arriba de su óvalo cortada en la orilla (de lado, el renglón más bajo donde el casco es ancho, sin la correa) + el **ala** (óvalo planito); la **cajita de la lámpara** al frente (de la mancha blanca); brazos, manos, pies y colita: los óvalos del ajuste. Colores: hocico y **pecho clarito** (de frente, lo café entre los tirantes del overol), **overol** pintado desde cada vista (lo morado del mapa y lo de alrededor de la colita, que va encima), casco, rosa (manitas, pies y colita), nariz y la cajita gris. Lo que arma el juego aparte va en piel.json: `lampara` (centro y radio del vidrio), `bigotitos` (3 de cada lado; ojo: `bigotes` ya lo usa `ver_malla.py` con otra forma y se trababa) y `pala` (dónde está la mano). Los ojitos de frijolito salen de `eyes` como siempre.
- `pesos_topo.py`: cuerpo (con la colita), cabeza (con hocico y casco), 2 brazos (giran desde lo de arriba de su óvalo) y 2 pies. `meter_topo_al_juego.py` cambia `makeTopo()` entera y conserva lo que usa la mina: `userData.arm` (ahora el huesito del brazo de +x: su giro en z lo levanta para saludar), `eyes` (se aplastan para parpadear), `lens` y `glow` (la lámpara de noche). La pala va en el huesito del brazo de -x. Mide 1.55 m con el casco, como el de antes.
- Coincide: frente 86 %, atrás 86 %, perfiles 91 %, arriba 73 %, abajo 86 %. 8,768 triángulos.

### Lo que se aprendió con el Tucán (el que atiende la Isla Selva)

- **Sus archivos llevan «tucantienda»** (`piel_tucan.py`, `meter_tucan_al_juego.py` y `tucan_huesos.json` son de los 25 tucanes que vuelan, de v313).
- `ajustar_huesos_tucantienda.py` (del lorito): cabeza (con los anillos y los ojos), pico (con su punta), pecho y panza (lo amarillo cuenta para cualquiera), 2 alas, cola, 2 piernas y 2 pies. La banda roja cuenta como cuerpo.
- `piel_tucantienda.py huesos.json 5000 24000` (del lorito, sin copete): pico desde lo naranja y su punta; **punta oscura** = una raya recta en la vista de lado (donde cambia de naranja a café), así no parece boca de frente; **anillos** = un óvalo alrededor de cada ojo, del tamaño del anillo en la vista de frente; **cola** más cortita que el óvalo del ajuste (de lado se pasaba). Guarda `out/ala.json` con el óvalo del ala.
- `pesos_tucantienda.py`: cuerpo, cabeza (con el pico), 2 alas (con el óvalo de `ala.json`, un poco más grande, para que **el ala entera** vaya con su hueso al saludar; con el del ajuste solo iba la orillita), 2 piernas y la cola.
- `meter_tucantienda_al_juego.py`: cambia `makeTucan()` entera hasta «el cubito de gomita». Los huesitos van en `ANI_HUESOS.tucanTienda`: **`aniSkin` busca primero en `DES_HUESOS`**, y `tucan` ya era de los tucanes que vuelan en la Selva (con ese nombre salía su esqueleto de 3 huesos y no había alas). La costura va **más oscura** que lo negro (la clarita se veía como raya). El saludo sube menos que antes (1.6 en vez de 2.45): el ala ahora es de la misma piel.
- Coincide: frente 89 %, atrás 86 %, perfiles 90 %, arriba 70 %, abajo 85 %. 7,556 triángulos (más 1,600 de la costura y los ojitos).

### Lo que se aprendió con el Michi galáctico (el que atiende la estación)

- Es verde: la hoja va con **fondo magenta** (`FONDO=magenta` en `ver_malla.py` y `encima6.py`; en `/tmp/oj/hoja_obj.py`, `FONDOC='#ff00ff'`) y el mapa con el verde de siempre.
- `ajustar_huesos_michi.py` (de Topo): cabeza (con ojos y nariz), cachetes, orejas, pecho y panza (con pancita, collar y estrellitas), brazos, piernas y pies. Las almohaditas cuentan para cualquiera; las antenitas no cuentan (pero sí para el alto) y la cola no cuenta. **Abajo la IA lo dibujó como acostado**: casi no cuenta, y arriba y abajo usan la misma escala, sacada de lo ancho de la cabeza, con lo de arriba de la cabeza en la naricita.
- `cola_michi.py` → `out/cola.json`: la colita va **de un solo lado**, así que no cabe en la piel de espejo. Se busca su curva (6 puntitos) para que su tubito coincida con el mapa de atrás, de lado y de arriba (lo que tapa el cuerpo no cuenta), sin zigzag y con el grosor fijo (si no, engorda para tapar más). **Las vistas no coinciden**: de lado sube por detrás y de atrás va bajita hacia un lado; manda la de atrás. La raíz va fija (`RAIZ`, Roger: más abajito para no tapar el sol, y al centro de la espalda).
- `piel_michi.py huesos.json 5000 24000` (de Topo y del perrito galáctico): **orejas** = un triangulito de frente (la punta, la esquina de adentro y la de afuera salen del mapa), con la punta redonda, el frente plano con lo de adentro hundidito (verde clarito) y la espalda gordita; su frente se pone en la tela de la cabeza (si no, queda escondida adentro) y mira un poco hacia afuera (`OYAW`). La **colita** se pega al final como tubito sin espejo (con la puntita clarita) y sus normales van aparte. Guarda también `out/vista.npz` (con las bolitas y el sol) para `ver_malla.py`.
- Lo que se arma en el juego, no en la piel: **collar** (por dónde va la banda alrededor del cuello, pegadita a la tela, en su plano inclinado; el juego la hace con corte de cuadrito redondeado), **estrellita** (ExtrudeGeometry con bisel, inclinada como el pecho) y su **aro**: dentro de la piel salían chuecos y como pintados (Roger los pidió en 3D). Van en una pieza aparte con todos sus pesos en el cuerpo (así el collar no se tuerce al voltear la cabeza). También los **hilitos** de la espalda, los bigotitos y la costura.
- **Lo que brilla en una sola pieza con los mismos huesitos**: un `SkinnedMesh` con `MeshBasicMaterial` (sin luz) y `skinIndex` a mano (bolitas → antenitas, sol → cuerpo), atado con `bind(sk.m.skeleton, sk.m.bindMatrix)`.
- `pesos_michi.py`: cuerpo, cabeza (con cachetes y orejas), 2 antenitas (de `out/antena.json`), 2 brazos, 2 piernas (con su pie) y la colita: un solo hueso con bolitas a lo largo de su curva (`out/cola_huesos.json`), que gira desde su raíz.
- En `stnBuildNpc` el saludo ahora es de 1.1 a 1.6 (antes 2.4): el bracito es cortito y más arriba se metía en el cachete. Las antenitas ya no llevan su inclinación de antes.
- Coincide: frente 90 %, atrás 92 %, perfiles 79–80 %, arriba 62 %, abajo 59 %. 4 dibujos (antes 25).

### Lo que se aprendió con el ratoncito de queso (Luna de queso)

- `ajustar_huesos_rqueso.py` (del ratoncito mascota): la nariz va con la cabeza (el hocico también es rojo), las patas de adelante ya traen su pie (no hay `pie_del`), los hoyitos (azul marino) cuentan para cualquiera y la cola no cuenta.
- `piel_rqueso.py huesos.json 5000 24000` (de `piel_raton.py`): **orejotas** = un disco gordito con el frente hundidito; su lugar y tamaño salen del mapa de frente y de lado (las de la mascota salían acostadas como gorritas con estas medidas), giradas hacia afuera (`OYAW`) porque la hoja las dibuja mirando de frente en cada vista. **Hoyitos de queso**: las manchas azul marino de cada vista se llevan a la tela con un rayito (las del lado -x pasan al +x: la piel es de espejo), las encimadas se juntan, y cada una es una bolita que muerde la tela (`hoyos()` dentro de `sdf_der`); las de debajo de la nariz se quitan (parecían boquita) y las casi del centro van justo en medio. **Ojo con el cuadro de los cubitos** (`lo`/`hi`): la naricita llegaba más allá y la cara salía con un agujero.
- `pesos_rqueso.py` (de `pesos_raton.py`): en la luna solo se menea la colita (lo de atrás de la cadera); los demás huesitos quedan listos. `meter_rqueso_al_juego.py`: cambia el ratoncito de `lcMake` (piel con `aniSkin('rqueso')`, escalada a su alto con `sk.m.scale`; los ojos con `lcGoogly`: los saltones de siempre, como `googlyEyes`, pero con el bamboleo de la luna, `lcEyeTick`, porque `googlyTick` solo mueve los de la isla), su dibujito de `lcThumb` y sus colores de la lista. Se puede correr otra vez.
- **Retoque (mismo día, corrige lo de arriba):**
  - **El piso son los pies, no la punta de la cola**: de atrás la cola cuelga más abajo que los pies y toda la vista quedaba corrida (en el ajuste, en la piel y en `encima6.py`: por eso salía 77 %). El ajuste recorta las vistas en los pies (`pies()`) y `encima6.py` acepta `PIES=mapa.jpg`.
  - **Hoyitos**: la orilla entre dos colores del mapa se lee como rayitas azul marino. Solo cuentan las manchas de 300 pixeles o más que llenan medio cuadrito, y se toman de **una sola vista** (perfil derecho, más el de atrás de la cabeza de la vista de arriba): juntar todas las vistas los repetía. La bolita que muerde es de 1.28 r a 0.8 r de la tela, para que la boca mida lo que la mancha.
  - **Cabeza en conito** (`cono` del centro de la cabeza a la naricita) y cachetes redondos puestos a mano: el ajuste los hacía como hoja delgada y salían esquinas.
  - Los ojos de `lcGoogly` se juntan con `mergeStatic` (solo junta piezas que están directo en el grupo).
- Se corre con `piel_rqueso.py huesos.json 6200 30000`. Para medir: `ver_malla.py ... 1.35` y `PIES=mapa.jpg encima6.py`. Coincide: frente 90 %, atrás 91 %, perfiles 87–89 %, arriba y abajo 75 %. 4 dibujos (antes 5).

### Lo que se aprendió con las criaturas de la Luna Neón (sin hojas)

- Todo en `meter_neon_al_juego.py juego.html` (se puede correr otra vez): no hay pieles guardadas; se arman en el juego con lo que ya existe (`MD_PIEL`, `CRIT_MK('gatito')`) o con código (robotito).
- **Rayas nítidas sin gastar triángulos**: `nnRayas` las dibuja la tarjeta de video según el lugar del punto en la piel quieta, así siguen al cuerpo al doblarse. Lo que brilla entero se marca punto por punto en `aK`.
- **La textura de fieltro solo trae el canal rojo**: en un material nuevo hay que leerla como gris (`.r`), si no, todo sale café rojizo.
- **Resortes que se estiran**: los puntos del cable se reparten entre dos huesitos según su lugar (0 = el de arriba, 1 = el de abajo).
- Ojo con las esferas de muchos lados en piezas chiquitas: el robotito salió primero con 28,700 triangulitos.

### Lo que se aprendió con el caracol de queso fundido (Luna de queso)

- Sin hojas nuevas: `piel_rcaracol.py ../caracol_huesos.json` reusa las medidas del caracol mascota y tarda 10 segundos. `gota()` hace un escurrimiento que baja pegado a la tela y acaba en gota; `orilla()` es la capa derretida de la cabeza. No lleva espejo (los escurrimientos son distintos de cada lado). El queso de la concha es otra piel, en las medidas de las galletas.
- `meter_rcaracol_al_juego.py juego.html carpeta_out`: material propio brilloso (`qcMat`). **Sin la textura de fieltro los colores salen pálidos**: hay que pasarlos con `convertSRGBToLinear` (el juego tiene apagado el manejo de colores de three.js).
- Al esconderse, el cuerpo se aplasta con `P.soft.scale`; los ojos se apagan (aplastados se veían como brillos blancos).

### Lo que se aprendió con el gusanito de queso (Luna de queso)

- `piel_gusano.py 6200 30000` (en la carpeta con mapa.jpg y seg/): figura de bolas claras, así que **no hace falta `ajustar_huesos`**: las medidas salen directo del perfil del mapa y el ancho va a la mitad entre el frente y arriba. Salió 93–94 % a la primera y en un minuto. Óvalos un poco llenitos (`bola` con p 2 a 2.25), piso con la orilla redonda (`smax` de .045: sin esquinas), color de las pancitas con `isPart` (la orilla cae justo en el pliegue) y hoyitos solo del perfil. También escribe los huesitos.
- `meter_gusano_al_juego.py`: cambia `lcMake`, el movimiento de `lcTick` (`gquesoMueve`), el tamaño del montoncito y `lcThumb`. Se puede correr otra vez.
- **OJO con las criaturas de las lunas**: `lcMake` termina con `mergeStatic(st)`, que convierte la piel con huesitos en pieza fija sin avisar (se ve bien, pero no se mueve). La piel va en `o`. `test_v298_criaturas_lunas.py` ya lo revisa.

### Lo que se aprendió con los 122 peces de la pesca (sin hojas)

- Todo vive en el juego (busca «los peces de la pesca nuevos»): `PZ_BASE` (medidas de base), `PZ_ES` (receta de cada especie: base, cambios, dibujo, adornos), `PZ_FIG` (las figuras que no son peces) y `pzTela` (el dibujo). Para retocar una especie basta con cambiar su renglón de `PZ_ES`.
- **El dibujo va en una telita de 256x256 por especie**: rayas y manchitas nítidas sin gastar triángulos. A lo ancho va de la nariz a la cola; a lo alto, del lomo a la panza (los dos lados son iguales). La pancita empieza atrás de los ojos: de frente no parece sonrisa.
- **No se guarda todo**: solo las últimas 30 telitas, y las fotos del libro sueltan su figura y su telita al terminar (122 telitas serían ~40 MB en el teléfono).
- El muelle se arma antes de que exista `GOOGLY`: por eso los ojitos usan materiales iguales en `PZ.W/P/D`.
- Para repartir picos o puntitos usar .7549 y .5698 (con .618 y .381 salen todos en una rayita).
- `hoja_peces.py juego.html salida.png "[0,1,2]" columnas [giro] [altura]`: foto de varios peces juntos.
- **Ojitos**: `G.eye` es solo el del lado derecho y el otro va en espejo, así que la figura nunca se corre de lado al centrarla (al cangrejo violinista se le perdía un ojo). En los casi blancos lleva un aro de fieltro más oscuro (`pzAro`).
- **Piezas sueltas**: `test_v315_peces.py` revisa que cada aleta, patita, antena o pico toque el cuerpo (al camarón mantis le flotaban los mazos). Correrla siempre que se mueva una pieza, y hacer la misma revisión en las criaturas de los planetas.

### Lo que se aprendió con las criaturas de los planetas (sin hojas)

- **Una sola piel armada en el teléfono**: cada parte es una «masa» (una cuenta que dice qué tan lejos está un punto), se funden con `crMin` y `crPiel` las cubre juntas. Para retocar el cuerpo, su renglón de `CR_FORMA`; para brazos y piernas, `crPartes`.
- Entre dos partes vecinas, y donde una mano o un pie roza el cuerpo, la piel se queda quieta (`m2-m`, `dom`): si no, se estira feo. Dejar siempre un hueco de más de un cuadrito (0.09) entre pies.
- La orilla del segundo color la dibuja la tarjeta de video (`aZ`): sale nítida aunque haya pocos triángulos.
- `crToca` busca dónde toca al cuerpo una línea: así los ojos, orejas, cuernos y colita salen siempre pegados, sea cual sea la forma.
- **Pelo que no parezca escamas**: los mechones llevan la luz del cuerpo (no la suya) y su mismo color de telita; así solo se notan en la orilla. Los pelitos de en medio van pintados.
- `hoja_criaturas.py juego.html salida.png "[[forma,material,color,color2,ojos,patas,adorno],…]" columnas [giro] [altura]`.
- **Agregar una pieza**: su nombre en la lista que toca (`CR_CAB`, `CR_COLA`…), su masa en `crPartes` (con su caja `b` bien justa) y, si no le queda a alguna forma, su regla en `crLleva`. La prueba la revisa sola en varias formas y en cientos de especies de los planetas.
- **Que toque no basta: tiene que nacer de adentro.** Los cuernos de borrego rozaban la cabeza y aun así se veían flotando. Las piezas duritas se ponen con `enB` (solo cuenta el cuerpo, no palitos ni colas) y anotan su raíz con `raiz(...)`; la prueba la revisa en las 17 formas.
