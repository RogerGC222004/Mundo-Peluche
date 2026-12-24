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
SIN_TXT="No objects on top, no watermark, no border, no vignette, no perspective."
BLANK="Completely blank: no letters, no numbers, no symbols (the game writes on top)."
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
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296, versión v3 que se repite bien).',
 pr=f"Seamless tileable texture, 1024x1024, straight top-down view, covering about 2 x 2 meters of a huge flat cake top. Milk chocolate frosting spread evenly: many small random spatula marks and soft ridges going in different directions, all about the same size. IMPORTANT: no big swirl, no circles, no center point, no large shapes and no darker or lighter areas — the texture must look the same everywhere so it can repeat many times on a big floor without anyone noticing the repetition. Chocolate shavings and colorful sugar sprinkles (pink, yellow, blue, green, white) scattered evenly and randomly over the whole image: no clusters and no empty areas. Realistic and appetizing, like a bakery photo. {END} {TILE}"),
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
dict(k='meseta', t=52, n='Pared de piedra pastel de la meseta', p='hecha', piezas='1 (toda la orilla de la meseta)', donde='La pared que rodea la Meseta Champiñón', ver='Meseta Champiñón', tam='La altura de la imagen = la altura de la pared; se repite alrededor', color='Color real (el juego le pone sombra)', out='512 × 1024 (vertical)',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 512x1024 (portrait), straight front view of a cliff wall made of horizontal layers of pastel colored sandstone (lavender, peach, cream, light pink), like sedimentary rock strata. Realistic: each layer with its own grain, small erosion holes, cracks and chipped edges, slight overhangs between layers. {END} {TILE_H}"),
dict(k='asfalto', t=18, n='Asfalto de la pista de carreras', p='hecha', piezas='2', donde='La pista de carreras de los coches', ver='Pista', tam='Se repite a lo largo de la pista', color='Color real', out='512 × 512',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 512x512, straight top-down view of a race track road. Realistic asphalt: fine gray aggregate with small stones, a few patches and tiny cracks, a short white painted dashed center line in the middle running top to bottom, thin white dashed lines along the left and right edges, the paint slightly worn. {END} {TILE_V}"),
dict(k='arena_parque', t=86, n='Arena del parque', p='hecha', piezas='1', donde='El arenero del parque (columpios, sube y baja)', ver='Parque', tam='Se repite cada 4 m', color='Color real', out='1024 × 1024',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 1024x1024, straight top-down view of playground sand. Realistic fine light sand (#ead8a4) with tiny grains, a few small pebbles, soft footprints and little ridges. {END} {TILE}"),
dict(k='piso_feria', t=148, n='Piso de la feria', p='hecha', piezas='1', donde='El piso redondo de la feria', ver='Feria', tam='Se estira una vez sobre todo el piso', color='Color real', out='1024 × 1024',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Square image 1024x1024, straight top-down view of a round fair floor made of sand-beige felt fabric, with 5 concentric circles of stitched seams (brown thread, dashed) around the center, the fabric slightly puffy between seams like a quilt. Realistic fabric: matted fibers, fuzz, small pills. {LIGHT} {CLEAN} {REF}"),
dict(k='lona', t=87, n='Lona del trampolín', p='hecha', piezas='1', donde='La lona del trampolín gigante', ver='Parque', tam='Se estira una vez', color='Color real', out='1024 × 1024',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Square image 1024x1024, straight top-down view of a trampoline mat: dark charcoal woven polypropylene fabric with a tight crisscross weave visible up close, two concentric dashed circles stitched in light beige thread around the center. Realistic. {LIGHT} {CLEAN} {REF}"),
dict(k='globos', t=118, n='Tela de los globos aerostáticos', p='hecha', piezas='6 globos', donde='Los 6 globos aerostáticos', ver='Globos', tam='Se estira una vez sobre cada globo', color='Color real (cada globo tiene sus colores)', out='1024 × 512 (horizontal)',
 nota='Puesta solo en el globo rojo y amarillo (v296). Los otros 5 globos siguen con su tela de antes; si quieres, pide la misma tela con sus colores: azul y blanco, verde y amarillo, morado y rosa clarito, naranja y azul, rosa y blanco.',
 pr=f"Texture 1024x512 (landscape), straight front view of hot air balloon fabric made of felt: vertical panels alternating red and yellow, joined by stitched seams with slight puckering, a thin white horizontal band near the bottom. Realistic fabric: fibers, fuzz, small wrinkles. {END} {TILE_H}"),
dict(k='mimbre', t=117, n='Canasta de mimbre (globos)', p='hecha', piezas='6', donde='Las canastas de los globos aerostáticos', ver='Globos', tam='Se repite 4 veces alrededor de la canasta', color='Color real', out='512 × 512',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 512x512, straight front view of a woven wicker basket. Realistic: thick round rattan strands woven over and under, warm light brown and honey tones, darker in the gaps between strands. {END} {TILE}"),
dict(k='muelle_estanque', t=106, n='Tabla del muelle del estanque', p='hecha', piezas='1', donde='El muelle del estanque del bosque (donde pescas con Gavin)', ver='Bosque Frondoso', tam='Una tabla larga', color='Color real (el juego le pone sombra)', out='1024 × 256 (alargada)',
 nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Texture 1024x256 (wide), straight top-down view of one long pale weathered wooden plank. Realistic: bleached cream-beige wood with clear wavy grain, two small knots, fine cracks along the grain. {END} {TILE_H}"),
# ---------- RONDA 2 (8 dic): cosas que hoy son fieltro de un color o texturas que faltaban ----------
dict(k='corteza', t='corteza', n='Corteza de los árboles', p='hecha', piezas='Muchos árboles', donde='Los troncos y ramas de los árboles de toda la isla y del Bosque Frondoso', ver='Cualquier lugar; Bosque Frondoso', tam='Se repite a lo largo de cada tronco', color='Color real (café)', out='1024 × 1024',
 nota='Ya está puesta en «Peluche mejorado» (v296): troncos de la isla, del bosque, palmeras y del árbol de las mascotas.',
 pr=f"Texture 1024x1024, straight front view of tree bark on a trunk, with the grain running from top to bottom. Realistic warm brown bark (#9a6b45 average) with deep vertical furrows, rough ridges between them, small knots and a few flakes of loose bark. {END} {TILE}"),
dict(k='hojas', t='hojas', n='Hojas de las copas de los árboles', p='hecha', piezas='Muchos árboles', donde='Las copas redondas de los árboles (verdes, rosas, amarillas…)', ver='Cualquier lugar', tam='Se estira sobre cada bolita de la copa', color='Gris (cada árbol le pone su color: verde, rosa, amarillo)', out='1024 × 1024',
 nota='Ya está puesta en «Peluche mejorado» (v296), un poco suavizada para que las copas no se vean muy oscuras. Cada árbol conserva su color.',
 pr=f"Texture 1024x1024, straight view of a dense mass of small rounded leaves seen from outside a tree crown, overlapping in layers, each leaf with a visible central vein, darker gaps between them. No branches, no sky showing through. {GRIS} {END} {TILE}"),
dict(k='roca_isla', t='roca_isla', n='Rocas de la isla', p='hecha', piezas='Muchas rocas', donde='Las rocas y piedras sueltas de toda la isla (no la mina)', ver='Cualquier lugar', tam='Se estira sobre cada roca', color='Gris (el juego le pone su color lavanda grisáceo)', out='1024 × 1024',
 nota='Ya está puesta en «Peluche mejorado» (v296).',
 pr=f"Texture 1024x1024, straight view of a smooth weathered boulder surface: rounded by rain and wind, fine grain, a few shallow cracks, small lichen-like spots and tiny pits. {GRIS} {END} {TILE}"),
dict(k='ladrillo', t='ladrillo', n='Ladrillo (tu casita)', p='hecha', piezas='Los bloques de ladrillo que pongas', donde='El material «Ladrillo» de La casita y Construir', ver='Tu casita', tam='Unas 8 hileras de ladrillos por imagen', color='Color real', out='1024 × 1024',
 nota='Ya está puesta (v296). Recorté la imagen en una junta para que los ladrillos coincidan al repetirse.',
 pr=f"Texture 1024x1024, straight front view of a red brick wall: 8 rows of bricks in a running bond, each brick a slightly different red (#c8553d, #b84a35, #d0634a), light cream mortar lines, chipped corners, small holes and a fine sandy grain. {END} {TILE}"),
dict(k='tejas', t='tejas', n='Tejas (tu casita)', p='hecha', piezas='Los techos que pongas', donde='Los materiales «Tejas rojas, azules, verdes y moradas» de La casita y Construir', ver='Tu casita', tam='Unas 4 hileras de tejas por imagen', color='Color real (roja; yo saco las azules, verdes y moradas pintándola)', out='1024 × 1024',
 nota='Ya está puesta (v296): la roja tal cual y las azules, verdes y moradas pintadas a partir de ella.',
 pr=f"Texture 1024x1024, straight front view of a roof covered with rounded clay tiles in overlapping rows (fish-scale shape), 4 rows, each tile glazed red (#d8463a) with darker red (#a8322a) shadows between rows, small chips and color variation. {END} {TILE}"),
dict(k='piedra_casa', t='piedra_casa', n='Piedra (tu casita)', p='hecha', piezas='Los bloques de piedra que pongas', donde='El material «Piedra» de La casita y Construir', ver='Tu casita', tam='Se repite sobre cada bloque', color='Gris (el juego le pone su gris)', out='1024 × 1024',
 nota='Ya está puesta en «Peluche mejorado» (v296).',
 pr=f"Texture 1024x1024, straight front view of a wall made of cut stone blocks of different sizes fitted together, thin mortar joints, slightly rough faces with chisel marks and small chips. {GRIS} {END} {TILE}"),
dict(k='nieve', t='nieve', n='Nieve (muñecos y montones)', p='hecha', piezas='Muñecos de nieve y montones', donde='Los muñecos de nieve y la nieve en Isla Invierno', ver='Isla Invierno', tam='Se estira sobre cada pieza', color='Casi blanca', out='1024 × 1024',
 nota='Ya está puesta en «Peluche mejorado» (v296): muñecos y montones de nieve.',
 pr=f"Texture 1024x1024, straight view of packed fresh snow: fine powdery grains, small clumps, soft dents, a few tiny ice crystals that sparkle. Colors: white with very light blue-gray shadows. {END} {TILE}"),
dict(k='hongo', t='hongo', n='Sombrero de los hongos', p='hecha', piezas='Hongos de la Meseta Champiñón', donde='Los sombreros de los hongos y peluchitos hongo', ver='Meseta Champiñón', tam='Se estira sobre cada sombrero', color='Gris (cada hongo tiene su color)', out='1024 × 1024',
 nota='Ya está puesta (v296) en los sombreros de los peluchitos hongo. Los hongos gigantes comparten material con el piso de la meseta, así que esos se quedan como estaban.',
 pr=f"Texture 1024x1024, straight view of a mushroom cap surface up close: soft velvety skin with fine radial fibers, tiny bumps and subtle blotches, slightly glossy. No spots. {GRIS} {END} {TILE}"),
dict(k='gusanito', t=37, n='Gusanitos de dulce (castillo)', p='hecha', piezas='28', donde='Los gusanitos de gomita de colores del castillo de pastel', ver='Inicio', tam='Larga y delgadita: se enrolla alrededor de cada gusanito', color='Color real', out='1024 × 128 (muy alargada)',
 nota='Ya está puesta en «Peluche mejorado» (v296).',
 pr=f"Texture 1024x128 (very wide), straight view of a sour gummy worm candy: 10 stripes of color across the width in this order: red, yellow, green, blue, purple, red, yellow, green, blue, purple, soft translucent gummy with a coating of tiny sugar crystals that sparkle. {END} {TILE_H}"),
dict(k='tortu_traje', t=101, n='Piel de tortuga (Cuco y disfraz de Tortu)', p='media', piezas='Cuco (cabeza, patas y cola) y el disfraz de Tortu', donde='La piel de Cuco, la tortuga gigante, y el disfraz de tortuga de Tortu (los dos usarán esta misma)', ver='Muelle', tam='Se repite sobre cada pieza', color='Color real', out='1024 × 1024',
 nota='Como la piel de una tortuga de orejas rojas: verde olivo con muchas rayitas amarillas onduladas. Una sola imagen para Cuco y el disfraz de Tortu. La mancha roja de la cabeza la sigue poniendo el juego.',
 pr=f"Texture 1024x1024, straight top-down view, extreme close-up of the skin of a real red-eared slider turtle (neck and legs): olive green skin covered in many thin, wavy, roughly parallel yellow and yellow-green stripes running in the same direction, each stripe outlined with a fine dark green-black line, some stripes branching or merging. The whole surface has a fine pebbled texture of tiny flat scales and small wrinkles, slightly glossy. No red patch, no eye, no shell, no background. Realistic photo detail but cheerful colors. {END} {TILE}"),
dict(k='tortu_mancha', t='tortu_mancha', n='Mancha roja de la cabeza (Cuco y Tortu)', p='media', piezas='2 por cabeza (Cuco y Tortu)', donde='La mancha roja detrás de cada ojo de Cuco y del disfraz de Tortu (sus «orejas rojas»)', ver='Muelle', tam='Una vez a cada lado de la cabeza', color='Color real', out='512 × 512',
 nota='Va junto con la «Piel de tortuga»: el juego pone la piel en toda la cabeza y encima esta mancha a cada lado. Las orillas de la imagen deben ser solo piel rayada (sin mancha), para que se junte sin que se note.',
 pr=f"Texture 512x512, straight view, extreme close-up of the side of a real red-eared slider turtle's head: the famous red-orange ear patch in the center, an elongated soft oval about one third of the image wide and two thirds tall, standing vertically, with slightly irregular natural edges. Around it, olive green skin with thin wavy yellow and yellow-green stripes running from top to bottom, each outlined with a fine dark line, the stripes curving gently around the red patch. Fine pebbled skin texture with tiny flat scales, slightly glossy. The outer border of the image must be only striped green skin (no red near the edges) so it blends into the rest of the skin. No eye, no mouth, no shell, no background. Realistic photo detail but cheerful colors. {END}"),
# ---------- BAJA ----------
dict(k='remolino', t=35, n='Remolino de dulce (castillo)', p='hecha', piezas='32', donde='Las paletas de remolino del castillo', ver='Inicio', tam='Pequeña', color='Color real', out='512 × 512', nota='Ya está puesta en el estilo «Peluche mejorado» (v296). El texto queda por si quieres otra versión.',
 pr=f"Square image 512x512, straight front view of a round swirl lollipop: a rainbow spiral (red, orange, yellow, green, blue) on white, glossy hard candy with small reflections and tiny bubbles, centered and filling the whole image. Realistic. {LIGHT} {CLEAN} {REF}"),
dict(k='baston', t=36, n='Bastón de caramelo (castillo)', p='hecha', piezas='36', donde='Los bastones de caramelo del castillo', ver='Inicio', tam='Pequeña', color='Color real', out='256 × 1024 (vertical)', nota='Ya está puesta en el estilo «Peluche mejorado» (v296, versión v3 que se repite bien).',
 pr=f"Seamless tileable texture, 1024x1024, straight front view of a candy cane surface: diagonal stripes at exactly 45 degrees, alternating red and white, all exactly the same width, exactly 4 red and 4 white stripes across the image. The stripes MUST continue perfectly when the image is repeated: a stripe that leaves the right edge enters again at the left edge at the same height, and a stripe that leaves the bottom continues at the top. Glossy hard candy with small reflections, tiny air bubbles and fine pulled-sugar lines along each stripe. Realistic. {END} {TILE}"),
dict(k='cubos_abc', t=301, n='Cubos de letras (sin letra)', p='media', piezas='63', donde='Los cubos de letras y números del Valle y del inicio', ver='Valle de los minijuegos, Inicio', tam='Pequeña (cada cara mide menos de 1 m)', color='Gris (el juego le pone el color de cada cubo)', out='1024 × 1024', nota='La IA hace la cara del cubo sin letra; yo pongo la letra o el número encima.', pr=f"Square image 1024x1024, straight front view of one face of a wooden toy alphabet block filling the whole image: a raised border frame around the edge and a smooth slightly recessed center panel, painted light gray (the game adds the color), with wood grain showing through the paint and small worn chips on the edges. {BLANK} {DET} {LIGHT} {SIN_TXT} {REF}"),
]
# ---------- PLANETAS (ronda 5, 8 dic): el suelo de cada tipo de planeta y algunos adornos ----------
# El juego le pone a cada planeta su tono (cada planeta del mismo tipo puede ser de otro color), así que la imagen da el detalle; el color se ajusta solo.
PL_C='Color real (el juego le pone el tono de cada planeta)'
def PL(k,n,tam,pr,nota=None): return dict(k='pl_'+k, t='pl_'+k, n='Suelo del planeta de '+n, p='planeta', piezas='Todo el suelo de esos planetas', donde=f'El suelo de todos los planetas de {n} (al caminar en ellos)', ver=f'En el espacio: aterriza en un planeta de {n}', tam=tam, color=PL_C, out='1024 × 1024', nota=nota, pr=pr)
T7='Cada imagen cubre unos 7 × 7 m de suelo y se repite'
PLE=[
PL('pastel','pastel',T7,f"Texture 1024x1024, straight top-down view of the top of a giant frosted cake. Smooth whipped vanilla buttercream frosting, very light (almost white), with soft spatula ridges and small swirls all about the same size (no big swirl, no center point), evenly scattered with about 150 rainbow sprinkles (thin long jimmies in red, yellow, green, blue and purple, each about 1/40 of the image width) lying in random directions, and a few tiny piped cream dots. {END} {TILE}"),
PL('galleta','galleta',T7,f"Texture 1024x1024, straight top-down view of the surface of a giant baked cookie. Golden-brown cookie dough with small cracks, darker toasted spots, tiny bumps and crumbs, with about 40 embedded dark chocolate chips (each about 1/25 of the image width) spread evenly. {END} {TILE}"),
PL('sandia','sandía','Cada imagen cubre unos 16 × 16 m de suelo y se repite',f"Texture 1024x1024, straight top-down view of watermelon rind skin. Light green background with exactly 4 wide wavy dark green stripes running from the top edge to the bottom edge, evenly spaced, with fine pores and a slightly waxy surface. {END} {TILE}"),
PL('queso','queso',T7,f"Texture 1024x1024, straight top-down view of the cut surface of a giant yellow Swiss-type cheese. Smooth, slightly waxy cheese with about 25 round holes (eyes) of different sizes, some shallow and some deep with soft shadows inside, a few hairline cracks. {END} {TILE}"),
PL('helado','helado',T7,f"Texture 1024x1024, straight top-down view of a field of soft melting ice cream. 4 wide horizontal bands with wavy edges, all the same height: strawberry pink, mint green, blueberry blue and vanilla cream. Creamy surface with small scoop marks, tiny ice crystals and a few chocolate flakes. {END} {TILE}"),
PL('chocolate','chocolate','Cada imagen cubre unos 10 × 10 m de suelo y se repite',f"Texture 1024x1024, straight top-down view of a giant milk chocolate bar: a perfect grid of exactly 4 x 4 square segments, each segment slightly raised with beveled edges, separated by straight grooves. The grooves along the image edges are cut in half so the grid continues perfectly when the image repeats. Glossy tempered chocolate with subtle reflections and a few tiny scratches. {END} {TILE}"),
PL('gomita','gomita',T7,f"Texture 1024x1024, straight top-down close-up of the surface of a giant soft gummy candy coated in sugar: translucent jelly with a soft inner glow, covered evenly with sparkling coarse sugar crystals and a few small air bubbles. {END} {TILE}"),
PL('algodon','algodón de azúcar',T7,f"Texture 1024x1024, straight top-down view of a thick bed of pink cotton candy: fine spun sugar threads forming fluffy wisps and soft tufts, airy with tiny gaps between them, evenly fluffy everywhere. {END} {TILE}"),
PL('pan','pan',T7,f"Texture 1024x1024, straight top-down view of the crust of a giant loaf of bread: golden-brown crust with darker baked spots, a few long scoring cracks that show lighter soft bread inside, a light dusting of flour and small crumbs, all evenly spread. {END} {TILE}"),
PL('malvavisco','malvavisco',T7,f"Texture 1024x1024, straight top-down view of a soft marshmallow surface: pillowy and squishy, matte white with very light pink tints, dusted with fine powdered sugar, gentle dimples and soft folds. {END} {TILE}"),
PL('caramelo','caramelo','Cada imagen cubre unos 12 × 12 m de suelo y se repite',f"Seamless tileable texture 1024x1024, straight top-down view of a glossy hard caramel candy surface: orange amber candy with diagonal white stripes at exactly 45 degrees, exactly 4 white stripes across the image, all the same width. The stripes MUST continue across the edges so the texture repeats perfectly. Smooth glassy candy with tiny bubbles and small reflections. {END} {TILE}"),
PL('bosque','bosque',T7,f"Texture 1024x1024, straight top-down view of lush meadow ground: dense short grass blades in slightly different greens, a few clover leaves and tiny bits of soil showing between them, the same density everywhere. {END} {TILE}"),
PL('desierto','arena',T7,f"Texture 1024x1024, straight top-down view of desert sand: fine golden sand with regular wind ripples running horizontally across the whole image (about 14 ripples), soft shadows in the ripple troughs, a few tiny pebbles. {END} {TILE}"),
PL('hielo','hielo',T7,f"Texture 1024x1024, straight top-down view of thick frozen ice ground: pale blue-white ice with white crack lines, trapped air bubbles, patches of frost and a little powdery snow. {END} {TILE}"),
PL('lava','lava',T7,f"Texture 1024x1024, straight top-down view of cooled black volcanic rock (basalt): rough porous surface with small gas holes, ropey folded flows, a few cracks. Dark gray to black; no glowing parts (the game adds the glowing lava cracks on top). {END} {TILE}"),
PL('oceano','agua (sus islitas)',T7,f"Texture 1024x1024, straight top-down view of a sandy sea shore: damp light beige sand with gentle ripple marks running horizontally, tiny shell fragments and a few small pebbles. {END} {TILE}"),
PL('cristal','cristal',T7,f"Texture 1024x1024, straight top-down view of ground made of crystal: a tightly packed field of flat-topped amethyst and quartz crystals, sharp faceted edges, light purple and lavender with clear sparkling facets and small cracks. {END} {TILE}"),
PL('hongos','hongos',T7,f"Texture 1024x1024, straight top-down view of a magical mushroom forest floor: soft spongy moss and lichen, a few tiny mushrooms lying flat, scattered small white spore dots and darker purple patches. {END} {TILE}"),
PL('nubes','nubes',T7,f"Texture 1024x1024, straight top-down view of the soft top of a cloud: dense fluffy white puffs like cotton wool, very soft and billowy, light gray-blue shading between the puffs. {END} {TILE}"),
PL('roca','roca',T7,f"Texture 1024x1024, straight top-down view of rocky alien ground: gray stone with gravel, pebbles of different sizes, flat cracked rock slabs and fine dust. {END} {TILE}",nota='También se usaría en los asteroides.'),
PL('metal','metal',T7,f"Texture 1024x1024, straight top-down view of a steel floor: a grid of exactly 4 x 4 square brushed metal plates separated by thin dark seams, four round rivets near the corners of each plate, light scratches and small dents. The seams along the image edges are cut in half so the grid continues perfectly when the image repeats. {END} {TILE}"),
PL('pantano','pantano',T7,f"Texture 1024x1024, straight top-down view of swamp ground: dark wet mud with patches of green moss and algae, small roots, fallen twigs and a few reed blades. No water puddles. {END} {TILE}"),
PL('tela','tela','Cada imagen cubre unos 8 × 8 m de suelo y se repite',f"Texture 1024x1024, straight top-down view of a patchwork quilt: exactly 4 x 4 square patches of different cotton fabrics in red, blue, yellow and green (repeating order), each patch with its own weave or a small print, joined by white dashed running stitches, slightly puffy like a quilt. The patches along the image edges continue when the image repeats. {END} {TILE}"),
PL('flores','flores',T7,f"Texture 1024x1024, straight top-down view of a wildflower meadow: short green grass full of tiny flowers in pink, yellow, purple and white, evenly scattered. {END} {TILE}"),
PL('otono','otoño',T7,f"Texture 1024x1024, straight top-down view of a forest floor covered in fallen autumn leaves: overlapping maple and oak leaves in orange, red, yellow and brown, some dry and curled. {END} {TILE}"),
PL('juguetes','juguetes',T7,f"Texture 1024x1024, straight top-down view of a giant plastic toy building plate: exactly 8 x 8 round studs in a perfect grid, glossy smooth plastic in one light red color, soft reflections on each stud and small scratches. No logos or letters on the studs. {END} {TILE}"),
PL('playa','playa tropical',T7,f"Texture 1024x1024, straight top-down view of tropical beach sand: soft very light cream sand with gentle ripples, tiny pink and white shell pieces and small bits of coral. {END} {TILE}"),
PL('luciernagas','noche de luciérnagas',T7,f"Texture 1024x1024, straight top-down view of a forest floor at night: dark short grass and moss with small dew drops and a few tiny fallen leaves. Dark colors (deep teal and green). No light sources (the game adds the fireflies). {END} {TILE}"),
dict(k='pd_cactus', t='pd_cactus', n='Cactus (planetas de arena)', p='planeta', piezas='Los cactus de los planetas de arena', donde='Los cactus de los planetas de arena', ver='En el espacio: aterriza en un planeta de arena', tam='Se estira sobre cada cactus', color='Color real', out='1024 × 1024', nota='Los demás adornos de los planetas (árboles, hongos, rocas, galletas, quesos…) usarán las texturas que ya hiciste.',
 pr=f"Texture 1024x1024, straight front view of the skin of a green saguaro cactus: vertical ribs running from top to bottom with small tufts of white spines along each rib, waxy green skin with subtle lighter and darker stripes. {END} {TILE}"),
dict(k='pd_cono', t='pd_cono', n='Barquillo (planetas de helado)', p='planeta', piezas='Los conos de helado de los planetas de helado', donde='Los conos de barquillo de los planetas de helado', ver='En el espacio: aterriza en un planeta de helado', tam='Se estira sobre cada cono', color='Color real', out='1024 × 1024', nota=None,
 pr=f"Texture 1024x1024, straight front view of a waffle ice cream cone surface: golden-brown baked waffle with a diamond crisscross grid pattern, slightly crispy with small darker toasted edges. {END} {TILE}"),
dict(k='pd_cristal', t='pd_cristal', n='Cristales (planetas de cristal y de hielo)', p='planeta', piezas='Los picos de cristal y de hielo de esos planetas', donde='Los picos de cristal (cristal) y de hielo (hielo)', ver='En el espacio: aterriza en un planeta de cristal o de hielo', tam='Se estira sobre cada pico', color='Gris (el juego le pone el color de cada planeta)', out='1024 × 1024', nota=None,
 pr=f"Texture 1024x1024, straight view of the surface of a big crystal: smooth flat facets with sharp edges, internal fractures, cloudy inclusions and small sparkles. {GRIS} {END} {TILE}"),
]
E+=PLE
# ---------- ISLA: lo que faltaba (ronda 5, 8 dic): cosas que todavía se ven con la textura de antes ----------
def IS(k,n,p,piezas,donde,ver,tam,color,out,pr,nota=None): return dict(k='is_'+k, t='is_'+k, n=n, p=p, piezas=piezas, donde=donde, ver=ver, tam=tam, color=color, out=out, nota=nota, pr=pr)
ISE=[
IS('boton','Placa dorada para empezar los juegos','alta','73 placas','Las placas redondas del piso donde te paras para jugar (feria, minijuegos, valle…)','Feria, Valle de los minijuegos','Se estira una vez sobre cada placa (1 m)','Color real','1024 × 1024',
 f"Square image 1024x1024, straight top-down view of a round golden floor plate where players stand to start a game, centered and filling the circle. Slightly domed plate of golden fabric-covered padding with soft sheen, a ring of thick dark-gold stitches (dashed) near the edge, and a big glossy red play triangle pointing right in the center, slightly raised like a sewn patch. Outside the circle: plain white. {DET} {LIGHT} {SIN_TXT} {REF}"),
IS('puzzle','Tapete de foami (carritos chocones y aeropuerto)','alta','3 pisos grandes','El piso de los carritos chocones y los pisos de colores del aeropuerto','Carritos chocones, Aeropuerto','Se repite cada 5 m','Color real','1024 × 1024',
 f"Texture 1024x1024, straight top-down view of a kids' play floor made of interlocking EVA foam puzzle tiles, exactly 6 x 6 tiles, each tile a different bright pastel color (pink, yellow, sky blue, mint green, orange, lilac), matte foam with a fine bumpy surface, tight seams with the puzzle tabs clearly visible. {END} {TILE}",
 nota='Las rayas blancas del círculo de los carritos chocones las pongo yo encima.'),
IS('tapete','Tapete redondo de arcoíris (cojines musicales y rebote)','alta','2 pisos','El piso redondo de Cojines musicales y el de Rebote sobre pelotas','Cojines musicales, Rebote sobre pelotas','Se estira una vez sobre el piso (20–26 m)','Color real','1024 × 1024',
 f"Square image 1024x1024, straight top-down view of a big round quilted rug, centered and filling the circle: 7 concentric rings of felt in rainbow colors (red, orange, yellow, green, blue, indigo, purple from the outside in, with a small yellow center), each ring slightly puffy like a quilt and separated by white dashed stitches. Real felt with fibers and small fuzz. Outside the circle: plain white. {DET} {LIGHT} {SIN_TXT} {REF}"),
IS('banda','Banda transportadora (Banda en el aire)','media','1','La banda que te lleva en el minijuego Banda en el aire','Banda en el aire','Se repite a lo largo de la banda','Color real','1024 × 1024',
 f"Texture 1024x1024, straight top-down view of a light gray rubber conveyor belt: fine horizontal ribs, a slightly worn matte surface, and 2 big white painted chevron arrows pointing down, one above the other, centered horizontally. {END} {TILE_V}"),
IS('helipuerto','Helipuerto del aeropuerto','media','1','El helipuerto redondo del aeropuerto','Aeropuerto','Se estira una vez (25 m)','Color real','1024 × 1024',
 f"Square image 1024x1024, straight top-down view of a round helipad, centered and filling the circle: dark gray asphalt with fine grain and small cracks, a big white painted letter H in the center, and a ring of painted segments around the edge in rainbow colors (red, orange, yellow, green, blue, purple). The paint is slightly worn. Outside the circle: plain white. No other letters. {DET} {LIGHT} {SIN_TXT} {REF}"),
IS('cohete_base','Plataforma del cohete','media','1','La plataforma redonda de donde despega el cohete','Cohete','Se estira una vez (13 m)','Color real','1024 × 1024',
 f"Square image 1024x1024, straight top-down view of a rocket launch pad: a grid of riveted light gray steel floor plates (4 x 4), scuffed, with dark soot marks in the center, a thick yellow painted ring and a big dark gray painted letter H in the middle. No other letters. {DET} {LIGHT} {SIN_TXT} {REF}"),
IS('vela','Vela del barco (embarcadero)','media','1','La vela del barco del embarcadero','Embarcadero','Se estira una vez sobre la vela','Color real','1024 × 1024',
 f"Square image 1024x1024, straight front view of a boat sail filling the whole image: cream canvas sailcloth with visible weave, thin dashed seams running top to bottom, a wide red stripe across the upper third and a big yellow sun emblem sewn on as a patch in the lower half. Slightly wrinkled. {DET} {LIGHT} {SIN_TXT} {REF}"),
IS('mantel','Mantel de picnic (cuadros)','media','3 manteles','Los manteles de picnic de cuadritos (rojo, azul y amarillo)','Lago de los patitos','Se estira una vez sobre cada mantel','Color real (rojo; el azul y el amarillo los pinto yo)','1024 × 1024',
 f"Square image 1024x1024, straight top-down view of a red and white gingham picnic blanket filling the whole image: woven cotton with 8 x 8 checks, visible weave, soft wrinkles, and a white dashed stitched hem along all four edges. {DET} {LIGHT} {SIN_TXT} {REF}"),
IS('pelota_playa','Pelotas de playa (Rebote sobre pelotas)','media','Las pelotas grandes del minijuego','Las pelotas de colores de Rebote sobre pelotas','Rebote sobre pelotas','Se envuelve alrededor de cada pelota','Color real','1024 × 512 (horizontal)',
 f"Texture 1024x512 (landscape), straight view of the unwrapped surface of a beach ball (it wraps around a sphere): 6 vertical panels of the same width in this order: red, yellow, blue, green, white, purple. Shiny vinyl with soft reflections, small wrinkles and thin welded seams between panels. {END} {TILE_H}"),
IS('panza','Panza de tortuga (disfraz de Tortu)','media','1','La panza del disfraz de tortuga de Tortu','Muelle','Se estira una vez sobre la panza','Color real','512 × 768 (vertical)',
 f"Texture 512x768 (portrait), straight front view of a turtle belly (plastron) made of mustard-yellow felt, filling the whole image: rectangular plates separated by sunken dashed stitched seams in darker brown thread (3 horizontal seams and one vertical seam down the middle). Real felt with fibers and small fuzz. {END}",
 nota='El resto del disfraz de Tortu (piel y caparazón) usará las de Cuco que ya hiciste.'),
IS('futbol','Balón de fútbol','baja','1','El balón de la cancha de fútbol','Cancha de fútbol','Se envuelve alrededor del balón','Color real','1024 × 512 (horizontal)',
 f"Texture 1024x512 (landscape), the unwrapped surface of a classic soccer ball as an equirectangular map (it wraps around a sphere): white leather panels and black pentagon panels, with stitched seams between them. {END} {TILE_H}"),
IS('beisbol','Pelota de béisbol','baja','1','La pelota del campo de béisbol','Campo de béisbol','Se envuelve alrededor de la pelota','Color real','1024 × 512 (horizontal)',
 f"Texture 1024x512 (landscape), the unwrapped surface of a baseball (it wraps around a sphere): off-white leather with fine grain and two red stitched seams that curve in waves across the image. {END} {TILE_H}"),
IS('basquet','Balón de básquetbol (feria)','baja','4','Los balones del juego de canasta de la feria','Feria','Se envuelve alrededor del balón','Color real','1024 × 512 (horizontal)',
 f"Texture 1024x512 (landscape), the unwrapped surface of a basketball (it wraps around a sphere): orange pebbled leather with thin black rubber seam lines (one horizontal across the middle and two vertical). {END} {TILE_H}"),
]
E+=ISE
# ---------- LETREROS Y SÍMBOLOS SIN LETRAS (idea de Roger, 8 dic): la IA hace el fondo en blanco y el juego escribe encima ----------
SGE=[
IS('letrero_madera','Letrero de madera (sin letras)','media','Muchos letreros','Los letreros de madera con marco (muelle, embarcadero, lago, montañas…) y los oscuros de la mina','Muelle, Mina, Montañas','Se ajusta a cada letrero (las orillas no se estiran)','Color real','1024 × 512 (horizontal)',
 f"Image 1024x512 (landscape), straight front view of a blank wooden sign filling the whole image: a light honey-colored board made of 3 horizontal planks with visible wood grain and a few small knots, framed by a thicker darker brown wooden frame (about 1/10 of the image height) with a small nail head in each corner. {BLANK} {DET} {LIGHT} {SIN_TXT} {REF}",
 nota='Yo escribo las letras encima. También sirve para los letreros oscuros de la mina (los oscurezco yo). Los letreros crema con costura de color no necesitan imagen: usan el fieltro de IA que ya hiciste.'),
IS('pizarron','Pizarrón (sin letras)','media','Los pizarrones de ¡A dibujar!','Los pizarrones verdes del minijuego ¡A dibujar!','¡A dibujar!','Se ajusta a cada pizarrón','Color real','1024 × 640 (horizontal)',
 f"Image 1024x640 (landscape), straight front view of a blank green school chalkboard filling the whole image: dark green slate with faint chalk dust smudges and lightly erased marks, framed by a light wooden frame (about 1/14 of the image height). {BLANK} {DET} {LIGHT} {SIN_TXT} {REF}",
 nota='Yo escribo encima con «gis».'),
IS('flecha_baile','Flecha del baile','media','4 flechas por pista de baile','Las flechas del piso del juego de baile (Dance) de la feria','Feria','Pequeña (cada flecha mide menos de 1 m)','Gris (el juego le pone el color)','512 × 512',
 f"Square image 512x512, straight top-down view of one dance-game floor arrow pointing UP, centered: a glossy translucent plastic arrow in light gray (the game adds the color), slightly raised with soft bevels and a soft inner glow, on a square dark charcoal tile with rounded corners. No text. {DET} {LIGHT} {SIN_TXT} {REF}",
 nota='Una sola flecha: yo la giro para las 4 direcciones y le pongo el color de cada una.'),
IS('cinta','Cinta con flecha (Valle de los minijuegos)','media','Las flechas de colores que apuntan a cada juego','Las cintas con punta de flecha que dicen a dónde está cada minijuego','Valle de los minijuegos','Se estira sobre cada cinta','Gris (el juego le pone el color)','1024 × 192 (muy ancha)',
 f"Image 1024x192 (very wide), straight front view of a blank fabric ribbon banner filling the image: light gray satin ribbon (the game adds the color) with a pointed arrow tip on the right end and a notched tail on the left end, soft folds and sheen, a thin white dashed stitch along the top and bottom edges. Plain white background around the ribbon. {BLANK} {DET} {LIGHT} {SIN_TXT} {REF}",
 nota='Yo le pongo el color de cada minijuego y el nombre.'),
IS('tapete_numero','Cuadro de número (¡Al número!)','media','El piso de ¡Al número!','Los cuadros con números del minijuego ¡Al número!','¡Al número!','Cada cuadro mide unos 2 m','Gris (el juego le pone el color)','1024 × 1024',
 f"Square image 1024x1024, straight top-down view of one blank square floor tile made of soft padded felt filling the whole image, light gray (the game adds the color), slightly puffy in the middle, with a white dashed stitched border near the edges. {BLANK} {DET} {LIGHT} {SIN_TXT} {REF}",
 nota='Yo pongo los números encima y el color de cada cuadro.'),
IS('diana','Diana del arco (islas flotantes)','baja','6 dianas','Las dianas para el arco en las islas flotantes','Globos (vuela a las islas flotantes)','Se estira una vez sobre cada diana','Color real','1024 × 1024',
 f"Square image 1024x1024, straight front view of a round archery target made of felt, centered and filling the circle: concentric rings alternating red and white (5 red rings) with a yellow bullseye, each ring slightly padded and separated by stitched seams, a thin white stitched rim, a few small arrow holes. Outside the circle: plain white. No numbers. {DET} {LIGHT} {SIN_TXT} {REF}"),
IS('marcador','Marcador del estadio (sin números)','baja','2','Los marcadores grandes de la cancha de fútbol y del campo de béisbol','Cancha de fútbol, Campo de béisbol','Se estira una vez sobre cada marcador','Color real','1024 × 512 (horizontal)',
 f"Image 1024x512 (landscape), straight front view of a blank stadium scoreboard filling the image: a dark navy painted metal panel with a slightly lighter inner screen area, small bolts around the edge, subtle scratches and a soft reflection. {BLANK} {DET} {LIGHT} {SIN_TXT} {REF}",
 nota='Yo pongo el marcador, los nombres y el reloj encima.'),
IS('bandera','Bandera de México (tela, sin escudo)','media','3 banderas','Las banderas de México del inicio y del embarcadero','Inicio, Embarcadero','Se estira una vez sobre cada bandera','Color real','1024 × 585 (horizontal, proporción 4:7 como la de verdad)',
 f"Image 1024x585 (landscape, 4:7 proportion), straight front view of a flag filling the whole image: three equal vertical stripes, green (#006847) on the left, white in the middle and red (#CE1126) on the right, made of real woven fabric with a fine visible weave, soft folds and gentle waves, a stitched hem along the left edge. The white stripe is completely empty: no emblem, no symbols (the game adds the coat of arms). {DET} {LIGHT} {SIN_TXT} {REF}",
 nota='Yo pongo el escudo encima (el mismo de ahora), así sale siempre correcto: la IA suele deformar el águila.'),
]
E+=SGE
# ---------- LA CASITA, TU AVATAR Y OTRAS COSAS (ronda 5, 8 dic): revisando cada lugar del código donde se dibuja una textura ----------
CA_D='Los materiales de La casita y Construir (muros, pisos y techos)'
def CA(k,n,p,cuantos,tam,color,pr,nota=None): return dict(k='ca_'+k, t='ca_'+k, n='La casita: '+n, p=p, piezas=cuantos, donde=CA_D, ver='Tu casita (al construir)', tam=tam, color=color, out='1024 × 1024', nota=nota, pr=pr)
GTN='Gris (el juego le pone cada color)'
AV_D='La ropa, los gorros y los estampados de tu avatar y de los peluches'
def AV(k,n,p,pr,color=GTN,nota=None): return dict(k='av_'+k, t='av_'+k, n='Avatar: '+n, p=p, piezas='Toda la ropa con ese estampado', donde=AV_D, ver='Tu avatar (vestidor)', tam='Se repite sobre cada prenda', color=color, out='1024 × 1024', nota=nota, pr=pr)
MOE=[
CA('pintura','pared pintada','alta','21 colores de pintura (y el pizarrón)','Se repite sobre cada muro',GTN,f"Texture 1024x1024, straight front view of a painted plaster wall: smooth matte paint over slightly uneven plaster with soft trowel marks, tiny bumps and a few hairline cracks. {GRIS} {END} {TILE}"),
CA('alfombra','alfombra','alta','20 colores de alfombra (y las de dibujos)','Se repite sobre cada piso',GTN,f"Texture 1024x1024, straight top-down view of a short-pile carpet: soft dense fibers with slight changes in pile direction, tiny fuzz and soft footprints. {GRIS} {END} {TILE}",nota='Las alfombras de rayas, lunares y estrellas conservan su dibujo; la imagen les pone la textura de alfombra.'),
CA('papel','papel tapiz','alta','Unos 40 papeles (rayas, lunares, estrellas, flores, corazones, olas, rombos, cuadros…)','Se repite sobre cada muro',GTN,f"Texture 1024x1024, straight front view of plain embossed wallpaper: fine paper grain with a subtle woven linen emboss, very light, no pattern. {GRIS} {END} {TILE}",nota='El dibujo de cada papel lo sigo poniendo yo; la imagen le da la textura de papel de verdad.'),
CA('troncos','troncos','media','4 muros de troncos','Se repite sobre cada muro',GTN,f"Texture 1024x1024, straight front view of a log cabin wall: exactly 4 horizontal round logs stacked on top of each other, bark removed, visible wood grain and small cracks, darker chinking between the logs. {GRIS} {END} {TILE}"),
CA('azulejo','azulejo','media','Unos 16 muros y pisos de azulejo y baldosa','Se repite sobre cada muro o piso',GTN,f"Texture 1024x1024, straight front view of glazed ceramic tiles: exactly 4 x 4 square tiles with glossy glaze, subtle waves in the glaze, tiny bubbles, separated by thin grout lines (the grout lines along the image edges are cut in half so the grid continues when tiled). {GRIS} {END} {TILE}"),
CA('marmol','mármol','media','8 mármoles','Se repite sobre cada muro o piso',GTN,f"Texture 1024x1024, straight view of polished marble: soft cloudy patterns with thin flowing veins, smooth and slightly glossy. {GRIS} {END} {TILE}"),
CA('parquet','parquet','media','4 pisos de parquet','Se repite sobre cada piso','Color real (el juego le pone el tono de cada uno)',f"Texture 1024x1024, straight top-down view of a herringbone parquet floor: small rectangular wood blocks in a herringbone pattern, natural honey wood with visible grain, slightly different shade per block, thin dark gaps. {END} {TILE}"),
CA('hexagonos','hexágonos','media','5 pisos de hexágonos','Se repite sobre cada piso',GTN,f"Texture 1024x1024, straight top-down view of a floor of hexagonal ceramic tiles in a honeycomb pattern with thin grout lines, slightly glossy glaze with tiny imperfections. {GRIS} {END} {TILE}"),
CA('tejamanil','tejamanil','media','20 techos de tejamanil','Se repite sobre cada techo',GTN,f"Texture 1024x1024, straight front view of a roof covered with wooden shingles: exactly 4 overlapping rows of rectangular wooden shingles of slightly different widths, weathered wood grain, darker gaps between shingles. {GRIS} {END} {TILE}"),
CA('lamina','lámina','media','8 techos y 1 muro de lámina','Se repite sobre cada techo',GTN,f"Texture 1024x1024, straight front view of a corrugated metal sheet: vertical corrugations (about 12 ridges), light scratches, a few rivets and small dents. {GRIS} {END} {TILE}"),
CA('concreto','concreto','baja','2 (muro y piso)','Se repite',GTN,f"Texture 1024x1024, straight view of a cast concrete wall: smooth concrete with small air holes, faint form marks and soft stains. {GRIS} {END} {TILE}"),
CA('adobe','adobe','baja','1','Se repite','Color real',f"Texture 1024x1024, straight front view of an adobe wall: sun-dried mud bricks covered with rough earth plaster, small straw bits, cracks and soft edges, warm terracotta and sand colors. {END} {TILE}"),
CA('corcho','corcho','baja','1','Se repite','Color real',f"Texture 1024x1024, straight view of a cork board: compressed cork granules of different sizes, warm light brown. {END} {TILE}"),
AV('algodon','tela de algodón','alta',f"Texture 1024x1024, extreme close-up straight view of plain cotton fabric: visible woven threads crossing over and under, soft fibers and tiny fuzz. {GRIS} {END} {TILE}",nota='Los dibujos de la ropa (rayas, cuadros, lunares, hawaiana, vaca, fresas…) los sigo poniendo yo; la imagen les da la textura de tela de verdad.'),
AV('mezclilla','mezclilla','media',f"Texture 1024x1024, extreme close-up straight view of denim fabric: diagonal twill weave, slight fading, a few lighter worn threads. {GRIS} {END} {TILE}"),
AV('tejido','tejido de estambre','media',f"Texture 1024x1024, extreme close-up straight view of hand-knitted fabric: rows of V-shaped knit stitches in fuzzy wool yarn. {GRIS} {END} {TILE}",nota='También para el cabello y las orejitas tejidas del avatar estilo amigurumi.'),
AV('galaxia','galaxia','media',f"Texture 1024x1024, straight view of galaxy print fabric: deep space with purple, blue and pink nebula clouds and many tiny stars, printed on soft fabric with a visible fine weave. {END} {TILE}",color='Color real'),
AV('holo','holográfica','media',f"Texture 1024x1024, straight view of holographic iridescent fabric: a rainbow sheen of pink, blue, mint and yellow with fine crinkles and shiny highlights. {END} {TILE}",color='Color real'),
AV('perla','perla','media',f"Texture 1024x1024, straight view of pearlescent satin fabric: soft white with a pink and blue iridescent sheen, smooth folds. {END} {TILE}",color='Color real'),
AV('brillo','brillantina','media',f"Texture 1024x1024, extreme close-up straight view of fabric covered in fine glitter: dense sparkling flakes catching the light. {GRIS} {END} {TILE}"),
IS('bordillo','Bordillo de la pista','baja','2','Los bordillos rojo y blanco a los lados de la pista de carreras','Pista','Se repite a lo largo de la pista','Color real','1024 × 256 (ancha)',
 f"Texture 1024x256 (wide), straight top-down view of a race track curb: alternating red and white painted concrete blocks of equal width (4 red and 4 white), slightly rounded edges, worn paint and a few tire marks. {END} {TILE_H}"),
IS('meta','Línea de meta (cuadros)','baja','1','La línea de meta a cuadros de la pista de carreras','Pista','Una sola franja','Color real','1024 × 128 (muy ancha)',
 f"Texture 1024x128 (very wide), straight top-down view of a checkered finish line painted on asphalt: 2 rows of black and white squares (16 squares per row), slightly worn paint with asphalt grain showing through. {END} {TILE_H}"),
IS('pelotitas','Alberca de pelotitas','media','2','El fondo de las albercas de pelotitas (abajo de las pelotitas de verdad)','Pogo saltarín, Inicio','Se repite','Color real','1024 × 1024',
 f"Texture 1024x1024, straight top-down view of a ball pit packed with glossy plastic balls in pastel colors (pink, yellow, sky blue, mint green, orange, lilac), all the same size, tightly packed with small dark gaps. {END} {TILE}"),
IS('bloques','Pared de bloques (aeropuerto)','media','Las paredes de la terminal','Las paredes de bloques de colores del aeropuerto','Aeropuerto','Se repite sobre las paredes','Color real','1024 × 512 (horizontal)',
 f"Texture 1024x512 (landscape), straight front view of a wall made of big plastic toy blocks in mixed bright colors (red, yellow, blue, pink, purple, teal, orange, green), 4 columns and 2 rows, glossy plastic with rounded edges and small scratches. {END} {TILE}"),
]
E+=MOE
# ---------- v303 (10 dic): lo nuevo del espacio ----------
def SP_(k,n,p,piezas,donde,ver,tam,color,out,pr,nota=None): return dict(k='sp_'+k, t=k, n=n, p=p, piezas=piezas, donde=donde, ver=ver, tam=tam, color=color, out=out, nota=nota, pr=pr)
SPE=[
SP_('neb_nebulosa','Nebulosa de colores','alta','10 (6 en el espacio, 4 en el cielo de la isla)','Las nubes de colores del fondo del espacio y, de noche, en el cielo de la isla','En el espacio, o en la isla de noche','Se estira una vez sobre cada nube (enorme)','Color real sobre negro','1024 × 1024',
 f"Square image 1024x1024 of a soft colorful space nebula on a pure black background: glowing wispy gas clouds in pink, magenta, purple and blue, with brighter cores and darker dust lanes, plus a few tiny white stars inside. The cloud fades smoothly to pure black well before all four edges (nothing touches the borders), so it can float on top of the sky. Dreamy and cute, not scary. {DET} No planets, no text, no logos, no watermark, no border. {REF}",
 nota='El negro se vuelve transparente en el juego (se suma al cielo), así que el fondo debe ser negro puro.'),
SP_('neon_suelo','Suelo de la Luna Neón','media','Todo el suelo','El suelo de toda la Luna Neón (las líneas de luz de colores las sigue dibujando el juego encima)','Luna Neón','Se repite cada pocos metros','Casi negro (color real)','1024 × 1024',
 f"Texture 1024x1024, straight top-down view of the ground of a dark futuristic moon: very dark charcoal-blue rock with a fine sandy grain, small shallow craters, thin cracks and tiny glittering mineral specks, slightly bluish-purple tint. No glowing lines (the game draws them on top). {END} {TILE}"),
SP_('neon_edif','Paredes de los edificios neón','media','300 edificios','Las paredes de los edificios de la Luna Neón','Luna Neón (las 8 mini ciudades)','Se repite por piso (cada piso ~4 m)','Casi negro con ventanitas','1024 × 1024',
 f"Texture 1024x1024, straight front view of the wall of a futuristic night-city building: dark navy-black panels with thin metal seams, a regular grid of small rounded windows (4 columns x 4 rows), some windows glowing warm yellow and some pink or cyan, others dark. Cozy toy-city look, not scary. {DET} {LIGHT} {CLEAN} {REF} {TILE}"),
SP_('estacion_piso','Piso de la Estación espacial','media','El piso de la estación','El piso acolchado lila con estrellitas de la Estación espacial','Estación espacial','Se repite cada pocos metros','Color real','1024 × 1024',
 f"Texture 1024x1024, straight top-down view of a soft quilted floor made of lilac and pale lavender plush fabric squares, sewn together with thin seams, with small yellow felt star patches sewn on some squares. Puffy, soft, slightly fuzzy. {END} {TILE}"),
SP_('galeia_sup','Superficie de Galeia (estrella azul)','baja','1','Galeia vista en 3D en el mapa del espacio','Mapa del espacio: toca a Galeia','Se envuelve una vez alrededor de la estrella','Color real','1024 × 512',
 f"Texture 1024x512 (2:1 equirectangular, wraps around a sphere), surface of a hot blue-white star: bright white-blue plasma with a granulated pattern of small bright cells, a few brighter flares and soft darker blue spots. Bright and cheerful, no black areas. {DET} No text, no logos, no watermark, no border. {TILE_H}"),
SP_('galleta_salada','Galleta saladita (concha del caracol)','baja','La concha de cada caracol','Las 4 galletitas apiladas de la concha del caracol de la Luna de queso','Luna de queso','Se repite sobre cada galleta','Color real','1024 × 1024',
 f"Texture 1024x1024, straight top-down view of a single square salted soda cracker filling the whole image: golden toasted surface with a regular grid of small docking holes, a few coarse salt crystals, slightly darker toasted edges and tiny bubbles. {DET} {LIGHT} {CLEAN} {REF}"),
]
E+=SPE
NO=[('Letreros con letras','Ya no hace falta dejarlos así: la IA hace el fondo sin letras y el juego escribe encima (ver las tarjetas «sin letras»).'),
('Brillos, sol, luna, estrellas, luces','Son manchitas de luz difuminadas; no ganan nada.'),
('El mapa','Tiene que ser exacto (se dibuja con la forma real de la isla).'),
('Redes, abanicos de mar, huellas, charcos','Son «recortes» en blanco y negro (solo dicen qué parte se ve); la IA no los hace bien.'),
('Agua, cielo, nubes del cielo, arena del desierto de la isla y los lagos de los planetas','No son imágenes: se calculan con fórmulas en la tarjeta de video.')]
# ---------- YA PUESTAS (ronda 5) ----------
HECHAS_R5={
 'is_boton':'Ya está puesta en «Peluche mejorado» (v296): las 73 placas.',
 'is_puzzle':'Ya está puesta (v296): piso de los carritos chocones (con los círculos blancos encima) y plataforma del aeropuerto.',
 'is_tapete':'Ya está puesta (v296): Cojines musicales con tus colores y Rebote sobre pelotas más clarita.',
 'ca_pintura':'Ya está puesta (v296): las 21 pinturas, cada una con su color.',
 'ca_alfombra':'Ya está puesta (v296): las 20 alfombras lisas y las de dibujos.',
 'ca_papel':'Ya está puesta (v296): todos los papeles tapiz, con su dibujo más nítido.',
 'av_algodon':'Ya está puesta (v296): toda la ropa con dibujo (rayas, cuadros, vaca, fresas…), suavecita para que no oscurezca los colores.',
 'pl_pastel':'Ya está puesta (v296): betún con chispitas; cada planeta de pastel conserva su tono.',
 'pl_galleta':'Ya está puesta (v296).',
 'pl_sandia':'Ya está puesta (v296): le quité la raya de la orilla para que se repita bien.',
 'pl_queso':'Ya está puesta (v296): le quité el marco de la orilla para que se repita bien.',
 'pl_helado':'Ya está puesta (v296).',
 'pl_chocolate':'Ya está puesta (v296): recortada por las ranuras (3 × 3 cuadros) para que embone al repetirse.',
 'pl_gomita':'Ya está puesta (v296).',
 'pl_algodon':'Ya está puesta (v296): en gris, así cada planeta conserva su color (rosa, azul o lila).',
 'pl_pan':'Ya está puesta (v296).',
 'pl_malvavisco':'Ya está puesta (v296): en gris, así cada planeta conserva su color.',
 'pl_caramelo':'Ya está puesta (v296): en gris, así cada planeta conserva su color.',
 'pl_bosque':'Ya está puesta (v296).',
 'pl_desierto':'Ya está puesta (v296).',
 'pl_hielo':'Ya está puesta (v296): con relieve suavecito.',
 'pl_lava':'Ya está puesta (v296): las grietas que brillan siguen encima.',
 'pl_oceano':'Ya está puesta (v296).',
 'pl_cristal':'Ya está puesta (v296): en gris, así cada planeta conserva su color.',
 'pl_hongos':'Ya está puesta (v296): en gris, así cada planeta conserva su color.',
 'pl_nubes':'Ya está puesta (v296): en gris y con relieve suavecito.',
 'pl_roca':'Ya está puesta (v296): también en los asteroides de roca.',
 'pl_metal':'Ya está puesta (v296): recortada por las uniones (3 × 3 placas) para que embone al repetirse.',
 'pl_pantano':'Ya está puesta (v296).',
 'pl_tela':'Ya está puesta (v296).',
 'pl_flores':'Ya está puesta (v296).',
 'pl_otono':'Ya está puesta (v296).',
 'pl_juguetes':'Ya está puesta (v296): 12 × 12 botones por cuadro, sin la luz de arriba.',
 'pl_playa':'Ya está puesta (v296).',
 'pl_luciernagas':'Ya está puesta (v296).',
 'pd_cactus':'Ya está puesta (v296). Los demás adornos (árboles, rocas, hongos, galletas, quesos, helados, gomitas, bloques…) ya usan las texturas que hiciste.',
 'pd_cono':'Ya está puesta (v296).',
 'pd_cristal':'Ya está puesta (v296): en los cristales de los planetas de cristal y los picos de hielo.',
}
for e in E:
    if e['k'] in HECHAS_R5: e['p']='hecha'; e['nota']=HECHAS_R5[e['k']]
# v304 (borrador): lote de texturas de IA de Roger
HECHAS_R6={
 'sp_neb_nebulosa':'Ya está puesta (estilo Peluche mejorado): las nebulosas del espacio y del cielo de noche.',
 'cubos_abc':'Ya está puesta: cada cara del cubo con su color y su letra encima.',
 'is_banda':'Ya está puesta.', 'is_helipuerto':'Ya está puesta.', 'is_cohete_base':'Ya está puesta.', 'is_vela':'Ya está puesta.',
 'is_mantel':'Ya está puesta: el rojo tal cual; el azul y el amarillo, pintados de su color.',
 'is_pelota_playa':'Ya está puesta: cada gajo con su color.', 'is_panza':'Ya está puesta.',
 'is_letrero_madera':'Ya está puesta en los letreros de madera del barco, la isla de la jungla y los miradores (las letras se escriben encima).',
 'is_pizarron':'Ya está puesta (los dibujitos y «¡A dibujar!» se pintan encima).',
 'is_flecha_baile':'Ya está puesta: cada flecha con el color de su carril.',
 'is_cinta':'Ya está puesta: cada cinta con su color y el nombre del juego.',
 'is_tapete_numero':'Ya está puesta: cada casilla con su color y su número.',
 'is_bandera':'Ya está puesta (la imagen ya trae el escudo).',
 'ca_troncos':'Ya está puesta.', 'ca_azulejo':'Ya está puesta.', 'ca_marmol':'Ya está puesta.', 'ca_parquet':'Ya está puesta.',
 'ca_hexagonos':'Ya está puesta.', 'ca_tejamanil':'Ya está puesta.', 'ca_lamina':'Ya está puesta.',
 'av_mezclilla':'Ya está puesta.', 'av_tejido':'Ya está puesta.', 'av_galaxia':'Ya está puesta.', 'av_holo':'Ya está puesta.', 'av_perla':'Ya está puesta.', 'av_brillo':'Ya está puesta.',
 'sp_neon_suelo':'Ya está puesta (el juego sigue dibujando las líneas de luz encima).', 'sp_neon_edif':'Ya está puesta en los edificios vistos de lejos: cada ventana sale al azar y las prendidas toman el color de las luces del techo de ese edificio.', 'sp_estacion_piso':'Ya está puesta (se repite 2 veces: cuadros de ~2.5 m).', 'sp_galeia_sup':'Ya está puesta (Galeia en el mapa del espacio).', 'sp_galleta_salada':'Ya está puesta en la concha del caracol.',
 'tortu_traje':'Ya está puesta: la piel de Cuco (cuello, cabeza, patas y cola), la tortuguita de la pecera y todo el disfraz de Tortu.', 'tortu_mancha':'Ya está puesta: a cada lado de la cabeza de Cuco, de la tortuguita y de la capucha de Tortu, con la orilla difuminada.',
 'is_futbol':'Ya está puesta.', 'is_beisbol':'Ya está puesta.', 'is_basquet':'Ya está puesta (las 3 pelotas del juego de básquet).', 'is_diana':'Ya está puesta (las dianas de las islas flotantes).', 'is_marcador':'Ya está puesta: el tablero de fútbol y el de béisbol (pintado de verde), con los números encima.', 'ca_concreto':'Ya está puesta.', 'ca_adobe':'Ya está puesta.', 'ca_corcho':'Ya está puesta.', 'is_bordillo':'Ya está puesta (se repite 4 veces menos: trae 4 pares rojo-blanco).', 'is_meta':'Ya está puesta.',
 'is_pelotitas':'Ya está puesta (se repite 4 veces menos: la imagen trae pelotitas más chiquitas).', 'is_bloques':'Ya está puesta.',
}
for e in E:
    if e['k'] in HECHAS_R6: e['p']='hecha'; e['nota']=HECHAS_R6[e['k']]
# ---------- v306 (11 dic): lo que faltaba según la revisión con robot (texturas que se veían igual en «Peluche mejorado») ----------
E+=[
IS('calle','Calle de los coches (asfalto)','alta','Las calles de la isla','Las calles grises por donde andan los coches (junto al taller y el aeropuerto); las rayitas blancas las sigue dibujando el juego encima','Aeropuerto (frente al taller de coches)','Se repite a lo largo de la calle','Color real','1024 × 1024',
 f"Texture 1024x1024, straight top-down view of a soft, slightly worn gray asphalt road: fine dark gravel grain, a few small cracks and patched spots, subtle tire marks. No painted lines or markings at all (the game draws the lines on top). {END} {TILE}",
 nota='Sin rayas pintadas: el juego pone las líneas blancas encima, así no se ven dobles.'),
IS('pista_arcoiris','Pista arcoíris de rompecabezas','media','1 (muy larga)','La pista de colores hecha de piezas de rompecabezas (franjas de arcoíris)','Pista (donde están los aviones y helicópteros)','Se repite 15 veces a lo largo','Color real','1024 × 1024',
 f"Texture 1024x1024, straight top-down view of a floor made of soft foam puzzle mat pieces (interlocking jigsaw tiles), arranged in horizontal rainbow stripes from top to bottom: red, orange, yellow, green, blue, purple, then again purple, blue, green, yellow, orange, red. Each stripe is one row of puzzle tiles with visible interlocking tabs and slightly rounded edges, soft foam texture. {END} {TILE}"),
SP_('lava_brillo','Brillo de la lava (planetas de lava)','media','Todo el suelo de esos planetas','Las grietas que brillan de naranja en el suelo de los planetas de lava (se suma encima del suelo de lava)','En el espacio: aterriza en un planeta de lava','Se repite cada pocos metros','Naranja brillante sobre negro puro','1024 × 1024',
 f"Texture 1024x1024, glowing lava veins on a pure black background: a network of thin, branching cracks glowing bright orange and yellow-white in the center of each crack, fading to deep red at the edges. About 70% of the image must stay pure black (only the cracks glow). {DET} No rocks visible, no text, no logos, no watermark, no border, no perspective. {REF} {TILE}",
 nota='El negro se vuelve «sin brillo» en el juego: solo las grietas se encienden, así que el fondo debe ser negro puro.'),
SP_('hangar_piso','Piso de metal del hangar','media','El piso del hangar','El piso de placas de metal del hangar de la Estación espacial (donde se estacionan los cohetes)','Estación espacial: sal del cuarto por el pasillo al hangar','Se repite 16 veces (placas de ~1.5 m)','Gris claro (color real)','1024 × 1024',
 f"Texture 1024x1024, straight top-down view of a clean spaceship hangar floor made of light gray metal plates: 4 x 4 square plates with thin dark seams between them and a small round rivet in each corner of every plate, fine brushed-metal grain, a few faint scuffs. {END} {TILE}"),
]
# ---------- v306 (11 dic): el fondo del mar (todo esto no tenía ninguna textura: solo color liso) ----------
def MAR(k,n,p,piezas,donde,ver,pr,color='Gris (el juego le pone el color de cada pieza)',nota=None): return dict(k='mar_'+k, t='mar_'+k, n=n, p=p, piezas=piezas, donde=donde, ver=ver, tam='Se repite sobre cada pieza', color=color, out='1024 × 1024', nota=nota, pr=pr)
E+=[
MAR('coral','Bajo el mar: superficie de coral','alta','Miles (4 tipos de coral)','Los corales de cuerno de venado, de tubos, de burbujas y de mesa (el coral cerebro ya tiene la suya)','Arrecife Arcoíris, la plataforma alrededor de la isla y el Barco Hundido',
 f"Texture 1024x1024, extreme close-up straight view of the surface of a living coral: densely packed small round polyp cups and tiny pores with fine ridges between them, slightly bumpy organic surface. {GRIS} {END} {TILE}",
 nota='Una sola imagen para los 4 tipos: cada coral conserva su color (amarillo, menta, rosa…).'),
MAR('alga','Bajo el mar: hoja de alga','alta','Cientos (algas gigantes y pasto marino)','Las algas altísimas del Bosque de Algas y el pasto marino de las praderas','Bosque de Algas y las praderas del fondo',
 f"Texture 1024x1024, straight close-up view of a kelp seaweed blade: smooth leaf surface with fine parallel veins running from bottom to top, soft wrinkles and a few tiny air bubbles stuck to it. {GRIS} {END} {TILE}"),
MAR('concha','Bajo el mar: concha','media','Cientos (conchas y almejas)','Las conchitas regadas por el fondo y la parte de abajo de las almejas (la tapa que se abre)','Por todo el fondo del mar',
 f"Texture 1024x1024, straight close-up view of a seashell surface: fine radial ridges spreading out like a fan crossed by thin concentric growth lines, slightly glossy and smooth. {GRIS} {END} {TILE}"),
MAR('esponja','Bajo el mar: esponja','media','Cientos','Las esponjas de mar con forma de jarrón','Cuevas Coral, la plataforma y lo hondo',
 f"Texture 1024x1024, straight close-up view of a natural sea sponge: soft porous material full of small round holes and pores of different sizes, some deeper openings, spongy and fibrous. {GRIS} {END} {TILE}"),
MAR('escamas','Bajo el mar: escamas de pez','media','Todos los peces (payaso, de colores, linterna y caballitos de mar)','La piel de los peces y de los caballitos de mar (las rayas y los colores los sigue poniendo el juego)','Todo el mar (los bancos de peces), Fosa Brillante (peces linterna)',
 f"Texture 1024x1024, straight close-up view of fish skin: small overlapping rounded scales arranged in neat diagonal rows, each scale with a slightly lighter edge, subtle soft sheen. {GRIS} {END} {TILE}"),
MAR('piel','Bajo el mar: piel lisa (delfín, ballena, mantarraya)','baja','Delfines, ballenas y mantarrayas','La piel de los delfines, las ballenas y las mantarrayas','Mar abierto',
 f"Texture 1024x1024, straight close-up view of smooth marine mammal skin like a dolphin's: very subtle fine wrinkles, tiny pores and a few faint scratches, soft and slightly glossy, almost uniform. {GRIS} {END} {TILE}",
 nota='Debe ser muy sutil: casi lisa. Las tortugas usan la piel de Cuco que ya está hecha.'),
]
HECHAS_R7={
 'is_calle':'Ya está puesta en el estacionamiento (dos vueltas a lo largo para que no se estire), con las manchitas de aceite y las rayas cosidas encima. Se le quitaron las manchas grandes que se notaban al repetirla.',
 'is_pista_arcoiris':'Ya está puesta: cada vuelta mide lo que el ancho de la pista (piezas cuadradas) y la línea blanca la sigue pintando el juego.',
 'sp_lava_brillo':'Ya está puesta en los planetas de lava (las grietas que brillan).',
 'sp_hangar_piso':'Ya está puesta en el piso del hangar (se le agregó la ranura de la orilla para que las placas no se peguen al repetirla). El helipuerto usa la base del cohete.',
 'mar_coral':'Ya está puesta en los corales de cuerno, tubos, burbujas y mesa (cada uno con su color).',
 'mar_alga':'Ya está puesta en las algas gigantes y el pasto marino.',
 'mar_concha':'Ya está puesta en las conchitas y las almejas.',
 'mar_esponja':'Ya está puesta en las esponjas (se repite 2 veces).',
 'mar_escamas':'Ya está puesta en los peces de colores, payaso, linterna y caballitos de mar.',
 'mar_piel':'Ya está puesta en delfines, ballenas y mantarrayas. Las tortugas usan la piel de Cuco.',
}
for e in E:
    if e['k'] in HECHAS_R7: e['p']='hecha'; e['nota']=HECHAS_R7[e['k']]
# ---------- v306 (11 dic): piezas sin ninguna textura que encontró la revisión de lo escondido ----------
E+=[
IS('fresa','Piel de fresa','media','Las fresas grandes','Las fresas rojas con semillitas (en gris: el juego les pone el rojo)','El huerto de Fresita (cuando crecen)','Se repite sobre cada fresa','Gris (el juego le pone el color)','1024 × 1024',
 f"Texture 1024x1024, straight close-up view of strawberry skin: smooth slightly bumpy surface covered with small evenly spaced seeds sitting in tiny dimples, soft glossy look. {GRIS} {END} {TILE}",
 nota='En gris: el rojo y el amarillo de las semillitas los sigue poniendo el juego.'),
IS('plumas','Plumas (gaviotas y pingüinos)','media','150 gaviotas y los pingüinos','Las plumas de las gaviotas que caminan por las playas y vuelan alrededor de la isla, y de los pingüinos','Las playas y la costa de la isla (gaviotas); también los pingüinos','Se repite sobre cada pájaro','Gris (el juego le pone el color)','1024 × 1024',
 f"Texture 1024x1024, straight close-up view of soft bird plumage: small overlapping rounded feathers in neat rows, each with a fine central shaft and soft fluffy edges. {GRIS} {END} {TILE}",
 nota='Debe ser suave y de plumas chiquitas: los pájaros son pequeños.'),
IS('naranja','Cáscara de naranja','baja','Las naranjas','La cáscara de las naranjas (en gris: el juego les pone el naranja)','Las frutas de la isla','Se repite sobre cada naranja','Gris (el juego le pone el color)','512 × 512',
 f"Texture 512x512, extreme close-up straight view of orange peel: dense small round pores and a slightly dimpled, waxy surface. {GRIS} {END} {TILE}"),
]
HECHAS_R8={
 'is_fresa':'Ya está puesta en las fresas de la Canasta de frutas (solo en la fruta; las hojitas, el rabito y las semillitas amarillas quedan como antes). Las del huerto de Fresita se quedaron igual: son bolitas muy chiquitas.',
 'is_plumas':'Ya está puesta en las 150 gaviotas (cuerpo y alas) y en los 50 pingüinos de Isla Invierno.',
 'is_naranja':'Ya está puesta en las naranjas de la Canasta de frutas (solo en la fruta; la hojita queda como antes).',
}
for e in E:
    if e['k'] in HECHAS_R8: e['p']='hecha'; e['nota']=HECHAS_R8[e['k']]
# ---------- v306 (11 dic): la última que falta, pedida por Roger ----------
E+=[
IS('metal_balde','Metal del balde de pesca','baja','Los baldes de pesca','El metal de los baldes donde guardas los peces (cuerpo, orilla, aros y asa)','El muelle de Tortu y el estanque','Se repite alrededor de cada balde','Gris (el juego le pone su gris azulado)','512 × 512',
 f"Texture 512x512, straight close-up view of a galvanized metal bucket surface: soft brushed metal with faint fine horizontal streaks, a few tiny light scratches and a very subtle crystalline spangle pattern, matte and clean, no rust, no dents. {GRIS} {END} {TILE}",
 nota='Debe ser suave y limpia: el balde es pequeño y de juguete. Sin óxido ni abolladuras.'),
]
HECHAS_R9={'is_metal_balde':'Ya está puesta en los baldes de pesca del muelle y del estanque (cuerpo, orilla, aros y asa), con 3 vueltas alrededor para que las manchitas se vean redondas.'}
for e in E:
    if e['k'] in HECHAS_R9: e['p']='hecha'; e['nota']=HECHAS_R9[e['k']]

# ---------- v316 (23 dic): revisión con el juego prendido: lo grande que aún no cambia con «Peluche mejorado» ----------
E+=[
IS('butacas','Butacas de los estadios','alta','Las gradas enteras de 2 estadios','Los asientos de la cancha de fútbol y del campo de béisbol','Cancha de fútbol, Campo de béisbol','Cada imagen es UN asiento; se repite miles de veces por las gradas','Gris claro (el juego le pone los colores)','512 × 512',
 f"Square texture 512x512, straight front view of ONE single stadium seat made as a plush toy, filling the whole image from edge to edge: a rounded padded backrest at the top (upper third) and a bigger rounded padded cushion below it (lower two thirds), both of thick matted felt with a stitched seam around the edge and a soft puffy look, and a thin darker felt gap between them and along the left and right edges. Very light neutral gray, almost white cushions, medium gray gaps, no color at all: the game adds the color on top. {END} {TILE}",
 nota='Muy clarita, casi blanca: si sale oscura, los colores de las gradas se ven apagados. Debe verse un solo asiento completo.'),
dict(k='cr_pelo', t='cr_pelo', n='Pelaje de las criaturas peludas', p='alta', piezas='Todas las criaturas peludas de los planetas', donde='El pelo de las criaturas peludas (hoy son rayitas pintadas)', ver='Planetas de algodón de azúcar, bosque, hielo, nubes, pantano y tela', tam='Se repite sobre el cuerpo de cada criatura', color='Gris claro (cada especie tiene su color)', out='1024 × 1024',
 nota='El pelo debe ir hacia abajo y ser parejo: sus manchas, rayas y pancita las sigue pintando el juego encima.',
 pr=f"Texture 1024x1024, straight close-up view of soft fluffy plush toy fur: dense short-to-medium strands gathered in small soft tufts, all combed in the same direction from top to bottom, clean and cuddly, like a premium stuffed animal. Even all over: no swirls, no parting line, no bald spots, no big clumps. Light neutral gray only (light gray tips, medium gray between the tufts), no color at all: the game adds the color on top. {END} {TILE}"),
IS('hielo','Hielo para patinar','media','1 lago grande','El lago congelado donde patinas','Isla Invierno','Se repite varias veces sobre el lago','Color real (azul muy clarito)','1024 × 1024',
 f"Texture 1024x1024, straight top-down view of a frozen lake for ice skating, covering about 4 x 4 meters. Smooth translucent pale blue ice with depth: fine white hairline cracks at different depths, small trapped air bubbles, light frosty patches and a few thin curved skate marks. Very light icy blue and white, gentle contrast. No big cracks, no large shapes, no snow piles and nothing that stands out, so it can repeat many times without anyone noticing. {END} {TILE}",
 nota='Con grietitas finas y parejas: si trae una grieta grande, se nota que se repite.'),
IS('estacion_pared','Pared acolchada de la Estación espacial','baja','1 (toda la pared redonda)','Las partes rosa y crema de la pared, arriba y abajo de las ventanas','Estación espacial','Se repite alrededor del cuarto','Gris claro (el juego pone el rosa y el crema)','1024 × 512 (horizontal)',
 f"Texture 1024x512 (landscape), straight front view of a soft padded wall inside a cozy toy space station: four wide rounded quilted felt panels side by side, each one puffy with a stitched seam around it and a small round fabric button at each corner, with narrow sunken gaps between them. Light neutral gray only, no color at all: the game adds the color on top. No windows, no lights, no screens. {END} {TILE_H}",
 nota='Sin ventanas: las ventanas con estrellas las sigue dibujando el juego.'),
]
for e in E:
    if e['k']=='is_estacion_pared': e['k']=e['t']='sp_estacion_pared'
# dónde más se usan desde la v316 (los adornos nuevos de los planetas, AD)
V316={'hojas':'árboles, arbustos y pasto','roca_isla':'rocas, arcos y piedras','fieltro':'juguetes, flores y telas','corteza':'troncos y ramas','tablas':'cajas, canastas y cosas de madera','nieve':'nieve, iglú y pinos nevados','ca_lamina':'engranes, tornillos y tubos','av_tejido':'telas y cojines','arena_parque':'castillo de arena','hongo':'hongos gigantes','mar_coral':'corales','mar_alga':'algas','mar_concha':'conchas','mar_esponja':'coral de tubos','paja':'pacas de heno','is_puzzle':'cubos de foami','av_algodon':'cojines y telas','pd_cactus':'cactus','pd_cono':'conos de helado','pl_galleta':'casita y galletas','pl_pan':'pan y donas','pl_malvavisco':'malvaviscos','pl_sandia':'rebanadas de sandía','pl_nubes':'nubes','pl_algodon':'algodones de azúcar','pl_queso':'quesos','pl_helado':'helados','pl_chocolate':'chocolates'}
for e in E:
    if e['k'] in V316: e['donde']+=' · Desde la v316 también en los adornos de los planetas: '+V316[e['k']]
SINIMG=[]   # (las 4 que había se conectaron el 23 dic: Modo libre, criaturas y peces)
LIBRE={'suelo':'los pisos de pasto y dulce del Modo libre','arena_parque':'el piso de arena del Modo libre','nieve':'el piso de nieve del Modo libre','roca_isla':'el piso de espacio del Modo libre y las criaturas de piedra','tablas':'los bloques de madera del Modo libre','piedra_casa':'los bloques de piedra del Modo libre','ladrillo':'los bloques de ladrillo del Modo libre','sp_galleta_salada':'los bloques de galleta del Modo libre','pl_caramelo':'los bloques de dulce del Modo libre','pl_galleta':'las criaturas de galleta','techo_pastel':'las criaturas de chocolate','pl_malvavisco':'las criaturas de malvavisco','mar_escamas':'los peces en la mano, el tanque y exhibición','mar_piel':'tiburones, mantas y otros animales en exhibición','mar_concha':'almejas y caracoles en exhibición'}
for e in E:
    if e['k'] in LIBRE: e['donde']+=' · También en '+LIBRE[e['k']]
