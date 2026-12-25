// ===== v32 : une recherche ne continue plus sans les images, et on peut compléter ce qui manque =====
// lecture image par image : toujours réarmée avant le calcul, une erreur sur une image n'arrête plus les suivantes
function anLoop(f){const me=AN;let n=0;me.arm=()=>{const my=++n,g=(_,md)=>{if(AN!==me||my!==n)return;me.arm();me.lt=performance.now();try{f(_,md)}catch(e){}};if(vid.requestVideoFrameCallback)vid.requestVideoFrameCallback(g);else setTimeout(g,60)};me.lt=performance.now();me.t0=vid.currentTime;me.arm()}
// surveillance, une fois par seconde. true : on attend
function anWatch(){const a=AN;if(document.hidden){if(!vid.paused)vid.pause();return true}
 if(vid.paused){if(AX&&AX.ac.state!=='running')AX.ac.resume().catch(()=>{});return false}if(vid.seeking||!a.arm)return false;
 if(performance.now()-a.lt>1600)a.arm();
 const t=vid.currentTime,r=vid.playbackRate,b=Math.max(a.bt,a.t0);
 // le son avance mais plus les images : on revient à la dernière image vue
 if(t-b>Math.max(3,2.5*r)){if(!(b<(a.bk||-9)+5))a.nb=0;a.bk=b;if((a.nb=(a.nb||0)+1)>4){anStop('Le téléphone ne donne plus les images. Ferme les autres apps, puis touche Reprendre.');return true}a.from=Math.max(a.from||0,t);vid.currentTime=Math.max(0,b-1.5);a.lt=performance.now();a.arm();return true}
 // trop peu d'images pour voir le ballon : on repasse en 1×, sans perdre ce qui est fait
 if(a.fr&&r>1&&!a.ref&&t>a.t0+(a.fill?25:150)){let s=0;const e=Math.floor(b);for(let i=e-15;i<e;i++)s+=a.fr[i]||0;if(s/15<8){
  // un arbitre siffle : le son suffit, on garde la vitesse
  if(a.wh&&a.wh.done().filter(w=>w[1]>=.3).length/(t/60)>=1){a.ref=1;return false}anSlow();return true}}
 return false}
function anStop(x){AQ=[];const s=anSave();stopAn();s.then(()=>{if(!AN){vinfo();$('pinfo').textContent=x}})}
async function anSlow(){const Q=AQ,a=AN,k=a.key;if(a.fill){vid.playbackRate=1;return}const s=anSave();$('prate').value='1';stopAn();await s;if(AN||VK()!==k||!vid.getAttribute('src'))return;toast('Le téléphone ralentit : recherche en 1×');AQ=Q;startAn()}
document.addEventListener('visibilitychange',()=>{if(!AN)return;if(document.hidden)vid.pause();else{if(AX)AX.ac.resume().catch(()=>{});vid.play().catch(()=>{})}});
// passages où l'app n'a pas eu les images : [début, fin]
// ce qui a servi à trouver les échanges : sifflet (w), ballon (b) ou frappes (h)
const HOW=new WeakMap();function howOf(raw){const md=$('pmode').value;if(md!=='auto')return md;let h=HOW.get(raw);if(h)return h;const few=x=>x.length<Math.max(2,raw.d/120),f=raw.w?decodeWh(raw.w,raw.m,raw.d):[],q=ballSeq(raw.b||[],raw.d),no=few(f);h=!few(q)&&(no||f.length<q.length/2/gapC(raw))?'b':no?'h':'w';HOW.set(raw,h);return h}
const gapC=raw=>Math.max(.2,1-gapL(raw,1).reduce((s,g)=>s+g[1]-g[0],0)/raw.d);
function gapL(raw,all){if(!raw||!raw.d||!raw.b||!all&&!VS.segs.length)return[];const D=raw.d,n=Math.floor(D),bad=new Uint8Array(n),fr=raw.fr;
 if(fr)for(let i=0;i<n;i++){let s=0,c=0;for(let j=Math.max(0,i-2);j<=Math.min(n-1,i+2);j++){s+=fr[j]||0;c++}bad[i]=s/c<6.5?1:0}
 else{// analyses d'avant la v32 : plus d'une minute sans un seul ballon en l'air
  const A=[];for(let i=0;i<raw.b.length;i+=3)A.push([raw.b[i]/100,raw.b[i+1]/100]);A.sort((x,y)=>x[0]-y[0]);let e=0;for(const[s,f]of[...A,[D,D]]){if(s-e>75)for(let i=Math.ceil(e);i<Math.min(n,s);i++)bad[i]=1;e=Math.max(e,f)}}
 for(const[s,e]of raw.ok||[])for(let i=Math.max(0,Math.floor(s));i<Math.min(n,e);i++)bad[i]=0;
 const o=[];for(let i=0;i<n;i++)if(bad[i]){let j=i;while(j<n&&bad[j])j++;const e=j>=n?D:j;if(all){if(e-i>=12)o.push([i,e])}else if(e-i>=12&&!VS.segs.some(x=>(x.s+x.e)/2>i&&(x.s+x.e)/2<e))o.push([Math.max(i,...VS.segs.filter(x=>x.s<i&&x.e>i&&x.e<e).map(x=>Math.ceil(x.e))),e]);i=j}return all||!o.length||howOf(raw)!=='w'?o:[]}
const gapNow=()=>AN||!vid.getAttribute('src')||!RAW||RAW.k!==VK()?[]:gapL(RAW.v);
const gapTxt=L=>L.length===1&&L[0][1]>=RAW.v.d-3?`Rien n’a été cherché après ${fmt(L[0][0])} : l’app n’a pas reçu les images.`:'Rien n’a été cherché '+L.map(g=>`de ${fmt(g[0])} à ${fmt(g[1])}`).join(', ')+' : l’app n’a pas reçu les images.';
async function gapSkip(){const L=gapNow(),r=RAW.v;if(!L.length)return;r.ok=(r.ok||[]).concat(L);await rawSet(VK(),r).catch(()=>{});vinfo();renderVideoSummary()}
// ne cherche que les passages manquants ; ta liste, ton suivi et ta revue restent
async function fillGo(auto){if(TR.on||AN)return;const raw=RAW&&RAW.v,k=VK(),L=auto===1?gapL(raw,1):gapNow();if(!L.length)return;const d=raw.d,tot=L.reduce((s,g)=>s+g[1]-g[0],0);VS.on=false;
 AN={fill:1,key:k,bt:-9,bl:null,fr:new Array(Math.ceil(d)+2).fill(0),t0:0};const me=AN;vid.pause();vid.muted=true;vinfo();
 const bc=document.createElement('canvas'),bh=Math.max(90,Math.min(1200,Math.round(BW*vid.videoHeight/vid.videoWidth)||360));bc.width=BW;bc.height=bh;const bx=bc.getContext('2d',{willReadFrequently:true}),N=[],P=[];let done=0,rate=Math.min(2,+$('prate').value||2);
 const off=()=>{vid.muted=false};
 for(const[a,b]of L){me.bl=mkBall(bh);me.bt=-9;me.nb=0;await seekVideo(Math.max(0,a-10));if(AN!==me){off();return}vid.playbackRate=rate;
  await new Promise(ok=>{const fin=()=>{clearInterval(me.iv);ok()};
   anLoop((_,md)=>{const t=md&&md.mediaTime!=null?md.mediaTime:vid.currentTime;if(!(t-me.bt>=.058||t<me.bt))return;me.bt=t;bx.drawImage(vid,0,0,BW,bh);const q=bx.getImageData(0,0,BW,bh).data,g=new Uint8Array(BW*bh);for(let i=0,j=0;i<g.length;i++,j+=4)g[i]=q[j]*77+q[j+1]*150+q[j+2]*29>>8;me.bl.feed(t,g);me.fr[t|0]++});
   vid.play().catch(()=>{});me.end=fin;
   me.iv=setInterval(()=>{if(AN!==me){fin();return}const t=vid.currentTime;if(vid.ended||t>=Math.min(b+1.5,d-.4)){fin();return}if(anWatch())return;if(vid.paused){$('pinfo').textContent='Lecture interrompue : garde l’app ouverte.';vid.play().catch(()=>{});return}rate=vid.playbackRate;const x=done+Math.max(0,t-a);setProg(x/tot);$('pinfo').textContent='Encore '+fmt((tot-x)/rate)+' environ. Garde l’écran allumé.'},500)});
  if(AN!==me){off();return}
  // même ligne des têtes que le reste du match quand elle est connue
  const o=me.bl.done(),l=raw.l||ballLine(o);for(const c of ballArcs(o,l)){const z=ballKind(c,l);if(z&&c.s>=a-.5&&c.s<b){N.push([Math.round(c.s*100),Math.round(c.e*100),z]);P.push([c.s,c.e,c.x,c.vx,c.y,c.vy,c.g,c.n].map(v=>+v.toFixed(2)))}}done+=b-a}
 stopAn();off();if(VK()!==k)return;
 const T=[];for(let i=0;i<raw.b.length;i+=3)if(!L.some(g=>raw.b[i]>=g[0]*100-50&&raw.b[i]<g[1]*100))T.push(raw.b.slice(i,i+3));raw.b=T.concat(N).sort((x,y)=>x[0]-y[0]).flat();raw.ok=(raw.ok||[]).concat(L);if(raw.fr)me.fr.forEach((v,i)=>{if(v>(raw.fr[i]||0))raw.fr[i]=v});HOW.delete(raw);await rawSet(k,raw).catch(()=>{});
 try{const B=await trGet('b:'+k);if(B&&B.a){B.a=B.a.filter(a=>!L.some(g=>a[0]>=g[0]-.5&&a[0]<g[1])).concat(P).sort((x,y)=>x[0]-y[0]);await trPut('b:'+k,B)}}catch(e){}if(VK()!==k)return;if(auto===1){regroup();vinfo();return}
 const m=M(),n0=VS.segs.length,i0=rvIdx(),lastE=n0?VS.segs[n0-1].s:0,same=m.rv&&m.rv.q===rvSig(),nw=ballSeq(raw.b,d).filter(x=>L.some(g=>(x.s+x.e)/2>g[0]&&(x.s+x.e)/2<g[1])&&!VS.segs.some(s=>Math.min(s.e,x.e)-Math.max(s.s,x.s)>.5));
 if(nw.length){for(const x of nw)VS.segs.push({s:+x.s.toFixed(1),e:+x.e.toFixed(1),hits:x.k,confidence:Math.min(95,40+15*x.k),review:x.k<2});VS.segs.sort((x,y)=>x.s-y.s);syncCuts();
  if(m.rv&&m.rv.i){const end=nw[0].s>lastE;if(end&&i0>=n0){m.rv.i=n0;m.rv.at=+nw[0].s.toFixed(1)}if(end&&same)m.rv.q=rvSig();save()}}
 vinfo();renderVideoSummary();$('pinfo').textContent=nw.length?`${nw.length} échange${nw.length>1?'s':''} ajouté${nw.length>1?'s':''}. Le reste n’a pas changé.`:'Aucun échange trouvé dans ce passage.';toast(nw.length?`${nw.length} échange${nw.length>1?'s':''} ajouté${nw.length>1?'s':''}`:'Aucun échange dans ce passage')}
