
src=open('/home/claude/patch36.py').read()
for a,b in (("'/home/claude/v36/","'/home/claude/v37/"),('"/home/claude/v36/"','"/home/claude/v37/"'),("stats-morgan-v36","stats-morgan-v37"),("app36.js","app37.js"),("new36.js","new37.js"),("scan36.js","scan37.js")):src=src.replace(a,b)
assert 'v36' not in src
exec(src)
h=open(p,encoding='utf-8').read()
rep('Version 36','Version 37')
# --- image exacte ---
a="const trPaint=()=>new Promise(";assert h.count(a)==1
h=h.replace(a,"""// affiche vraiment l'image de l'instant t. Après la fin de la vidéo, l'iPhone garde l'ancienne image tant qu'on ne relance pas la lecture : on lit un court instant puis on revient
let trM=null;const sgCv=document.createElement('canvas');sgCv.width=64;sgCv.height=36;
// empreinte de l'image affichée : deux images différentes n'ont jamais exactement la même
function trSig(){const g=sgCv.getContext('2d',{willReadFrequently:true});g.drawImage(vid,0,0,64,36);const p=g.getImageData(0,0,64,36).data;let h=7;for(let i=0;i<p.length;i+=4)h=(h*31+p[i]*65536+p[i+1]*256+p[i+2])|0;return h}
async function trAt(t){t=Math.max(0,Math.min(t,(vid.duration||1e9)-.06));vid.pause();
 let got=null,on=true,wake=null;const near=()=>got!=null&&Math.abs(got-t)<.12,arm=()=>{if(vid.requestVideoFrameCallback)vid.requestVideoFrameCallback((n,m)=>{if(!on)return;got=trM=m.mediaTime;if(wake)wake();arm()})},until=(f,ms)=>new Promise(ok=>{const z=setTimeout(()=>{wake=null;ok(f())},ms);wake=()=>{if(f()){clearTimeout(z);wake=null;ok(true)}};wake()}),
 go=()=>new Promise(ok=>{prog=true;const e=()=>{clearTimeout(z);vid.removeEventListener('seeked',e);setTimeout(()=>{prog=false},0);ok()},z=setTimeout(e,2500);vid.addEventListener('seeked',e);try{vid.currentTime=t}catch(x){e()}});
 try{if(trM!=null&&Math.abs(trM-t)<.02&&Math.abs(vid.currentTime-t)<.02&&!vid.seeking&&!vid.ended)return true;const far=Math.abs(vid.currentTime-t)>.03,a=trSig();arm();await go();
  if(await until(near,350)||far&&trSig()!==a||!far&&!vid.ended)return true;
  const mu=vid.muted,ra=vid.playbackRate;vid.muted=true;vid.playbackRate=1;try{for(let i=0;i<2;i++){got=null;try{await vid.play()}catch(x){}await until(()=>got!=null&&Math.abs(got-t)<.8,1000);await new Promise(r=>setTimeout(r,120));vid.pause();const b=trSig(),q=got;if(b===a)continue;got=null;await go();if(await until(near,350)||trSig()!==b||q!=null&&Math.abs(q-t)<.4)return true}}finally{vid.muted=mu;vid.playbackRate=ra}return false}finally{on=false}}
"""+a)
# --- photos à toucher ---
rep("let f;\n try{await seekVideo(t);await trPaint();f=await trGrab(0)}catch(e){","let f;\n try{if(!await trAt(t))throw new Error('L’image ne change pas. Ferme et rouvre l’app, puis rechoisis la vidéo.');f=await trGrab(0);if(trAll().some(p=>Math.abs(p.t-t)>1&&trSame(p,f)))throw new Error('L’image ne change pas. Ferme et rouvre l’app, puis rechoisis la vidéo.')}catch(e){")
a="async function trAsk(t,o){";assert h.count(a)==1
h=h.replace(a,"""// deux photos prises à des moments différents ne peuvent pas avoir exactement les mêmes joueurs aux mêmes endroits
const trSame=(a,b)=>a.b.length>0&&a.b.length===b.b.length&&JSON.stringify(a.b)===JSON.stringify(b.b);
const trBad=T=>T.filter(a=>T.some(b=>a!==b&&Math.abs(a.t-b.t)>1&&trSame(a,b)));
"""+a)
# un suivi appris sur une image figée est à refaire ; les joueurs déjà trouvés dans chaque échange restent
rep("TR.taps=t||[];TR.res=p||null;TR.ext=x;","TR.taps=t||[];TR.res=p||null;TR.ext=x;{const B=trBad(TR.taps);if(B.length){TR.taps=TR.taps.filter(a=>!B.includes(a));TR.res=null;TC=null;M().tb=1;save();trPut(id+'/t',TR.taps).catch(()=>{});trTx('readwrite',s=>s.delete(id+'/p')).catch(()=>{});tcOff(id)}}")
rep("(p.t-t)>1&&trSame","(p.t-t)>1&&trSame",1)
rep("\n await trScan(id)}","\n if(M().tb){delete M().tb;save()}await trScan(id)}")
# --- suivi trop faible : on le dit, on ne cherche pas d'actions dans le vide ---
rep("else await tcScan()}\nfunction trRally","else if(trWeak())trMsg(trWeak());else await tcScan()}\nfunction trRally")
a="// ----- analyse échange par échange ; chaque échange terminé";assert h.count(a)==1
h=h.replace(a,"""const trCnt=()=>TR.res?VS.segs.filter(s=>TR.res.r.some(q=>q.st&&trKey(q)===trKey(s))).length:0;
const trWeak=()=>{const n=trCnt(),N=VS.segs.length;return TR.res&&!TR.res.lite&&N>3&&n<N*.3?`Je ne te reconnais que dans ${n} échange${n>1?'s':''} sur ${N}. Refais tes photos en choisissant des images où tu es grand et bien visible.`:''};
// refaire seulement les photos : les joueurs déjà trouvés dans chaque échange sont gardés, le reste va vite
async function trRedo(){if(TR.on)return;if(!TR.res||TR.res.lite){trStart();return}const id=VK(),old=TR.taps;TR.taps=[];await trTx('readwrite',s=>{s.delete(id+'/t');s.delete(id+'/p')}).catch(()=>{});await tcOff(id);TR.res=null;TR.redo=(TR.redo||0)+1;trUi();await trStart();if(!TR.taps.length&&VK()===id&&!TR.res)trMsg('Touche-toi sur 4 photos pour relancer le suivi.')}
"""+a)
rep(" if(can&&!tcOn()&&!rd)return go('Trouver mes actions'"," if(r&&!i&&!rd&&!dn&&trWeak())return go('Refaire mes photos',()=>trRedo(),can?'Chercher quand même':'Revoir sans suivi',()=>can?tcScan():rvOpen());\n if(can&&!tcOn()&&!rd)return go('Trouver mes actions'")
rep("trMsg(r?(r.lite?'Suivi venu","trMsg(M().tb&&!r&&!n?'Tes photos montraient toutes la même image : c’était un défaut de l’app. Touche-toi de nouveau sur 4 photos, le reste est gardé.':r?(trWeak()||(r.lite)?trWeak()||'Suivi venu") if False else None
i=h.index("trMsg(r?(r.lite?'Suivi venu d’un autre appareil.")
h=h[:i]+"trMsg(M().tb&&!r&&!n?'Tes photos montraient toutes la même image, c’était un défaut de l’app. Touche-toi de nouveau sur 4 photos : la recherche des joueurs est gardée.':trWeak()?trWeak():"+h[i+len("trMsg("):]
# --- score rempli par l'app : suit aussi un gagnant corrigé à la main (fin de set comprise) ---
i=h.index("function wRedo(){");j=h.index("// résultats de la v35",i)
h=h[:i]+"""function wRedo(){const m=M(),v=tcOn(),W=m.rv&&m.rv.W;if(!v||!W||!W.some(x=>x.a))return false;const T=W.slice().sort((a,b)=>a.t-b.t),z=T[T.length-1],sc={...(m.sc||{})};
 // score retouché à la main depuis : on n'y touche plus
 if(!sc[z.set]||sc[z.set][0]!==z.us||sc[z.set][1]!==z.th)return false;const i0=VS.segs.findIndex(s=>{const w=wOf(s);return w&&w.a});if(i0<0)return false;
 const b=T.filter(x=>x.t<VS.segs[i0].s).pop();let set=b?b.set:slot()||1,u=b?b.us:0,h=b?b.th:0;const nx=()=>{if(!slot()&&set<5&&Math.max(u,h)>=25&&Math.abs(u-h)>1){set++;u=h=0}},N=T.filter(x=>x.t<VS.segs[i0].s),A=[];for(const k in sc)if(+k>=set)delete sc[k];if(b)sc[b.set]=[b.us,b.th];nx();
 VS.segs.forEach((s,i)=>{if(i<i0)return;const o=wOf(s),n=VS.segs[i+1],x=n?v.V[trKey(n)]||'':'',c=[set,u,h];AV().forEach(a=>{if(a.t!=null&&a.t>s.s-1.2&&a.t<s.e+.6)A.push([a,c])});const w=o&&!o.a?o.w:x?x[0]==='N'?'us':'th':o?o.w:'';if(!w)return;if(w==='us')u++;else if(w==='th')h++;const e={t:+((s.s+s.e)/2).toFixed(1),w,set,us:u,th:h};if(!(o&&!o.a))e.a=x[1]==='2'?1:2;N.push(e);sc[set]=[u,h];nx()});
 const f=L=>JSON.stringify(L.map(x=>[x.t,x.w,x.set,x.us,x.th,x.a||0]));if(f(N)===f(T))return false;
 A.forEach(([a,c])=>{[a.set,a.us,a.th]=c});m.sc=sc;m.rv.W=N;if(m.rv.H)m.rv.H=[];if(m.rv.q)m.rv.q=rvSig();ldSc();save();return true}
"""+h[j:]
rep("x.us+=a;x.th+=b;x.w=w;save();toast(`Score corrigé : ${x.us}–${x.th}`);","x.us+=a;x.th+=b;x.w=w;save();wRedo();{const y=wOf(s)||x;toast(`Score corrigé : ${y.us}–${y.th}`)}")
rep("if(TC&&TC.v.v===2)setTimeout(()=>{if(VK()===id)wSrv(id).catch(()=>{})},400)","if(TC&&TC.v.v===2)setTimeout(()=>{if(VK()===id)wSrv(id).catch(()=>{})},400);else if(TC)setTimeout(()=>{if(VK()===id&&trOK()&&!RV&&wRedo()){vinfo();renderVideoSummary();ui();toast('Score recalculé')}},400)")
# --- rotations ---
a="// ----- apprentissage, trajectoires et passages à vérifier -----";assert h.count(a)==1
h=h.replace(a,open('/home/claude/rot37.js').read()+a)
rep(" const{R,S,C}=await trSolve(ra,trAll(),"," let{R,S,C}=await trSolve(ra,trAll(),")
rep(" const out=ra.map((r,i)=>{const v=trReview(r,R[i],S[i]),st=v.cov<.5||C[i]<-.5&&!r.F.some(f=>f.tap>=0)?0:1;return{",""" const YY=Math.max(0,Math.round(TW*vid.videoHeight/vid.videoWidth)-TB),me=M().players.find(p=>p.id===M().player);let rt=null;
 // reconnu sans hésiter grâce à sa tenue : pas besoin des rotations
 if(me&&ROT[me.position]&&rotMed(ra.map((r,i)=>trReview(r,R[i],S[i]).mar))<3.3){trMsg('Je replace les rotations…');await new Promise(r=>setTimeout(r,30));rt=await trRot(ra,trAll(),me.position,S,C,YY,()=>new Promise(r=>setTimeout(r,0)));if(VK()!==id)return;if(rt){R=rt.R;S=rt.S}}
 const out=ra.map((r,i)=>{const v=trReview(r,R[i],S[i]),st=rt&&!rt.far[i]?v.cov<.35?0:1:v.cov<.5||C[i]<-.5&&!r.F.some(f=>f.tap>=0)?0:1;return{...(rt&&!rt.far[i]?{...(me.position==='Libero'?{}:{k:rt.K[i]}),us:rt.us[i]?1:0}:{}),""")
# la recherche d'actions s'en sert
rep("me=l<h.length-1&&h[l+1]/h[l]<.7?.45:.95;sv='N2'}}V[key]=sv;if(!r)continue;","me=l<h.length-1&&h[l+1]/h[l]<.7?.45:.95;sv='N2'}}const o=R.r.find(q=>trKey(q)===key);let ts=0;if(o&&o.us!=null){sv=o.us?'N2':sv==='N2'?'E1':'E2';if(o.k!=null){me=o.k===0&&o.us?.9:0;if(me&&r){const L=r.P.filter(p=>p[0]<s.s+12&&p[4]-p[2]>1.5*med);ts=L.length?L[L.length-1][0]:0}}}else if(!r)sv=bfSrv(sv,await bfStart(k,s,null),med);V[key]=sv;if(!r)continue;")
rep("Q.push({s,r,key,sv,me,f,","Q.push({s,r,key,sv,me,ts,f,")
rep("if(!q.me)q.sv=V[q.key]=bfSrv(","if(!q.me&&q.r.us==null)q.sv=V[q.key]=bfSrv(")
rep("const st=q.me?q.f?Math.max(q.s.s-.5,q.f[0]-.2):q.s.s+1:-9,","const st=q.me?q.ts?q.ts:q.f?Math.max(q.s.s-.5,q.f[0]-.2):q.s.s+1:-9,rg=(g,f)=>q.r.k!=null&&q.r.k<3&&g==='Attaque'?f.top>=.05?'Relais':'Défense':g,")
rep("q.C.some(c=>c.t<q.s.s+4)?q.me:Math.min(.55,q.me),a:q.s.s-.8}","q.ts||q.C.some(c=>c.t<q.s.s+4)?q.me:Math.min(.55,q.me),a:q.ts?Math.max(q.s.s-.8,q.ts-2):q.s.s-.8}")
rep("K.push({t:c.t,g:bfGeste(","K.push({t:c.t,g:rg(bfGeste(")
rep("*(c.t-(a.b[0]+a.b[1])/2))*2/h}),p:f.p})","*(c.t-(a.b[0]+a.b[1])/2))*2/h}),f),p:f.p})")
rep("if(vid.currentTime>=VS.segs[VS.i].e-.08)","if(vid.currentTime>=rvFin(VS.segs[VS.i])-.08)")
# --- extrait assez long pour voir la suite de l'action ---
a="// pour juger le point, on montre tout le terrain";assert h.count(a)==1
h=h.replace(a,"""// fin de lecture d'un échange : une seconde de marge, sans mordre sur le suivant
function rvFin(s){const n=VS.segs.find(x=>x.s>s.s+.1);return Math.min(s.e+1,n?Math.max(s.e,n.s-.3):1e9,(vid.duration||1e9)-.05)}
const rvFinP=()=>RV.val?Math.max(RV.cur.t+1.2,Math.min(RV.cur.t+3.5,rvFin(RV.s))):RV.cur.t+1;
const rvPoste=()=>RV&&RV.r&&RV.r.k!=null?', poste '+'165432'[RV.r.k]:'';
"""+a)
rep("else if(t>=RV.s.e-.2||vid.ended){vid.pause();rvEnd()}","else if(t>=rvFin(RV.s)-.2||vid.ended){vid.pause();rvEnd()}")
rep("else if(RV.st==='prop'&&(t>=RV.cur.t+1||vid.ended))","else if(RV.st==='prop'&&(t>=rvFinP()||vid.ended))")
rep("Object.assign(RV,{i,s,r:rvRes(s),cur:{t:p.t,g:p.g,p:p.p,a:p.a}","Object.assign(RV,{i,s,r:rvRes(s),cur:{t:p.t,g:p.g,p:p.p,a:p.a}")
rep("oneCtx(i);cs.g=p.g;rvUi();","oneCtx(i);cs.g=p.g;if(RV.r&&RV.r.k!=null)cs.line=RV.r.k>=3?'Avant':'Arrière';rvUi();")
rep(" $('rvs').textContent=`Set ${cs.set}, ${cs.us}–${cs.th}`;$('rvq').textContent=(c.p<.6"," $('rvs').textContent=`Set ${cs.set}, ${cs.us}–${cs.th}${rvPoste()}`;$('rvq').textContent=(c.p<.6")
rep("$('rvs').textContent=x?`Set ${x.set}, ${x.us}–${x.th}`:'';","$('rvs').textContent=x?`Set ${x.set}, ${x.us}–${x.th}${rvPoste()}`:rvPoste().slice(2).replace('p','P');")
# --- moteurs gardés d'avance : seulement ceux qui manquent ---
a="if(k.length>=5)return;for(const f of ['moteur.js','moteur-aide.js','moteur.wasm','joueurs.onnx','posture.onnx'])await";assert h.count(a)==1
h=h.replace(a,"const v=new Set(k.map(r=>r.url.split('/').pop()));for(const f of ['moteur.js','moteur-aide.js','moteur.wasm','joueurs.onnx','posture.onnx','ballon-2.js','ballon-2.onnx'])if(!v.has(f))await")
open(p,'w',encoding='utf-8').write(h)
s=re.search(r'<script>(.*)</script>',h,re.S).group(1);open('/home/claude/app37.js','w').write(s)
