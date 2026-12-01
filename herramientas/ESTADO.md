# Estado de Mundo Peluche (archivo corto: solo lo de ahora)

Regla: se actualiza con cada commit y se borra lo que ya no es cierto. Máximo ~10 puntos por sección.
Nada privado aquí (el repo es público): sin correos personales, llaves, IDs de cuenta ni datos de Roger.

## Última versión publicada
- **v282** (30 nov 2026): Fútbol con amigos en línea. Web, artifact y app-v282 (.aab). Lista completa: 125 pruebas, todas bien (103 min en total; las más lentas: test_fair 399 s, test_cuco_mp 157 s, test_v255_idioma 155 s).
- **v281** (30 nov 2026): Cancha de fútbol (estadio, partido 11 vs 11 contra la CPU) y «Otros jugadores sencillos». Web, artifact y app-v281 (.aab). Lista completa: 124 pruebas, todas bien (test_v212_objetos falló una vez al azar y repetida sale bien).
- En Play: Roger sube la 281 (notas incluidas en la conversación).
- Siguiente número: **282** (fútbol con amigos en línea + béisbol 3/6/9 entradas).

## v283 (en borrador)
- Béisbol parte 1 HECHA (en borrador): el estadio. BBS en (-935,-1160), home ahí y el campo abre hacia −z. Abanico convexo: banda de foul F=14 y barda del jardín 88 m (líneas) / 100 m (centro), 2.4 m de alto con terraza; 14 filas de gradas, túnel detrás de home (+z), 2 dugouts (1B rojo, 3B azul), 2 bullpens, postes de foul, 6 torres de luz, marcador en el jardín central (BB_FX/bbBoard), letrero, plaza de entrada, en el mapa. bbGround/bbCollide/bbClampCam/bbInside; el modo solo y la luz de noche ahora sirven para los dos estadios (SOLO.box, SLT.S). Prueba: test_v283_beisbol.py (17).
- Arreglado: las banderas de los amigos en los planetas (roomFlags les pone el nombre con planetByKey).
- Béisbol paso 2.1 HECHO (en borrador): la pelota y los controles en 3 prácticas (BBG, bbTick/bbPose; botón de acción en la caja, el montículo y el jardín): bateo (la CPU lanza; circulito; Batear a tiempo; palanca arriba/abajo = elevada/rodando; jonrón con vuelta a las bases; Avanzar/Regresar), lanzamiento (Rápida/Curva/Lenta: dejar presionado y soltar en lo verde; la palanca apunta; la CPU batea) y fildeo (la CPU batea; círculo donde cae o donde alcanzas la rola; atrapas sola; 4 botones en diamante para tirar). Jugadores de la CPU con el dibujo sencillo (r.fbe). Prueba: test_v283_beisbol_practica.py (12).
- Béisbol paso 2.2 HECHO (en borrador): partido contra la CPU (BBM). Placa en (0,9) local → ventana #bbOv (equipo, 3/6/9 entradas, posición de 14, dificultad; se guarda en mpBeisbol). Rojos = locales (batean abajo). Fases half→pa→pitch→play→after→end. Tú: bateas (tu turno en BBM_ORDER), lanzas (según bbmPitchers: 3 entr. LI,LR1,LC · 6: LI×3,LR1,LR2,LC · 9: LI×5,LR1–3,LC), de receptor pides el lanzamiento, en el campo atrapas/tiras, corres. «Adelantar» (bbmFastTick/bbmSimPA) cuando no te toca. Corredores base por base (forzados), outs forzados/tocados/elevados, la CPU a veces suelta la pelota. Estadísticas por jugador; final con monedas 40/20/10. Pausa = todo quieto; salir del estadio termina. Prueba: test_v283_beisbol_partido.py (13). ~72–118 dibujos con 13 de la CPU.
- Béisbol paso 2.3 HECHO (en borrador): presentación al empezar («¡A jugar! ⚾» + tu posición y tu turno o entradas que lanzas; nota de «Adelantar»). Ventana #bbSt (bbmStatOpen/Render/Close): marcador por entrada (T.line, bbmLineSync en bbmHalfEnd/bbmFinish; X si no batea el local), tus números, jugador del partido (bbmMvpScore, solo al final), tabla por equipo (bateo + lanzadores). A media partida con 🔢 (#bbStat en el HUD): todo quieto (BBG.t no avanza). Al final se abre sola: «🔁 Otra vez» (BBM.opts) o «Salir». Arreglado: la ✕ en el partido dejaba el partido a medias (ahora bbmEnd). Prueba: test_v283_beisbol_partido.py (15).
- Béisbol parte 3 HECHA (en borrador): con amigos en línea (BBN). En una sala la placa dice «⚾ Empezar partido» (el que empieza es el líder y lleva todo: CPU, pelota, outs) o «⚾ Unirme al partido» (misma ventana sin entradas/dificultad; los lugares de otros salen con su nombre y apagados). Presencia: bbm (líder: fase, cuenta, marcador, personas hu, corredores ru, CPU e, pelota bl, quién la tiene ho, lanzamiento pn/pp, batazo ln/lp, aviso sy, «Listo» rd, estadísticas st en texto, carreras por entrada li) y bbp (cada persona: equipo/posición, pose ps y acciones con número: pt lanzar, cl pedir lanzamiento, sw su batazo, gr atrapar, th tirar, rn correr, ad Adelantar, rd Listo). ~1.7 KB.
  El lanzamiento se ve en cada teléfono desde que llega (así el bateador batea a tiempo; su resultado va al líder, que espera hasta 1.6 s). Atrapar: el espejo avisa y el líder decide (pelota a <3.2 m). «Adelantar» solo si ninguna persona tiene algo que hacer. Antes de cada turno lanzador-persona contra bateador-persona: pantalla #bbRd con estadísticas y «Listo»; «Esperando al bateador/lanzador…»; a los 45 s sigue solo. Si alguien se va, su lugar vuelve a la CPU; si se va el líder, el uid más chico toma el partido (corredores en su base y se repite el turno). Con amigos no hay pausa ni «Otra vez». Los demás te ven con el bate, lanzando o agachado (bbnRemPose).
  Prueba: test_v283_beisbol_red.py (12, dos teléfonos, ~4 min).
- Sigue: publicar v283. Después: robo de bases, toque de bola, entrenar estadísticas y alineación automática (ideas).
- Error encontrado (sin arreglar, esperando OK de Roger): las banderas en planetas no les salen a los amigos: en la presencia llegan como [w,dx,dy,dz,c] sin nombre, y roomFlags() descarta las que no traen f.n (string). Lo marca test_book_mp.py (MAL).
- Limpieza de pruebas (hecha, 30 nov): 124 pruebas, 96 min (antes 125 en 103 min).
  - Las 18 viejas ahora dicen BIEN/MAL. 4 «no probaban nada» porque tocaban «Jugar» (desde v205 abre los modos): ahora usan «Un jugador» (soloBtn). test_feed pone el pez con el inventario (v262).
  - test_fair rehecha: reloj de mentira paso a paso y un bot por minijuego (399 s → 34 s).
  - test_dive.py borrada; lo único que tenía (STUB2) ahora está en test_real_mp.py. La base de las pruebas con 2 jugadores pasó de test_fair.py a mp_base.py (la usan test_book_mp y test_race_mp, y de ahí las demás _mp, v201_mp, v206_fila, v282_futbol_red).
  - (lista_completa: 128 con las 4 de béisbol)
  - correr_lista.sh termina con «RESUMEN: X de N bien» y la lista de PROBLEMAS (MAL, sin ningún BIEN, error o se pasó del tiempo). Toda prueba nueva debe imprimir BIEN/MAL.
  - Fotos solo con SHOTS=1. Inestables arregladas: miel (v238), liebre (v276), criatura empujada (v212), bloques en la miel y tiempo por cuadro con margen (v237_fisica).

## v282 (publicada)
- Fútbol con amigos en línea (FB.N): todo por la presencia. El líder (quien empezó; si se va, el uid más chico) manda fbm (partido: fase, reloj, marcador, reinicio, balón, dueño, lugares hu, 21 de la CPU e, teletransportes tp). Los demás (espejo) mandan fbp: patada k, «lo tengo» c, Cambiar s, falta f, balón b. Cada jugada con seq; Cambiar al mismo tiempo: el primero gana (claimT 1.2 s) y el otro recibe el siguiente libre. fbm/fbp siempre van (null si no hay) porque la presencia se junta con la anterior. Con amigos la pausa no detiene el partido. Prueba test_v282_futbol_red.py (2 teléfonos).
- Falta: béisbol (−935,−1204), 3/6/9 entradas.

## Esperando a Roger
- Ideas de creadores de contenido: contactar después del lanzamiento a producción (~5 dic). Faltan enlaces de dos creadores.
- Cuestionario de acceso a producción en Play (~5 dic).

## En borrador (281, sin publicar) — fútbol por partes
- Parte 1 hecha: «Otros jugadores sencillos» (Opciones; también con ultra ligero). Los demás = peluche base de su color dibujado como copias (SPL, splTick en frame()). 25 jugadores: 1219 → 32 dibujos. Prueba test_v281_sencillos.py.
- Parte 2 hecha: lugares. Fútbol en el prado al sur del Mirador (480,-1250); béisbol (282) en el bosque a la derecha del Mirador (-935,-1204), lejos para que sus botones no se encimen.
- Parte 3 hecha: «Cancha de fútbol» (STAD): estadio 150×110, cancha 90×58 con líneas y porterías, 19 filas de gradas que se suben caminando (stadGround/stadCollide), barda, túnel del lado +z, marcador (stadBoard, para el partido), torres de luz, banderitas, botón en el mapa y dibujo en el mapa. 4 figuras, ~4400 triángulos.
  Modo «solo estadio»: con la cámara adentro y abajo de la barda, al dibujar solo van lo que está en el estadio, luces, cielo y lo que se mueve cerca (stadSoloRender cambia scene.children solo durante el dibujo). Medido: 232 mil → 84 mil triángulos, 63 → 40 dibujos. Prueba test_v281_estadio.py.
- Luz de estadio (stadLightTick, después de updateSky): de noche y con la cámara adentro sube la luz general, la luz de la luna baja casi derecho (sombra de verdad cortita) y cada peluche y lo de STAD.shadowExtra (el balón) lleva 4 sombritas suaves, una por torre, en un solo dibujo. Desde afuera el estadio brilla un poco.
- Túnel: cortinas oscuras (S.curI donde empieza el techo, S.curO en la salida). El modo solo empieza al salir del túnel techado, así el cambio nunca se ve. El primer dibujo con modo solo es completo (SOLO.warm).
- Parte 4 paso 1 hecho: balón (FB, fbTick en update) con física, red en caja, postes, gol cuenta en el marcador; botones en diamante #tball (Pase/Pase largo/Tiro/Correr; sin balón Presionar/Cambiar/Barrida/Correr; teclado J/U/K/Shift), regate con doble toque, cabezazo automático. Por ahora el balón es local (práctica libre). Prueba test_v281_futbol.py.
- Paso 2 hecho: porteros de la CPU (FB.keepers, fbKeeperTick: se acomodan, achican, predicen el tiro y se lanzan con retraso; atajan/desvían/a veces se les va; despejan; van por el balón suelto en su área). Medido: ~45 % de goles. «Tapar» (fbCanTapar/fbSave/fbMySave): en tu área chica el botón rojo; deslizar desde el botón = lanzarte, tocar = agacharte; teclado K + flechas.
- Paso 3 hecho: portería 8.4×3 (FB.GW 4.2, GH 3). Partido 11 vs 11 (fbMatchStart/fbMatchEnd; FB.M.teams[].slots: h=uid de persona o e=jugador CPU; formación 4-4-2 FB_FORM). CPU dibujada con SPL (r.fbe) y de lejos con bolitas (splLoGeo): +~90 mil triángulos con sombras para 21. IA: formación que sigue al balón, uno presiona, el que lleva el balón avanza/pasa/tira (fbCarrier), robos. «Cambiar» = fbSwitch→fbClaim (líder; si está tomado, el siguiente libre) → fbSwapWithMe. Portero de relevo fbGkRelief. Aún sin placa para empezar (paso 5) ni reglas/tiempos (paso 4).
- Paso 4 hecho: reglas y tiempos (fbRulesTick, FBR.HALF 600 s, BREAK 20, END 7): reloj en el marcador grande y en #fbHud (con ✕ para salir), medio tiempo con cambio de lado, final con resultado y monedas (40/20/10). Reinicios con fbSetPiece (kick/throw/corner/goal/free/pen): los cobra el más cercano (fbTaker); si eres tú, quedas en el balón y sacas con Pase/Pase largo/Tiro (8 s y sale solo); la CPU en 1.3 s. Último toque FB.lt. Falta = tu barrida al rival antes que al balón (en tu área, penal). Red de seguridad: balón quieto 5 s vuelve a la cancha.
- Paso 5 hecho: placa dorada (FB.plate) en la orilla al salir del túnel; fbActions: «🤖 Jugar contra la CPU» → diálogo #fbOv (equipo fbOT y dificultad fbOD; se guarda en mpFutbol) → fbPlay; en partido «Salir del partido». FB_DIFF: robo contra ti, retraso del portero rival. Pausa detiene el reloj. fbAwayTick: 5 s lejos del estadio termina el partido. Saques: si nadie cobra en 4 s, sale igual. En sala: «Partidos con amigos: muy pronto» (falta la parte en línea).
- Decidido para el partido: 2 tiempos de 10 min, medio tiempo corto con cambio de lado, entrar/salir a media partida (CPU reemplaza), pausa solo vs CPU, botón «Tapar» (rojo, en tu área chica sin balón: deslizar desde el botón = lanzarse; tocar = agacharse).
- Siguen: parte 4 fútbol 11 vs 11 con CPU (2 tiempos ~4 min), parte 5 con amigos y pruebas. Béisbol (3/6/9 entradas) en la 282.

## Lo que trajo la 280
- Guía de bienvenida con manitas + 100 monedas (solo nuevos), línea guía a minijuegos, botón de jugar con control, minijuegos dicen qué hacer, papa caliente con vista libre, mapa más claro, misiones en la pausa, textos de logros, menos memoria (JS 391→343 MB).

## Ideas para después
- Campo de fútbol y campo de béisbol con partidos completos (Tú solo, CPU y Jugadores). Faltan decisiones de Roger: lugar y formato de cada uno.

## Abierto / en pausa
- Botón de salto «a veces no responde»: Roger lo dejó así. Idea anotada: área de toque más grande + registro de toques.

## Lo último que se hizo
- v279: menos dibujos en Bosque y Meseta (lo que no se ve no se dibuja), menos tirones al ir rápido o llegar a lugares nuevos.
- v278: sombras solo de lo cercano, bolas de nieve arregladas, sin cuadro alrededor del avatar con nieve o lluvia, arco del Cubito.
- Se agregaron `herramientas/pruebas/lista_completa.txt` y `correr_lista.sh` (lista completa de 120 pruebas, una por una).
