# Catálogo de texturas de Mundo Peluche (v296). Cada entrada: id de la imagen en /tmp/r1/cat, datos y texto para la IA.
# v2 (8 dic): textos más detallados. Lo de antes («suave, tierno, sin sombras») hacía que la IA casi copiara la referencia.
DET="Highly detailed and realistic, sharp, high resolution, medium-high contrast so the details are clearly visible even from far away."
LIGHT="Lighting: even, like a texture (albedo) map — no sunlight from one side and no cast shadows — but keep soft ambient occlusion: darker inside cracks, gaps, seams and crevices so the surface has real depth."
CLEAN="No objects on top, no text, no logos, no watermark, no border, no vignette, no perspective."
REF="If a reference image is attached, use it only for the general layout and colors; do NOT copy it: make a new, much more detailed and realistic version."
TILE="Seamless: it must tile perfectly, left edge matches right edge and top edge matches bottom edge, with no visible seam."
TILE_H="Seamless horizontally: the left edge matches the right edge (top and bottom do NOT need to match)."
TILE_V="Seamless vertically: the top edge matches the bottom edge (left and right do NOT need to match)."
GRIS="Neutral gray only (dark gray in the deep parts, light gray on the raised parts), no color at all: the game adds the color on top."
END=" ".join([DET,LIGHT,CLEAN,REF])
E=[
# ---------- HECHAS ----------
dict(k='fieltro', t=13, n='Fieltro de los peluches', p='hecha', piezas='~6000 piezas (casi todo el juego)', donde='Animalitos, personajes, tu peluche, árboles, casitas, rocas, adornos…', ver='Cualquier lugar', tam='Se estira una vez sobre cada pieza', color='Gris (el juego le pone el color)', nota='Ya está puesta con tu versión de IA (v296).', pr=None, out='—'),
dict(k='suelo', t=5, n='Suelo acolchado de la isla', p='hecha', piezas='Todo el suelo', donde='Pasto, tierra, nieve y orillas de toda la isla', ver='Cualquier lugar', tam='Cada cojín mide 8 m', color='Casi blanca (el juego le pone el color)', nota='Ya está puesta con tu versión de IA (v296).', pr=None, out='—'),
# ---------- ALTA ----------
dict(k='caminos', t=15, n='Caminitos de tela', p='hecha', piezas='84 tramos', donde='Todos los caminitos que unen las zonas de la isla', ver='Inicio, Parque, Feria, Lago de los patitos', tam='El ancho de la imagen = el ancho del camino; se repite cada 3 m a lo largo', color='Color real (beige)', out='512 × 1024 (vertical, el doble de alta que de ancha)',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 512x1024 (portrait), straight top-down view. A walking path made of thick beige wool felt fabric that runs from the top of the image to the bottom and fills the whole width. Real felt: dense matted fibers, small fuzzy pills, slight wrinkles and soft dents where people walk. Along both long edges (left and right) a sunken stitched seam with thick brown thread in long dashes, the fabric slightly puckered around each stitch. Colors: warm sand beige (#e6d3a8) with light brown fibers and the darker brown thread. {END} {TILE_V}"),
dict(k='roca', t=137, n='Roca de la mina', p='hecha', piezas='78 piezas', donde='Paredes, techo y piedras de la mina, los 5 pisos bajo la isla (se iluminan con tu lámpara)', ver='Mina', tam='Se repite cada pocos metros', color='Gris (el juego le pone tonos café y gris)', out='1024 × 1024',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 1024x1024, straight-on view of a mine tunnel rock wall, covering about 2 x 2 meters. Realistic natural rock: layered strata, irregular fractures and deep cracks, chipped angular edges, small embedded pebbles, mineral flecks, rough grainy surface with some smoother worn areas. Dry, no moss, no water. {GRIS} {END} {TILE}"),
dict(k='pared_pastel', t=29, n='Pared del castillo de pastel', p='hecha', piezas='12 paredes + torres', donde='Las paredes y torres del castillo donde apareces', ver='Inicio', tam='Cubre la altura de cada pared; se repite a lo ancho', color='Color real', out='1024 × 1024',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 1024x1024, straight front view of the side of a big layered cake wall. Top 25%: glossy dark chocolate ganache dripping down in rounded drips of different lengths, with a thin line of white cream under it. Middle: a soft pink strawberry cream layer with a slightly uneven, piped texture. Bottom: golden vanilla sponge cake with visible air holes, crumbs and a slightly toasted edge. Realistic and appetizing, like a bakery photo. {END} {TILE_H}"),
dict(k='techo_pastel', t=34, n='Cubierta de chocolate del castillo', p='hecha', piezas='2 piezas grandes', donde='El piso de arriba y la cubierta del castillo de pastel', ver='Inicio (sube al segundo piso)', tam='Se estira una vez sobre la cubierta', color='Color real', out='1024 × 1024',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 1024x1024, straight top-down view of the top of a chocolate cake. Milk chocolate frosting spread with a spatula: soft swirls and ridges, chocolate curls and shavings, and colorful sugar sprinkles (pink, yellow, blue, green, white) scattered on top. Realistic and appetizing, like a bakery photo. {END} {TILE}"),
dict(k='chocolate_chispas', t=64, n='Chocolate con chispas (portales del 2º piso)', p='hecha', piezas='20 piezas', donde='Los arcos de mini bombones del segundo piso del castillo', ver='Inicio (segundo piso)', tam='Pequeña (bombones de menos de 1 m)', color='Color real', out='1024 × 512 (horizontal)',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 1024x512 (landscape), straight view. Surface of dark chocolate bonbons arranged in a grid of rounded squares with small gaps between them, glossy tempered chocolate with subtle reflections, covered with many tiny colorful sugar sprinkles (pink, yellow, blue, green, white). Realistic and appetizing. {END} {TILE}"),
dict(k='coral', t=57, n='Coral cerebro', p='hecha', piezas='560 corales', donde='El fondo del mar, alrededor de toda la isla', ver='Bajo el agua (bucea en el mar)', tam='Se estira una vez sobre cada coral', color='Gris (cada coral tiene su color)', out='1024 × 1024',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 1024x1024, straight top-down view of brain coral. Realistic: deep winding maze-like grooves separated by rounded ridges, each ridge with tiny pores and a fine bumpy surface, like a real Diploria brain coral. {GRIS} {END} {TILE}"),
# ---------- MEDIA ----------
dict(k='cuco_caparazon', t=90, n='Caparazón de Cuco', p='hecha', piezas='1 (la tortuga gigante)', donde='El caparazón de Cuco, la tortuga gigante', ver='Muelle', tam='Se ve desde arriba, una sola vez', color='Color real', out='1024 × 1024',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Square image 1024x1024, straight top-down view of a turtle shell (red-eared slider) made as a large felt plush: centered, filling a circle. Dark olive green felt scute plates (one row in the middle, rows on each side, small plates around the rim), each plate outlined by a sunken stitched seam, thin wavy yellow-green lines and growth rings on each plate, and a yellow felt rim around the circle. Realistic fabric detail: fibers, stitches, slight puffiness. The area outside the circle is plain dark green. {LIGHT} {CLEAN} {REF}"),
dict(k='cuco_piel', t=91, n='Piel de Cuco', p='hecha', piezas='12 piezas', donde='Cabeza, patas y cola de Cuco', ver='Muelle', tam='Se estira sobre cada pieza', color='Color real', out='1024 × 1024',
 nota='Ya hay una versión puesta. Si quieres más detalle, este texto (v3) pide escamitas y rayas bordadas con hilo.',
 pr=f"Texture 1024x1024, straight view, extreme close-up. The skin of a red-eared slider turtle recreated in dark olive green wool felt: the whole surface covered in small rounded scale-like bumps (pebbled texture, like real reptile skin) with darker creases between them, and thin wavy yellow-green stripes running top to bottom that are EMBROIDERED with real thread (visible stitches, slightly raised). Visible felt fibers and fuzz. Stripes about as wide as in the reference, with darker edges. {END} {TILE}"),
dict(k='paja', t=99, n='Techo de paja (casita de Tortu)', p='hecha', piezas='2', donde='El techo de la casita del muelle de Tortu', ver='Muelle', tam='Se repite 5 × 3 veces sobre el techo', color='Color real', out='1024 × 1024',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 1024x1024, straight front view of a thatched roof. Realistic: overlapping horizontal rows of dry golden straw and reeds, each row a thick layer of individual stalks with visible ends, darker in the gaps between rows, some loose straws. Warm yellow, golden and light brown. {END} {TILE}"),
dict(k='mosaico', t=97, n='Mosaico (casita de Tortu)', p='hecha', piezas='1', donde='El piso de la casita del muelle', ver='Muelle', tam='Cuadritos pequeños, se repiten 5 × 5', color='Color real', out='1024 × 1024',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 1024x1024, straight top-down view of a floor of glazed ceramic tiles: 2 x 2 big square tiles in a checkerboard (soft red and soft green), each tile hand-made with a slightly uneven glossy glaze, small color variations, tiny bubbles and a few hairline crackles, separated by gray-brown grout lines along the image edges and through the middle. {END} {TILE}"),
dict(k='tablas', t=53, n='Tablas de madera del bosque', p='hecha', piezas='1 (pisos y escalones)', donde='Pisos y escalones de madera del Bosque Frondoso', ver='Bosque Frondoso', tam='Se repite sobre los pisos', color='Color real', out='1024 × 1024',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 1024x1024, straight top-down view of a wooden deck made of 8 horizontal planks of warm honey-brown wood. Realistic: clear wood grain, a few knots, slightly different shade per plank, worn edges, dark gaps between planks, small iron nail heads near the plank ends. {END} {TILE}"),
dict(k='meseta', t=52, n='Pared de piedra pastel de la meseta', p='media', piezas='1 (toda la orilla de la meseta)', donde='La pared que rodea la Meseta Champiñón', ver='Meseta Champiñón', tam='La altura de la imagen = la altura de la pared; se repite alrededor', color='Color real (el juego le pone sombra)', out='512 × 1024 (vertical)',
 nota='Capas de piedra de colores pastel, una encima de otra.',
 pr=f"Texture 512x1024 (portrait), straight front view of a cliff wall made of horizontal layers of pastel colored sandstone (lavender, peach, cream, light pink), like sedimentary rock strata. Realistic: each layer with its own grain, small erosion holes, cracks and chipped edges, slight overhangs between layers. {END} {TILE_H}"),
dict(k='asfalto', t=18, n='Asfalto de la pista de carreras', p='media', piezas='2', donde='La pista de carreras de los coches', ver='Pista', tam='Se repite a lo largo de la pista', color='Color real', out='512 × 512',
 nota='Asfalto gris con línea central blanca y orillas punteadas.',
 pr=f"Texture 512x512, straight top-down view of a race track road. Realistic asphalt: fine gray aggregate with small stones, a few patches and tiny cracks, a short white painted dashed center line in the middle running top to bottom, thin white dashed lines along the left and right edges, the paint slightly worn. {END} {TILE_V}"),
dict(k='arena_parque', t=86, n='Arena del parque', p='media', piezas='1', donde='El arenero del parque (columpios, sube y baja)', ver='Parque', tam='Se repite cada 4 m', color='Color real', out='1024 × 1024',
 nota='',
 pr=f"Texture 1024x1024, straight top-down view of playground sand. Realistic fine light sand (#ead8a4) with tiny grains, a few small pebbles, soft footprints and little ridges. {END} {TILE}"),
dict(k='piso_feria', t=148, n='Piso de la feria', p='media', piezas='1', donde='El piso redondo de la feria', ver='Feria', tam='Se estira una vez sobre todo el piso', color='Color real', out='1024 × 1024',
 nota='No se repite: círculos cosidos alrededor del centro.',
 pr=f"Square image 1024x1024, straight top-down view of a round fair floor made of sand-beige felt fabric, with 5 concentric circles of stitched seams (brown thread, dashed) around the center, the fabric slightly puffy between seams like a quilt. Realistic fabric: matted fibers, fuzz, small pills. {LIGHT} {CLEAN} {REF}"),
dict(k='lona', t=87, n='Lona del trampolín', p='media', piezas='1', donde='La lona del trampolín gigante', ver='Parque', tam='Se estira una vez', color='Color real', out='1024 × 1024',
 nota='No se repite: lona negra con dos círculos cosidos.',
 pr=f"Square image 1024x1024, straight top-down view of a trampoline mat: dark charcoal woven polypropylene fabric with a tight crisscross weave visible up close, two concentric dashed circles stitched in light beige thread around the center. Realistic. {LIGHT} {CLEAN} {REF}"),
dict(k='globos', t=118, n='Tela de los globos aerostáticos', p='media', piezas='6 globos', donde='Los 6 globos aerostáticos', ver='Globos', tam='Se estira una vez sobre cada globo', color='Color real (cada globo tiene sus colores)', out='1024 × 512 (horizontal)',
 nota='Hay 6 combinaciones de colores; con una de ejemplo basta y yo saco las demás.',
 pr=f"Texture 1024x512 (landscape), straight front view of hot air balloon fabric made of felt: vertical panels alternating red and yellow, joined by stitched seams with slight puckering, a thin white horizontal band near the bottom. Realistic fabric: fibers, fuzz, small wrinkles. {END} {TILE_H}"),
dict(k='mimbre', t=117, n='Canasta de mimbre (globos)', p='media', piezas='6', donde='Las canastas de los globos aerostáticos', ver='Globos', tam='Se repite 4 veces alrededor de la canasta', color='Color real', out='512 × 512',
 nota='',
 pr=f"Texture 512x512, straight front view of a woven wicker basket. Realistic: thick round rattan strands woven over and under, warm light brown and honey tones, darker in the gaps between strands. {END} {TILE}"),
dict(k='muelle_estanque', t=106, n='Tabla del muelle del estanque', p='media', piezas='1', donde='El muelle del estanque del bosque (donde pescas con Gavin)', ver='Bosque Frondoso', tam='Una tabla larga', color='Color real (el juego le pone sombra)', out='1024 × 256 (alargada)',
 nota='',
 pr=f"Texture 1024x256 (wide), straight top-down view of one long pale weathered wooden plank. Realistic: bleached cream-beige wood with clear wavy grain, two small knots, fine cracks along the grain. {END} {TILE_H}"),
# ---------- BAJA ----------
dict(k='remolino', t=35, n='Remolino de dulce (castillo)', p='baja', piezas='32', donde='Las paletas de remolino del castillo', ver='Inicio', tam='Pequeña', color='Color real', out='512 × 512', nota='Ya se ve bien; mejorarla cambiaría poco.',
 pr=f"Square image 512x512, straight front view of a round swirl lollipop: a rainbow spiral (red, orange, yellow, green, blue) on white, glossy hard candy with small reflections and tiny bubbles, centered and filling the whole image. Realistic. {LIGHT} {CLEAN} {REF}"),
dict(k='baston', t=36, n='Bastón de caramelo (castillo)', p='baja', piezas='36', donde='Los bastones de caramelo del castillo', ver='Inicio', tam='Pequeña', color='Color real', out='256 × 1024 (vertical)', nota='Ya se ve bien; mejorarla cambiaría poco.',
 pr=f"Texture 256x1024 (tall), straight front view of a candy cane surface: diagonal red stripes on white, glossy hard candy with small reflections. Realistic. {END} {TILE}"),
dict(k='cubos_abc', t=301, n='Cubos de letras (Valle de los minijuegos)', p='baja', piezas='63', donde='Los cubos de letras del Valle', ver='Valle de los minijuegos', tam='Pequeña', color='Color real', out='—', nota='Tiene letras y números dibujados: mejor no cambiarla (la IA suele deformar las letras).', pr=None),
]
NO=[('Letreros con letras','Se dibujan solos en español o inglés según el idioma; con IA las letras salen chuecas.'),
('Brillos, sol, luna, estrellas, luces','Son manchitas de luz difuminadas; no ganan nada.'),
('Flechas, placas de los minijuegos, dianas, marcadores','Son dibujos sencillos que deben verse claros desde lejos.'),
('Banderas y el mapa','Tienen que ser exactos.'),
('Redes, abanicos de mar, huellas, charcos','Son «recortes» en blanco y negro (solo dicen qué parte se ve); la IA no los hace bien.'),
('Agua, cielo, nubes y arena del desierto','No son imágenes: se calculan con fórmulas en la tarjeta de video.')]
