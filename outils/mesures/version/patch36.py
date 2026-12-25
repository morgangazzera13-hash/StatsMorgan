
src=open('/home/claude/patch35.py').read()
for a,b in (("/home/claude/v35/","/home/claude/v36/"),('stats-morgan-v35"','stats-morgan-v36"'),("app35.js","app36.js"),("new35.js","new36.js"),("scan35.js","scan36.js"),("/home/claude/ballon.js","/home/claude/ballon36.js"),("/home/claude/ballon256.onnx","/home/claude/ballon_192x224.onnx"),('stats-morgan-moteur-1','stats-morgan-moteur-1')):src=src.replace(a,b)
exec(src)
h=open(p,encoding='utf-8').read()
rep('Version 35','Version 36')
# une action déjà notée va à la touche la plus proche, pas à la première trouvée
i=h.index("function vaTodo(){");j=h.index("const vaN=()=>",i)
h=h[:i]+"""function vaTodo(){const v=tcOn();if(!v)return[];const D=M().va&&M().va.D||[],A=AV().filter(a=>a.t!=null),O=[],C=[];
 for(const p of v.L){const s=VS.segs.find(s=>p.t>s.s-1.2&&p.t<s.e+.6);if(!s||D.some(d=>Math.abs(d.t-p.t)<.3))continue;O.push(p);
  // une action saisie à la main est notée un peu après la touche ; celles de la validation ont déjà leur décision
  A.forEach(a=>{const d=a.t-p.t;if(!D.some(x=>Math.abs(x.t-a.t)<.06&&x.g===a.g)&&(d>-1.2&&d<4.5||a.g===p.g&&a.t>=s.s-1&&a.t<=s.e+.5))C.push({a,p,k:Math.abs(d-1)+(a.g===p.g?0:2)})})}
 const U=new Set(),P=new Set();C.sort((x,y)=>x.k-y.k).forEach(c=>{if(!U.has(c.a)&&!P.has(c.p)){U.add(c.a);P.add(c.p)}});
 return O.filter(p=>!P.has(p)).sort((a,b)=>(a.p>=.6)-(b.p>=.6)||a.t-b.t)}
"""+h[j:]
# score rempli par l'app : recalculé quand on sait mieux qui sert ou quand un échange disparaît
a="// la revue échange par échange reprend la main";assert h.count(a)==1
h=h.replace(a,"""function wRedo(){const m=M(),v=tcOn(),W=m.rv&&m.rv.W;if(!v||!W||!W.some(x=>x.a))return false;const T=W.slice().sort((a,b)=>a.t-b.t),z=T[T.length-1],sc=m.sc||{};
 // score retouché à la main depuis : on n'y touche plus
 if(!sc[z.set]||sc[z.set][0]!==z.us||sc[z.set][1]!==z.th)return false;const i0=VS.segs.findIndex(s=>{const w=wOf(s);return w&&w.a});if(i0<0)return false;
 const b=T.filter(x=>x.t<VS.segs[i0].s).pop();let set=b?b.set:slot()||1,u=b?b.us:0,h=b?b.th:0;const nx=()=>{if(!slot()&&set<5&&Math.max(u,h)>=25&&Math.abs(u-h)>1){set++;u=h=0}},old=JSON.stringify(T),N=T.filter(x=>x.t<VS.segs[i0].s);nx();for(const k in sc)if(+k>=set)delete sc[k];if(b)sc[b.set]=[b.us,b.th];
 VS.segs.forEach((s,i)=>{if(i<i0)return;const o=wOf(s),n=VS.segs[i+1],x=n?v.V[trKey(n)]||'':'',c=[set,u,h];AV().forEach(a=>{if(a.t!=null&&a.t>s.s-1.2&&a.t<s.e+.6)[a.set,a.us,a.th]=c});const w=o&&!o.a?o.w:x?x[0]==='N'?'us':'th':o?o.w:'';if(!w)return;if(w==='us')u++;else if(w==='th')h++;const e={t:+((s.s+s.e)/2).toFixed(1),w,set,us:u,th:h};if(!(o&&!o.a))e.a=x[1]==='2'?1:2;N.push(e);sc[set]=[u,h];nx()});
 m.sc=sc;m.rv.W=N;if(m.rv.H)m.rv.H=[];if(m.rv.q)m.rv.q=rvSig();ldSc();save();return JSON.stringify(N)!==old}
// résultats de la v35 : on revoit seulement qui sert, avec les joueurs déjà trouvés (pas besoin de la vidéo)
async function wSrv(k){const v=tcOn(),R=TR.res;if(!v||v.v!==2||!R)return;const H=R.r.filter(r=>r.st).flatMap(r=>r.P.map(p=>p[4]-p[2])).sort((a,b)=>a-b),med=H[H.length>>1];if(!med)return;let n=0;for(const s of VS.segs){const key=trKey(s),sv=v.V[key];if(sv==null||v.L.some(p=>p.g==='Service'&&p.t>s.s-1.2&&p.t<s.s+4))continue;const L=await bfStart(k,s,null);if(VK()!==k||tcOn()!==v)return;if(L.length){v.V[key]=bfSrv(sv,L,med);n++}}
 v.v=3;await trPut('c:'+k,v).catch(()=>{});if(n&&wRedo()){vinfo();renderVideoSummary();ui();toast('Score recalculé')}}
"""+a)
rep("TR.taps=t||[];TR.res=p||null;TR.ext=x}","TR.taps=t||[];TR.res=p||null;TR.ext=x;if(TC&&TC.v.v===2)setTimeout(()=>{if(VK()===id)wSrv(id).catch(()=>{})},400)}")
rep("m.rv.W=m.rv.W.filter(y=>y!==x)}VS.segs.splice(RV.i,1);syncCuts();","m.rv.W=m.rv.W.filter(y=>y!==x)}VS.segs.splice(RV.i,1);syncCuts();wRedo();")
# après une nouvelle recherche aussi
rep("if(v){TC={k,v};await trPut('c:'+k,v).catch(()=>{})}","if(v){TC={k,v};await trPut('c:'+k,v).catch(()=>{});wRedo()}")
open(p,'w',encoding='utf-8').write(h)
s=re.search(r'<script>(.*)</script>',h,re.S).group(1);open('/home/claude/app36.js','w').write(s)

# nouveaux noms : l'app garde ses moteurs en mémoire, un fichier du même nom ne serait jamais remplacé
import os
os.replace('/home/claude/v36/ballon.onnx','/home/claude/v36/ballon-2.onnx');os.replace('/home/claude/v36/ballon.js','/home/claude/v36/ballon-2.js')
w=open('/home/claude/v36/sw.js').read();assert w.count('ballon\\.onnx|ballon\\.js')==1;open('/home/claude/v36/sw.js','w').write(w.replace('ballon\\.onnx|ballon\\.js','ballon(-\\d+)?\\.(onnx|js)'))
