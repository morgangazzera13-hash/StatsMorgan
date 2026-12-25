// suivi mesuré sur les cadres annotés d'un match pro : node geval.js <det> <set> <opp>
const NT=+(process.env.NT||4);const fs=require('fs');const[,,DET,V,OPP]=process.argv,ann=JSON.parse(fs.readFileSync(`/home/claude/graz/ann${V}.json`)).filter(a=>a[2]==+OPP),Y=200;
const b64=s=>{const x=Buffer.from(s.i8||s,'base64');return new Int8Array(x.buffer.slice(x.byteOffset,x.byteOffset+x.length))};
const src=fs.readFileSync('/home/claude/app39.js','utf8').split('\n');const get=(a,c)=>{const i=src.findIndex(l=>l.startsWith(a)),j=src.findIndex((l,k)=>k>i&&l.startsWith(c));return src.slice(i,j).join('\n')};
const mk=(TD,rot)=>new Function(`const TD=${TD},TC0=128,TI=32,TQ=24,TW=1280;\n`+get('function trFit','const trDot')+'\n'+get('const trDot','// joueur en l')+'\n'+fs.readFileSync(rot,'utf8')+';return{trSolve,trRot,trReview,rotMed}')();
const M={v38:mk(128,'/home/claude/rot38.js'),v39:mk(160,process.env.ROT||'/home/claude/rot39.js')};
const det=JSON.parse(fs.readFileSync(DET)),K=Object.keys(det.r).sort((x,y)=>parseFloat(x)-parseFloat(y));
const mix=f=>{const n=f.b.length,D=b64(f.D),I=b64(f.I),O=new Int8Array(n*320);for(let i=0;i<2*n;i++){O.set(D.subarray(i*128,i*128+128),i*160);O.set(I.subarray((i>>1)*32,(i>>1)*32+32),i*160+128)}return O};
const R0={v38:[],v39:[]};for(const k of K){const[s,e]=k.split('-').map(Number);for(const v of['v38','v39'])R0[v].push({s,e,F:det.r[k].map(f=>({t:f.t,b:f.b,D:v==='v38'?b64(f.D):mix(f)}))})}
const iou=(p,q)=>{const w=Math.max(0,Math.min(p[2],q[2])-Math.max(p[0],q[0]))*Math.max(0,Math.min(p[3],q[3])-Math.max(p[1],q[1]));return w/((p[2]-p[0])*(p[3]-p[1])+(q[2]-q[0])*(q[3]-q[1])-w)};
const RO={5:{2:'Réceptionneur-attaquant',9:'Réceptionneur-attaquant',3:'Central',4:'Central',10:'Passeur',14:'Pointu'},4:{}}[V];
const rnd=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
(async()=>{const tot={};for(const n of Object.keys(RO).map(Number)){
 // instants où l'annotation dit où il est, avec la boîte détectée qui correspond
 const A=ann.filter(a=>a[1]===n),P=[];R0.v39.forEach((r,i)=>r.F.forEach((f,m)=>{const a=A.find(a=>Math.abs(a[0]-f.t)<.045);if(!a)return;const B=[a[3],a[4]-Y,a[5],a[6]-Y];let j=-1,u=.3;f.b.forEach((q,x)=>{const z=iou(q,B);if(z>u){u=z;j=x}});P.push({i,m,j,B})}));
 const G=P.filter(p=>p.j>=0);const res={};
 for(let tr=0;tr<3;tr++){const g=rnd(n*10+tr),H=[...G].sort(()=>g()-.5),T=[];for(const p of H){if(T.length<NT&&!T.some(q=>q.i===p.i))T.push(p)}if(T.length<3)continue;
  for(const v of['v39']){const RA=R0[v].map(r=>({...r,F:r.F.map(f=>({...f}))}));const TP=T.map(p=>{const f=RA[p.i].F[p.m];f.tap=p.j;return{t:f.t,b:f.b,D:f.D,j:p.j}});const o=await M[v].trSolve(RA,TP),mar=M[v].rotMed(RA.map((r,i)=>M[v].trReview(r,o.R[i],o.S[i]).mar)),q=await M[v].trRot(RA,TP,RO[n],o.S,o.C,Y);
   for(const[nm,R]of[[v+' libre',o.R],[v+' rotations',q&&q.R]]){if(!R)continue;const z=res[nm]=res[nm]||[0,0,0];G.forEach(p=>{if(T.some(q=>q.i===p.i&&q.m===p.m))return;const x=R[p.i][p.m];z[x<0?2:x===p.j?0:1]++})}
   if(q&&!tr)res['k '+v]=q.K.map(k=>'165432'[k]).join('')+' marge '+mar.toFixed(1)}}
 console.log('n°'+n,RO[n],'instants',G.length,JSON.stringify(res));for(const k in res)if(Array.isArray(res[k])){const t=tot[k]=tot[k]||[0,0,0];res[k].forEach((x,i)=>t[i]+=x)}}
 for(const k in tot){const[a,b,c]=tot[k];console.log(k,'suivi juste',(100*a/(a+b)).toFixed(0)+' % des images où il est suivi,','absent',(100*c/(a+b+c)).toFixed(0)+' %',tot[k].join('/'))}})();
