// v319: arma la versión para itch.io: una carpeta y su .zip (un index.html con sus texturas; se sube tal cual a itch.io).
// Uso: node herramientas/itch.js [carpeta de salida]
// Parte de la misma versión web. Quita lo de instalar como app. three.js, PeerJS y las letras van adentro si están en app/node_modules (en GitHub, después de «npm install»); si no, se piden a internet.
const fs=require('fs'), path=require('path'), os=require('os'), {execFileSync}=require('child_process');
const ROOT=path.join(__dirname,'..'), OUT=path.resolve(process.argv[2]||path.join(ROOT,'salida-itch')), LIB=path.join(OUT,'lib'), NM=process.env.MP_NODE_MODULES||path.join(ROOT,'app','node_modules');
fs.rmSync(OUT,{recursive:true,force:true}); fs.mkdirSync(LIB,{recursive:true});
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'mp-itch-'));
execFileSync(process.execPath,[path.join(__dirname,'build.js'),path.join(ROOT,'fuente','mundo-peluche.html'),path.join(tmp,'index.html')],{stdio:'inherit'});
let h=fs.readFileSync(path.join(tmp,'index.html'),'utf8'); const dentro=[];
const lib=(url,de,a)=>{ if(!h.includes('<script src="'+url+'">')) throw new Error('No encontré: '+url); if(!fs.existsSync(de)) return; h=h.replace('<script src="'+url+'">','<script src="lib/'+a+'">'); fs.copyFileSync(de,path.join(LIB,a)); dentro.push(a); };
lib('https://cdnjs.cloudflare.com/ajax/libs/three.js/0.159.0/three.min.js',process.env.MP_THREE||path.join(NM,'three','build','three.min.js'),'three.min.js');
lib('https://unpkg.com/peerjs@1.5.4/dist/peerjs.min.js',path.join(NM,'peerjs','dist','peerjs.min.js'),'peerjs.min.js');
{ const L=[['Sniglet','sniglet',[400,800]],['Nunito','nunito',[500,700,800]]], f=(id,w)=>path.join(NM,'@fontsource',id,'files',`${id}-latin-${w}-normal.woff2`);
  if(L.every(([,id,ws])=>ws.every(w=>fs.existsSync(f(id,w))))){ let css=''; for(const [fam,id,ws] of L) for(const w of ws){ const b=path.basename(f(id,w)); fs.copyFileSync(f(id,w),path.join(LIB,b)); css+=`@font-face{font-family:'${fam}';font-style:normal;font-weight:${w};font-display:swap;src:url(${b}) format('woff2');}\n`; }
    fs.writeFileSync(path.join(LIB,'letras.css'),css); h=h.replace('<link rel="preconnect" href="https://fonts.googleapis.com">','').replace(/<link rel="stylesheet" href="https:\/\/fonts\.googleapis\.com\/css2[^"]*">/,'<link rel="stylesheet" href="lib/letras.css">'); if(!h.includes('lib/letras.css')) throw new Error('No encontré las letras'); dentro.push('letras'); } }
// lo que es solo de la página web: instalar como app y abrir sin internet
h=h.replace(/<link rel="manifest"[^>]*>\n?/,'').replace(/<link rel="icon"[^>]*>\n?/,'').replace(/<link rel="apple-touch-icon"[^>]*>\n?/,'').replace(/<meta name="mobile-web-app-capable"[^>]*>\n?/,'').replace(/<script>if\('serviceWorker' in navigator[^<]*<\/script>\n?/,'');
if(/serviceWorker\.register|rel="manifest"/.test(h)) throw new Error('Quedó algo de la instalación');
// las herramientas de prueba (copiar tu ubicación, coordenadas) no salen aquí
{ const a="if(window.__MP_APP){ ui('copyLocBtn')"; if(!h.includes(a)) throw new Error('No encontré: copyLocBtn'); h=h.replace(a,"if(window.__MP_APP || window.__MP_ITCH){ ui('copyLocBtn')").replace('<head>','<head>\n<script>window.__MP_ITCH=true;</script>'); }
fs.writeFileSync(path.join(OUT,'index.html'),h);
for(const p of ['isla','esp']) for(const t of ['sd','hd']){ const f='texturas-ia-'+p+'-'+t+'.json'; fs.copyFileSync(path.join(tmp,f),path.join(OUT,f)); }
if(!fs.readdirSync(LIB).length) fs.rmdirSync(LIB); fs.rmSync(tmp,{recursive:true,force:true});
const zip=OUT+'.zip'; fs.rmSync(zip,{force:true}); execFileSync('zip',['-qr9',zip,'.'],{cwd:OUT});
console.log('itch listo · versión',(/const GAME_VERSION='([^']+)'/.exec(h)||[])[1],'· adentro:',dentro.join(', ')||'nada','·',(fs.statSync(zip).size/1048576).toFixed(1)+' MB');
