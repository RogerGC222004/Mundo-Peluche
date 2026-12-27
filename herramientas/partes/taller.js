// el taller de figuras (árboles, adornos de planetas…) por partes: cada función que arma una figura se vuelve generadora, y quien la llama también (node --expose-internals taller.js archivo.html)
const fs=require('fs'), acorn=require('internal/deps/acorn/acorn/dist/acorn'), F=process.argv[2]; const T=fs.readFileSync(F,'utf8');
let best=[0,0]; const re=/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g; let m; while((m=re.exec(T))) if(m[1].length>best[1]-best[0]) best=[m.index+m[0].indexOf('>')+1, m.index+m[0].indexOf('>')+1+m[1].length];
const S=T.slice(best[0],best[1]), A=acorn.parse(S,{ecmaVersion:2022,allowReturnOutsideFunction:true}); const fn=n=>!!n&&/Function/.test(n.type), hijos=n=>{ const L=[]; for(const k in n) if(k!=='type'&&k[0]!=='_'&&n[k]&&typeof n[k]==='object'){ if(Array.isArray(n[k])) L.push(...n[k].filter(x=>x&&typeof x==='object')); else if(n[k].type) L.push(n[k]); } return L; };
const r0=S.indexOf('\nfunction adNuevo('), r1=S.indexOf('\n',S.indexOf('\nAD.neon={')+1); if(r0<0||r1<0) throw 'sin región'; let r2=r1; 
// el cuerpo grande donde vive todo
let cuerpo=null; (function b(n){ if(cuerpo) return; if(Array.isArray(n.body)&&n.body.some(x=>x.type==='FunctionDeclaration'&&x.id.name==='adNuevo')){ cuerpo=n.body; return; } hijos(n).forEach(b); })(A);
const R=cuerpo.filter(n=>n.start>=r0 && (n.start<=r1 || (n.type==='ExpressionStatement'&&S.slice(n.start,n.start+7)==='AD.neon')));
const nom=new Map(), tabla=[]; for(const n of R){ if(n.type==='FunctionDeclaration') nom.set(n.id.name,n); else if(n.type==='VariableDeclaration') for(const d of n.declarations){ if(d.id.type==='Identifier'&&fn(d.init)) nom.set(d.id.name,d.init); else if(d.init) (function t(q){ if(fn(q)){ tabla.push(q); return; } hijos(q).forEach(t); })(d.init); } else (function t(q){ if(fn(q)){ tabla.push(q); return; } hijos(q).forEach(t); })(n); }
const BASE=new Set(['adSabana','adPrisma','adPrismaL','adPiel','arFronda']), NO=new Set(['adNuevo','adPunto','adTapa','adGeo','adMolde','arGeo','moGeo','adMoldeG','arGeoG','fdoMolde','zpFigura','arvArma','arvFiguras']); const HOF={adCon:'adConG'}, G=new Set(BASE);
const llama=(n,X)=>{ let si=false; (function v(q){ if(si) return; if(q.type==='CallExpression'&&q.callee.type==='Identifier'&&X.has(q.callee.name)){ si=true; return; } hijos(q).forEach(v); })(n); return si; };
for(let c=true;c;){ c=false; for(const [k,n] of nom) if(!G.has(k)&&!NO.has(k)&&llama(n,G)){ G.add(k); c=true; } }
const ab=new Map(), ce=new Map(), re2=[], raro=[], pon=(M,p,t)=>{ (M.get(p)||M.set(p,[]).get(p)).push(t); }; let nd=0, ny=0, nf=0, nv=0;
const usaThis=n=>{ let s=false; (function v(q){ if(q.type==='ThisExpression'||(q.type==='Identifier'&&q.name==='arguments')) s=true; if(!s) hijos(q).forEach(x=>{ if(x.type!=='FunctionExpression') v(x); }); })(n.body); return s; };
function cabeza(n){ if(usaThis(n)) raro.push('this en '+S.slice(n.start,n.start+80)); if(n.type==='ArrowFunctionExpression'){ const P=n.params; re2.push([n.start,n.body.start,'function*('+(P.length?S.slice(P[0].start,P[P.length-1].end):'')+')']); 
    if(n.body.type!=='BlockStatement'){ let a=n.body.start; // paréntesis alrededor de un objeto
      re2[re2.length-1][1]=a; const pre=S.slice(n.start,a); if(/\(\s*$/.test(pre)&&!/=>\s*$/.test(pre)){ re2[re2.length-1][2]+='{ return ('; let e=n.body.end; while(S[e]!==')') e++; re2.push([n.body.end,e+1,'); }']); } else { re2[re2.length-1][2]+='{ return ('; return ()=>pon(ce,n.body.end,'); }'); } } }
  else if(n.type==='FunctionDeclaration'||n.type==='FunctionExpression'){ if(!n.generator) pon(ab,n.start+8,'*'); } }
const convierte=(n,loc)=>{ const fin=cabeza(n); cuerpoDe(n,loc); if(fin) fin(); };
function cuerpoDe(n,loc){ hijos(n).forEach(q=>{ if(q!==n.id) ve(q,true,loc); }); }
function ve(n,gen,loc){ if(fn(n)){ // flecha de adentro que no se convirtió
    const X=new Set([...G,...loc]); if(llama(n,X)){ hijos(n).forEach(q=>ve(q,false,loc)); } return; }
  if(n.type==='BlockStatement'||n.type==='Program'){ // nombres de adentro que son flechas que arman
    const L=new Set(loc); for(let c=true;c;){ c=false; for(const s of n.body) if(s.type==='VariableDeclaration') for(const d of s.declarations) if(d.id.type==='Identifier'&&fn(d.init)&&!L.has(d.id.name)&&gen&&llama(d.init,new Set([...G,...L]))){ L.add(d.id.name); c=true; } } loc=L; }
  if(n.type==='VariableDeclarator'&&n.id.type==='Identifier'&&fn(n.init)&&loc.has(n.id.name)&&gen){ nf++; convierte(n.init,loc); return; }
  if(n.type==='CallExpression'){ const X=new Set([...G,...loc]), c=n.callee;
    if(gen&&c.type==='MemberExpression'&&!c.computed&&(c.property.name==='forEach'||c.property.name==='map')&&n.arguments.length===1&&fn(n.arguments[0])&&llama(n.arguments[0],X)){ const f=n.arguments[0]; pon(ab,n.start,'(yield* '+(c.property.name==='map'?'adMapa':'adCada')+'('); ve(c.object,gen,loc); re2.push([S.lastIndexOf('.',c.property.start),f.start,',']); convierte(f,loc); pon(ce,n.end,')'); nf++; return; }
    if(gen&&c.type==='Identifier'&&HOF[c.name]){ const f=n.arguments.find(q=>fn(q)&&llama(q,X)); if(f){ pon(ab,n.start,'(yield* '); re2.push([c.start,c.end,HOF[c.name]]); n.arguments.forEach(q=>{ if(q===f)convierte(f,loc); else ve(q,gen,loc); }); pon(ce,n.end,')'); nf++; return; } }
    if(c.type==='Identifier'&&X.has(c.name)){ pon(ab,n.start,gen?'(yield* ':'deUna('); n.arguments.forEach(q=>ve(q,gen,loc)); pon(ce,n.end,')'); gen?ny++:nd++; return; } }
  if(n.type==='CallExpression'&&n.callee.type!=='Identifier'){ let val=false; (function v(q){ if(fn(q)||q.type==='CallExpression') return; if(q.type==='Identifier'&&(G.has(q.name)||loc.has(q.name))) { val=true; q._ok=true; } if(q.type==='MemberExpression'){ v(q.object); return; } hijos(q).forEach(v); })(n.callee); if(val){ pon(ab,n.start,gen?'(yield* adYa(':'adYaS('); hijos(n).forEach(q=>ve(q,gen,loc)); pon(ce,n.end,gen?'))':')'); nv++; return; } }
  hijos(n).forEach(q=>ve(q,gen,loc)); }
let nv0=0, nt=0; const conv=[...G].filter(k=>nom.has(k)); for(const k of conv){ const n=nom.get(k); convierte(n,new Set()); } for(const n of tabla) if(llama(n,G)){ nt++; convierte(n,new Set()); }
// fuera del taller: quien llame a una de ellas, de una vez
const dentro=new Set([...conv.map(k=>nom.get(k)),...tabla.filter(n=>llama(n,G))]); (function v(n){ if(dentro.has(n)) return; if(n.type==='CallExpression'&&n.callee.type==='Identifier'&&G.has(n.callee.name)){ pon(ab,n.start,'deUna('); pon(ce,n.end,')'); nd++; } hijos(n).forEach(v); })(A);
(function v(n,p,k){ if(n.type==='Identifier'&&G.has(n.name)&&!n._ok){ const dec=p&&((p.type==='CallExpression'&&p.callee===n)||(p.id===n)||(p.type==='Property'&&p.key===n&&!p.shorthand)||(p.type==='MemberExpression'&&p.property===n&&!p.computed)); if(!dec) raro.push('suelta '+n.name+' «'+S.slice(n.start-50,n.end+30).replace(/\n/g,' ')+'»'); } hijos(n).forEach(q=>v(q,n)); })(A,null);
re2.sort((a,b)=>a[0]-b[0]); const P=[...new Set([...ab.keys(),...ce.keys(),...re2.map(r=>r[0])])].sort((a,b)=>a-b); let out='', p=0, i=0;
for(const q of P){ if(q<p) { raro.push('encimado en '+S.slice(q-40,q+40)); continue; } out+=S.slice(p,q); p=q; for(const t of ce.get(q)||[]) out+=t; const RR=re2.filter(r=>r[0]===q); for(const t of ab.get(q)||[]) out+=t; for(const r of RR){ out+=r[2]; p=r[1]; } }
out+=S.slice(p); fs.writeFileSync(F+'.gen',T.slice(0,best[0])+out+T.slice(best[1])); console.log(JSON.stringify({conv:conv.length,nt,ny,nd,nf,nv,raro:raro.slice(0,12),nombres:conv.join(' ')}));
