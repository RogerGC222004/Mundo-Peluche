# Fotos de estudio de personajes y animales

- `foto_estudio.py lista.json carpeta`: abre el juego (Playwright + SwiftShader), clona cada modelo en una escena aparte con fondo claro y guarda una foto por modelo. Cada renglón de la lista: `{"n": nombre, "js": expresión que da el objeto 3D, "o": {az, el, ry, sc}}`; con `"uw":1` el `js` es la clave de `UWA.G` (animales de bajo el agua).
- `lista_personajes.json`: la lista usada el 7 dic (personajes que atienden, animales del mundo y mascotas). Las islas Selva e Invierno se arman a mano antes de la foto (`jiBuildGen` / `wiBuildGen`).
- `hoja_fotos.py salida.jpg "título" lista.json columnas`: junta las fotos en una hoja numerada.
- Ojo: los ojitos saltones de varios animales son piezas aparte (se ponen en vivo), por eso en estas fotos salen sin ojos.
