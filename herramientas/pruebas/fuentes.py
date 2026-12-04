# v289: las letras del juego (Sniglet y Nunito) en las pruebas, para medir los botones como en el teléfono.
# Busca los .ttf en la carpeta FUENTES (por defecto ../fuentes o /home/claude/trabajo/fuentes); si no están, no hace nada.
import os
DIRS=[os.environ.get('FUENTES',''), os.path.join(os.path.dirname(os.path.abspath(__file__)),'fuentes'), '/home/claude/trabajo/fuentes']
DIR=next((d for d in DIRS if d and os.path.exists(os.path.join(d,'Sniglet-ExtraBold.ttf'))), None)
CSS="""@font-face{font-family:'Sniglet';font-weight:400;src:url(https://fonts.gstatic.com/Sniglet-Regular.ttf) format('truetype');}
@font-face{font-family:'Sniglet';font-weight:800;src:url(https://fonts.gstatic.com/Sniglet-ExtraBold.ttf) format('truetype');}
@font-face{font-family:'Nunito';font-weight:200 1000;src:url(https://fonts.gstatic.com/Nunito-var.ttf) format('truetype');}"""
FILES={'Sniglet-Regular.ttf':'Sniglet-Regular.ttf','Sniglet-ExtraBold.ttf':'Sniglet-ExtraBold.ttf','Nunito-var.ttf':'Nunito[wght].ttf'}
async def fuentes(r):
  u=r.request.url
  if not DIR: return False
  if u.startswith('https://fonts.googleapis.com'):
    await r.fulfill(body=CSS, content_type='text/css'); return True
  if u.startswith('https://fonts.gstatic.com/'):
    f=FILES.get(u.rsplit('/',1)[1])
    if f: await r.fulfill(body=open(os.path.join(DIR,f),'rb').read(), content_type='font/ttf'); return True
  return False
