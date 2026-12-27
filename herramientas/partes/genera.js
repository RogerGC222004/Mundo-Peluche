// convierte funciones del juego en funciones por partes (generadoras): node --expose-internals genera.js archivo.html lista.json
const fs=require('fs'), acorn=require('internal/deps/acorn/acorn/dist/acorn'), [,,F,LJ]=process.argv; let T=fs.readFileSync(F,'utf8'); const O=JSON.parse(fs.readFileSync(LJ,'utf8')), N=new Set(O.nombres), PES=new RegExp(O.pesadas), G=O.versiones||{};
let best=[0,0]; const re=/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g; let m; while((m=re.exec(T))) if(m[1].length>best[1]-best[0]) best=[m.index+m[0].indexOf('>')+1, m.index+m[0].indexOf('>')+1+m[1].length];
const S=T.slice(best[0],best[1]), A=acorn.parse(S,{ecmaVersion:2022,allowReturnOutsideFunction:true}), E=[], raro=[], hecho={}; const gen=new Set(N);
const fnode=n=>/Function/.test(n.type);
const dec={}; (function busca(n){ if(!n||typeof n!=='object') return; if(Array.isArray(n)){ n.forEach(busca); return; } if(n.type==='FunctionDeclaration' && N.has(n.id.name)) dec[n.id.name]=n; for(const k in n) if(k!=='type'&&n[k]&&typeof n[k]==='object') busca(n[k]); })(A);
for(const k of N) if(!dec[k]) raro.push('no está '+k);
// dentro de cada una
for(const k in dec){ const D=dec[k]; if(!D.generator) E.push([D.start+8,D.start+8,'*']); let ly=0, ms=0;
  (function ve(n,p,key){ if(!n||typeof n!=='object') return; if(Array.isArray(n)){ n.forEach(x=>ve(x,p,key)); return; } if(fnode(n) && n!==D) return;
    if(n.type==='ExpressionStatement' && n.expression.type==='CallExpression' && n.expression.callee.type==='Identifier'){ const c=n.expression.callee.name; if(G[c]){ E.push([n.start,n.start,'yield* ']); E.push([n.expression.callee.start,n.expression.callee.end,G[c]]); ms++; } else if(gen.has(c)){ E.push([n.start,n.start,'yield* ']); n._ya=true; } }
    if(/^(For|While|DoWhile|ForOf|ForIn)/.test(n.type) && n.body && n.body.type==='BlockStatement'){ const txt=S.slice(n.body.start,n.body.end); if(PES.test(txt) && !/^\{\s*yield/.test(txt)){ E.push([n.body.start+1,n.body.start+1,' yield;']); ly++; } }
    for(const q in n) if(q!=='type'&&q[0]!=='_'&&n[q]&&typeof n[q]==='object') ve(n[q],n,q); })(D.body,null,''); hecho[k]=[ly,ms]; }
// quién las llama: solo desde otra por partes, como una instrucción (o ya con yield*)
(function llama(n,f,ys){ if(!n||typeof n!=='object') return; if(Array.isArray(n)){ n.forEach(x=>llama(x,f,ys)); return; } const f2=fnode(n)?n:f; if(n.type==='YieldExpression' && n.delegate) ys=n.argument;
  if(n.type==='CallExpression' && n.callee.type==='Identifier' && N.has(n.callee.name) && ys!==n){ const enG=f && f.id && N.has(f.id.name); if(!(enG && n._st)) raro.push('llamada a '+n.callee.name+' en '+((f&&f.id&&f.id.name)||'?')+' «'+S.slice(Math.max(0,n.start-60),n.end+20).replace(/\n/g,' ')+'»'); }
  if(n.type==='ExpressionStatement' && n.expression.type==='CallExpression') n.expression._st=true;
  for(const q in n) if(q!=='type'&&q[0]!=='_'&&n[q]&&typeof n[q]==='object') llama(n[q],f2,ys); })(A,null,null);
E.sort((a,b)=>b[0]-a[0]||b[1]-a[1]); let R=S; for(const [a,b,t] of E) R=R.slice(0,a)+t+R.slice(b); fs.writeFileSync(F+'.gen',T.slice(0,best[0])+R+T.slice(best[1])); console.log(JSON.stringify({hecho,raro,n:E.length}));
