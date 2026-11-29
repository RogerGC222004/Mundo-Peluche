# Estado de Mundo Peluche (archivo corto: solo lo de ahora)

Regla: se actualiza con cada commit y se borra lo que ya no es cierto. Máximo ~10 puntos por sección.
Nada privado aquí (el repo es público): sin correos personales, llaves, IDs de cuenta ni datos de Roger.

## Última versión publicada
- **v279** (28 nov 2026): web (main 6dd727b), artifact y app-v279 (.aab firmado).
- En Play: Roger sube la 279 directo (la 277 ya estaba aprobada). Notas combinadas 278+279.
- Siguiente número: **280**. Borrador = main (no hay nada sin publicar).

## Esperando a Roger
- Ideas de creadores de contenido: contactar después del lanzamiento a producción (~5 dic). Faltan enlaces de dos creadores.
- Cuestionario de acceso a producción en Play (~5 dic).

## En borrador (280, sin publicar)
- Guía cortita para jugadores nuevos (4 pasos) + regalo de bienvenida de 100 monedas (solo jugadores nuevos).
- Línea guía con flechitas hacia la placa de un minijuego (5 s brilla la placa, 15 s sale la línea; solo hasta jugarlo una vez).
- Botón «Jugar contra la CPU» con dibujo de control de juego; minijuegos dicen qué hacer al prepararse; la papa dice «toca a alguien».
- Papa caliente: al quedar fuera miras desde la entrada y el letrero se movió atrás (ya no tapa).
- Mapa: «Toca un botón dorado para viajar», «Cerrar mapa», se cierra solo al viajar. Misiones del día también en la pausa.
- Manitas animadas en la guía (solo táctil): palanca, Saltar, botón del mapa, botón dorado + pellizcar, placa del minijuego.
- Logros: «1 vez», «1 mascota», etc. Prueba nueva: test_v280_bienvenida.py (17 revisiones).
- Memoria: mergeStatic con índice, listas de copias (icull) solo con las de cerca (icCap), carteles de minijuegos chiquitos hasta pintarse. Memoria JS 388→341 MB, lienzos 98→57 MB, menos en la tarjeta de video. Imagen igual.

## Ideas para después
- Campo de fútbol y campo de béisbol con partidos completos (Tú solo, CPU y Jugadores). Faltan decisiones de Roger: lugar y formato de cada uno.

## Abierto / en pausa
- Botón de salto «a veces no responde»: Roger lo dejó así. Idea anotada: área de toque más grande + registro de toques.

## Lo último que se hizo
- v279: menos dibujos en Bosque y Meseta (lo que no se ve no se dibuja), menos tirones al ir rápido o llegar a lugares nuevos.
- v278: sombras solo de lo cercano, bolas de nieve arregladas, sin cuadro alrededor del avatar con nieve o lluvia, arco del Cubito.
- Se agregaron `herramientas/pruebas/lista_completa.txt` y `correr_lista.sh` (lista completa de 120 pruebas, una por una).
