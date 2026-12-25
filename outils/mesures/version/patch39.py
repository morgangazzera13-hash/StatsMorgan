# v39 : reconnaître le joueur à toute sa silhouette (identite.onnx)
src=open('/home/claude/patch38.py').read()
for a,b in (("\"'/home/claude/v38/\"","\"'/home/claude/v39/\""),("'\"/home/claude/v38/\"'","'\"/home/claude/v39/\"'"),("stats-morgan-v38","stats-morgan-v39"),("app38.js","app39.js"),("rot38.js","rot39.js"),("Version 38","Version 39")):
    assert a in src,a;src=src.replace(a,b)
exec(src)
p='/home/claude/v39/index.html';h=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
rep('Version 39','Version 39')
# --- empreinte : 128 nombres de couleur, 32 d'identité ---
rep("TX=[0,380,760],TD=128,TQ=24,TF=1168;","TX=[0,380,760],TC0=128,TI=32,TD=TC0+TI,TQ=24,TF=1168;")
rep("const o=new Int8Array(TF*TD);","const o=new Int8Array(TF*TC0);")
rep("const S=new Float32Array(TD);for(let i=0;i<TF;i++){const v=trF[i];if(v===0)continue;for(let d=0,m=i*TD;d<TD;d++)S[d]+=v*trMat[m+d]}","const S=new Float32Array(TC0);for(let i=0;i<TF;i++){const v=trF[i];if(v===0)continue;for(let d=0,m=i*TC0;d<TC0;d++)S[d]+=v*trMat[m+d]}")
rep("const z=TQ/Math.sqrt(TD);for(let d=0;d<TD;d++)out[at+d]=","const z=TQ/Math.sqrt(TC0);for(let d=0;d<TC0;d++)out[at+d]=")
rep("p.D.length===p.b.length*2*TD)","p.D.length===p.b.length*2*TC0&&(p.I==null||p.I instanceof Int8Array&&p.I.length===p.b.length*TI))")
# --- calcul ---
rep("const trTen=new Float32Array(3*TS*TS);",r"""const trTen=new Float32Array(3*TS*TS);
// identité : un petit réseau (OSNet x0.25, licence MIT) regarde toute la silhouette, puis 32 nombres choisis pour séparer deux coéquipiers
let idS=null;const idM=[.485,.456,.406],idD=[.229,.224,.225];
async function idEngine(){if(idS)return idS;const e=await trEngine();let b;try{const m=await fetch(new URL('identite.onnx',location.href).href);if(!m.ok)throw 0;b=new Uint8Array(await m.arrayBuffer())}catch(x){throw new Error('Il manque identite.onnx. Ajoute ce fichier sur GitHub, puis réessaie avec du réseau.')}
 const s=await e.ort.InferenceSession.create(b,{executionProviders:['wasm'],graphOptimizationLevel:'all'});return idS=async(d,n)=>{const o=await s.run({[s.inputNames[0]]:new e.ort.Tensor('float32',d,[n,3,256,128])});return o[s.outputNames[0]].data}}
// px : bande RGBA 1280 × h ; b : cadres des joueurs
async function trId(px,h,b){const O=new Int8Array(b.length*TI);if(!b.length)return O;const run=await idEngine(),A=32768;for(let s=0;s<b.length;s+=8){const n=Math.min(8,b.length-s),T=new Float32Array(n*3*A);for(let k=0;k<n;k++){const q=b[s+k],x0=Math.max(0,Math.round(q[0])),x1=Math.min(TW,Math.max(x0+2,Math.round(q[2]))),y0=Math.max(0,Math.round(q[1])),y1=Math.min(h,Math.max(y0+2,Math.round(q[3]))),w=x1-x0,g=y1-y0;
  for(let y=0;y<256;y++){const fy=Math.max(0,Math.min(g-1.001,(y+.5)*g/256-.5)),ya=fy|0,wy=fy-ya;for(let x=0;x<128;x++){const fx=Math.max(0,Math.min(w-1.001,(x+.5)*w/128-.5)),xa=fx|0,wx=fx-xa,p=((y0+ya)*TW+x0+xa)*4,r=p+TW*4,a=(1-wx)*(1-wy),c=wx*(1-wy),d=(1-wx)*wy,e=wx*wy,i=k*3*A+y*128+x;for(let v=0;v<3;v++)T[i+v*A]=((px[p+v]*a+px[p+4+v]*c+px[r+v]*d+px[r+4+v]*e)/255-idM[v])/idD[v]}}}
  const o=await run(T,n);for(let i=0;i<n*TI;i++)O[s*TI+i]=Math.max(-127,Math.min(127,Math.round(o[i])))}return O}
// couleurs et identité côte à côte, pour l'apprentissage
const trMix=f=>{const n=f.b.length,O=new Int8Array(n*2*TD);for(let i=0;i<2*n;i++){O.set(f.D.subarray(i*TC0,(i+1)*TC0),i*TD);if(f.I)O.set(f.I.subarray((i>>1)*TI,((i>>1)+1)*TI),i*TD+TC0)}return O};
const trPx=()=>{const vw=vid.videoWidth,vh=vid.videoHeight,H=Math.round(TW*vh/vw),bh=Math.min(TB,H),Y=Math.max(0,H-TB);if(trCv.width!==TW||trCv.height!==bh){trCv.width=TW;trCv.height=bh}const cx=trCv.getContext('2d',{willReadFrequently:true});cx.drawImage(vid,0,Y*vw/TW,vw,bh*vw/TW,0,0,TW,bh);return{px:cx.getImageData(0,0,TW,bh).data,bh,Y}};""")
rep("async function trGrab(want){const vw=vid.videoWidth,vh=vid.videoHeight,H=Math.round(TW*vh/vw),bh=Math.min(TB,H),Y=Math.max(0,H-TB);if(trCv.width!==TW||trCv.height!==bh){trCv.width=TW;trCv.height=bh}\n const cx=trCv.getContext('2d',{willReadFrequently:true});cx.drawImage(vid,0,Y*vw/TW,vw,bh*vw/TW,0,0,TW,bh);const px=cx.getImageData(0,0,TW,bh).data,en=await trEngine(),B=[];","async function trGrab(want,cadres){const{px,bh,Y}=trPx(),en=await trEngine(),B=[];")
rep("b.sort((p,q)=>p[0]-q[0]);const D=new Int8Array(b.length*2*TD);b.forEach((q,m)=>{trDesc(px,bh,q,0,D,2*m*TD);trDesc(px,bh,q,1,D,(2*m+1)*TD)});return{b,D,Y,bh}}","b.sort((p,q)=>p[0]-q[0]);if(cadres)return{b,Y,bh};const D=new Int8Array(b.length*2*TC0);b.forEach((q,m)=>{trDesc(px,bh,q,0,D,2*m*TC0);trDesc(px,bh,q,1,D,(2*m+1)*TC0)});return{b,D,I:await trId(px,bh,b),Y,bh}}")
rep("const f=await trGrab(trMin());return f.b.map(","const f=await trGrab(trMin(),1);return f.b.map(")
rep("b:f.b.map(b=>b.map(v=>Math.round(v))),D:f.D});last=t}","b:f.b.map(b=>b.map(v=>Math.round(v))),D:f.D,I:f.I});last=t}")
rep("const trTap=r=>({t:r.t,b:r.b,D:r.D,j:r.j});","const trTap=r=>({t:r.t,b:r.b,D:r.D,I:r.I,j:r.j});\nconst trNew=F=>Array.isArray(F)&&F.every(f=>f.I&&f.I.length===f.b.length*TI);")
# photos d'une autre vidéo sans identité : pas utilisables
rep("const trAll=()=>TR.taps.concat(TR.ext||[])","const trAll=()=>TR.taps.concat((TR.ext||[]).filter(t=>t.I))")
rep("trNeed=()=>(TR.ext||[]).filter(t=>t.j>=0).length>=2?2:4","trNeed=()=>(TR.ext||[]).filter(t=>t.j>=0&&t.I).length>=2?2:4")
rep("try{trMsg('Préparation…');await trEngine();","""try{trMsg('Préparation…');await idEngine();
  // photos faites avec une version plus ancienne : l'identité est calculée maintenant
  {let n=0;for(const p of TR.taps)if(!p.I&&await trAt(p.t)){const f=trPx();p.I=await trId(f.px,f.bh,p.b);n++}if(n)await trPut(id+'/t',TR.taps)}""")
rep("if(await trGet(k)){done+=r.e-r.s;continue}","if(trNew(await trGet(k))){done+=r.e-r.s;continue}")
rep("ra.push({s:s.s,e:s.e,F:F.slice()})","ra.push({s:s.s,e:s.e,F:F.map(f=>({t:f.t,b:f.b,D:trMix(f)}))})")
rep("r.F.push({t:p.t,b:p.b,D:p.D,tap:p.j})","r.F.push({t:p.t,b:p.b,D:trMix(p),tap:p.j})")
rep("let{R,S,C}=await trSolve(ra,trAll(),","const TP=trAll().map(p=>({...p,D:trMix(p)}));let{R,S,C}=await trSolve(ra,TP,")
rep("rt=await trRot(ra,trAll(),me.position","rt=await trRot(ra,TP,me.position")
rep('st=rt&&!rt.far[i]?v.cov<.35?0:1:v.cov<.5||','st=rt&&!rt.far[i]?v.cov<.35?0:1:v.cov<.35||')
# --- rotations dès qu'elles s'appliquent ; part de doute gardée pour prévenir ---
rep(" // reconnu sans hésiter grâce à sa tenue : pas besoin des rotations\n if(me&&ROT[me.position]&&rotMed(ra.map((r,i)=>trReview(r,R[i],S[i]).mar))<3.3){"," const mg=rotMed(ra.map((r,i)=>trReview(r,R[i],S[i]).mar));\n if(me&&ROT[me.position]){")
rep("TR.res={v:1,no,r:out,","TR.res={v:1,no,mg:+mg.toFixed(1),r:out,")
rep("async function trCheck(){","// mesuré sur un match pro jamais vu : au-dessus de 3,2 le joueur est le bon à 88 % au moins, en dessous à 40 à 65 %\nconst trDout=()=>!!TR.res&&!TR.res.lite&&TR.res.mg<3.2&&trTodo().length?'Un coéquipier te ressemble trop. Montre-moi où tu es sur quelques photos avant de chercher tes actions.':'';\nasync function trCheck(){")
rep("else if(trWeak())trMsg(trWeak());else await tcScan()","else if(trWeak()||trDout())trMsg(trWeak()||trDout());else await tcScan()")
rep(":trWeak()?trWeak():r?",":trWeak()||trDout()?trWeak()||trDout():r?")
rep("can?'Chercher quand même':'Revoir sans suivi',()=>can?tcScan():rvOpen());","can?'Chercher quand même':'Revoir sans suivi',()=>can?tcScan():rvOpen());\n if(r&&!i&&!rd&&!dn&&!tcOn()&&trDout())return go('Montrer où je suis',()=>trCheck(),can?'Chercher quand même':'Revoir sans suivi',()=>can?tcScan():rvOpen());")
rep("if(r&&!i&&!rd&&!dn&&trWeak())return","if(r&&!i&&!rd&&!dn&&!tcOn()&&trWeak())return")
# --- service : seulement s'il est derrière la ligne de fond ; le poste au sol n'est vérifié que pour le Central ---
rep("{...(me.position==='Libero'?{}:{k:rt.K[i]}),us:rt.us[i]?1:0}","{...(me.position==='Central'?{k:rt.K[i]}:{}),us:rt.us[i]||rt.sm[i]?1:0,sv:+rt.sm[i].toFixed(2)}")
rep("if(o.k!=null){me=","if(o.sv!=null){me=o.sv?.9:0;ts=o.sv}else if(o.k!=null){me=")
rep("for(const f of ['moteur.js','moteur-aide.js','moteur.wasm','joueurs.onnx','posture.onnx','ballon-2.js','ballon-2.onnx'])if(!v.has(f))","for(const f of ['moteur.js','moteur-aide.js','moteur.wasm','joueurs.onnx','identite.onnx','posture.onnx','ballon-2.js','ballon-2.onnx'])if(!v.has(f))")
open(p,'w',encoding='utf-8').write(h)
s=re.search(r'<script>(.*)</script>',h,re.S).group(1);open('/home/claude/app39.js','w').write(s)
q='/home/claude/v39/sw.js';w=open(q).read();assert w.count('posture\\.onnx|')==1;open(q,'w').write(w.replace('posture\\.onnx|','posture\\.onnx|identite\\.onnx|'))
