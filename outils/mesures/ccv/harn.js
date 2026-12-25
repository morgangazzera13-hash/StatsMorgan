// essais hors application : mêmes fonctions que l'app, plus un a priori de position
const fs=require('fs'),src=fs.readFileSync('/home/claude/app37.js','utf8').split('\n');
const get=(a,b)=>{const i=src.findIndex(l=>l.startsWith(a)),j=src.findIndex((l,k)=>k>i&&l.startsWith(b));return src.slice(i,j).join('\n')};
const code='const TD='+(process.env.TD||128)+',TQ=24;\n'+get('function trFit','const trDot')+'\n'+get('const trDot','// rallies :');
module.exports=new Function(code+';return{trFit,trDot,trVit,trRnd,TD,TQ}')();
const o=JSON.parse(fs.readFileSync(process.env.FR||'/home/claude/ccv/fr.json'));
const dec=D=>{const s=D.i8!==undefined?D.i8:D;const b=Buffer.from(s,'base64');return new Int8Array(b.buffer.slice(b.byteOffset,b.byteOffset+b.length))};
const K=Object.keys(o.r).sort((a,b)=>parseFloat(a)-parseFloat(b));
const RA=K.map(k=>{const[s,e]=k.split('-').map(Number);return{k,s,e,F:o.r[k].map(f=>({t:f.t,b:f.b,D:f.D.i8!==undefined||typeof f.D==='string'?dec(f.D):Int8Array.from(Object.values(f.D))}))}});
const TP=o.t.map(p=>({...p,D:dec(p.D)}));TP.forEach(p=>{const r=RA.find(r=>p.t>=r.s-1&&p.t<=r.e+1);if(r){r.F=r.F.filter(f=>Math.abs(f.t-p.t)>.1);r.F.push({t:p.t,b:p.b,D:p.D,tap:p.j});r.F.sort((a,b)=>a.t-b.t)}});
module.exports.RA=RA;module.exports.TP=TP;
if(require.main===module){console.log(RA.length,RA[0].F.length,RA[0].F[0].D.length,RA[0].F[0].b.length,TP.map(t=>[t.t,t.j,t.D.length,t.b.length]),typeof o.r[K[0]][0].D,JSON.stringify(o.r[K[0]][0].D).slice(0,80))}
