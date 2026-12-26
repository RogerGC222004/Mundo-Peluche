# Guía del juego · Mundo Peluche (Plush'N'Play)

**Para qué sirve:** es el mapa de todo lo que tiene el juego: cuántas cosas hay, cuánto valen, cómo funcionan y qué límites tienen. Cualquier chat que trabaje en el juego puede consultarla cuando dude, en vez de adivinar.

**Hecha sobre:** la v294 (publicada el 6 de diciembre de 2026) y puesta al día hasta la **v315 (en borrador, 21 dic 2026)**. Los números se sacaron del juego mismo (sus listas internas, leídas en el navegador) y del código. Lo que viene de notas viejas y no se pudo volver a medir dice «(según notas)».

**Última revisión completa contra el juego: 21 dic 2026 (v315 en borrador).** Última versión publicada en la web y en las descargas de la app: la **314** (19–20 dic 2026).

**Cómo se mantiene al día (regla de Roger, 21 dic 2026):** esta guía es el cuaderno de notas: lo que no está escrito aquí se olvida y puede causar un error. **Todo** lo que se agregue, cambie o quite se anota en la sección que le toca, **en el mismo guardado (commit)**, también los arreglos chicos; no basta con la lista de pendientes. Si se quita algo, también se anota (o se borra lo que ya no es cierto). Antes de guardar se corre `python3 herramientas/revisar_guia.py`: avisa si cambió el juego y no la guía, si la guía nombra algo que ya no existe, o si sus **números** (totales, precios, ventas, límites del día, logros, misiones, tamaños del espacio, claves de la sala y del código de progreso) no coinciden con el juego: para eso lo abre con `test_guia_numeros` (28; idea del 21 dic 2026). Si se agrega un renglón a la tabla de la sección 1, hay que agregarlo también en esa prueba; si no, avisa. No revisa textos, estadios, tiempos del Modo fiesta ni rendimiento. Si algo de aquí contradice al juego, gana el juego: corrige la guía.

**Regla de nombres (v309, Roger):** nunca se nombran otros juegos, empresas ni marcas (ni sus personajes o términos) en el juego, el código, sus notas, esta guía, el ESTADO, los mensajes de commit ni las notas de la tienda. Si algo se inspira en otro juego, se describe con palabras generales (por ejemplo, «cámara de juego de tablero»).

**Cómo leer los nombres en el código:** al final de cada parte va «Código:» con las palabras para buscarla en `fuente/mundo-peluche.html` (por ejemplo `DES`, `desUpdate`).

---

## Índice

1. El juego en números
2. Menú, modos y controles
3. Opciones, calidades y estilos visuales
4. Monedas: cómo se ganan, anuncios y límites del día
5. Tu peluche: los 4 avatares y la tienda (Personalizar)
6. Gestos, globos de pintura, pantallas de carga y perfil
7. Objetos especiales, traje de astronauta y cohetes de colores
8. Mascotas
9. Inventario, cofres, cosas en el piso, mapa y banderas
10. La isla principal, lugar por lugar
11. El mar, la playa y lo de abajo del agua
12. Las islas flotantes y las islas lejanas (Invierno, Selva, Dulce)
13. Las zonas nuevas de la isla grande (Valle, Desierto, Meseta, Bosque, áreas verdes)
14. Pesca, mina, huerto y lo que se vende
15. Vehículos: coches, aviones, globos, barco, Cuco, taller y motos
16. Minijuegos grandes (18) y juegos de la feria (7)
17. Estadios: fútbol y béisbol
18. El espacio: cohete, planetas, estación, cinturón, cuevas y eventos
19. La casita
20. Modo libre, Mis creaciones y Crear mapa
20b. 🎉 Modo fiesta (v307)
21. Jugar con amigos (salas)
22. Logros, misiones del día, novedades y guía de bienvenida
23. Para papás, privacidad, anuncios y la app de Android
24. Guardado y código de progreso
25. Cuidados al cambiar el código (lo que más errores ha causado)
26. Pendientes conocidos

---

## 1. El juego en números

| Cosa | Cuántas | Notas |
|---|---|---|
| Avatares (tipos de cuerpo) | 4 | Frijolito, Chibi, Amigurumi, Cubito (gratis) |
| Artículos en la tienda (en total) | 3,981 | Contando los de los 4 avatares, gestos, pinturas, pantallas de carga, perfil, objetos especiales, trajes, cohetes y naves (no cuenta las 24 mascotas) |
| Mascotas | 24 | 22 con monedas (240 a 720) y 2 con estrellas fugaces |
| Objetos especiales | 18 | Arco, bandera, linterna, jetpack, goggles de buzo y 13 más |
| Gestos | 13 | 2 gratis |
| Globos de pintura | 20 | 1 gratis |
| Pantallas de carga | 15 | 1 gratis |
| Cosas del perfil | 73 | 25 marcos, 12 letras, 15 franjas, 21 stickers (contando «Sin sticker») |
| Peces | 122 | 110 de mar y 12 de agua dulce |
| Minerales | 10 | Del carbón al cristal arcoíris |
| Cultivos del huerto | 8 | Del rábano a la sandía |
| Conchas | 12 | 4 rarezas, 3 de cada una |
| Tablas de surf | 20 | 150 a 600 monedas |
| Motos acuáticas | 4 | 350 a 500 monedas |
| Picos de la mina | 5 | Madera (gratis) a diamante (2,000) |
| Minijuegos grandes | 18 | 16 en la isla y 2 en la Luna Neón. Todos con CPU y Jugadores; 12 también con «Tú solo» |
| Minijuegos del Modo fiesta | 12 | 9 para todos y 3 de duelo (sección 20b) |
| Naves espaciales | 8 | Además del cohete y sus 4 colores |
| Juegos de la feria | 7 | Canasta, Bateo, Baile, Topos, Hockey, Rueda de la fortuna, Carrusel |
| Máquinas del arcade (Mundo Peluche) | 10 clases, 14 máquinas y 30 asientos | Torre, Nave, Estambres, Burbujas, Carreritas, Ratoncito, Pastelería, Rompecojines, Canica y Pollito (v318, en borrador) |
| Boliche, garra y premios (Mundo Peluche) | 8 pistas, 4 garras con 12 peluches y 12 premios | Más 8 mesas (32 asientos) para comer pizza y malteada (v318, en borrador) |
| Estadios | 2 | Fútbol (11 contra 11) y béisbol (14 por equipo) |
| Lugares de viaje rápido | 44 | En el mapa |
| Islas flotantes | 6 | Jardín, Granja, Gran Árbol, Hongos, Nubes, Tesoro |
| Islas lejanas | 3 | Invierno, Selva Aventura, Dulce |
| Vecindarios (casitas) | 3 | Hasta 3 casitas tuyas |
| Piezas de la casita | 801 | Jardín 333, Casa 318 (22 solo salen en la garra y el mostrador de Mundo Peluche, v318), Construir 150 |
| Piezas de vehículos (taller) | 364 | En 10 grupos; hasta 3 vehículos tuyos |
| Cuerpos de las criaturas de los planetas | 31 | 14 terrestres, 9 aéreos y 8 marinos (la medusa vuela y también nada; v316); de 1 a 10 especies por planeta |
| Biomas de planetas | 28 | + el planeta Isla Peluche y la Luna Neón (v296, bioma propio) |
| Formas de planeta | 12 | Redondo, grumoso, cuadrado, aplastado, de huevo, con picos, de gota, de cacahuate, de estrella, y desde la v291 diamante, dado y nube |
| Líquidos de los planetas | 7 | Agua, leche, espeso, slime, lodo, lava y mercurio |
| Logros | 26 | 3 medallas cada uno |
| Misiones posibles | 12 | Salen 3 al día, iguales para todos |
| Cosas en «Física» del Modo libre | 69 | Pelotas, juguetes, aparatos, luces y botones |
| Formas de bloque del Modo libre | 15 | Con 6 materiales |
| Sustancias del Modo libre | 7 | Agua, slime, lodo, miel, pintura, espuma y arena |
| Estilos visuales | 6 | Peluche, Peluche mejorado (visible desde la v304), Pixel art, Caricatura, Neón y Crayones |
| Calidades | 5 + ultra ligero | Mínima, Baja (de fábrica), Media, Alta, Máxima |
| Idiomas | 2 | Español e inglés |
| Anuncios con premio al día | 30 como máximo | Solo si alguien toca ▶ |

Código: `SHOP`, `SHOP_CATS`, `PETS`, `ESP_DEF`, `GESTS`, `PAINTS`, `PL_DEF`, `FISH_RAW`, `ORES`, `CROPS`, `SHL_T`, `TBL_BOARDS`, `JSK_D`, `PICKS`, `AR_SPOTS`, `MINIS`, `TELEPORTS`, `FI`, `BARRIOS`, `DK_`, `VPARTS_RAW`, `PTYPES`, `PT_NEW`, `SHAPES_NEW`, `LV_T`, `LOGROS`, `QPOOL`, `FREE_PHYS`, `FREE_SHAPES`, `FREE_MATS`, `SU_T`.

---

## 2. Menú, modos y controles

### Menú principal
| Botón | Qué hace |
|---|---|
| Jugar | Abre los modos: **Un jugador**, **+ Multijugador**, **Modo fiesta** (v308: antes estaba en el menú principal), **Minijuegos**, **Modo libre** y **Crear mapa** (`soloBtn`, `mpBtn`, `pfBtn`, `mgBtn`, `freeBtn`, `mapBtn`) |
| Personalizar | La tienda y el ropero (sección 5) |
| Mi progreso | Código de progreso y nube (sección 24) |
| Logros | Solo desde el menú principal (`lgBtn`) |
| Opciones | Sección 3 |
| Controles | Ayuda de botones |
| ✨ Novedades | Lo nuevo de la versión (`NEWS[GAME_VERSION]`) |
| ¡Instala el juego! | Solo en la web (en la app no sale) |

Abajo dice «© 2026 RogerGC · Todos los derechos reservados».

### Controles en el teléfono (el juego es solo para horizontal y para teléfono)
| Control | Qué hace |
|---|---|
| Palanca (abajo a la izquierda; en inglés «Stick») | Caminar; más de la mitad = correr |
| Deslizar en la mitad derecha | Mirar alrededor |
| Saltar | Saltar · en el mar, subir |
| Tirarse | Tirarse hacia adelante · en el mar, bajar |
| Gestos | Ruedita con tus gestos y globos de pintura |
| Saludar | Atajo del gesto que escojas (con el Chibi, al principio, sentarse) |
| Botoncitos redondos con dibujito | Acciones del lugar (hasta 5 a la vez); lo que traes en la mano va en el verde |
| Barra de objetos | 5 espacios abajo; la mochila abre el inventario |
| 🗺️ Mapa | Botón fijo arriba (junto a «3ª persona») |
| 3ª persona | Cambia entre primera y tercera persona |
| Pausa | Pausa, misiones del día, opciones, salir de la sala, menú |

- En coche: Acelerar, Frenar, Luces (la palanca gira). En avión o helicóptero: más potencia/subir y menos potencia/bajar.
- Todos los botones se mueven y cambian de tamaño en **Opciones → Botones en pantalla** (21 elementos: palanca, Gestos, Saludar, Tirarse, Saltar, Luces, Frenar, Acelerar, botones del vehículo, barra de objetos, Acción 1 a 5, Pausa y Cambiar cámara). «Restablecer» regresa al acomodo de fábrica (el de v277). Desde la v316 ahí mismo se escogen los **colores** (ver «Controles de costura»); «Colores de fábrica» los regresa sin mover nada.
- Hay teclas de computadora (WASD, Shift, Espacio, E/R, 1–5, M, V, P/Esc), pero **Roger decidió que el juego es solo para teléfono**: no se agregan controles de computadora nuevos salvo que él lo pida.

### Al abrir el juego
- Pantalla de carga «Cosiendo la isla…» con tu peluchito que brinca (de tu color), la pantalla de carga que escogiste y un consejo que cambia cada 4 s. Si algo falla: «¡Ups! Algo se descosió» y «Volver a intentar».
- Si el teléfono va lento, sugiere el Modo ultra ligero.

### Día y noche, clima
- Un día dura **30 minutos**: 15 de día y 15 de noche, igual para todos (`DAY_LEN` 1800 s). Roger decidió no cambiarlo.
- **Nebulosas (v303, idea de Roger):** nubes de colores (rosa, morada y azul) con brillitos (`nebTex`, `NEB_TEX`). En la isla se ven tenues de noche, con las estrellas (4, `NEB_ISLA`). En el espacio hay 6 grandes (`spNebula`); desde un planeta se ven tenues.
- **Cielo (v302, idea de Roger):** el sol es **Galeia** vista desde la isla: blanco azulado, con brillo azul y llamaradas que giran despacito (`galeiaTex`); la luz del día es apenas más fría (`C.sunNoon` #f4f6ff). De noche salen juntas la **luna de queso** y la **Luna Neón** (negra con rayitas de colores, un poco más grande, `neonSkySprite`); se ponen juntas.
- 6 climas: Despejado, Nublado, Lluvia, Tormenta eléctrica, Nieve y Niebla (`WEATHERS`). Se pueden apagar en Opciones («Clima»).
- La lluvia y la nieve mojan y cubren el piso; bajo techo no (mapa de techos `ROOF`). En la isla, el clima de las últimas 3 horas decide cuánta nieve o agua hay (`WX`, `wxDet`). Con nieve se hacen bolas y muñecos (máximo 3 muñecos; el siguiente reemplaza al más viejo; todos en la sala los ven). Con tormenta sube la marea en la playa (`TIDE`), pero las entradas de los minijuegos, el muelle y el cohete quedan secos.

### Controles de costura (v316, idea de Roger)
Todo lo que se toca y se lee durante la partida parece cosido. Las ventanas (pausa, opciones, tiendas, logros, mapa), el menú principal y el marcador del Modo fiesta siguen como antes.

| Parte | Cómo es |
|---|---|
| Palanca | Círculo de tela con un botón dorado e hilo rojo en cruz. **Manda exactamente lo mismo que antes y se detiene en cuanto la sueltas**; lo demás es solo dibujo: el botón cae, se asienta abajo y el hilo lo jala al centro (`COS.mueve`, `COS.suelta`; el hilo es una cuerdita de 8 puntos, `COS.HI`; el giro nunca cambia de golpe) |
| Botones redondos | Bolita de estambre con una **etiqueta recta** que le da la vuelta. La letra se achica hasta caber en la faja (`COS.cabe`) y se pone negra o blanca, lo que se lea mejor. El brillo es del color de la etiqueta, más claro o más oscuro, nunca blanco |
| Acciones con icono | Igual; el color de la etiqueta se escoge solo para que contraste con el dibujo (`COS.papel`) |
| Barra de objetos, inventario y cofre | Bolsillitos de tela con el objeto asomado. La mochila es un bolsillo con solapa; abierta enseña el forro y su botón no se ve. El cofre va en tela café. La ✕ es un botón rojo con un resplandor que late |
| Ocultar, Pausa, Mapa y cámara | Etiquetas de cartón colgadas de un hilo |
| Monedas y letreros | Parche de la misma tela que los bolsillos. **La moneda de peluche** sale en todos lados (`EMI_SVG.moneda`): barrita, tiendas, premios y avisos |
| Avisos de la izquierda | Cuelgan de un hilo. El que llega sale de atrás del último y cuelga de él (hasta 3; nunca llegan a la palanca; si no caben, se va el más viejo). Al quitar uno, **tres globitos** suben al de abajo. Duran lo mismo: 10 s (se quitan con un toque) o 30 s los de «¿El doble?» (solo con su ✕). Con el inventario abierto quedan atrás, y al acomodar botones se esconden. En vertical, en el tutorial de la casita, en el Modo fiesta y en el mapa del globo se acomodan como antes (`COS.colgar`) |
| Rueda de gestos y pinturas | Tela con gajos cosidos; en medio, el botón rojo cierra y el dorado con la flecha cosida regresa (`COS.rueda`). Desde la v316 los nombres salen también en inglés |
| Medidores | Canasta y Lanzamiento: cinta métrica con la zona buena de tela verde (misma velocidad y misma zona). Resistencia y combustible de la mochila cohete: carrete de hilo que se acaba (verde, naranja, rojo) |
| Otros | Tarjeta de resultados de los minijuegos, letrero al entrar a una zona, notitas de estrella fugaz, tesoro y sala, ayuda del jugador nuevo y barra de acomodar botones |

- **Colores (cada quien los suyos):** en Opciones → Botones en pantalla se toca una parte y se escoge entre 17 colores. Palanca: tela, botón e hilo. Cada botón: estambre y etiqueta. Barra de objetos: bolsillos («Igual que la palanca» de fábrica). Pausa: etiquetas de arriba. Monedas: «Monedas y letreros» («Igual que los bolsillos»). De fábrica: mezclilla con botón dorado y cada botón con su color.
- **Se guarda** en las opciones, `settings.cos={tela,boton,hilo,bolsa,parche,tags,b:{id:[estambre,etiqueta]}}`, solo lo que no es de fábrica; viaja en el código de progreso. Un color dañado se ignora.
- **Cómo está hecho:** 34 imágenes en grises (419 KB, `COS_IMG`; el programa que las dibuja y las imágenes están en `herramientas/costura`) que se pintan del color escogido y se juntan (`COS.pinta`). Las direcciones quedan en variables `--k-…` (`<style id="cosVar">`) y los estilos en `COS_CSS`, todos bajo `body.cos`. **Si una pieza no carga, `COS.on` queda apagado y salen los controles de siempre.**
- **Lo que cuesta (medido en esta computadora):** al abrir, 227 ms repartidos en 39 pedacitos (el más largo, 13 ms); cambiar todos los colores, 69 ms; mover la palanca, 0.02 ms por cuadro; los avisos, 0.05 ms y solo mientras se mueven. No toca nada del mundo 3D.
- **Cuidados:** `toBlob` espera a que el teléfono esté desocupado y con el juego corriendo tardaba muchísimo: se usa `toDataURL`. Un botón nuevo con texto debe pasar por `centerText`; uno nuevo con color propio va en `COS_B`. Prueba: test_v316_costura.

Código: `COS`, `COS_B`, `COS_COL`, `COS_FAB`, `COS_IMG`, `COS_CSS`, `state`, `startPlay`, `scanActions`, `pactSlots`, `toolActions`, `LAYOUT_ITEMS`, `DAY_LEN`, `WEATHERS`, `WX`, `ROOF`, `TIDE`.

---

## 3. Opciones, calidades y estilos visuales

### Opciones (en el orden en que salen)
| Grupo | Opciones |
|---|---|
| Idioma | Español / English (se guarda; si no hay, el del teléfono: es* → español, otro → inglés) |
| Pantalla | Pantalla completa · Campo de visión (65 de fábrica) · **Calidad** (Mínima, Baja, Media, Alta, Máxima) · **Estilo visual** · Otros jugadores sencillos · Modo ultra ligero · Resolución automática · Límite de FPS (Automático, 60, 30, Libre; solo ofrece los que le quedan parejos a tu pantalla) · Sombras · Clima · Distancia de visión (190 de fábrica; de 30 a 300 m, y hasta 200 en Mínima y ultra ligero: v317, antes 100) |
| Audio | Silenciar todo · Volumen general (80) · Música (60) · Efectos (80) |
| Controles | Sensibilidad de la cámara · Invertir eje vertical · Cámara al empezar (3ª o 1ª persona) · Correr siempre · Botones en pantalla |
| Para papás | Sección 23 |
| Interfaz | Balanceo al caminar · Ver mi nombre · Mostrar coordenadas · Mostrar FPS · Empezar en pantalla completa · Mostrar ayudas en pantalla |

- **Calidad de fábrica: Baja.** Mínima y Baja son para teléfonos lentos; Máxima tiene efectos de luz (si el teléfono no puede, avisa).
- **Qué esconde Mínima** (`DECOR`, v317b): solo los adornos del fondo del mar (algas, corales, estrellas, rocas y el cofre hundido). Antes la lista empezaba en las flores y se llevaba por error lo construido después: la pirámide y el camello del desierto, el hongo gigante de la Meseta, los puentes y la fogata del bosque (con sus choques puestos).
- **El dedo que mueve la cámara** se junta (`miraJunta`) y se aplica una vez por cuadro (`miraYa`).
- **Modo ultra ligero:** más sencillo y sin adornos de fondo que se mueven; el juego se vuelve a abrir al cambiarlo.
- **Otros jugadores sencillos:** los demás se ven como peluches base de su color (25 jugadores: de 1,219 a 32 dibujos).
- **Límite de FPS «Automático»** (de fábrica): baja si más del 25 % de los cuadros llegan tarde y prueba subir cada 20 s.
- **Nitidez por calidad** (`QPR`, cuántos píxeles dibuja comparado con la pantalla «normal»; nunca más que la pantalla real): Mínima 0.5 · Baja 0.75 · Media 1.25 · **Alta 1.5** · **Máxima 2.25** (v306: antes 2 y 3; en el Doogee Alta dibujaba 1.2 millones de píxeles y no llegaba a 60). Máxima además: suavizado x2 cuando hay muchos píxeles (antes x4), sombras de 3072 (antes 4096) y bolitas de 20×16 (Alta 16×12).
- **Resolución automática (v317, idea de Roger): solo baja la nitidez si de verdad ayuda** (`autoResolution`, `NIT`). Si va lento, **prueba**: la baja a 75 %, mide 3 s y compara lo que tarda un cuadro normal (sin contar los tirones). Si no mejoró al menos 8 %, regresa a donde estaba; tras dos pruebas que no ayudan, ese equipo se queda **siempre al 100 %** (se guarda en `mundoPelucheNitidez` = versión|calidad|ultra; al cambiar de calidad o de versión se vuelve a probar). Si sí ayudó, sigue bajando de 15 % en 15 % hasta 50 %, cada paso con su prueba; y a los 45 s (luego cada vez más espaciado) prueba volver al 100 %: si va igual, ahí se queda. Si va sobrado, sube de 6 %. El cambio se aplica al empezar el siguiente dibujo (`resPend`; v306). Antes bajaba hasta 50 % sin ver si servía: en el Huawei de Roger no ganaba ni un cuadro y solo se veía feo.
- **Mostrar FPS:** cuadros por segundo, ms de lógica y de dibujo, dibujos, triángulos y el peor cuadro de los últimos 30 s. **v317: al tocar ese letrero sale en qué se va el tiempo** (`FPSD`): del dibujo, *lista* (escoger qué se dibuja), *lugares* (dónde va cada cosa), *escoger* (qué cae en la vista y en qué orden) y *pintar*; de la lógica, las 7 partes que más tardan (agua, minijuegos, árboles, animales…). También *fuera* = lo que tarda el cuadro además de la lógica y el dibujo: *página* (acomodar y mandar la pantalla) y *espera* (la tarjeta de video, el tope de FPS o la pantalla), y *dedo* (ms y avisos por cuadro). Al tocarlo otra vez se quita y no mide nada.
- **Sin trabones al llegar a lugares nuevos (v306, calidad Media o más):** cada ~2 s se revisa el mundo por pedacitos (`texIANormStep`, 1200 piezas cada 0.15 s): pone los relieves de IA de uno en uno, prepara la forma de dibujar de lo que cambió o se armó después de la carga (`texIAPrecAdd`/`texIAPrecStep`, con una copia en una escena aparte), sube las imágenes a la tarjeta de una en una (`texIAUpStep`) y «termina» las formas ya preparadas (`prgStep`). Antes todo eso pasaba la primera vez que algo salía en pantalla (al meterte al mar: ~20 imágenes y 2-3 formas de golpe = medio segundo congelado).
- En la app de Play no salen «Copiar ubicación», «Mostrar coordenadas» ni el diagnóstico.

### Estilos visuales (solo cambian cómo lo ves tú)
| Estilo | Ajustes propios |
|---|---|
| Peluche | El normal; no cuesta nada extra |
| Peluche mejorado (v296; **visible desde la v304**) | Igual que Peluche, pero con las 24 texturas hechas con IA: fieltro, suelo acolchado, caminitos, roca de la mina, pared, cubierta, chocolate con chispas, paletas de remolino y bastones de caramelo del castillo de pastel, coral cerebro, caparazón y piel de Cuco, tablas del bosque, mosaico y techo de paja de la casita de Tortu, pared de la meseta, asfalto de la pista, arena del parque, piso de la feria, lona del trampolín, los 6 globos (la tela del rojo y amarillo, pintada con los colores de los otros 5: `texIAStripes`), los techos rayados y la carpa de la feria (la misma tela pintada, sin la franja blanca), canasta de mimbre y muelle del estanque. Ronda 4 (v296): corteza y hojas de los árboles (los de la isla, el bosque, las palmeras y el árbol de mascotas), rocas de la isla, nieve (muñecos y montones), sombrero de los peluchitos hongo, gusanitos de dulce, y en La casita: ladrillo, piedra y las 4 tejas (la roja de Roger; azul, verde y morada pintadas con `texIATint`). Las cosas de fieltro de un color usan `texIAFeltOwn`: su propia copia del fieltro donde la imagen de IA (en gris) pone el detalle y se conserva su color (fuerza en `TEX_IA_K`: hojas .5, hongo .6, nieve .8). Los hongos gigantes no: comparten material con el piso de la meseta. Sin imágenes nuevas (v296): los setos del laberinto usan las hojas (repetidas 2×3 por pared) y la madera de bancas, cercas, miradores, muelles y puestos (18 materiales `wood`) usa la veta de la tabla del muelle del estanque. Las algas del mar se quedaron como estaban. **Relieve (v296, fuerza «suave»):** con «Peluche mejorado» y calidad Media, Alta o Máxima, todas las texturas de IA llevan relieve (`normalMap`) calculado de lo claro/oscuro de la imagen de IA ya puesta (oscuro = hundido; en las de fieltro propio se usa el canal rojo). Lo hace `texIANormSweep`: cada 2.5 s revisa las piezas del mundo y los materiales de La casita, y a lo que tenga una textura de IA puesta le pone su relieve con el mismo acomodo (repetición) que su color (así también a lo que aparece después). Arma pocas por vuelta para no trabar el juego. Fuerza por textura en `TEX_IA_NK` (suelo 12, roca 7, ladrillo 9, tablas 8, dulces lisos 4…; la que no está ahí no lleva relieve, como el fieltro de los peluches) y `TEX_IA_NS` (suelo .9, roca 1.3, como en la prueba que vio Roger). Juntar piezas sigue igual con relieve (mismos dibujos por cuadro: el relieve de IA no impide juntarlas). En Baja y Mínima no hay relieve. La luz de la lámpara de la mina también lo usa. Arreglado de paso: los gusanitos de dulce del castillo (copias de la textura) ahora sí cambian a la gomita de IA. **Ronda 5 (8 dic, prioridad alta, ya puestas):** placa dorada para empezar los juegos (`padTex`, 73 placas), tapete de foami (piso de los carritos chocones: la imagen 4×4 veces con los mismos círculos blancos encima; plataforma del aeropuerto), alfombra de arcoíris (Cojines musicales tal cual; Rebote sobre pelotas más clarita con `texIAPastel`). **La casita:** cada dibujo de los 300 materiales nuevos recuerda qué es (`HIA` guarda el tipo y sus colores) y `hmatIA` le pone su textura de IA: pintura y alfombra (gris pintada de su color con `texIATint`), papel tapiz y alfombras con dibujo (`texIADetail`: el dibujo de siempre se vuelve a hacer más grande y nítido, y la imagen de IA le da la textura), ladrillo, piedra, tablones (girados si son parados), tejas, paja y hojas con las que ya había; «Madera» y «Madera oscura» de fieltro con la veta de la tabla. Troncos, azulejo, mármol, parquet, hexágonos, tejamanil, lámina, concreto, adobe y corcho ya tienen su lugar: se ponen solos cuando llegue su imagen (lo mismo los pisos especiales con las de los planetas). **Ropa:** `patternCanvas` y `chPatCanvas` marcan qué dibujo son (`__kind`) y `texIAPat` le pone la tela de algodón de IA encima, suavecita (K .45, la imagen 2×2 veces); mezclilla, tejido y brillantina tendrán la suya; galaxia, holográfica y perla, la imagen tal cual. **Planetas (ronda 5, ya puestos):** los 28 suelos (`groundTex` registra `pl_<tipo>` con `texIAFit`: mismo tono promedio; los de color que cambia van en gris, `PL_GRIS`). Adornos de los planetas (desde la v316, en los moldes de `AD`; antes `decoTexMat` en `decoObj` y `surfProp`): cactus, barquillo y cristales con sus imágenes nuevas (`pd_*`); árboles (corteza y hojas), palmeras, rocas, hongos, galletas, quesos, helados, gomitas, algodón, nubes, malvaviscos, chocolates, hielo y bloques de juguete con las que ya había. Dos modos: 'det' (solo lo claro/oscuro: cada adorno conserva su color y todos los de la misma imagen se juntan en una sola pieza, `userData.decoT` en `nodeGen`) y 'fit' (color real llevado al tono del adorno: cactus, barquillo, troncos). Solo con «Peluche mejorado» y no en ultra ligero. Dibujos por cuadro en la superficie (Baja): +18 a +33 (bosque 71→89, playa 115→148), muy por debajo de la isla (~314). En inglés «Plush enhanced» |
| Pixel art | Tamaño de cuadritos (Chicos, Medianos, **Grandes** de fábrica) y 6 filtros: Natural, Atardecer pastel, 16 bits, Retro, Otoño cálido, Noche azul |
| Caricatura | Orillas de dibujo animado |
| Neón | Lo claro y de color brilla; los carteles se ven como letreros de luz |
| Crayones | Tipo de trazo: Crayón suave, Crayón fuerte o Dibujo de niño |

Los letreros siempre se pueden leer. En teléfonos viejos que no pueden, sale «Tu teléfono no puede mostrar este estilo». En Baja y Mínima, Caricatura y Neón usan una versión ligera.

Código: `DEFAULTS`, `settings`, `applySettings`, `SCRHZ`, `SPL` (sencillos), `vstyle`, `pxSize`, `pxFilter`, `crTrazo`, `I18N`.

---

## 4. Monedas: cómo se ganan, anuncios y límites del día

Las monedas se guardan en `mundoPelucheMonedas`. En la v124 los precios se multiplicaron ×5 (por eso hay datos viejos con números chicos: el juego los convierte; un guardado de antes de la v124 vale ×5).

### Premios fijos
| Dónde | Premio | Cada cuánto |
|---|---|---|
| Bienvenida (jugador nuevo, guía con manitas) | 100 | Una vez |
| Terminar el tutorial de la casita (Almohadita) | 200 | Una vez |
| Terminar el tutorial del taller (Llantita) | 200 | Una vez |
| Cofre de la pirámide (Desierto) | 100 | 1 al día |
| Cofre de la Isla del Tesoro (isla flotante) | 90 | 1 al día |
| Cuevita del cañón | 75 | 1 al día |
| Tesoro del templo (Isla Selva) | 70 | 1 al día |
| Cofre escondido de la mina | 60 | 1 al día |
| Cofre del barco hundido | 12 a 25 (y a veces una concha) | Cada 30 min (por jugador) |
| Botellas en la orilla | Monedas, un regalito o un mapa del tesoro (22 %) | Cada 6–12 min |
| Planeta dorado del día | 200 | 1 al día |
| Aurora en un planeta (quedarte quieto 5 s) | 30 | 3 al día |
| Cofres de las cuevas de los planetas | 20–60 (+ a veces estrella, geoda o gorro) | 5 al día |
| Cofres de los techos de la Luna Neón | 20–60 (+ a veces estrella o geoda) | 5 al día |
| Los 10 dulces escondidos (Isla Dulce) | 5 por cada uno; al juntarlos todos, 100 + Corona de caramelo dorada | Una vez |
| A alguien le gustó tu casita | 5 | 1 por persona al día |
| Imán o aspiradora del vehículo | 1 por moneda encontrada | Hasta 10 al día |
| Misiones del día | 40 a 90 cada una | 3 al día |
| Medallas de logros | 50 (bronce), 150 (plata), 400 (oro) | Una vez cada una |

### Premios por jugar
| Juego | Premio |
|---|---|
| Minijuegos grandes con jugadores | 1er lugar: 2 × (14 + 3 × jugadores) · 2º: 20 · 3º: 14 · los demás: 8 |
| Minijuegos grandes contra la CPU | Lo mismo × 0.35 (fácil), × 0.5 (normal) o × 0.7 (difícil); mínimo 3 |
| Minijuegos grandes tú solo | Según tu marca, hasta 30; +5 si rompes tu récord. «¡Al número!» tú solo: 2 por acierto |
| Juegos de la feria | Canasta: 1 por canasta (+3 con 10 y +3 con 15) · Bateo: tus puntos (+4 con 8 golpes) · Baile: puntos ÷ 9 · Topos: golpes × 0.6 · Hockey: ganar 12, empatar 6, perder 4 (si el rival se va: 6 / 3) · Rueda de la fortuna y Carrusel: son paseos, sin monedas |
| Partido de fútbol o de béisbol | Ganar 80 · empatar 50 · perder 30 |

### Vender
Ver la sección 14: peces (Tortu y Gavin), minerales y cosas del espacio (Topo y Michi galáctico), cosechas (Fresita), frutas (Tucán, puesto de la Selva), dulces (Cubito de gomita, puesto de dulces), conchas (Tortu).

### Anuncios con premio
- **Nunca sale un anuncio solo**: solo si alguien toca un botón ▶. **Máximo 30 al día** (`ADS.MAX`).
- **«▶ ¿El doble?»** sale en todos lados donde ganas monedas, sin límite aparte: dentro del aviso de monedas (dura 30 s, con ✕; un toque no lo quita) o dentro de la ventana de resultados (dice «✓ Doblado» al usarlo). Los demás avisos duran 10 s y se quitan con un toque.
- **En la tienda:** 1 anuncio por cada 100 monedas del precio (máximo 4) para ropa, mascotas, piezas de casitas y de coches, tablas de surf y motos. **Sin anuncios:** picos de la mina, casas listas y semillas.
- Al entrenar en los estadios: «▶ Ver un video para ×2» lo que subiste.
- En la web no hay anuncios de verdad: en su lugar sale un «ratito de juego» (`ADS`, v178). Para probar los de prueba: `?anuncios=prueba` o 5 toques a la versión en el menú. En la app los anuncios son **de verdad desde la v313** (`pruebas:false` en `app/config.json`; con `true` se apagan). Ver la sección 23.
- Un adulto los puede apagar (Para papás → Anuncios con premio).

### Límites del día (se reinician a medianoche)
| Qué | Límite |
|---|---|
| Anuncios ▶ | 30 |
| Estrellas fugaces | 15 (después, las de la isla son de juguete) |
| Auroras con premio | 3 |
| Fragmentos de meteorito | 15 |
| Piedras de volcán | 15 |
| Cofres de cuevas en planetas | 5 en total |
| Monedas del imán/aspiradora del vehículo | 10 |
| Cofres de los techos de la Luna Neón | 5 en total |
| Cofres fijos de la isla | 1 cada uno |

Código: `addCoins`, `coinNote`, `adOffer`, `adDoubleBtn`, `ADS`, `shopAdMini`, `arResult`, `cpuCoinK`, `endMini`, `fbEndResult`, `bbmEndFx`, `openChest`, `wrkOpen`, `jiChestOpen`, `tutEnd`, `hOwnerLikes`, `BOT` (botellas), `EV` (eventos), `PCV` (cuevas).

---

## 5. Tu peluche: los 4 avatares y la tienda (Personalizar)

Se escoge en **Personalizar → Cuerpo** (gratis, se cambia cuando quieras). La tienda **solo muestra la ropa del avatar que traes puesto**; cada avatar tiene su propia ropa. Lo que compras lo ven todos en la sala.

| Avatar | Cómo es | Qué se personaliza |
|---|---|---|
| **Frijolito** | El peluche frijol original (en inglés «Beanlet») | Color (el de tu perfil), Colores especiales, Texturas y su ropa |
| **Chibi** | Cabeza enorme, cuerpo chico, estilo anime; tela lisa; lleva boca | Piel, ojos, peinado, color de cabello, cejas, boca, mejillas, orejitas, ropa, gorros y accesorios |
| **Amigurumi** | Tejido de estambre, más alto y delgado, con naricita | Igual que el Chibi (sin boca) |
| **Cubito** | Todo de cubitos de 3 cm (cabello, ropa y zapatos en relieve; la cara en pixel art plano) | 2 estilos (redondeado o cuadrado; de lejos siempre cuadrado), 16 tonos de piel, 8 caras, 6 peinados, 10 colores de cabello, ropa, gorros y accesorios |

Detalles de los avatares:
- El Chibi y el Cubito parpadean (cada 2–6 s) y, quietos 2.5 s, mecen los brazos y miran alrededor.
- Las faldas y vestidos del Cubito se mueven con las piernas y llevan un short debajo; las capas también se mueven.
- «Sacar la lengua» es solo del Frijolito; «Sentarse» es del Chibi.
- Manos sin dedos (redondas). Con el Cubito, los objetos de la mano (arco, linterna, pico, objetos especiales) son de cubitos y se agarran con el puño.
- Tu peluche se mancha con sustancias (lodo, miel, pintura, slime, arena mojada, espuma) en el punto exacto donde lo tocan; se quita con el tiempo o en el agua; los amigos lo ven (sección 20).

### Cuántas cosas hay por avatar
| Sección | Frijolito | Chibi | Amigurumi | Cubito |
|---|---|---|---|---|
| Piel / tono | — (usa tu color) | 100 (6 gratis) | 100 (6 gratis) | 16 (gratis) |
| Ojos / cara | — | 100 (5 gratis) | 100 (4 gratis) | 8 caras (gratis) |
| Peinado | — | 100 (4 gratis) | 100 (4 gratis) | 6 (gratis) |
| Color de cabello | — | 100 (5 gratis) | 100 (5 gratis) | 10 (gratis) |
| Cejas | — | 100 (4 gratis) | 100 (4 gratis) | — |
| Boca | — | 100 (4 gratis) | — | — |
| Mejillas | — | 100 (4 gratis) | 100 (4 gratis) | — |
| Orejitas | — | 100 (4 gratis) | 100 (4 gratis) | — |
| Arriba | Sudaderas 61 · Camisas 64 · Suéteres 64 | 100 (4 gratis) | 100 (4 gratis) | 140 (44 gratis) |
| Abajo | — | 100 (4 gratis) | 100 (4 gratis) | 140 (44 gratis) |
| Zapatos | Zapatos 62 · Calcetines 58 | 100 (4 gratis) | 100 (4 gratis) | 120 (24 gratis) |
| Gorros | Gorras 89 (4 solo se ganan) | 113 (4 gratis y 3 que solo se ganan) | 113 (igual) | 113 (igual) |
| Accesorios | Gafas 56 · Guantes 59 | 110 (4 gratis) | 110 (4 gratis) | 110 (4 gratis) |
| Especial | Colores especiales 48 · Texturas 49 | — | — | Estilo (2) |

### Precios
| Sección | Precio (monedas) |
|---|---|
| Ropa del Chibi, Amigurumi y Cubito | De 0 a 110 según la pieza (arriba hasta 100, abajo y zapatos hasta 80, gorros y accesorios hasta 110, piel y cabello hasta 60, ojos hasta 80, cejas y boca hasta 40, mejillas hasta 50, orejitas hasta 80, peinado hasta 100) |
| Sudaderas (Frijolito) | 50–100 |
| Camisas | 30–80 |
| Suéteres | 55–100 |
| Gorras | 35–150 (las 4 de 0 no se venden: solo se ganan) |
| Guantes | 20–75 |
| Calcetines | 15–40 |
| Zapatos | 25–90 |
| Gafas | 40–80 |
| Colores especiales (neón, etc.) | 75–200 |
| Texturas (metálico, oro, brillantina, galaxia…) | 100–190 |

- Piezas que **solo se ganan** (no se compran): la **Gorra del arcade** (120 boletos) y la **Corona de Mundo Peluche** (220 boletos), del Mostrador de premios (v318; con una compra sirven para los 4 avatares); el **Gorro de hongo brillante** (uno por avatar; premio raro de los cofres de las cuevas de los planetas; en el Frijolito tiene su propio tipo `mushglow`, aparte de los gorros de hongo de siempre `mushroom`) y la **Corona de caramelo dorada** (los 10 dulces escondidos de la Isla Dulce).
- Hay 18 piezas «de dulce» (marcadas `dulce`): ropa con tema de la Isla Dulce.
- En la tienda: «✨ Nuevo», «Lo mío», «Me alcanza», tocar para probarse, fotos 3D sin fondo de cada prenda, y botones ▶ para conseguirla con anuncios.

Código: `SHOP`, `SHOP_CATS`, `SHOP_BY`, `SLOT_OF`, `OUT_SLOTS`, `wardrobe`, `applyOutfit`, `avatarShape`, `chibiClothes`, `cbLook`, `CB_HAT`, `itemPhoto`, `renderShop`, `shopKeep`, `grantItem`.

---

## 6. Gestos, globos de pintura, pantallas de carga y perfil

### Gestos (13; se ponen en la ruedita)
| Gesto | Precio |
|---|---|
| Saludar, Sentarse | Gratis |
| Pensar | 180 |
| Aplaudir, Abrazo | 210 |
| Sacar la lengua (solo Frijolito), Vuelta de peluche, Comer una manzana, Siesta | 240 |
| Saltar la cuerda | 270 |
| Bailecito feliz, Celebrar, Baile robot | 300 |

Para hacer un gesto hay que estar quieto en el suelo. El botón «Saludar» es un atajo al gesto que escojas.

### Globos de pintura (20; se lanzan desde la ruedita y dejan una mancha)
Estrella (gratis) · Flor, Corazón, Carita feliz, Huellita, Pececito, Hongo, Nube, Rayo, Sandía, Trébol, Notas musicales (150) · Arcoíris, Cohete, Gatito, Mariposa, Luna, Planeta (180) · Dinosaurio, Frijolito (210).

### Pantallas de carga (15)
Clásica (gratis) · Atardecer en la playa, Noche estrellada, Feria, Lluvia de dulces, Bosque de hongos, Muñeco de nieve, Fondo del mar, Jardín, Tormenta, Galletas, Lluvia (120) · Castillo de pastel, Espacio y planetas, La isla y sus vecinas (150). En la tienda se ven como póster.

### Perfil (antes «placa»; 73 cosas)
Sobre cada peluche sale una placa con la **foto real de tu peluche** y tu nombre. La misma foto sale en las tarjetas del béisbol.

| Cosa | Cuántas | Precios |
|---|---|---|
| Marcos | 25 (blanco gratis; el **Marco de fiesta** no se vende: se gana con 3 fiestas, v310) | 100 a 600 (galaxia y arcoíris, 600) |
| Letras | 12 (redondita gratis) | 200 a 500 (brillos, arcoíris, neón: 500) |
| Franjas | 15 (crema gratis) | 100 a 500 (arcoíris y galaxia, 500) |
| Stickers | 21 (incluye «Sin sticker»; el de **Botón dorado** no se vende: uno por cada fiesta ganada, v310) | 50 a 300 (diamante, 300); **se compran por pieza** (cada compra suma 1) |

- Ojo con los precios: en `PL_DEF` (y en `ESP_DEF`) están los de antes de la v124; la tienda los multiplica ×5 al crear cada artículo. El precio que se cobra es el de `SHOP`.
- «📸 Tomar foto»: escoges el ángulo (girar, subir/bajar, acercar).
- «✏️ Acomodar stickers»: hasta **10** pegados, con tamaño y giro.
- Tu propia placa solo se ve si prendes «Ver mi nombre» (o en un partido de béisbol).
- Con «Otros jugadores sencillos», las placas de los demás usan un dibujito.

Código: `GESTS`, `GEST_DEF`, `PAINTS`, `PBALL`, `LC_BG`, `PL_DEF`, `PLATE`, `plateTexture`, `plushPhoto`, `PLF`, `PLS`, `PL_MAXSTK`.

---

## 7. Objetos especiales, traje de astronauta y cohetes de colores

### Objetos especiales (18; Personalizar → ✨ Objetos especiales)
Se compran una vez, **van al inventario** y se usan **con el objeto en la mano** (botoncito redondo). Las botas, el jetpack y los goggles también se pueden traer **puestos** (v316, sección 9). No funcionan en minijuegos grandes, fútbol, béisbol, coche, nadando ni en el espacio; sí en el Modo libre (no al probar un minijuego).

| Objeto | Precio | Qué hace |
|---|---|---|
| Bandera | 100 | Plántala y regresa ahí desde el mapa (también en planetas) |
| Linterna | 100 | Alumbra de noche y en la mina; la luz se detiene en las paredes |
| Arco | 150 | Te engancha a las cosas; sirve para subir a las islas flotantes (dianas rojas y blancas) |
| Lanzador de confeti | 150 | Lluvia de confeti en abanico |
| Pelota para tu mascota | 150 | La lanzas y tu mascota te la trae en la boca |
| Bote de burbujas | 200 | 7 burbujas que se revientan al tocarlas |
| Paraguas | 200 | Bajas planeando despacito |
| Globo de mano | 200 | Te eleva 2.2 s y bajas flotando |
| Brocha mágica | 200 | Deja huellitas de colores 8 s |
| Varita de chispitas | 200 | Rastro de estrellitas |
| Bumerán | 250 | Da una vuelta y regresa a tu mano; revienta burbujas |
| Cajita musical | 250 | Toca 8 notas (filita de notas; los amigos lo oyen) |
| Trompetita | 250 | Toca 8 notas |
| Botas saltarinas | 300 | Modo saltarín: tus saltos son súper saltos (~4.5 m) |
| Botas veloces | 300 | Turbo prendido o apagado, sin límite |
| Goggles de buzo | 300 | (v316) Al comprarlos ya los traes puestos en la cabeza (sección 9). Se bajan solitos al sumergirte (mar de la isla y cualquier líquido de los planetas) y se ve mucho más lejos y menos oscuro; tus amigos te los ven puestos |
| Botas de gecko | 400 | Caminas por paredes y techos (patitas de gecko) |
| Jetpack | 60 estrellas fugaces (con el Michi galáctico) | Mantén «Saltar» en el aire para subir; 3.2 s de combustible que se recarga en el piso; hasta 13 m sobre el piso |

- Quien jugaba antes de la v289 recibió gratis el arco, la bandera y la linterna una vez.
- Los amigos ven tus objetos (presencia `eo`, 13 números). Los goggles de buzo puestos van en `bz`.

### Traje de astronauta (Personalizar → Astronauta; para los 4 avatares)
| Traje | Precio |
|---|---|
| Traje de astronauta | 200 monedas |
| Clásico, Galaxia, Lunar, Solar | 15 estrellas fugaces cada uno (solo con el Michi galáctico; en la tienda se prueban pero no se compran) |

El traje tapa ropa, gorro, peinado y orejitas (quedan gafas, cara y lo de la mano). Con el jetpack en la mano se esconde la mochila del traje.

### Cohetes de colores (4; con el Michi galáctico)
Cohete caramelo, Cohete cometa, Cohete de peluche y Cohete dorado: **20 estrellas** cada uno. Tus amigos ven el tuyo.

Código: `ESP_DEF`, `ESP`, `espMine`, `espAllowed`, `espPres`, `espParse`, `ASTRO`, `astroBuild`, `RK_SKINS`, `rkSkin`, `stnBuySuit`, `stnBuyRk`.

---

## 8. Mascotas

**24 mascotas.** Se compran en Personalizar → Mascotas, se les pone nombre y te siguen (también nadando, en el carrito y en la patineta). Tus amigos ven tu mascota y su nombre.

| Precio | Mascotas |
|---|---|
| 240 | Pollito |
| 270 | Ranita, Patito, Ratoncito |
| 300 | Cerdito, Caracol |
| 330 | Conejito, Gatito, Perrito, Mariquita, Hámster |
| 360 | Zorrito |
| 390 | Pingüino, Abejita |
| 420 | Tortuguita, Búho, Ovejita |
| 450 | Koala, Lorito |
| 480 | Osito panda |
| 660 | Unicornio |
| 720 | Dragoncito |
| 40 estrellas | **Estrellita** (estrella gordita que brilla; solo con el Michi galáctico) |
| 50 estrellas | **Perrito galáctico** (con el Michi; también corre por la estación aunque ya lo tengas) |

- Con la **Pelota para tu mascota** (objeto especial) tu mascota la persigue y te la trae.
- **Regla de Roger sobre los ojos:**
  - Los **animales del mundo** (los que andan sueltos por la isla, el mar, el bosque, el desierto y las islas; también las mascotas) llevan **ojitos saltones** (como ositos de gomita), visibles solo de cerca. Así debe ser todo animal nuevo.
  - Los **personajes que atienden** (Tortu, Topo, Fresita, Gavin, el Tucán, el Cubito de gomita, el Michi galáctico) **no** son «criaturas»: llevan **ojitos ovalados como los del frijolito** (o los suyos propios, como el Michi), no ojitos saltones.

- **Mascotas con su animalito nuevo (v315, en borrador; 20 dic, idea de Roger: «reutilizar lo que ya tenemos»):** las 8 mascotas que ya tenían su animalito nuevo en el mundo usan esa misma figura (una sola piel suave con huesitos y ojitos saltones de manualidades), con los colores de la mascota: **conejito, gatito, cerdito, ovejita, patito, pingüino, ranita y búho**. Caminan moviendo sus patitas como los del mundo (el conejito y la ranita a saltitos, el patito y el pingüino de ladito, el búho voltea a los lados y aletea al saltar; en el agua el patito patalea y el pingüino rema con sus aletas). Las otras 16 (pollito, perrito, abejita, tortuguita, osito panda, unicornio, dragoncito, zorrito, ratoncito, koala, lorito, mariquita, caracol, hámster, Estrellita y perrito galáctico) ya se hicieron en la v315, una por una (ver abajo; la Estrellita se quedó como estaba y la tortuguita es Cuco en chiquito).

- **Perrito nuevo (v315, en borrador; 20 dic):** primera mascota del grupo B, con su hoja de 6 vistas y su mapa de partes. Una sola piel suave caramelo con hocico, pecho, pancita y plantitas crema, **orejas largas café oscuro que cuelgan**, **parche café oscuro en el ojo izquierdo** (un óvalo parejito alrededor del ojito), nariz café oscuro, **collar rojo** un poquito levantado, colita parada y costura al centro (sin boca, aunque la IA le dibujó una costurita). Camina en cruz, las orejas se mecen y mueve la colita (más rápido al caminar). Coincide: frente 95 %, atrás 93 %, perfiles 94 %, arriba 76 %, abajo 70 % (la IA dibujó arriba y abajo distinto). Siguen 15 del grupo B.
- **Zorrito nuevo (v315, en borrador; 20 dic):** con su hoja de 6 vistas y su mapa. Una sola piel suave naranja con **cachetes esponjados** y hocico blancos, orejas en pico con su blanco adentro, naricita negra, pecho y pancita blancos, **calcetines café en las 4 patitas** (columnitas derechas hasta el piso) y la **cola esponjada** con la puntita blanca en piquitos. Camina en cruz y la colota se mece despacito. Coincide: frente 92 %, atrás 92 %, perfiles 91 %, arriba 84 %, abajo 81 %. Siguen 14 del grupo B.
- **Ratoncito nuevo (v315, en borrador; 20 dic):** con su hoja de 6 vistas y su mapa. Una sola piel suave gris con cachetes gorditos, hocico crema con naricita rosita, **orejotas redondas** con su rosita adentro, pancita crema, patitas rositas y la **cola larga y delgadita rosita**. **Bigotitos 3D** (Roger los quiso como los de antes): 3 de cada lado, de cordoncito blanco un poquito gruesito, pegados al huesito de la cabeza (se mueven con ella) y **se esconden a más de 8 m** (ahí ya no se distinguen y parpadeaban). Coincide: frente 96 %, atrás 95 %, perfiles 94 %, arriba 89 %, abajo 88 %. Siguen 13 del grupo B.
- **Hámster nuevo (v315, en borrador; 20 dic):** con su hoja de 6 vistas y su mapa. Una **bolita** suave color durazno sin cuello, con **cachetotes** y hocico crema, naricita rosita, orejitas redondas con su rosita adentro, pancita crema, patitas cortitas rositas y **colita de pompón** crema. Camina con **pasitos cortos y seguidos con un rebotito** y menea la colita. Coincide: frente 93 %, atrás 94 %, perfiles 94 %, arriba 93 %, abajo 92 %. Siguen 12 del grupo B.
- **Osito panda nuevo (v315, en borrador; 20 dic):** con su hoja de 6 vistas y su mapa. Una sola piel suave blanca con **parches negros ovalados e inclinados** en los dos ojos, orejitas negras, hocico blanco con naricita negra, la **banda negra de los hombros** (idea de Claude, como los pandas de verdad: cruza el pecho, se une a las patitas de adelante y pasa delgadita por la espalda), las 4 patitas negras (lo negro sube parejo hasta la banda, que es un anillo con la orilla recta; el pecho es negro y la pancita blanca empieza detrás, como la foto vista desde abajo: Roger vio una cuñita blanca en el hombro y luego una orilla chueca con un puntito negro, y se arreglaron) y la colita de pompón blanco. Coincide: frente 92 %, atrás 93 %, perfiles 91 %, arriba 88 %, abajo 88 %. Siguen 11 del grupo B.
- **Koala nuevo (v315, en borrador; 20 dic):** con su hoja de 6 vistas y su mapa. Una sola piel suave **gris azulado** con **orejotas redondas y esponjadas** (miran un poquito al frente) con su blanco adentro, la **nariz grande gris oscuro como frijolito** (un poquito más ancha abajo), la barbilla, el pecho y la pancita blancos, y **huellitas gris oscuro** en las 4 plantas (una almohadita y 3 deditos; las garritas de la hoja no, porque no se distinguirían). Sin cola. Camina en cruz y las orejotas se mecen. Coincide: frente 95 %, atrás 96 %, perfiles 94 %, arriba 86 %, abajo 85 % (arriba y abajo la IA dibujó las orejas acostadas). Siguen 10 del grupo B.
- **Pollito nuevo (v315, en borrador; 20 dic):** primera mascota del grupo B **de 2 patitas**, con su hoja de 6 vistas y su mapa. Una sola piel suave amarilla, **bolita de huevo sin cuello**, copetito de 3 plumitas, pico naranja en piquito (cerradito, sin boca), **alitas de fieltro** un poquito más fuertes de color con **3 puntitas redondas** atrás y abajo, **colita de 3 plumitas en abanico** y piernitas naranjas delgaditas con 3 deditos. Costura al centro, del frente a la espalda. Camina **de ladito** moviendo las piernitas, da saltitos (como antes) y **aletea al saltar**; quieto voltea a los lados y menea la colita. Coincide: frente 91 %, atrás 91 %, perfiles 90 %, arriba 90 %, abajo 90 %. Siguen 9 del grupo B.
- **Abejita nueva (v315, en borrador; 20 dic):** con su hoja de 6 vistas y su mapa (la IA pintó lo amarillo de naranja y las rayas de azul, al revés: se leyó al revés y no hizo falta repetirlo). Una sola piel suave amarilla con **cabeza redonda**, cuerpo de huevito con **2 rayas gris oscuro que le dan la vuelta** (anillos parejitos), 2 antenitas con su bolita y el aguijón chiquito; sin patitas (siempre vuela). **Alas** (Roger: las primeras, redondas y de lado, se veían peores que las de antes): hojitas lisitas, angostas en la raíz y anchas y redonditas en la punta, que nacen arriba de la espalda y se abren hacia los lados subiendo un poco, **blancas un poquito transparentes con su costurita** en la orilla; van aparte del cuerpo (las 2 en 1 dibujo). **Aletea rapidito todo el tiempo**, las **antenitas se mecen como resortito** y flota subiendo y bajando suavecito. Coincide (con las primeras alas): frente 87 %, atrás 87 %, perfiles 82 %, arriba 83 %, abajo 84 % (la IA dibujó las alas distinto en cada vista: de lado se ven las dos, una detrás de otra, más altas). Siguen 8 del grupo B.
- **Tortuguita = Cuco en chiquito (v315, en borrador; 21 dic):** idea de Roger: en vez de hacerle hoja nueva, la tortuguita (que ya se llamaba «Cuquito» de cajón) usa **el mismo modelo de Cuco** (como el mini Cuco de la pecera), con su caparazón, su panza, su piel con la mancha roja, **sus ojitos (no saltones) y su sonrisa**, como pidió Roger. Camina moviendo las patitas (en el agua rema), voltea a verte, parpadea y menea la colita. El caparazón también hace sombra. Pesa más que las otras mascotas (unos 10 mil triángulos y 9 dibujos), pero es una sola. Siguen 7 del grupo B.
- **Unicornio nuevo (v315, en borrador; 21 dic):** con su hoja de 6 vistas y su mapa. Una sola piel suave blanca con **hocico rosa** y 2 naricitas de rayita, **cuerno dorado en espiral** (con su rayita más oscura), orejitas en pico con su rosa adentro, **melena y cola de mechones arcoíris pastel** (rosa, amarillo, menta, azul y lila). Roger pidió revisarlas a detalle: hechas con la piel salían bloquecitos con picos, en columna y con el color cortado; ahora van **aparte**: cada mechón es un rollito de fieltro curvo, ancho a la mitad y redondito hasta la punta, un poquito aplanado y **de un solo color**. La melena (Roger: que cubra hasta el cuerno): nace **justo detrás del cuerno** y baja hasta la cruz con 9 mechones **en zigzag** (uno cae a cada lado; los de la coronilla se van más hacia atrás para no subirse a las orejas), más el copetito: uno rosa y uno menta que **nacen de la melena detrás del cuerno** y pasan por los lados de su base (Roger: estaban sueltos), y uno chiquito lila detrás. La cola nace **al final del anca**, delgadita en la raíz, sube poquito y cae (antes nacía sobre el lomo y hacía jorobita). **El bulto detrás de las patas traseras** (Roger): el cuerpo seguía de largo detrás de las patas como una bola, porque al ajustar los huesitos la cola no contaba y el cuerpo crecía para rellenar su lugar. Ahora la cola cuenta como fondo donde queda afuera del cuerpo y el anca baja derechito a la pata de atrás, como la hoja. La cola: 4 mechones en capas que salen de arriba del anca, se arquean hacia atrás y caen y **pezuñas doradas clarito**. Camina en cruz, se le mecen las orejas y la cola. Coincide: atrás 93 %, perfiles 86 %, arriba 84 %, abajo 82 % y frente 69 % (de frente la IA dibujó la cola asomando de un lado y el contorno sale corrido). Siguen 6 del grupo B.
- **Dragoncito nuevo (v315, en borrador; 21 dic):** con su hoja de 6 vistas y su mapa. Una sola piel suave **verde** con **hocico amarillo clarito** y 2 naricitas, **2 cuernitos crema**, **pancita amarilla con rayitas cosidas** de lado a lado (también por abajo de la cola, sin hacer anillos), una **hilera de picos naranjas** gorditos con la puntita redonda que va de la coronilla (uno se asoma de frente) hasta la cola, más chiquitos hacia la punta, y la **puntita de corazón naranja** (un corazón de verdad, gordito, con sus dos bolitas; mira hacia atrás y hacia arriba para que se vea de atrás y de arriba). **Alas de murciélago** aparte (las 2 en 1 dibujo): la forma de la hoja con sus ondas abajo, de fieltro verde oscuro gruesito, con **3 varillas cosidas** de los dos lados; giradas y recostadas hacia atrás (la IA las dibujó distinto en cada vista: así se ven de frente, de lado y de arriba). **Vuela** como antes: aletea todo el tiempo, las patitas cuelgan y patalean poquito, la cola se mece y voltea a verte. Coincide (con las alas): frente 90 %, atrás 86 %, perfiles 86 %, arriba 75 %, abajo 72 % (arriba y abajo la IA dibujó las alas más adelante y abiertas y la panza más cortita). Siguen 5 del grupo B.
- **Lorito nuevo (v315, en borrador; 21 dic):** de 2 patitas, con su hoja de 6 vistas y su mapa (como es verde brillante, **la hoja va con fondo magenta** y el mapa con el verde de siempre, como la lagartija). Una sola piel suave: **cabeza roja redonda** con su **copetito de 3 plumitas** rojas en abanico hacia atrás, **pico amarillo ganchudo** (cerradito, sin boca: es la silueta de lado del dibujo con su ancho de frente, gordita y de orillas redondas), cuerpo verde con la **pancita amarilla** pintada solo de frente (Roger: desde abajo se pintaba una tira amarilla que cortaba lo verde redondito de abajo de la barriga), **alas** verdes gorditas pegaditas a los lados (Roger vio una rayita entre el ala y el cuerpo, de arriba a abajo: ahora el ala no se separa y se une suavecito; de las 2 maneras que le mostré eligió la que deja el cuerpo igual de delgadito) con una **banda de plumitas amarillas** de orilla en ondas y 3 plumitas en la punta, **cola larga de 3 plumas** verdes con la puntita amarilla y piernitas amarillas con **2 deditos adelante y uno atrás**. Costura al centro, del frente a la espalda. Salta como antes, camina de ladito, **aletea al saltar**, voltea a los lados y **asiente con la cabeza** cuando está quieto, y menea la cola. Coincide: frente 89 %, atrás 87 %, perfiles 86 %, arriba 84 %, abajo 79 %. Siguen 4 del grupo B.
- **Mariquita nueva (v315, en borrador; 21 dic):** con su hoja de 6 vistas y su mapa. Una sola piel suave: **caparazón rojo en domo** con su orillita redonda, **6 puntitos negros redondos** (3 de cada lado, tomados de la vista de arriba: pintados desde cada vista salían repetidos y estirados) y la **costura del centro** donde se juntan sus dos mitades; **cabeza negra redonda** con 2 **antenitas de bolita** y ojitos saltones, **panza negra** abajo y **6 patitas negras gorditas**. Las **2 alitas de fieltro blanco** se asoman por abajo de la orilla de atrás del caparazón y van aparte (como las de la abejita, pero sin transparencia). **Vuela** como antes: las alitas aletean rapidito, las patitas se mueven poquito, las antenitas se mecen y voltea a verte. Coincide: frente 91 %, atrás 93 %, perfiles 88 %, arriba 85 %, abajo 86 % (las alitas no cuentan: van aparte). Siguen 3 del grupo B.
- **Caracol nuevo (v315, en borrador; 21 dic):** con su hoja de 6 vistas y su mapa. Una sola piel suave **verde clarito**: cuerpo largo y bajito que se afina hasta la colita, con una **faldita** aplanada en la planta (un verde un poquito más fuerte abajo), **cabeza redonda levantada** con **2 palitos de bolita** donde van los ojitos saltones, y la **concha redonda naranja** con su **espiral café cosida** de los dos lados (un cordoncito, como las costuras, sacado de la rayita de la hoja vista de lado). Costura al centro de la cabeza y del cuerpo. Se arrastra despacito como antes: el cuerpo se estira y se encoge, la colita hace una onda, voltea a verte y se le mecen los palitos de los ojos. Coincide: frente 88 %, atrás 74 %, perfiles 92 %, arriba 83 %, abajo 86 % (de atrás la IA lo dibujó más chico y con la concha más angosta). Siguen 2 del grupo B.
- **Estrellita (21 dic):** Roger decidió dejarla como está: ya es una sola pieza suave y redondita y se ve bonita (su puntito blanco arriba del ojo es un brillito a propósito).
- **Perrito galáctico nuevo (v315, en borrador; 21 dic):** con su hoja de 6 vistas y su mapa (verde limón: la hoja va con **fondo magenta** y el mapa con el verde de siempre). Una sola piel suave **verde limón** (hecho a partir del perrito): cabeza redonda con cachetes, **hocico verde clarito** con su **nariz verde oscuro**, **orejas largas verde oscuro** que cuelgan, **2 antenitas de bolita**, pecho y pancita verde clarito, patitas gorditas, colita y **3 estrellitas amarillas de 5 picos** en fila sobre el lomo (como se ven desde arriba). Costura al centro de la cabeza y del lomo. Camina como los otros perritos (en cruz, se le mecen las orejas y mueve la colita) y le **tiemblan las antenitas**. Coincide: frente 94 %, atrás 91 %, perfiles 92 %, arriba 78 %, abajo 77 % (arriba y abajo la IA dibujó las orejas abiertas hacia los lados). **Con esto quedan todas las mascotas del grupo B.**
- **Los que atienden con el método nuevo (21 dic, Roger):** Tortu se queda como está (Roger probó la hoja y no cambiaba mucho); Fresita, Cubito de gomita y Gavin también. Se rehacen **Topo, Tucán y Michi galáctico**. Después, las criaturas de las 2 lunas (Luna de queso: ratoncito, gusanito y caracol de galleta; Luna Neón: medusa, robotito y gatito de neón; las lucecitas pixel se quedan).
- **Topo nuevo (v315, en borrador; 21 dic):** con su hoja de 6 vistas y su mapa. Una sola piel suave café con huesitos: cabeza con el **hocico clarito** y su **nariz rosa**, **casco amarillo** (cúpula con su ala) con la **cajita de la lamparita** y su vidrio que **se prende de noche** (como antes), cuerpo de pera con lo **clarito del pecho** entre los tirantes, **overol de mezclilla** (con sus tirantes, pintado desde cada vista), **manitas, pies y colita rosas**, **ojitos de frijolito** que parpadean, **bigotitos de hilo** y la **pala** (mango de madera y pala de metal) en una mano. Sin boca, como la hoja (el de antes tenía sonrisita con dientitos). **Saluda** con el otro brazo cuando te acercas, como antes. 4 dibujos: la piel, los ojitos, el vidrio y la pala (antes 5). Coincide: frente 86 %, atrás 86 %, perfiles 91 %, arriba 73 %, abajo 86 % (arriba la IA dibujó el casco más grande y los brazos más abiertos).
- **Tucán nuevo (v315, en borrador; 21 dic):** el que atiende las frutas de la Isla Selva, con su hoja de 6 vistas y su mapa. Una sola piel suave negra con huesitos: **cara y pecho amarillos**, la **banda roja** bajo el pecho, el **picote naranja** con su **punta oscura**, **anillos azul clarito** alrededor de los ojitos, **alas grandes** pegadas a los lados (del hombro casi a la cola), **colita** de plumas y **patitas azul clarito**. **Ojitos de frijolito** que parpadean. Sin boca. Hace lo mismo que antes: **saluda con un ala** cuando te acercas, **aletea y asiente** cuando le vendes y menea la colita. 2 dibujos: la piel y los ojitos (antes 5). Coincide: frente 89 %, atrás 86 %, perfiles 90 %, arriba 70 %, abajo 85 % (arriba la IA dibujó las alas más abiertas).
- **Michi galáctico nuevo (v315, en borrador; 21 dic):** el que atiende la tienda de la estación, con su hoja de 6 vistas (fondo magenta: es verde) y su mapa. Una sola piel suave verde con huesitos: cabeza ancha con **cachetitos**, **orejas de gato** como las de la hoja (triangulito con la punta redonda, el frente hundidito verde clarito y la espalda gordita; Roger pidió que se parecieran a la hoja), **naricita verde oscuro en triángulo**, **bigotitos de hilo**, 2 **antenitas** con su **bolita que brilla**, **pancita verde clarito**, bracitos y pies con **almohaditas verde oscuro**, y la **colita** con la puntita clarita. **Ojitos de frijolito** un poco más grandes que en la hoja (idea de Roger). El **collar morado** y su **estrellita amarilla con su aro** van **en 3D** (idea de Roger), en una pieza que se mueve solo con el cuerpo. En la espalda, las 4 estrellitas amarillas unidas con hilito y, en medio, **un sol azul que brilla: Galeia en chiquito** (idea de Roger, en lugar de la estrella del centro). La colita sale de abajo de la espalda, al centro, y se enrosca hacia su derecha (Roger: más abajito para no tapar el sol, y centradita con el cuerpo). Sin boca. Hace lo mismo que antes: saluda con el bracito (ahora hacia un lado: el bracito es cortito), parpadea, mece las antenitas y menea la colita. **4 dibujos (antes 25)**, casi los mismos triangulitos. Coincide: frente 90 %, atrás 92 %, perfiles 79 % (en la hoja, de lado la colita sube por detrás y de atrás va bajita hacia un lado: se siguió la de atrás), arriba 62 % y abajo 59 % (la IA lo dibujó como acostado).
- **Ratoncito de queso nuevo (v315, en borrador; 21 dic):** la primera criatura de las lunas, con su hoja de 6 vistas y su mapa. **Todo de queso** (idea de Roger): una sola piel suave amarilla de queso, en 4 patitas, con la cabeza que se afina hacia la **naricita de bolita anaranjada**, **orejotas redondas** anaranjadas por dentro, patas de adelante gorditas, ancas y pies de atrás, la **colita larga de queso de hebra** y **hoyitos de queso de verdad** (7 por lado, hundiditos y anaranjados por dentro, donde y del tamaño que los trae la hoja; quedan parejos de los dos lados). Los **ojos saltones de siempre** (base blanca plana, bolita negra y domo de vidrio, como los de las mascotas; Roger vio que los de antes eran bolitas muy 3D), que se bambolean al caminar; sin boca. Hace lo mismo que antes: camina dando saltitos, corre a esconderse en su hoyo, se asoma por otro y menea la colita. Su **dibujito del libro de criaturas** también es de queso, con hoyitos. 4 dibujos (antes 5), unos 9,000 triangulitos (antes 3,800). Coincide: frente 90 %, atrás 91 %, perfiles 87–89 %, arriba y abajo 75 %. **Retoque del mismo día:** la primera versión tenía hoyitos de más (parecía moteado), la cabeza chata de enfrente y esquinas en los cachetes; ahora la cabeza se afina hacia la nariz como en la hoja.
- **Gusanito de queso nuevo (v315, en borrador; 21 dic):** con su hoja de 6 vistas y su mapa. Una sola piel suave: cabeza grande levantada, 4 pancitas pegaditas y alternadas (queso amarillo y queso anaranjado), 10 hoyitos hundiditos por lado, 2 antenitas con bolita anaranjada, costura al centro, ojos saltones de siempre y sin boca. Al caminar **la ola recorre todo el cuerpo** (cada pancita tiene su huesito) y se le mecen las antenitas y la cabeza. Al acercarte se mete de cabeza bajo el suelo (la colita se hunde al último), deja su montoncito de tierra y sale más allá. Mide lo mismo de largo que el de antes (2.5) y es como el doble de alto. Su dibujito del libro, como el nuevo. 4 dibujos (antes 8), unos 10,200 triangulitos (antes 2,200). Coincide: frente 94 %, atrás 87 %, perfiles 94 %, arriba 87 %, abajo 88 %. De paso se arregló la **colita del ratoncito**, que no se meneaba desde que se hizo el nuevo.
- **Caracol de galleta con queso fundido (v315, en borrador; 21 dic; idea de Roger):** el cuerpo del caracol mascota (sin su concha), de **queso derretido brillosito**: capa derretida en la cabeza, escurrimientos por los lados, gotas colgando de la barbilla y un charquito abajo. Conserva sus **4 galletas saladas** como concha, ahora con **queso fundido entre cada una y arriba escurriendo por las orillas** (idea de Roger). Le **caen gotitas** (se forman, se estiran, caen y se aplastan) y **deja un rastro** de manchitas que se secan en 8 segundos. Camina estirándose y encogiéndose; si te acercas mucho mete la cabeza, se derrite en un charquito y la concha baja. Ojos saltones de siempre en sus palitos. En Mínima: sin gotitas y con la mitad del rastro. Su dibujito del libro, como el nuevo. 6 dibujos (antes 5) más 2 para las gotitas y el rastro de todos; unos 13,900 triangulitos (antes 3,400).
- **Criaturas de la Luna Neón nuevas (v315, en borrador; 21 dic; recicladas, idea de Roger; sin hojas):**
  - **Medusa de neón:** la medusa del mar, transparente y luminosa: campana con olitas y sus líneas de circuito de siempre (con los mismos colores al azar), que se infla y se encoge al nadar; tentáculos y bracitos que ondulan, del color de la campana al de sus líneas, con las puntitas prendidas; y un corazoncito de luz adentro que late. 7 dibujos (antes 11).
  - **Gatito de neón:** el gatito de la isla en morado oscuro, con sus huesitos (camina de verdad): rayas de neón en el lomo, la frente, los cachetes, las patitas y la cola, orejitas por dentro, naricita y puntita de la cola prendidas, de un color al azar; la luz corre en ola por todo el cuerpo. 4 dibujos (antes 6).
  - **Robotito de cable:** diseño propio (Roger quiso ver qué salía sin referencias): cabeza grande con visera y orilla de luz, orejitas de tuerca, brazos y piernas de **cable en resorte** que se estiran, pinzas, botitas con suela de luz, foquito en su antena de resorte y un cable con clavija como colita. En la pantallita del pecho: barritas al pasear, «!» cuando te ve y un corazón cuando te sigue (y levanta los brazos). 6 dibujos (igual que antes), unos 10,100 triangulitos.
  - Los tres con ojos saltones de siempre, hacen lo mismo que antes y tienen su dibujito nuevo en el libro.

- **Revisión completa de la v315 (22 dic; con ideas de «qué no revisan las pruebas»):**
  - **Los ojitos ya no se pierden.** Si tu mascota o un animalito pasaba como un minuto sin verse (ibas en coche, estabas en el espacio o andabas lejos), regresaba **sin ojitos para siempre**, hasta volver a abrir el juego. Pasaba también en la v314 publicada. Los ojitos se dibujan todos juntos desde una lista, y la limpieza de esa lista sacaba también a los que solo estaban escondidos. Ahora solo sale lo que de verdad ya no está en el juego (`googlyTick`, `GOOGLY`).
  - **Menos tirones al salir una mascota o un animalito:** el tamaño de una piel con huesitos se toma de su forma quieta (`pielMide`), no punto por punto con todos sus huesitos.
  - Al cambiar de mascota se suelta también la tabla de sus huesitos (`petDispose`, `petStudio`).
  - **Cada mascota lleva su propia copia de la tela** (`wxCopia`). Las nuevas compartían la tela de los animalitos, que es la misma de las rocas y palmeras del desierto, los muelles y varias casitas; y como a las mascotas se les quita la nieve (v254), al ponerte cualquiera **todo eso dejaba de cubrirse de nieve** (y se tenía que preparar otra vez). Los ojitos saltones van sin nieve desde el principio.
  - Prueba: test_v315_revision (17).

Código: `PETS`, `PET_BY` (aquí se ajustan los precios ×0.6 de la lista original), `pets`, `petFollow`, `makePetInst`, `parsePet`, `googlyEyes`.

---

## 9. Inventario, cofres, cosas en el piso, mapa y banderas

### Inventario
- **25 espacios:** 5 en la barra de abajo + 20 adentro (la mochila de la barra lo abre). Montones de hasta **99**; herramientas y objetos creados, 1 por espacio.
- Lo que va al inventario: herramientas (mapa, arco, bandera, linterna, libro de planetas), objetos especiales, objetos que creaste (`o:`), peces (`pz:`), minerales (`mi:`), semillas (`se:`), cosechas (`co:`), frutas (`fr:`), dulces (`du:`), conchas (`cc:`), estrellas fugaces, polvo de estrella, cristal lunar, piedras de volcán, fragmentos de meteorito, geodas, gemas de la cueva, cristales mágicos y el mapa del tesoro.
- Tocar algo y luego otro espacio lo mueve. El espacio 1 de la barra es el mapa.
- Desde la v316 se ve como un organizador de tela con bolsillitos (sección 2, «Controles de costura»).

### Tu avatar y lo que traes puesto (v316, idea de Roger)
Al abrir el inventario, a la izquierda sale **tu avatar de cuerpo completo** (una foto; se toma otra vez solo si algo cambió; tocarlo lo voltea) con **3 lugares**. Roger pidió primero 5 (con las dos manos) y se decidieron 3 para que los niños chiquitos lo entiendan: la mano ya es la barra.

| Lugar | Qué va | Cómo se usa puesto |
|---|---|---|
| Cabeza (`PU.c`) | Goggles de buzo | Se bajan solitos al sumergirte. Si te los quitas, no sirven |
| Pecho (`PU.p`) | Jetpack | «Saltar» sostenido en el aire. Puesto, solo caes suave si ya volaste (así tus brincos son normales) y su medidor se esconde en el piso cuando está lleno |
| Pies (`PU.z`) | Botas saltarinas, veloces o de gecko (un par) | Su botón sale junto al de lo que traes en la mano (máximo dos botones) |

- **Ponérselo:** tocas el objeto y «Ponérmelo» (o tocas su lugar, que se marca en amarillo). **Quitárselo:** tocas el lugar y «Quitármelo» (o un espacio vacío). Otras botas se cambian solas. Con el inventario lleno se quedan puestas y te avisa ahí mismo.
- **Lo puesto no ocupa espacio** en el inventario y funciona con otra cosa en la mano. Trepando con el gecko no se usa lo de la mano.
- **Desde la barra siguen sirviendo** las botas y el jetpack, como siempre. Si traes unas botas en la mano y otras puestas, mandan las de la mano.
- Donde no funcionan los objetos especiales (minijuegos, partidos, coche, nadando) tampoco funcionan puestos.
- **Se guarda** con el inventario (`mundoPelucheInv`, `p:[goggles,pecho,pies]`) y viaja en el código de progreso. Un guardado de antes: goggles puestos y lo demás donde estaba. **Tus amigos lo ven** (presencia `pto`: [botas 0–3, jetpack 0/1]; los goggles siguen en `bz`).

Código: `PU`, `espPie` y `espJet` (lo que de verdad funciona: mano o puesto), `espActPie`, `puPon`, `puQuita`, `puToca`, `puFoto`, `puRender`, `puPres`, `puParse`. Prueba: test_v316_avatar.

- Los dulces escondidos de la Isla Dulce son una colección «N/10» arriba del inventario (no ocupan espacio).

### Cosas en el piso (regalar)
- Si el inventario está lleno, lo nuevo **cae al piso 15 minutos** (aunque te vayas). Máximo **40 cosas tuyas** en el piso; si pones más, se va la más vieja.
- En una sala, lo que tiras **lo ven todos y cualquiera lo recoge** (así se regalan cosas). Un objeto creado que te regalan llega como copia a Mis creaciones (si tienes menos de 10).
- El mapa del tesoro no se tira ni se guarda en cofres.

### Cofres (muebles de la casita)
| Cofre | Lugares | Precio |
|---|---|---|
| Cofre chico | 10 | 30 |
| Cofre mediano | 20 | 60 |
| Cofre grande | 30 | 100 |

Solo el dueño los abre. «Sacar todo» / «Guardar todo»; mantener presionado pasa todos los de un tipo. Lo que no cupo al cambiar al inventario nuevo (v262) quedó en un «cofre grande de regalo».

### Mapa
- Botón fijo 🗺️. Usa toda la pantalla. Los botones dorados son para **viajar** (44 lugares); los muy juntos se agrupan con un número (tocarlo acerca).
- Al viajar (`teleportTo`) te bajas solo de todo: globo, cohete, avión, camello/juegos del parque, minijuego, arco, y desde v306 también del **coche** (sin animación), la **caña de pescar** se guarda y se corta la **subida al trampolín**. Si agregas algo nuevo en lo que el avatar «queda subido», agrégalo también ahí (prueba `test_v306_viajar`).
- «Más»: tus casitas, la leyenda y tus banderas. «🌌 Espacio»: mapa del espacio, y «🌙 Lunas ▾»: las dos lunas (sección 18). «📖 Fichas»: el Libro de planetas.
- En el Modo libre es «Mapa de tu planicie» (tocar = ir ahí).
- **Acercar y alejar sin tirones (v317, lo vio Roger):** lo fijo del mapa se guarda en cuadritos de 128 píxeles (`MCL`, `mapCuadrito`), en 2 o 3 capas (una por cada acercamiento). Mientras mueves los dedos solo se estiran; donde no alcanzan se ve el mapa completo, menos nítido (`mapFondo`). Al soltar, la capa nítida se pinta por cuadritos, del centro a la orilla, y cada uno sale en cuanto está. Los arbolitos se estampan (`mapArbolitos`: cada color y tamaño se pinta una sola vez). El planeta en 3D de alejar del todo se prepara al abrir el mapa (`globoG`). **Ojo al medir:** el navegador puede guardar lo pintado en un lienzo escondido y pintarlo todo junto al usarlo.
- Una línea guía con flechitas lleva a la placa de un minijuego si llevas un rato cerca sin pisarla (solo hasta que lo juegues una vez).

### Banderas
Con la bandera en la mano la plantas; desde el mapa («Mis banderas») regresas ahí. Se guardan las últimas 12. En planetas, los amigos de la sala también las ven.

Código: `INV`, `INV_N`, `invAdd`, `invDrop`, `ITEMS`, `itTool`, `DR` (piso; `DR_MAX` 40), `drPresence`, `CF` (cofres), `DK_` (`chest:'c'|'m'|'g'`), `drawMap`, `TELEPORTS`, `teleportTo`, `mapClusters`, `MGG` (línea guía), `flags`.

---

## 10. La isla principal, lugar por lugar

La isla creció en v119 (al doble) y en v271 (otra vez, con la forma que dibujó Roger). El centro (castillo, feria, parque, lagos) no se movió; el muelle, el aeropuerto, los minijuegos del mar y las islas lejanas se mudaron a la orilla nueva. Los 43 lugares del viaje rápido están en el mapa.

### Personajes
| Personaje | Dónde | Qué hace |
|---|---|---|
| Tortu | Casita del muelle | Compra peces y conchas; catálogo; vende tablas de surf y motos. Peluchito con disfraz de tortuga (v295: panza con placas cosidas, orilla del caparazón, colita, garritas); te saluda al entrar y al venderle (suena la campanita del mostrador); parpadea solo con los ojitos del peluchito **Mejorado uno por uno (#1, 7 dic):** disfraz de tortuga china de orejas rojas como en las fotos de Roger: cuerpo verde liso, capucha con rayitas amarillas delgadas y la mancha roja alargada detrás del ojo, caparazón abultado con placas cosidas (el mismo dibujo que Cuco), panza amarilla con placas y manchitas, brazos y patas gorditos con garritas en la punta, y sonrisita cosida como el frijolito. |
| Topo | Entrada de la mina | Vende picos; compra minerales, gemas, cristales y cosas del espacio. v295: ojitos ovalados (parpadea), hocico con nariz rosa y bigotes, overol azul con bolsita y tirantes, garritas; la lámpara de su casco se prende de noche; mesita con piedras brillantes y carretilla llena. Te saluda si estás cerca. **Rehecho en la v315** (una sola piel, sin boca; ver la sección 8) |
| Fresita | Isla Granja | Vende semillas y compra cosechas. v295: atiende detrás de su mostrador (parada en un cajón), semillitas en filas, corona de hojas con tallito, canasta de verduras; parpadea y te saluda **Mejorado uno por uno (#3, 7 dic):** piernitas gorditas unidas al cuerpo, sonrisita cosida, sin chapitas, semillitas en hundiditos y un poco desacomodadas; los brazos siguen de tubito. |
| Almohadita | Editor de la casita | Tutorial de la casita |
| Llantita | Taller de vehículos | Tutorial del taller |
| Michi galáctico | Estación espacial | Canje de estrellas y compra cosas del espacio. Saluda y maúlla; v295: colita de gatito continua (un tubito curvo con la puntita clara) que se mueve, y parpadea. **Rehecho en la v315** (una sola piel, collar y estrellita en 3D; ver la sección 8) |
| Gavin (v295) | Muelle del estanque del Bosque | Gaviota: compra peces y tiene el catálogo (sección 13) |
| Cuco | Junto al muelle | Tortuga gigante para pasear; voltea a verte cuando te acercas y parpadea |
| Perrito galáctico | Estación espacial | Corre por ahí; también es mascota. v295: ladra bajito cuando lo acaricias |
| Tucán (v295) | Puesto de frutas de la Isla Selva | Atiende el puesto (le vendes cocos, mangos y plátanos). Tucán de peluche negro con pecho amarillo, anillo azul en los ojos y picote naranja con punta negra; parpadea, te mira, te saluda con el ala y aletea cuando le vendes. **Rehecho en la v315** (una sola piel, patitas azul clarito, sin boca; ver la sección 8) |
| Cubito de gomita (v295) | Puesto de dulces de la Isla Dulce | Atiende el puesto (le vendes paletas, chicles y algodones). Cubito rosa fresa con puntitos blancos de azúcar, ojitos ovalados y sonrisa; parpadea, te saluda con su bracito y tiembla como gelatina cuando le vendes **Mejorado uno por uno (#6, 7 dic):** puntitos de azúcar repartidos en todas las caras, brillito de gomita en las orillas, patitas que se asoman al frente y bracitos de una pieza un poco más largos. |

### Inicio: el Castillo de pastel (donde apareces)
- Muralla redonda de pastel con **4 puertas, 4 torres**, un **segundo piso** (paseo sobre la muralla, se sube por 2 escaleras) y una plaza de glaseado de chocolate llena de dulces (cerezas, chispitas, huellas y manchas de chocolate). Barandales de bastones de caramelo unidos por serpientes de gomita.
- Apareces sobre una **plataforma de galleta**.
- En el segundo piso hay **portales**: arcos de mini bombones que llevan a los lugares del mapa.
- Adentro de la muralla está el **cartel de las Misiones del día** (de chocolate y galleta), donde se reclaman.
- Al lado: el lago del castillo (con cascada, nenúfares) y arriba la Isla Jardín (flotante).
- Código: `CAKE`, `START`, `startSpot`, `QB`, `QB_STYLE='c'`.

### Feria (cerca del castillo)
- 7 juegos (sección 16). De noche se prende con foquitos. Los demás jugadores se ven sentados en los paseos.
- Código: `FAIR`, `MINIS`, `endMini`.

### Parque de juegos y trampolín
- Arena con relieve, **columpios, resbaladilla, pasamanos, animales con resorte y sube y baja** (el sube y baja se mueve solo con 2 personas, con la misma hora para todos).
- **Trampolín gigante** con red, postes acolchados y puerta de cremallera (se abre y cierra desde adentro, o desde afuera si no hay nadie; de fábrica abierta). Mantén «Saltar» al caer para ir más alto; puedes pasar por encima de la red.
- Código: `PARK`, `TR`, `PG_KINDS` (swing, slide, bars, ride, see… y `cjt`, las resbaladillas de Mundo Peluche).

### Pista de carreras y coches
- **5 coches** para manejar (Acelerar, Frenar, Luces, Claxon; puertas que se abren). Ya no hay vueltas cronometradas: se maneja libre por toda la isla (su código, `lapCheck`, ya se quitó).
- Hay un taller de vehículos en la pista (sección 15).
- Código: `cars`, `TRACK`, `iDrive`, `updateCarVisual`.

### Aeropuerto (orilla nueva, estilo del valle)
- Plataforma de tapetes suaves, pista con carriles de arcoíris, helipuertos con orilla de arcoíris, edificio y torre de bloques de colores.
- **2 aviones** (azul con amarillo; rosa con blanco) y **2 helicópteros** (naranja con morado; turquesa con rosa). Avión: acelerar y joystick arriba para despegar. Helicóptero: Subir/Bajar y joystick.
- Código: `AIRPORT`, `aircraft`, `AIR_TYPES`, `iPilot`.

### Globos aerostáticos
- **6 globos** junto al lago, uno por jugador. Joystick para avanzar, Subir y Bajar para la altura. Si uno se queda solo más de 3 minutos, regresa a su lugar. Logro «Globero».
- Código: `BL_ST`, `BL`, `blExit`.

### Cuco, la tortuga gigante
- Tortuga de orejas rojas de peluche, del tamaño de unos 3 coches. Camina en tierra y nada en el agua. **Caben 5 peluches**: el primero que se sube la guía; los demás van sentados en el caparazón.
- Con un pez en la mano, «Darle el pez a Cuco»: se agacha y se lo come (corazones).
- En la casita de Tortu hay una pecera con un **mini Cuco**. Logro «Amigo de Cuco».
- Código: `CU`, `cucoUpdate`, `feedCuco`, `cucoPresence`. Modelo (v313): `CU_PIEL` (caparazón, panza y piel con huesos, empacados), `cuGeo`, `makeTurtle` (los asientos guardan la altura de la tela: `CU_SEATS`).

### Montañas, río, mirador, cañón y cascada (el relieve de v119–v120)
- **Mirador de la cima nevada** (bancas, muñecos de nieve cerca, pinos con nieve) · **cima verde** con banca y bandera · caminitos a las cimas.
- **El río**: nace en un estanque, tiene rápidos, una **cascada** y una poza (se nada). Piedras para cruzar brincando.
- **Arco de piedra** en la meseta. **Cuevita del cañón**: cúpula de roca con cristales que brillan y un **cofre de 75 monedas al día**.
- **Estanque de la montaña** (viaje «Montañas»).
- Código: `RL_DATA`, `RX`, `RL_RIVER_CTRL`, `RL_PLUNGE`, `RL_POND`, `riverLevelAt`.

### Árboles, pinos, palmeras y arbustos (rehechos en la v316, ronda 4, idea de Roger; en borrador, 23 dic)
- **Antes** todos los árboles eran un tubo con 4 bolas lisas. **Ahora hay 17 formas**, de una pieza, con montoncitos de hojas, hojitas que asoman, troncos con raíces y ramas. Están en los mismos lugares, chocan igual y conservan sus colores (cada uno un poquito distinto).
- **Dónde va cada una** (siempre la misma en cada lugar, igual para todos; `arvTipo`, `arvPino`):

| Lugar | Qué hay |
|---|---|
| Prados, parque y lago | redondo, ancho y alto, por arboledas |
| Cerros verdes | alto, redondo y en pisos |
| Rosas (~400) | florido, con flores blancas |
| Amarillos | redondo o en pisos |
| Bosque Frondoso | redondo, alto y pinos; los 205 gigantes, con copa de una pieza |
| Hacia el desierto · oasis | ancho · palmera gordita con dátiles |
| Montañas | pino frondoso, alto y gordito; arriba, nevados |
| Playas · Isla Selva | palmera con cocos · gigante con lianas y palmera alta |
| Isla Invierno | los tres pinos, nevados |
| Islas flotantes | redondo, ancho, en pisos y florido |

- **Arbustos:** de hojas, con moras y con flores. En el bosque cambiaron los que ya había; en prados y arboledas hay unos 700 nuevos (en Baja; en Mínima menos, en ultra ligero no). Se atraviesan y nunca están en un camino.
- **Tres figuras por planta** (cerca, media y lejos) y **cada una cambia según su propia distancia** (antes cambiaba un grupo entero). Distancias en `ARV.D` por calidad: Mínima 10/30 m, Baja 17/48, Media 26/72, Alta 38/105, Máxima 52/140; las grandes, desde un poco más lejos.
- **Cuánto cuesta (toda la escena, con sombras):** en lo más tupido, Baja pasó de 539 a unos 370 mil triángulos y Alta de 1.44 millones a 563 mil; Mínima de 187 a 138 mil. Hay ~1,600 piezas menos en la escena y ~55 MB menos de memoria. Escoger qué se dibuja: menos de 1 ms cada 3 m.
- **Nieve, viento y telas:** se cubren de nieve, se mecen con el viento (las bolas de antes ya se mecían un poco) y usan la corteza y las hojas de siempre, también con «Peluche mejorado» (sin su relieve).
- Código: `ARB` (las formas; `A.l` = 0 cerca, 1 media, 2 lejos), `arFronda` (copas), `arTronco`, `arPino`, `arPalma`, `ARV` (la lista de cada forma), `arvPon` (anotar una planta: también sirve para lo que se arma después, como las islas), `arvArma`, `arvElige` (cuáles se dibujan), `arMat`, `arvMatas`. **Para agregar una forma:** su figura en `ARB` y llamar a `arvPon`. Prueba: test_v316_arboles (16).
- **Choques:** cada tronco tiene el suyo (se dibuje o no). Las copas y los arbustos no chocan: se atraviesan (`noCol`); antes algunas copas muy bajas chocaban por accidente.

### Flores, pasto, rocas, hongos, troncos y helechos (ronda 5 de la v316, idea de Roger; en borrador, 23 dic)
- **Antes** las flores eran una bolita aplastada en un palito, las rocas una bola, los troncos un cilindro y no había hongos en el bosque ni pasto. **Ahora hay 21 formas**, en el mismo taller de los árboles (3 figuras según la distancia).

| Qué | Formas | Dónde |
|---|---|---|
| Flores | margarita, tulipán, girasolito, lavanda, amapola | donde siempre, por **manchones de una misma flor** (de ~42 m) y con 1 a 4 matas más a su lado |
| Pasto cortito | `pasto` | **solo cerca de ti**: Baja 14 m, Media 19, Alta 27, Máxima 35; ni en Mínima ni en ultra ligero |
| Pasto alto con espigas | `pastoAlto` | bosque, junto a las rocas y hacia el desierto (ahí, seco) |
| Rocas | normal (la más común), con musgo, montoncito, en capas, de pico, **montañita** | toda la isla; en cerros más de pico; en lo seco, la meseta y la nieve, sin musgo («+n») |
| Hongos | rojo con puntitos, café gordito, amarillitos | al pie de los árboles (1 de cada 5 en el bosque) y junto a troncos y tocones |
| Troncos | tronco caído (65), tocón (46) | Bosque Frondoso; se sube uno a los dos |
| Helechos | del bosque; grande y de hojas grandes | Bosque Frondoso; **Isla Selva** (ahí se quitaron las matitas viejas de tres bolas) |

- **Choques:** rocas, troncos y tocones, sí (se suben; la montañita, por escalones). Flores, pasto, hongos y helechos se atraviesan.
- **El pasto cortito** (`GP`, `gpTick`): el suelo se reparte en cuadros de 8 m que se preparan de a poquito (menos de 1 ms por cuadro); toma el **color del suelo** de ese punto (`GCOL`), se encoge hacia la orilla para que no se note dónde acaba y **se aparta junto a tus pies**. No sale en caminos (`mtSenda`), agua, playa, pista, plazas, feria, vecindarios, minijuegos, Valle, meseta ni arena; en el oasis y la Isla Selva, sí. Arriba de 28 m no se dibuja.
- **Viento más fuerte (v316):** con brisa se mecen; con lluvia y, sobre todo, con **tormenta** se doblan hacia donde sopla, por ráfagas (también las copas de los árboles). Está en `arMat`; la fuerza es `WIND.k`.
- **Meseta Champiñón (idea de Roger):** en su piso gris ya no hay árboles, arbustos ni flores normales (eran 183 árboles y miles de flores de cuando esa tierra todavía no era de hongos). Las rocas se quedaron.
- **Arreglo:** unas 7,000 matitas del bosque estaban en el fondo del mar; se quitaron.
- **Cuánto cuesta (toda la escena):** en Baja, entre 2 y 17 % menos triángulos que antes de la ronda 5; en Mínima, casi igual; en Alta, de 9 % menos (Isla Selva) a 14 % más (parque).
- Código: `matas` → las figuras en `ARB`; `mtFlores`, `mtRocaPon`, `mtRocaTipo`, `mtDetalles`, `mtTocones`, `mtHongo`, `mtAlto`, `mtLibre` (¿se puede poner algo aquí?), `MT_SIN` (las que no dan sombra en Baja). Prueba: test_v316_plantas (18).
- **Arreglo importante, grupos que desaparecían (desde la v280; en la ronda 4 se notó más):** cuando la lista de copias de un grupo crecía justo después de un cuadro con sombras, three.js no subía la lista nueva y ese grupo dejaba de verse (o salía en franjas blancas) hasta volver a crecer. Ahora `listaNueva()` le avisa; **hay que llamarla siempre que se cambie `instanceMatrix` por una lista nueva** (`icCap`, `splGrow`, `arvElige`).

### Desierto, Meseta, suelo, playa e invierno (ronda 6 de la v316, ideas de Roger; en borrador, 23 dic)
- **26 formas nuevas** en el mismo taller de los árboles (3 figuras según la distancia). No cambian la forma del terreno, los edificios ni los caminos.

| Zona | Qué hay | Dónde |
|---|---|---|
| Desierto | cactus alto, redondito y nopal con tunas (**con su sonrisa**: decisión de Roger, excepción a «sin boca») | los mismos lugares, tamaños y choques; también los 41 que no tenían carita en la meseta y los cañones |
| Desierto | cactus de dedos (218) y maguey (266) | en grupitos junto a los demás; chocan |
| Desierto | cactus chiquitos y arbustos secos | en el piso, solo cerca de ti |
| Agua | tules (157) | orilla del oasis y del Lago de los patitos, por manojos (más de la mitad queda libre) |
| Meseta Champiñón | 7 hongos (árbol, sombrilla, gordo, botón, campana, mesa y colosal) | en lugar de los de antes: mismas medidas, colores, choques y brillo de noche |
| Meseta Champiñón | musgo y honguitos | en el piso gris, solo cerca de ti; los honguitos también brillan |
| Prados y bosque | tierra, hojas caídas (bajo los árboles) y tréboles | en el piso, solo cerca de ti; además el verde del suelo tiene más tonos |
| Playa | ramas que trajo el mar (44, se suben), plantas de arena y estrella con piedritas | **sin conchitas de adorno**, para no confundirlas con las que se juntan (Roger) |
| Isla Invierno | rocas con nieve (145), montoncitos de nieve y arbustos con escarcha | laderas y claros; los dos últimos, solo cerca de ti |

- **Adornos del piso** (`ZP`, `zpTick`): como el pasto, en cuadros de 16 m que se preparan de a poquito y salen siempre iguales. Se ven hasta 24 m en Mínima, 34 en Baja, 46 en Media, 62 en Alta y 82 en Máxima; en ultra ligero, no. No chocan. Nunca en caminos, agua, plazas ni feria. `zpQue` decide cuál va en cada punto.
- **Arreglo:** las rayitas raras (anillos) de la arena cerca del oasis ya no salen: las ondas de viento ahora van derechitas.
- **Cuánto cuesta (toda la escena, triángulos, contra la ronda 5):** en Baja, la Meseta pesa de 15 a 35 % menos y lo demás casi igual; en Mínima, casi igual; en Alta, la Meseta pesa 15 % más y lo demás entre 3 % menos y 6 % más. Armar la Meseta tarda 218 ms (antes 594) y el juego usa unos 55 MB menos.
- Código: `zonas` → las figuras en `ARB`; `zoCactus`, `zoCactusViejos`, `zoDesierto`, `zoTules`, `zoRamas` (se ponen al primer cuadro, no al cargar), `zoHongoPon` (`ZO_H`), `ZO_BRI` (los que brillan de noche, con `arMat` y su material `matB`). Prueba: test_v316_zonas (17).

### Vecindarios (casitas)
- **3 vecindarios de 4 terrenos.** En una placa cargas tu casita. Ver sección 19.
- Código: `BARRIOS`, `HS`.

### Cohete
- Plataforma junto a la playa (orilla nueva). Te subes y despegas al espacio (sección 18).
- Código: `RK`, `islandRocket`, `enterSpace`.

### Mina (entrada en la ladera, cerca del castillo)
- Sección 14.

### Isla flotante «Granja» y el huerto
- Sección 12 y 14.

### Animalitos y ambiente
- Animalitos de peluche y gomitas vivientes con ojitos saltones (v295: **40 de cada especie** — conejito, osito, cerdito, gatito y ovejita, 200 en total; 20 de cada una en calidad Mínima —, en **grupitos de 2 a 5**, a veces con una **cría chiquita**, repartidos por **todo el pasto de la isla**: un tercio cerca del castillo, el lago, el parque y la feria; un tercio en la isla de siempre; un tercio en la tierra nueva de afuera. No van al desierto, al bosque (donde hay árboles gigantes) ni a la meseta (esos tienen sus propios animales), ni al aeropuerto ni a lo alto de las montañas; el pasto clarito junto al bosque sí tiene (v296). Antes eran 34 y solo hasta 470 m del castillo. Casi no cuesta más dibujarlos: solo se dibujan los que tienes cerca y frente a la cámara; memoria: unos 24 MB más que con 34). Los 5 se rehicieron en la v313 con una sola piel y huesitos (sección 26, lista de los animales). **Regla de Roger (7 dic): los animales no llevan boca pintada encima de la cara** (se ven más tiernos; por eso se quitó la boquita del osito, el conejito, el cerdito, el gatito, la ovejita, las ranitas, el caracol y la estrellita). Una boca de verdad, con forma y no solo pintada (como la del frijolito cuando saca la lengua), sí se permite. Los peluchitos que atienden puestos sí conservan su sonrisa; pájaros en V de día, peces que brincan, mariposas en las flores, pétalos de día y luciérnagas de noche, sombras de nubes y viento.
- **Choques de todos los animales y criaturas (v316, idea de Roger; en borrador, ronda 1 del 22 dic):** ya no atraviesas a ninguno (isla, desierto, bosque, meseta, islas lejanas, gaviotas, mar, planetas, lunas y cuevas de los planetas).
  - **Tres pesos**, comparando su alto con 2.0 m y su ancho con 1.2 m (tu avatar): **chico** (hasta 80 %) lo empujas fácil; **mediano** (80–100 %: venado, pingüino) lo empujas despacio; **grande** te detiene (tortuga del desierto, delfín, ballena, tortugas marinas, mantarraya, pulpo y las criaturas grandes). El camello y Cuco siguen siendo obstáculos fijos, como antes.
  - **Al tocarlos:** brinquito y voltean a verte un ratito (el hongo saluda, el pingüino aletea, la ranita salta).
  - **No te dejan atorado:** si estás quieto, el que se para es el animal; si quedas entre él y una pared, a los .35 s se quita él, y si ni así, a los 1.3 s lo atraviesas 2 s.
  - **No se enciman entre ellos:** se desvían antes de tocarse, cada quien un poquito a su derecha, y el chico le da el paso al grande. Los patitos bebé siguen a su mamá como antes.
  - **No se empujan, se apartan:** pececitos, sardinas, payasos, peces linterna, gaviotas volando, tucán y halcón. **Sin choque a propósito:** mariposas, peces voladores, lucecitas pixel y el gusanito de queso cuando está bajo tierra. El búho no se mueve de su rama. Tu mascota y las de tus amigos se hacen a un lado y nunca te frenan. En coche, avión o globo no hay choque con animales (como antes).
  - **Las criaturas de los planetas** que se te acercan curiosas ya no se te enciman: al llegar cerca se van a pasear 4–8 s.
  - **En línea:** clave `ep` de la presencia (hasta 4 animales: número, x×5, z×5). Solo los que todos ven en el mismo lugar: animalitos de la isla, patitos, gomitas y mar por abajo del agua. Los demás (desierto, bosque, planetas…) son distintos en cada teléfono. Los que siguen un camino por la hora guardan aparte tu empujón (`shy`/`q`), el de los demás (`rq`) y lo que se apartaron (`sep`), y regresan caminando.
  - Código: `CHQ`, `chqPeso`, `chqVida`, `chqJugador`, `chqEntre`, `chqRed`, `chqEspacio`, `chqCueva`. Solo los que están a menos de 30 m; cuesta ~0.02 ms por cuadro en la compu. Prueba: test_v316_choques (13).
- **Planetas vistos de lejos y en el mapa (arreglado en la v316, reportes de Roger del 23 dic):**
  - **Sin nieve en el mapa:** los materiales de los planetas llevan `NO_WX` (`wxNo` en `planetMat`, `planetMatCM` y `homeMat`); antes, si nevaba en la isla, las lunas y planetas del mapa 3D salían nevados de un lado.
  - **Sin estática:** el halo (`atmMat`) se dibuja siempre hasta el fondo, y en el espacio abierto la cámara dibuja desde 8 m (16 en la cabina; 1 m cerca de la estación) en `spDepth`. Antes, desde muy lejos, el halo salía a pedacitos encima del planeta.
  - **Contorno con su forma:** al apuntar, `spAimSil` proyecta los puntos del planeta y dibuja su silueta (cubo, huevo, picos…) en un SVG; antes era un círculo.
  - **Letrero del espacio:** `.sp-hud` conserva su lugar y la ✕ nunca se corta (si algo no cabe, se baja lo de la izquierda; si aun así no cabe, un dato a la vez). **Mapa:** la ayuda se reacomoda si cambian los botones (`mapTopFit`) y los avisos salen debajo (`--tip-b`). Prueba: test_v316_espacio (6).
- **Cámara de 3ª persona en el espacio (arreglada en la v316; en la 315 publicada sigue el error que vio Roger el 23 dic):** si despegabas con una ola grande prendida cerca del cohete, la isla se ponía en pausa con la ola prendida (`TS.on`) y `tubeCamClamp` subía la cámara al nivel del mar: en un planeta más abajo que la isla quedaba a más de 100 km del cohete, viendo al espacio, solo en 3ª persona y hasta volver a la isla. Ahora la ola se apaga al despegar (`tubeTick`) y las reglas del mar no tocan la cámara en el espacio. **Toda regla de la isla que mueva la cámara debe revisar `SP.on`.**
  - Al pasar de 1ª a 3ª volando, la cámara sale de una vez detrás del cohete (`SP.cam1`; antes quedaba adelante, viendo para atrás). Al aterrizar sigue al cohete y luego mira también el suelo. Prueba: test_v316_camara (6), que despega de la isla con una ola de verdad.
- **Pasos y giros naturales en la isla, el mar, el aire y las mascotas (v316, ronda 3, idea de Roger; en borrador, 22 dic):** lo mismo que en los planetas (ahí está explicado `crPaso`), ahora con los animales de huesitos.
  - **Pasos:** salen de lo que cada uno se movió de verdad en el cuadro (`aniMide`), también si lo empujas. Antes casi todos levantaban el pie cuando les tocaba pisar. Cada quien camina a su modo (`ANI_M`): en cruz los de 4 patas (**galope** solo si huyen, o tu mascota cuando te alcanza corriendo: `a.run`; antes galopaban paseando y parecía que iban a brincos), a brincos los conejos, la liebre y la ardilla (avanzan en el aire, no en el suelo), en 2 patas el osito, el osito de gomita y el patito, brincando el pollito y el lorito, y patitas de lado la lagartija y el escorpión. También Cuco, Cuquito y el camello (montado). El pie que pisa resbala menos del 30 % en los de brincos y del 15 % en casi todos los demás.
  - **En un teléfono lento:** los de la isla siguen un camino que va con el reloj, así que sus pasos se miden con el tiempo de verdad (`dtR` en `updateCritters`), no con `dt`, que no pasa de 0.05. Conejos, liebre y ardilla brincan más bajito si van despacio.
  - **Giros:** `aniGira`: primero voltea la cabeza, luego se dobla el lomo y al final la cola, con pasitos. Nadie se voltea de golpe (antes venados, conejos, hongos y la gaviota de la playa cambiaban de rumbo en un cuadro). Si topan con algo, buscan para otro lado (`aniTopa`).
  - **La cadera:** los de 4 patas llevan un huesito nuevo a media panza (`aniCadera` lo pone solo al cargar: no está en los datos de los modelos); de ella cuelgan las patas de atrás y la cola. La tortuga, la ranita y el dragoncito no la llevan (`ANI_TIESO`).
  - **Serpiente del desierto:** ondula lo que avanza y se curva en las vueltas. **Ranitas:** avanzan y giran en el aire (antes aparecían casi un metro adelante). **Monitos:** se quedan sentaditos y voltean la cabeza. **Mascotas:** mientras dan la vuelta van más despacio, y las que vuelan se ladean.
  - **Mar:** peces, delfines, ballenas, tortugas y mantarrayas se **curvan** en su vuelta (`iCv`, `uwArco`; los ojos con `uwArcoM`) y se ladean hacia adentro (antes, hacia afuera; las gaviotas y pajaritos también). La medusa ya no gira sobre sí misma, el pulpo deja quietos sus tentáculos y voltea la cabezota, y los pasitos del cangrejo van con lo que avanza.
  - **Arreglado de paso:** los animales del desierto y del bosque huían solo **después** de que los atravesabas corriendo; ahora huyen cuando te acercas corriendo.
  - Código: `ANI_M`, `aniMide`, `aniMarcha`, `aniPose`, `aniGira`, `crPata`, `aniPie`, `cuPatas`. Cuesta ~0.05 ms más por cuadro en la compu. Al agregar un animal de 4 patas basta con que sus huesos se llamen `pata_del_d/_i` y `pata_tras_d/_i`; si camina distinto, su línea en `ANI_M`. Prueba: test_v316_isla (11).
- La cámara no se mete en árboles ni rocas.
- Código: `googlyEyes`, ambiente vivo (sección del código «Ambiente vivo»).

---

## 11. El mar, la playa y lo de abajo del agua

### Nadar
- En el mar: mantén Saltar para subir y Tirarse para bajar. Mientras más hondo, más oscuro. «Subir a la superficie» te sube rápido. **Con los goggles de buzo (v316)** se ve hasta 105 m (sin ellos, 60) y se oscurece menos.
- Olas: olas grandes al azar; a veces «¡Viene una serie!» (2 o 3 olas con espuma; una puede traer tubo para surfear). Hay delfines y gaviotas.
- Con tormenta sube la marea en la playa (hasta ~18 m tierra adentro).

### Muelle y casita de Tortu
- Muelle de madera con la casita azul de techo de paja al final. **10 cañas fijas** (5 por lado), cada una con su balde. Lo que pescas va al **balde** de tu caña (o al que cargas); si no hay balde o no cabe, a tu inventario. Ver pesca en la sección 14.
- **Tortu** (un peluchito disfrazado de tortuga) tiene 5 pestañas: **Vender peces · Catálogo de peces · 🏄 Tablas de surf · 🐚 Conchas · 🚤 Motos acuáticas**.
- Escalerita al mar junto al muelle (para lanzar la tabla).
- Código: `PIER`, `pierActions`, `openFishOv`, `fishOv`.

### Surf (20 tablas, se compran con Tortu: 150 a 600)
Arena y Coral (150) · Cielo y Menta (180) · Limón (200) · Flores y Cuadritos (260) · Nubecitas (280) · Ola grande, Corazones y Sandía (300) · Estrellitas y Palmeras (320) · Fuego (350) · Rayo (360) · Dulce (380) · Arcoíris (400) · Tigre (420) · Galaxia (500) · Atardecer (600).
- Se compra una vez; la lanzas al mar y te subes. Va atada con una cuerdita; si la dejas sola mucho rato, regresa con Tortu. En las olas grandes puedes meterte al tubo. Los amigos ven tu tabla.
- Código: `TBL`, `TBL_BOARDS`, `tblSave`.

### Motos acuáticas (4, con Tortu)
Coral y Océano (350), Lima (420), Galaxia (500). Se compra una vez; te espera junto a la tienda de Tortu (del lado contrario al barco). **Todos la ven, pero solo su dueño la maneja.** Solo anda en el mar.
- Código: `JSK`, `JSK_D`, `jskSave` (desde v293 entran al código de progreso, sección 24).

### Conchas (12; 4 rarezas)
| Rareza | Conchas (precio de venta con Tortu) |
|---|---|
| Común | Almeja rosa (3), Caracolito café (4), Concha abanico (5) |
| Poco común | Concha de nácar (10), Caracol rayado (12), Dólar de arena (15) |
| Rara | Caracol dorado (30), Concha arcoíris (35), Concha con perla (40) |
| Legendaria (así la llama el juego) | Caracola gigante (100), Concha de cristal (120), Nautilo dorado (150) |
- Salen en la arena cada 20 minutos: **60 nuevas** (v316, idea de Roger; antes 14) y **100 después de una tormenta** (antes 26), que además trae más raras. Duran 40 minutos, así que siempre hay dos tandas. **6 de cada tanda (10 con tormenta) salen a menos de 170 m del muelle**, para que se encuentren sin recorrer los 18 km de orilla. Las raras (1 por tanda) y las legendarias (1 cada 7 tandas) siguen siendo las mismas: solo aumentaron las comunes y poco comunes. Cada quien junta las suyas. Se venden o se ponen de **adorno en tu casita** («🏠 A mi casita»; esos adornos no se compran).

### Botellas con mensaje
Cada 6–12 minutos llega una botella a la orilla cerca de ti: trae monedas, un regalito o (22 %) un **mapa del tesoro**. Con el mapa en la mano ves hacia dónde ir y sale una X en tu mapa; el **cofre está en lo hondo del mar** y **el primero que lo abre se lo lleva** (en una sala). El mapa del tesoro no se tira ni se guarda en cofres.

### Ballenas
Una mamá ballena y su bebé nadan del lado derecho de la tienda de Tortu (lado contrario al barco) y echan chorro.

### Barco de vela (Embarcadero)
- Sale del muelle de Tortu; caben muchos; uno maneja desde el timón (adelante sube la vela, atrás la baja o va en reversa, a los lados gira). Lleva a las **islas lejanas** (sección 12). Una ola puede tirarte al agua.
- Código: `SH`, `shipPresence`, `shipOnDeck`.

### Abajo del agua
- Zonas con nombre: arrecife, bosque de algas, **Cuevas Coral** (domos de roca con puerta, túneles para cruzar nadando, arcos de piedra), el talud hacia lo hondo, el **mar hondo** y **mar abierto**.
- **Barco hundido**: su cofre da 12–25 monedas (35 % de las veces también una concha) y se vuelve a llenar a los 30 minutos (por jugador).
- Animales del mar de peluche (solo para ver), plantas y corales que se mecen.
- Código: `UW_ZONES`, `WRECK`, `WRK`, `wrkOpen`, `zoneName`.

---

## 12. Las islas flotantes y las islas lejanas

### Islas flotantes (6)
| Isla | Qué tiene |
|---|---|
| Isla Jardín | Sobre el lago del castillo |
| Isla Granja | El **huerto de Fresita** (sección 14) |
| Isla del Gran Árbol | Un árbol enorme |
| Isla de los Hongos | Hongos para rebotar |
| Isla de las Nubes | Nubes |
| Isla del Tesoro | **Cofre de 90 monedas al día** |

- Se sube con el **arco**: dispárale a las **dianas rojas y blancas**; la cuerda te jala. Debajo de cada isla hay un cartel «Necesitas un objeto especial para subir… ¿Cuál será?» que solo sale si no tienes el arco.
- Logros «Islas en el cielo» (llegar a 2, 4 y 6 distintas) y «Arquero».
- Código: `FI`, `FI_GROUND`, `fiArrive`, `FI_CHEST`, `fiSignBuild`.

### Islas lejanas (se llega en barco; cada una mide ~1 km)
El viaje rápido a ellas se abre después de llegar la primera vez en barco. Se arman poco a poco al acercarte («Cargando…»).

**Isla Invierno** (al sur, del lado de las montañas nevadas)
- Muelle, pinos, **lago congelado para patinar**, **trineo con tiempo**, **guerra de bolas de nieve**, muñecos de nieve que ven todos (hasta 3 cada quien), **cueva de hielo con un cristal mágico** (una vez al día: lo guardas, lo regalas o se lo vendes al Topo en 50), la **cabaña de troncos** con chimenea y **chocolate caliente** («Ya no tienes frío»), **auroras de noche** y **50 pingüinos** (v296; antes 9) en grupitos de 2 a 5 por toda la isla (25 en calidad Mínima); el grupito de 6 de la playa junto al muelle sigue ahí. Caminan cerca de su lugar y aletean si te acercas; solo se dibujan los que tienes cerca.
- Código: `WI`, `WI2`, `wiCocoa`.

**Isla Selva Aventura** (al este)
- Volcán dormido con mirador, río con cascada y laguna, selva, playa blanca, muelle tiki, campamento con casas de campaña y fogata.
- **Tirolesa**, **puentes colgantes con casitas**, **lianas** sobre la poza, **templo con palancas y cofre (70 monedas al día)**, **cueva junto a la cascada con una gema** (una vez al día; vale 40 con el Topo).
- **Frutas para juntar** (coco, mango, plátano) y un puestito para venderlas (coco 5, mango 4, plátano 3) que atiende el **Tucán**. **25 tucanes** volando por toda la isla, **25 monitos** (en los árboles gigantes y por la selva) y **25 ranitas** (en la laguna y a la orilla del río), 12 de cada uno en calidad Mínima (v296; antes 5, 6 y 8), y mariposas. Solo se dibujan los que tienes cerca.
- **Árboles que se sacuden (v295):** 4 mangos y 3 matas de plátano junto al campamento, y 4 palmeras con cocos hacia la playa. Las frutas tienen un **contorno luminoso** que late. Junto al árbol sale **«Sacudir el árbol»** (ícono nuevo de árbol meciéndose): tu peluche empuja el tronco, el árbol se mece y caen las frutas (5 mangos, 6 plátanos o 3 cocos). **Se juntan caminando sobre ellas** (si no, se van en 90 s; con el inventario lleno se quedan en el piso y te avisa). El árbol vacío muestra un **relojito junto al tronco** y el botón dice «Vuelven en m:ss» (5 min). El tiempo se guarda (`mundoPelucheArboles`), así que no se reinicia al cerrar el juego. Código: `TF`, `tfDef`, `tfMake`, `tfShake`, `tfItemsTick`, `tfLabel`.
- Código: `JI`, `JI2`, `jiChestOpen`, `JI_FRUITS`.

**Isla Dulce** (al oeste, más allá del aeropuerto)
- Montaña de Pastel (betún que escurre, rampas de galleta, velas, la cereza y mirador), río de chocolate, lago de limonada, bosque de dulces, playa de azúcar, muelle de galleta y arco de caramelo.
- **Tobogán de helado** del pastel a la poza de chocolate, **nubes de algodón que rebotan**, pueblito de galleta con la **Dulcería** (ropa y gorros de dulce), **árboles de dulces** para juntar y vender (paleta 4, chicle 3, algodón de azúcar 5) que funcionan igual que los de la Isla Selva desde v295 (brillan, se sacuden, caen 4 paletas, 6 chicles o 3 algodones y se juntan caminando; los compra el **Cubito de gomita**), la **rueda de dona** (la vuelta dura un poco más de un minuto) y el **carrusel de dulces**.
- **10 dulces escondidos**: al juntarlos todos, 100 monedas y la **Corona de caramelo dorada**.
- Código: `DI`, `DI2`, `DI_WHEEL`, `DI_HOUSES`.

---

## 13. Las zonas nuevas de la isla grande

| Zona | Dónde |
|---|---|
| Desierto Canela | Arriba a la izquierda |
| Meseta Champiñón | Arriba |
| Valle de los minijuegos | Arriba a la derecha |
| Bosque Frondoso | Abajo a la derecha |
| Áreas verdes y Lago de los patitos | Abajo y a la izquierda |

### Valle de los minijuegos
- Piso de **tapetes de foami con letras y números** (piezas de 2 m tipo rompecabezas), caminos blancos con cercas, **arco de entrada**, plaza con **fuente de agua de verdad**, bancas de bloques, banderines, foquitos de feria y un **tablero con tus récords**. Árboles gigantes de bloques, torres, filas de colores, arbustos de cubitos, cubos de letras y letreros con flecha a cada minijuego.
- Aquí están **¡A dibujar!, Carritos chocones, Escondidas, ¡Al número! y Canasta de frutas**, cada uno decorado con bloques. También el aeropuerto tiene este estilo.
- Código: `VALLE`, `valleIn`, `valleDecor`, `VBLK`, `valleBoardDraw`.

### Mundo Peluche: la zona de juegos bajo techo (v317, idea de Roger; en borrador, 25 dic)
- Edificio cerrado de **300 × 300 m, de tamaño real** (lo de adentro mide lo mismo que por fuera), 22 m de alto y sin ventanas, detrás de la plaza del Valle (lugar «A» que escogió Roger). Camino blanco propio desde la plaza y punto para viajar en el mapa.
- **Por fuera:** colcha de cuadritos con costuras, carretes de hilo en las esquinas, un botón enorme en el techo (se puede aterrizar y caminar ahí) y un **osito gigante** que abraza el letrero, con sus patitas a los lados de la puerta. De noche brilla un poquito.
- **La entrada:** dos puertas que se abren solas y **nunca están abiertas a la vez**; en medio, el cojín enorme «¡Bienvenid@!» (atrás dice «¡Vuelve pronto!») con marco, focos y un osito y una conejita que saludan; se rodea por los lados. Paredes acolchadas, piso de colores, farolitos y globos (v318). Mientras cruzas se apaga la isla y se prende el salón (idea de Roger: como es cerrado, solo existe un lado). Los postes de dulce no dejan pasar coches; en patineta o vehículo te bajas solo.
- **Sala principal** (rehecha en la v318): peluche gigante de una sola piel con los brazos arriba, moño, gorrito, panza cosida con corazón y ojos de frijolito, sobre un escenario de 3 escalones con focos y un tapete de arcoíris; 4 peluches sentados (pato, gatito, elefante y conejo), móvil de estrellas, corazones, lunas y nubes, techo de carpa, paredes con capitoné y cojines con figuras, 2 pares de **bandas que te llevan** (5 m/s, una de ida y otra de vuelta), 22 pufs, 10 paletas de remolino, 10 torres de regalos y 6 ramos de globos. **Un camino de color en el piso lleva a cada puerta**, y cada puerta tiene su arco de dulce con focos, su letrero, su figura arriba (trampolín, pelotas, palanca, castillo, pino, pizza, patín, nota) y la pared de su color alrededor. De regreso, los salones dicen «Sala principal» (antes decían «Salir a la isla», y no era cierto). 8 puertas de salones: todas abiertas (v318): Trampolines, Pelotas, Arcade, Laberinto, Boliche, Descanso y, al fondo, Pista de hielo y Salón de baile.
- **Trampolines** (izquierda): 20 camas, 3 pistas largas, 6 súper (las de estrella: hasta ~11 m), paredes moradas y azules que rebotan, 3 torres (5, 9 y 13 m; la de en medio trae otra súper arriba) y la **campana** en la más alta. Mantener Saltar = más alto. Cuentan para el logro Saltarín.
- **Canastas** (al fondo de Trampolines): 6 aros a distinta altura. «Agarrar balón» y «Lanzar balón»: apunta solo a la canasta que miras; brincando se falla menos. 2 puntos, o 3 desde más de 9 m. Los puntos se borran al salir del salón. **v318:** cada canasta da **1 boleto** y tocar la campana **5**, en su propio dispensador (un muñequito con ojos, uno junto a las canastas y otro cerca de la campana).
- **Pelotas** (derecha): alberca de 56 × 72 m con playita para entrar y salir caminando, 6 donas para brincar, fuente de pelotas y **6 resbaladillas** (3 rectas, 2 de caracol y la ancha de 10 m de alto) desde dos terrazas; se suben por rampas y bajas **solo con el botón** «Bajar por la resbaladilla» (v318, idea de Roger; antes arrancaban solas; un tope invisible evita que te caigas por la orilla). Adentro se camina más despacio, las pelotas se hacen a un lado y salpican al caer. «Agarrar pelotita» y «Lanzar pelotita».
- **En línea:** tus amigos se ven en todo el lugar, también en las resbaladillas, con lo que traen en la mano y sus tiros.
- **Rendimiento:** en ultra ligero, 23 a 29 dibujos adentro contra ~52 en el Valle. Un salón solo se ve si estás en él o su puerta está abierta. En la alberca solo hay pelotas de verdad cerca de ti (8 a 20 m según la calidad); más lejos es un dibujo.
- **Arcade** (v318, izquierda en medio; salón de 78 × 88 m, moradito y con tubos de luz): **14 máquinas de 10 clases, con 30 asientos**. Caminas a un asiento y sale «Jugar»: tu avatar se sienta, la vista se acerca sola hasta quedar en **primera persona centrada en la pantalla** (con su marco alrededor), 3, 2, 1 y a jugar. Con la ✕ sales cuando quieras (si ya llevabas puntos, te dan tus boletos).
  | Máquina | Jugadores | Asiento | Cómo se juega | Boletos |
  |---|---|---|---|---|
  | Torre de peluches (2) | 1 | Banquito alto | Tocas para soltar el peluche del gancho y «Girar» lo voltea. 8 formas, con **gravedad de verdad** (se recargan, se resbalan). Si uno cae de la base, se acaba (idea de Roger: nada de cortar peluches) | 2 + ¾ por peluche |
  | Nave de botones (2) | 1 | Cabina de cohete con sillón | Palanca. Botones dorados (rosa = 5), racha x2 y x3, imán y escudo; bolas de estambre cada vez más rápidas; 3 vidas | 1 cada 14 botones |
  | Estambres enredados | 1 a 4 | Mesa de 4 lados con 4 banquitos | Palanca. Tu bolita deja su hilo y crece con cada botón (el dorado vale 3); si chocas con un hilo, vuelves a salir chiquito. 90 s | 1 cada 5 botones, + lugar |
  | Burbujas de colores | 1 a 4 | 4 pufs | Tocas hacia dónde lanzar; 3 iguales truenan y lo que queda suelto se cae. Baja una fila cada vez más seguido. Las tronadas de 6 o más les mandan filas a los demás. Gana el último en pie | 1 cada 260 puntos, + lugar |
  | Carreritas | 1 a 4 | 4 cochecitos con volante | Palanca hacia dónde ir; acelera solo. 3 pistas al azar, 3 vueltas, turbos y charcos de miel; el pasto frena | Según el tiempo, + lugar |
  | Ratoncito quesero | 1 a 4 | Mesa de 4 lados con bancos de queso | Palanca. Laberinto distinto cada vez; el queso grande asusta a los 4 gatitos de estambre y te los puedes comer (10, 20, 30…). Solo: 3 vidas y más queso al terminar. Con amigos: 90 s; si te atrapan sueltas hasta 12 de queso y cualquiera lo recoge | 1 cada 45 (28 con amigos), + lugar |
  | Pastelería en frenesí | 1 a 4 en equipo | Isla con 4 banquitos de cupcake | Palanca. Tocas un ingrediente y lo llevas a la mesa que lo pide, en orden (pan, crema, fruta). 3 clientes con paciencia, 100 s. 5 por ingrediente y 20 por pastel | Según el total del equipo |
  | Rompecojines | 1 a 2 en equipo | 2 sillones de cojín | Deslizas el dedo (o la palanca). Premios: más ancha, más lento, +50 y tres bolitas (solo). Con amigo, él cuida el lado de enfrente y cada quien se ve abajo; 3 bolitas entre los dos | 1 cada 180 (230 en equipo) |
  | Canica saltarina (2) | 1 | De pie, frente a una mesa inclinada | Botones ◀ ▶ o tocar cada lado. 3 estambres que rebotan, 3 campanitas (todas = todo vale más, hasta x5), 3 botones arriba (los 3 = canica protegida) y un gatito que se la come (500). 3 canicas | 1 cada 2,600 |
  | Pollito cruzacaminos (2) | 1 | Banquito de huevo | Tocar = brincar; la palanca, a los lados y atrás. Calles, ríos con donas y troncos, botones de +2; la vista avanza poquito a poco | 1 cada 8 pasos |
  - **Marcador en vivo (idea de Roger):** con amigos, a la derecha y **fuera de la pantalla del juego**: color, nombre y puntos de cada quien; el que va mejor sube al primer lugar con coronita y tu renglón va resaltado. En Carreritas dice la vuelta (o el tiempo al llegar) y en Burbujas qué tan lleno va cada quien. En las de equipo, arriba va el total. Jugando solo no sale (`arcMarca`, `G.marca`).
  - **Con amigos (sin bots):** si hay alguien más en Mundo Peluche, el primero espera **15 s** (o toca «¡Ya!») y los demás se sientan para unirse; todos empiezan juntos y ven a los demás y sus puntos. Si no hay nadie, empieza de una vez. Tus amigos te ven sentado jugando.
  - **Boletos:** solo se ganan jugando (ni monedas ni dinero). De 1 a 15 por partida, **máximo 150 al día**. Al terminar, la vista baja a la ranura y sale la tira boleto por boleto, se dobla en el piso y la tomas con «Tomar boletos». Son **tuyos desde que termina la partida**: los demás ven tu tira apagadita con tu nombre y sin botón. Si te vas o cierras el juego, se suman solos. Tu total sale arriba, solo adentro de Mundo Peluche. Se usan en la garra y en el Mostrador de premios (Descanso).
  - **Récord** por máquina (en Carreritas, uno por pista), guardado con tus boletos.
  - **Rendimiento:** el minijuego se dibuja en un lienzo de 720 × 480 encima de la pantalla; en calidad Mínima y ultra ligero lo de atrás se queda quieto mientras juegas (**0 dibujos de 3D**). El salón completo: 22 a 27 dibujos (las máquinas van en 3 grupos para no dibujar las de atrás de ti).
  - Código: `AJ` (los minijuegos, sin nada de 3D: `nuevo`, `paso`, `dibuja`, `red`, `oye`), `ARC_M` (máquinas; **el orden no se cambia, va en línea**), `ARC_L` (asientos), `ARC_S` (postura y ranura), `ARC_H` (figuras), `BOL`, `bolAparta`, `bolToma`, `arcTira`, `ARC.def` (la partida), `arcSienta`, `arcQuieto`. Prueba: test_v318_arcade.
- **Laberinto** (v318, derecha en medio): estructura de **48 × 56 m y 4 pisos** dentro de su salón. **Se explora libremente** (idea de Roger); el reloj solo si tocas «⏱️ Contrarreloj» en la entrada.
  | Piso | Alto | Qué hay |
  |---|---|---|
  | 1 · Túneles | 0 m | Laberinto de tela de 12 × 14 cuartitos de 4 m (siempre el mismo; `LAB.seed`), con caminos sin salida y 4 colores por zona para orientarse. La salida es una rampa al fondo |
  | 2 · Costales y redes | 4.8 m | 10 costales que se balancean (te empujan), bosquecito de costales quietos, 3 lomas de red y un rincón para curiosear; al final, la red gigante |
  | 3 · Puentes | islas a 12 m, red a 9.6 m | 6 puentes que se mueven y un disco que gira. Si te caes, hay una red abajo y una red para trepar de regreso al inicio de ese tramo |
  | La cima | 16.2 m | Mirador con el botón rojo y la resbaladilla larga (85 m) hasta la entrada |
  - **Trepar:** caminas hacia una red y subes solo; si sueltas la palanca te quedas agarrado, y hacia atrás te sueltas.
  - **3 resbaladillas:** la de la cima y dos de salida (pisos 2 y 3), para irse cuando uno quiera. Solo bajas si tocas el botón (idea de Roger).
  - **Contrarreloj:** 3, 2, 1 en la entrada y para al tocar el botón de la cima; se guarda tu mejor tiempo. La ✕ lo cancela y sigues explorando; también se cancela al salir del salón. Mientras corre, no se usan objetos especiales. (El jugador automático de la prueba tarda 1:40.)
  - **10 estrellas escondidas** (4, 3, 2 y 1 por piso), guardadas; las que ya tienes se ven grises. Al juntar las 10: **50 boletos, una sola vez** (no cuentan para el tope del día). El contador sale arriba.
  - Lo que se mueve va con la hora, así tus amigos y tú lo ven casi igual. Rendimiento: 39 a 45 dibujos con sombras y 71 mil triángulos en todo el salón.
  - Código: `LAB`, `LAB_D` (lo guardado), `LAB_RES`, `labPiso`, `labChoca`, `labMueve`, `labTrepa`, `labTick`, `labAcciones`, `labHaz`. Prueba: test_v318_laberinto.
- **Boliche** (v318, izquierda al frente; salón de 78 × 63 m): **8 pistas** de 20 m con canales, pinos y bolas. Te acercas a una pista y sale «🎳 Jugar boliche».
  - **Cómo se juega:** con la palanca te mueves a los lados, un toque (o «¡Listo!») elige la dirección de la flecha que va y viene, y otro toque la fuerza (la flecha crece y se pone verde en la zona buena, de 50 a 93%; con más de 93% la bola se va chueca, y muy despacio los pinos no se tiran entre sí). La cámara sigue la bola hasta los pinos.
  - **Partida:** 10 cuadros con las reglas de verdad (chuza, media chuza y hasta 3 tiros en el cuadro 10; lo más alto es 300). La tabla de arriba muestra cada cuadro y el total. «Bandas» levanta los bordes para que la bola no se vaya al canal.
  - **Con amigos:** hasta 4 en la misma pista por turnos; te unes mientras nadie pase del segundo cuadro («Partida en curso» después). Cada quien calcula el mismo tiro en su teléfono, así todos ven rodar la misma bola y caer los mismos pinos.
  - **Boletos:** 1 + 1 por cada 15 puntos (máximo 15) y 2 más si ganas a tus amigos; salen en la maquinita de cada pista. Si te sales con 4 tiros o más, también te tocan. Guarda tu **récord**.
  - Código: `BOC` (medidas), `BP` (pistas), `boTiro` (la física, siempre igual con la misma semilla), `boVa`, `boCuadros`, `boTotal`, `BOC.def` (la partida), `boTurno`, `boFase`, `boTabla`, `boTick`, `jugTarjeta` (tarjeta de resultados). Prueba: test_v318_boliche.
- **Descanso** (v318, derecha al frente; salón de 78 × 63 m): **8 mesas con sombrilla y 4 bancos cada una (32 asientos)**. **Pizza y malteada gratis:** se las pides al **osito chef** en la barra (🍕 o 🥤); va al horno o a la máquina, la prepara y te la da en una **charola** que llevas en las manos. Una pizza trae 3 rebanadas (12 mordidas) y la malteada 10 sorbos; puedes traer las dos. Te sientas y cada toque es una mordida o un sorbo; si se acaba, le pides más. Si sales del Descanso, la comida se queda ahí. Todos ven al chef trabajar, tu charola y lo que comes.
  - **Garra de peluches** (4 máquinas, una persona a la vez en cada una): **20 boletos por intento** (dos letreros amarillos en cada máquina). **Se cobran hasta que tocas «¡Bajar!»**: si te sales antes o se acaban los 25 s, no pagas nada (Roger; antes cobraba al empezar). Mueves la garra con la palanca y tocas «¡Bajar!»; si el círculo está **verde, siempre lo agarra** (nada de suerte). Hay **12 peluches**: osito, conejito, gatito, elefantito, pingüinito, pollito, ranita, zorrito, dragoncito, pulpito, ratoncito y unicornio. La primera vez queda en tu casita (Editar mi casita → Casa); si ya lo tenías, te regresa **10 boletos**. Cada máquina tiene 11 de los 12.
  - **Mostrador de premios:** la **conejita** cuenta tus boletos en su máquina (vuelan hasta ahí y el número baja), va por el premio a su repisa y te lo entrega; lo levantas y sale «¡Es tuyo!». El premio es tuyo desde que tocas «Canjear», aunque te vayas a medias. «🎁 Ver premios» abre la ventana con los 12 premios, tu colección de la garra y tus boletos. Solo se consiguen aquí:
  | Premio | Boletos | Dónde se usa |
  |---|---|---|
  | Globo de estrella | 40 | Casita |
  | Banderines de fiesta | 50 | Casita |
  | Tapete de arcoíris | 60 | Casita |
  | Puf de botón | 70 | Casita (te sientas) |
  | Lámpara de estrella | 90 | Casita (se prende) |
  | Reloj de osito | 100 | Casita |
  | Gorra del arcade | 120 | Ropa, los 4 avatares, una vez |
  | Sillón de peluche | 150 | Casita (te sientas) |
  | Pino de boliche gigante | 180 | Casita |
  | Corona de Mundo Peluche | 220 | Ropa, los 4 avatares, una vez |
  | Máquina de arcade mini | 300 | Casita (se prende) |
  | Osito gigante | 400 | Casita |

  - Los premios de la casita se pueden canjear las veces que quieras. Son piezas con `shell` (empieza con «pm» en las de la garra y con «mo_» en las del mostrador): el editor solo las enseña si las tienes y no salen en la tienda.
  - Código: `PREM_P`, `PREM_M`, `PREM_I0`, `premCj` (los hace en 3D para el salón), `premDibujo` (su dibujito), `MOS`, `MOS.def` (la mesa), `GAR`, `GAR.def`, `garAnda`, `garPremio`, `mosAbre`, `mosCanjea`, `mosTick`. Prueba: test_v318_boliche.
- **Pista de hielo** (v318, puerta azul del fondo a la izquierda; salón de 69 × 78 m): pista de **54 × 50 m** con esquinas redondas, barda acolchada y una entrada al frente. Cae nievecita y hay pinos nevados y copos gigantes.
  - **Patines gratis:** salen solos al pisar el hielo y se quitan al salir (los 4 avatares; no cambian tu ropa). Se avanza hasta 1.45 veces más rápido, pero **tardas en arrancar, girar y frenar**; si sueltas la palanca sigues deslizándote.
  - Te inclinas en las vueltas, la **barda te rebota**, al **saltar das un giro**, y quedan **rayitas en el hielo** de todos (se borran en 38 s).
  - **2 rampas** (si vas rápido, vuelas unos 2 m) y **12 conos** que se tiran y regresan solos a los 6.5 s (cada teléfono mueve los suyos). No da boletos ni monedas.
  - **El pingüino** del puesto (⛸ «Escoger patines») te da **8 colores** y dos tipos: **normales** (rápidos y resbalosos) y **para aprender** (doble navaja: arrancan y frenan mejor, pero van más despacio). Se guarda en el teléfono y tus amigos ven tu color.
  - Código: `HI` (medidas, rampas, conos), `hiSd` (distancia a la barda), `hiPisa`, `hiPose`, `hiYo`, `hiRemota`, `hiPies` (los patines), `hiLinea`, `hiConos`, `hiTick`, `juSalon` (paredes y piso de los dos salones), `juLetrero`. Prueba: test_v318_hielo_baile.
- **Salón de baile** (v318, puerta rosa del fondo a la derecha; mismo tamaño, moradito): pista de **144 losetas** (41 × 41 m) que cambian con la música; la que pisas se prende blanca. Bola de espejos con lucecitas que giran, bocinas con ojitos que laten, barras de colores y un osito con audífonos.
  - **3 canciones propias**, hechas con sonidos del juego: «Brinco de peluche» (120 golpes por minuto), «Luna de algodón» (112) y «Confeti» (128). Duran 60 s cada una y van con la hora, así **todos oyen la misma**. Usan el volumen de Música; adentro se calla la música de siempre.
  - **El osito de la música** (🎵 «Pedir una canción», frente al escenario): escoges una de las 3 y **la oyen todos** durante 60 s; después sigue la de siempre. Para pedir otra hay que esperar 30 s.
  - **5 bailes gratis** con «💃 Bailar» y «💃 Otro baile»: Brinquitos, Robot, Meneo, Olas y Palmas, al ritmo de la canción. Al caminar o saltar se termina. Si un amigo cercano baila otro, sale «💃 Bailar igual».
  - **Dos o más con el mismo baile o el mismo gesto** en la pista por poco más de un segundo: confeti y «¡Todos juntos!». Se repite cada 6 s.
  - Código: `BA` (medidas y estado), `BA_S` (canciones), `baAhora` (qué golpe va), `baPaso` y `baMusica` (el sonido), `baPosa` (los bailes), `baLuces`, `baConfeti`, `baTick`, `baAcciones`. Prueba: test_v318_hielo_baile.
- **Los que atienden** (v318, idea de Roger: que tengan un propósito): osito chef, conejita, pingüino y osito de la música. Cuerpo con brazos aparte, saludan con la mano y un globito de texto cuando te acercas, y caminan a brinquitos detrás de su mostrador. Código: `AT`, `atCuerpo`, `atNuevo`, `atDi` (el globito), `atIr`, `atPon`, `chefTick`, `conejaTick`, `pinguTick`, `djTick`, `COM` (lo que llevas), `PRZ` (el premio en camino), `PAT` (tus patines), `baPedida` (la canción pedida), `atElige` (la ventana). Prueba: test_v318_atienden.
- **Carteles de indicaciones** (v318, idea de Roger; iguales a los de los minijuegos de afuera): **19 carteles dobles** (dibujo + indicaciones), uno por cada clase de máquina del Arcade (10), Boliche, Garra, Mostrador, mesas, Canastas y campana, Pelotas, Laberinto, Hielo y Baile. Dicen cómo se juega, cuántos caben y, en un boleto de color, **cuántos boletos ganas** (amarillo), **cuestan** (rosa) o que es solo por diversión (verde). Los del Arcade enseñan una escena de verdad del juego. Cerca de uno sale «📖 Leer el cartel» y se abre en grande.
  - **Tablero de la plaza** (idea de Roger: enfrente del peluche gigante, de 10 × 5.5 m, con focos, globos, una estrella y dos peluches a los lados; se lee en grande con «📖 Leer el cartel»): plano con los 8 salones numerados, qué da cada uno y el máximo de 150 boletos al día.
  - Rendimiento: la madera va en la figura de cada salón; el dibujo fino solo existe en los **6 más cercanos** (a menos de 26 m) y se recicla.
  - Si cambia lo que da un juego, hay que cambiar también su cartel (`KTL_T`). Código: `KTL` (dónde van), `KTL_T` (los textos), `KTL_D` (dibujos), `ktlPinta`, `ktlTick`, `ktlAbre`, `ktlTablero`. Prueba: test_v318_carteles.
- **Revisión completa de la estructura** (v318, la pidió Roger): marcos en las 10 puertas para que no se vean rendijas; paredes de 2 m de grueso para no hundirse en lo acolchado; ya no se atraviesan los arcos, las patas y la parte baja de las resbaladillas, los lados de las rampas de Pelotas, los carritos de balones, los pufs de la entrada, los pinos ni los montones de nieve; al ir al menú desde un juego (también los de la feria) se cierra el juego; y en inglés una letra suelta no se traduce en los letreros. Prueba: test_v318_estructura.
- Rendimiento en Baja, contando sombras: Pista de hielo 24 a 41 dibujos y 99 a 129 mil triángulos; Salón de baile 24 a 39 y 46 a 66 mil.
- **Modelos nuevos de adentro** (v318, lo pidió Roger: «absolutamente todo lo que hay dentro»; un lugar por ronda). Hecho: sala principal y entrada, Descanso, Arcade y Boliche. Faltan, en este orden: Laberinto, Trampolines con Pelotas, y Hielo con Baile.
  - `rmPiel`: peluche de **una sola piel** hecho en el teléfono (bolitas y tubos que se funden; poco a poco para no trabar). `rmPeluche`: peluche sentado (oso, conejo, gato, pato, elefante). `rmPared`: pared vestida completa. `RT`: hoja de 16 telas (loseta, cojín, capitoné, figuras cosidas, lunares, rayas, camino, madera, tejido, gajo). También `rmCaja`, `rmPad`, `rmPuf`, `rmPaleta`, `rmRegalos`, `rmGlobo`, `rmFarol`, `rmEstrella`, `rmCorazon`, `rmLuna`, `rmNube`, `rmPuerta` y `rmSombra` (sombrita suave en el piso; la sala y la entrada ya no usan la sombra del sol, solo tu avatar).
  - Para que pese menos: la sala se parte en 4 zonas (`RM_SEC`) y no se dibuja lo que queda a tu espalda; lo menudo (vivos, moños, nubecitas) va en cuadros de 44 m que solo se ven de cerca (`rmCerca`: 40 m en Mínima, 54 en las demás); las 20 hojas de las puertas son 2 figuras repetidas (`rmHojas`).
  - Medido: en Mínima, sala 17 a 38 dibujos y 84 a 147 mil triángulos (antes 53 y 100 mil siempre), entrada 25 y 42 mil; en Baja, sala 31 a 52 y 108 a 185 mil contando sombras (antes 66 y 141 mil), entrada 37 y 63 mil. Prueba: test_v318_sala.
  - **Descanso rehecho** (v318, ronda 4): paredes con cojines de pizza, malteada y cereza cosidas, techo de telas y piso de losetas rosa y crema; **horno iglú** acolchado con ojos, lumbre y chimenea; toldo de rayas, 3 máquinas de malteada con carita, repisa, y pizzas y malteadas de muestra en las orillas de la barra (la parte de en medio, donde sirve el chef, queda libre); mesas redondas con **mantel de cuadritos**, sombrilla inflada, tapete y banquitos de cojín; **garras** redondeadas con postes de dulce, estrella arriba y la garra con ojos; mostrador con vitrina de cojines y máquina de boletos con carita; malteada gigante con ojos y rebanada gigante inclinada. **Chef, conejita y osito de la música de una sola piel** (`atCuerpo`), con mandil y panza de parche cosido (`rmParche`).
  - Los 12 peluches de la garra y los premios de la vitrina son de una sola piel (`premPielG`, `premUno`). En la casita siguen con las figuras de los muebles.
  - Piezas nuevas para reusar: `rmMesa`, `rmCocina`, `rmGarra`, `rmMostrador`, `rmMalteada`, `rmToro`, `rmTira`, `rmParche`. La hoja de telas `RT` ahora tiene 6 renglones (`RT_R`): se agregaron rebanada, malteada, cereza y cuadritos, y sobran 4 lugares para los otros salones.
  - Medido de cerca: Descanso en Mínima 18 a 38 dibujos y 60 a 124 mil triángulos (antes 26 a 41 y 98 a 120 mil); en Baja 30 a 51 y 82 a 167 mil (antes 40 a 57 y 163 a 187 mil). Los peluches de las garras solo se dibujan si las ves. Prueba: test_v318_descanso.
  - **Arcade rehecho** (v318, ronda 5): sigue moradito y de noche, con paredes acolchadas (palancas, controles y boletos cosidos), rieles con tubos de luz, estrellas y techo de carpa. Cada máquina tiene cachetes redondos, marco acolchado, capitoné al frente y su adorno nuevo: osito y conejita sentados (Torre), cohete de gajos con sillón de piloto (Nave), bola de estambre con agujas (Estambres), arco de burbujas con ojitos, karts de una sola piel con volante y el trofeo con ojos (Carreritas), queso con hoyos y su ratón (Ratoncito), pastel de 3 pisos con betún que escurre (Pastelería), cojines apilados con ojos (Rompecojines), canica de remolino (Canica) y pollito en su cascarón (Pollito). Asientos nuevos, columnas de dulce con lámpara de hongo, palanca y control gigantes colgados. Las pantallas, los asientos y las ranuras de boletos no se movieron.
  - Medido: Arcade en Mínima 15 a 38 dibujos y 38 a 174 mil triángulos (antes 11 a 29 y 59 a 134 mil); en Baja 27 a 50 y 74 a 200 mil (antes 26 a 45 y 161 a 258 mil). Desde la puerta en Baja: 239 mil (antes 345 mil). Prueba: test_v318_arcade2.
  - Piezas nuevas para reusar: `rmCarpa` (techo), `rmSentado`, `rmPalanca`, `rmBoton`, `rmCojin`, `rmMarco`, `rmBetun`, `rmFpol`; `arcN` y `arcJunta` arman una máquina con su tela y lo menudo aparte.
  - **Boliche rehecho** (v318, ronda 6): paredes acolchadas naranja, crema y turquesa con pinos y bolas cosidos, y techo de telas. Pistas de tablitas con canales redondos y orillas de cojín; entre pistas, tapete de lunares. Fachada de cojines con cada número en su aro con focos, cortinita arriba de los pinos, cornisa dorada y letrero con estrellas. Pinos gigantes con rayas, moño o gorrito y bolas gigantes con ojos (también sobre la cornisa); estante con 28 bolas. El **regreso de las bolas** es un mueble acolchado con una boca con ojos. El **muñequito de los boletos** es de una sola piel (`rmTiquetero`) y es el mismo en las canastas y la campana de Trampolines. Las medidas de las pistas y el cálculo de los tiros no cambiaron.
  - Arreglado: los pinos gigantes estaban metidos a la mitad en la pared.
  - Medido: Boliche en Mínima 17 a 39 dibujos y 48 a 110 mil triángulos (antes 10 a 29 y 57 a 79 mil); en Baja 30 a 53 y 74 a 144 mil (antes 26 a 45 y 120 a 143 mil). Los pinos y las bandas solo se dibujan si los ves. Prueba: test_v318_boliche2.
  - Piezas nuevas para reusar: `boBola` (bola con remolino), `boPino` (con moño o gorrito). La hoja `RT` ahora tiene 7 renglones (pino y bola; quedan 3 lugares).
- Código: `CDJ` (coordenadas propias u, v con `cdjU`, `cdjV`, `cdjX`, `cdjZ`), `CDJ_LUG` (los lugares: se corren sin figura para los choques y con figura al armarse), `cdjArma`, `cdjPide`, `cdjTick`, `cdjGround`, `cdjCollide`, `cdjClampCam`, `cdjSoloRender`, `cdjSky`, `cdjRebota`, `CDJ_RES`, `cdjReserva` (los adornos del Valle que ya no van ahí). Prueba: test_v317_juegos.

### Desierto Canela
- **Dunas** suaves en hileras, **arena de verdad** (granitos, brillitos, ondas de viento, granitos que vuelan con ráfagas), **huellas** y te hundes un poco.
- **~1,000 cactus de peluche** con carita **y sonrisa** (3 tipos, rehechos en la v316: alto con brazos, redondito y **nopal con tunas**), cactus de muchos dedos (218), **magueyes** (266), cactus chiquitos y arbustos secos (v316; ver «Desierto, Meseta, suelo, playa e invierno»), **oasis** con palmeras, **ruinas**, **pirámide** de 18 escalones con túnel y cuarto: **cofre de 100 monedas al día**.
- **Camello** junto al oasis: «Montar el camello», corre hasta 8.5 m/s; no entra al agua ni a la pirámide; se queda donde te bajas (regresa a casa si te alejas más de 90 m).
- **Remolinos** (1–2, a la misma hora para todos): te levantan girando ~4 m; «Tirarse» para salir; borran las huellas.
- **Animalitos**: lagartija, fénec, escorpión, tortuguita (casi de tu tamaño, no huye y se choca), serpiente, liebre y halcón volando; aparecen a tu alrededor, hasta **11** a la vez más el halcón (v295; antes 7). (v295: la liebre, la serpiente y el escorpión se rehicieron: orejas de liebre con la puntita oscura pintada, serpiente lisa de una pieza con rombos, escorpión con patas dobladas y cola lisa con anillitos.) Solo huyen si llegas corriendo; algunos curiosos se acercan.
- La tabla de arena **se quitó** en la v276 (aún quedan textos de ella en el diccionario).
- Código: `DES`, `desUpdate`, `desPyramid`, `DES_KEY`, `desCamelPlace`, `CALM`.

### Meseta Champiñón
- Meseta alta de piedra pastel con bordillo, **3 subidas**: escalera, rampa de 3 tramos con descansos y puente, y **espiral** alrededor de un hongo colosal.
- **Mirador**: hongo de 31 m con escalera de 13 hongos y 3 trampolines.
- **Hongos de todos tamaños**: miles de chiquitos, medianos que se pisan (algunos trampolín, algunos «árbol» de 8–11 m), y **58 colosales** con trampolín al pie. (v316: rehechos con sombrero suave, laminitas por abajo, falda y manchitas; mismas medidas, colores y choques.) Suelo de micelio gris-lila. **Brillan de noche**; esporas de luz.
- **Peluchitos hongo** (v296: **75 fijos** repartidos en grupitos por toda la meseta — 38 en Mínima, 30 en ultra ligero —, más hasta 12 que salen a tu alrededor como antes; 8 en Mínima, 6 en ultra ligero; solo se mueven y se dibujan los que tienes cerca): pasean en grupitos, saludan, se esconden si llegas corriendo, te siguen si te quedas quieto (máximo 3) y brillan de noche.
- Código: `MES`, `MES_GL`, `MF`, `mesGround`, `mesCollide`.

### Bosque Frondoso
- **205 árboles gigantes**, piso muy frondoso con helechos, pasto, hongos y matitas, troncos caídos y tocones a los que se sube uno (v316; ver «Flores, pasto, rocas…»). Los gigantes son de la v316 (tronco `gTronco` y copa `gCopa`; ver «Árboles, pinos, palmeras y arbustos»).
- **Casa del árbol**: escalera en espiral, plataforma redonda con barandal de cuerda y red, casita de tablas con techo de dos aguas, puerta, 3 ventanas, mesita y farolito; 3 árboles vecinos con plataformas y **puentes colgantes** que se mecen.
- **Arroyo** con agua de verdad (se nada): nace en un **manantial**, tiene una **cascadita** y una pocita; piedras para cruzar.
- **Estanque** con muelle, **4 cañas** y 4 baldes (v295): aquí salen los **12 peces de agua dulce** (sección 14).
- **Puesto de Gavin** (v295): en la orilla, junto a la entrada del muelle del estanque, un puestito de madera (tablas con veta, tarima que se pisa, toldo de rayas azules con orilla en ondas, letrero «Gavin» con pececito, hielera con 3 peces de peluche del juego, campanita, salvavidas, red de pesca con flotadores, banderitas de colores atrás, huellitas de gaviota en la tarima y un **farolito que se prende de noche**). Lo atiende **Gavin**, una gaviota de peluche (cabezota, **ojitos ovalados como los del frijolito** (sin chapitas), pico amarillo con manchita roja, lomo y alas grises con puntas oscuras y puntitos blancos, patitas naranjas con membrana y pañoleta azul): te mira, parpadea, **te saluda con el ala** al acercarte, dice «¡kiak!» al hablarle y, cuando le vendes, aletea y suena la campanita. «Hablar con Gavin» abre **Vender peces** (compra **todos** los peces, a los mismos precios que Tortu: los de tu inventario y los del balde que cargas) y el **Catálogo de peces**. Gavin, el letrero y el farolito solo se dibujan a menos de 70 m (de cerca: unos 14 dibujos por cuadro con sombras, 15 de noche con el farolito; todo Gavin y la madera hacen sombra).
- **Fogata** con 4 troncos-banca; luciérnagas de noche.
- **Animales**: venados (comen pasto), conejos, ardillas (trepan si llegas corriendo) y búhos (duermen de día; de noche te miran). Aparecen a tu alrededor: hasta **12** a la vez (v295; antes 8; 7 en modo ultra ligero). **Búhos** (v296): **50 fijos** en árboles gigantes de todo el bosque (25 en Mínima); se ven hasta 6 a la vez (los que tienes cerca), y si no hay de los fijos cerca, sale 1 o 2 en los árboles más cercanos como antes.
- Código: `FOR`, `FORA`, `FOR_WATER`, `pondDock`, `FOR.gavin`, `gavinTick`, `nearGavin` (la ventana es `openFishOv('gavin')`).

### Áreas verdes
- Praderas de flores, caminos que unen las zonas, **picnic** (mesa, bancas, manteles, canasta, letrero) y el **Lago de los patitos** (mamá pata y 5 patitos nadando en fila).
- Código: `GREEN3`, `GRN`, `grnTick`, `NV_PATHS`.

---

## 14. Pesca, mina, huerto y lo que se vende

### Pesca
- **Mar** (10 cañas del muelle de Tortu) y **agua dulce** (4 cañas del estanque del Bosque). **Cada caña tiene su balde** (14 en total; los 4 del estanque desde v295).
- **Desde v295 lo que pescas va al balde más cercano** (el de tu caña o el que cargas), no al inventario. Si el balde está lleno (30 lugares: pez chico 1, mediano 2, grande 5) sale «🪣 Tu balde está lleno» y **no te deja pescar**. En el balde solo se **saca** («A mi inventario»); para vender, **llevas el balde** con Tortu o con **Gavin**. Si alguien se llevó el balde, el pez va a tu inventario (y si está lleno, al piso).
- **122 peces**: 110 de mar y 12 de agua dulce, de peluche, con 3 tamaños y 4 rarezas (común, poco común, raro y legendario). Tortu los compra y tiene el **catálogo** (los que ya atrapaste).
  - **Peces nuevos (v315):** cada especie tiene su propia forma, sus aletas y su dibujo, con ojitos saltones y sin boca. El catálogo, el balde y el inventario muestran su **foto de verdad**; los que faltan salen como silueta con «?». También se ven en el mostrador de Tortu y en la hielera de Gavin. Se revisaron uno por uno: ojitos bien puestos (el caracol marino los lleva en las antenitas) y sin piezas sueltas. Código: `PZ_ES` (la receta de cada pez), `PZ_BASE`, `PZ_FIG`, `fishMesh`, `fishPhoto`. Prueba: test_v315_peces (12).
  - **Las fotos se toman sin tirones (v315):** hay una fila de fotos (`PHQ`, `phQPump`; también la usan el inventario y el libro de criaturas). Primero salen las que tienes **a la vista**, entre una y otra el teléfono descansa y, si cierras la ventana, esperan a que la abras otra vez. Los peces iguales comparten su figura y sus ojitos (`pzOjos`), y al cerrar el catálogo se sueltan sus cuadritos (`closeFishOv`).
  **Gavin** (puesto del estanque, v295) también compra todos los peces y tiene el catálogo.

| Tamaño | De mar | De agua dulce | Venta (según su rareza) |
|---|---|---|---|
| Pequeño | 41 (sardina, pez payaso, caballito de mar, pulpito…) | 4 (pez dorado, mojarra, langostino de río, ajolote) | 4–15 |
| Mediano | 42 (salmón, pez león, langosta, tiburón bebé, nautilo…) | 5 (perca, trucha, cangrejo de río, bagre, carpa koi) | 20–60 |
| Grande | 27 (tiburones, orca, narval, ballena azul bebé, celacanto, **kraken de peluche**…) | 3 (lucio, pez gato gigante, **koi dorada**) | 70–250 |

- Los más caros (250): tiburón ballena, narval, ballena azul bebé, celacanto, pez remo, kraken de peluche y koi dorada (muy rara: peso 0.6).
- Ojo: hay **dos «Pez dorado»** (uno de mar y otro de agua dulce, ambos de 4).
- Puedes llevar un pez en la mano (para darle a Cuco o regalarlo).
- Código: `FISH_RAW`, `FISH_SEA_N` (110), `pickFish`, `PIER.rods`, `updateRods`.

### Mina (5 pisos bajo la isla; entrada en la ladera)
- El **Topo** está en la entrada: vende picos y compra minerales, gemas, cristales y cosas del espacio. Usa un casco con luz.
- Cada pico nuevo te deja **romper la roca que tapa la rampa al piso siguiente**; hay elevador en cada piso. Carrito sobre rieles, luciérnagas, estalactitas, hongos que brillan.
- Las **vetas brillan**; al picar una ya picada sale un relojito con lo que falta para que vuelva a salir. **Cofre escondido de 60 monedas al día.**

| Pico | Precio | Abre |
|---|---|---|
| De madera | Gratis | Piso 1 |
| De piedra | 150 | Piso 2 |
| De hierro | 450 | Piso 3 |
| De oro | 1,000 | Piso 4 |
| De diamante | 2,000 | Piso 5 |

| Mineral | Piso desde | Venta |
|---|---|---|
| Carbón | 1 | 1 |
| Cobre | 1 | 2 |
| Hierro | 2 | 3 |
| Plata | 2 | 5 |
| Oro | 3 | 8 |
| Amatista | 3 | 10 |
| Esmeralda | 4 | 10 |
| Rubí | 4 | 12 |
| Diamante | 5 | 18 |
| Cristal arcoíris | 5 | 45 |

- Los picos **no** se consiguen con anuncios.
- Código: `ME`, `CV`, `ORES`, `PICKS`, `mine`, `mineBuyPick`, `CV_VEINS`, `MVT`.

### Huerto de Fresita (Isla Granja)
- **9 surcos.** Fresita vende semillas en paquetes de 5. Siembras, **riegas (la tierra queda mojada 15 minutos)** y las plantas **crecen en tiempo real aunque cierres el juego**, pero solo mientras la tierra está mojada (si se seca, se pausa; nunca se mueren). Cada quien ve su propio huerto.

| Cultivo | Semilla (cada una) | Tiempo mojado para crecer | Venta |
|---|---|---|---|
| Rábano | 2 | 3 min | 5 |
| Zanahoria | 3 | 5 min | 8 |
| Lechuga | 4 | 8 min | 11 |
| Tomate | 6 | 15 min | 18 |
| Maíz | 8 | 20 min | 24 |
| Fresa | 10 | 25 min | 30 |
| Calabaza | 15 | 40 min | 50 |
| Sandía | 20 | 60 min | 70 |

- Las semillas **no** se consiguen con anuncios.
- Código: `CROPS`, `FARM`, `FARM_N` (9), `farmGrow`, `farmBuy`.

### Quién compra qué
| Vendedor | Dónde | Compra |
|---|---|---|
| Tortu | Muelle | Peces y conchas |
| Gavin | Estanque del Bosque | Peces (los mismos precios que Tortu) |
| Topo | Entrada de la mina | Minerales, gema de la cueva (40), cristal mágico (50), polvo de estrella (8), cristal lunar (30), piedras de volcán (25), fragmentos de meteorito (35) y geoda (100) |
| Michi galáctico | Estación espacial | Polvo de estrella, cristal lunar, piedras de volcán (25), fragmentos de meteorito (35) y geodas |
| Fresita | Isla Granja | Cosechas |
| Tucán (puesto de la selva) | Isla Selva | Frutas |
| Cubito de gomita (puesto de dulces) | Isla Dulce | Dulces |

---

## 15. Vehículos: coches, aviones, globos, barco, Cuco, taller y motos

| Vehículo | Cuántos | Cómo se maneja |
|---|---|---|
| Coches | 5 | Acelerar / Frenar (reversa) / Luces / Claxon; puertas |
| Aviones | 2 | Acelerar y joystick arriba para despegar |
| Helicópteros | 2 | Subir / Bajar + joystick |
| Globos | 6 | Joystick + Subir / Bajar |
| Barco de vela | 1 | Desde el timón |
| Cuco | 1 | El primero que se sube lo guía |
| Moto acuática | 1 por dueño | Solo su dueño |
| Camello | 1 | Joystick (Desierto) |
| Cohete | 1 | Sección 18 |
| Vehículos que armas | Hasta 3 diseños | Taller |

### Taller de vehículos (Llantita)
- Talleres en **la playa** (junto al muelle de Tortu; de aquí salen las lanchas), en **los vecindarios** y en **la pista**. El vehículo se puede estacionar en tu casita.
- **364 piezas en 10 grupos:**

| Grupo | Piezas | Precio | Ejemplos |
|---|---|---|---|
| Bases | 38 | 25–180 | Tabla de madera, go-kart, metal, grande, redonda, galleta |
| Ruedas | 38 | 12–120 | Llanta chica, mediana, grande, de monstruo, de dona, de galleta |
| Agua | 36 | 20–200 | Flotador, pontón, boya de patito, salvavidas, motor de lancha, vela |
| Aire | 38 | 15–300 | Alas, cola de avión, hélices |
| Motor | 35 | 25–240 | Motor chico y grande, pedales, cohete, motor de caramelo, de cuerda |
| Asiento | 36 | 10–150 | Asiento, banca doble, sillón, volante, manubrio, timón |
| Cuerpo | 41 | 5–90 | Bloques, placas, rampas, cofre, puertas |
| Adorno | 42 | 8–45 | Faros, luz trasera, sirena, antena, banderita, escape |
| Especial ⚡ | 30 | 30–200 | Trampolín, imán, pala, grúa, cañón de confeti, regadera, aspiradora de monedas, carrito de helados |
| Tema | 30 | 20–70 | Timón pirata, antena espacial, paleta gigante, pinito, torreta de policía, sirena de bomberos |

- Se arma **por pasos** (base → llantas → asiento → motor → carrocería → adornos), con fantasmas que enseñan dónde va cada pieza, llantas que se ponen solas en par, **plantillas** (las piezas que falten se compran solas), mover, pintar, deshacer y probar (si rueda, flota o vuela).
- **Piezas especiales ⚡**: botón ⭐ con efecto (22 efectos: salto, turbo, confeti, burbujas, chispas, estrellas, fuegos, nieve, agua, hojas, pétalos, tierra, piñata, palomitas, arcoíris, helado, música, radio, invisible, escudo, huellas, freno), imán o aspiradora de monedas (hasta 10 al día), claxon, sirena y luces que alumbran.
- Para entrar al agua necesita flotadores; para volar, llantas para despegar y alas (o globos).
- Tutorial de Llantita (te regala piezas para empezar; +200 al terminar).
- Los demás ven tu vehículo (presencia `vh`, `vs`, `vp`).
- Código: `VE`, `VPARTS_RAW`, `VP_BY`, `vehBuy`, `vehPack`, `VFX_LIST`, `TUT_VEH`.

---

## 16. Minijuegos grandes (18) y juegos de la feria (7)

### Cómo se entra
- **En el mundo:** viaja a su lugar y párate en su **placa dorada**. Botones «🤖 Jugar contra la CPU» (ventanita: cuántos peluches de la CPU, dificultad Fácil/Normal/Difícil y, en el Pogo, cuánto dura).
- **Desde el menú (Jugar → Minijuegos):** cada uno con **«Tú solo»**, **«CPU»** y **«Jugadores»** (este último pide «Jugar en línea»). En «Jugadores» entras a una fila; cuando hay al menos 2, cualquiera toca «¡Todo listo!». Al terminar regresas a la lista.
- **Todos tienen CPU** (regla de Roger). Cada uno tiene 2 carteles: uno con dibujo de cómo se juega y otro con instrucciones. Durante una partida, los que juegan no usan inventario y los demás no pueden entrar (paredes invisibles).
- Premios: sección 4. Los récords de «Tú solo» se guardan en el teléfono.

| # | Minijuego | Dónde | Cómo se juega | Tú solo |
|---|---|---|---|---|
| 0 | Plataformas flotantes | Playa, sobre el mar | 5 pisos de baldosas; la que pisas se pone roja y cae en 1.5 s; si caes llegas al piso de abajo; al agua, fuera. Gana quien aguante | ✓ (cuánto aguantas) |
| 1 | Papa caliente | Playa (orilla nueva) | Explota a los 20 s; tócale a otro para pasarla (no se la regresas luego luego). Al quedar fuera ves la partida | — |
| 2 | Rebote sobre pelotas | Playa, sobre el mar | Plataforma redonda; empuja a los demás al agua | — |
| 3 | Carrera de obstáculos | Playa, sobre el agua | Camino de piezas, barredoras, pistones; llega primero | ✓ (tiempo) |
| 4 | Laberinto | Prado cerca del castillo | De setos, nuevo cada partida; busca el arco ¡SALIDA!; solo en 1ª persona | ✓ (tiempo) |
| 5 | Carritos chocones | Valle | Aguja al frente y **5 globos** atrás; pícale los globos a los demás; Turbo cada 2 s; gana el último con globos (o el que tenga más a los 3 min) | — |
| 6 | Banda en el aire | Prado del centro (muy alto) | El piso corre hacia atrás cada vez más rápido; esquiva huecos y pasa por las aberturas de los muros | ✓ (cuánto aguantas) |
| 7 | Canasta de frutas | Valle | Caen frutas (primero su sombra); manzana dorada 3, sandía 2, las demás 1 | ✓ (frutas) |
| 8 | Pinta el piso | Prado del centro | Tu rodillo pinta de tu color; cubetas ★ pintan un círculo grande; 1 minuto | ✓ (%) |
| 9 | Cazadores de perlas | Playa, en el mar (7 m de hondo) | Almejas que se abren y cierran; junta más perlas en 90 s | ✓ (perlas) |
| 10 | Cojines musicales | Prado del suroeste | Al parar la música salen cojines (uno menos que jugadores); el que se queda sin cojín sale | — |
| 11 | Escondidas | Valle | Uno busca: cuenta 20 s sin ver y luego tiene 100 s; arbustos que se sacuden, setos y cajas | — |
| 12 | ¡A dibujar! | Valle | Una figura suave en el papel (número, letra o animalito); síguela en 25 s; gana el % más parecido | — |
| 13 | ¡Al número! | Valle | Operación (suma, resta, multiplicación o división); párate en la casilla correcta antes de 30 s; 12 rondas; caes a una alberca de pelotitas (se pueden lanzar) | ✓ (aciertos) |
| 14 | Pogo saltarín | Prado del este | Brinca en tu pogo; 560 plataformas (normales, que se mueven, que se rompen, nubes; trampolines, resortes, globos); 2–4 caminos; torre de ~3 km; 3, 5 o 10 min (se escoge antes) | ✓ (altura, por duración) |
| 15 | Sigue los colores | Prado, cerca de Pinta el piso | 9×4 casillas de 4 m; el camino se ilumina (vista desde arriba y aro rosa); si pisas mal, a las pelotitas; 30 s sin avanzar = fuera; ida y vuelta, cada vez más difícil | ✓ (vueltas) |
| 16 | Atrapa aros | **Luna Neón**, plaza de la Ciudad Láser (v296) | Vuelas una nave prestada (la rápida, igual para todos) entre los edificios y pasas por 45 aros de neón. **Controles (v298, idea de Roger):** la nave siempre avanza hacia su punta; la palanca la apunta (arriba sube, abajo baja, a los lados gira, también en diagonal; sin tocarla se endereza poquito a poco; cerca del suelo se levanta sola); «Turbo» (botón de saltar) va de 26 a 40 m/s; la cámara va detrás de la nave siguiendo su punta (`lrChase`). El aro cuenta con el **centro de la nave** (`lrCtr`: su punto de origen queda 2.75 m atrás y 2 m abajo) y si cualquier parte pasa por dentro (radio del aro + 1.8 m). Aros: de color 1 punto (algunos en el cielo, hasta 120 m), morados (abajo, entre las calles) 3, dorados (5, muy arriba, se mueven; vuelven 8 s después) 5. El primero que pasa se lo lleva y sale otro en otro lugar. Chocar empuja. 3 minutos | ✓ (aros) |
| 17 | Pesca de peluches | **Luna Neón**, caja de vidrio junto a la Ciudad Láser (v296) | Caja de vidrio de 70 m por lado (38 m de alto) con 40 peluches (de 2.5 a 3.5 m): animalitos de tamaño normal (osito, conejito, gatito, perrito, pollito, ranita: 1 punto; brillantes de colores: 3) y figuras del espacio doradas (planetita, estrella, cohetito, luna: 5). Todos con la nave garra prestada (derecha, no acostada): «🦾 Garra» baja, cierra y sube (a veces se resbala: 88 %, 72 %, 55 %); «🫳 Soltar» (con el dibujo de la mano) en tu hoyo da los puntos y cae otro peluche a la pila; soltado en otro lado se queda ahí. Cada quien tiene su hoyo de color **en una esquina** (🔴🔵🟢🟡, con su rayo de luz): chocando con la esquina quedas justo encima. Si te chocan, se te cae. 3 minutos | ✓ (puntos) |

- Correr en los minijuegos: palanca a más de la mitad. En el aire no pierdes velocidad. Solo salen los botones que sirven (Turbo, Embestida, Brinco alto…).
- **Minijuegos de la Luna Neón (v296):** tienen su foto en el menú (`MGQ_PIC.aros`/`pesca`, sacadas del juego), sus dibujos de «¿Cómo se juega?» e «Instrucciones» (`DRAW.aros`/`DRAW.pesca`) y, junto a cada placa, el letrero de neón y el cartel con el dibujo (`lmHowSign`). Van en `AR_SPOTS` con `moon:1` (su `plate`/`center` de la isla son de mentira, muy lejos): la fila, el líder, la CPU, «Tú solo», el menú y los premios son los de siempre; `arGoPlate` te lleva a su placa (en la luna, `lrGoPlate`), `arEnter` llama a `lrEnter` y `arToBeach` a `lrToWatch`. Atrapa aros: `LR`, `LRI`, `lrFrame` (marco de la ciudad: x, z sobre el piso, y = metros sobre la plaza), `lrRingGen` (cada aro sale de la partida, su número y su versión), `lrTake`/`lrLead` (el líder; presencia `ag.lr` = versiones, cuándo vuelven los dorados y puntos; cada jugador manda en `az` los aros que pasó), `lrFly`/`lrCamera`/`lrCollide` (volar), `lrBotTick` (la CPU). Para entrar al espacio sin salir de la fila: `enterSpace(…,{keepAr:true})`.
- Código: `AR_SPOTS`, `AR`, `MG_PADS`, `MGQ_INFO`, `arResult`, `SOLO_REC`, `CPU`, `MGQ` (fila), `MENU_MG`, `POG`, `COL`, `NUM`.

### Juegos de la feria (7)
| Juego | Cómo | Monedas |
|---|---|---|
| Canasta | Lanza cuando la rayita esté en lo verde | 1 por canasta (+3 con 10, +3 con 15) |
| Bateo | Batea justo cuando llega la pelota (1 a 3 puntos por golpe) | Tus puntos (+4 con 8 golpes) |
| Baile | Flechas a tiempo; perfecto da más; combos | Puntos ÷ 9 |
| Topos | 9 agujeros; si golpeas uno vacío te mareas | Golpes × 0.6 |
| Hockey de mesa | 2 jugadores de verdad; cada uno pisa una placa; gana quien meta 5 goles (o más a los 2 min) | 12 / 6 / 4 |
| Rueda de la fortuna | Paseo; gira igual para todos | — |
| Carrusel | Paseo | — |

Código: `MINIS`, `FAIR`, `endMini`.

---

## 17. Estadios: fútbol y béisbol

### Cancha de fútbol (al sur del Mirador)
- Estadio de 150 × 110 m, cancha de 90 × 58 con porterías de 8.4 × 3 m, 19 filas de gradas (se suben), túnel, marcador, torres de luz (de noche hay luz de estadio y 4 sombritas por jugador).
- **Partido 11 contra 11** contra la CPU o con amigos: **2 tiempos de 10 minutos**, medio tiempo de ~20 s con cambio de lado, saques, tiros de esquina, faltas (barrida al rival antes que al balón; en tu área es penal).
- Placa dorada al salir del túnel: «Jugar contra la CPU» → equipo (Rojo/Azul) y dificultad.
- **Botones con balón:** Pase (azul), Pase largo (amarillo), Tiro (rojo, cargar y soltar), Correr (verde; doble toque = regate). **Sin balón:** Presionar, **Cambiar** (a un compañero de la CPU de tu equipo), Barrida, Correr. Cabezazos automáticos.
- **Portero:** en tu área chica y sin balón, el botón rojo se vuelve **Tapar** (deslizar desde el botón = lanzarte; tocar = agacharte). Siempre hay un portero de la CPU; si te cambias al portero y sales del área grande, otro corre a la portería.
- Con amigos: el que empieza lleva el partido; si se va, toma su lugar el siguiente; dos personas nunca quedan con el mismo jugador. Sin pausa con amigos. Entrar y salir a media partida (la CPU te reemplaza). Si te alejas 5 s del estadio, el partido termina.
- **Juego libre** con amigos (sin partido): un balón para todos y un solo portero de la CPU.
- **Estadísticas (1 a 99, empiezan en 50):** Velocidad, Tiro, Pase, Regate, Defensa y Reflejos (portero). Se suben **entrenando** («🏋️ Entrenar» en la placa, solo y sin sala): un ejercicio por estadística; sube +3/+2/+1/+0 según cómo te vaya; «▶ ×2» con anuncio. Se ven en «📊 Mis estadísticas».
- Premio del partido: ganar 80, empatar 50, perder 30.
- Código: `STAD`, `FB`, `FB.M`, `FB.N`, `fbTick`, `fbKeeperTick`, `fbSwitch`, `fbRulesTick`, `FBST`, `fbTrOpen`, `FB_DIFF`.

### Campo de béisbol (junto al Bosque Frondoso)
- Estadio cerrado (se entra y sale por el túnel), barda de 88–100 m, 14 filas de gradas, 2 dugouts, 2 bullpens, 6 torres de luz, marcador.
- **3 prácticas**: bateo (la CPU lanza), lanzamiento (la CPU batea) y fildeo (la CPU te batea).
- **Partido** contra la CPU o con amigos: **3, 6 o 9 entradas** (si hay empate, hasta 2 entradas extra). **14 por equipo**; escoges tu posición: 1B, 2B, 3B, CC (campocorto), R (receptor), JD, JC, JI, BD (bateador designado), LI (lanzador inicialista), LR1, LR2, LR3 (relevistas) y LC (cerrador).
  - Quién lanza: 3 entradas = LI, LR1, LC · 6 = LI ×3, LR1, LR2, LC · 9 = LI ×5, LR1–LR3, LC.
- **Batear apuntando:** mueves un circulito azul con la palanca; elevada o rodando según dónde le pegas. **Toque de bola** y **robar base** (en 1ª o 2ª). Diestro o zurdo, con o sin **ampáyer** (en la ventana del partido).
- **Lanzar:** Rápida, Curva o Lenta; mantén y suelta en lo verde; la palanca apunta. El receptor puede pedir el lanzamiento.
- «Adelantar» cuando no te toca. Cámara que sigue la pelota y un letrero que dice qué pasó. Barra del duelo (como en la tele) con el perfil de cada jugador; con amigos, pantalla de «Listo» antes de cada turno lanzador contra bateador (a los 45 s sigue solo).
- **Alineación automática:** 4º el de más poder; 1º–3º los 3 más rápidos del resto; 5º–9º por poder.
- **Estadísticas (1 a 99):** al bat Poder, Contacto, Vista, Velocidad, Defensiva; lanzando Velocidad, Control, Movimiento, Resistencia. **Entrenar** en el home, el montículo o los jardines (9 ejercicios).
- **Juego libre** con amigos: una pelota para todos; si empieza un partido, «¿te unes?» (10 s).
- Premio del partido: ganar 80, empatar 50, perder 30.
- Código: `BBS`, `BBG`, `BBM`, `BBN`, `BBF`, `BBST`, `BBM_ROLES`, `bbmLineup`, `BBTR_INFO`, `BBU`.

---

## 18. El espacio

### Cohete y vuelo
- Te subes al cohete de la playa y despegas. En el espacio: «Saltar» acelera y «Tirarse» frena. Los amigos pueden ir de **pasajeros** (el piloto manda).
- **Planetas de tamaño real:** la Luna de queso mide 5 km de ancho y está a 70 km de la isla; los demás planetas van de 3 a 150 km de ancho (diminutos 3–8, pequeños y medianos 10–40, grandes 40–80, colosales 80–150) y entre uno y otro hay de 200 a 800 km (celdas de 400 km, `SPACE_CELL`). Al entrar a la atmósfera hay niebla de su color; vuelas bajito y **aterrizas donde quieras**; para volver, sube hasta salir de la atmósfera.
- **Mordidas**: le puedes dar mordidas a los planetas y **las ven todos**.
- **Planeta Isla Peluche** (16 km de ancho): pintado con el mapa real de la isla, con nubes.
- El arco no funciona en el espacio. En el espacio siempre es de noche.
- **Cámara (v302):** a cualquier velocidad sigue a la nave de cerca (se mueve junto con ella; antes a 25 km/s se quedaba ~1 km atrás).

- **La isla descansa mientras estás en el espacio (v315):** a los ~5–10 segundos de estar allá, lo de la isla que **solo es dibujo** (mar, peces, algas, animales del mar, bichitos y sus ojitos, la banda de colores) deja de moverse hasta que regresas, porque no se ve. El espacio quedó más ligero que en la v314 (la cuenta de cada cuadro bajó 10 a 35 %). Lo que sí importa (tu progreso, los relojes, la sala, los eventos) sigue. `SP.rep` = cuadros seguidos en el espacio; se dan 300 de margen para que los sonidos del mar se apaguen suavecito. **Lo nuevo de la isla que deba seguir contando desde el espacio no va dentro de `enIsla`.**

### Sistema Galeia (v302, ideas de Roger)
- **Galeia:** estrella azul tipo O de **30 000 km de ancho** (como 17 soles), más de 30 000 °C, en el centro del Sistema Galeia (`GALEIA`, no es planeta: no se aterriza ni está en `planets`). La isla, sus dos lunas, la estación y el cinturón están a **860 000 km** de ella. Los planetas al azar siguen saliendo sin fin alrededor (los mismos de siempre); solo se quitaron los que quedaban encimados con Galeia (a menos de 4 radios).
- **Se ve** desde el espacio y desde los planetas como una estrella grande con llamaradas azules, del tamaño de verdad según qué tan lejos estés (`galScale`, el sol del espacio `spSunSprite`). **La luz del espacio viene de Galeia** (`spSun` apunta a ella); parado en un planeta sigue siendo de día como siempre.
- **Letrerito al apuntar:** apuntas la nave a un planeta, luna, la isla, un asteroide o Galeia (de los que se ven, `spVisible`) y sale un aro alrededor y su letrerito: nombre; qué es, de qué está hecho y su tamaño; a qué distancia está y cuánto dura el salto (`SPJ`, `spAimTick`, `#spAim`). v317: el contorno y los textos se calculan 5 veces por segundo; entre una y otra solo se mueven (`spAimPon`), y lo que se sale de la pantalla se recorta. Con el planeta ya enfrente, llenando la pantalla, el aro se esconde y queda el letrerito.
- **Apuntar (v303, arreglo de Roger):** se usa el **centro de la pantalla** (la dirección de la cámara), no la punta de la nave: la cámara va detrás y arriba (en 3ª persona la punta queda ~15° más arriba del centro; en la cabina ~7°). En 3ª persona sale una **mirita** en el centro (`#spCross`); en 1ª, el puntero de siempre. Margen ~6° alrededor de cada planeta.
- **Salto hiperespacial:** si el destino está a más de 100 km, sale «🌀 Salto». La nave gira hacia allá (0.9 s; «Frenar» lo cancela) y entra a un túnel de luz: dura de 4 s (100 km) a 30 s (Galeia), no choca con nada y en el camino no se ven planetas; mientras, se van armando los de donde vas a llegar (v317, `PLQ`), para que no haya tirón al terminar. El botón salta a lo que apuntas **al tocarlo** (v303: antes se quedaba con el primer destino porque el botón no cambia de texto; `spJumpNow`). Llega frente al planeta (a 0.8 radios o 4 km) o, a Galeia, a 4 radios de su centro (`spJumpGo`, `spJumpTick`).
- **Calor de Galeia:** a 3 radios de su centro sale «🔥 ¡Demasiado calor!» y la nave ya no avanza (`spGalHeat`).
- **Mapa del Sistema Galeia (ronda B):** «🌌 Espacio» abre con **todo el sistema** (título «Sistema Galeia»): Galeia con su nombre en medio, tú y la isla a un lado. Los planetas que aún no descubres son una **nube de puntitos** de colores (de lejos, `SPM_CLOUD`, adorno) y, ya acercando bastante (unos 36 cuadros de 400 km), **los de verdad** como puntitos de su color sin nombre (`spmDots`). Lo que ya descubriste sale **resaltado** (brillo dorado, `spmGlow`) con su dibujito y su letrero.
- **Tocar** a Galeia, un planeta descubierto o su letrero: el mapa **se acerca solo** (1.1 s, `spmFocus`) y pasa a **verlo en 3D** (el mismo globo de las lunas: se gira y se pellizca). Ahí sale **«✨ Teletransportarse»** (llegas donde aterrizaste la 1ª vez) o, en Galeia, **«✨ Ir cerca de Galeia»** (te deja a 4 radios, `galGo`). «🌌 Espacio» regresa al mapa cerca de donde estabas. Tocar la isla sigue abriendo el mapa de la isla y la estación sigue llevándote a ella.
- **Barrita de lugares (plegable, Roger):** al abrir el mapa empieza cerrada: un botoncito «🌌 ▶» abajo a la izquierda. Al tocarlo se abre la fila de siempre pegada abajo (Galeia, Isla Peluche, Estación y tus planetas) y el botón pasa a «🌌 ◀». Si no caben todos: una rayita dorada debajo muestra en qué parte vas y la orilla se desvanece con su flechita «‹» o «›» (`spmDrop`, `spmScrollInd`). En la Luna Neón igual con «📍».
- **Escala de Galeia (para que no parezca error):** en el juego todo está en miniatura: la Isla Peluche (16 km) hace el papel de la Tierra (12,700 km). Con esa escala Galeia (30 000 km) sería de verdad unos 24 millones de km, 17 veces el Sol, y la isla estaría a unos 685 millones de km (casi como Júpiter del Sol). Lo dice su ficha (datos «Si fuera de verdad» y una nota «🔭 Escala del juego») y su letrerito al apuntarla («30,000 km (escala del juego)»).
- **Fichas abiertas (v302):** los botones del juego (palanca, Saltar, Tirarse, Saludar, Gestos) se esconden mientras el libro está abierto, como con el inventario (antes tapaban el texto).
- **Galeia en 3D:** bola blanca azulada con manchitas que gira, con su brillo y llamaradas atrás (`galGlobe`). **Su ficha** va siempre primero en «📖 Fichas»: estrella azul tipo O, 30 000 km (como 17 soles), más de 30 000 °C, centro del sistema, a 860 000 km de la isla, no se aterriza; botón «Ir cerca de Galeia».
- Prueba: test_v302_galeia (10).

### Planetas
- **28 biomas** (cada planeta tiene **uno solo**): pastel, galleta, sandía, queso, helado, chocolate, gomita, algodón de azúcar, pan, malvavisco, caramelo, bosque, arena, hielo, lava, agua, cristal, hongos, nubes, roca, metal, pantano, tela, flores, otoño, juguetes, playa tropical y noche de luciérnagas (+ el planeta isla).
- **Relieve mezclado:** llanuras, colinas, cordilleras, mesetas, cañones con río y cráteres.
- **Formas (12):** redondo (el doble de probable), grumoso, cuadrado, aplastado, de huevo, con picos, de gota, de cacahuate y de estrella; 3 de cada 10 planetas salen con una de las nuevas: diamante, dado o nube (`SHAPES`, `SHAPES_NEW`). Desde la v316 «abajo» sigue esa forma: caminas derecho en cada cara (más abajo, «abajo» sigue la forma del planeta).
- **7 líquidos:** agua, leche, espeso (chocolate, miel, malteada…), slime, lodo, lava y mercurio; cada bioma tiene el suyo (leche de fresa, jugo de sandía, queso derretido, agua de oasis…).
- **Lagos de verdad (v315, rondas 2 y 3; idea de Roger: «que sea un líquido como el mar de la isla», «con la simulación completa real de las sustancias»):** los 28 biomas y la Luna de queso. Ya no queda ninguno con el plano quieto de antes.

  | Líquido | Dónde | Cómo se ve | Cómo se siente |
  |---|---|---|---|
  | **Agua** | sandía, bosque, arena, hielo, agua, cristal, nubes, roca, tela, otoño, playa tropical, noche de luciérnagas | transparente, con olas y espuma | se nada y se bucea |
  | **Leche** | pastel (de fresa), galleta | blanca, con nata y espuma de burbujitas | se nada y se bucea, pero adentro solo se ve a unos 12 m (46 con goggles); sales blanquito un rato |
  | **Espeso** | queso (derretido), helado (malteada), chocolate, algodón de azúcar (jarabe), pan (miel), malvavisco (chocolate caliente), caramelo, flores (néctar) | lomos lisos, listones que se revuelven despacio y la orilla gordita; en la miel, el jarabe, el caramelo y el néctar se alcanza a ver el fondo en lo bajito | te hundes 62 cm (casi 1 m si te quedas quieto), vas muy lento, tu camino se cierra despacio y al brincar se estiran hilitos |
  | **Slime** | gomita, hongos (baba brillante), juguetes | gelatina con burbujas adentro | te hundes 27 cm y **rebotas**: al caer sales para arriba, y con «Saltar» apretado, cada vez más alto (hasta unos 4.8 m) |
  | **Lodo** | pantano | con grumos, partes más aguadas y burbujas que truenan | te hundes medio metro (76 cm quieto); se quedan tus huellas |
  | **Lava** | lava | placas oscuras con grietas que brillan | donde pisas se rompe la costra y queda **al rojo vivo**, y se enfría en unos 20 s; hace cosquillas (das brinquitos) |
  | **Mercurio** | metal | espejo de metal que refleja un cielo con nubes | casi caminas encima (9 cm), te patinas y al caer saltan bolitas de metal |
  - **Cómo se ve el agua:** transparente en lo bajito y del color de su planeta en lo hondo, con oleaje, olitas, brillitos, el cielo reflejado, espuma en la orilla y olitas que llegan. **El lodo:** casi no se mueve, con grumos suaves, unas partes más aguadas que otras, la orilla mojada y burbujas que se inflan y truenan.
  - **Son dos partes que se juntan sin raya:** el resto del lago (`lvNodo`, una capa por cuadro del suelo) y **el parche** que te sigue (`lvMalla`, 38 m para cada lado; 26 m en Baja), donde la superficie sube y baja de verdad. En el parche, a unos metros de ti (13 m en el agua, la leche y el mercurio, 9 en Baja; 7 a 9 m en los demás), corre **la simulación completa del Modo libre** (el mismo motor, prestado): el agua se abre donde te metes, dejas estela y espuma, las olas viajan y rebotan, el líquido rodea las rocas y salpican gotas de su color. **En el lodo se quedan tus huellas** mientras andes cerca (~25 m) y se borran al irte. Donde nadie toca, la simulación duerme y no cuesta nada.
  - **Nadar en el agua** (desde 1.1 m de hondo; igual que en el mar): flotas con la ola, «Saltar» sube y «Tirarse» baja; en la superficie, un toque de «Saltar» te saca de un brinco; en 1ª persona nadas hacia donde miras. Bajo el agua todo se ve del color del lago (más oscuro mientras más hondo), sueltas burbujas, el sonido se apaga y arriba dice cuántos metros llevas («🌊 5 m»). En lo bajito vadeas: más lento y con chapoteo. El agua moja y lava las manchas.
  - **Los que no se nadan** (todos menos agua y leche): caminas encima, hundido, y la cámara no se mete (desde la v316 también puedes sumergirte: ver abajo «Bucear en todos los líquidos»). **Te embarran de su color** hasta donde llegaron, menos la lava y el mercurio, que no manchan. Cada uno suena distinto (`lvSuena`: glup, boing, plop, tss, tin).
  - **Los demás:** tus amigos se ven nadando y flotan con la ola que ves tú; en tu teléfono también dejan su estela. **Cada teléfono calcula su agua:** no se manda nada, solo la clave `s` (nadando), que antes solo se usaba en la isla. Las criaturas se meten según qué tan pesado es el líquido (`cr`: en el agua, medio cuerpo; en el mercurio, casi nada) y las 5 más cercanas también empujan el líquido. Las hojas de los lagos (pantano, bosque y flores) suben, bajan y se ladean con la ola.
  - **Calidades:** en **Mínima** (o ultra ligero, o sin WebGL 2) solo el resto del lago: las olitas y la espuma se mueven, pero sin parche ni simulación; igual se nada. **Baja:** parche más chico y menos capas de olitas. **Ahorro solo (`LV.eco`):** si en ese teléfono la simulación pasa de 6 ms por cuadro, se achica (6 m en el agua, 5 en los demás).
  - **Lo que cuesta (computadora de pruebas, Baja):** la cuenta del lago, de 1 a 1.4 ms por cuadro mientras te mueves adentro y de 0.4 a 0.8 si estás quieto, casi igual en los siete; los dibujos por cuadro son casi los mismos que antes. **Falta sentirlo en el Huawei.**
  - Los dibujos del lago se preparan al llegar, con la pantalla todavía tapada por el cielo, para que no haya un tirón la primera vez que lo ves (ver abajo «Al llegar, todo se prepara con la pantalla tapada»). Las gotas, las burbujas y los hilitos tienen cada uno su malla (`lvGotaI`, `lvBurbI`, `lvHiloI`).
  - **Colores y olas de cada planeta**, en `STY`: `sh` (bajito), `dp` (hondo), `ola` (qué tan altas; 1.7 en el planeta de agua y 1.5 en la playa), `hond` (a qué hondura ya es el color hondo) y `tin` (cuánto pinta en lo bajito; menos de 1 deja ver el fondo). **Lo de cada líquido**, en `LV_T`: qué sustancia corre, cómo se ve, cuánto te hundes, cuánto frena, qué tan alto brincas, burbujas, rebote y orilla. Para un líquido nuevo: su renglón en `LV_T`, su dibujo (`LV_LECHE`, `LV_ESPESO`, `LV_SLIME`, `LV_LAVA`, `LV_MERC`…) y sus colores en `STY`.
  - Código: `LV`, `LV_T`, `lvTick`, `lvIni`, `lvFin`, `lvNodo`, `lvMalla`, `lvAncla`, `lvPunto` (nivel y hondura cada 80 cm), `lvCon` (presta el motor), `lvCorre`, `lvMueve`, `lvFluye`, `lvOlas`, `lvOla` (qué tan alta va la ola en un punto), `nivelR`, `lvPaso` (nadar, hundirse y rebotar), `lvFreno`, `lvAgarre` (patinar), `lvBrinco`, `lvEspuma` (espuma, y en la lava el calor), `lvChisp` (gotas), `lvHilo` (hilitos), `lvMancha`, `lvAmigo`, `lvHojas`, `lvBurb`. `SP.sw` = nadando, `SP.mud` = adentro de algo que no se nada, `SP.wd` = cuánto te cubre. Pruebas: test_v315_liquidos (38) y test_v315_liquidos2 (22).
- **En los planetas «abajo» sigue la forma del planeta (v316, reportes de Roger del 23 dic: «vas inclinado en lugar de ir recto como en la isla» y «que al moverte mucho por el planeta sí veas que su forma se refleja en su superficie»; en borrador):**
  - **Qué pasaba:** «abajo» era siempre el centro. En una bola queda parejo, pero la cara de un cubo o la cintura de un cacahuate quedaba ladeada 20–30°: ibas chueco, igual que los árboles y los lagos.
  - **Ahora «arriba» sale de la forma grande del planeta** (y de sus ondas enormes). El suelo no cambió ni un centímetro: es el mismo cubo, huevo o nube que ves desde el espacio. En cada cara caminas derecho; al cruzar una orilla, tú, la cámara, el sol y todo lo demás giran poco a poco (el giro se reparte en 120 a 480 m, para que las orillas filosas del dado y el diamante no den un tirón). Las montañas, cráteres y lomas no cuentan: esas se suben y se bajan. **Las dos lunas, tu mundo y el interior de las cuevas siguen usando el centro.**
  - **Inclinación del piso** (mitad de los lugares, a 20 m; entre paréntesis, antes): dado 2° (21), cubo 4 (20), cacahuate 4 (26), diamante 3 (25), nube 6 (23), huevo 4 (10), grumoso 6 (13), gota 5 (12), estrella 5 (14), achatado 7 (18), con picos 7 (12), redondo 4 (5). Los lagos, menos de 2°.
  - **Los planetas son enormes:** en el cubo más chico hay ~1.5 km del centro de una cara a la orilla y en uno mediano ~13 km. En los chicos la forma se nota a pie; en los grandes, volando bajito.
  - **Todo lo que se apoya en el piso** usa ese «arriba»: tú (caminar, correr, brincar, jetpack, nadar, chocar, subirte a las cosas), las cámaras, el sol, lo oscuro de las laderas, los adornos (y cómo se acomodan en su rinconcito), las criaturas (y qué tan largos son sus pasos: `c.paso` mide el suelo de verdad bajo ellas, también en las cuestas), las gotas, burbujas e hilitos de los lagos, el cohete (baja justo debajo de donde estás), las banderas, tus amigos, las bocas de las cuevas, el volcán, los géiseres, los meteoritos, la aurora, las vetas y las pelotas y bumeranes. **Lo que se manda a los amigos no cambió** (la posición de verdad), así que se entiende con la v315.
  - **Barrancos:** vistos desde el nuevo «arriba», algunos sobresalen como techito. Ahí ya no crecen adornos, si llegas a la orilla te caes (antes aparecías abajo) y si brincas debajo topas con la cabeza.
  - **En el aire conservas tu altura** aunque el suelo suba o baje. Antes, brincando contra una pared empinada subías volando pegado a ella. También se quitó el saltito doble al bajarte de un adorno alto en la Luna Neón.
  - **Cuevas de ladera:** ahora se buscan donde de verdad hay ladera; algunas cambiaron de lugar respecto a la v315.
  - Código: `arribaDe(S,d,o)` (hacia dónde es arriba en una dirección), `arribaEn(S,p,o)` (en un punto), `sobrePiso(S,p,up)` (cuántos metros hay al suelo bajando derecho), `pisoEn`, `altR`, `formaR`, `P.nv` (true = usa su forma) y **el marco de cada cuadro** `AL`: `alIni`, `alZ`, `alPon`, `alPiso`, `alNivel` (las alturas de `walkUpdate` y `lvPaso` van en metros a lo largo de tu «arriba»). También `crArriba`, `crPaso1`, `lvEndereza` y `rkJunto`. **Regla:** para parar algo en un planeta usa `arribaDe`, nunca `d` (la dirección desde el centro); para saber qué tan alto está algo, `sobrePiso` o `altOf`. Prueba: test_v316_derecho (14).
  - **Lo que se probó primero y se quitó (23 dic):** aplanar la forma de cerca y dejarla solo para verse desde el espacio. Caminabas derecho, pero a Roger no le gustó: «ya serían todos planetas falsos».
- **Mares de verdad (v316, idea de Roger del 23 dic: «que el líquido que tengan no sean simples charquitos»; en borrador, ronda 1):** antes los lagos eran solo los huecos entre lomas (7 a 21 % del planeta y ~10 m de hondo).
  - **Tres clases de planeta** (sale de su semilla, igual para todos): **con mar** (la mayoría: de 30 a 60 % del planeta y de 40 a 300 m de hondo), **con lagos grandes y hondos**, y **casi secos** (como antes). El de **agua** siempre tiene mar (85–92 %, con islas) y la **playa** también (60–80 %). El desierto y la roca, pocas veces. Los asteroides y las lunas no cambian.
  - **De la orilla hacia adentro:** playa pareja, bajada suave, talud, fondo y a veces **fosas**; en medio, **islas** que suben suave. Cerca del mar se acaban los cerros y la arena de la orilla es más ancha.
  - **Es el líquido de cada planeta:** mares de lava, miel, chocolate, gomita, lodo, mercurio… En todos menos la lava se bucea hasta el fondo. Se ven desde el espacio en el mismo lugar.
  - **El agua de lejos también es agua:** antes iba pintada en el suelo y con un mar grande se notaba la raya. La lava de lejos tiene manchas grandes que brillan (las grietas se volvían rayitas).
  - **Siempre en lo seco:** si llegas (o tu bandera quedó) en medio del mar, apareces en la tierra más cercana. **Volando sobre mar abierto no se aterriza:** dice «🌊 Aquí es puro mar. La tierra más cercana: ↙ 1.5 km». Las cuevas y huecos no caen en el mar; los volcanes sí pueden ser islas.
  - Los planetas cambiaron de terreno respecto a la v315 (lagos, cuevas y adornos en otro lugar): dos amigos con versiones distintas verían terrenos distintos.
  - Código: `MAR_T` (qué tan seguido y cuánto mar por tipo), `marPrep` (lo de cada planeta: `P.rf.mar`), `marN`, `marX` (metros desde la orilla), dentro de `reliefAt`; `SB_AM` = cuánto de las lomas finas va ahí. Prueba: test_v316_mares (11).
- **Terreno variado (v316, idea de Roger del 23 dic: «que se vea mucho más variado con diferentes variaciones del terreno»; en borrador, ronda 2):** cada tipo de planeta tiene sus formas, además de los cerros, cordilleras, mesetas, cañones y cráteres de siempre.
  - **8 formas** (se reparten por zonas; de 5 a 60 m): **dunas** (un lado suave y otro parado), **costillas** (lomos en fila), **barras** (bloques cuadrados de distintas alturas, como tablilla o piezas de juguete), **hoyos** (como los del queso), **bultos** (medias bolas), **remolinos** (como betún), **montículos** (cerritos de cima plana) y **grietas**. Por ejemplo: desierto = dunas y grietas; bosque = montículos, lomos y hoyos; queso = hoyos y bultos; chocolate = barras; helado = remolinos; juguetes = barras altas.
  - También **valles anchos** de fondo parejo, **terrazas** (escalones en los cerros) y **acantilados** en algunas costas. El color marca lo alto y lo hondo, con un segundo tono en cada planeta.
  - Todo se sube y se baja caminando. No hay formas en las playas ni adentro de los huecos de las cuevas. Las criaturas rodean las paredes empinadas y en las laderas miran hacia donde de verdad avanzan (`c.fd`); los adornos en una pared se entierran un poco más para no dejar una orilla en el aire.
  - **De lejos** las formas se apagan, pero el suelo queda a su altura promedio (`FO_M`) y la faldita de cada cuadro es más larga: así no hay escalones ni rendijas entre lo de cerca y lo de lejos. El agua de lejos ya es agua también en los planetas de puros lagos.
  - **Monumentos naturales:** cosas de 15 a 70 m, más o menos una cada 600 m, que se ven de lejos (hasta 2.2 km; 900 m en Mínima): **arco** (pasas por debajo), **columnas** de seis lados, **aguja**, **piedra en equilibrio**, **costillas**, **cuerno** en espiral, **anillo** (también se cruza), **pila** de capas, **círculo de piedras** y **cristales**. Cada tipo de planeta tiene de 3 a 4 formas con sus colores. Son sólidos (el cohete también choca) y siempre los mismos para todos. No salen en laderas empinadas, en lo hondo del mar ni junto a cuevas.
  - **Lo que cuesta (Baja):** cerca de 7 % más triángulos y 8 % más dibujos que con los mares solos. De lejos, los monumentos usan una versión sencilla.
  - Código: `FORMAS` (qué formas lleva cada tipo: [forma, separación, altura]; `te` terrazas, `va` valles), `formaPrep`, `surfForma` (`FO_H` = lo que subió), `SB_FO` (cuánto de las formas va ahí), `MO_F` (las figuras), `MO_T` (cuáles y de qué color por tipo), `moItem`, `moTick`, `moSol`, `moChoca`, `moEn`. Prueba: test_v316_terreno (15).
- **Bucear en todos los líquidos y vida en el fondo (v316, idea de Roger del 23 dic: «estaría bien poder sumergirse en todos los líquidos menos en la lava… y unos goggles especiales»; en borrador, ronda 3):**

  | Líquido | Cómo se bucea | Se ve (m) | Con goggles (m) |
  |---|---|---|---|
  | Agua | como en el mar de la isla | 44 | 120 |
  | Leche | igual que el agua | 12 | 46 |
  | Slime | lento | 7.5 | 32 |
  | Espeso (chocolate, miel…) | lento y pesado | 7 | 27 |
  | Lodo | lentísimo | 6.5 | 17 |
  | Mercurio | cuesta bajar y te empuja hacia arriba | 6.5 | 19 |
  | Lava | no se puede | – | – |

  - En los que no son agua: parado encima, en lo hondo (más de 1.9 m), **mantén «Tirarse»** para sumergirte y bajar; «Saltar» sube, y al llegar arriba vuelves a caminar encima. La primera vez sale un avisito.
  - **La cámara baja contigo** (en lo que no deja ver se acerca, para que siempre te veas). Mientras más hondo, más oscuro: el color y también las luces; con goggles, la mitad.
  - **Vida en el fondo:** 56 cosas distintas, según el líquido. **Agua:** algas, corales, abanicos, anémonas, esponjas de tubo, estrellas, conchas, caracolas, peñones, chimeneas y farolitos que alumbran. **Leche:** aritos de cereal, galletotas, fresas, malvaviscos, popotes, una cucharota. **Espeso:** gotas congeladas, azúcar en cristales, nueces, panales, dulces, remolinos. **Slime:** rizos, bultos, hongos de gelatina, donas, antenas que brillan. **Lodo:** raíces, troncos, helechos, huesos de juguete, una botella. **Mercurio:** tornillos, engranes, resortes, esferas, focos. Las grandes son sólidas.
  - **Criaturas marinas del planeta (v316, idea de Roger):** ya no hay peces de la isla; nadan las especies propias de cada planeta. Ver «Criaturas», abajo.
  - **Solo existe mientras vas sumergido:** arriba no cuesta nada. Abajo se dibuja menos que en tierra (Baja: ~120 mil triángulos y 65 dibujos; en tierra, ~235 mil y 130), porque lo que tapa el color del líquido ya no se dibuja (`QT.nf`).
  - **Goggles de buzo:** ver sección 7. Van en la presencia como `bz` (solo cuando los traes puestos).
  - Código: `LV_T` (`vi`, `vg` = hasta dónde se ve sin y con goggles; `bz` = cómo se bucea lo que no es agua), `lvPaso`, `lvNada`, `lvCamHondo`, `lvOscuro`, `lvLuces`; `ADM` (los moldes del fondo por líquido; para agregar uno: su molde en `.m` y su nombre en un renglón de `.rin`), `FDO`, `fdoCelda`, `fdoTick`, `fdoSol`; `BZ`, `bzPon`, `bzTick`, `uwVe`. Pruebas: test_v316_buceo (23) y test_v316_marinas (17).
- **Boca de las cuevas (v316):** entras en cuanto pisas su orilla; a veces el borde de piedra te detenía a un paso.
- **Pisas lo que ves (v315):** el suelo se dibuja con cuadritos de varios metros, y antes se pisaba la fórmula exacta: entre punto y punto quedabas hasta 1 m arriba o abajo de lo dibujado (en Baja, el peluche flotaba o la cámara se metía bajo el suelo). Ahora `surfMalla` busca el triangulito que está debajo de ti y todo se apoya ahí: tú, la cámara, los adornos, las criaturas, el cohete, las banderas, las vetas y los eventos (lo que se puso antes de que se armara el suelo se vuelve a sentar solo, `surfSienta`). **Para decidir dónde va algo que debe ser igual para todos se sigue usando la fórmula** (`surfSR`, `evDry`, `dryNear`): lo dibujado cambia con la calidad de cada teléfono.
- **Otros arreglos de la v315:** en Mínima, algunos planetas tenían sus lagos solo pintados en el suelo (ya tienen su líquido); la niebla de los planetas es del mismo color que su cielo (salía más oscura); de lejos, los lagos se pintan del color que tienen de cerca (`liqF`); las lucecitas, copos y polvo del aire se ven encima del lago (antes el lago las tapaba); en Caricatura, Neón y Crayones ya no se marcan las orillas del fondo del lago, sino la del agua; y al llegar a pie junto a un lago el cohete se estaciona del lado seco.
- **Arreglos de la revisión (v315, 22 dic):** «Llamar a mi cohete» junto a un lago lo estaciona del lado seco y nunca adentro de un edificio de la Luna Neón (`rkSeco`, el mismo que se usa al llegar a pie); «Volver al cohete» te seca (`lvSeca`); las hojas de los lagos ya no salían dobles al alejarte y regresar (`nd.hoj`).
- **Al llegar, todo se prepara con la pantalla tapada (v315, 22 dic):** la primera vez que sale algo con un dibujo nuevo, el teléfono lo prepara y el juego da un tironcito. La peor era **la primera vez que te embarrabas en un lago**: son todas las telas de tu peluche (en la isla, en la v277, eso trababa el Huawei ~2 segundos). Ahora, mientras el cielo del planeta tapa la pantalla, se preparan en dos pasos: 1) lo que se sabe sin esperar al suelo: el lago con sus gotas, burbujas e hilitos, las criaturas de ese planeta, las bocas de las cuevas, una muestra de 150 adornos y tu peluche limpio y embarrado; 2) con el suelo ya armado, todo lo que hay alrededor y lo de los eventos. El cielo espera a que terminen, máximo 4.5 s como siempre (en la computadora de pruebas la llegada dura lo mismo que antes). Al voltear, caminar, nadar y embarrarte ya no se prepara nada (antes, de 1 a 8 cosas por planeta). Código: `PREP`, `prTick`, `prLago`, `prCriaturas`, `prCuevas`, `prAdornos`, `prPeluche`, `prAlrededor`. **Si un planeta tiene algo nuevo que sale después de llegar, agregarlo ahí.**
- **Lo sólido (v315, idea de Roger: «no traspasar nada que debería detenerte»):** antes nada de los planetas ni de las lunas te detenía, salvo los edificios de la Luna Neón.
  - Cada adorno guarda la **forma real** de sus piezas (caja, cilindro, bolita, cono, pirámide, aro, arco, cuña o cápsula). Lo alto te detiene (también con turbo); hasta **medio metro** lo subes caminando; saltando te paras encima (en lo muy inclinado te resbalas); por debajo de un arco o de un hongo alto pasas; al saltar, la cabeza no atraviesa los techos; y si vas de subida bajo un techo, te detienes donde ya no cabes (antes, en una cuesta, lo atravesabas: `solTope`, `solAgacha`).
  - **Blandito, se atraviesa:** flores, pasto, carrizos, hojas caídas, hojas de los lagos y lucecitas (`userData.bl` en `surfProp`; en los adornos con detalle de la v316, los moldes sin `sol`). Si es una flor gigante, su tallo sí detiene. **Todo adorno nuevo es sólido solo; si debe atravesarse, ponerle `bl()`.**
  - También cuentan: tu cohete o nave y los de tus amigos (estacionados), las vetas de los asteroides, los postes y letreros de la Luna Neón, la caja de vidrio de la Pesca, el montículo de las cuevas y, adentro, sus piedras, cristales y cofre. A las placas de los minijuegos te subes por cualquier lado (`userData.sube`). No cuentan: las banderas, lo de los eventos (piedras, géiseres) y las bocas redondas de las cuevas.
  - **Nada hueco:** el queso, la sandía y los arcos estaban abiertos por los lados del corte; ahora van cerrados (desde la v316 los hacen los moldes de AD). La sandía además estaba enterrada a la mitad.
  - **Nada cuelga en las laderas:** lo grande se hunde hasta apoyar toda su base (si no cabe, no sale) y lo planito (cráteres, pistas, botones) se acuesta siguiendo el suelo (`solAsienta`).
  - Volando no chocas con los adornos (solo al caminar). Las criaturas siguen esquivando los grandes con lo de antes (`nd.dc`).
  - No cuesta dibujos: solo se revisa lo que tienes cerca, 5 veces por segundo. Código: `SOL`, `solPack`, `solForma`, `solDist`, `solBusca`, `solPush`, `solTop`, `solTecho`, `solMallas`, `SOL_STEP`. Prueba: test_v315_solidos (18).
- **Adornos con detalle, en rinconcitos (v316, idea de Roger; en borrador, 23 dic):** antes cada planeta tenía de 1 a 7 cositas hechas con figuras simples, regadas una por una. Qué hay en cada uno (primero los grandes, luego medianos y chiquitos):
  - **Pastel (12):** grandes, el pastel de 3 pisos (betún que gotea, orilla de conchitas, chispas, velitas y cereza) y la rebanada con sus capas; medianos, panquecito, vela con cera que escurre, paleta de remolino con moño, dona glaseada, torre de macarrones y fresa con crema; chiquitos, merenguitos, chispas en el suelo, cerezas y rosetas de betún.
  - **Bosque (12):** grandes, el roble (raíces, ramas, hueco y copa con bultos de hojas) y el pino con piñitas; medianos, arbolito con manzanas, tronco caído y tocón (con sus anillos, musgo y hongos), arbusto con moras, roca con musgo y flores, helecho; chiquitos, hongos con lunares, florecitas, pasto y bellotas.
  - **Dulces (ronda 2):**
    - Galleta: casita de jengibre, torre de galletas; galleta mordida, muñequito de jengibre, galleta rellena, vaso de leche; gotas de chocolate, galletitas, migas.
    - Chocolate: fuente de 3 pisos, tableta gigante con su envoltura; trufa, pila de bombones, fresa con chocolate, barquillos, taza con malvaviscos; cuadritos, granos de cacao, gotitas envueltas.
    - Helado: cono de 3 bolas, copa de helado; paleta, bola derretida, vasito, sándwich de helado, cono caído; gotitas, chispas, cerezas, conitos.
    - Caramelo: bastones cruzados con moño, árbol de caramelo; paleta, caramelo envuelto, mentas, gomitas con azúcar, pirulín; mentitas, perlitas, bastoncitos.
    - Malvavisco: fogata con brochetas, muñeco de malvavisco; brocheta, pila, galleta con malvavisco y chocolate, arco torcido, taza, tronco; malvaviscos mini, nubecitas, galletitas.
    - Algodón: árbol de algodón, carrito con toldo; cono, arbusto, bolsa, remolino; motitas, perlitas, hilitos.
    - Gomita: osito gigante, aro gigante (pasas por en medio); osito, gusano, gajos, botellita, corazones; frijolitos, aritos, ositos mini. Se ven translúcidas (`fr`) sin serlo: así no pesan.
  - **Comida y cosas (ronda 3):**
    - Pan: hogaza rebanada, torre de hotcakes con miel; conchas, cuernito, baguettes, tostada con mermelada, trenza; bollitos, mantequilla, trigo, migas.
    - Queso: cuña gigante, rueda con su cera; cuña, cubito con aceituna, quesillo, fondue, torre de rebanadas; cubitos, lonjas, uvas.
    - Sandía: sandía cortada, media luna gigante; sandía, paleta de sandía, mata con flores, cuarto, balde; semillas, cubitos, flores.
    - Juguetes: castillo de bloques, tren con vagón; bloques, pelota, torre de aros, trompo, xilófono, patito, cohete; canicas, dados, piezas de rompecabezas.
    - Tela: carrete gigante con aguja, torre de cojines; carrete, botones, estambre, alfiletero, corazón cosido, dedal; botoncitos, alfileres, listones.
    - Metal: engranes, antena; tornillo, tuercas, resorte, tubo con llave de paso, barril, llave; tuerquitas, tornillitos, engranitos. Llevan reflejo (`en`, `mt`).
  - **Naturaleza (ronda 4):**
    - Otoño: robles naranjas, pacas de heno con calabazas; arbolito, calabazas, montón de hojas con rastrillo, tronco, tocón; hojas secas, bellotas, hongos, calabacitas.
    - Flores: girasol gigante, rosal; tulipanes, margaritas, lavanda, hortensia, maceta, regadera; florecitas, pasto, tréboles.
    - Pantano: sauce con cortinas de ramitas, manglar con raíces en zancos; tules, planta carnívora, tronco, hongo, roca; hongos, pasto, helechitos, hojas de nenúfar.
    - Desierto: saguaro con flores, arco de piedra (pasas por abajo); nopal con tunas, cactus barril, agave, piedras en equilibrio, rodadora; piedritas, cactitos, pasto seco.
    - Playa: palmera, castillo de arena, sombrilla con toalla; cubeta y pala, coco con popote, tabla de surf, pelota; conchas, estrellas, caracoles, pasto.
    - Océano: coral gigante, palmera; coral cerebro, coral de tubos, algas, ancla, cofre del tesoro, almeja con perla; conchas, estrellas, caracoles, burbujas.
    - Hongos: hongo gigante con sus laminitas, casita de hongo; racimo, campanas que brillan, tronco con repisas, morillas, bola; hongos, esporas que brillan, pasto.
  - **Fantasía (ronda 5):**
    - Hielo: iglú, témpano, pino nevado; muñeco de nieve, cubos de hielo, puntas, montón de nieve; copos, bolas de nieve, cristalitos.
    - Lava: volcancito, columnas de basalto; agujas negras, árbol quemado, roca con grieta que brilla, huevo de lava; brasas, piedritas, flamitas.
    - Cristal: racimo gigante, geoda; racimo, flor de cristal, anillo, obelisco; cristalitos, gemas.
    - Roca: piedras en equilibrio, arco (pasas por abajo); menhir con espiral, pila, fósil, roca con cristales, roca; piedritas, pasto, cristalitos.
    - Nubes: nubota, arcoíris, globos con canasta; nube, nube con estrella, molinillo, nube con lluvia, luna; nubecitas, estrellitas, plumas.
    - Luciérnagas: árbol de luces, farol de hoja; hongo que brilla, frasco con luces, helecho, juncos, piedra; lucecitas, hongos, flores, pasto.
    - Neón (solo su planeta): torre, arco, pirámide; cubos, antena, palmera, prisma, esfera; barritas, piramiditas, aros. No se ponen encima de las plazas de la carrera ni de «¡Pinta el planeta!».
  - **Rinconcitos:** en vez de salir solos, van juntos: un pastel con su vela y sus chispas, un roble con hongos y bellotas al pie, una arboleda de pinos; entre ellos quedan claros. Las recetas (`AD.tipo.rin`) dicen qué va en cada uno y qué tan seguido sale; en las zonas tupidas hay más. De vez en cuando sale un mediano gigante (2.3 veces). En el lago del bosque, las hojas también van en grupitos.
  - **Iguales para todos:** se siembran por parcelas de ~150 m que no cambian con la calidad (antes, dos teléfonos con distinta calidad veían adornos distintos en el mismo planeta). En una sala, tu amigo ve el mismo pastel en el mismo lugar.
  - **Cerca y lejos:** cada adorno tiene una figura con detalle (300 a 4600 triángulos) y una sencilla con la misma forma, colores y luz (20 a 260). La detallada se ve a menos de 20/29/42/55/70 m según la calidad (`AD_D`; los medianos 1.35 y los grandes 2.1 veces más lejos). La tarjeta de video decide con la misma cuenta en las dos: nunca salen las dos ni ninguna. Lo chiquito se deja de dibujar 3.4 veces más lejos que eso.
  - **Se mecen:** hojas, flores, pasto, helechos y flamas, con un vientito (solo de cerca).
  - **Sólidos y subibles** como siempre: cada molde trae aparte sus figuras sencillas para chocar (`A.sol`). El pasto, las flores, los helechos, las chispas y lo chiquito se atraviesan (el molde no lleva `sol`) y se acuestan siguiendo la ladera.
  - **Lo que cuesta (medido el 23 dic en la compu, 40 vistas iguales de la v315 y de ahora, sin criaturas; triángulos y dibujos por cuadro):** pastel en Baja 177 mil → 177 mil y 97 → 76 dibujos; bosque en Baja 180 mil → 208 mil (+15 %) y 58 → 65 dibujos; bosque en Mínima 127 mil → 168 mil (+32 %); en Alta, pastel +9 % y bosque +19 %. El tiempo de pintar quedó entre −15 % y +7 % (la compu pinta sin tarjeta de video: falta sentirlo en el Huawei). Si el bosque se siente pesado, lo primero es bajar `AD_D` o `QT_DECO` en esa calidad (no `ra`: cambiaría la cantidad para todos). Armar un cuadro del suelo, 3.7 ms contra 3.8.
  - **Lo que cuesta en todos (23 dic, Baja, 32 vistas iguales, promedio de triángulos por cuadro, v315 → ahora):** bajan mucho desierto (873 → 245 mil), flores (1243 → 533 mil), gomita (326 → 175), nubes (432 → 274), algodón (493 → 311), sandía (261 → 172), galleta (275 → 230); casi igual pastel, helado, caramelo, malvavisco, pan, tela, metal, pantano, playa, océano, hongos, otoño, luciérnagas y neón (−11 % a +9 %); suben lava (146 → 226), chocolate (150 → 231), roca (134 → 194), juguetes (137 → 194), queso (212 → 250), cristal (134 → 158), bosque (178 → 207) la luna de queso (135 → 167) y hielo (184 → 204). La peor vista de los que suben queda en 372 mil, muy por debajo de lo que ya pedían flores o desierto en la v315 (1954 y 1228 mil). Dibujos por cuadro: de −29 % a +19 %. Los moldes se hacen al llegar, con el cielo tapando la pantalla, y se sueltan al irte.
  - Código: `AD` (los moldes y rinconcitos por tipo), `ADN`, `adNuevo` (el taller: `adSabana`, `adTorno`, `adTubo`, `adBola`, `adAro`, `adPrisma`, `adPiel` = una sola piel con raíces y ramas), `adNodo`, `adRincon`, `adJunta`, `adCopias`, `adTick`, `adMat`, `adPrepara`. Herramienta: `herramientas/adornos.py` (`hoja` = una foto de todos, `tono` = si el de lejos tiene la misma luz; se guarda en `AD_LU`). Prueba: test_v316_adornos (`TIPOS=a,b` para revisar solo unos planetas).
  - **Cómo agregar otro planeta:** `AD.tipo={ra, tin, rin, m}`. Se revisa con `TIPOS=tipo python3 test_v316_adornos.py`.
  - **Lo que se quitó (v316):** las recetas viejas de los 29 tipos en `surfProp` y `decoObj`, y las figuras que solo usaban ellas (la rebanada, la cuña, el medio aro y el cactus). `surfProp` y `decoObj` se quedan nada más para las piedras de los asteroides y las hojas de los lagos.
  - **Las 5 rondas quedaron hechas el 23 dic** (los 29 tipos). Falta: que Roger los vea en el artifact, sentir la fluidez en el Huawei y la lista completa de pruebas.
- **Criaturas (rehechas en la v315, con ideas de Roger):**
  - **Cuántas:** de 1 a 10 especies por planeta; de **12 a 40 criaturas** a la vez (28 como máximo en calidad Mínima y ultra ligero). Antes eran de 1 a 28.
  - **Te acompañan:** las que quedan a más de 200 m reaparecen cerca, la mitad de las veces **adelante de ti** (a unos 135–170 m, creciendo en un segundo) y si no, a tus espaldas. Al reaparecer **salen distintas**: otra especie de ese mismo planeta, otros tamaños (a veces crías) y otra cantidad. Las chiquitas y medianas andan en **familia**. Cada teléfono las acomoda por su cuenta: tus amigos ven las mismas especies, pero no en el mismo lugar.
  - **Una sola piel:** brazos, piernas, orejas, antenas blanditas, colas y alas nacen del cuerpo y se doblan con huesitos; las manitas, los pies y las puntas llevan el segundo color. Aparte solo lo durito (cuernos, brotecito, flores o cristales, cresta, pico, caparazón y concha) y los ojos. De 1 a 4 ojitos saltones, sin boca; las casi blancas llevan un aro de fieltro.
  - **Tres clases (v316, 23 dic, idea de Roger): aéreas, terrestres y marinas.** Cada planeta tiene la mezcla que le tocó (siempre la misma para ese planeta) y en 1 de cada 5 son **todas de una sola clase**. Las marinas solo existen donde hay líquido hondo (océano y playa tienen más). En el **libro**, la ficha del planeta las separa en tres secciones, cada una con su cuenta («Marinas · 2 de 3»). Algunas especies de antes cambiaron de cuerpo: conservan su nombre y si ya las descubriste. Código: `crClase` (pone `sp.cl`: 0 aérea, 1 terrestre, 2 marina), `spClase`.
  - **14 cuerpos terrestres:** frijol, bola, alto, aplanado, cubo, estrella, gusano, dinosaurio, honguito, dona, pera, caracol, dos bolitas y huevito con cascarón.
  - **9 cuerpos aéreos (v316):** mariposita, abejita gordita, murcielaguito, dragoncito largo, globito y semillita que gira; y los de antes: pajarito, medusa y fantasmita.
    - **Piezas:** alas de mariposa (con manchitas), de libélula, redondas, de murciélago y de plumas; colas de cometa con moños, aguijón, de flecha, cordel, cordel con moños y canastita; hélice en la cabeza; además antenas, cuernos, orejas, corona, crin, vela… Tabla `AIR_PZ` (qué le puede tocar a cada cuerpo).
    - **Cómo vuelan (`AIR_V`, `airAlto`):** cada una a su altura (la abejita a 1–4 m, el murciélago a 3–10, el dragoncito hasta 17), suben y bajan, rodean las lomas y cruzan los mares por arriba. Aletean más fuerte al subir; el pajarito, el murciélago y el dragoncito planean a ratos. **Mariposas, abejitas, pajaritos y semillitas bajan a descansar** con las alas juntas, y si te acercas a menos de 2 m se van volando. Las curiosas bajan a verte. Nunca se posan en el líquido.
    - Movimientos de la tarjeta de video: 16 (alas; `uP.y` las junta arriba, `uQ.x` hacia atrás) y 17 (hélices, que son piezas duras).
  - **8 cuerpos marinos (v316):** pececito (redondito, alto, de torpedo o cabezón), anguilita, mantarraya, tortuguita de mar, pulpito, caballito de mar, ballenita y estrella nadadora (y a veces medusas).
    - **Piezas:** en el lomo aleta de triángulo, vela, crin, cinta o pinchitos; cola de abanico, luna, listón, hoja, doble, estrella o de ballena; aletas redondas, largas, de ala o remos; tentáculos rectos o rizados; foquito, bigotes, corona. Tabla `MRN_PZ`.
    - **Cómo nadan (`MRN`, `mrnTick`, `MRN_V`):** en grupo las chiquitas y solas las grandes, cada quien a su hondura; se inclinan al subir y bajar. Algunas se acercan a darte vueltas; si las tocas se hacen a un lado, y las muy grandes te apartan a ti. Desde la superficie se ven sus lomos cuando suben a asomarse, y pececitos, mantarrayas y ballenitas **brincan** fuera del líquido. En la **lava** no se bucea: nadan asomadas. Son de 8 a 30 a la vez según la calidad, solo existen cuando hay líquido hondo cerca, y cada teléfono las acomoda por su cuenta. Se anotan en el libro al verlas de cerca.
    - Movimientos de la tarjeta de video: 9 (ola de lado), 10 (ola de arriba abajo), 11 (alas de manta), 12 (aletas), 13 (tentáculos), 14 (aletita que tiembla) y 15 (estrella).
    - Para agregar un cuerpo que nade o vuele: su masa en `CR_FORMA`, su giro en `CR_GIRO`, su nombre en `SP_SHAPE_N` (y en inglés), sus piezas en `MRN_PZ`/`AIR_PZ`, su manera de moverse en `MRN_V`/`AIR_V` y que salga en `MRN_FO`/`AIR_FO`.
    - **Cuánto cuesta:** lo mismo que antes o un poco menos (Baja, en tierra: 160–240 mil triángulos; buceando: 80–140 mil).
    - **Defectos viejitos corregidos al revisar 3000 especies de verdad:** alitas y colas de estrella que quedaban sueltas, dedos de los pies pegados entre sí, y ojos tapados por las orejas caídas.
    - Pruebas: test_v316_marinas (17) y test_v316_aereas (15).
  - **Cabeza:** orejas (de siempre, caídas, de osito, de murciélago), antenas (dos, una sola que brilla, en espiral), cuernos (dos, de borrego, uno solo, de venado), brotecito, copete o sombrero de hongo. **Espalda:** cresta, alitas, picos, caparazón con placas, aleta, joroba, flores (cristales en las duras). **Cola:** de bolita, ardilla, larga, castor, pez, espiral o con estrella que brilla. **Brazos:** normales, largos, aletitas, cuatro, pinzas o sin. **Pies:** normales, de ave, de pato, con deditos o uno solo. **Detalles:** ojos en palitos, cachetes, melena, lunares que brillan. Lo que no combina se quita solo.
  - **Materiales** según el planeta: peluche, pelo, gomita, metal con remaches, galleta con chispas, glaseado, chocolate, caramelo de rayas, malvavisco, cristal, piedra, lava con grietas que brillan y los que brillan.
  - **Moverse de forma natural (v316, ronda 2, idea de Roger; en borrador, 22 dic):** vale para planetas, lunas y cuevas.
    - **Pausas:** caminan 3–9 s, se paran 1.6–6 s, miran a los lados (o a ti, si estás a menos de 9 m) y siguen; pasan parados más o menos un tercio del tiempo. Si el mayor de una familia se para, los demás se van parando. Solo algunas son curiosas (55 %, cambia cada 7–15 s): se acercan a verte un ratito y se van.
    - **Arrancan y frenan poco a poco, y nunca se voltean de golpe** (antes, frente a un lago o adorno, daban media vuelta en un cuadro): buscan por dónde pasar (`crPasa`, `lcLibre`).
    - **Giros:** primero voltea la cabeza, luego se tuerce el cuerpo (los pies se quedan) y al final siguen colas y orejas; se ladean hacia adentro de la vuelta. Cada uno de los 31 cuerpos tiene su manera en `CR_GIRO` (desde qué altura se tuerce, cuánto, y los largos —gusano, dino, caracol— cuánto se curvan como arco) y su material en `CR_FLEX` (la piedra y el cristal casi no se doblan; la gomita, más). El gusano y el caracol solo dan vuelta avanzando, en curva.
    - **Piezas y ojos siguen la misma curva:** cada punto guarda `aG` (cuánto cae en la curva, su distancia a la raíz, cuánto sigue a la cabeza y cuánto se mece; `crDobla`). Lo durito (cuernos, caparazón, concha, flores) gira completo con su raíz: al agregar una pieza dura hay que llamar `raiz(p)` antes de dibujarla. Los ojos van en `M.oj`.
    - **Pies que sí pisan (`crPaso`):** el paso sale de lo que la criatura se movió DE VERDAD ese cuadro (`crMidio`; también si la empujas o se aparta de otra), y su largo depende de la altura de sus patas: patas largas, pasos grandes y lentos. El pie que pisa retrocede justo lo que avanza el cuerpo. Antes cada ciclo avanzaba siempre ~80 cm y, además, **el pie se levantaba cuando le tocaba pisar** (por eso parecía que flotaban; el robotito también lo tenía). Resbalan menos del 12 % de lo que avanzan.
    - **Sin patas:** el gusano ondula con una ola que se queda quieta en el suelo mientras él avanza; la de un solo pie avanza brincando; la medusa se impulsa al encogerse; pájaro y fantasma se ladean y su falda se queda atrás.
    - **Lunas:** el ratoncito ahora sí mueve sus 4 patitas (galopa si huye) y voltea la cabeza; el gatito y el robotito pisan de verdad (el robotito gira en su lugar y luego camina derechito); el gusanito se curva; la medusa que te rodea te mira. Código: `lcStep`, `lcGira`, `lcMueve`, `rqMueve`, `crPata` (patita con huesito).
    - Código: `crPiensa` (qué quiere hacer), `crAvanza` (girar y avanzar), `crAnima` (paso, curva y mirada). Prueba: test_v316_movimiento (11): volteos, pausas, resbalón y las 505 combinaciones de cuerpo y pieza torciéndose al máximo.
  - Código: `CR_FORMA`, `crPartes`, `crPiel`, `crFig`, `crTela`, `crMat`, `crVaria`, `crLleva`, `spawnCritters`, `crRenueva`, `crFamilia`. Cómo agregar una pieza: `herramientas/modelos/LEEME.md`. Prueba: test_v315_criaturas (14).
- **Especies y libro:** se descubren y salen en el **Libro de planetas** (fichas). Desde la v315 la ficha dice su forma, su tamaño y de qué está hecha con la palabra bien puesta («frijolito pequeño de galleta», «bolita mediana metálica»; `spFicha`) y está completa en inglés («Small cookie bean»), igual que los avisos «¡Al lago de …!»; su foto se arma de a poquito y no le quita la figura a una criatura que anda viva (`F.vivo`). Logro «Naturalista». Las criaturas no atraviesan los adornos grandes (v298: se da la vuelta; `lcDecoHit`, los adornos guardan dónde están en `nd.dc`).
- **Criaturas únicas de las lunas (v298, idea de Roger):** en lugar de las de los planetas, cada luna tiene las suyas (mismas claves del libro: luna#0–2, neon#0–3, lo ya descubierto sigue contando). Todas con ojitos saltones y sin boca.
  - **Luna de queso:** 🐭 *Ratoncito de queso* (v315: todo de queso, con hoyitos; cada uno tiene 3 hoyos cerca: si te acercas corre al hoyo más lejos de ti, se mete y luego se asoma por otro), 🐛 *Gusanito de queso* (v315: una sola piel con pancitas de dos quesos; se mete bajo el suelo y sale 6–10 m más allá), 🐌 *Caracol de galleta* (concha de 4 galletas saladas acostadas y apiladas, v315: con queso fundido entre ellas, gotitas que caen y rastro; se esconde en ella si te acercas y sale cuando te alejas).
  - **Luna Neón:** 🪼 *Medusa de neón* (8 combinaciones de colores, con líneas de luz que pulsan en su piel como las del suelo: una capa que brilla encima; te rodea flotando), 🤖 *Robotito de cable* (v315: con cables que se estiran y pantallita en el pecho: barras, «!» y corazón; camina recto y da vueltas en esquina; te mira, parpadea la antena y te sigue unos pasos), 🐱 *Gatito de neón* (rayas que brillan; te sigue un rato; 3 de cada 10 edificios tienen uno en el techo, que te sigue si subes), ✨ *Lucecitas pixel* (grupos de 15 a 25 cuadritos de luz con ojitos (`lcPixN`; giran en 3 capas) y brillo alrededor, que van cambiando de color rojo → verde → azul y pulsan; se dispersan si llegas caminando; libres nunca quedan bajo el suelo (ni en lomas). **Si te quedas quieto 2 s cerca, el grupito se te pega de verdad**: cada lucecita se pega sobre tu peluche (lugares buscados con rayos hacia su cuerpo, del tobillo para arriba: `lcStickLayout`); si su lugar ya está ocupado, se pega encima de la que está ahí (se apilan hacia afuera); se mueven contigo y brillas con sus colores (`lcPixStuck`), aviso «✨ ¡Las lucecitas pixel se te pegaron!» (máximo una vez cada 30 s); al moverte se dispersan. Tus amigos te ven brillar con ellas: presencia `lp` = cuántas tienes pegadas; `lcPixPose`, `lcAuraAt`, `lcRemoteAuras`, `LC.stuck`).
  - **Comportamiento en la Luna de queso (v303, arreglo de Roger):** se esconden solo muy de cerca. **Ratoncito:** a ~2.6 m (+1.2 por tamaño) corre a su hoyo, baja en casi 1 s, espera 1.5–3 s y **se asoma** con la cabecita mirándote hasta que te alejas; los **hoyos se ven hundidos** (embudo oscuro sin luz + orilla de queso, `lcHoles`, `LC.rim`). **Gusanito:** a ~2.2 m (+1 por tamaño) se mete y deja un **montoncito de tierra** (`LC.mound`). **Caracol:** solo a ~1.5 m se mete en su concha y sale rápido; cuerpo más grande con cabeza y antenitas. Cerca de ti hay ~7 despiertas (≈3 ratones, 2 gusanitos, 2 caracoles).
  - **Repartidas parejo por toda la luna:** un lugar cada ~50 m (puntos de Fibonacci, `lcGen`, ~20 000 en la Luna de queso); solo las cercanas (95 m; 60 en Mínima) tienen cuerpo, hasta 6/9/12/14 según la calidad (`lcMax`), y los cuerpos se reusan. Cualquiera sale **diminuta, pequeña, mediana o gigante** (en el libro: «de diminuta a gigante»). No atraviesan edificios (`nbBlocked`), adornos grandes ni lagos (`lcFree2`); los lugares que caen dentro de un edificio quedan vacíos. Dibujos por cuadro: casi igual que antes (+~20 en la Luna Neón). Código: `LC`, `lcTick`, `lcWake`, `lcMake`, `lcThumb`. Prueba: test_v298_criaturas_lunas (13).
- **Banderas** en planetas para volver; los de la sala las ven.
- **Mapa del espacio** (en el mapa, «🌌 Espacio»): los planetas que exploraste, la isla, la estación y el cinturón; tocar uno = viajar.

### Eventos (con el reloj, iguales para todos)
| Evento | Qué pasa | Límite |
|---|---|---|
| Volcán | Lanza **piedras de volcán** (se venden en 25) | 15 al día |
| Aurora | Quédate quieto 5 s debajo: 30 monedas | 3 al día (no dentro de cuevas) |
| Géiseres | Te lanzan por el aire | — |
| Lluvia de meteoritos | Cada hora; deja **fragmentos de meteorito** (35) | 15 al día |
| Planeta dorado | Uno al día (cambia a tu medianoche): aterriza y ganas 200 | 1 al día |
Desde el espacio se ven brillos alrededor de los planetas con evento.

### Cuevas en los planetas
- **Huecos** en el suelo (chico en embudo, mediano con rampa en espiral, enorme con escalones; siempre se bajan caminando) y **entradas en las laderas**. Botón «Salir de la cueva» te deja en la orilla.
- **Cofre**: 20–60 monedas siempre; 1 de cada 4 trae una estrella fugaz; 1 de cada 8 una **geoda** (100); 1 de cada 20 el **Gorro de hongo brillante**. **5 cofres al día en total.**

### Estación espacial (~1 km) y el Michi galáctico
- Se entra volando a su **hangar** (luces azules) o con «🛰️ Entrar al hangar». **Desde v295:** junto a una «H» libre sale «🚀 Llamar a mi cohete» (el botón de al lado de «Tirarse»): tu cohete llega desde donde esté; si un amigo tiene su cohete en esa H, no sale. Ya no hay botón para volver a la isla (se vuelve con el mapa o en tu cohete). Adentro no llueve ni nieva (ni se moja el peluche). Adentro: 4 plataformas, el cuarto con ventanas a la isla, móvil de planetitas y el **Michi galáctico** (gatito verde marciano que dice «miau»; antes era «Cometín»).
- **Tienda del Michi:** Mascotas (Estrellita 40 ⭐, Perrito galáctico 50 ⭐) · Cosas (jetpack 60 ⭐) · Trajes (15 ⭐ cada uno) · Cohetes (20 ⭐ cada uno) · **Naves** (v296: platillo volador y nave garra, 600 monedas o 40 ⭐; nave rápida 500 o 30 ⭐; nave minera 700 o 45 ⭐; nave imán 650 o 40 ⭐; nave autobús 550 o 35 ⭐; nave pintora 450 o 30 ⭐; nave camaleón 500 o 35 ⭐; o 4 anuncios cada una; ahí mismo escoges con qué viajas) · **Vender** (polvo de estrella, cristal lunar, piedras de volcán, meteoritos, geodas).
- El **Perrito galáctico** corre por la estación y se puede acariciar. Quieto olfatea el piso y al acariciarlo mueve la colita (v317: con sus huesitos `cola` y `cabeza`; antes buscaba las piezas del modelo viejo).
- **Ojitos saltones donde se dibuja solo una parte (v317, lo vio Roger):** los ojitos de `googlyEyes` se dibujan todos juntos (`GOOGLY.I`), aparte de cada cuerpo. Dentro de la estación (`stnSoloRender`) y del estadio (`stadSoloRender`) se dibuja solo lo marcado, así que esas copias llevan `stnKeep` y `solo`; sin eso, el Perrito y las mascotas salían sin ojos. Si se hace otro lugar que se dibuje aparte, marcarlas también. Prueba: test_v317_ojitos.

### Lluvia de estrellas
- Cada **30 minutos** (en :00 y :30), dura **10 minutos** (chip con cuánto falta).
- En el espacio cruzan hasta 6 estrellas cerca de tu cohete: tócalas. En la isla **caen 3** (a los 2, 5 y 8 minutos) en un lugar igual para todos, con aviso «👀 Ver» y ⭐ en el mapa. **Desde v295** ese aviso solo sale si estás en la isla (en el espacio, los planetas o la estación no); el chip con cuánto falta sí se ve.
- **15 al día.** Después, las que caen en la isla son **estrellas-juguete**: las cargas con las manos arriba, las lanzas o las sueltas; desaparecen al acabar la lluvia.
- Las estrellas son cosas del inventario (no se venden) y se canjean con el Michi. Logro «Cazaestrellas».

### Naves espaciales (v296, idea de Roger; etapas 2, 3 y 4 de 5)
- **Platillo volador** (redondo, domo de vidrio, 12 foquitos de colores que corren, 3 patas) y **nave garra** (roja y amarilla como las maquinitas de peluches, cabina de vidrio, 2 motores, patines y su garra abajo). Se compran con el Michi galáctico (pestaña «Naves»: 600 monedas, 40 estrellas o 4 anuncios) y ahí mismo escoges con qué viajas: cohete o nave (`wardrobe.veh`; se guarda como `veh_<nombre>`).
- La nave que escoges sale **en lugar del cohete en todos lados**: en la plataforma de la isla, volando por el espacio, al aterrizar en planetas, al llamarla («Llamar a mi nave») y en el hangar. Tus amigos ven la tuya (en la presencia va como `rs:'v:<nombre>'`). Por dentro es el mismo «cohete» (`vehApply` cambia sus piezas por las de la nave: `makeShip`), así sirven igual el despegue, el vuelo, los pasajeros (hasta 4) y el aterrizaje.
- **Compuerta robótica abajo:** en la isla te acercas («Subir a la nave», desde cualquier lado), se abre subiéndose y un rayo de luz te sube; se cierra al arrancar. Estacionada en un planeta queda abierta con su rayito. Volando, la nave se pone plana (`shipTick`).
- **Bajarse en marcha («🚪 Abrir puerta»):** el piloto, volando dentro de la atmósfera de un planeta, baja flotando suavecito (desde 40 m como máximo) y su nave se queda estacionada junto a él. De pasajero se puede siempre: sobre un planeta bajas flotando, sobre la isla regresas a la isla y en pleno espacio tu propio vehículo viene por ti (`vehDoorExit`).
- **En la isla (etapa 2b):** con la nave, «¡Despegar!» en la plataforma te deja **volar libre por toda la isla** (palanca para moverte; «Subir» y «Descender» en los botones de saltar y tirarse; hasta 34 m/s). Si subes a **600 m sales al espacio**. Cerca del piso (menos de 25 m) sale «Aterrizar»: bajas donde estás y **la nave regresa sola a su plataforma** (`ISF`, `isfUpdate`, `isfReturnTick`). La nave por la isla va sin pasajeros (si tenías, se bajan). Tus amigos ven tu nave volando (`rk:[5,x,y,z,giro]`).
- **El rayo del platillo («🛸 Rayo»):** abre la compuerta y un rayo de luz llega hasta el piso; lo que hay debajo (cosas tiradas y frutas caídas, a 4 m) sube flotando a la nave y va a tu inventario (lo de tus amigos se pide como siempre).
- **La garra («🦾 Garra»):** el cable baja hasta el piso, los 3 dedos agarran lo más cercano (cosas tuyas tiradas o frutas), la llevas colgando y con «🦾 Soltar» cae donde estés. Si aterrizas con algo agarrado, va a tu inventario.
- **Atrapar (etapa 3), volando por la isla:** el **rayo del platillo** sube a un jugador, animalito (los de la isla) o mascota de un amigo que esté debajo (a 4.5 m) y queda **adentro** de la nave; la **garra** lo agarra y va **colgando**. Se sueltan con «🛸/🦾 Soltar a …»: caen con brillitos (el animalito vuelve a su paseo). Al aterrizar o salir al espacio se suelta solo.
  - **Jugadores:** cualquiera de la sala; el atrapado ve «🚪 Salir por la puerta» y sale cuando quiera por la compuerta de abajo (cae; esa nave no lo puede volver a atrapar en 6 s). No se puede atrapar a quien está en un minijuego, coche, avión, globo, en el espacio o en el terreno de una casita. Si a los 3 s el otro no avisa que está adentro, para ti se escapó.
  - **Todos lo ven:** el que maneja manda en su presencia qué atrapó (`ab`: ['pl', jugador, modo] · ['cr', tipo, casa x, casa z, modo] · ['pe', dueño, modo]; modo 1 adentro, 2 colgando) y el atrapado avisa que sí está adentro (`abv`). Los animalitos se reconocen por su tipo y su casa (iguales en todos los teléfonos con la misma calidad). Código: `AB`, `abFind`, `abStart`, `abRelease`, `abVisTick`, `abLate`, `abVictimTick`, `abFree`.
- **Etapa 4, ronda 1 (3 naves nuevas, cada una con su habilidad):**
  - **Nave rápida** (azul y blanca, alas en flecha, 2 motores atrás; 500 monedas o 30 ⭐): siempre vuela **1.6 veces más rápido** (en la isla hasta ~54 m/s; en el espacio también su velocidad más alta). **«⚡ Turbo»** (en la isla y en el espacio abierto, no en la atmósfera de un planeta): 3 s todavía más rápido (2.6 veces) y se recarga en 8 s; en la isla, si no mueves la palanca, sale disparada hacia adelante. Deja una **estela de chispitas** azules y rosas que todos ven (un solo dibujo por escena, ~0.7 s).
  - **Nave minera** (caja amarilla con franjas, ventana, 2 faros en el techo, 4 patas y un **taladro** abajo; 700 monedas o 45 ⭐): en un **asteroide**, volando a menos de **70 m de una veta**, el botón «⛏ Láser (golpes/necesarios)» la pica desde el aire con un rayo amarillo (el taladro gira). Cuenta igual que con el pico: mismos golpes, mismo premio (polvo de estrella o cristal lunar) y la veta vuelve hasta el otro día. Ese botón ocupa el lugar de «Aterrizar» mientras estás cerca de una veta.
  - **Nave imán** (imán de herradura rojo con puntas plateadas que son sus patas, cabina redonda colgando en medio, ondas de luz que bajan; 650 monedas o 40 ⭐): en el **espacio**, durante la lluvia de estrellas, jala las estrellas fugaces desde **450 m** y las atrapa a 60 m (antes había que pasar a 26 m). En la **isla**, con «🧲 Imán» prendido y a menos de 45 m de altura, jala hacia la nave las cosas tiradas y frutas en **14 m** alrededor y atrapa las estrellas que caen en la isla. Respeta los límites del día (las 15 estrellas, inventario lleno). No atrapa jugadores ni animalitos.
- **Etapa 4, ronda 2:**
  - **Nave autobús** (autobús volador color menta con franja blanca, 4 ventanas redondas por lado, letrero de luces arriba y 2 motores atrás; 550 monedas o 35 ⭐): caben **5** (el piloto y 4 amigos; los demás vehículos llevan 4). En la **isla**, cuando el piloto despega con el autobús, sus pasajeros **vuelan con él** (cámara siguiéndolo; «🚌 Piloto: …» y «🚪 Abrir puerta» para salir y caer donde estés). Si el autobús sube al espacio, los pasajeros se van con él; si aterriza, se bajan junto a él. En la presencia, el pasajero manda `rk:[3, hora]`.
  - **Nave pintora** (paleta de pintor con 5 manchas de pintura, domo de vidrio y un pincel atrás; 450 monedas o 30 ⭐): con «🎨 Pintar» (en la isla y en el espacio) el pincel deja un **rastro de colores del arcoíris** en el aire que dura 18 s y que **todos ven** (la punta del pincel cambia de color). Un solo dibujo por escena (hasta 900 puntitos).
  - **Nave camaleón** (camaleón verde con cresta, ojos grandes de vidrio, cola enroscada y alitas; 500 monedas o 35 ⭐): **cambia de color sola** (de verde a amarillo y turquesa). Con «🦎 Camuflaje» se vuelve **casi invisible**: tú la ves un poquito (20 %), tus amigos casi nada (4 %) y en el espacio no sale su marca. En la presencia: `vx:[pinta, camuflaje]`.
- **Naves de tus amigos (v315):** ya no salen un poquito chuecas (los números llegan redondeados y ahora se enderezan al recibirlos).
- **Arreglos de la ronda 2:** las naves de tus amigos ahora sí se ven como naves (antes la presencia solo dejaba pasar los cohetes de colores y veías un cohete) y el cohete o nave de cada amigo ya no se vuelve a armar un cuadro sí y otro no (eso pasaba desde antes; ahora se arma una vez).
  - Pruebas: test_v296_naves (10).

### Luna Neón (v296, idea de Roger)
- Segunda luna de la isla, **junto a la Luna de queso** (v302, Roger la marcó en el mapa; antes estaba del otro lado): a 62 km (a ~61 km de la de queso), mide 6 km de ancho (`NEON`, llave `'neon'`, tipo `neon`, solo ella; `PT_LIST` lo salta: ningún planeta al azar sale de neón).
- **Suelo negro y brilloso** con **líneas de luz de colores** por toda la superficie (rojo, verde, azul, rosa, cian y amarillo): tramos como de circuito, con un circulito en cada punta y **pulsos de luz que corren** por ellas. Alrededor de cada línea el suelo se pinta de su color, como si lo iluminara. No son luces de verdad: se calculan en el mismo suelo (`NEON_GLSL`, `neonGroundPatch`: 2 familias finas + avenidas gruesas, estas no en Mínima; de lejos las finas se apagan y queda un brillo suave). Sin lagos. Debajo de los edificios el suelo queda tantito más bajo que su piso (v315, `nbTapa`: antes se asomaba hasta 33 cm adentro de algunos).
- **Adornos:** torres de vidrio negro con orillas de luz, pirámides con punta y base encendidas, cráteres chiquitos con orilla de neón, antenas con lucecita, cristales de luz, pistas de aterrizaje (aro y flechitas) y rocas negras. Lo que brilla usa un solo material para todos los colores (`neonGlowMat`: el color es también su luz) y se junta en una sola pieza por cuadro.
- **Nave nodriza:** un platillo enorme (90 m) que le da la vuelta a la luna cada 8 minutos, a 380 m o más del suelo, con foquitos de colores que corren por la orilla, aros que brillan abajo y un rayo de luz hacia el suelo. Va con el reloj: todos la ven en el mismo lugar (`NSHIP`, `neonShipBuild`, `neonShipTick`).
- **Cielo:** sin aire, de estrellas; desde ahí se ven la isla, la Luna de queso y los asteroides. Chispitas de neón flotando.
- **300 edificios (v296, idea de Roger):** 8 mini ciudades (Pixel, Circuito, Láser, Prisma, Voltio, Cometa, Órbita y Quásar; ~195 edificios en cuadrícula de calles de 32 m con plaza en medio) y ~105 sueltos. Iguales para todos (salen de su número: `nbGen`). 4 estilos: torre (7–12 pisos), bloque (3–5), escalonado (6–9, con terrazas) y domo (4–6, domo de vidrio en el techo); pisos de 4 m.
  - **Entrar y subir:** puerta de vidrio que se abre sola al acercarte; rampa en la entrada. Escaleras en zigzag (una por piso, en dos carriles) hasta el techo. Los de 6 pisos o más tienen **elevador de luz**: te acercas y viene a tu piso; te subes y te lleva al techo (o a la planta baja si estás arriba). Si no está en tu piso, una reja invisible no te deja caer por el hueco.
  - **Cada piso con su tema:** pantallas, cristales en pedestales, piso de luces, bodega con cajas o sala con sillones. Ventanas de piso a techo y luces de neón en cada piso. Techo con barandal de vidrio, aro de luz y antena (torres) o domo.
  - **Caminar:** dentro de la planta, el piso es lo más alto que tienes debajo (losas, escalones, elevador) (`nbGroundAt`, `nbG`); las paredes empujan (`nbSegs`, `nbPush`); si te caes de un piso o de un techo, caes (no apareces abajo de golpe). La cámara no se sale del cuarto (`nbCam`). Adentro no se puede llamar al cohete; el cohete no aterriza encima de un edificio (`dryNear`) y los adornos del suelo no se les enciman.
  - **De lejos** los 300 son 2 dibujos (cajas con ventanas de colores y orillas de luz: `nbFarBuild`); **de cerca** (110 m, los 5 más cercanos) se arma el edificio completo poco a poco (`nbBuildGen`, ~7 dibujos cada uno) y se quita a los 150 m. En una ciudad: ~115 dibujos por cuadro (Baja).
  - **Cofres:** 5 al día en total, en techos distintos cada día (iguales para todos), con un rayo dorado que se ve de lejos hasta que lo abres. Premio como los de las cuevas (20–60 monedas; a veces estrella fugaz o geoda). Guardado en `mundoPelucheNeonCofres`.
  - **Barra de arriba:** en qué piso vas («Piso 3 de 9», «Techo»), o la ciudad más cercana con flechita y distancia; y los cofres de hoy (📦 1/5).
- **Minijuego «Pesca de peluches» (v296):** caja de vidrio con orillas de neón a 232 m de la Ciudad Láser (por fuera de la ciudad); su placa está afuera, del lado de la ciudad. Adentro no salen adornos ni aparece gente (`nbBlocked`). Ver sección 16 (#17). Código: `PP`, `PPI`, `ppFrame`, `ppGen`, `ppAct`/`ppLead` (el líder: `ag.pp` = por peluche versión, quién lo tiene y dónde quedó, y los puntos; cada jugador manda en `az` su última acción: agarrar 1, soltar 2, entregar 3), `ppClawTick`, `ppBotTick`; los peluches son copias de 16 figuras (`ppGeo`).
- **Minijuego «Atrapa aros» (v296):** en la plaza de la **Ciudad Láser** hay una placa dorada con su letrero de neón (como las de la isla: «🤖 Jugar contra la CPU» sin sala, «Unirse» con sala). Ver sección 16 (#16).
- **Placas de los minijuegos de la luna** (v299): iguales a las de la isla (dorada con costura y triangulito rojo, `padTex`), a la altura del punto más alto del piso bajo ellas y con una base dorada hasta el suelo (`moonPlate`). La caja de la Pesca tiene base hasta el punto más bajo del suelo (`F.low`), ya no flota de un lado.
- **Barra de arriba en el espacio** (v299): sin el tipo repetido («Luna Neón · neón»); si no cabe, el nombre del lugar se queda y lo demás va cambiando cada 3 s, un dato a la vez (`SPH`, en `renderSpaceHud`).
- **Mientras juegas cualquier minijuego** (como el inventario) el botón «🗺️ Mapa» se esconde y el mapa no se abre (v298: en la Luna Neón te dejaba atrapado con la luna aplastada; `arNoInv`, `arGuard` lo cierra, `glbSync` no dibuja si `ar-noinv`).
- **Aro de luz del techo** (v298): mide 45 % de antes (`rg`); antes tapaba la escalera o el elevador en 201 de 300 techos, ahora en ninguno (test_v296_luna_neon 4b).
- **Aviso de criatura nueva con dos botones (v317, idea de Roger, que no había visto el libro):** «¿El doble?» y «Ver ficha», uno al lado del otro y separados (`adToast(mensaje, monedas, {P, sp})`). «Ver ficha» abre el libro en ese planeta, con la criatura marcada en amarillo; al cerrar («Cerrar») regresas al juego y el aviso sigue ahí otros 30 s. Sin anuncios queda solo «Ver ficha». Con el libro abierto los avisos se esconden (`con-libro`). Prueba: `test_v317_aviso`.
- **Botones del mapa (v298, idea de Roger):** en la isla «🌌 Espacio»; en el espacio «🏝️ Isla»; en un planeta o luna, los dos; y siempre «🌙 Lunas ▾», un menú con «Luna Neón» y «Luna de queso» (la luna donde estás sale marcada con 📍). Ya no hay botón «🌙 Luna Neón» ni «🌌 Planetas». **En cualquier planeta o luna donde estés caminando** el mapa abre ese lugar en 3D (`mapOnBody`); volando por el espacio, el mapa del espacio. En otros planetas, si no estás ahí y ya fuiste, sale un punto dorado donde aterrizaste para viajar (`glbVisit`, `glbPts`). Asteroides: no. Código: `mapBtnsSync`, `mapMoonGo`, `#mapIsle`, `#mapMoonList`.
- **Mapa de la Luna Neón (v296, idea de Roger):** otra pestaña del mapa. Si estás en la Luna Neón el mapa abre ahí; desde otro lugar, «🌙 Lunas ▾» → «Luna Neón» (v298). **Es la luna en 3D** (la misma que desde el espacio): con un dedo la giras para donde quieras, como un globo terráqueo (si la sueltas girando, sigue un poquito y se frena); pellizca, la rueda o + y − acercan y alejan; el botón de centrar te regresa a donde estás. **Alejada al máximo** se ve solita, sin puntos; un poco más cerca salen tú, 7 ciudades y los 2 minijuegos (dorados; la octava ciudad, la Láser, es la de Atrapa aros); tocar uno te lleva ahí (aunque no hayas ido antes). Por dentro: mientras está abierta, el juego dibuja solo la luna en su lienzo (`#game` sube detrás del mapa, que queda transparente; `GLB`, `glbRender`, `glbDraw`, `glbPtr`). Abajo, botones de cada lugar que lo centran; + y − acercan. Ahora con 9 lugares: Atrapa aros (Ciudad Láser), Pesca de peluches y las otras 7 ciudades. (`LM`, `lmBar`, `lmTravel`, `lmSet`; el espacio sigue con `VIEW.space`, la luna además con `VIEW.moonMap`.)
- **Desde el espacio:** esfera negra con rayitas de colores que brillan (`neonFarTex`); también por las ventanas de la estación y en el dibujito del mapa del espacio. En inglés «Neon Moon».
- Dibujos por cuadro en la superficie (Baja): ~86–160 según dónde mires (la isla ~314). Prueba: test_v296_luna_neon (8).

### Cinturón de asteroides (alrededor de la isla)
- **7 asteroides** grandes donde aterrizas; cada uno con vetas brillantes (en 1–2 campos). Se pican con el pico de la mina: **polvo de estrella** (8) y **cristal lunar** (30). Las vetas cambian cada día.

Código: `SP`, `SPACE_CELL`, `PTYPES`, `PT_NEW`, `NEON`, `NSHIP`, `NB`, `STY`, `SHAPES_NEW`, `LV_T`, `REL_BIAS`, `QT`, `ATM`, `knownBites`, `flags`, `SPM`, `EV`, `evGoldP`, `PCV`, `PCV_HATS`, `STN`, `HG`, `SHW` (lluvia), `SHT` (estrellas-juguete), `BELT`, `ASTS`, `VN`, `astSave`.

---

- **Objetos especiales en planetas y lunas (v301, idea de Roger, ronda 1):** botas saltarinas (súper salto; en asteroides 60 %), botas veloces (turbo), paraguas (caes despacito), globo (subes y bajas flotando; se va al tocar el piso), burbujas, confeti, varita de chispitas, cajita musical y trompetita. Su botón va en el grande (lo que traes en la mano manda; «Volver a la isla» sigue en la ✕). Los efectos van en un marco que se pone donde estás con «arriba» hacia afuera del planeta (`ESPF`, `espFrameSync`, `espL`, `espFwd`); los de tus amigos solo si están en tu mismo planeta. **Ronda 2 (también v301):** pelota (rebota y rueda sobre el suelo de verdad del planeta, con su gravedad; sin mascota regresa rodando), bumerán (va y vuelve a tu mano), brocha (huellitas pegadas al suelo; `espGround` convierte el suelo del planeta y los pisos de la Luna Neón al marco), jetpack (mantén «Saltar» en el aire; hasta 13 m; se recarga en el piso; `spJetpack`) y gecko en la Luna Neón (empujas la pared de un edificio desde afuera y te pegas; arriba/abajo y de lado; arriba del todo te subes al techo o a la cornisa del edificio escalonado; Saltar te despega; `SPG`, `spgTry`, `spgMove`). En otros planetas el gecko avisa que no hay paredes. Prueba: test_v301_especiales_planetas (6).

## 19. La casita

- **3 vecindarios × 4 terrenos.** En la placa de un terreno libre cargas tu casita; si alguien ya cargó la suya ahí, buscas otro. Todos ven las casas de la sala.
- **Casita inicial gratis** (6 × 5 cuadros, puerta, ventanas y techo de dos aguas).
- **Editor** (vista desde arriba): pisos, muros, puertas, ventanas, techos, remates, escaleras y pisos de arriba. Herramientas: deshacer/rehacer (30 pasos), arrastrar para poner varias, **rellenar** un cuarto cerrado con piso, **pintar** (300 materiales: 100 de muros, 100 de pisos y 100 de techos), mover, esconder el techo, caminar adentro y fantasmas de ayuda (dónde cabe cada pieza).
- **801 piezas** en 3 pestañas: **Construir** (150; 15 a 75 monedas), **Casa** (318, 22 de ellas solo con boletos en Mundo Peluche, v318; muebles, cocina y baño, diversión, decoración, cositas para las mesas, adornos para la ventana, cofres) y **Jardín** (333; cercas, suelos, plantas y árboles, luces, patio). Precios de 0 a 100 por pieza.
- **Casas listas** para comprar (se arman con piezas normales; **sin anuncios**). **3 diseños** guardados por jugador.
- **Usar tu casa:** sentarte, acostarte, bañarte, leer; prender tele, lámpara y cocina; abrir refri, ventanas y puertas.
- **Timbre** (al dueño le suena), **candado** (solo tú abres las puertas), **me gusta** (+5 monedas al dueño, 1 por persona al día), **la casa más querida** de cada vecindario en el letrero del cruce, **ocultar casas** (solo tú dejas de verlas), lista de casas en el mapa.
- Tu **mascota pasea** por tu casa cuando estás adentro. Tu vehículo se puede **estacionar** en tu casita. **Cofres** para guardar cosas (sección 9). **Conchas** de adorno.
- Tutorial de **Almohadita** (te regala piezas; +200 al terminar).
- Código: `HS`, `DK_`, `HPRICE`, `HINV0`, `HINV4`, `FURN`, `TUT_CASA`, `housePresence`, `HLIKED`.

---

## 20. Modo libre, Mis creaciones y Crear mapa

### Modo libre (Jugar → Modo libre)
- Una **planicie solo para ti** (radio ~70 m) donde pones lo que quieras enfrente de tu peluche (fantasmita en el puntero; verde cabe, rojo no). Lo que hagas **se guarda**.
- **Límites:** solo o en tus mapas, **1,000 piezas y 100 con física**; en una sala con amigos, **500 y 50**.
- Barra con dibujitos: Objetos, Quitar (bote), Pintar (brocha), Lugar (sol y nube), Borrar todo (escoba). Botones al construir: Poner · Girar · Listo. Mapa «de tu planicie».

| Pestaña | Qué hay |
|---|---|
| 🧱 Bloques | **15 formas** (cubo, medio bloque, losa, rampa, columna, arco, escalón, pared delgada, esquina de rampa, techo triangular, cilindro, cúpula, cuarto de bloque, vidrio, bloque que brilla) × **6 materiales** (fieltro, madera, piedra, ladrillo, galleta, dulce) y colores |
| ⚽ Física | Pelotas (playa, goma, tela, boliche, balón de fútbol, básquet, canica gigante), caja, barril, resorte, rueda, dado, espuma, hielo, globo, cojín, tabla, gelatina, cañones (tú disparas y automático), ventilador, imán, botón, tubo de pelotas, piñata (con palos y dulces que te comes), globo de agua, canasta de básquet, portería, campana, banda transportadora, teletransportadores (en pareja), catapulta, molino, piano de piso (8 notas), caja sorpresa (pollito), máquina de burbujas, máquina de sustancias, saco de boxeo, dominó, fila de 8 dominós, bolo, bolos (10), torre de bloques, bloques |
| 🎡 Parque | Que se mueven: columpio (péndulo de verdad; empujar e impulsarse), sube y baja, carrusel, puerta, elevador · **Juguetes (10):** trompo, pelota saltarina, resorte que baja escalones, carrito de cuerda, avioncito de papel, papalote, bumerán, globo con helio, cohete de agua, lanzadora de discos · 🛹 Vehículos: carrito y patineta |
| 🌳 Naturaleza | 💧 Agua: alberca (con escalerita; se nada), charco, tobogán de agua · 🌸 Plantas: árbol, árbol de flores, palmera, arbusto, flores, pasto alto (se mecen con el viento) |
| 💡 Luces y botones | Farol, foco de color, tira de luces, botón, palanca, placa para pisar, temporizador (1/2/3/5/10 s) · **6 canales de color** conectan botones con puertas, elevadores, luces, cañones y tubos |
| 🪣 Sustancias | Cubeta: agua, slime, lodo, miel, pintura, espuma y arena · chorro chico/mediano/grande o **bola** |
| 📦 Mis creaciones | Tus minijuegos, criaturas y objetos |
| Nieve | Bola de nieve y muñeco de nieve (se derrite si no hay nieve) |

- **Pintar:** 12 colores; un bloque toma el color; las piezas del taller pasan a su siguiente tela.
- **Lugar:** piso (pasto, arena, nieve, dulce, espacio), hora (como la isla, día, atardecer, noche) y clima (como la isla, soleado, nublado, lluvia, tormenta, nieve, niebla). Espacio = siempre noche y despejado. La lluvia de verdad junta agua.
- **Sustancias de verdad:** corren, se mezclan (agua + pintura, agua + lodo, slime + pintura, pintura + pintura), hacen capas por peso, **se nada** en ellas (agua y pintura normal; slime, miel y lodo despacio; espuma no), hasta 10 m de alto en toda la planicie, olas y corrientes, cascadas por las orillas, **capa que escurre por las paredes**, la pintura se seca y se agrieta, el lodo se seca y agrieta, la arena se moja y se vuelve lodo, la espuma hace burbujas. Las cosas con física flotan o se hunden según su peso. Tu peluche y las cosas **se manchan** donde las toca la sustancia. **Los lagos de los planetas usan este mismo motor** (v315, sección 18): ver el cuidado 14 de la sección 25 antes de cambiarlo.
- **Máquina de sustancias:** 4 salidas (goteo, manguera de 20 m, regadera y fuente), cada una con su sustancia, color y cuánto echa (poquito, normal, mucho, diluvio), todas a la vez; «llenar hasta» se apaga sola a la altura escogida.
- **Agarrar y lanzar** cosas con física (arriba de la cabeza; mantener = más fuerte). El arco engancha cosas con física y «Jalar».
- **Construir con amigos:** sala de **hasta 6**; cada sala **empieza vacía**; el mundo lo lleva quien la crea; **cada quien quita solo lo suyo**; al salir te puedes llevar una **copia** («Mundo de X» en Mis creaciones → Mundo completo). Sin salas públicas si un adulto puso «Solo salas privadas».
- Los objetos especiales funcionan aquí (no al probar un minijuego).

### Mis creaciones (Jugar → Crear mapa)
| Creación | Límite | Cómo |
|---|---|---|
| 🎯 Minijuegos (mapas tipo «obby») | 10 mapas | Inicio, Meta, lava, estrellas, plataformas, bloques y física; editor desde arriba; probar y récord |
| 🏝️ Mundo completo | (es un mapa) | Puedes meter hasta **5 minijuegos tuyos** adentro (300 piezas cada uno; se juegan con su placa ▶ JUGAR y su récord), criaturas que caminan solas y objetos para recoger |
| 🐾 Criaturas | 12 (y 12 puestas por mundo) | 10 pestañas: cuerpo (4), ojos (5), orejas (5), cabeza (6), patas (0/2/4/6), cola (5), alas (4), colores, tamaño (chiquita a gigante) y cómo se porta (pasea, te sigue, huye, brinca, vuela, quieta) + velocidad |
| 🎒 Objetos | 10 | Pieza (10), mango (5), adorno (7), colores, tamaño (3) y qué hace: solo cargar, lanzar (rebota y regresa), empujar o luz. Salen en tu inventario y se llevan en la mano |

Código: `FREE`, `FREE_SOLO`, `FREE_NET`, `FREE_SHAPES`, `FREE_MATS`, `FREE_PHYS`, `FNET`, `fnPresence`, `SU`, `SU_T`, `FU`, `WV`, `ST` (manchas), `MED` (editor de mapas), `MGI_MAX`, `CR_OPTS`, `CR_MAX`, `OB_OPTS`, `OB_MAX`, `MAPS_MAX`.

---

## 20b. 🎉 Modo fiesta (v307, idea de Roger)

Tablero por turnos para 2 a 8 peluches (personas y bots), estilo «fiesta de tablero» pero de peluche. Botón en la pantalla de Jugar, después de Multijugador (`pfBtn` → pantalla `pfStart`; v307 estaba en el menú principal, v308 se movió a pedido de Roger). Icono: gorrito de fiesta (`#icoFiesta`).

### Cómo se juega
- **Antes de empezar:** turnos 10, 15 o 20 (se ve el premio), cuántos bots (1 a 7) y «Jugar con bots», o «Crear sala de fiesta» / «Unirse» con código (piden «Jugar en línea»).
- **Monedas azules** (solo de la partida, empiezas con 10) y **🔘 Botones dorados** (20 azules cada uno). Gana quien tenga más Botones dorados; si hay empate, más monedas azules.
- **Tu turno:** sale un dado de fieltro girando arriba de tu avatar; **saltas y lo golpeas** (si no saltas en 10 s, se tira solo). **Caminas** por el camino casilla por casilla (v309), con un número arriba de la cabeza que dice cuántas te faltan.
- **Casillas:** 🔵 +3 · 🔴 −3 (en los últimos 3 turnos, el doble) · ❓ sorpresa (8 monedas, cambiar de lugar con alguien, un objeto gratis, el Botón dorado se mueve, todos te dan 2, avanzas 3) · 🎁 tienda · ⭐ evento y 🎲 duelo (v310, ver Ronda 3). El Botón dorado flota sobre una casilla azul: **al pasar** te pregunta si lo compras y luego se va a otra casilla.
- **Camino:** vuelta de 32 casillas y un atajo de 5 por en medio (bifurcación en la casilla 6: «Seguir la vuelta» o «Tomar el atajo»).
- **Tienda (máx. 3 objetos):** 🎲 Dado doble (8, dos dados) · ⭐ Dado de oro (15, escoges el número) · 🧲 Imán (10, le quitas 5 al que va primero) · 🌀 Remolino (20, te lleva al Botón dorado) · v310: 🔁 Cambiazo (8, cambias de lugar con quien escojas) · 🛡️ Escudo (4, te protege del Imán una vez; se usa solo) · ✨ Doble (6, tu siguiente casilla azul da el doble). Se usan al empezar tu turno, antes de saltar.
- **A la mitad:** lluvia de monedas (todos +5). **Últimos 3 turnos:** casillas al doble.
- **Minijuego al final de cada ronda** (ruleta 🎡, explicación de 5 s, en la arena junto al tablero). Si hay gente en casillas azules y rojas (y son 3 o más) es **azules contra rojos** (el equipo es el color de tu última casilla; los del equipo ganador +8, empate +4); si no, todos contra todos (+10, +6, +3; empates, el mismo premio).
- **v309 (Roger):** 8 minijuegos. 5 vienen de la isla en versión corta (con sus mismas frutas, cojines, rodillo, operaciones y colores de baldosas; los de la isla no se tocaron) y 3 son propios de la fiesta, mejorados. Reemplazaron a «Lluvia de botones» (→ Canasta de frutas) y «¡Al color!» (→ ¡Al número!).

| Minijuego | Cómo | Controles | Puntaje |
|---|---|---|---|
| 🍎 Canasta de frutas (30 s, de la isla) | Caen frutas (primero su sombra); las atrapas con la canasta en las manos. Manzana dorada 3, sandía 2, las demás 1 | joystick | frutas |
| 🔢 ¡Al número! (5 rondas, de la isla) | Operación en el letrero (rondas 1–2 sumas y restas; luego también ×); 16 casillas con números, la respuesta en 5; las demás se caen al pasto | joystick | rondas que aguantas |
| 🌀 Salta la barredora (30 s) | Barra de dulce rayado que gira desde un carrete de hilo gigante (dos desde los 15 s), piso de aros; saltarla | joystick y Saltar | segundos |
| 🎈 Infla tu globo (12 s) | Tocar Saltar muy rápido; tu peluche sostiene el globo arriba con las manos (se aprieta en cada toque). Se infla hasta 1.6 s antes; al final el más grande se va volando y los demás truenan | Saltar | infladas |
| 🧸 Memoria de peluches (45 s) | 16 plataformas boca abajo (8 parejas: 🍓🍎🍌🧸🔔🎵⭐🎈). Te paras en una y saltas: al caer se voltea con un aro de tu color. Luego otra: si es igual, la pareja es tuya (se hunden); si no, se voltean a 1 s. La primera se voltea sola a los 4 s. **Se vale robar:** si tu primera es igual a la que tiene volteada otro, saltas sobre la suya y te quedas la pareja. Si se acaban, sale un tablero nuevo | joystick y Saltar | parejas |
| 🪑 Cojines musicales (34 s, de la isla) | Alfombra de arcoíris y la misma melodía; cuando para, salen cojines (uno menos que los que siguen) y te subes a uno (te sientas); el que se queda sin cojín sale | joystick | rondas que aguantas |
| 🎨 Pinta el piso (30 s, de la isla) | Rodillo en las manos; pintas la arena (24×24 cuadritos) de tu color; 5 cubetas que pintan un círculo de ~3 m | joystick | % pintado |
| 🟫 Plataformas flotantes (30 s, de la isla) | Dos pisos de baldosas (arriba a 4.6 m); la que pisas se pone roja y se cae a los 1.6 s; de arriba caes al de abajo; del de abajo al pasto = fuera | joystick y Saltar | segundos (+0.5 si sigues arriba) |

- **Final:** 🏆 Rey de los minijuegos y 🪙 Más monedas juntadas (+1 Botón dorado cada uno; empates, todos), podio con los 3 primeros y **premio en monedas de verdad por turno**: 1º 12 · 2º 8 · 3º 6 · los demás 4 (×turnos; 10 turnos = 120/80/60/40). **Contra puros bots:** la mitad y solo las primeras 3 partidas del día (`localStorage` `mundoPelucheFiestaBots`); con 2 o más personas, completo siempre.

### Cómo está hecho (código)
- Zona aparte en **x −6400, z −6400, a y 40** (`PF.X/Z/Y`; dentro del rango que aceptan las presencias). Se arma la primera vez (`pfBuild`): tablero de fieltro (un cojín de 3 m sentado en la pradera), casillas (`PF_TILES`, un `InstancedMesh` por tipo), caminito, adornos y la **arena** de minijuegos (`PF_ARENA`, 52 m al sur, también sentada en la pradera). v307–v308 flotaba sobre el mar con un cono de tierra abajo y una red rosa 12 m abajo; v309 los quitó. Al entrar se reinicia su medida de `AREA` (si no, se medía en el origen y no se dibujaba).
- **Ojo:** a los materiales de fieltro (`felt()`) no se les pone `texIAMapHook` (les quita su textura y se ven blancos); el fieltro ya se ve HD solo.
- **Estado:** `PF.S` (lo decide el anfitrión): `pl` (personas `k:0`, bots `k:1`, persona desconectada `k:2` = juega un bot por ella), `ord`, `cur`, `ph` (lob, int, anc, rol, gld, mov, frk, buy, til, shp, whl, mgi, mgp, mgr, fin, pod), `ps` (número de fase), `bt` (casilla del Botón dorado), `mg`, `msg`+`mk` (avisos). `pfGo(fase)`, `pfSay(aviso)`, `pfHostTick`, `pfHostInput`. Cada teléfono dibuja con `pfTick`, `pfOnPhase`, `pfCamera`.
- **Red:** el anfitrión manda la partida en su presencia (`fy.S`); los demás mandan lo que escogen (`fy.hit/use/ch/ms/pm`, con el número de fase). Si una persona deja de verse 6 s → `k:2`; cuando regresa → `k:0`. Si el anfitrión deja de verse 7 s, sigue la persona con el código más chiquito. Los muñequitos de bots (`r.pfBot`) no se reusan al reconectar a alguien y no se marcan «se fue» en `onPeers`.
- **Controles (v308, Roger: «sale el joystick y botones innecesarios»):** `pfCtl()` pone en el `body` las clases `pf-stick` y `pf-jump`; el CSS del Modo fiesta esconde siempre Gestos, «3ª persona», monedas, «ocultar botones» y la pausa de la isla (queda solo «II» en la barra del turno), y el joystick/Saltar si falta su clase. Saltar: solo en tu turno del dado (hasta golpearlo). Minijuegos: Lluvia y ¡Al color! joystick; Barredora joystick y Saltar; Globo solo Saltar; Memoria nada (si quedas fuera, nada). Se recalcula cada cuadro, al cambiar de fase y al golpear el dado. Al salir se quitan las clases.
- **Tablero (v308, «se ve muy simple»):** `pfDecor(g)`: camino de tela crema con costuras rosas (vuelta y atajo, `pfStrip`), aro de botón en cada casilla, ribete rosa y costura blanca en la orilla, borlitas de colores colgando y mantel de rayas en el costado (`pfStripeTex`), banderines altos (Y+10.6, arriba de la cámara del tablero que va a Y+7) entre 8 postes puestos entre dos casillas (así ningún poste queda entre la cámara y quien tira), globos en los postes, regalo con 7 globos gigantes, banderita de cuadros de la salida (`pfCheckTex`, detrás de la casilla 0), pastel de 3 pisos con velitas, puestos de la tienda del lado de adentro de sus casillas, 6 arbolitos dentro del tablero y confeti. Casi todo es `InstancedMesh` con color por pieza: ~+26 dibujos y ~+40 mil triángulos (Baja: 138 dibujos en la prueba).
- **Ajustes al jugarlo (v308):** la cámara del dado mira a Y+2.3 (el dado queda al centro) y los avisos van debajo del turno (`top:82px`); la Memoria va más abajo y sin título repetido (no tapa la pausa); en el Modo fiesta no sale el aviso de lluvia de estrellas (v308 los avisos de la isla iban a la derecha; v309 van a la izquierda porque ahí ya no hay lista); los bots que están lejos (al volver de la arena) se teletransportan en vez de volar sobre el mar.
- **Dibujitos:** 🔘 Botón dorado (`EMI_SVG.botondorado`) y 👑 anfitrión en la sala (`EMI_SVG.corona`). Los dos van en la tabla `EMI_EMO` (si se ponen aparte, `test_v245_sin_emojis` no los ve).
- **Tu peluche** es el jugador de siempre: en el tablero no lo mueves tú (`PF.lock`), solo saltas; el caminar de casilla en casilla lo mueve el juego (`player.busy='pf'`). En los minijuegos de caminar sí se mueve. `pfJump` cuenta las infladas.
- **Minijuegos:** `PF_MG`, `pfMgStart`, `pfMgTick`, `pfMgCollect`. Los bots se mueven igual en cada teléfono (semilla `S.mg.seed` y `rlHash`); vale lo que calcula el anfitrión. Las personas mandan su puntaje al terminar.
- **Minijuegos (v309):** `pfMgBuild` arma todo una vez (frutas `FR_GEO` de la isla en `InstancedMesh`, casillas y números de ¡Al número! en un solo dibujo `M.numQ`, carrete y barras, globos, plataformas de la Memoria, cojines, cubetas, baldosas y un piso `M.floor` que cambia de dibujo: aros, arcoíris o la pintura). **Memoria y Cojines** son de todos: el anfitrión guarda lo que pasa en `S.mg.x` (Memoria: `f` estado de cada plataforma −1 / 10+i volteada / 20+i pareja / 30+i no era, `q` parejas, `p` primera de cada quien, `bt`/`bj` a dónde va y cuándo salta cada bot; Cojines: `s` cojín de cada quien, `al` sigue, `or` ronda en que salió, `n` cojines). Las personas piden voltear (`fy.mf`) o sentarse (`fy.cj`) con un número que sube (`PF.inSeq`, para no contarlo dos veces) y el anfitrión decide (`pfMgReq` → `pfMmLand` / `pfCjClaim`); los puntajes de esos dos salen de `S.mg.x`. Lo que se sostiene (`pfPoseOne`): canasta (`pfBasket` + `frHoldPose`), rodillo ligero (`pfRoller` + `pntHoldPose`), globo (`pfBalloonPose`) y sentarse (`cjSitPose`), para ti (`pfPose`) y para los demás (`pfRemotePose`). Dibujos medidos en la arena (Baja): 107–178.
- **Arreglo (v309):** la arena volvía a Y−1 al terminar un minijuego que la escondía (quedaba medio metro arriba); ahora regresa a Y−1.5.
- **Caminar (v309, Roger: «en lugar de que salten así como volando, que caminen»):** `pfBoardPos` lleva al que avanza por una curva Catmull-Rom entre casillas (la misma forma que el camino de tela), con la animación de caminar (`PF.walkMv` → `moving` en `update`; también va en la presencia `m` para que los demás lo vean caminar) y mirando hacia donde va. Cada tramo dura `pfSegT` = distancia/9 m/s (entre 0.45 y 1.1 s; el atajo tiene tramos más largos); la fase `mov` dura `pfWalkDur` y es igual en todos los teléfonos. El brinco solo queda al golpear el dado; Remolino y cambiar de lugar siguen siendo saltos especiales. Al caer en una casilla se borra `S.mv` (antes en la fase `til` se repetía el camino). **Número que baja:** sprite `PF.cnt` (`pfCount`) arriba de la cabeza con lo que falta (`p.length − tramos hechos + S.left`), con un «tic» en cada casilla; en bifurcación y Botón dorado enseña lo que falta. El dado se esconde cuando empieza a caminar.
- **Cámara (v309, de juego de tablero):** siempre del mismo lado (desde +z, de frente y arriba): para el dado `A+(0, 3.5, 7.4)` mirando a Y+2.2 (y el que tira voltea a la cámara); al caminar y decidir `A+(0, 7.6, 10.6)` mirando a A−1 m en z; al caminar sigue el doble de rápido. Entre jugadores se desliza (sin dar vueltas). Ruleta, minijuegos y podio como antes. Los que no tiran se paran **atrás** de su casilla (`pfSpot`, medio círculo del lado −z). Las casillas tienen el dibujo derecho hacia la cámara (rotación fija). Adornos movidos para no tapar: árboles (−24,−17), (24,−17), (0,14), (−22,6), (−12,11), (21,9); regalos (−14,−2), (8,−6), (−8,15), (−29,−11); pastel (−4,−4); banderita de salida del lado de la orilla; puestos de la tienda del lado de afuera. Se revisó con rayos desde la cámara de cada casilla: nada tapa.
- **«🗺️ Ver tablero» (v309):** botón redondo arriba a la izquierda (`PF.ui.map`), solo en fases del tablero (`PF_BOARD`). Pone `PF.view`: la cámara va a (X, Y+46, Z+31) y ve todo. Otro toque regresa; se apaga solo cuando te toca el dado o al ir a un minijuego.
- **Marcador (v309, Roger: «a la derecha, vertical, como de quién va ganando»):** `pfSbTick` arma una fila por jugador en `.pf-sb` (arriba a la derecha) y la acomoda con `translateY` según `pfRank()` (se deslizan al cambiar de lugar). Lugar con color (oro, plata, bronce), foto con marco y stickers (`pfPhoto`: tu foto `PLATE.me.img`; personas y bots la que toma `plateTick` de su muñequito, que en la fiesta llega hasta 120 m; si no hay, el dibujito de su color), nombre, 🔘 y monedas. Turno con brillo amarillo; tu fila con borde rosa. La altura de las filas se ajusta (24–46 px) para que quepan hasta 8 sin tapar Saltar; con filas bajitas va en un renglón. Solo se ve en el tablero (no en ruleta, minijuegos ni final). Se quitó la lista de la izquierda; los avisos de la isla van arriba a la izquierda, debajo del botón del mapa. La barra de abajo y los avisos del centro se hacen angostos para no tapar el marcador. Tu foto también se toma en la fiesta contra bots (`plateTick` con `PF.on`).
- **Pradera (v309, idea de Roger para que vaya más ligero):** `pfMeadow`: un círculo de fieltro verde de 420 m en Y−3 (se pierde en la neblina) y 26 lomitas (un solo `InstancedMesh` de medias esferas) a ~68% de la distancia de dibujo (`pfHills` al entrar). Al entrar `pfSea(false)` apaga el mar (`seaSurface`), su fondo cercano (`deepFloor`) y el lejano (`farFloor`); al salir regresan. Suelo: `pfGround` da la pradera (Y−3) en ±400 m; quien se cae de la arena queda en el pasto (abajo de Y−2.5 = fuera). Tablero medido en la prueba: Baja 108 dibujos (antes 138) y ~311 mil triángulos (antes ~344 mil).
- **Arreglo (v309):** en los minijuegos los bots se buscaban con la llave equivocada (`PF.bots.get(uid)` en vez de `'pf:'+uid`) y se quedaban quietos; ya se mueven. Al quedar fuera caen al pasto.
- Prueba: `test_v307_fiesta.py` (33 desde v309 con los 8 minijuegos: cada uno revisa lo suyo (frutas, casillas y letrero, carrete, globo arriba de las manos, voltear una plataforma, sentarse en un cojín, pintar, baldosas que se caen) y en red Beto voltea una plataforma de la Memoria y se ve en las dos ventanas; antes 29: además pradera sin mar, marcador, Ver tablero, caminar con el número, cámara del mismo lado, sin marcador en minijuegos, caer al pasto = fuera y el mar regresa al salir; 24 desde v308: botón en la pantalla de Jugar, controles de cada momento, tablero, dado, casillas, Botón dorado, bifurcación, tienda, los 5 minijuegos, final y premio, salir; y en red: sala, sincronía, desconexión, regreso y cambio de anfitrión). Para probar rápido: `pfNow` se puede cambiar por un reloj de mentira y `PF.forceMg` fuerza un minijuego.
- **Ronda 1 del plan (v310): que se sienta vivo.**
  - **Reacciones** (`pfReact`, `pfReactPose`; solo cuerpo y brazos, la cara no cambia): azul → brinca con los brazos arriba; roja → se agacha triste; Botón dorado → festeja (brinca y aplaude) y los demás aplauden; Imán o sin monedas para el Botón → sacude «no»; resultados del minijuego → los que ganan monedas festejan y los demás se encogen de hombros; Lluvia de monedas → todos brincan; últimos 3 turnos → todos festejan. Los que esperan su turno se balancean un poquito. Nadie aplaude cuando a otro le va mal (Roger). Salen de los avisos del anfitrión (`pfEvent` cuando cambia `S.mk`) y de las fases (`pfPhaseFx`), así que cada teléfono las dibuja igual sin mandar nada más.
  - **Monedas que flotan** (`pfFloat`): «+3» verde / «−3» rojo / «+1» dorado (Botón) sobre la cabeza, con 3 monedas azules que suben o caen y su sonido (6 letreros y 24 monedas que se reusan). En el marcador, el número que cambia brinca (`.bump`).
  - **Música propia** (`pfMusic`, `PF_MEL` 8 compases en Do mayor, compuesta para el juego): suena por la barra «Música» de Opciones (`audio.mnote` → `musicBus`); en la fiesta se calla la de la isla (`audio.bgQuiet`) y regresa al salir. Últimos 3 turnos más rápida y con tambor; en ruleta y resultados a 55 %, en los minijuegos a 32 % (en Cojines se apaga); en el podio una fanfarria (`pfFanfare`).
  - **Confeti y fuegos** (`pfConfetti`, `pfFirework`, 280 papelitos y 260 chispas, un dibujo cada uno): al comprar Botón dorado, sobre el que más ganó en el minijuego y sobre el ganador; fuegos artificiales detrás del podio.
  - **Resultados y podio:** en los resultados todos se paran en fila de frente (cámara más cerca) y la tarjeta sale a los 1.6 s para ver quién festeja; en el podio la tarjeta sale a los 2.2 s. **Avisos de la isla (Roger: «para no interrumpir la partida»):** en la fiesta `flashNote` no enseña nada (salvo los de la fiesta, con `PF.noteOK`), y se esconden la guía de bienvenida, el aviso de estrella fugaz, el letrero de zona y los avisos de anuncios.

- **Ronda 2 del plan (v310): mejor inicio y amigos.**
  - **Orden al empezar** (fase `ord`, después de `int`): todos en fila junto a la salida, de frente, cada quien con su dado girando (`PF.dice`, 8 copias del dado del turno). Saltas para golpear el tuyo (`fy.oh`; si no, a los 8 s se tira solo); los bots golpean el suyo entre 0.8 y 3 s. El anfitrión guarda las tiradas en `S.od` (`r` tiradas de cada quien, `nd` quién tira en esta vuelta, `k` vuelta). Si hay empate, **solo los empatados** vuelven a tirar (nueva fase `ord`) hasta desempatar (Roger). Luego «Así quedó el orden: 1º…» y el primero festeja. `PF.forceOrd` (lista de primeras tiradas) es para las pruebas.
  - **Gestos en el tablero:** cuando no es tu turno (y no es la fase del orden) sale el botón «Gestos» de siempre (clase `pf-gest`) con tus gestos; los demás los ven por la presencia de siempre. En la fiesta, un gesto cada 2.5 s (`PF.gestT`). Los bots saludan, aplauden, celebran o bailan de vez en cuando. El marcador deja espacio para el botón.
  - **Resumen de la ronda** (fase `sum`, 3.4 s, antes de la ruleta, en todas las rondas — Roger): tarjeta con cada quien en su lugar, flechita ▲ verde si subió, ▼ roja si bajó o rayita si sigue igual, las monedas que ganó o perdió en la ronda y los Botones dorados nuevos. Al empezar cada ronda se guarda cómo iba cada quien (`S.rs`). Tocar la tarjeta la esconde; si es el anfitrión, sigue la ruleta (`PF.sumSkip`). La cámara enseña todo el tablero.

- **Ronda 4 del plan (v310): más minijuegos (Roger: hacer las rondas 4 y 5 sin esperar su «listo»).**
  - **2 contra 2 / en parejas** (`tm:2`): con 4, 6 u 8 jugadores, 4 de cada 10 minijuegos son en parejas (`pfTeams`; si no, azules contra rojos o todos contra todos como antes). Las parejas las arma el juego: el 1º con el último, el 2º con el penúltimo… (`pfPairs`, `S.mg.pr`). Colores: 🟡 🟣 🟠 🟢 (`PF_PR_COL`). Cuenta el promedio de los dos; con 2 parejas la que gana +8 cada quien (empate +4); con 3 o 4 parejas +10, +6, +3. La tarjeta dice «👥 2 contra 2» (o «En parejas») con quién va con quién; los resultados, «¡Ganó la pareja!».
  - **Aro del equipo:** en los minijuegos por equipos (azules/rojos o parejas) cada quien lleva a sus pies un aro del color de su equipo (`M.tring`), y en el marcador sale su color.
  - **Pinta el piso por equipos:** en equipos cada equipo pinta de su color y el puntaje es lo que pintó su equipo (`L.tid`, `L.pcol`).
  - **🥔 Papa caliente** (de la isla, versión corta; `PF_MG[11]`, hasta 45 s): un piso de pasto con florecitas y una raya blanca de orilla (no te puedes salir). La papa (la misma de la isla, más grande) flota sobre quien la tiene; tócale a alguien para pasarla (vuela de uno a otro); **no se la puedes regresar luego luego** (2.5 s). Parpadea y hace tic tac más rápido antes de explotar. Al explotar (fuegos y confeti, «¡Pum!»), el que la tenía queda fuera y a los 1.5 s sale otra papa. Mecha: 30 s ÷ (jugadores − 1), entre 4.5 y 10 s. Termina cuando queda uno. Puntaje: cuántas explosiones aguantaste (+0.5 si quedaste). Lo decide el anfitrión (`S.mg.x`: `h` quién la tiene, `ft` cuándo explota, `al`, `or`, `lp`/`lt` el que se la pasó); las personas piden pasarla (`fy.pp`) y los bots los mueve el anfitrión (el de la papa persigue, los demás huyen) y manda dónde van (`bp`).
  - Prueba: `test_v307_fiesta.py` — 49 (Papa caliente en la lista de minijuegos; 2 contra 2 con Pinta el piso; la revisión de Pinta el piso ahora cuenta lo que pintó tu equipo).

- **Ronda 5 del plan (v310): segundo tablero y premios.** Roger estaba trabajando y pidió hacerla sin esperar; **lo escogió Claude** (se puede cambiar): tema de dulces, truco del puente y premio de sticker + marco.
  - **Escoger tablero:** en la pantalla del Modo fiesta (y en la sala, el anfitrión) hay dos botones: 🎉 Pradera de fiesta (el de siempre) y 🍭 Dulcelandia (`PF.bo` → `S.bo`). En la sala los invitados ven cuál escogió.
  - **Dulcelandia:** el mismo camino (vuelta de 32 y atajo de 5, mismos números de casilla) pero con otra forma (más ondulado: `pfMakeTiles(1)`, `PF_TB[1]`) y otras casillas. Colchón de betún rosa con orilla de chocolate, camino de vainilla, postes de bastón de caramelo, pastel de chocolate, paletas gigantes de remolino, gomitas y bastones de caramelo (`pfCandy`, `PF_THEME`). Cada tablero es su propio grupo (`pfBoardBuild`, `PF.gb`) y se arma la primera vez que se usa; `pfSetBoard`/`pfBoardSync` cambian `PF_TILES` y lo que se ve (también en el teléfono de los amigos).
  - **Truco: el puente de caramelo.** Entre la bifurcación (casilla 6) y el atajo hay un río de chocolate con un puente levadizo. Se abre en las rondas nones y se cierra en las pares (`S.brc`); al empezar cada ronda sale el aviso «¡El puente de caramelo se abrió / se cerró!». Cerrado: nadie puede tomar el atajo (no sale la pregunta de la bifurcación: `pfShut`). El puente sube y baja despacito (`pfBridgeTick`). (Los avisos de inicio de ronda ya no se saltan entre sí: después de uno sale el siguiente.)
  - **Premios de la fiesta (para tu perfil, no se venden):** cada vez que quedas en 1er lugar ganas un **sticker de Botón dorado** (para pegarlo con «Acomodar stickers»); al ganar **3 fiestas** se desbloquea el **Marco de fiesta** (confeti de colores). Se cuentan en `wardrobe.pfw`. Salen en la tarjeta del podio («Gana 3 fiestas para el Marco de fiesta. Llevas: N»).
  - Prueba: `test_v307_fiesta.py` — 51 (premios: el final de la prueba te pone en 1er lugar con 2 fiestas ganadas para revisar el sticker y el marco; Dulcelandia: tablero, aviso del puente y bifurcación cerrada). Probado en 2 teléfonos: el amigo ve el tablero que escogió el anfitrión.

- **Arreglos (v311, ideas chicas):** en línea, durante el tablero cada teléfono calcula por dónde camina el amigo (igual que con los bots: `pfBoardPos` → `r.pfQ`), así ya no se ve medio paso atrás; al golpear el dado su brinco sigue llegando por la red. En ¡Al número! los 16 números giran poco a poco hacia tu cámara (`pfNumFace`), así se leen derechitos desde cualquier lado.

### Plan para mejorar el Modo fiesta (Roger, 12 dic 2026: «todas me gustaron»)
Las 13 ideas, en 5 rondas (de 2 a 4 ideas cada una). Antes de cada ronda se le pregunta a Roger lo que falte decidir; cada ronda se prueba completa y se juega con bots y con 2 teléfonos.

| Ronda | Ideas | Por qué juntas | Modelo y esfuerzo |
|---|---|---|---|
| 1. Que se sienta vivo | Reacciones de los peluches (brincan, aplauden, se ponen tristes; los que esperan aplauden) · Monedas que flotan («+3» / «−3» sobre la cabeza con su sonido) · Música de fiesta (otra en los últimos 3 turnos; baja en los minijuegos) · Confeti y fuegos artificiales (Botón dorado y podio) | Todo es festejo y se dispara en los mismos momentos | Opus · Alto |
| 2. Mejor inicio y amigos | Decidir el orden al empezar (todos golpean su dado; el más alto va primero) · Gestos en el tablero (saludar o aplaudir mientras esperas) · Repetición del último turno (resumen de quién subió y bajó) | Ritmo de la partida; los gestos usan las reacciones de la ronda 1 | Opus · Alto |
| 3. Más emoción en el tablero | Casillas de evento ⭐ (p. ej. un globo gigante que te lleva a otra parte) y de duelo 🎲 · Minijuegos rápidos de duelo (10 s, de 2) · Objetos nuevos (🔁 cambiar con quien escojas, 🛡️ escudo contra el Imán, ✨ duplica tu siguiente casilla) | El duelo necesita sus minijuegos y los objetos le dan sentido a las casillas | Opus · Extra alto |
| 4. Más minijuegos | Minijuegos 2 contra 2 (con 4 o más jugadores; los equipos ya existen) y quizá 1 o 2 más de la isla en versión corta | Usa el sistema de equipos | Opus · Alto |
| 5. Segundo tablero y premios | Un segundo tablero con otro tema (dulces, invierno u otro) y su truco (camino que cambia, puente que se abre…) · Premios de la fiesta (sticker o marco para la placa al ganar) | Lo más grande; usa todo lo anterior | Opus · Extra alto |

- **Ronda 3 del plan (v310): más emoción en el tablero (Roger: 1a, evento A/C/D al azar, duelo B).**
  - **Más lento contra la CPU (Roger, 13 dic: «pasa todo muy rápido y casi no me entero de nada»):** caminar a 7 m/s (`PF_WALK`, cada tramo 0.55–1.4 s); los bots golpean el dado a los 1.8–3 s (`pfBotDelay`) y escogen a los 1.6–2.2 s; casilla 3.2 s; aviso del ancla 4 s; resumen 4.2 s; explicación del minijuego 7 s; resultados 6.5 s; los avisos duran 3.4 s (4 s el orden). Tu turno sigue a tu ritmo.
  - **Casillas nuevas** (`ty`: ⭐ `e` en las casillas 5, 17 y 29; 🎲 `d` en la 12 y la 25; dorada con estrella y naranja con cara de dado, `pfTileTex`). Las casillas sorpresa siguen igual.
  - **⭐ Evento** (fase `evt`, uno al azar; `PF.forceEv` para pruebas): **globo viajero** (un globo rosa te levanta y te lleva volando a una casilla a más de 3 de distancia; la cámara lo sigue), **regalo para todos** (tú +6, los demás +3) o **el Botón dorado cambia de lugar** (se ve volar a su casilla nueva y la cámara enseña el tablero). La opción «castigo» se descartó (Roger: «suena mucho a castigo»).
  - **🎲 Duelo** (fases `dsel` → `dbet` → minijuego): escoges a quién retar y **cuánto apostar: 3, 5 o 10** (Roger, opción B); el que gana se lleva la apuesta (o lo que tenga el otro si tiene menos); empate, nadie gana. Si no escoges en 12 s: el primero de la lista y 3 monedas. Los bots retan al que más monedas tiene y apuestan según lo que traen.
  - **Minijuegos de duelo** (solo los 2 del duelo; los demás miran en fila; `du:1` en `PF_MG`, la ruleta no los escoge): 🎈 Globo duelo (8 s), 🔢 ¡Al número! rápido (una sola operación: gana el primero que se pare en la respuesta) y 🍎 Canasta rápida (10 s, la fruta cae más cerca y más seguido). `PF.forceDu` para pruebas.
  - **Objetos nuevos** (ver Tienda): 🔁 Cambiazo (fase `csel`, escoges con quién), 🛡️ Escudo (no se usa a mano: cuando alguien te usa el Imán se gasta y no te quita nada) y ✨ Doble (`P.x2`; sale ✨ en el marcador). Los bots usan el Cambiazo si alguien está más de 3 casillas más cerca del Botón dorado, y el Doble a veces.
  - Prueba: `test_v307_fiesta.py` — 46 (más lento, globo viajero, regalo, Doble + Escudo, duelo con apuesta y ganador, Cambiazo + Doble; la tienda ahora tiene 7 objetos y el Botón dorado de la prueba se pone en la casilla 4 porque la 5 ahora es de evento). Probado también un duelo entre 2 teléfonos (los dos ven los 2 globos y el mismo resultado).

## 21. Jugar con amigos (salas)

- **«Jugar en línea» viene apagado.** Un adulto lo prende resolviendo una operación (suma o resta de 4 cifras, o multiplicación o división de 3). La primera vez sale un aviso de seguridad (usa un apodo, no des datos, sal y avisa a un adulto si algo te hace sentir mal).
- **Salas con código de 6 letras o números.** Públicas (aparecen en «Salas activas») o privadas. Todos deben tener la **misma versión**; si no, sale un aviso una vez («X tiene la versión N…»; arreglado en v293).
- Lo que ven los demás: tu peluche, ropa, perfil, mascota, gestos, pinturas, objetos especiales, vehículos, tabla, moto, cohete, casita, banderas en planetas, manchas, lo que traes en la mano y las cosas que tiras al piso.
- **Filas de minijuegos** con desconocidos (si el adulto lo permite), fútbol y béisbol con amigos, Construir con amigos (Modo libre).
- En la **web** las salas usan PeerJS (con TURN); en **claude.ai**, las salas de claude.ai (hay que abrir el juego desde la invitación). Probar las dos cuando se cambie algo del multijugador.
- Lo que manda cada jugador (la «presencia») no puede pasar de 4 KB; si se pasa, se recorta lo menos importante.
- Código: `mp`, `joinRoom`, `leaveRoom`, `sendPresence`, `presFit`, `PRES_MAX`, `PRES_TRIM`, `updateRemotes`, `net_peer.js`, `lobbyAnnounce`.

---

## 22. Logros, misiones del día, novedades y guía de bienvenida

### Logros (26; botón 🏆 en el menú principal)
Cada uno con 3 medallas: **bronce 50, plata 150, oro 400 monedas**.

| Logro | Bronce / Plata / Oro |
|---|---|
| Pescador (peces) | 10 / 50 / 200 |
| Acuario (tipos de peces) | 10 / 40 / 100 |
| Minero (minerales) | 10 / 60 / 250 |
| Pico de oro (mejorar el pico) | 1 / 2 / 4 |
| Hortelano (cosechas) | 5 / 30 / 100 |
| Saltarín (rebotes en el trampolín) | 20 / 150 / 600 |
| Rey de la feria (juegos de la feria) | 5 / 25 / 100 |
| Campeón (ganar minijuegos grandes) | 1 / 5 / 20 |
| Islas en el cielo (islas flotantes distintas) | 2 / 4 / 6 |
| Viajero (islas grandes) | 1 / 2 / 3 |
| Astronauta (viajes en cohete) | 1 / 5 / 20 |
| Explorador del espacio (planetas) | 1 / 5 / 15 |
| Naturalista (especies) | 5 / 25 / 100 |
| Amigo de las mascotas (tener mascotas) | 1 / 5 / 12 |
| A la moda (prendas) | 5 / 30 / 100 |
| Inventor (creaciones) | 1 / 5 / 15 |
| Constructor (piezas en el Modo libre) | 10 / 100 / 500 |
| Ahorrador (monedas jugando, sin premios) | 500 / 5,000 / 25,000 |
| Caminante (metros a pie) | 1,000 / 10,000 / 50,000 |
| Conductor (metros en vehículos) | 2,000 / 20,000 / 100,000 |
| Globero (subir a un globo) | 1 / 10 / 30 |
| Amigo de Cuco (pasear sobre Cuco) | 1 / 5 / 20 |
| Arquero (llegar a una isla flotante con el arco) | 3 / 20 / 80 |
| Constante (días distintos) | 3 / 15 / 50 |
| Cazaestrellas (estrellas fugaces) | 10 / 50 / 150 |
| Cumplidor (misiones del día) | 1 / 10 / 50 |

### Misiones del día
**3 al día, las mismas para todos** (salen de la fecha; cambian a medianoche). Se ven en la pausa y se reclaman en el cartel dentro del castillo.

| Misión | Cuánto pide | Premio |
|---|---|---|
| Pescar | 3–5 peces | 50–80 |
| Sacar minerales | 4–8 | 50–80 |
| Cosechar | 2–4 | 50–80 |
| Juegos de la feria | 2–4 | 50–80 |
| Rebotar en el trampolín | 15–30 | 40–60 |
| Caminar | 500–1,000 m | 40–60 |
| Recorrer en vehículo | 1,000–2,000 m | 50–80 |
| Subir a un globo | 1–2 | 50–80 |
| Ganar monedas | 150–300 | 50–90 |
| Llegar a una isla flotante con el arco | 1–3 | 50–80 (solo si tienes el arco) |
| Pasear sobre Cuco | 1 | 60 |
| Viajar al espacio | 1 | 70 |

### Novedades
- «¿Qué hay de nuevo?» sale **una vez** al abrir una versión nueva (`NEWS[GAME_VERSION]`, clave `mundoPelucheNovedades`). Solo muestra la entrada de la versión actual: si se saltan versiones, todo va en la de la que se publica. Textos cortos, en español e inglés (I18N). **Roger aprueba el texto antes de publicar.**
- **Textos de la v315 (vistos por Roger el 22 dic; ya puestos, en los dos idiomas):** lagos que se mueven de verdad, mascotas nuevas, criaturas nuevas, peces nuevos con su foto, y el Topo, el Tucán, el Michi y las criaturas de las lunas con figura nueva; arreglos: los ojitos que se perdían (línea aprobada por Roger), ya no atraviesas los adornos, piezas de queso cerradas y pisas justo el suelo que ves.

### Guía de bienvenida
- Para jugadores nuevos: guía con **manitas** que señalan (caminar, mapa, minijuego, Personalizar y misiones) y **100 monedas** de regalo. Línea guía a la placa de un minijuego.

Código: `LOGROS`, `LG`, `lgAdd`, `QPOOL`, `qToday`, `QB`, `NEWS`, `GUIA`, `TUT`, `MGG`.

---

## 23. Para papás, privacidad, anuncios y la app de Android

### Opciones → Para papás (todo cambio pide la operación de adulto)
| Opción | Qué hace |
|---|---|
| Jugar en línea | Apagado de fábrica |
| Solo salas privadas | Esconde salas públicas y filas con desconocidos |
| Ocultar apodos de otros | Los demás se ven como «Peluche 1», «Peluche 2»… |
| Tiempo jugado | Hoy y últimos 7 días |
| Recordatorio de descanso | Apagado, 30, 45 o 60 min (espera a que termines lo que haces) |
| Límite de juego por día | Sin límite, 30 min, 1 h, 1 h 30, 2 h (aviso 5 min antes; te deja terminar un minijuego o de manejar hasta 10 min; un adulto puede dar +15, +30 o sin límite hoy) |
| Anuncios con premio | Prender o apagar los botones ▶ |
| Privacidad y anuncios | Explicación sencilla, opciones de privacidad de Google (Europa) y la política |
| Enviar comentarios | Abre el correo a MundoPelucheTJ@gmail.com con la versión |
| Califica Mundo Peluche | Lleva a Play Store (**sin premio**: Google lo prohíbe) |

### Privacidad
- No pide cuenta, nombre real, correo ni fotos. El progreso se guarda en el dispositivo.
- La app está marcada para niños y no usa el identificador de publicidad (`tagForUnderAgeOfConsent`, `childDirected`).
- Política en `privacidad.html` (español e inglés). Si cambian los anuncios o los datos, se actualiza con la fecha del día que se publica.

### App de Android
- Capacitor; se arma en GitHub Actions al cambiar `fuente/`, `app/` o la versión web. Release `app-vN` con .aab (firma 935B…A5B6) y .apk (firma B4EC…47D2). La versión de la app = `GAME_VERSION` (número entero, sin 1.0.0).
- En la app no salen «Actualizar el juego», «Instala el juego», copiar ubicación ni coordenadas. El botón Atrás pregunta antes de salir.
- Solo horizontal. Icono navideño desde v277.
- **Anuncios de AdMob PRENDIDOS en la app desde la v313** (`pruebas:false` en `app/config.json`; Roger, 15 dic 2026, cuando AdMob aprobó la app). Solo con ▶, no personalizados, apto para todo público, sin identificador de publicidad; un adulto los apaga en Para papás. La web sigue con el «ratito de juego». Política de privacidad actualizada el 15 dic. En Play Console hay que marcar «Contiene anuncios: Sí» y revisar «Seguridad de los datos». Mensaje de Europa (GDPR) en AdMob: **publicado** el 6 dic (32 idiomas, inglés predeterminado, «No consentir» en todos los países). App vinculada a Google Play en AdMob (15 dic).
- **En Play:** **¡ya está publicado en producción!** (acceso a producción aprobado; la **294** salió al 100 % el 7 dic 2026, en 177 países y el resto del mundo, sin publicación administrada). **La última publicada en Play es la 313** (dato de Roger, 22 dic 2026). La prueba cerrada (alpha) se quedó en la 292. **La 315 la mandó Roger a publicar el 22 dic 2026** (en espera de Google; la 314 no se subió a Play). No subir otra versión a Play mientras esté en revisión. Saludo del juego: **«¡Bienvenid@ a Mundo Peluche!»** (con @, para todos; Roger, v312). Ojo: «¿Qué hay de nuevo?» solo enseña lo de la versión actual, así que cuando se sube a Play después de varias versiones conviene que la última traiga un resumen.

Código: `PAR`, `PARS`, `parTick`, `onlineAsk`, `MundoPriv`, `app/puente.js`, `app/config.json`, `app/preparar-android.js`.

---

## 24. Guardado y código de progreso

- Todo se guarda en el dispositivo (`localStorage`, claves `mundoPeluche…`). Copia de seguridad automática en el mismo dispositivo. (`mundoPelucheNitidez`, v317, es del equipo: no viaja en el código.)
- **Mi progreso:** «🔑 Tu código» (empieza con `MP1-`, comprimido) para pasarlo a otro teléfono; «📥 Cargar un código» **se une** con lo que ya tienes. En claude.ai también hay **nube** (un documento privado por persona).
- Lo que viaja en el código (`SAVE_KEYS`, 36): Fut, Beis, Monedas, Ropa, Banderas, Especies, Planetas, Jugador, MejorVuelta, Opciones, Peces, Mascotas, Mina, Huerto, Casa, Islas, Baldes, Vehiculo, Tutorial, Surf, Libre, Mapas, MapFav, Criaturas, Objetos, Barra, Id, Logros, Inv, Cofres, **Motos, SoloRec, NumRec, Conchas** (v293), Boletos, Lab (v318).
- **Cómo se unen dos teléfonos** (`mergeSaves`, arreglado en v293; antes en un teléfono nuevo se perdían varias cosas):
  | Qué | Cómo se une |
  |---|---|
  | Fútbol y béisbol (`Fut`, `Beis`) | lo mayor de cada estadística y de cada cuenta (partidos, goles…) |
  | Surf y motos (`Surf`, `Motos`) | todas las compradas de los dos; la que traes puesta, la de este teléfono si tiene |
  | Tutoriales vistos (`Tutorial`) | los vistos en cualquiera de los dos |
  | Récords de Tú solo (`SoloRec`) | el mejor: en carrera y laberinto el tiempo más corto; en los demás, el más alto |
  | Récord de ¡Al número! (`NumRec`) | el más alto |
  | Conchas (`Conchas`) | lo mayor de cada concha; las que ya recogiste hoy, las de este teléfono |
  | Boletos de Mundo Peluche (`Boletos`) | el total más alto, lo ganado hoy más alto, el mejor récord de cada juego (con el boliche) y los peluches de la garra de los dos |
  | El Laberinto (`Lab`) | las estrellas de los dos y el tiempo más corto |
  | De la ropa (`Ropa`) | todo lo comprado de los dos; perfil (marco, letra, franja), foto, stickers pegados y cohete de colores del teléfono que ya tenía ropa; stickers comprados: lo mayor de cada uno |
- Un código viejo (sin esas cosas) sigue funcionando: lo que no trae, no se borra.
- Lo que es de cada dispositivo a propósito: opciones para papás, tiempo jugado, idioma, avisos ya vistos, cofres y límites del día.

Código: `SAVE_KEYS`, `saveSnapshot`, `mergeSaves`, `applySave`, `encodeSave`, `decodeSave`, `cloudSave`, `reloadWith`.

---

## 25. Cuidados al cambiar el código (lo que más errores ha causado)

1. **Un `//` a media línea se come el resto del código** de esa línea. Pasó en v215b, v220, v229, v232, v256 (el destello al llegar de un viaje; arreglado en v293), v279 y v292. Usar `/* */` o poner el comentario al final de la línea; después de cada cambio, buscar líneas con `//` seguido de código y correr `node --check` sobre el `<script>` más grande.
2. **Nombres que se pisan en la presencia** (lo que se manda a los amigos). Cada parte junta sus claves en un solo objeto; si dos usan la misma, gana la última y la otra se pierde sin avisar. Pasó con `gv` (versión vs. regalos → los regalos usan `dg`), `fl` (barrida del fútbol → `fsl`), `hp` (hangar del cohete → `hgp`) y `pb` (bloques rotos del Pogo → `pgb`); todos arreglados en v293. **Antes de usar una clave nueva, revisar esta lista:**

| Quién | Claves |
|---|---|
| Principal (`sendPresence`) | n c p f m pub gv a w ge hd pb sf eo pto bz mn pq ps pf fsl d s h vc dv lt cs ds ap as sd id bw ou tb pl pu ep cu sh dk pz tz pt sn sx bl bs ai |
| `pfPresence` (Modo fiesta) | fy |
| `obPresence` (objetos creados) | oa ob ol |
| `fnPresence` (Modo libre en sala) | fa fb fd fe fg fh fk fm fo fq fs fw fy fz pi |
| `mgPresence` (feria) | mg hk |
| `arenaPresence` (minijuegos grandes) | az ag rt pgb dw |
| `housePresence` (casita) | hb hg hq hp hl hh hx hlk hlc hs |
| `spacePresence` (espacio) | sp bt rk fl pv rs hgp ab abv vx lp |
| `vehPresence` (vehículos) | vh vs vp |
| `wiPresence` (Isla Invierno) | wsn sb sbh |
| `numPresence` (¡Al número!) | nbh nbt |
| `cdjPresence` (Mundo Peluche: lo que traes en la mano y tu último tiro) | cjh cjt |
| `arcPresence` (el arcade: tu máquina, asiento y partida, y tus boletos sin recoger) | cja cjb |
| `boPresence` (el boliche: tu pista, tu tiro y tus puntos) | cjl |
| `mosPresence` (el Descanso: tu asiento y lo que comes, y la garra que mueves) | cjs cjg |
| `baPresence` (el Salón de baile: el baile que haces) | cjd |
| `atPresence` (lo que le pediste al chef y llevas, tus patines y tu canción) | cjc cjp cjm |
| `drPresence` (cosas en el piso) | dr pk dg |
| `seaPresence` (mar) | js tq tqc tqg |
| `fbPresence` (fútbol) | fbm fbp ffb |
| `bbnPresence` (béisbol) | bbm bbp bbf |
| `minePresence` (mina) | mi |
| Capa de red | rm |

   `s` = nadando: en la isla y, desde la v315, también en los lagos de los planetas (ahí la escribe `SP.sw`).
   Ojo: `fy` la usan dos, el Modo fiesta (un objeto) y el Modo libre en sala (una lista de juguetes que se caen). No chocan porque nunca están prendidos a la vez; no usarla en nada más.
   También pasa al leer: dos lectores que escriben el mismo dato del amigo (pasaba con `r.hp`; desde v293 el hangar se lee en `r.hgp`).
3. **Lo nuevo que se guarda debe ir en el código de progreso:** agregarlo a `SAVE_KEYS` **y** a `mergeSaves` (si no, se pierde al cambiar de teléfono).
4. La sala **junta** lo nuevo con lo anterior: lo que deja de aplicar hay que mandarlo en `null` (si no se manda, el amigo sigue viendo lo último; por eso `hgp` va en `null` al salir del hangar).
5. Materiales de fieltro comparten programa (`feltPQ`): uno con shader extra necesita su propia llave.
   - **Texturas hechas con IA (v296):** solo se ven con el estilo visual **«Peluche mejorado»** (`texIAReg`, `texIASet`; Peluche y los demás estilos usan las de siempre). Roger hizo con otra IA un **fieltro** nuevo y una **tela acolchada** nueva para el suelo (guardadas en `herramientas/texturas/`). Desde v296 van en un **archivo aparte, `fuente/texturas-ia.json`** (unos 2.5 MB), junto al juego: solo se descarga cuando alguien elige «Peluche mejorado» y se guarda en el teléfono con IndexedDB (llave `texturasIA`, misma base que la copia de seguridad); no se vuelve a bajar mientras no cambie `TEX_IA_VER` (**subirlo cada vez que se cambie el archivo**). Sin internet y sin copia guardada, el estilo se ve como Peluche. El juego volvió a pesar ~6.1 MB. `build.js` lo copia junto a la versión web, `app/construir.js` lo mete en la app, y en claude.ai hay que publicar **los dos archivos** (index.html y texturas-ia.json). Antes estaban dentro del juego (`TEX_IA`; copias en `herramientas/texturas/ia/`). Las copias que hace el juego al juntar piezas (`sharedTexMat`) se registran con `texIAClone` y se agrupan con una llave fija (`userData.texIA`), así «Peluche mejorado» dibuja lo mismo que Peluche (antes de v296 final costaba ~100 dibujos más en el castillo). Para agregar una: `texIAReg(textura, 'nombre', texIARaw(...))` (color real) o `texIAFit(...)` (mismo tono promedio que la de antes, para las que el juego tiñe). Mientras cargan se ve la textura de antes y luego se cambian solas. **Fieltro:** la imagen de IA cambia el tono de la tela punto por punto y se conserva la pelusita de antes; 512 (256 en Mínima). **Suelo:** cojines y costuras de la IA; 1024 en Media o más, 512 en Baja y Mínima. Qué tanto se marcan: `TEX_IA_K` (fieltro 1.8, suelo 1.7; 1 = como vienen). **Ojo:** la tarjeta de video guarda cada textura con un tamaño fijo; para cambiarle la imagen por una de otro tamaño hay que llamar `dispose()` antes (si no, el cambio falla sin avisar: por eso la 1ª prueba se veía igual). Fresita y casi todos los peluches usan este fieltro (Tortu y el Topo tienen partes con su propia textura). En los colores fuertes la tela se marca más (`FELT_RM`, v296), si no se perdía en el rojo de Fresita.
   - **Catálogo de texturas (v296):** `herramientas/texturas/CATALOGO.md` (con las imágenes de ahora en `actuales/`; se arma con `datos.py` y `hacer.py`) y la página «Catálogo de texturas · Mundo Peluche» en claude.ai. Lista 24 texturas por prioridad (alta: caminitos, roca de la mina, pared y cubierta del castillo de pastel, chocolate con chispas, coral cerebro), dónde se usan, su tamaño en el juego, si se piden en gris o en color, y el texto en inglés para la otra IA. Casi todo el juego (~6000 piezas) usa el fieltro; letreros, brillos, flechas, banderas, redes, agua y cielo no conviene cambiarlos.
6. Todo lo que se mueve fuera del reparto por cuadros puede quedar a medias (v278: bolas de nieve flotando).
7. En claude.ai algo puede funcionar y en la web no (PeerJS): probar las dos.
8. Al probar el archivo crudo, anteponer `<style>[hidden]{display:none!important}</style>`.
9. **Todo se dibuja con código** (fieltro, texturas en lienzo, sonidos sintetizados; sin archivos externos más que three.js) y **sin emojis**: los botones usan dibujitos (`EMI_SVG`, `EMI_EMO`, `PACT_KW`); un emoji nuevo necesita su dibujito. Todo lo que se ve choca solo (choques automáticos `AC`), salvo lo marcado con `noCol`.
10. **Rendimiento ante todo** (el Huawei Y6s es lento): juntar piezas quietas (`BATCH`, `mergeStatic`), copias para lo repetido (`instanced`, `ICULL`, `ICV`, `ICS`), dar a three.js solo lo que puede verse (`VIVO`, `LEJOS`, `AREA`; v317, abajo), repartir lo pesado en varios cuadros con presupuesto de tiempo, `userData.noBatch` en lo que se mueve. Medir dibujos, triángulos y los peores cuadros antes y después.
    - **La lista viva (v317, ronda 1 de optimización).** La isla tiene miles de cosas en la escena y three.js las recorría **todas** en cada cuadro, dos o tres veces, para brincarse las escondidas y las lejanas: en un teléfono lento eso tardaba más que dibujar. Ahora cada hijo de `scene` está en **una sola** de cuatro listas y, **solo mientras se dibuja**, `scene.children` es la lista cortita `VIVO.act` (`vvLista`): `VIVO.O` = se revisa siempre (avatar, luces, cielo, lo que se mueve suelto, lo recién llegado) · `AREA.list` = grupos con su esfera (`AREA.cer`, las que se revisan cada cuadro; las lejanas y quietas solo cuando la cámara avanza 2 m) · `LEJOS.L` = piezas sueltas quietas (`cer` cercanas, `hid` lejanas, `pk` guardadas fuera del mapa, `zz` dormidas) · `VIVO.I` = grupos de copias (`ICULL`; solo los que tienen copias).
      - Se entera sola: `scene.add` y `scene.remove` están cambiados para eso (también a medio dibujo). **Nunca meter o sacar cosas tocando `scene.children` a mano.** Si las cuentas no cuadran, se rehace (`vvRehace`; `VIVO.rehechas` debe quedarse en 1).
      - **Dormida** = ya juntada con otras por `BATCH` (capa 0 apagada): no se recorre. Al deshacerse su grupo, `vvDespierta` la regresa; antes de comparar si se movió, `vvFresca` pone su lugar al día. En grupos grandes y quietos (el castillo: 196 de 228 piezas) tampoco se recorren (`vvGrupo`).
      - `visible` ya no se apaga y prende en cada cuadro para esconder zonas: la marca es `_acOff`. Quien pregunte «¿se ve?» mirando a los papás debe ver las dos cosas (así lo hacen los ojitos).
      - Lo que se prende **ya empezado el dibujo** (los ojitos saltones) lleva `userData.siempre=true`. Un grupo que no debe medirse por zonas lleva `userData.sinArea=true` (las plantas del mar).
      - Para comparar: `VIVO.on=false` dibuja recorriendo todo, como antes. `herramientas/medidas/igual.py ANTES DESPUES` corre dos versiones con el mismo reloj y la misma suerte y dice si algo dejó de moverse.
      - **Al llegar de golpe a otro lugar** (viajar, teletransporte) todo se escoge en ese mismo cuadro: la vuelta de las lejanas que iba a la mitad se tira y empieza de nuevo (`lejosBegin`), y `lodTick` pone el suelo detallado si la cámara brincó más de 12 m. Sin eso, un instante no salía el suelo.
      - Un grupo que acaba de aparecer, o al que le ponen o quitan algo, se dibuja siempre hasta que se vuelve a medir (antes, las conchitas de la playa podían tardar 6 s en verse).
      - **Girar la cámara (v317b, lo vio Roger en el Huawei: de 30 a 12 FPS).** El centro de lo escogido es **el avatar**, no la cámara (`vvCentro`): la cámara de 3ª da la vuelta a su alrededor y al girar parecía que viajabas 11 m. Las copias (`icullTick`) solo repasan los grupos con algo cerca (`ICULL.K`, y sus pedazos `G.K`; se rehace cada 40 m, `icullCerca`): de ~97 grupos por cuadro girando bajó a 1 o 2. `ICULL.KL` = esos grupos con sus tres detalles: los demás siempre tienen 0 copias.
      - Antes de medir una zona hay que ver que su matriz esté al día (`areaVieja`): el cielo te sigue y al viajar se medía en el lugar viejo.
    - **Poquito a poco (v317, tirones que vio Roger al terminar un salto, en el túnel de la estación y en el mapa).** Lo pesado se escribe **por partes** (funciones con `yield`; las de siempre las corren completas con `deUna`/`acabaParte` si hace falta ya) y se adelanta unas milésimas por cuadro (`pocoMs`):
      - `pocoPide(clave, función)` apunta un trabajo de una sola vez; `pocoTick` lo avanza antes de dibujar. Hoy: `espacio` (la estación por fuera, el cinturón y los dibujos del espacio) y `hangar` (cuarto, hangar, su cielo y tu cohete), que se piden al llegar a la estación o al acercarte volando a menos de 12 km; y `globo` (el planeta 3D del mapa).
      - Planetas: `plTick` arma uno a la vez, primero los de donde termina el salto (`PLQ.J`) y luego los que se ven (`PLQ.L`); mientras, se ve su puntito. Solo se arma de golpe el que ya tienes enfrente. La esfera fina de cerca (`planetHi`) también va por partes y la sencilla se guarda (`geoL`).
      - `prepDibujo(piezas, escena)` prepara dibujos y texturas antes de que salgan, con un primer dibujo en un puntito de la orilla (`prepPrimer`). **Algo nuevo que se arme la primera vez que entras al espacio o a la estación debe agregarse a `espacioG` o `hangarG`.** Prueba: `test_v317_tirones`.
    - **Entrada suave a los planetas (v317, ronda 2, pedido de Roger):**
- **El dibujo detallado del planeta** (mapa de colores) lo hace el ayudante y se pone solo cuando ya está listo (`cmPone`, al principio de `cmTick`). El contorno al apuntar (`spAimSil`) rellena las direcciones donde solo cayó un punto de adentro.
      - **El ayudante (`OBR`):** las cuentas del suelo (`nodeSuelo`), de la esfera de lejos (`planetaPts`) y de su mapa de colores (`cmGen`) se hacen en otro hilo (Worker). Usa las mismas funciones del juego, mandadas con `toString` (`obrCodigo`), así que sale idéntico. **Si una de esas funciones empieza a usar otra función o tabla, hay que agregarla a las listas `F` o `C` de `obrCodigo`; si usa un dato nuevo del planeta, a `OBR_K`.** Al empezar se prueba; si no contesta bien o el navegador no lo permite, todo se hace en el hilo de siempre, por partes. Las mordidas y la Luna Neón se hacen aquí.
      - **Turnos (`conTurno(mín, máx, función)`, `LIB`):** mide lo que tarda el juego en ese teléfono y reparte solo lo que sobra del cuadro. Todo lo pesado que se haga por partes debe pedir su turno.
      - **Antes de entrar (`PRE`, `preTick`):** al acercarte por el espacio se van armando escondidos su suelo, sus criaturas y sus dibujos; si te alejas, se sueltan (`preFuera`).
      - **La pantallita (`ATE`, `#atmE`):** color del cielo con rayitas, un letrero con el nombre, qué tipo de planeta es y una barrita. Se quita cuando el suelo que ves, los adornos, las criaturas y los dibujos están listos (`prTick`; máximo 15 s). Mientras, el cohete espera arriba.
      - **Cuadros:** ya no se arman los tamaños de en medio (`qtVisit`: si el grande no existe, va directo a los chicos). Los adornos van en celdas de 85 m (`adCeldas`): solo se dibujan las cercanas (desierto en Mínima: de 435 a 138 mil triángulos).
      - Prueba: `test_v317_planetas`.
    - **Los demás tirones (v317, ronda 3):**
      - `renderer.debug.checkShaderErrors=false`: three.js preguntaba por errores en cada dibujo nuevo y eso detiene al teléfono. **Para revisar un dibujo que falla, ponerlo en `true`.**
      - `adelanta()`: a los 5 s de empezar se preparan con calma las figuras de los animales del desierto y el relieve de los planetas de alrededor (`luegoG`); a menos de 160 m del cohete, el espacio completo (`saleG`, `espacioG`). Subir al espacio la primera vez: de 287 a 32 ms (compu).
      - Modo fiesta: se arma por partes desde que abres su menú (`pfBuildG`). El lago de los patitos se arma en la carga.
      - Los hilos de los avisos de costura ya no crean sus piezas en cada cuadro (solo cambian su trazo).
    - **Calidades (v317, ronda 4), sin que se vea distinto:** la sombra de los árboles de cerca se hace con su figura de media distancia (Alta, en el bosque: sombras de 290 a 81 mil triángulos); los ojitos saltones de lejos van con menos caras y sin brillito (`GOOGLY.I.w2`, `p2`; desde 14 m en Baja, 22 en Media y Alta, 32 en Máxima); el límite automático de cuadros por segundo se guarda (`mundoPelucheRitmo`) y ya no empieza de cero. Los bordes suaves (`antialias`) siguen igual: decide Roger con la foto A o B.
    - **Plantas del mar (v317):** eran de 4 a 5 mil piezas sueltas y escondidas en la escena; ahora van en `UWP.g`, con un grupo por pedazo de 128 m que se prende entero (`uwApaga`), y solo se revisan los pedazos cercanos (se apartan cada 30 m).
    - **Lógica que descansa (v317):** `aLaVista(x,y,z,r)` = ¿puede verse ahora? Con eso no se recalculan: las olas si la más cercana está mucho más allá de la niebla (1 de cada 8 cuadros), los tubos de olas de Mínima, la vela del barco, los colores de la banda y las almejas de los minijuegos sin partida, delfines y gaviotas si no hay cerca (cada 6), los coches estacionados ya acomodados, Cuco lejos y echada (1 de cada 20) y las vueltas de los minijuegos sin sala ni partida (1 de cada 10).
11. Pruebas: una por una, nunca en paralelo. En una máquina de 8 GB, las de 2 jugadores necesitan memoria de reserva (swap). Las pruebas no deben usar carpetas de un chat (se arreglaron 5 que usaban una vieja en v293).
12. **Inglés:** el diccionario es de una sola palabra → una traducción. Si la misma palabra en español va distinta en otro lugar (como «Palanca»: «Stick» en los controles y «Lever» en los mecanismos), la etiqueta lleva `data-en="…"` con su inglés exacto. De las cajas de texto (`textarea`) se traduce el letrero (`placeholder`, `aria-label`), nunca lo que escribe el jugador.
13. **three.js (desde v294 es la r159; antes r128).** r159 es la última que trae `build/three.min.js`; para pasar de r160 hay que cambiar cómo se carga (módulos) y desde r163 ya no hay WebGL 1. Se sube por etapas (r128→r140→~r150→~r159); cada etapa en su rama, con las 160 pruebas, fotos de antes y después y prueba en teléfonos. Lo que cambió y cómo se resolvió en el juego:
   - Niebla: el nombre en los shaders es `vFogDepth` (antes `fogDepth`); los reemplazos de la niebla aceptan los dos.
   - Ya no existen `sRGBToLinear` ni `mapTexelToLinear` en los shaders: se usan `MP_GLSL_S2L` (función `mpS2L`) y `MP_T2L(x)` (en r137+ no hace nada: el teléfono pasa las texturas a lineal).
   - Texturas de un canal: `LUM_FMT` (Red en WebGL 2; Luminance ya no se acepta). Los shaders deben leer `.r`.
   - Copias de textura (`.clone()`): cada una con su propio `Source` (parche a `Texture.prototype.copy`), como en r128.
   - Lo que se dibuja en una textura (fotos de la tienda, estilos, brillo de Máxima): `mpScreenRT(rt)` y `FX.main.isXRRenderTarget=true` para que se guarde en sRGB como en la pantalla (three.js nuevo lo guardaría en lineal y los colores salían más oscuros o más claros).
   - Si una textura cambia de tamaño, `t.dispose()` antes de cambiarle la imagen (desde r135 el tamaño no se puede cambiar).
   - Suavizado del brillo: `WebGLRenderTarget` con `samples=4` (ya no hay `WebGLMultisampleRenderTarget`).
   - r144+: MeshLambertMaterial ilumina por pixel (el modo ultra ligero lo usa; además arregló el suelo del modo ultra, que con r128 no se dibujaba por un error de shader).
   - r149+: lo transparente de dos caras se dibujaría 2 veces; `forceSinglePass` siempre verdadero (parche en `Material.prototype`), como antes.
   - r147+: PointLight/SpotLight con `decay` 2 por defecto: siempre poner el `decay` al crear luces (el juego ya lo hace).
   - r151+: la coordenada de la textura principal es `vMapUv` (antes `vUv`): usar `MP_MUV` en los parches de shaders. InstancedMesh: se recorta como antes, con la esfera de su figura (parche en `Frustum.intersectsObject`).
   - r152+: `ColorManagement.enabled=false` (al inicio del juego) para que los colores no se conviertan solos. `encoding` sigue funcionando (three.js lo pasa a `colorSpace`).
   - r154+: el trozo `encodings_fragment` se llama `colorspace_fragment` (el agua elige el que exista).
   - r155+: `renderer.useLegacyLights=true` (luces como siempre). La luz de ambiente (`lightProbe`) solo existe si la escena tiene una: el juego pone una vacía al empezar (`scene.userData.mpProbe`) y `pxShadow` la revisa con `#ifdef USE_LIGHT_PROBES`.
   - r159+: `mpUR(atributo,n)` para subir solo una parte (antes `updateRange`, que llenaba la consola de avisos).
   - Al subir otra etapa, revisar la guía de migración de three.js y buscar errores de WebGL en la consola (las pruebas solo ven errores de JavaScript).
14. **El motor de las sustancias lo usan dos (v315): el Modo libre y los lagos de los planetas.** `lvCon` cambia por un momento `SU`, `WV`, `FREE` y `player.pos` por los del lago, corre el mismo código y los regresa; `SU.lv` dice que se está usando prestado. Entonces:
   - Si se cambia la cuenta de `suStep` o de `wvStep`, **cambiarla también en `lvFluye` y `lvOlas`** (los mismos pasos para un solo líquido, mucho más baratos). test_v315_liquidos compara los dos y avisa si dejan de dar lo mismo.
   - Lo nuevo que mire el lugar (piso, paredes, orillas, cascadas) debe respetar `SU.lv`: en un lago el fondo sale de `lvLlena` y las paredes, de lo sólido del planeta.
   - Nunca guardar una referencia a `SU`, `WV` o `FREE` de un cuadro a otro.
   - En los planetas, la altura del suelo para **apoyar** algo es `surfR` (lo dibujado) y para **decidir** algo que debe ser igual en todos los teléfonos, `surfSR` (la fórmula). El nivel del líquido es `nivelR`; con la ola, `nivelR + lvOla`.
   - La niebla se pone **después** de pasar a sRGB: su color va tal cual (sin `convertSRGBToLinear`).
15. **Teléfonos viejitos (v315): el juego tiene que abrir también con un navegador de 2020 y sin WebGL 2.**
   - **Nada más nuevo que ES2020 en el código.** Las formas nuevas de escribir (`??=`, `||=`, `&&=`, `#privado`, `static {}`) hacen que un navegador viejito **no abra el juego**: basta una en todo el archivo. Un `??=` se había colado en el hámster de la v315. Sí se pueden `?.` y `??`. Las funciones nuevas («.at()», «replaceAll», «structuredClone») fallan justo cuando se usan: mejor no usarlas.
   - **Sin WebGL 2**, el three.js nuevo ya no dibujaba **nada con huesitos** (mascotas, animalitos, criaturas de las lunas): pasaba también en la v314 publicada. Ahora el juego le presta la forma de antes de leer los huesos (una tabla fija de 16×16 = **64 huesos como máximo**; hoy la figura con más tiene 19). En los demás teléfonos no cambia nada.
   - `replaceChildren` (de 2020 también) la usan las ventanas de final de minijuego y el aviso al llegar a un planeta: si el navegador no la tiene, el juego pone una igual.
   - Prueba: test_v315_viejitos (7). Correrla **antes de cada publicación**.
16. **Lo que se esconde no se tira.** Una limpieza que quita «lo que no se ve» debe distinguir **escondido** (sigue en la escena: se queda) de **ya no está** (se quita). Así se perdían los ojitos (sección 8).
17. **Las telas compartidas no se marcan.** Hay telas que usan muchas cosas a la vez: `DES_FVC` (animalitos, rocas, palmeras, muelles… lleva `userData.mundo`) y las de las piezas quietas ya juntadas de toda la isla (`batchShared`). Cambiarle algo a una (como «sin nieve») se lo cambia a todas. Para lo que lleva puesto un peluche o una mascota, usar `wxCopia(tela)`. Pasaba hasta en la v314 publicada: los lentes o el rodillo de tu peluche le quitaban la nieve a parte de la isla. Además, cada cambio así obliga a preparar otra vez todos esos dibujos (un tirón): por eso las manchas (`stMat`) y tu peluche al abrir el juego ya nacen con su marca puesta. En **1ª persona** tu peluche lleva copias invisibles de sus telas (`fpHide`, `fpMk`): esas no se tocan (`wxNoObj` las salta; si se copian, la pieza se queda invisible al volver), y desde la v315 usan el mismo dibujo que la tela de verdad: antes, cada cambio de cámara preparaba otros y daba un tironcito.
18. **Dos que usan la misma figura:** antes de soltar (`dispose`) la figura de una foto, revisar que nadie la tenga puesta. Las criaturas la marcan con `F.vivo`; los animalitos, con `userData.petShared`.

---

## 26. Pendientes conocidos (al 22 dic 2026)
- **APK de prueba de un borrador (v315, idea de Roger):** **solo cuando Roger la pida** (22 dic: lo normal es probar en el artefacto de claude.ai). `git push -f origin borrador:prueba-apk` arma «Peluche Prueba» (`.github/workflows/app-prueba.yml`): una app aparte, con su propio progreso, sin anuncios y con la llave de prueba. No crea Release. El APK sale en la rama `apk-listo`; se baja de ahí. Desde esta sesión no se pueden borrar ramas (error 403): se quedan y cada armado nuevo las reemplaza; Roger las puede borrar en GitHub.
- **Superficies de los planetas (idea de Roger, 21 dic):** ✅ las 3 rondas: lo hueco y las colisiones (sección 18, «Lo sólido»), los lagos de agua y lodo, y los otros 5 líquidos (sección 18, «Lagos de verdad»; 22 dic). **Falta que Roger las pruebe en el Huawei.** Ideas para sugerir después: piedras que se asomen del líquido (hoy en los lagos no crece nada sólido, solo hojas) y sonido de la orilla.
- **v315 publicada en la web y el artefacto, y enviada a Play (22 dic; textos de Play listos). Roger la probó en el Doogee y luce bien; falta el Huawei:** ✅ revisión completa del código y textos de «¿Qué hay de nuevo?» (22 dic). Faltan: textos de Play (cuentan lo nuevo desde la 313, que es la que está en Play); probar en el Huawei cómo se sienten los lagos nuevos, los planetas con muchas criaturas y el catálogo de peces; probar en dos teléfonos el libro de planetas y nadar con un amigo (esa prueba se queda sin memoria en la computadora).

- 🛸 **Luna Neón y naves espaciales (idea de Roger, 8 dic):** etapa 1 hecha (la luna, ver sección 18) y sus 300 edificios. **Etapa 2a hecha:** tienda «Naves», escoger vehículo, la nave en lugar del cohete en todos lados, compuerta robótica, bajarse en marcha (sección 18, «Naves espaciales»). **Etapa 2b hecha:** volar libre por la isla, subir directo al espacio, el rayo del platillo y la garra con cosas. **Etapa 3 hecha:** atrapar jugadores (salen por la puerta), animalitos y mascotas, y todos lo ven. **Etapa 4 hecha** (las 6 naves: rápida, minera, imán, autobús, pintora y camaleón; sección 18). **Sigue:** etapa 5 (minijuegos de la Luna Neón). Lo que sigue, ya decidido con Roger:
  - **Etapa 2:** sección «Naves» en la tienda del Michi galáctico (se compran con monedas, con estrellas fugaces o con anuncios: 1 por cada 100 monedas, máximo 4). Ahí mismo eliges tu vehículo (cohete o nave) y el botón pasa a «Llamar a mi vehículo». Vuelan por el espacio, los planetas y la isla, y suben directo de la isla al espacio. **Puerta robótica abajo** de cada nave: te acercas y se abre (se sube); al arrancar se cierra; adentro, cualquiera la puede abrir en marcha («🚪 Abrir puerta») y se deja caer por el hueco: sobre la isla o un planeta caes suavecito; en pleno espacio aparece tu propio vehículo. Adentro: cabina con ventanas; el dueño maneja y los demás van de pasajeros. Platillo y garra (primero solo con cosas).
  - **Etapa 3:** atrapar jugadores (cualquiera de la sala; salen por la puerta de abajo cuando quieran), animalitos y mascotas (se sueltan con brillitos; los de planeta salen en el Libro de planetas). Todo lo ven los amigos.
  - **Etapa 4:** las otras 6 naves, cada una con diseño único: rápida (turbo y estela), minera (pica vetas desde el aire), imán (jala estrellas y cosas; respeta los límites del día), autobús (4 amigos), pintora (rastros de colores) y camaleón (casi invisible).
  - **Etapa 5:** minijuegos multijugador en la Luna Neón (con CPU y «Tú solo», como todos). **Parte 1 hecha:** «Atrapa aros» (sección 16, #16) y el mapa de la Luna Neón (sección 18). **Parte 2 hecha:** «Pesca de peluches» (sección 16, #17; a todos les prestan la nave garra; el dorado solo cuenta para los puntos). **Etapa 5 completa.** Ideas para después (a Roger le gustaron): escondidas con camaleones y pintar techos con la pintora.
  - 🌍 **Planetas en 3D en el mapa (idea de Roger, 8 dic):** al alejar el mapa (pellizcando) se ve el planeta entero y se gira como globo terráqueo; alejado al máximo, sin puntos; un poco más cerca vuelven los teletransportes. **Hecho (partes 1 y 2):** la Luna Neón (su pestaña), la **Isla Peluche** (en el mapa plano, alejando del todo —pellizco o −— se vuelve el planeta entero con la isla, el mar y las demás islas y sus teletransportes dorados; acercando del todo regresa al mapa plano) y **el planeta donde estés**, también la Luna de queso (en el mapa del espacio, toca el planeta donde estás: sale en 3D solo para verlo y girarlo; «🌌 Planetas» regresa). Código: `glbOpen(P)`, `glbP()`, `glbPts` (Luna Neón: lugares; isla: `TELEPORTS`), `glbMe`, `glbTap`. **Arreglado después de la v296 (Roger, 9 dic):** (1) el cambio era brusco: ahora el globo empieza del mismo tamaño que el mapa plano, centrado en el mismo lugar y con el norte arriba (`glbFlatD`, `glbFromFlat`; de regreso `glbToFlat` vuelve a ese tamaño y lugar); (2) se quedaba atascado si cambiabas sin soltar los dedos (cada mapa guardaba sus propios dedos: `mapPtrs` y `SPM.ptrs`); ahora los dedos pasan de un mapa al otro y se sueltan en los dos, así sigues pellizcando, girando o arrastrando; (3) el óvalo verde que se veía en el planeta de la isla era un relleno de cuando aún no estaba la isla de verdad: se quitó (`planetTex`, caso isla); el dibujito de la isla en el mapa del espacio (`drawPlanetThumb`) usaba ese óvalo, así que ahora dibuja su propia islita. Prueba: test_v296_atrapa_aros revisión 2d (pellizco sin soltar, ida y vuelta).
  - Precios propuestos (monedas / estrellas / anuncios): platillo 600/40/4, garra 600/40/4, rápida 500/30/4, minera 700/45/4, imán 650/40/4, autobús 550/35/4, pintora 450/30/4, camaleón 500/35/4.
- ✅ **Estilo «Peluche mejorado» (texturas de IA): PUBLICADO en la v304 (10 dic 2026, `TEX_IA_VER='304-1'`, 116 imágenes).** (Historia: estuvo en pausa desde el 8 dic.) Roger lo dejó para seguir con otra cosa; se retoma cuando él mande el siguiente par de imágenes. **En la v296 se publicó escondido** (Roger: no anunciarlo hasta terminarlo): para mostrarlo, quitar `hidden` al botón `data-v="mejor"` y la línea de `applySettings` que lo cambia a Peluche. Los suelos de IA de los planetas también son de este estilo.
  - **Cómo iba el 8 dic (historia; el catálogo se completó el 10 dic, ver abajo):** 70 de 110 hechas. Ya estaban: fieltro, suelo, caminitos, mina, castillo de pastel, Cuco, bosque, casita de Tortu, meseta, asfalto, arena, feria, trampolín, globos, mimbre, muelle, corteza, hojas, rocas, nieve, hongo, gusanitos, ladrillo, piedra, tejas; las 7 de prioridad alta (placa dorada, foami, alfombra de arcoíris, pintura, alfombra, papel tapiz, tela de algodón); **todos los planetas** (los 28 suelos y los 3 adornos: cactus, barquillo, cristales) y los demás adornos de los planetas con las que ya había. Relieve suave en todas (Media o más). `fuente/texturas-ia.json`: 70 imágenes, ~5.9 MB.
  - ✅ **Las 39 que faltaban ya se hicieron (10 dic).** El catálogo (ver herramientas/texturas/CATALOGO.md o la página «Catálogo de texturas · Mundo Peluche», https://claude.ai/artifact/UUsTvGwRBmhhPd8D4kJ9E2 , que es un artefacto APARTE del juego; se arma con herramientas/texturas/datos.py y hacer.py, que también escriben CATALOGO.md y las fotos de actuales/) incluía al final:
    - *Isla (baja):* balón de fútbol, pelota de béisbol, balón de básquetbol, diana, marcador del estadio (sin números), bordillo y línea de meta de la pista.
    - *La casita (baja):* concreto, adobe, corcho (ya tienen su lugar en `HMAT_IA_N`/`hmatIA`).
  - **Nebulosa de IA (10 dic, `sp_neb`, `TEX_IA_VER='303-1'`):** la hizo Roger; solo con «Peluche mejorado». Las 3 texturas de nebulosa (`NEB_TEX`) la usan con tono distinto (normal, −25°, −60°); el negro se vuelve transparente. Ya van 71 imágenes.
  - **Lote del 10 dic (`TEX_IA_VER='303-15'`, 117 imágenes: **el catálogo está completo, 117 de 117**):** cubos de letras (cada cara con su color y su letra), banda, helipuerto, base del cohete, vela, mantel (rojo tal cual; azul y amarillo se pintan), pelota de playa (cada gajo con su color), panza de Tortu, letrero de madera (9 partes con `texIA9`; en el barco, `jiSign` y los letreros de la isla de la jungla; los oscuros de la mina aún no), pizarrón, flechas del baile y cintas del Valle (grises: el juego las pinta con `texIAGain`/`texIABright` + multiplicar), casillas de ¡Al número! (`numDrawAtlas` + `TEX_IA_HOOK`), bandera de México (la imagen trae el escudo: con este estilo no se dibuja el del juego) la casita (troncos, azulejo, mármol, parquet, hexágonos, tejamanil, lámina), las 6 telas del avatar (mezclilla, tejido, galaxia, holográfica, perla, brillantina), la alberca de pelotitas (con este estilo se repite 4 veces menos, con `TEX_IA_HOOK`) la pared de bloques del aeropuerto y lo del espacio: suelo de la Luna Neón (`pl_neon`, entra solo por `groundTex`), edificios neón de lejos (`nbFarIA`/`nbIAMat`: la pared de 16 ventanas de Roger; cada ventana al azar por edificio con `aSeed`, las prendidas en gris pintadas con `aLit` = color de las luces del techo `b.col2`; de cerca sigue el edificio de verdad), piso de la Estación (repite 2), Galeia en el mapa (`galGlobe`) la concha del caracol (`lcShell`, material propio) y la piel de tortuga de orejas rojas (`tortu_piel`, reemplaza a `tskin`) con su mancha roja (`tortu_mancha`, pegada con `texIADecal` dentro de `texIASkinPatch`) en Cuco, la tortuguita de la pecera y el disfraz y la capucha de Tortu; balones de fútbol, béisbol y básquet, dianas, marcadores (`MARC_IA` + `texIA9` en `stadBoard`/`bbBoard`; el de béisbol con `hue-rotate`), bordillo (parado, repite 4 veces menos) y meta de la pista, y concreto, adobe y corcho de la casita. Las que llevan letras usan `texIALive` (vuelve a escribir encima al cambiar de idioma con `texIARedo`).
  - **Nuevas del espacio (10 dic, v303; claves `sp_…` en datos.py):** nebulosa de colores (alta; fondo negro, se suma al cielo), suelo de la Luna Neón, paredes de los edificios neón, piso de la Estación espacial (media), superficie de Galeia y galleta saladita del caracol (baja). ✅ Ya conectadas (10 dic; ver el lote de arriba y la nebulosa).
  - **Falta solo código (sin imagen):** paredes de los edificios neón de cerca (son tiras delgadas detrás del vidrio; se dejó así). Hechos el 10 dic: planetas vistos desde el espacio (`planetTexIA`: el suelo de IA del tipo, 8×4 alrededor, con el tono de siempre; el suelo de cerca no cambia) y letreros crema (`textTex` con `texIALive('felt')` + `texIADetail`, las letras se escriben encima). (Ya no aplican: la pista del aeropuerto ahora es de tapetes; los hongos de la Meseta ya usan `mush`.) Ronda del 10 dic: escaleras color galleta de la plaza del castillo con la galleta saladita (`texIAFeltOwn` repite 3×3, fuerza .55; antes se veían manchadas), Cojines musicales más clarito (.68), bastones del minijuego de plataformas (`cane`), letreros de madera de Isla Invierno y la Cabaña del Chocolate, y todos los letreros de madera con el centro más clarito (`texIASignBg`) para que se lean.
  - **Ideas y preguntas abiertas:** separar las imágenes de los planetas en otro archivo que se baje solo al ir al espacio (el json ya pesa ~13 MB); (resueltas el 10 dic: la galleta manchada y Cojines musicales más clarito).
  - **Ronda 7 (11 dic, v306, `TEX_IA_VER='306-1'`, 126 imágenes):** `is_calle` (estacionamiento, `texIALive` con 2 vueltas y las rayas cosidas encima; se le quitaron las manchas grandes), `is_pista_arcoiris` (pista del aeropuerto; con el estilo la vuelta mide el ancho de la pista: `repeat.x=largo/ancho`), `sp_lava_brillo` (`lavaGlowTex`), `sp_hangar_piso` (`hgPlates`; se le agregó la ranura de la orilla) y el helipuerto del hangar con `is_cohete_base`. **Fondo del mar** (antes sin ninguna textura): `mar_coral` (cuerno, tubos, burbuja, mesa), `mar_alga` (algas y pasto), `mar_esponja`, `mar_concha` (conchas y almejas), `mar_escamas` (peces, payaso, linterna, caballitos), `mar_piel` (delfín, ballena, mantarraya) y `tortu_piel` en gris para las tortugas. Las del mar van a 512 (son piezas chicas) y en gris; se ponen con `texIAOwnMap`+`texIAMapHook` (solo con el estilo: sin él quedan como antes) y `uvBox` les da coordenadas a las figuras que no tenían. Coral cerebro a 512 en Media o más. Paquetes: isla 4.0/8.7 MB, esp 2.0/2.6 MB. Prueba `test_v306_texturas.py`.
  - **Pez linterna y angler (11 dic, v306):** el pez linterna (`lantern`, grupitos brillantes de la Fosa) tiene su propia figura `G.lantern` (alargado, cabeza grande, sin rayas, 7 puntitos de luz por costado); antes usaba `G.fish` (el pececito con dos rayitas) y parecía pez payaso. El de la lucecita (`angler`; Roger le dice «pez linterna») lleva `mar_piel`.
  - **Ronda de letreros y 3 imágenes nuevas (11 dic, v306, `TEX_IA_VER='306-2'`, 129 imágenes):** letreros de madera de IA (`is_letrero_madera` con `texIALive` + `texIASignBg`/`texIASignTxt`): Cima Nevada, «Pesca de Tortu», cartel «Peces del muelle» (con los dibujos de los peces), «Bajada al mar», «Lago de los patitos», «Necesitas un objeto especial» de la isla flotante (`fiSignText`) y los 12 letreros de los terrenos (`lotLabelIA`; rosita cuando el terreno es tuyo). Tela de fieltro encima (`texIAFeltOver(t,k,rep,sc)`: dibuja el letrero de siempre y le multiplica `FELT_OV`, el fieltro de IA en gris aclarado) en el tablero de récords del valle, el de misiones, las flechas del valle (`upSign`), los letreros de la estación (`stnSignTex` → `stnSignTex0`) y la placa de Gavin. Los que se redibujan llaman `texIARedo(tex)`. Pizarrones «¿Cómo se juega?»: el fieltro se pinta dentro de su `paint()` y un `TEX_IA_HOOK` vuelve a pintar los ya pintados (`t.__rp`). Placas de los estadios (`texIAPlateBall`: el balón/pelota de IA en el círculo del centro). Baldosas de Plataformas flotantes (`felt` gris, `PLAT.felt`). Delfines, ballenas, tortugas y peces voladores de la orilla (`sealInit`, `mar_piel`, `uvBox`). **Nuevas de Roger:** `is_plumas` (gaviotas: `uvBox` + `texIAMapHook`; pingüinos de Isla Invierno: con el estilo cambian a un material propio con plumas y sin él vuelven a `DES_FVC`, porque el fieltro usa su textura de otra forma; a pedido de Roger las plumas del pingüino van finas y suaves —se repiten 6 veces y se aclaran a la mitad— porque los pingüinos de verdad casi no las notan, y ese material lee los colores de la figura como el fieltro, con `mpS2L` en `color_fragment`, porque si no el negro salía gris y el pico amarillo), `is_naranja` y `is_fresa` (Canasta de frutas; la geometría tiene 2 grupos para que la cáscara vaya solo en la fruta y no en hojitas, rabito ni semillas). **Ojo:** a los materiales de fieltro (`felt()`, `DES_FVC`, `wiMat`) no se les cambia el `map` por una imagen de IA (su shader lee los canales de otra forma); se cambia el material entero. Las fresas del huerto se quedaron igual (son bolitas de 8 cm). El balde de pesca se quedó igual (no hay imagen de metal de la isla). Prueba: `test_v306_letreros.py` (9).
  - **Última ronda sin imágenes nuevas (11 dic, v306):** telas grises compartidas `texIAFeltGray()` (fieltro) y `texIAPlankGray()` (tablas `plank` en gris; el color lo pone cada material). Fieltro en los bloques de foami `VBM` (valle, paredes y postes de ¡Al número!, helipuertos y helicóptero del aeropuerto) y en las baldosas de «Sigue los colores» (`COL.ims`); madera en sus tablas (`COL.plank`), en las vigas y tablas de la mina (`cvWoodM`) y en los carritos (`bodyM`). Letreros oscuros (`textTex` con fondo `#3a2a1e`: «Mina» y los «Elevador») con madera de IA oscurecida (multiplicada por `#8a6a4a`) y las letras claritas encima. **Sin textura a propósito:** plástico brillante (pelotas, dulces, aros), metal (cohete, rieles), florecitas, agua y cielo, nubes de la feria, rayas pintadas de la pista; las cuerdas de la mina y las fresas del huerto se quedaron igual. El balde de pesca ya tiene su imagen: `is_metal_balde` (metal galvanizado de Roger, 512, `TEX_IA_VER='306-3'`, 130 imágenes) en el material `metal` de `P.makeBucket` con `repeat(3,1)` para que las manchitas no se estiren alrededor. **El catálogo está completo (Faltan 0).**
  - **Revisión del 23 dic (v316, pedida por Roger):** con «Peluche mejorado» prendido se recorrió toda la isla buscando imágenes que no cambian. **Faltan 4** (ya en el catálogo con su texto): `is_butacas` (gradas de los 2 estadios, alta), `cr_pelo` (pelaje de las criaturas peludas, `crTela`, alta), `is_hielo` (lago de Isla Invierno, media) y `sp_estacion_pared` (pared de la Estación espacial, baja). **Conectadas con imágenes que ya había (23 dic):** pisos del Modo libre (`freePisoIA`: suelo acolchado, arena, nieve y roca), sus bloques (`freeBloqueIA`: madera, piedra, ladrillo, galleta saladita y caramelo) y, con `telaIA` (pone solo el claro y oscuro encima de la telita y guarda la de antes para quitarlo al cambiar de estilo), las criaturas de piedra (roca), galleta, chocolate (cubierta de chocolate) y malvavisco, y los peces en la mano, tanque y exhibición (escamas, piel o concha del mar según su forma). Prueba: test_v316_texturas (5). Los adornos nuevos de los planetas ya usan las de siempre. El catálogo se arma con `python3 herramientas/texturas/hacer.py` (las hechas muestran la imagen de IA que trae `texturas-ia.json`).
  - **Cómo seguir:** Roger manda pares (foto de ahora del catálogo + su versión de IA). Por cada uno: guardar en trabajo/texturas/ronda5 como `<clave>_actual.jpg` / `<clave>_ia.jpg`; revisar que se repita sin raya (si la imagen trae copias o dibujos regulares, recortar un número exacto de vueltas; si no, `costura.py entrada salida [recorte] [fundido] [xy|x|y]`); meterla con `agregar.py clave archivo WxH [recorte|-] [calidad]` (escribe los dos texturas-ia.json) y luego `paquetes.py`; subir `TEX_IA_VER` en el juego y `ver` en los dos json; si es nueva, registrar su textura con `texIAReg` (y su fuerza de relieve en `TEX_IA_NK`); fotos Peluche / Peluche mejorado; commit en borrador; marcarla en `HECHAS_R5` de datos.py, `python3 hacer.py` y publicar el catálogo. Ayudantes: `texIARaw`, `texIAFit`, `texIATint`, `texIATintR`, `texIADetail`, `texIAPastel`, `texIAGray`, `texIAPat`, `decoTexMat`.
  - **Paquetes (v304, 10 dic):** `fuente/texturas-ia.json` es el maestro (JPEG a tamaño completo). `python3 herramientas/texturas/paquetes.py` arma 4 paquetes WebP en `fuente/`: `texturas-ia-isla-sd/hd.json` y `texturas-ia-esp-sd/hd.json` (sd = máximo 512 px, para Mínima, Baja y ultra ligero; hd = completo). Pesos: isla 3.5 / 7.6 MB, espacio 2.0 / 2.5 MB (`TEX_IA_MB` en el juego). El del espacio se baja solo cuando algo del espacio lo pide (`texIAPack`; `sp_neb` y `sp_galleta_salada` van en el de la isla). La primera vez sale «Descargando texturas (3.5 MB)… 45 %» (`texIAProg`); se guardan en IndexedDB por paquete (`texturasIA-isla-sd`…) y se borra la copia vieja `texturasIA`. **Después de `agregar.py`, correr `paquetes.py`** y subir `TEX_IA_VER`. `build.js` copia los 4 paquetes junto a index.html (al publicar, `git add` también los `texturas-ia-*.json` de la raíz) y `app/construir.js` los mete en la app.
  - **Rendimiento (10 dic):** mismos dibujos por cuadro que Peluche (solo cambian las imágenes). Memoria de texturas medida en Baja: Peluche ~98 MB, Peluche mejorado ~143 MB (antes de achicar eran ~249 MB). Con Mínima, Baja o ultra ligero `texIASD()` achica todo a 512 o menos (`texIARaw` y los tamaños que antes usaban `MIN_Q`); `texIATier()` usa `EARLY_OPTS` mientras `settings` aún no existe. Con Media o más se suma el relieve (`texIANormSet`).
  - **Rendimiento v305:** `decoSphG`/`decoSphS`/`sphereMidG` (bolitas sencillas y medianas), cápsulas `lite`, `dd` por tipo de planeta, `areaSmallCull` (piezas de menos de 3 m lejanas no se dibujan, `AREA_SM_K` por calidad) y `CHUNK` 120 en Media o más.
  - **v304: «Peluche mejorado» ya se ve en Ajustes** (se quitó `hidden` y la línea que lo cambiaba a Peluche).
  - **Se puede publicar así:** lo que aún no tiene imagen de IA se ve como en Peluche; nada se rompe.
- **three.js r160 → r187 (para después del lanzamiento, en un chat nuevo):** cargar three.js como módulo (en claude.ai, web, app y pruebas), quitar los interruptores (colores con `colorSpace` en ~165 lugares; luces nuevas: reajustar sol, luna, noche, lámparas, cuevas y espacio con fotos), aviso para teléfonos sin WebGL 2 (r163+). Por etapas, con Opus · Extra alto para las luces.
- **Revisión de íconos (6 dic, v295):** de los 255 íconos, 15 pueden confundir (cofre con caja de herramientas, 3 íconos de herramientas parecidos, tenis para «Turbo», letrero de obra para «partida en curso», estrella para «reglas», dado para «color original», bola de cristal para «Cargar bola», 🔢/📊 para estadísticas, resorte/yoyo, casita en avisos para papás, flecha de girar para «Normal», rombo, cubeta para sustancias y balde). Roger decide cuáles cambiar.
- ✅ **Hecho: mejorar o cambiar los íconos de todo el juego** (Roger marcó ~88 en las hojas numeradas del 7 dic). Se hace en 4 rondas: **ronda 1 (hojas 1 y 2) hecha en v295**: estadísticas con 📊; juego en línea apagado (mundo con rayita), «usa un apodo» (etiqueta), privacidad y avisos para papás (escudo con corazón; el candado se queda para puertas y cofres); repetir y girar con las puntas arregladas; cerrar manguera; reglas «Antes de jugar en línea» (libreta con palomitas; la estrella se queda para Calificar); peluche saludando; regar (regadera); destellos del aplauso; volver a lo normal (flechita de regresar con gotita: foto y color original del taller); ordenar (barritas); subir a la superficie, telesquí, tirolesa y trineo con su propio dibujo; soltar (mano que suelta una pelotita); impulsarse (columpio meciéndose); mascota-objeto «solo cargar» (perrito con la pelota) y «lanzar y regresa» (flecha arreglada); escondidas (frijolito tapándose los ojos); armar por pasos (escalones 1-2-3); elevador; ¡agárrate fuerte! (manita en la cuerda). Textos más suaves: «Lanzar flecha», «Encender el cañón», «Usar el palo» (los botones solo muestran el dibujo; el texto es para elegir el ícono y para lectores de pantalla). **Ronda 2 (hoja 3) hecha en v295**: sustancias con frasco 🧪 (la cubeta se queda para el balde y la arena); manguera enrollada; trampolín propio 🤸 (el resorte se queda para el juguete); trompo 🌪 (el remolino se queda para el tubo de la ola); laberinto 🧭; pescar con caña 🎣 (la ola se queda para las olas); pogo 🦘 (el globo se queda para los globos); cerrar paraguas 🌂; bota saltarina con resortes; gecko con ojitos saltones; mochila cohete y escoba con contornos arreglados; color de cabello con mechones de colores; Turbo con rayo ⚡ (el tenis se queda para Zapatos); gorra con banda y visera hacia un lado; volver a editar con lápiz ✏️; ¡Cofre abierto! con cofre de monedas 🗝 (la caja de herramientas se queda para Herramientas). **Ronda 3 (hoja 4) hecha en v295**: «Hay una partida en curso» con reloj de arena ⏳ (el letrero de obra ya no se usa); tamaños de criaturas y objetos con ojitos y una silueta punteada del tamaño normal para comparar, y flechitas hacia adentro (chico) o hacia afuera (grande); brinca (criatura en el aire con su sombrita); espacio/aurora (cielo redondo con planeta y aurora); cohete arreglado; volcán con lava y humo; flor, brote (con montoncito de tierra), ballena y tortuga (con ojito saltón) y concha mejorados. La montaña rusa se cambió por tres dibujos: minijuego de la Banda 🛤 (piso que corre con muro), piezas que se mueven del Modo libre 🎢 (sube y baja) y botones de tobogán/resbaladilla (resbaladilla con escalera). La huellita se queda para las criaturas y «Montar el camello» tiene su propio camello. **Ronda 4 (hojas 5 y 6) hecha en v295**: la bola de nieve tiene dos dibujos, «Hacer bola» 🌨 (manitas con guantes) y «Lanzar bola» 🌬 (bola volando); el copo se queda para la Isla Invierno. Las motos de agua tienen su propio dibujo 🛥 (tienda, botón para subirte y avisos) y la lancha 🚤 se queda para la lancha. Avión: avioneta vista desde arriba, sin hélice. Manopla: guante abierto de una sola pieza (pulgar unido a la mano, red de tiras curva por arriba, cordones azules). Bate con mango delgado y pelota. «Cargar bola» de sustancias: pelota con gotita (antes bola de cristal). Azul marino del minijuego de pintar: círculo como los demás colores (antes rombo). Mejorados: fuente, balón, bumerán, voleibol (arreglado), piñata de picos, bolos, patineta, tabla de surf, llanta, camioneta, naranja, plátano (racimo), lechuga, maíz, calabaza, ostra, chocolate, dona, helado y cubiertos. **Las 4 rondas de íconos están hechas.**
- **Mejorar los modelos de los peluchitos que atienden y de los animales, uno por uno** (como se hizo con Gavin, Tortu, el Topo y Fresita en v295). Orden de las hojas con fotos del 7 dic (Roger eligió ir en orden, empezando por el #1). **Hechos: #1 Tortu, #2 Topo, #3 Fresita, #5 Tucán, #6 Cubito de gomita, #7 Michi galáctico (ya están todos los que atienden), #8 conejito, #9 osito, #10 cerdito, #11 gatito, #12 ovejita; #4 Gavin se salta (ya se hizo bonito al crearlo).** Del #13 al #68 se hizo un **lote** con fotos y propuestas (7 dic); como Roger vio pocos cambios, se revisaron uno por uno y se están **rehaciendo por rondas de 4** con fotos de antes y ahora: **ronda 1** liebre, pez payaso (rayas limpias con orilla negra), pez linterna y calamar (ya no parece mano); **ronda 2** venado (cuello liso de una pieza, manchitas pegadas al lomo), serpiente, escorpión, caballito de mar (liso, colita enroscada) y pez linterna con **boquita cerrada**, quijada del mismo color que su cuerpo (sube y baja despacito, como si respirara) y colmillitos de punta redondita. **Ronda 3:** unicornio (cola de arcoíris de una pieza y cuerno torcido con rayitas doradas), dragoncito (alas de murciélago con huesitos; 2 dibujos más por cuadro cuando lo traes), caracol (espiral pegadita a la concha) y ballena (de una sola pieza). **Ronda 4:** patito de la isla (pico de una pieza, alitas planas), gatito de la isla y gatito mascota (rayitas pegadas al cuerpo), ardilla (cola en S de una pieza con la puntita clara) y camello (cuello de una pieza, patas lisas). **Ronda 5:** lagartija (manchitas pegadas al lomo, colita redonda), halcón y tucán de la selva (alas de pájaro de verdad, anchas y con plumitas) y delfín (aleta curva con punta). **Ronda 6:** cangrejo (patas gorditas dobladas con rodillita), pececito (forma de pez y dos rayitas marcadas), koala (pelito blanco dentro de la oreja) y hámster (cachetes chicos del color del cuerpo). **Ronda 7:** estrellita acolchada como cojín (puntas gorditas y redonditas) y sin mejillas rosas (Roger, 7 dic). **Con esto quedan hechos todos los animales de la lista del reporte.**
  - **v313: método nuevo, uno por uno (Roger, 16 dic 2026):** Roger pide a una IA de imágenes una **hoja de referencia** y yo hago que el modelo coincida con ella (herramientas en `herramientas/modelos/`, ver su LEEME). Lista de los 40 animales sueltos (en este orden): isla 1 conejito ✅ · 2 osito ✅ · 3 cerdito ✅ · 4 gatito ✅ · 5 ovejita ✅ · 6 patito ✅ · 7 osito de gomita ✅ (con la piel del osito) · 8 gaviota ✅ · 9 Cuco ✅; bosque 10 venado ✅ · 11 conejo ✅ · 12 ardilla ✅ · 13 búho ✅; meseta 14 peluchito hongo ✅; desierto 15 camello ✅ · 16 fénec ✅ · 17 liebre ✅ · 18 lagartija ✅ · 19 serpiente ✅ · 20 escorpión ✅ · 21 tortuguita ✅ · 22 halcón ✅; islas 23 tucán ✅ · 24 monito ✅ · 25 ranita ✅ · 26 pingüino ✅ (islas terminadas); mar 27 delfín ✅ · 28 ballena ✅ · 29 tortuga marina ✅ · 30 pez volador ✅ · 31 sardinas ✅ · 32 mantarraya ✅ · 33 medusa ✅ · 34 calamar ✅ · 35 pulpo ✅ · 36 caballito de mar ✅ · 37 cangrejo ✅ · 38 pez payaso ✅ · 39 pececito ✅ · 40 pez linterna ✅ · 41 pez de la lucecita ✅ (se nos había pasado: Roger se dio cuenta). **¡Todos los animalitos listos!** **Revisión a fondo (18 dic, Roger se acordó de la serpiente de gomita):** faltaban 6 criaturas de la isla que el juego arma en otras partes: 42 serpiente de gomita ✅ (plaza del castillo y adentro: una sola piel lisa de gomita brillante con la cabeza ancha, el cuerpo que se adelgaza hasta la colita y bandas de orillas derechitas con los colores de cada serpiente; ojitos saltones arriba de la cabeza y sin boca; con huesitos cada 12 cm que siguen el camino de la cabeza, así el cuerpo hace ondas en S y la piel se estira sin despegarse; 4,032 triángulos, antes ~6,500 de bolitas) · 43 pájaros en bandada ✅ (V de día: pajarito de peluche azul con cabeza grande, pancita blanca, pico cerrado, colita en abanico y patitas recogidas; ojitos saltones en la misma pieza y sin boca; las alas con plumitas en la punta aletean desde el hombro con la puntita atrasada, a ratos planean, y la colita sube y baja; los 14 se siguen dibujando de un jalón) · 44 mariposas ✅ (en las flores: cuerpo ciruela con cabeza redonda que mira al frente, pechito y colita en segmentos, antenas con bolita bien unidas a la cabeza (Roger) y ojitos saltones, sin boca; alas acolchaditas pero delgadas, las dos a la misma altura en el cuerpo (Roger), con su manchita redonda solo arriba; cada una con su color; aletean desde el cuerpo con la orilla un poco atrasada y las antenas se mecen); y 3 que ya usan modelos nuevos sin hoja: la **mamá pata y sus 5 patitos del Lago de los patitos** (el patito nuevo, con huesitos: patalean y a veces aletean), las **gaviotas de las olas grandes** (la gaviota nueva volando) y los **peces que brincan** del agua (el pececito nuevo en naranja, azul o rosa) ✅. Fuera de la isla: las mascotas ✅, las criaturas de las lunas ✅ y los **122 peces de la pesca ✅ (v315, 21 dic: sin hojas de IA, con código)**: cada especie tiene su propia forma (alargado, redondito alto, cabezón, veloz, tiburón, globito, anguila…), sus aletas acolchaditas y su dibujo (pancita, rayas, manchitas) pintado en su telita; los que ya tenían modelo nuevo en el mar (pulpo, calamar, cangrejo, caballito, medusa, mantarraya, delfín, ballena, sardina, pez payaso, volador y linterna) usan esa misma piel con los colores de su especie; ojitos saltones de siempre y sin boca. El libro de Tortu, el balde y el inventario muestran su foto de verdad (los que faltan, la silueta con «?»). Se ven también en el mostrador de Tortu y en la hielera de Gavin. **Criaturas de los planetas ✅ (v315, 21 dic):** las que el juego inventa en cada planeta ya son de una sola piel suave (brazos, piernas, orejas, antenas, colita, alas y tentáculos nacen del cuerpo y se doblan con huesitos; solo las manitas, los pies y las puntas llevan el segundo color): frijol, bola, alto, aplanado, cubo, estrella, gusano, medusa y pájaro, con patitas, bracitos, pancita y dibujo propio (puntos, rayas, manchas, lomo o liso), orejas, antenas, cuernos, colita o cresta, de 1 a 4 ojitos saltones y sin boca. Cada material se distingue: pelo de peluche, gomita transparente, metal con remaches, galleta con chispas, glaseado que escurre, caramelo de rayas, lava con grietas que brillan, cristal, piedra, chocolate y malvavisco. Hay de 12 a 40 por planeta (antes de 1 a 28) y las chiquitas andan en familia. **Te acompañan:** cuando un grupo queda a más de 200 metros reaparece cerca, a veces adelante de ti (chiquito a lo lejos) y a veces atrás, y sale distinto: otra especie de ese planeta, otros tamaños (con crías) y otra cantidad (idea de Roger). **Catálogo de piezas (21 dic, con Roger):** cabeza (orejas normales, caídas, de osito o de murciélago; antenas, una sola que brilla o en espiral; cuernos, de borrego, uno solo o de venado; brote, copete, sombrero de hongo), espalda (alitas, picos, caparazón, aleta, joroba, flores o cristales, cresta), cola (bolita, ardilla, larga, castor, pez, espiral, estrella que brilla), brazos (largos, aletitas, cuatro, pinzas o sin), pies (de ave, de pato, con deditos o uno solo), ojos en palitos, cachetes, melena y lunares que brillan; y cuerpos de dinosaurio, fantasmita, honguito, dona, pera, caracol, dos bolitas y huevo con cascarón. El libro de planetas muestra su foto. Los juguetes (premios de la Pesca de peluches, montables del parque, carrusel) se quedan así.
    - **Receta para cada animal (16 dic 2026):** 1) Roger pide la **hoja de 6 vistas** a la IA de imágenes con la plantilla de abajo, adjuntando la hoja de 6 vistas del modelo de hoy que le mando (solo cambia la parte del diseño). 2) Hace el **mapa de partes** con su prompt (abajo): la misma hoja con cada parte pintada de un color plano (los mismos colores del conejito; si el animal tiene partes nuevas, como hocico, cuernos o alas, se les pone un color nuevo). 3) Me manda las dos hojas. 4) Yo acomodo los huesitos hasta que cada parte coincida con su color y les pongo **una sola piel suave** encima, con los colores pintados. 5) Le mando **fotos de antes y ahora** junto a la referencia, **la hoja con la orilla de la referencia en rojo encima del modelo y el % de cada vista** (qué tan exacto quedó; Roger, 16 dic); si tiene rayitas o manchitas, otra hoja con las del mapa en rojo encima y su %; y fotos **de cerca** de las partes difíciles. 6) **Ajustes:** si una parte sale rara (como la oreja doblada del conejito), se hace a mano a partir de otra parte, en espejo y con su doblez. La IA a veces dibuja una parte distinta en cada vista (por ejemplo, las orejas acostadas desde arriba): esa vista no se usa para esa parte. Las **orillas entre colores** se enderezan siempre (que no se vean manchadas ni en zigzag; Roger, 17 dic). Las **rayitas y manchitas se dibujan a propósito** (cuántas, dónde y de qué tamaño sale del mapa), no se proyectan de la foto (Roger, 17 dic). 7) **Pruebas**, se anota en la guía y se guarda en el borrador; se publica junto con lo demás. (Los pasos técnicos están en `herramientas/modelos/LEEME.md`.)
    - **Prompt de la hoja de 6 vistas (plantilla, 16 dic 2026):** se adjunta la hoja de 6 vistas del modelo de hoy (la saco yo, con fondo verde y vistas rectas). Con el prompt del conejito («úsala solo como estilo») la IA **copiaba el modelo viejo**, así que ahora tiene 3 partes y solo cambia la del medio:
      1. **No copiar el modelo viejo** (igual para todos, cambiando el animal y sus colores): «The attached image shows an old, very simple 3D game model of a [teddy bear] made of basic spheres. Do NOT copy it: do not reuse its shapes, proportions, pose or lighting. Keep only its colors ([warm brown felt with light tan details]) and its big googly eyes.»
      2. **El diseño nuevo** (lo único que cambia con cada animal: postura, forma, colores y detalles; siempre «no mouth»; **excepción:** el pez de la lucecita conserva su boquita cerrada con sus colmillitos, como pidió Roger el 18 dic). Ejemplo del osito: «Design a brand new, much more appealing plush teddy bear toy for a children's 3D game, standing upright on two short chubby legs. Big round head with soft chubby cheeks, round ears with a light tan inside, a light tan muzzle that sticks out a little with a small dark brown oval nose, no mouth. Soft pear-shaped body with a big light tan belly patch with a stitched seam down the middle, short rounded arms with light tan paw pads, short legs with big oval feet and light tan pads on the soles, a small round tail. Visible stitching seams like a real handmade plush (one seam down the middle of the head), soft fuzzy felt texture. Simple rounded chunky shapes with few small details.» (El conejito: «a cute plush bunny toy… standing on all four legs like a real rabbit (quadruped, not standing upright). White soft felt with visible stitching, long ears with pink inside, small round fluffy white tail, tiny pink triangle nose, big googly eyes, no mouth.»)
      3. **Las 6 vistas** (siempre igual, cambiando solo el animal): «Show the same [teddy bear] in 6 separate views arranged in a 3x2 grid. Top row: front view, back view, right side profile. Bottom row: left side profile, top view (looking straight down, with the nose pointing up in the image) and bottom view (looking straight up). Every view must be perfectly straight-on orthographic, with no perspective and no tilt: the front view looks exactly from the front, the side profiles exactly from the side, the top view exactly from above and the bottom view exactly from below. Same scale and size in every view. Solid flat chroma key green background (#00FF00) behind every view, with no shadows, no gradients, no floor and no text or labels. Even, flat lighting.»
      - **Si aun así la copia:** (a) mandar el prompt **sin adjuntar** la imagen (el texto ya dice los colores), o (b) **dos pasos**: primero «Make one picture of a brand new…» (solo la parte 2, en pose de tres cuartos y fondo blanco) hasta que guste un diseño, y luego la hoja de 6 vistas **adjuntando esa imagen** (ahí sí conviene que la copie).
      - Las ideas del **fondo verde**, de las **vistas rectas** y del conejito **en 4 patas** fueron de Roger.
    - **Prompt del mapa de partes** (se adjunta la hoja de 6 vistas **nueva** que dio la IA; aquí sí debe copiarla igualita): «Use the attached image. Redraw exactly the same 6 views, with exactly the same shapes, sizes and positions, but paint every body part as one flat solid color, with no shading, no texture, no outlines and no stitching. Keep the solid green background (#00FF00). Colors: head red (#FF0000), ears magenta (#FF00FF), inside of the ears white (#FFFFFF), eyes black (#000000), nose pink (#FF80C0), muzzle light blue (#80C0FF), belly patch orange (#FF8000), body blue (#0000FF), arms yellow (#FFFF00), legs purple (#8000FF), feet cyan (#00FFFF), paw pads brown (#804000), tail gray (#808080).» Para un animal en 4 patas: «front legs yellow, haunches purple, hind feet cyan». **Cada parte que no tenga el conejito lleva un color nuevo** que no se parezca a los demás (el **hocico** del osito: azul clarito #80C0FF); si una parte no existe (el conejito no tiene hocico), se quita de la lista. Si los cachetes salen de otro color, está bien que queden rojos como la cabeza; si algo queda sin pintar o con sombras, se le pide a la IA que lo repinte de un solo color plano.
    - **Mapa de partes (idea de Roger, 16 dic):** además de la hoja de referencia, Roger hace **la misma hoja con cada parte pintada de un color plano**, para que el modelo sepa dónde empieza y termina cada parte (no solo la silueta). Colores que usa el conejito: fondo verde, cabeza rojo, oreja magenta, interior de la oreja blanco, ojos negro, nariz rosa, pecho naranja, cuerpo azul, patas de adelante amarillo, ancas morado, patas de atrás cian, plantitas café y cola gris. Y el modelo queda **liso, de una sola pieza**: las bolitas son solo los «huesos» por dentro y la tela se estira encima (Roger).
    - **#1 conejito (v313):** ahora en **4 patitas** (sentadito), hecho con el **mapa de partes**: 19 huesos (bolitas) acomodados solos para que cada parte coincida con su color en las 6 vistas, y encima **una sola piel suave** (ya no se ven bolitas pegadas). Cabeza grande con cachetitos, pechito un poco más claro, ancas, patitas de adelante y de atrás con **plantitas rosas**, colita de pompón casi blanca, una oreja derecha y la otra con la **puntita doblada**: es la misma oreja en espejo, con un doblez suave hacia adelante como tela (antes se veía arrugada; Roger, 16 dic). Las orejas son delgaditas, con el frente hundido y un óvalo rosa parejito. Naricita de triángulo y **costura al centro**. Sin boca, como siempre. Mismos 4 colores. **Más ligero: 1 dibujo por conejito (antes 5) y 3,700 triángulos (antes 9,900).** Los huesos quedaron guardados en `herramientas/modelos/conejo_huesos.json` para animar sus patitas y orejas más adelante.
    - **#2 osito (v313):** parado en 2 patitas, hecho con la hoja nueva de la IA y su **mapa de partes** (el hocico es el color nuevo, azul clarito). 12 huesos por parte (cabeza, cachetes, hocico, orejitas, cuerpo, cadera, pancita, bracitos, manitas, piernas, pies y colita) y **una sola piel suave** encima: café con el hocico, la pancita, adentro de las orejitas, las almohaditas de las manos y las plantas del color clarito, naricita oscura y **costura al centro** de la cabeza, el hocico, la pancita y la espalda. Sin boca. Mismos 4 colores. Coincide con la referencia: frente 97 %, atrás 97 %, perfiles 93–94 %, arriba y abajo 90 %. **1 dibujo por osito (antes 4) y 4,200 triángulos (antes 9,200).** En el mapa, Roger vio que en la vista de arriba la IA pintó las patitas de cian en lugar de morado: se corrige al leerlo.
    - **Osito de gomita (#7, v313):** por ahora usa **la misma piel del osito**, pero de gomita (brillante y medio transparente, sin costuras ni naricita; idea de Roger, 16 dic): el cuerpo de un color y la cabeza, el hocico, la pancita, adentro de las orejitas y las almohaditas del otro, como antes (sus 12 combinaciones de siempre; la cabeza del segundo color la pidió Roger). Ya no se ven bolitas encimadas por dentro y se dibuja en 1 (antes 2). Si después se quiere una forma más de gomita, al llegar al #7 se le hace su hoja y su mapa.
    - **#3 cerdito (v313):** en 4 patitas, con la hoja nueva de la IA y su mapa de partes (Roger lo revisó y salió sin fallos). **Una sola piel suave**: rosa, con la carita de enfrente del hocico, adentro de las orejitas y las pezuñas de rosa fuerte (el contorno del hocico, rosa claro como en la referencia; Roger); el hocico es un **cilindrito redondeado** que sale de la cara con las **2 naricitas** en su frente; **colita de resorte** de una sola pieza (como la de antes, del tamaño de la referencia) y costura al centro de la cabeza y la espalda. Sin boca. Mismos 2 colores. **1 dibujo por cerdito (antes 4)**, casi los mismos triángulos (4,500). **Orejitas dobladas** (Roger, 16 dic): flapitas delgadas que salen hacia afuera desde el lado de la cabeza y se doblan hacia abajo cerca de la punta, con su rosa adentro (como en la referencia). Coincide: frente 91 %, atrás 92 %, perfiles 92 %, arriba 90 %, abajo 89 %.
    - **#4 gatito (v313):** en 4 patitas, con la hoja nueva de la IA y su mapa (Roger lo revisó; las rayitas van en café en el mapa). **Una sola piel suave**: naranja, con el hocico, el pechito y la **pancita blancos** (lo blanco de la pancita se leyó de la foto porque el mapa solo pintó el pechito), adentro de las orejitas rosa y **rayitas** de un tono más oscuro (en la frente, los cachetes, el lomo y la colita, como trazos limpios). **Colita en S** de la misma piel, naricita rosa y **bigotes** aparte, costura al centro. Sin boca (la IA le dibujó una boquita: no se pone). Mismos 4 colores: el gris y el negro quedan como gatitos de esmoquin (pechito y pancita blancos). **Segunda vuelta (Roger):** orejitas de triangulito con la punta redondita y hundidas por dentro (con su rosa en el hueco), rayitas más limpias, **rayitas en las patitas**, y los ojitos y el hocico bien pegados a la cabeza (desde abajo se veían raros). Coincide: frente 93 %, atrás 93 %, perfiles 88–89 %, arriba 85 %, abajo 83 %. **1 dibujo por gatito (antes 6)** y 6,600 triángulos (antes 5,600: las rayitas limpias necesitan más detalle).
    - **Rayitas del gatito sin cortes (v313, 17 dic; las vio Roger):** las rayitas del lomo cruzan la espalda de lado a lado y todas se afinan en las puntas en lugar de cortarse de golpe; también se quitó un piquito que salía detrás de la pata de atrás.
    - **Patitas y colita del gatito (v313, 17 dic; las vio Roger):** una patita de atrás se veía más corta (los pies de atrás flotaban y un lado quedó distinto): ahora los 4 pies tocan el piso y la piel es igualita de los dos lados (en espejo). La colita es más larga y termina en bolita redonda. Coincide: frente 94 %, atrás 93 %, perfiles 91–92 %, arriba 93 %, abajo 87 %. 7,100 triángulos.
    - **Rayitas del gatito como la referencia (v313, 17 dic; Roger vio que eran diferentes):** las rayitas se dibujan a propósito, como tiras de fieltro, en el número y lugar de la referencia: 3 por arriba de la cabeza (de la frente a la nuca), 2 en cada cachete, 3 bandas en el lomo que cruzan la espalda, una curvita en cada cadera, 2 en cada patita y 3 en la colita (solo por arriba). Pancita blanca más grande (óvalo desde abajo y franjita de lado). Orillas limpias sin que suban los triángulos (7,174; antes 7,150). Coinciden con las rayitas del mapa: antes 66 %, ahora 79 % (de atrás 31 → 77 %). También se arregló cómo se acomodaban las vistas de arriba y abajo (estaban corridas).
    - **#5 ovejita (v313; 17 dic):** en 4 patitas, con la hoja nueva de la IA y su mapa (el copetito de lana con un color nuevo). **Una sola piel suave** con la **lana de bolitas como nube** (las bolitas son parte de la misma piel, igual de los dos lados), la carita, el hocico, las orejitas ovaladas y las patitas del segundo color, y las **pezuñas y la naricita más oscuras**. Patitas como cilindritos de fieltro con la pezuña un poquito más ancha, que entran bien adentro de la lana angostándose (antes se veían como cortadas, sobre todo las de atrás; Roger), colita de bolita redonda, ojitos saltones bien puestos y costura al centro de la carita. Sin boca. Mismos 2 colores (blanca con cara gris y crema con cara café). Coincide: frente 91 %, atrás 91 %, perfiles 92 %, arriba 85 %, abajo 83 % (antes 75/75/68/84/83). **1 dibujo por ovejita (antes 2)** y 5,836 triángulos (antes 4,576).
    - **#6 patito (v313; 17 dic):** las mamás y los bebés del lago. **Una sola piel suave** amarilla (o crema) con cabeza grande, alitas ovaladas, **colita en piquito** y **copetito de 3 plumitas en abanico**; el pico, las piernitas (a la mitad del cuerpo, no muy adelante; Roger) y las **patas palmeadas con 3 deditos en abanico** en naranja. Ojitos saltones grandes y costura al centro de la cabeza y del cuerpo. Como ahora tiene patitas, en el lago se hunde un poquito más para que la pancita quede en el agua como antes. Coincide: frente 92 %, atrás 92 %, perfiles 91 %, arriba 86 %, abajo 90 % (antes 68/70/53/87/85). **1 dibujo por patito (antes 2)** y 4,126 triángulos (antes 2,112).
    - **#8 gaviota (v313; 17 dic):** las de la isla (75 caminando por las playas y 75 volando; la de las olas grandes es otra). Hoja paradita + **hoja volando** (alas abiertas) + mapa. **3 pieles ligeras** de una sola pieza con su color por punto y **ojitos saltones** (con orillita gris para que no se pierdan en la cabeza blanca): la que **camina** (alas dobladas pegadas, colita de 3 plumitas, patitas largas con patas palmeadas), la que **vuela** (patitas recogidas) y el **ala abierta** que aletea desde el hombro. Tela de fieltro como los demás animalitos (antes usaba la textura de plumas). Ahora gira desde las patitas (ya no se echa para atrás) y se agacha a picotear. Se arman durante la carga (si no, al llegar al mar se preparaba su tela y daba un tironcito: lo cachó la prueba de rendimiento). Coincide: frente 94 %, atrás 94 %, perfiles 91 %, arriba 86 %, abajo 86 % (antes 47/46/39/78/78). Siguen siendo 4 dibujos para todas; 2,360 triángulos la que camina y 2,130 + 2 alas de 384 la que vuela (con menos la cabeza salía picuda).
    - **#9 Cuco (v313; 17 dic):** con su hoja de 6 vistas y su mapa de partes (Roger vio que las garritas del mapa salían redonditas y juntas, así que las garritas salen de la foto). Caparazón, panza y piel **suavecitos**, con la forma de la referencia. El caparazón es más alto y tiene la orilla volada con su orillita amarilla. La panza es cosida y se ve de frente y de lado. El cuello es gordito y sale de abajo de la orilla, la cabeza es más grande, las patas son gorditas con 3 garritas claritas cada una y la colita es de conito. **Conserva sus texturas de IA** (caparazón, piel con la mancha roja y panza: la misma del disfraz de Tortu), **sus ojitos que parpadean** y **su sonrisa** (ahora un hilito cosido con las puntas hacia arriba y 2 naricitas, como la foto). La nariz y los pies van lisitos (sin el remolino de rayitas). Funciona igual con «Peluche» y con «Peluche mejorado». La piel es **una sola pieza que se dobla con huesos**: el cuello se dobla al salir del caparazón y en la nuca, las patas en la cadera y la colita se menea de lado. El mini Cuco de la pecera es el mismo modelo. Coincide: frente 97 %, atrás 97 %, perfiles 95 %, arriba 93 %, abajo 93 % (antes 89/89/89/89/93/93). **9 dibujos (antes 21)** y ~9,900 triángulos (antes ~5,900). Los asientos siguen la tela del caparazón nuevo y en el agua flota con la orilla a la misma altura que antes.
    - **Patas, uñas, orilla, panza y colita de Cuco (v313, 17 dic; las revisó Roger en los dos estilos):** patas más lisitas con el **pie acolchado y 3 deditos** al frente, cada uno con su **uña redondita** (media bolita clarita) en la orilla del pie (antes eran picos largos hacia los lados), y menos rayitas en las patas (como la referencia). La **orilla del caparazón** ahora es verde (las placas de la orilla bajan por el borde) con solo un **cordoncito amarillo** abajo (antes era una franja amarilla gruesa y rayada). La **panza** ya no se estira por los lados: las costuras suben derechitas. Adelante ya no sale como lengüita plana: es redondita y a los lados del cuello sube hasta la orilla. La **colita** es más gordita y su base se mete bajo la orilla (antes salía suelta y plana). La panza en «Peluche mejorado» se queda dorada (Roger). Coincide: frente 98 %, atrás 98 %, perfiles 96–97 %, arriba 93 %, abajo 93 %. Siguen 9 dibujos, ~11,700 triángulos.
    - **#10 venado (v313; 17 dic):** el cervatillo del bosque, con su hoja de 6 vistas y su mapa (dos colores nuevos: **cuernitos** verde olivo y **manchitas** azul marino). **Una sola piel suave**: caramelo, con el hocico, el pechito y la pancita crema, **manchitas crema** en hileras por el lomo (dibujadas a propósito, una por cada manchita del mapa), **cuernitos de fieltro** con su ramita (salen del dibujo del mapa de frente), orejas grandes como cucharita con su rosita, **patas largas y delgaditas** (la de atrás dobla en el corvejón) con **pezuñas** café redonditas, colita blanca por abajo y costura al centro de la cabeza y el lomo. Sin boca. Los **ojitos saltones van a los lados de la cabeza** (del mapa visto de lado), mirando de lado y un poco al frente: al principio uno se acomodaba junto a la nariz (Roger lo vio; era un triangulito sin área que confundía al juego al buscar la tela). Se junta como los demás animalitos del bosque (misma tela). Coincide: frente 91 %, atrás 91 %, perfiles 88 %, arriba 90 %, abajo 87 % (antes 64/65/72/72/69/71). ~9,700 triángulos (antes ~10,400).
    - **#11 conejo del bosque (v313; 17 dic):** con su hoja de 6 vistas y su mapa (las almohaditas de los pies, café, ya venían en la lista de colores). **Una sola piel suave** gris café con **cachetes esponjaditos**, hocico angostito, pechito y pancita crema, **orejas largas y planitas** con su rosita (giradas en diagonal: lo rosita se ve de frente y de lado, como la foto), **naricita rosa** que asoma del hocico, patitas de adelante derechitas con su manita, ancas gorditas con pies largos y **almohaditas rosas** debajo (del mapa visto desde abajo), **colita de pompón** blanca y costura de la coronilla por el lomo (no por la carita). Sin boca. Ojitos saltones grandes (con su blanco, como la foto) a los lados de la cabeza y un poco al frente. Coincide: frente 95 %, atrás 95 %, perfiles 93 %, arriba 85 %, abajo 85 % (antes 63/62/65/65/88/83). 6,242 triángulos (antes 4,032), 1 dibujo.
    - **#12 ardilla (v313; 17 dic):** con su hoja de 6 vistas y su mapa (la **puntita de la cola** en azul marino y la **bellota** en verde olivo, colores que ya existían). La IA dibujó de frente y de atrás las plantas de los pies hacia adelante, pero de lado y de abajo planas sobre el piso: Roger escogió **sentadita con los pies planos**. **Una sola piel suave** naranja café con cachetes, **orejitas en pico** con lo de adentro crema y un **mechoncito de 3 piquitos**, hocico y pancita crema (también detrás de la bellota), naricita café oscuro, **plantas crema**, **cola grande en S** que sale del dibujo de lado (gordita y esponjada, con la **puntita crema** cortada parejita como anillo) y una **bellota con su gorrito** y su palito en las manitas. Costura al centro de la frente, la cabeza y el lomo. Sin boca. Ojitos saltones grandes a los lados y un poco al frente. Un poco más grande que la de antes. Coincide: frente 70 %, atrás 88 %, perfiles 84 %, arriba 82 %, abajo 73 % (antes 40/47/47/47/57/57); de frente baja porque la IA puso la cola de un lado. 5,682 triángulos (antes 3,534), 1 dibujo.
    - **#13 búho (v313; 17 dic):** con su hoja de 6 vistas y su mapa (el **círculo de la carita** en verde azulado, las **plumitas en V** en azul marino y el **piquito** en rosa, colores que ya existían). Paradito con las alas dobladas, como en las ramas. **Una sola piel suave** café con **cabeza grande pegadita al cuerpo** (sin cuello, con un pliegue suave como las dos piezas de fieltro), **orejitas en pico**, **carita crema en forma de corazón** (del mapa), **piquito naranja en gancho**, **pancita crema** que llega hasta la carita con **5 plumitas en V cosidas** (una por cada V del mapa de frente), **alas** café más oscuro, planitas y pegadas a los lados, **patitas naranjas con 3 deditos** y **cola de abanico** cortita con 3 plumitas. Costura al centro de la frente, la cabeza y el lomo. Sin boca ni cejitas. Ojitos saltones grandes en la carita (de día los sigue escondiendo porque duerme). Coincide: frente 87 %, atrás 86 %, perfiles 92 %, arriba 86 %, abajo 84 % (antes 74/75/65/66/73/73). 6,068 triángulos (antes 7,875), 1 dibujo. **Con esto quedan los 4 animalitos del bosque.**
    - **#14 peluchito hongo (v313; 17 dic):** con su hoja de 6 vistas y su mapa (los **puntitos** en azul marino, las **laminitas** de abajo del sombrero en azul clarito y los **cachetitos** en rosa). **Ya sin boquita** (Roger, por la regla de los animalitos). Como el juego lo mueve en partes para sus trucos, son **3 piezas suaves que encajan**: el **cuerpo** (huevo crema con patitas, cachetitos rosas, costura al centro y el bracito izquierdo), el **sombrero** (domo redondo que sale de girar la silueta del mapa, con **13 puntitos de fieltro** dibujados a propósito, **laminitas crema** por abajo con su orillita de color y **costuras en cruz**; va blanco porque el juego lo sigue pintando del color de cada hongo) y el **bracito derecho** que saluda. Siguen saludando (ahora el bracito sube hasta un poquito arriba del hombro, si no se metía al sombrero), escondiéndose bajo el sombrero y siguiéndote. Ojitos saltones grandes. Coincide: frente 91 %, atrás 91 %, perfiles 92 %, arriba 97 %, abajo 94 % (antes 81/80/83/82/91/95). Hecho ligerito porque en la meseta hay hasta 87: ~3,200 triángulos por hongo (antes ~1,100).
    - **#15 camello (v313; 17 dic):** con su hoja de 6 vistas y su mapa (el **cuello** en verde azulado, la **silla** en naranja y las **mantitas** en café). La IA le dibujó una sonrisita, pero sale **sin boca** (el mapa no la trae). En piezas suaves porque el juego mueve las patas y tú te sientas en la silla: el **cuerpo** (con joroba que llega hasta la silla, **cuello de una pieza** que sale del dibujo de lado, cabeza con **hocico clarito y naricitas**, orejitas, **pechito clarito** de frente, **colita con su borla** café y costura al centro), la **silla** (rosca roja delgadita con su **pancita amarilla** inflada arriba) con una **mantita azul** colgando lisita de cada lado, y **4 patas** suaves con su **pezuña** (la de adelante y la de atrás salen de juntar su silueta de frente o de atrás con la de lado, renglón por renglón; las de la izquierda son las de la derecha en espejo) que siguen caminando igual. La silla quedó a la misma altura de antes, así tu muñeco va sentado igual (lo revisa la prueba). Coincide: frente 95 %, atrás 96 %, perfiles 92 %, arriba y abajo 93 % (antes 91/91/89/89/97/97). 15,300 triángulos (antes 4,000), los mismos 5 dibujos; es uno solo en todo el juego.
    - **#16 fénec (v313; 17 dic):** con su hoja de 6 vistas y su mapa (la **puntita de la cola** en azul marino). **Una sola piel suave** color arena en 4 patitas: cabeza con **cachetes y hocico crema**, **orejotas en pico** con lo de adentro rosita (hoja delgada en diagonal con el frente hundido, como el conejo), **naricita negra**, **pechito crema**, patitas con sus **plantitas** y la **cola esponjada** que sale del dibujo de lado con la **puntita crema** cortada parejita. Costura al centro de la cabeza y el lomo. Sin boca. Ojitos saltones a los lados y un poco al frente (los animalitos del desierto ahora pueden decir hacia dónde miran sus ojitos). Coincide: frente 89 %, atrás 92 %, perfiles 88–89 %, arriba 81 %, abajo 78 % (antes 60/61/49/49/60/60; de frente la IA puso la cola de un lado, y arriba y abajo dibujó las orejas acostadas). 6,656 triángulos (antes 1,580), 1 dibujo.
    - **#17 liebre (v313; 17 dic):** con su hoja de 6 vistas y su mapa (las **puntitas de las orejas** en azul marino; a la IA le costó un poco más). **Una sola piel suave** café clarito, sentadita en 4 patas: cabeza con **cachetes y hocico crema**, **orejotas largas** en hoja delgada con lo de adentro crema y la **puntita café oscuro** (como una quinta parte de la oreja, como en la foto: el mapa la pintaba más larga), **naricita rosa** apenitas por delante del hocico, **pechito crema**, **patitas de adelante** delgadas y separadas con su **manita redonda** adelante, y **pies de atrás** largos y planitos por fuera (Roger vio las patitas fundidas: el ajuste ponía un pie largo en diagonal que llegaba hasta la manita, ahora los pies salen de la foto y las patitas de adelante se unen al cuerpo con poquito relleno), y la **colita de pompón blanca**. Costura al centro de la cabeza y el lomo. Sin boca. **Ojitos saltones grandes a media cabeza** y un poco al frente, mirando hacia adelante (Roger los vio mal: unos puntitos negros sueltos de las orejas en el mapa los subían y los echaban para atrás). Coincide: frente 93 %, atrás 94 %, perfiles 82 %, arriba 84 %, abajo 84 %. 6,898 triángulos (antes 4,820), 1 dibujo.
    - **#18 lagartija (v313; 17 dic):** la primera hoja salió como cocodrilo bebé y Roger pidió en el prompt una **lagartija de cuerpo alargado** (hocico cortito, sin escamas ni crestas). Como es verde, **la hoja de referencia va con fondo magenta** y el mapa con el verde de siempre (idea para los animalitos verdes). **Una sola piel suave**: cabeza redondita con **dos naricitas**, cuerpo largo y delgadito, **cola larga** que se afina hasta una puntita redonda, **4 patitas** que salen a los lados con **4 deditos redonditos** en cada pie (Roger los contó bien: yo había dicho 5). Roger vio las patitas raras, como dobladas sobre sí (salían de juntar las siluetas y parecían tablitas con dobleces): ahora cada una es un **tubito gordito** hombro → codo → muñeca (cadera → rodilla → tobillo atrás) con el doblez redondito, y una **manita plana** en el piso con sus **4 deditos separados**, todo acomodado con el mapa visto desde arriba. Verde con **pancita verde clarito** (la orilla va derechita a lo largo, así de frente no hace la curva que parecía sonrisa) y **9 manchitas verde oscuro** dibujadas a propósito (7 del lomo, del mapa visto desde arriba, y 2 de los lados). Costura al centro de la cabeza, el lomo y la cola. Sin boca. Ojitos saltones arriba a los lados de la cabeza, mirando hacia adelante. Del mismo largo que la de antes (un poco más alta). Coincide: frente 77 %, atrás 68 % (la IA la dibujó un poco desde arriba), perfiles 88 %, arriba 91 %, abajo 90 %. 10,418 triángulos (antes 4,548: las patitas llevan más para que los deditos salgan redonditos), 1 dibujo.
    - **#19 serpiente (v313; 17 dic):** con su hoja (fondo verde) y su mapa. **Una sola piel suave** acostada en **S** (sale de la vista de arriba) con la cabecita un poco levantada (de lado), naranja con **pancita crema** (orilla derechita), **9 rombos café con orillita crema** en el lomo (de lado se ven como triangulitos), dos naricitas y ojitos saltones grandes. Sin boca. De frente y de atrás la IA la dibujó enroscada, así que esas vistas casi no se usaron. **Lengüita nueva (idea de Roger):** pieza aparte rosa partida en dos puntitas: cada serpiente, a su ritmo (cada 2 a 5 segundos), la saca de abajo del hocico, **vibra** medio segundo y la mete (solo de cerca). Coincide: frente 76 %, atrás 74 %, perfiles 85–93 %, arriba 94 %, abajo 95 %. 9,793 triángulos (antes 2,004), 1 dibujo (más 1 cuando saca la lengüita).
    - **#20 escorpión (v313; 18 dic):** con su hoja (fondo verde, aguijón de gotita suave, nada feo) y su mapa. **Una sola piel suave**: cabeza redondita y cuerpo ovalado con **5 rayitas café oscuro** en el lomo, **pancita crema** (abajo de la cabeza del color del cuerpo, como la foto), **8 patitas gorditas** que suben un poquito hasta la rodilla y bajan al piso, **2 pinzas** un poquito abiertas y la **cola de bolitas infladas** (con un pliegue en cada costura) que se enrosca con su **aguijón de gotita**. Sin boca. Ojitos saltones arriba de la cabeza. Coincide: frente 80 %, atrás 82 %, perfiles 85 %, arriba 91 %, abajo 79 %. 11,344 triángulos (antes 8,140), 1 dibujo.
    - **#21 tortuguita del desierto (v313; 18 dic):** con su hoja y su mapa. **Una sola piel suave**: caparazón alto de **domo** café arena con **placas café oscuro** dibujadas a propósito (del mapa visto desde arriba, con su costura clarita entre ellas) y su **orillita**, **pancita crema**, cabeza redondita con **cuello cortito**, **4 patas de columnita** con **3 uñitas crema** (en el mapa eran café, en la foto crema) y colita. Roger vio las patas muy rectas y saliéndose por encima del caparazón: ahora salen de abajo de la orillita (metidas hacia adentro), se doblan un poquito como codito y tienen el pie más anchito y aplanado. **Sin sonrisita** (la foto la traía) ni boca. Del mismo tamaño que antes (la grande que choca contigo y no huye). Coincide: frente 93 %, atrás 93 %, perfiles 95 %, arriba 95 %, abajo 94 %. 14,608 triángulos (antes 9,664), 1 dibujo.
    - **#22 halcón (v313; 18 dic):** con su hoja **volando** (alas abiertas) y su mapa. De lado la IA dibujó las alas dobladas: ahí solo se usó el cuerpo. **Cuerpo de una sola piel suave**: cabeza blanca crema, **pico amarillo curvito y suave**, **babero con piquitos**, lomo café, **pancita café clarito** (como la foto, el mapa no la marcaba), **cola de abanico** delgadita con las puntitas oscuras y patitas recogidas. Sin boca. **Las alas van aparte** (aletean igual que antes, ahora girando en su raíz): planas y acolchaditas, café con la última fila de plumitas café oscuro. Roger vio una abertura en el cuello y en la raíz de las alas, y la orilla de color dispareja: ahora la **cabeza es su propia bolita redonda** unida suavecito al cuerpo (antes salía cuadradita con un escalón), el **ala entra bien al cuerpo** con la punta de adentro redondita, y los colores tienen **una sola orilla lisita** (toda la cabeza blanca, el babero pegadito con sus piquitos, la pancita con una línea derechita, sin manchitas sueltas). Coincide: frente 60 %, atrás 61 % (de frente la hoja trae las alas en V con plumitas colgando), perfiles 91 %, arriba 96 %, abajo 96 %. 8,462 triángulos el cuerpo (antes 984) y 2,888 cada ala, 3 dibujos (como antes). **Desierto terminado.**
    - **#23 tucán de las islas (v313; 18 dic):** con su hoja volando y su mapa (de lado la IA dibujó las alas dobladas otra vez). **Cuerpo de una sola piel suave**: cabeza redondita negra unida suavecito, **pico grandote curvito** naranja con la **puntita negra**, **babero amarillo** con su **rayita roja** abajo (el amarillo llega hasta el pico por abajo: si no, quedaba una rayita negra como boquita), cola redondita y **patitas grises** recogidas (en el mapa eran amarillas, en la foto grises). **Alas aparte** que aletean girando en su raíz. Sin boca. **Ligerito** porque son 25 en la isla: 3,954 triángulos el cuerpo y 960 cada ala (antes ~2,300 en total con las alas sencillas). Coincide: frente 71 %, atrás 72 %, perfiles 82 %, arriba 85 %, abajo 85 %. El Tucán del puesto (el que compra la fruta) no se tocó.
    - **#24 monito de las islas (v313; 18 dic):** con su hoja de 6 vistas y su mapa (la **carita** en verde azulado y las **manitas** en verde olivo, colores nuevos; Roger vio que lo cian de la vista de arriba son las puntitas de los pies). **Una sola piel suave** paradito en dos patitas: cabeza grande con la **carita de corazón** clarita, **hocico redondito** con sus **2 naricitas**, **orejitas redondas** con lo de adentro un clarito más oscuro, cuerpo de pera con la **pancita ovalada**, **bracitos largos** con su **manita**, piernitas cortas y **pies ovalados** de planta plana, y la **colita con su espiral**, derecha hacia atrás al centro (de atrás la IA la dibujó de lado; de lado y de arriba sale derecha). Costura al centro de la cabeza y la espalda. **Sin boca** (la IA le dibujó una sonrisita). La colita se subió un poquito para que su parte de abajo no se asomara entre los pies. De una sola pieza porque solo brinca y gira. Coincide: frente 91 %, atrás 90 %, perfiles 88 %, arriba 78 %, abajo 70 %. 6,460 triángulos (antes ~2,600, hecho de bolitas).
    - **#25 ranita de las islas (v313; 18 dic):** con su hoja de 6 vistas en **fondo magenta** (es verde) y su mapa (las **bolitas de los ojos** en azul clarito y las **manchitas** en azul marino). **Una sola piel suave** sentadita y redondita: cuerpo de una pieza con las **2 bolitas de los ojos** arriba (con sus **ojitos saltones**; antes eran bolitas blancas pintadas), **garganta y pancita** clarito (la orilla de arriba bien abajo de los ojos, para que no parezca boca), **patitas de adelante** con su **manita de 4 deditos**, **muslos doblados** con la espinilla acostada y las **patas palmeadas planitas de 4 deditos**, y **6 manchitas** verde oscuro en el lomo (cada una donde la pone el mapa). Costura al centro de la cabeza y el lomo. Sin boca. Del mismo ancho que la de antes (más alta porque es redondita, como la hoja). Coincide: frente 82 %, atrás 81 %, perfiles 88–89 %, arriba 90 %, abajo 93 %. 6,248 triángulos (antes ~3,000, hecha de bolitas).
    - **#26 pingüino de la Isla Invierno (v313; 18 dic):** con su hoja de 6 vistas y su mapa (el **pico en café** solo para separarlo; en el juego va naranja). **Cuerpo de una sola piel suave**: huevito negro sin cuello, **carita de corazón** y **pancita** blancas, **pico redondito** naranja, **colita** en punta y **patitas planas de 3 deditos** que salen un poco hacia adelante. **Aletas aparte**: una paleta plana suave que cuelga un poquito abierta (como de frente; desde arriba la IA las dibujó extendidas) y **aletea hacia afuera** girando en su hombro cuando te acercas (antes se iban hacia adentro). Con «Peluche mejorado» llevan sus plumitas de siempre (cuerpo y aletas). Costura de la frente a la colita. Sin boca. Coincide: frente 90 %, atrás 88 %, perfiles 95 %, arriba 90 %, abajo 93 %. 3,664 triángulos el cuerpo y 510 cada aleta. **Con esto las islas quedan terminadas.**
    - **#27 delfín del mar (v313; 18 dic):** con su hoja de 6 vistas y su mapa. **Una sola piel suave**, gordito y derechito: hocico corto, frente redondita, **aleta de arriba** curvita, **2 aletitas** que bajan hacia afuera desde el costado y la **cola con sus 2 aletas** planas y horizontales (de lado la IA la dibujó un poco torcida). La **pancita clarita** empieza atrás y abajo de los ojos y termina en puntita antes de la cola: el hocico va todo azul (si la pancita llegaba debajo del hocico, de frente hacía una medialuna como sonrisa). Costura en el lomo. Sin boca. Es el mismo delfín de la superficie (los que saltan), de abajo del agua y del tubo, con su ondita de la cola y su piel lisa en «Peluche mejorado». Del mismo largo que el de antes, pero más gordito, como la hoja. Coincide: frente 78 %, atrás 72 %, perfiles 78 %, arriba 84 %, abajo 83 %. 4,094 triángulos (antes ~1,000).
    - **#28 ballena del mar (v313; 18 dic):** con su hoja de 6 vistas y su mapa (de frente la IA pintó la pancita con la orilla recta debajo de los ojos: parecía una boca grandota). **Una sola piel suave**, gordita y derechita: **cabeza grande y redonda**, aletita de arriba atrás, **2 aletas largas** azules por arriba y **clarito por abajo** (como en la foto) y la cola con sus 2 aletas planas. La **pancita clarita** empieza abajo y atrás de los ojos y termina en puntita antes de la cola: el frente de la cabeza va todo azul. Sin rayitas en la panza (las de antes podían parecer boca). Costura en el lomo. Sin boca. Las aletas de los lados siguen **aleteando** (van marcadas para el juego) y la cola con su ondita; es la misma ballena de la superficie (la que echa agua) y de abajo del agua, con su piel lisa en «Peluche mejorado». Coincide: frente 72 %, atrás 71 %, perfiles 75–76 %, arriba 85 %, abajo 84 %. 4,390 triángulos.
    - **Ballena y delfín, uniones (Roger, 18 dic):** la cola no quedaba bien unida (un huequito en triángulo entre las 2 aletas y un escaloncito) y los ojitos de la ballena se veían hundidos a la mitad. Ahora las dos llevan un **tronquito de cola** que une el cuerpo con sus 2 aletas, suavecito; las aletas de los lados de la ballena se meten más al cuerpo (sin bordecito ni rayita azul en la raíz), y los ojitos de los dos van **montados encima de la piel**. Además la cabeza ya no se adelgaza donde van los ojitos (se veía como cinturita desde abajo): ahí queda **lisa y redondita**, y los ojitos van **pegaditos a la piel** mirando derecho hacia afuera de ella, como en los demás animalitos (primero quedaron despegados). Coincide la ballena: frente 69 %, atrás 69 %, perfiles 76–77 %, arriba 79 %, abajo 78 % (arriba y abajo bajan porque los ojitos ahora salen un poquito). Delfín: frente 76 %, atrás 75 %, perfiles 79 %, arriba y abajo 77 %.
    - **#29 tortuga marina (v313; 18 dic):** con su hoja de 6 vistas en **fondo magenta** (es verde) y su mapa (las **placas** en azul marino). **Una sola piel suave** nadando planita: caparazón en **domo con su orilla** y sus **13 placas** verde olivo oscuro en su lugar, **pancita amarillita**, cabeza redondita con su **cuellito** (bien metido al caparazón), **2 aletas grandes abiertas** (de lado la IA las dibujó pegadas abajo), **2 aletitas de atrás** a la altura de la orilla y la **colita**. Sin boca (la foto traía una rayita como sonrisa). Las aletas siguen **aleteando** (van marcadas: fuerte las de adelante y poquito las de atrás). Es la misma tortuga de la superficie y de abajo del agua. Las **aletitas de atrás** (Roger) eran una laminita con picos pegada por un pedacito: ahora son más gorditas y redonditas, con su **raíz** que entra por debajo de la orilla, y la colita unida suavecito. Coincide: frente 83 %, atrás 83 %, perfiles 95 %, arriba 95 %, abajo 95 %. 6,834 triángulos.
    - **#30 pez volador (v313; 18 dic):** con su hoja de 6 vistas y su mapa. **Una sola piel suave** azul con **pancita blanca** (empieza atrás de los ojitos, así de frente no parece sonrisa) y todas sus aletas azul clarito: **2 alas grandes abiertas** planitas a media altura del cuerpo, aletita de arriba, aletitas de abajo, y la **cola en V** bien unida (el final del cuerpo se cierra redondito). Sus **ojitos saltones** van pegados a la piel en la misma pieza (1 dibujo para todos). Es el que brinca en grupitos cerca de ti en el mar. Coincide: frente 67 %, atrás 68 %, perfiles 71 %, arriba 84 %, abajo 84 % (de frente y atrás las alas son tan delgaditas que cualquier rayita cuenta). 3,582 triángulos.
    - **#31 sardinas (v313; 18 dic):** con su hoja de 6 vistas y su mapa (con las plantillas de siempre, en inglés). Antes las sardinas del mar abierto eran el mismo pececito de los bancos del arrecife; ahora tienen **su propia figura** (el pececito sigue igual hasta el #39). **Una sola piel suave muy ligerita** (hay unas 400 en el mar): larga y delgadita, **lomo azul**, costados plateados, **pancita crema** que empieza atrás de los ojitos (de frente no parece sonrisa), **6 botoncitos** de fieltro azul marino de cada lado, aletita de arriba y **cola en V** azules, 2 aletitas plateadas a los lados, 2 aletitas crema en la panza (inclinadas hacia abajo, como de frente) y una aletita plateada atrás. Ojitos saltones aparte, pegados a la piel, como los demás del mar. Cada banco solo le cambia **un poquito el tono** (antes la teñía toda de gris azulado). La colita sigue meneándose. Coincide: frente 77 %, atrás 79 %, perfiles 85 %, arriba 84 %, abajo 82 %. **884 triángulos** (antes 356); como se ven unas 15 a 60 a la vez, son unos 8 a 32 mil más cuando nadas entre ellas.
    - **#32 mantarraya (v313; 18 dic):** con su hoja de 6 vistas y su mapa. Antes era un plato de 10 esquinas con la cabecita encima; ahora es **una sola piel suave**: cuerpo abultadito en medio, **alas en triángulo** planitas con las puntas hacia atrás y orillas redonditas, **2 aletitas de la cabeza enrolladitas**, colita delgadita con su aletita. **Azul oscuro por arriba y blanca por abajo**, partida justo por la orilla (las aletitas de la cabeza y la colita también). De frente la carita va toda azul (lo blanco de abajo de la cabeza parecía sonrisa). Ojitos saltones a los lados de la cabeza, pegados a la piel. Mismo ancho de ala a ala (2.5) y siguen aleteando. Coincide: frente 71 % (en la hoja las alas se ven más gruesas de frente porque van curvitas), atrás 80 %, perfiles 88 %, arriba 98 %, abajo 98 %. 2,978 triángulos (hay 20 en el mar).
    - **#33 medusa (v313; 18 dic):** con su hoja de 6 vistas y su mapa. Antes era media bolita (hueca por abajo) con tentáculos de palitos en zigzag; ahora tiene **campana redondita** con la **orilla en 12 olitas**, **panza planita**, **4 bracitos** en tira con ondita y la puntita en pico, y **10 tentáculos** delgaditos con una curvita (en la hoja los de frente salieron en zigzag copiados de la vieja; se usaron los de lado y desde abajo, que son 10). Tonitos claros para que se distingan las partes aunque brille sin sombras: campana, orilla y panza un poquito más oscuritas, bracitos y tentáculos más claritos; el juego le sigue poniendo su color a cada una (rosa, morado, azul, aqua, amarillo o durazno). La campana sigue latiendo y lo de abajo meciéndose. Ojitos saltones aparte. Coincide: frente 68 %, atrás 68 %, perfiles 73 % (los tentáculos de la hoja van en zigzag), arriba 98 %, abajo 98 %. 1,260 triángulos (antes unos 1,330; hay unas 225).
    - **#34 calamar (v313; 18 dic):** con su hoja de 6 vistas y su mapa (la IA no acomodó las vistas en su cuadrícula: `reacomodar.py` las encuentra y las acomoda). **Una sola piel suave** nadando acostado con la punta por delante: **capucha gordita** con sus **2 aletitas de diamante** bien pegadas en la punta, cabeza con los ojitos saltones a los lados, **8 bracitos** gorditos juntitos y abiertos como en la hoja (en medio se cierra: sin hueco que parezca boquita) y **2 tentáculos** con su paletita. Capucha y cabeza de un tono, bracitos y tentáculos más claritos, y la **sombrita pintada** por abajo (brilla sin sombras); el juego le sigue poniendo su color (rojo, rosa, aqua o amarillo) y los bracitos se mecen. Coincide: frente 81 %, atrás 77 %, perfiles 79 %, arriba 80 %, abajo 80 %. 2,222 triángulos (hay 34).
    - **#35 pulpo (v313; 18 dic):** con su hoja de 6 vistas y su mapa (la IA pintó de rojo la parte de abajo de los tentáculos, igual que la cabeza: se distinguen por dónde están). **Una sola piel suave** sentadita: cabeza redondita un poquito más alta que ancha con su faldita, y **8 tentáculos iguales** gorditos que bajan al piso, se adelgazan y terminan con la **puntita enrollada derechito hacia arriba** (Roger vio que en la hoja dos puntitas salían de lado como un pedacito de más: no se usaron). **Ventositas** de botón clarititas por abajo de cada tentáculo (7 en cada uno; en la curvita quedan hacia afuera, como en la hoja). Sin boca. Ojitos saltones aparte. El juego le sigue poniendo su color y meciendo los tentáculos. Coincide: frente 81 %, atrás 81 %, perfiles 82 %, arriba 85 %, abajo 81 %. 3,936 triángulos (hay unos 16).
    - **#36 caballito de mar (v313; 18 dic):** con su hoja de 6 vistas y su mapa. **Una sola piel suave** en S: cabeza redondita con su **coronita**, hocico de tubito con la **puntita cerradita** (en la hoja traía un hoyito que parecía boquita), **pancita más clarita** con **5 rayitas** de sus anillitos, **aletita de abanico** en la espalda (se sigue moviendo) y la **colita enroscada en espiral hacia atrás** (en algunas vistas la IA la puso al frente; Roger pidió hacia atrás, como de lado). Sin boca. Ojitos saltones aparte. El juego le sigue poniendo su color (amarillo, naranja, rosa o morado). **Colita arreglada** (Roger, 18 dic: se veía cortada y enroscada raro): ahora el cuerpo se adelgaza hasta su puntita y de ahí sale la colita como un **tubito redondito** que sigue el centro de la espiral de lado y se va adelgazando hasta la puntita. Coincide: frente 96 %, atrás 96 %, perfiles 92 %, arriba 84 %, abajo 80 %. 5,154 triángulos (hay unos 40; con menos, de frente se veía en rombo).
    - **#37 cangrejo (v313; 18 dic):** con su hoja de 6 vistas y su mapa. **Una sola piel suave**: caparazón redondito (domo arriba y pancita más planita abajo, sin orillita marcada porque de frente se veía como rayita de sonrisa), **2 palitos** gorditos con su bolita y los ojitos saltones encima mirando al frente, **2 pinzas grandes** con su abertura (la forma de lado) en bracitos gorditos, y **3 patitas** de cada lado dobladas como caminando. La **pancita más clarita solo por abajo** (de frente no se asoma). Patitas y pinzas se siguen moviendo al caminar y el juego le sigue poniendo su color. Sin boca. **Ojitos arreglados** (Roger, 18 dic: un palito no llegaba hasta arriba, y pidió el ojito dentro de un aro de piel y con volumen atrás): los palitos y los ojitos van como piezas aparte con sus triangulitos fijos, y cada ojito saltón está en su **copita**: media bolita de piel atrás (le da volumen y tapa lo de atrás del ojito) y un **aro de piel** alrededor. Coincide: frente 81 %, atrás 81 %, perfiles 80–81 %, arriba 73 %, abajo 74 %. 3,520 triángulos (hay unos 70).
    - **#38 pez payaso (v313; 18 dic):** con su hoja de 6 vistas y su mapa. **Una sola piel suave** gordita con la **nariz lisita** (en la hoja traía un piquito como labios), **3 rayas blancas** dibujadas a propósito (con su curvita de lado y lo que se curvan de arriba y de abajo) con su **orillita negra** parejita, **2 aletas de arriba**, la de atrás de abajo, la **cola de abanico**, las 2 aletas de los lados (abiertas hacia afuera) y las 2 de la panza, todas con la **orillita negra** de afuera. Lleva sus propios colores. Ojitos saltones aparte. Coincide: frente 79 %, atrás 79 %, perfiles 76 %, arriba 89 %, abajo 89 %. 6,322 triángulos (hay unos 45; la orillita negra se lleva muchos: más delgadita o con menos triangulitos se cortaba en pedacitos).
    - **#39 pececito (v313; 18 dic):** el de los bancos del arrecife, con su hoja de 6 vistas y su mapa. **Una sola piel suave** gordita con la nariz lisita, **blanca con 2 rayas gris clarito** dibujadas a propósito (el juego la sigue pintando del color de cada banco: amarillo, azul, rosa, verde…), la aleta de arriba, la de abajo, la **cola en V** y las 2 aletas de los lados **abiertas hacia afuera** (van aparte, metidas en el costado, para que no se pierdan al hacerlo ligerito). Aletas blancas sin la orillita gris de la hoja (hay unos 700 pececitos). Ojitos saltones aparte. Coincide: frente 85 %, atrás 85 %, perfiles 97–98 %, arriba 92 %, abajo 92 %. 1,442 triángulos (el de antes tenía 356).
    - **#40 pez linterna (v313; 18 dic):** el de los bancos brillantes de la Fosa, con su hoja de 6 vistas y su mapa. **Una sola piel suave** alargadita con la cabeza grande y la **colita que se cierra redondita** hacia la cola en V, gris muy clarito con **6 puntitos blancos de cada lado** (botoncitos planitos, como los de la sardina; el de más adelante va debajo de la aleta como en la hoja). El juego lo sigue pintando del color brillante de cada banco. Aleta de arriba, la de abajo y las 2 de los lados aparte (la forma de arriba, inclinadas para que se vean anchas de frente y de arriba). **Sin la costura de la carita** que traía la hoja (parecía boquita triste). Ojitos saltones grandes aparte. Coincide: frente 78 %, atrás 71 %, perfiles 98 %, arriba 91 %, abajo 90 %. 1,314 triángulos (hay unos 120).
    - **#41 pez de la lucecita (v313; 18 dic):** el gordito de la Fosa Brillante con su antena, con su hoja de 6 vistas y su mapa. **Una sola piel suave** redondita como pelotita, morado oscuro con la **pancita lavanda** (su orilla sale de lado y de frente), la aleta de arriba, la cola y las 2 aletas de los lados (aparte, saliendo de la piel del costado). **Conserva su boquita cerrada con sus 4 colmillitos** (Roger lo pidió): el labio de abajo es un rollito **derechito** (en la hoja las puntas subían y parecía sonrisa) y los colmillitos van delante de la carita; los dos se siguen moviendo despacito como si respirara. La **antena curva** va aparte (la forma de lado) y el **foquito que brilla** quedó en su punta, del tamaño de la hoja. Ojitos saltones aparte. Coincide: frente 90 %, atrás 90 %, perfiles 94–95 %, arriba 77 %, abajo 76 % (de arriba y de abajo la hoja lo dibujó más cortito). 3,910 triángulos (hay unos 14).
    - **Versión de lejos (v313; 18 dic, idea de Roger):** los animalitos que son muchos usan, a más de unos **26 m**, la **misma figura con unas 5 veces menos triangulitos** (los chiquitos cambian un poquito antes). Así quedan: los del mar (pececitos, sardinas, payasos, linternas, caballitos, cangrejos, medusas, delfines, tortugas y los demás, con sus ojitos más sencillos y sin el vidrio de lejos), tucanes (con sus alitas), monitos, ranitas, pingüinos (con sus aletas) y los **animalitos de la isla** (conejitos, ositos, cerditos, gatitos, ovejitas, patitos y ositos de gomita, cada uno con sus colores). De lejos los colores y la forma se ven igual; de cerca no cambia nada. Ejemplos medidos: en el castillo los animalitos de la isla pasaron de unos 257 mil triangulitos a unos 100 mil; en el arrecife, los del mar de unos 92 mil a unos 25 mil. Si algún día cambia una figura de cerca, su versión de lejos se apaga sola hasta rehacerla. (Los animalitos de la isla en calidad Baja también la usan: sus naricitas cambian de puntos con la calidad y la de lejos ya lo toma en cuenta; en el castillo quedaron en unos 67 mil.)
    - **Animaciones por rondas (v313, idea de Roger: «que su piel se estire formando la animación»):** cada animalito lleva **huesitos por dentro** y una sola piel que los sigue: cada patita, bracito, alita, orejita, la cabeza y la colita se mueven **completas y firmes** desde su unión y solo la piel de las uniones se estira suavecito (nada se dobla feo ni se despega). Antes de cada ronda se le explica a Roger cómo se moverá cada uno. Rondas: 1 isla, 2 bosque y meseta, 3 desierto, 4 selva y nieve, 5 mar (los grandes), 6 mar (los chiquitos). Cuco ya tenía sus movimientos.
      - **Ronda 1, isla ✅ (18 dic):** conejito (saltitos: las patas de atrás empujan, las de adelante se estiran, orejas que rebotan), osito y ositos de gomita (en 2 patitas con los bracitos al revés que las piernas; a veces mueve un bracito), cerdito, gatito y ovejita (en 4 patas en cruz; el cerdito olfatea, el gatito mece su colita, la ovejita da pasitos saltarines) y patito (patalea en el agua y a veces aletea). Quietos respiran, miran a los lados y mueven una orejita. Los ojitos siguen a la cabeza. De lejos se calculan uno de cada 3 cuadros. Funciona igual con «Peluche mejorado» y con la versión de lejos.
      - **Ronda 2, bosque y meseta ✅ (18 dic):** venado (camina en cruz; al huir galopa con las de adelante juntas y las de atrás juntas; al comer **baja el cuello** hasta el pasto; mueve orejas y colita), conejo del bosque (saltitos), ardilla (corre a saltitos, trepa alternando las patitas y a ratos **mordisquea su bellota** con las manitas; su colita se mece), búho (de día duerme con la cabeza agachadita; de noche **voltea la cabeza** para seguirte y, si es mucho, el cuerpo lo sigue despacito; a ratos acomoda las alas), peluchito hongo (camina con sus piecitos, balancea los bracitos al revés y su sombrero se mece; quieto se tambalea tantito) y gaviota (al caminar mueve sus patitas y picotea bajando la cabeza; al volar la puntita de las alas va un poquito atrasada, como de verdad; volando ya llevaba las patitas escondidas). Los ojitos van pegados a la cabeza. El hongo y la gaviota se dibujan en grupo: sus puntos se mueven en la tarjeta de video con el mismo reparto de piel.
      - **Ronda 3, desierto ✅ (18 dic):** fénec (corre en cruz; quieto sus orejotas giran como escuchando y mueve la colita), liebre (saltos largos: atrás empujan, adelante se estiran y las orejas van hacia atrás; quieta mueve la naricita y una oreja), lagartija (patitas de lado en cruz y el cuerpo y la cola ondulan; quieta, a ratos hace «lagartijas»), serpiente (ondas en S de verdad por toda la columna; quieta levanta la cabecita), escorpión (8 patitas en ola, abre y cierra las pinzas, la colita sube y baja y a ratos pica), tortuguita (patitas lentas en cruz; saca y mete tantito la cabeza y mira a los lados), halcón (la puntita de las alas se dobla atrasada, la cabeza mira hacia abajo buscando y la cola se abre y gira en la vuelta) y camello (sus patas ya caminaban; ahora el cuello se mece adelante y atrás y la colita; quieto mira a los lados y a ratos mastica). Ojitos y lengüita van en la cabeza (el escorpión en el cuerpo). Huesos: `herramientas/modelos/pesos_ronda3.py` (las patitas del escorpión se encuentran solas) y `meter_ronda3.py`.
      - **Ronda 4, selva y nieve ✅ (18 dic):** tucán (la puntita de las alas va atrasada, a ratos planea, mira a los lados con su picote y la cola gira en las vueltas), monito (ya no rebota completo: balancea las piernitas colgando, la colita se enrosca y se mece, voltea a verte si te acercas y a ratos se rasca la pancita o aplaude; los bracitos van pegados al cuerpo, así que sus giros son chiquitos: si suben mucho la piel se estira como ala), ranita (al saltar estira las patas de atrás y adelanta las de adelante; quieta infla la pancita y mira a los lados) y pingüino (pasitos de verdad, la colita, las aletas se mecen al caminar y voltea la cabeza a verte). Su versión de lejos también lleva los huesitos. Huesos: `pesos_ronda4.py` (partes marcadas por dónde están y cubiertas con bolitas) y `meter_ronda4.py`.
      - **Ronda 5, mar grandes ✅ (18 dic):** ahora tienen articulaciones (cada parte gira desde su base y la piel se estira, sin desprenderse). Delfín y ballena doblan el cuerpo en curva hasta la cola y cabecean suavecito (la ballena despacio y rema con sus aletas largas), tortuga marina da brazadas grandes como volando con las aletas de adelante, guía con las de atrás y asoma la cabeza con cada brazada, mantarraya hace una ola de alas del cuerpo a la puntita y mece la colita, pulpo mueve los tentáculos en ondas y a ratos se impulsa con un brinquito (aprieta la cabeza y cuelga los tentáculos), calamar ondula las aletitas y se impulsa a chorritos (junta los bracitos) y medusa aprieta la campana con los tentáculos siguiéndola con retraso, como listones. También se mueven los de la superficie, la ballena junto a la tienda y los delfines del tubo de la ola. Código: `uwAnimMat` y `UW_BEND`; `meter_ronda5.py`.
      - **Ronda 6, mar chiquitos ✅ (18 dic):** los peces (pececito, sardina, pez payaso y pez linterna) doblan el cuerpo de lado en curva hasta la cola (la aleta de la cola va atrasada), la cabeza se mece al revés y reman con las aletitas del pecho (la sardina, tan chiquita y tantas, solo con el cuerpo); el pez de la lucecita nada igual pero despacio y su antena se mece con retraso (el foquito la sigue; su boquita sigue cerrada con sus colmillitos); el caballito vibra su aletita de abanico, enrolla y suelta la colita despacio y cabecea; el cangrejo da pasitos alternados (cada patita a su tiempo) y a ratos abre y cierra las pinzas; el pez volador pliega las alas pegaditas al cuerpo cuando toca el agua (meneando fuerte la cola) y las abre cuando planea. También los pececitos del tubo de la ola. De paso: el foquito del pez de la lucecita brillaba negro (le faltaba su color) y ya brilla amarillito. Código: `UW_BEND`, `uwPezCode`, `uwLure`; `meter_ronda6.py`.
      - **Arreglos antes de publicar (18 dic):** los delfines de un mismo grupito ya no quedan encimados (en el mar y en la superficie: se separan al sortear su lugar; lo demás del mar quedó igual). Las gotitas al salpicar ya no gastan un dibujo cuando no hay ninguna en el aire (se preparan en la carga, así la primera salpicada no da tirón): el Modo libre vacío baja de 33 a 32 dibujos. Pruebas: la de letreros ya espera gaviotas de fieltro (las nuevas) y la de arreglos v277 ya no se cae (dibujaba 100 veces seguidas sin soltar y llenaba la memoria de la compu de pruebas; ahora pausa el ciclo del juego y respira entre dibujos). No era una fuga del juego: la memoria regresa sola.
    - **Ojitos que se veían solo de muy cerca (v314; 19 dic, lo notó Roger jugando):** la causa era un ahorro de la v305 que esconde las **piezas chiquitas** de cada zona cuando quedan lejos (radio menor que la distancia × 0.012 en Baja). Los ojitos contaban como pieza chiquita: la **bolita negra** (más chica) se escondía a unos **2 m** y lo **blanco** a unos **4 m**, justo lo que vio Roger. Arreglos:
      - Los ojitos ya **no entran** en ese ahorro, y **todos los ojitos saltones se dibujan juntos de un jalón** (3 dibujos para todos: blanco, bolita y domo), hasta unos **70 m**; cada zona los apaga a unos 50 m (antes 22 a 40 m). En el desierto: 426 → 428 dibujos.
      - **Mismo estilo de manualidades** que los ositos de gomita en todos (blanco plano, bolita negra plana y domo de cristal), también en el mar y en los hongos de la meseta, y la **bolita rebota con cada pasito** (al caminar se mueve el doble).
      - **Ojitos nuevos** para las ballenas de la tienda y para los delfines, ballenas y tortugas de la superficie (antes no tenían).
      - Lo blanco y la bolita se dibujan **siempre delante** de la piel cuando quedan casi pegados (solo con pasitos de profundidad: con la parte por inclinación, de lado se asomaba el ojo de atrás por la cabeza).
      - El acomodo de los ojitos en las figuras con huesitos **no necesitó cambio**: los ojitos sobresalen de 0.4 a 0.9 de su tamaño.
    - **Agilizar (Roger, 17 dic):** con cada animalito solo la revisión rápida del código, las fotos, el contorno rojo, guardar en el borrador y anotarlo aquí. Las **pruebas largas van al final**, antes de publicar (o una de su zona si se le agrega algo que se mueve). El **«¿Qué hay de nuevo?»** se escribe una sola vez al final con todos. Foto dentro del juego solo si cambia de tamaño o se mueve algo.
    - **Orillas de color limpias (v313, 17 dic):** en el conejito, el osito (y el de gomita), el cerdito y el gatito las orillas donde cambia el color se enderezaron (antes se veían manchadas, en zigzag). Mismos triángulos.
    - ✅ **Hecho (18 dic, las 6 rondas de animaciones de arriba): que los animalitos muevan sus patitas** (y la colita y las orejitas) al caminar, en lugar de solo rebotar. Cada uno guarda sus huesitos (`herramientas/modelos/*_huesos.json`).
- **v296 → publicada junto con la v295 (7 dic): más animales en todas las zonas**, por rondas: (a) ✅ pingüinos (50) y selva (25 tucanes, 25 monitos, 25 ranitas); (b) ✅ meseta (75 peluchitos hongo fijos) y bosque (50 búhos); (c) ✅ lago: 4 familias de patitos (14: cada mamá con 2 o 3 bebés nadando en fila detrás de ella; antes 5 sueltos) y **gaviotas**: 75 caminando por la arena de todas las playas de la isla grande (paraditas, van y vienen y a ratos picotean) y 75 volando en círculos alrededor de la isla (a ratos planean); 40 y 40 en calidad Mínima; todas se dibujan juntas en 4 dibujos y solo las cercanas; (d) ✅ el mar: en la superficie alrededor de la isla grande hay **47 delfines** en 11 grupitos que nadan y a ratos brincan, **8 ballenas** que salen a respirar con su chorrito de agua, **20 tortugas marinas** flotando con la cabecita afuera cerca de la orilla y **peces voladores** que brincan en grupitos cerca de ti cuando andas en el mar (la mitad en calidad Mínima; cada tipo se dibuja de un jalón y solo los cercanos). Debajo del agua, más vida en el mar abierto: sardinas (22 cardúmenes, antes 10), delfines (13 grupitos, antes 7), ballenas (7, antes 4), mantarrayas (20, antes 10), medusas (110, antes 70) y calamares (34, antes 24) — números de calidad Alta. Luego se publica todo junto.
  - **Atienden (1–7):** 1 Tortu · 2 Topo · 3 Fresita · 4 Gavin · 5 Tucán · 6 Cubito de gomita · 7 Michi galáctico.
  - **Isla principal (8–15):** 8 conejo · 9 osito · 10 cerdito · 11 gatito · 12 ovejita · 13 patito · 14 osito de gomita · 15 Cuco.
  - **Bosque (16–19):** venado, conejo, ardilla, búho. **Desierto (20–27):** camello, zorrito fénec, liebre, lagartija, serpiente, escorpión, tortuga, halcón.
  - **Islas y mar (28–32):** tucán y monito de la Selva, ranita, pingüino de la Isla Invierno, gaviota.
  - **Bajo el agua (33–44):** delfín, ballena, tortuga marina, mantarraya, pulpo, medusa, caballito de mar, cangrejo, pez payaso, pececito, pez linterna, calamar.
  - **Mascotas (45–68):** las 24, en el orden de la tienda.
  - Fuera de la lista: criaturas de los planetas (rehechas en la v315, ver sección 18), pájaros/mariposas/luciérnagas, Almohadita y Llantita (solo tutoriales), mini Cuco.
  - Las fotos se sacan con `herramientas/fotos/` (ver su LEEME).
- **AdMob:** ✅ app vinculada a Google Play el 15 dic 2026 (AdMob la revisa en 2–3 días y avisa por correo). ✅ `app-ads.txt` ya estaba publicado en la raíz de `rogergc222004.github.io` con el código de editor correcto (el sitio del desarrollador en Play es `rogergc222004.github.io/Mundo-Peluche/`, y AdMob lo busca en la raíz). Mensaje de Europa ya publicado (6 dic). Los anuncios se prendieron en la v313.

- **Errores de la revisión del 5 dic:** arreglados en la v293 (código de progreso, barrida del fútbol, pose en la casita, gorros de hongo, destello al llegar, globo de pintura y Pogo, inglés, 5 pruebas). El código que ya no se usaba (`dustPuff`, actualizador viejo de puertas, `lapCheck`) se quitó en la v295; la prueba de meteoritos se arregló (ahora espera hasta 8 ciclos) y «Pausa» en inglés no era error (sí dice «Pause»).
- **Ideas guardadas (no hacer sin el «listo» de Roger):** extras de las cuevas (lucecita, murciélagos, cristales musicales, eco, cuevas en el Libro), los 6 personajes de Roger (Sukia, Yukina, Midnight, Roger, Maori, Marie), códigos secretos para cosméticos, colaboraciones con creadores (después de producción), Google Play Juegos (guardado en la nube), crayones de verdad, botón de salto (área más grande).
- **Decisiones que no se vuelven a proponer:** premios por calificar, cambiar el día/noche, versiones tipo 1.0.0, controles de computadora nuevos.
