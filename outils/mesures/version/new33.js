// ===== v33 : revoir et corriger n'importe quel échange après la revue =====
const trOK=()=>!(TR.on||AN);
// qui a gagné chaque échange, avec le score après : [{t milieu, w us/th/x, set, us, th}]
function wInit(){const m=M();if(!m.rv)return[];if(m.rv.W)return m.rv.W;const H=m.rv.H||[],W=[];
 // revues d'avant la v33 : on le retrouve dans l'historique d'annulation
 H.forEach((h,k)=>{if(!h.w)return;const s=VS.segs.find(s=>h.t>s.s&&h.t<s.e+.6),z=((H[k+1]||m).sc||{})[h.set];if(!s||!z)return;const a=z[0]-h.us,b=z[1]-h.th,w=a===1&&!b?'us':b===1&&!a?'th':!a&&!b?'x':'';if(w)W.push({t:+((s.s+s.e)/2).toFixed(1),w,set:h.set,us:z[0],th:z[1]})});m.rv.W=W;return W}
const wOf=s=>(M().rv&&M().rv.W||[]).find(x=>x.t>s.s&&x.t<s.e);
function wPut(s,w){const L=wInit();const k=L.findIndex(x=>x.t>s.s&&x.t<s.e);if(k>=0)L.splice(k,1);L.push({t:+((s.s+s.e)/2).toFixed(1),w,set:cs.set,us:cs.us,th:cs.th})}
// change le score d'un set à partir d'un moment : total, actions et échanges qui suivent
function wAdj(set,t,a,b){const m=M(),z=m.sc&&m.sc[set],up=x=>{x.us=Math.max(0,x.us+a);x.th=Math.max(0,x.th+b)};if(z)m.sc[set]=[Math.max(0,z[0]+a),Math.max(0,z[1]+b)];AV().filter(x=>x.t!=null&&x.set===set&&x.t>t).forEach(up);(m.rv&&m.rv.W||[]).filter(x=>x.set===set&&x.t>t).forEach(up)}
const actsOf=s=>AV().filter(a=>a.t!=null&&a.t>=s.s&&a.t<=s.e).sort((a,b)=>a.t-b.t);
// ----- la liste -----
let XF='t';
function xlOpen(){if(!VS.segs.length)return;wInit();XF='t';xlDraw();$('xl').classList.remove('hide');$('xl').scrollTop=0;document.body.style.overflow='hidden'}
function xlClose(){$('xl').classList.add('hide');document.body.style.overflow='';vinfo();renderVideoSummary()}
function xlDraw(){const n=VS.segs.length,ri=M().rv?rvIdx():0,A=VS.segs.map(actsOf),c={t:n,a:A.filter(x=>x.length).length};c.s=n-c.a;$('xlt').textContent=`${n} échange${n>1?'s':''}`;
 $('xlf').innerHTML=[['t','Tous'],['a','Avec action'],['s','Sans action']].map(([k,t])=>`<button class="${XF===k?'on':''}" aria-pressed="${XF===k}" data-xf="${k}">${t} <span>${c[k]}</span></button>`).join('');
 $('xll').innerHTML=VS.segs.map((s,i)=>{const L=A[i],w=wOf(s);if(XF==='a'&&!L.length||XF==='s'&&L.length)return'';return`<li><button data-xi="${i}"><b>${i+1}</b><span class="xa">${L.length?L.map(a=>`<span><i class="c${cat(a)}"></i>${a.g} <em>${lab(a)}</em></span>`).join(''):`<em>${i>=ri&&!w?(s.review?'Douteux, pas encore revu':'Pas encore revu'):'Aucune action'}</em>`}</span><span class="xs">${w?`${w.us}–${w.th}`:''}<small>${fmt(s.s)}</small></span></button></li>`}).join('')||'<li class="note">Aucun échange ici.</li>';
 $('xlv').classList.toggle('hide',!!vid.getAttribute('src'));$('xlc').classList.toggle('hide',!(ri>0&&ri<n&&vid.getAttribute('src')));$('xlc').textContent=`Continuer la revue (échange ${Math.min(n,ri+1)})`}
$('xlf').onclick=e=>{const b=e.target.closest('[data-xf]');if(b){XF=b.dataset.xf;xlDraw()}};$('xlx').onclick=xlClose;$('xll').onclick=e=>{const b=e.target.closest('[data-xi]');if(b)rvOne(+b.dataset.xi)};
$('xlc').onclick=()=>{xlClose();rvOpen()};$('xlm').onclick=()=>{xlClose();opOpen('dze')};$('xlv').onclick=()=>{xlClose();$('vfile').click()};
function opOpen(id){if($('vmore').classList.contains('hide'))$('vplus').click();const d=$(id);d.open=true;setTimeout(()=>d.scrollIntoView({block:'start'}),50)}
// étapes du menu : chacune s'ouvre
$('steps').onclick=e=>{const b=e.target.closest('[data-st]');if(!b||!trOK())return;const k=+b.dataset.st,n=VS.segs.length;if(k===0)opOpen('dzv');else if(k===1)xlOpen();else if(k===2)opOpen('dzt');else if(M().rv&&rvIdx()>=n||!vid.getAttribute('src'))xlOpen();else rvOpen()};
// ----- un seul échange, sans toucher à l'avancement de la revue -----
function oneCtx(i){const s=VS.segs[i],w=wOf(s),L=actsOf(s),p=(M().rv&&M().rv.W||[]).filter(x=>x.t<s.s).sort((a,b)=>b.t-a.t)[0];
 if(w){cs.set=w.set;cs.us=w.us-(w.w==='us'?1:0);cs.th=w.th-(w.w==='th'?1:0)}else if(L.length){cs.set=L[0].set;cs.us=L[0].us;cs.th=L[0].th}else if(p){cs.set=p.set;cs.us=p.us;cs.th=p.th}else{cs.set=slot()||RV.c0.set;ldSc()}
 cs.line=L.length?L[0].line:cs.line}
function rvOne(i){if(!trOK()){toast('Attends la fin de l’analyse');return}if(!vid.getAttribute('src')){toast('Rechoisis la vidéo pour revoir un échange');return}
 VS.on=false;vid.pause();vid.muted=false;RV={one:1,U:[],c0:{set:cs.set,line:cs.line},i,rate:1,st:'play',v:rvPref(),cam:null,sz:0,ball:null};$('rv').classList.add('one');$('rv').classList.remove('hide');document.body.style.overflow='hidden';
 const me=RV;trGet('b:'+VK()).then(b=>{if(RV===me&&b){RV.ball=b;RV.bp=RV.s?rvBall(RV.s):null}}).catch(()=>{});rvGo(i);RV.raf=requestAnimationFrame(rvTick)}
function oneSnap(){const m=M();RV.U.push(JSON.stringify({i:RV.i,t:vid.currentTime,st:RV.st==='end'?'end':'play',a:m.actions,sc:m.sc||{},W:m.rv&&m.rv.W||null,x:VS.segs}));if(RV.U.length>30)RV.U.shift()}
async function oneUndo(){const u=RV.U.pop();if(!u)return;const o=JSON.parse(u),m=M(),ch=VS.segs.length!==o.x.length;m.actions=o.a;m.sc=o.sc;if(m.rv&&o.W)m.rv.W=o.W;if(ch){VS.segs.splice(0,VS.segs.length,...o.x);syncCuts()}save();toast(ch?'Échange remis':'Annulé');await rvGo(o.i,{t:o.t,st:o.st})}
function oneWin(w){const s=RV.s,x=wOf(s);if(!x||x.w===w||x.w==='x'&&!w)return;oneSnap();const d=k=>(w===k?1:0)-(x.w===k?1:0),a=d('us'),b=d('th');wAdj(x.set,s.e,a,b);x.us+=a;x.th+=b;x.w=w;save();toast(`Score corrigé : ${x.us}–${x.th}`);rvUi()}
function oneDrop(){const s=RV.s,x=wOf(s),L=actsOf(s),m=M();oneSnap();if(L.length&&confirm(`Cet extrait a ${L.length} action${L.length>1?'s':''} notée${L.length>1?'s':''}. ${L.length>1?'Les':'La'} supprimer aussi ?`))m.actions=m.actions.filter(a=>!L.includes(a));
 if(x){if(x.w!=='x')wAdj(x.set,s.e,x.w==='us'?-1:0,x.w==='th'?-1:0);m.rv.W=m.rv.W.filter(y=>y!==x)}VS.segs.splice(RV.i,1);syncCuts();toast(x&&x.w!=='x'?'Retiré, score corrigé':'Retiré de la liste');if(!VS.segs.length){rvClose();return}rvGo(Math.min(RV.i,VS.segs.length-1))}
function oneUi(){const one=!!(RV&&RV.one);$('rvnav').classList.toggle('hide',!one||RV.st==='res'||RV.st==='edit');$('rvx').textContent=one?'Retour':'Fermer';if(!one)return;const s=RV.st,x=RV.s&&wOf(RV.s),end=s==='end';
 $('rvs').textContent=x?`Set ${x.set}, ${x.us}–${x.th}`:'';$('rvprev').disabled=RV.i<1;$('rvnext').disabled=RV.i>=VS.segs.length-1;$('rvundo').disabled=!RV.U.length||s==='edit';
 if(s==='play'||s==='wait')$('rvq').textContent='Oublié une action ? Touche le geste.';
 if(end){$('rvq').textContent=x?'Point gagné par':'Le gagnant de ce point n’a pas été noté.';$('rvr').innerHTML=x?['us','th'].map(k=>`<button class="big2${x.w===k?'':' off'}" aria-pressed="${x.w===k}" data-rw="${k}">${k==='us'?'Nous':'Eux'}</button>`).join(''):'';$('rvno').textContent='Revoir l’échange'}}
$('rvprev').onclick=()=>{if(RV&&RV.i>0)rvGo(RV.i-1)};$('rvnext').onclick=()=>{if(RV&&RV.i<VS.segs.length-1)rvGo(RV.i+1)};
