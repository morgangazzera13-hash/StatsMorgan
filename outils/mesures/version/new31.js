// ===== v31 : reprendre là où on était, même si l'iPhone a fermé l'app =====
const lsG=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}},lsS=(k,v)=>{try{v==null?localStorage.removeItem(k):localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
// ----- copie temporaire de la vidéo : le temps du suivi et de la revue, un seul match à la fois -----
const tmpG=()=>lsG('vb10-tmp',{}),isTmp=k=>!!tmpG()[k];let CPY=null;
const tmpSet=(k,v)=>{const T=tmpG();if(v)T[k]=v;else delete T[k];lsS('vb10-tmp',T)};
async function tmpClean(all){const T=tmpG(),now=Date.now(),me=String(S.cur);for(const k in T){const id=k.split('-s')[0],x=T[k],live=S.matches.some(m=>String(m.id)===id);if(!live||(all?id!==me:x.done||now-x.t>12096e5)){try{await removeVideo(k)}catch(e){continue}tmpSet(k)}}}
async function keepTmp(k,f){const bad=lsG('vb10-cpko',null);if(f.size>4e9||bad&&bad.n>=2&&f.size>=bad.s)return false;
 try{await tmpClean(true);const e=navigator.storage&&navigator.storage.estimate?await navigator.storage.estimate():null;if(e&&e.quota&&e.quota-e.usage<f.size*1.2+3e8)return false}catch(e){}
 // si l'app meurt pendant la copie, on le saura à la réouverture
 lsS('vb10-cp',{k,s:f.size});CPY=k;slotUi();let ok=false;try{await putVideo(k,f);tmpSet(k,{s:f.size,t:Date.now()});ok=true;lsS('vb10-cpko',null)}catch(e){try{await removeVideo(k)}catch(x){}}lsS('vb10-cp',null);if(CPY===k)CPY=null;slotUi();return ok}
async function autoCopy(k,f){if(f.size<=BIG){tmpSet(k);if(k===VK())await keepCopy(f);else try{await putVideo(k,f)}catch(e){}return}
 try{await removeVideo(k)}catch(e){}tmpSet(k);if(k===VK())copyUi('non',f);const ok=await keepTmp(k,f);if(k===VK()&&vblob===f)copyUi(ok?'tmp':'non',f)}
function tmpStart(){const c=lsG('vb10-cp',null);if(c){if(!c.h){const b=lsG('vb10-cpko',{n:0,s:c.s});lsS('vb10-cpko',{n:b.n+1,s:Math.min(b.s,c.s)})}lsS('vb10-cp',null);removeVideo(c.k).catch(()=>{})}return tmpClean(false)}
// ----- où on en était -----
let BACK=null;
function whereSave(){const n=[0,1,2,3,4].find(i=>!$('p'+i).classList.contains('hide')),o={t:Date.now(),id:S.cur,tab:n,set:n===4&&slot()&&keepSet?keepSet.set:cs.set,line:cs.line};
 if(RV&&RV.st!=='fin'&&RV.s){const t=vid.currentTime,p=RV.st==='prop'&&RV.cur?RV.cur.t-1.4:t;o.rv={k:VK(),i:RV.i,st:RV.st==='end'?'end':'play',vt:+Math.max(RV.s.s,RV.st==='end'?t:p-2).toFixed(1)}}else if(BACK)o.rv=BACK;lsS('vb10-ou',o)}
document.addEventListener('visibilitychange',()=>{if(document.hidden)whereSave();const c=lsG('vb10-cp',null);if(c&&CPY)lsS('vb10-cp',{...c,h:document.hidden?1:0})});addEventListener('pagehide',whereSave);
function whereBack(){const o=lsG('vb10-ou',null);if(!o||location.hash.length>2||Date.now()-o.t>864e5||o.id!==S.cur||!(o.tab>0&&o.tab<5)){tab(0);return}
 if(o.set>=1&&o.set<=5){cs.set=o.set;ldSc()}if(o.line==='Arrière'||o.line==='Avant')cs.line=o.line;ui();tab(o.tab);if(o.tab===4&&o.rv&&o.rv.k===VK()){BACK=o.rv;slotUi()}}
// la vidéo est là : la revue se rouvre toute seule au même endroit
async function rvResume(){const b=BACK;if(!b||RV||b.k!==VK()||$('p4').classList.contains('hide'))return;await TRP;if(!await vReady()||BACK!==b||RV||b.k!==VK()||AN||TR.on)return;BACK=null;rvOpen(b)}
$('rvbox').onclick=()=>{if(!RV||(RV.st!=='play'&&RV.st!=='prop'))return;if(vid.paused)rvPlay();else{vid.pause();RV.pz=1;setTimeout(rvUi,60)}};
