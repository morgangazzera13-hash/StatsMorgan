// ===== v34 : mes actions trouvées toutes seules, puis validées une par une =====
// 1. chaque cassure de la trajectoire du ballon est une touche ; 2. mes mains sont-elles dessus ? 3. la suite du ballon donne le geste
let PO=null,TC=null,VAB=0; // TC : {k, v} touches de la vidéo affichée
async function poEngine(){if(PO)return PO;const e=await trEngine();let b;try{const m=await fetch(new URL('posture.onnx',location.href).href);if(!m.ok)throw 0;b=new Uint8Array(await m.arrayBuffer())}catch(x){throw new Error('Il manque posture.onnx. Ajoute ce fichier sur GitHub, puis réessaie avec du réseau.')}
 const s=await e.ort.InferenceSession.create(b,{executionProviders:['wasm'],graphOptimizationLevel:'all'});return PO=async d=>{const o=await s.run({[s.inputNames[0]]:new e.ort.Tensor('float32',d,[1,256,256,3])});return s.outputNames.map(n=>o[n]).find(x=>x.data.length===195).data}}
const arcAt=(a,t)=>{const d=t-(a[0]+a[1])/2;return[a[2]+a[3]*d,a[4]+a[5]*d+a[6]/2*d*d]};
function tcArcs(A){const L=[];for(const a of A.slice().sort((x,y)=>x[0]-y[0]||x[1]-y[1])){const p=L[L.length-1];if(p&&a[0]<p[1]-.15){if(a[7]>p[7])L[L.length-1]=a}else L.push(a)}return L}
function tcJoin(L){const O=[];for(let i=0;i+1<L.length;i++){const a=L[i],b=L[i+1];if(b[0]-a[1]>=1.2)continue;let z=[1e9];for(let t=a[1]-.3;t<b[0]+.3;t+=.02){const p=arcAt(a,t),q=arcAt(b,t),d=Math.hypot(p[0]-q[0],p[1]-q[1]);if(d<z[0])z=[d,t,p[0]+q[0],p[1]+q[1]]}if(z[0]<40)O.push({t:z[1],x:z[2],y:z[3],a,b})}return O}
// mon cadre à un instant, dans une image de 1280 de large
function tcBox(r,t){const P=r.P;if(!P.length||t<r.s-.5||t>r.e+.5)return null;let a=0,z=P.length;while(a<z){const m=a+z>>1;P[m][0]<=t?a=m+1:z=m}const p=P[Math.max(0,a-1)],q=P[Math.min(P.length-1,a)],u=q[0]>p[0]?Math.max(0,Math.min(1,(t-p[0])/(q[0]-p[0]))):0,Y=TR.res.Y,b=[1,2,3,4].map(i=>p[i]+(q[i]-p[i])*u);return[b[0],b[1]+Y,b[2],b[3]+Y]}
const tcDist=(b,x,y)=>{const h=b[3]-b[1];return Math.hypot(Math.max(b[0]-x,0,x-b[2]),Math.max(b[1]-.25*h-y,0,y-b[1]-.75*h))/h};
// qui sert : balle lancée tout près de la caméra, ou qui s'en éloigne = nous. 2 = sûr, 1 = moins sûr
function tcSrv(L,s){const A=L.filter(a=>a[0]>s.s-1.2&&a[0]<s.s+2.6);if(!A.length)return'';if(A.some(a=>a[6]*2>1500))return'N2';const f=A.find(a=>a[7]>=6);if(!f)return'';const g=f[6]*2;return f[5]>80&&g<650?'N'+(f[5]>110?2:1):'E'+(g>560&&g<1050&&Math.abs(f[5])<60?2:1)}
const tcCv=document.createElement('canvas');tcCv.width=tcCv.height=256;
async function tcPose(b){const vw=vid.videoWidth,z=vw/TW,S=Math.max(b[3]-b[1],b[2]-b[0])*1.25,x=(b[0]+b[2])/2-S/2,y=(b[1]+b[3])/2-S/2,g=tcCv.getContext('2d',{willReadFrequently:true}),k=256/(S*z);g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,256,256);g.setTransform(k,0,0,k,-x*z*k,-y*z*k);g.drawImage(vid,0,0);
 const p=g.getImageData(0,0,256,256).data,d=new Float32Array(196608);for(let i=0,j=0;j<d.length;i+=4){d[j++]=p[i]/255;d[j++]=p[i+1]/255;d[j++]=p[i+2]/255}const o=await(await poEngine())(d),P=[];for(let i=0;i<33;i++)P.push([o[i*5]*S/256+x,o[i*5+1]*S/256+y]);return P}
// chance que ce soit moi : réglée sur les 60 échanges de « Entraînement test » (24/12/2026)
const tcP=(d,g,ds,top,w,gap)=>1/(1+Math.exp(-(1.59-4.65*Math.min(1.2,d)-2.55*Math.max(0,3.4-g)-1.6*Math.max(0,g-5)-3.92*Math.min(.6,ds)+6.67*Math.max(-.35,Math.min(.2,top))+2.69*w-2.6*Math.min(.6,gap))));
function tcGeste(c,s,first,srv){if(c.vo>-2.05)return'Attaque';const dt=c.t-s.s,E=srv[0]!=='N';if(E&&first&&dt>2.2&&dt<4.2&&c.gi<3.65)return'Réception';return c.top>.1||E&&dt<5?'Relais':'Défense'}
async function tcScan(){const k=VK(),R=TR.res;if(!R||TR.on||AN||!vid.getAttribute('src'))return;TR.on=true;TR.stop=false;VS.on=false;vid.pause();vid.muted=true;trUi();$('trbar').firstElementChild.style.width='0';trMsg('Recherche de tes actions…');if(navigator.wakeLock&&!wl)try{wl=await navigator.wakeLock.request('screen')}catch(e){}
 let err='',v=null;try{const B=await trGet('b:'+k),A=B&&B.a?tcArcs(B.a):[],J=tcJoin(A),H=R.r.filter(r=>r.st).flatMap(r=>r.P.map(p=>p[4]-p[2])).sort((a,b)=>a-b),med=H[H.length>>1]||0,V={},Q=[],L=[],t0=performance.now();
  for(const s of VS.segs){const r=rvRes(s),key=trKey(s);let sv=tcSrv(A,s),me=0;if(r){const h=r.P.filter(p=>p[0]>s.s-.3&&p[0]<s.s+2.6).map(p=>(p[4]-p[2])/med),mx=Math.max(0,...h);if(h.filter(x=>x>1.18).length>=4&&(mx>1.27||mx>1.2&&sv[0]==='N')&&mx/Math.min(...h)>1.12){let l=h.length-1;while(h[l]<=1.18)l--;me=l<h.length-1&&h[l+1]/h[l]<.7?.45:.95;sv='N2'}}V[key]=sv;if(!r)continue;const f=A.find(a=>a[0]>s.s-1.2&&a[0]<s.s+2.6);
   const C=J.filter(c=>c.t>=s.s-1&&c.t<=s.e+.5).map((c,i)=>({...c,first:!i,b0:tcBox(r,c.t)})).filter(c=>c.b0&&(c.ds=tcDist(c.b0,c.x,c.y))<=.6);Q.push({s,r,key,sv,me,f,C})}
  const tot=Q.reduce((n,q)=>n+q.C.length,0);let n=0;
  for(const q of Q){const st=q.me?q.f?Math.max(q.s.s-.5,q.f[0]-.2):q.s.s+1:-9,K=[];if(q.me)K.push({t:st,g:'Service',p:q.me,a:q.s.s-.8});
   for(const c of q.C){if(TR.stop||VK()!==k)throw 0;n++;if(c.t<st+1.2)continue;await seekVideo(c.t);await trPaint();const P=await tcPose(c.b0),h=c.b0[3]-c.b0[1],sh=(P[11][1]+P[12][1])/2,G=[c.a,c.b].filter(a=>a[7]>=6).map(a=>a[6]*2/h);
    c.d=Math.min(...[15,16,17,18,19,20,21,22].map(i=>Math.hypot(P[i][0]-2*arcAt(c.a,c.t)[0],P[i][1]-2*arcAt(c.a,c.t)[1])))/h;c.top=(sh-Math.min(P[15][1],P[16][1]))/h;c.gi=c.a[6]*2/h;c.vo=(c.b[5]+c.b[6]*(c.t-(c.b[0]+c.b[1])/2))*2/h;c.p=tcP(c.d,G.length?G.reduce((a,b)=>a+b)/G.length:4,c.ds,c.top,(c.b0[2]-c.b0[0])/h,Math.hypot(P[15][0]-P[16][0],P[15][1]-P[16][1])/h);
    if(c.p>=.35)K.push({t:c.t,g:tcGeste(c,q.s,c.first,q.sv),p:c.p});$('trbar').firstElementChild.style.width=100*n/tot+'%';const e=(performance.now()-t0)/1000;trMsg(e>4?'Recherche de tes actions, encore '+fmt(e/n*(tot-n))+' environ. Garde l’écran allumé.':'Recherche de tes actions…')}
   // sauts sans touche : block proposé
   for(const j of rvJumps(q.r))if(j.t>st+3.6&&!K.some(x=>Math.abs(x.t-j.t)<1))K.push({t:j.t,g:j.g==='Service'?'Block':j.g,p:.45});
   K.sort((a,b)=>a.t-b.t).forEach(x=>L.push({t:+x.t.toFixed(2),g:x.g,p:+x.p.toFixed(2),...(x.a!=null?{a:+Math.max(0,x.a).toFixed(1)}:{})}))}
  v={v:1,L,V,n:tot,sec:Math.round((performance.now()-t0)/1000)}}catch(e){if(e)err=e.message||'erreur inconnue'}
 vid.pause();vid.muted=false;TR.on=false;if(wl){try{wl.release()}catch(e){}wl=null}if(VK()!==k)return;if(v){TC={k,v};await trPut('c:'+k,v).catch(()=>{})}const nb=v?vaTodo().length:0;trUi();trMsg(err?'Recherche des actions interrompue : '+err:v?`${v.L.length} action${v.L.length>1?'s':''} trouvée${v.L.length>1?'s':''} en ${fmt(v.sec)}.`:'Recherche des actions en pause.')}
const tcOn=()=>TC&&TC.k===VK()?TC.v:null,tcOff=k=>{if(TC&&TC.k===k)TC=null;return trTx('readwrite',s=>s.delete('c:'+k)).catch(()=>{})};
// ----- ce qu'il reste à valider : les moins sûres d'abord, sans celles déjà notées -----
function vaTodo(){const v=tcOn();if(!v)return[];const D=M().va&&M().va.D||[],A=AV().filter(a=>a.t!=null).sort((a,b)=>a.t-b.t),U=new Set(),O=[];
 for(const p of v.L){if(!VS.segs.some(s=>p.t>s.s-1.2&&p.t<s.e+.6)||D.some(d=>Math.abs(d.t-p.t)<.3))continue;
  // une action saisie à la main est notée un peu après la touche
  const s=VS.segs.find(s=>p.t>s.s-1.2&&p.t<s.e+.6),c=A.filter(a=>!U.has(a)&&(a.t-p.t>-1.2&&a.t-p.t<4.5||a.g===p.g&&a.t>=s.s-1&&a.t<=s.e+.5)).sort((a,b)=>(a.g!==p.g)-(b.g!==p.g)||Math.abs(a.t-p.t-1)-Math.abs(b.t-p.t-1))[0];if(c){U.add(c);continue}O.push(p)}
 return O.sort((a,b)=>(a.p>=.6)-(b.p>=.6)||a.t-b.t)}
const vaN=()=>M().va&&M().va.D?M().va.D.length:0,vaDone=()=>!!tcOn()&&vaN()>0&&!vaTodo().length;
// score rempli tout seul : l'équipe qui sert a gagné le point d'avant. a : 1 trouvé, 2 à vérifier
function wAuto(){const m=M(),v=tcOn();if(!v)return;const W=wInit(),z=W.slice().sort((a,b)=>b.t-a.t)[0];if(!z&&(m.rv&&m.rv.i||Object.values(m.sc||{}).some(z=>z[0]||z[1])))return;
 const sc={};let set=z?z.set:slot()||1,u=z?z.us:0,h=z?z.th:0;const nx=()=>{if(!slot()&&set<5&&Math.max(u,h)>=25&&Math.abs(u-h)>1){set++;u=h=0}};nx();
 VS.segs.forEach((s,i)=>{if(z&&s.s<z.t)return;const n=VS.segs[i+1],x=n?v.V[trKey(n)]||'':'';if(!x)return;const w=x[0]==='N'?'us':'th';w==='us'?u++:h++;W.push({t:+((s.s+s.e)/2).toFixed(1),w,set,us:u,th:h,a:x[1]==='2'?1:2});sc[set]=[u,h];nx()});
 m.rv=m.rv||{i:0,H:[]};m.rv.W=W;if(m.rv.H)m.rv.H=[];m.sc={...(m.sc||{}),...sc};save()}
// la revue échange par échange reprend la main : on retire le score rempli d'avance après cet échange
function wTrim(i){const m=M(),s=VS.segs[i],W=m.rv&&m.rv.W;if(!s||!W||!W.some(x=>x.a&&x.t>s.s))return;m.rv.W=W.filter(x=>!(x.a&&x.t>s.s));m.sc={};m.rv.W.slice().sort((a,b)=>a.t-b.t).forEach(x=>{m.sc[x.set]=[x.us,x.th];cs.set=x.set});if(!m.rv.W.length)cs.set=slot()||1;ldSc();save()}
function vaOpen(){if(!trOK()||!vid.getAttribute('src'))return;const Q=vaTodo();if(!Q.length)return;wAuto();const m=M();m.va=m.va||{D:[]};VS.on=false;vid.pause();vid.muted=false;
 RV={one:1,val:1,U:[],Q,q:0,n0:m.va.D.length,c0:{set:cs.set,line:cs.line},rate:1,st:'wait',v:rvPref(),cam:null,sz:0,ball:null};$('rv').classList.add('one','val');$('rv').classList.remove('hide');document.body.style.overflow='hidden';const me=RV;trGet('b:'+VK()).then(b=>{if(RV===me&&b){RV.ball=b;RV.bp=RV.s?rvBall(RV.s):null}}).catch(()=>{});vaGo(0);RV.raf=requestAnimationFrame(rvTick)}
async function vaGo(q){RV.q=q;$('rvR').scrollTop=$('rv').scrollTop=0;if(q>=RV.Q.length){vid.pause();Object.assign(RV,{s:null,r:null,props:[],cur:null,ed:null,st:'fin',v:'l',bp:null});cs.g=null;rvUi();whereSave();return}
 const p=RV.Q[q],i=VS.segs.findIndex(s=>p.t>s.s-1.2&&p.t<s.e+.6);if(i<0){vaGo(q+1);return}const s=VS.segs[i];Object.assign(RV,{i,s,r:rvRes(s),cur:{t:p.t,g:p.g,p:p.p,a:p.a},ed:null,props:[],st:'wait',sz:0,cam:null,v:rvPref(),bp:rvBall(s)});oneCtx(i);cs.g=p.g;rvUi();const tok=RV.tok=(RV.tok||0)+1;await seekVideo(p.a!=null?p.a:Math.max(0,p.t-1.4));if(!RV||RV.tok!==tok)return;RV.st='prop';rvPlay()}
function vaSay(r){const c=RV.cur,m=M();oneSnap();if(r){cs.t=Math.round(c.t*10)/10;const g=cs.g;commit(r);const a=m.actions[m.actions.length-1];if(a.playerId==null)a.playerId=m.player||null;m.va.D.push({t:c.t,p:c.g,g,r})}else m.va.D.push({t:c.t,p:c.g,g:null});save();vaGo(RV.q+1)}
function vaUi(){const f=RV.st==='fin',c=RV.cur,n=RV.Q.length;$('rvx').textContent='Fermer';$('rvnav').classList.add('hide');$('rvundo').disabled=!RV.U.length;$('rvt').textContent=f?'Validation terminée':`Action ${RV.q+1} sur ${n}`;
 if(f){const a=wInit().filter(x=>x.a===2).length+VS.segs.filter(s=>!wOf(s)).length;$('rvs').textContent='';$('rvq').textContent=a?`Tes actions sont validées. Score : ${a} point${a>1?'s':''} à vérifier.`:'Tes actions sont validées.';$('rvno').textContent='Vérifier le score';$('rvn2').classList.add('hide');return}
 $('rvs').textContent=`Set ${cs.set}, ${cs.us}–${cs.th}`;$('rvq').textContent=(c.p<.6?'Pas sûr que ce soit toi. ':'')+(cs.g||c.g)+' ? Touche le résultat.';$('rvno').textContent='Pas moi';$('rvno').classList.remove('hide');$('rvn2').classList.add('hide')}
