// Quita los comentarios del código al publicar (el archivo de trabajo se queda igual). No cambia nombres ni acorta nada:
// después de quitarlos compara pieza por pieza que el código sea exactamente el mismo; si algo no coincide, se detiene.
const acorn=require('./lib/acorn.js');
const OPC={ecmaVersion:'latest', allowReturnOutsideFunction:true, allowAwaitOutsideFunction:true, allowHashBang:true};
function piezas(s){ const T=[]; acorn.parse(s,{...OPC, onToken:t=>T.push(t.type.label+'|'+(t.value===undefined?'':t.value && t.value.pattern!==undefined?t.value.pattern+'/'+t.value.flags:String(t.value)))}); return T; }
function sinComentarios(s){ const C=[], A=[]; acorn.parse(s,{...OPC, onComment:(b,t,i,f)=>C.push([i,f,b,t]), onToken:A}); if(!C.length) return s;
  let o='', p=0; for(const [i,f,bloque,txt] of C){ let a=s.slice(p,i); p=f;
    if(!bloque) o+=a.replace(/[ \t]+$/,''); else o+=a+(txt.includes('\n')?'\n':/[\w$]$/.test(a) && /^[\w$]/.test(s.slice(f,f+1))?' ':''); }
  o+=s.slice(p);
  const x=A.map(t=>t.type.label+'|'+(t.value===undefined?'':t.value && t.value.pattern!==undefined?t.value.pattern+'/'+t.value.flags:String(t.value))), y=piezas(o); if(x.length!==y.length) throw new Error('limpia: cambió el código ('+x.length+' → '+y.length+')'); for(let i=0;i<x.length;i++) if(x[i]!==y[i]) throw new Error('limpia: cambió la pieza '+i+': '+x[i].slice(0,60));
  return o; }
// las líneas vacías que quedan se quitan solo si no están dentro de un texto con acentos graves
function sinVacias(s){ const M=[]; acorn.parse(s,{...OPC, onToken:t=>{ if(t.type.label==='template') M.push([t.start,t.end]); }}); let k=0; return s.replace(/\n(?:[ \t]*\n)+/g,(m,i)=>{ while(k<M.length && M[k][1]<=i) k++; return k<M.length && M[k][0]<i+m.length && M[k][1]>i ? m : '\n'; }); }
// en una página: solo los <script> con código adentro
function limpiaPagina(h){ return h.replace(/(<script(?![^>]*\bsrc=)(?![^>]*type="(?!text\/javascript|module))[^>]*>)([\s\S]*?)(<\/script>)/g,(m,a,s,z)=>s.trim()?a+sinVacias(sinComentarios(s))+z:m); }
module.exports={limpiaPagina, sinComentarios};
if(require.main===module){ const fs=require('fs'), [a,b]=process.argv.slice(2), h=fs.readFileSync(a,'utf8'), t=limpiaPagina(h); fs.writeFileSync(b,t); console.log('sin comentarios:',(h.length/1e6).toFixed(2),'→',(t.length/1e6).toFixed(2),'MB'); }
