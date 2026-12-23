# Cuida que la guía (el cuaderno de notas de Roger y Claude) esté al día. Correr SIEMPRE antes de guardar un cambio, ya con «git add»:
#   python3 herramientas/revisar_guia.py
# Avisa (y sale con error) si: 1) cambió el juego pero no la guía; 2) la guía nombra código o pruebas que ya no existen;
# 3) los números de la guía no coinciden con el juego (abre el juego con pruebas/test_guia_numeros.py, ~medio minuto; con «rapido» se salta).
import re, os, sys, subprocess
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
GUIA = 'herramientas/GUIA_DEL_JUEGO.md'; mal = 0
YA_NO = {'childDirected', 'sRGBToLinear', 'colorSpace', 'dustPuff', 'lapCheck'}   # se nombran a propósito (ajustes de fuera, three.js nuevo o cosas que se quitaron)
cambia = subprocess.run(['git', 'diff', '--cached', '--name-only'], capture_output=True, text=True).stdout.split()
if 'fuente/mundo-peluche.html' in cambia and GUIA not in cambia: print('FALTA: cambió el juego y la guía no. Anota qué se agregó, cambió o quitó.'); mal = 1
g = open(GUIA).read(); pal = lambda t: set(re.findall(r'[A-Za-z_$][\w$]*', re.sub(r'[A-Za-z0-9+/=]{400,}', '', t))); hay_p = pal(open('fuente/mundo-peluche.html').read())
for r, d, f in os.walk('.'):
    d[:] = [x for x in d if x not in ('.git', 'node_modules')]
    for x in f:
        if x.endswith(('.js', '.py', '.md', '.json', '.sh', '.yml', '.java', '.xml', '.c')) and x not in ('GUIA_DEL_JUEGO.md', 'ESTADO.md', 'revisar_guia.py'): hay_p |= pal(x + ' ' + open(os.path.join(r, x), errors='ignore').read())
for n, l in enumerate(g.split('\n'), 1):
    for w in re.findall(r'`([^`\s]+)`', l):
        w = re.split(r'[(\[:=.]', w)[0]
        if re.fullmatch(r'[A-Za-z_$][\w$]{2,}', w) and w not in YA_NO and w not in hay_p: print('YA NO EXISTE: «%s» (renglón %d de la guía)' % (w, n)); mal = 1
hay = [x[:-3] for x in os.listdir('herramientas/pruebas') if x.endswith('.py')]
for t in sorted(set(re.findall(r'test_\w+', g))):
    if not any(h.startswith(t) for h in hay): print('PRUEBA QUE YA NO ESTÁ:', t); mal = 1
# números: solo si cambió el juego o la guía, y si está la carpeta de pruebas (three.js y navegador)
dirp = next((d for d in (os.environ.get('PRUEBAS_DIR'), '/home/claude/trabajo') if d and os.path.exists(d + '/threerepo/build/three.min.js')), None)
if 'rapido' in sys.argv: print('OJO: no se compararon los números (rapido).')
elif not dirp: print('OJO: no se compararon los números (no está la carpeta de pruebas con three.js).')
elif {'fuente/mundo-peluche.html', GUIA, 'herramientas/pruebas/test_guia_numeros.py'} & set(cambia):
    try:
        t = subprocess.run([sys.executable, os.path.abspath('herramientas/pruebas/test_guia_numeros.py')], cwd=dirp, capture_output=True, text=True, timeout=400, env={**os.environ, 'JUEGO': os.path.abspath('fuente/mundo-peluche.html'), 'GUIA': os.path.abspath(GUIA)}); sal = t.stdout.split('\n'); err = t.stderr[-300:]; cod = t.returncode
    except subprocess.TimeoutExpired: sal, err, cod = [], 'tardó demasiado', 1
    for l in sal:
        if l.startswith('MAL'): print('NO COINCIDE CON EL JUEGO:', l[5:]); mal = 1
    fin = next((l for l in sal if l.startswith('RESUMEN')), '')
    if cod or not fin: print('La prueba de números no terminó:', err); mal = 1
    else: print('Números de la guía contra el juego:', fin[8:])
print('Guía con avisos: corrígela antes de guardar.' if mal else 'Guía al día.'); sys.exit(mal)
