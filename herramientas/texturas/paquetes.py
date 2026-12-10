# Arma los paquetes de «Peluche mejorado» a partir de fuente/texturas-ia.json (el maestro, en JPEG a tamaño completo):
#   texturas-ia-isla-sd.json / -hd.json  (todo menos el espacio)
#   texturas-ia-esp-sd.json  / -hd.json  (planetas, lunas, estación, Galeia: se bajan al ir al espacio)
# sd = máximo 512 px (calidad Mínima y Baja, modo ultra ligero); hd = tamaño completo. Todo en WebP.
# Uso: python3 paquetes.py [carpeta_fuente]   (por defecto ../../fuente)
import json, base64, io, os, sys
from PIL import Image
src=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','fuente')
M=json.load(open(os.path.join(src,'texturas-ia.json')))
def esp(k): return (k.startswith('pl_') or k.startswith('pd_') or k.startswith('sp_')) and k not in ('sp_neb','sp_galleta_salada')   # (también se ven en la isla; igual que TEX_IA_ISLA en el juego)
out={(p,t):{} for p in ('isla','esp') for t in ('sd','hd')}
for k,url in M['tex'].items():
    im=Image.open(io.BytesIO(base64.b64decode(url.split(',',1)[1])))
    alpha=im.mode in ('RGBA','LA') or 'transparency' in im.info
    im=im.convert('RGBA' if alpha else 'RGB')
    for t in ('sd','hd'):
        j=im
        if t=='sd' and max(im.size)>512:
            f=512/max(im.size); j=im.resize((max(1,round(im.width*f)),max(1,round(im.height*f))),Image.LANCZOS)
        b=io.BytesIO(); j.save(b,'WEBP',quality=80 if t=='hd' else 78,method=6)
        out[('esp' if esp(k) else 'isla',t)][k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
tam={}
for (p,t),tex in out.items():
    fn=os.path.join(src,'texturas-ia-%s-%s.json'%(p,t)); s=json.dumps({'ver':M['ver'],'tex':tex},separators=(',',':')); open(fn,'w').write(s)
    tam[p+'-'+t]=round(len(s)/1e6,1); print(os.path.basename(fn), len(tex), 'imágenes', tam[p+'-'+t], 'MB')
print('TEX_IA_MB =', json.dumps(tam))
