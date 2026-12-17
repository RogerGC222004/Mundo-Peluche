# Modelos de animalitos a partir de una referencia (v313, conejito)

Método que se usó con el conejito de la isla (idea de Roger, 16 dic 2026):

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

Las rutas de los scripts están fijas a `/tmp/cj*` (las del día que se hizo); hay que cambiarlas para otro animal.
Necesitan `opencv-python`, `scipy`, `scikit-image` (y `trimesh` para el corte) y, para las fotos, Playwright con three.js **r159**.
