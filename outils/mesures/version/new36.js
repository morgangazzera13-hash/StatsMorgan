// ===== v35 : le ballon suivi image par image pendant les échanges, réglé sur 3 matchs différents =====
// ballon-2.onnx (1 Mo) lit 9 images à la suite, seulement autour de moi, dans deux fils à part ; la vidéo ralentit ou attend s'ils ne suivent pas
const QW=512,QH=288,QC=192,QL=224,bfCv=document.createElement('canvas');let BF=null;bfCv.width=QC;bfCv.height=QL;
const bfMiss='Il manque ballon-2.js ou ballon-2.onnx. Ajoute ces fichiers sur GitHub, puis réessaie avec du réseau.';
function bfWorker(){const u=f=>new URL(f,location.href).href,w=new Worker(u('ballon-2.js'),{type:'module'}),q=new Map(),me={dead:false,w,q};let n=0;
 const kill=m=>{me.dead=true;q.forEach(f=>f[1](new Error(m)));q.clear();try{w.terminate()}catch(e){}};
 me.run=b=>new Promise((ok,ko)=>{if(me.dead){ko(new Error(bfMiss));return}q.set(++n,[ok,ko]);w.postMessage({n,b},[b.buffer])});
 me.ok=new Promise((ok,ko)=>{const z=setTimeout(()=>{kill(bfMiss);ko(new Error(bfMiss))},60000);let up=false;const stop='la lecture du ballon s’est coupée. Relance-la, ce qui est lu est gardé.';w.onerror=()=>{clearTimeout(z);kill(up?stop:bfMiss);ko(new Error(bfMiss))};
  w.onmessage=e=>{const d=e.data;if(d.pret){up=true;clearTimeout(z);ok(me);return}if(d.err){clearTimeout(z);const m=d.n?d.err:bfMiss;if(d.n&&q.has(d.n)){q.get(d.n)[1](new Error(m));q.delete(d.n)}else{kill(m);ko(new Error(m))}return}const f=q.get(d.n);if(f){q.delete(d.n);f[0](d)}}});return me}
// le deuxième fil est un plus : s'il ne démarre pas, on continue avec un seul
async function bfEngine(){if(BF&&BF.L.length&&BF.L.every(w=>!w.dead))return BF;const a=bfWorker();await a.ok;const me=BF={L:[a],run:b=>me.L.filter(w=>!w.dead).sort((x,y)=>x.q.size-y.q.size).concat(a)[0].run(b)};if((navigator.hardwareConcurrency||4)>2||navigator.maxTouchPoints>0){const c=bfWorker();c.ok.then(()=>{if(BF===me)me.L.push(c)},()=>{})}return me}
// un échange : [instant, confiance, x, y, rayon]… dans une image de 1280 sur 720
// zone lue : [gauche, haut], centrée sur moi, des pieds jusqu'au-dessus de la tête. w : largeur, 256 dans la v35
const bfX=(T,box,w)=>{const z=box(T[0])||box(T[1])||box(T[2]);w=w||QC;return z?[Math.max(0,Math.min(QW-w,Math.round((z[0]+z[2])/2*QW/TW-w/2))),Math.max(0,Math.min(QH-QL,Math.round(z[3]*QW/TW)+10-QL))]:null};
// une lecture reste bonne tant que mon suivi n'a pas changé de place
const bfOk=(q,box)=>!!q&&!!q.F&&!!q.X&&q.X.filter(([t,x])=>{const n=bfX([t,t,t],box,q.w||256);return!n?x>=0:x<0||Math.abs(n[0]-x)>45}).length<=q.X.length*.08;
function bfRally(r,prog,box){return new Promise(async(ok,ko)=>{const O=[],XX=[],ST=BF.st=BF.st||{rate:1,cost:0,max:1.5};let T=[],Z=null,buf=null,wait=0,last=-9,end=false,over=false,held=false,seen=performance.now(),gap=0,nb=0,B0=null;const g=bfCv.getContext('2d',{willReadFrequently:true});
 const quit=e=>{if(end)return;end=true;clearInterval(iv);vid.pause();if(e){ko(e);return}O.sort((a,b)=>a[0]-b[0]);ok({w:QC,F:Float32Array.from(O.flat()),X:XX.sort((a,b)=>a[0]-b[0]),B:B0})};
 const fini=()=>{if(over)return;over=true;vid.pause();if(!wait)quit()};
 const iv=setInterval(()=>{if(TR.stop){quit(0);return}if(over||held||performance.now()-seen<2500)return;if(vid.ended||vid.currentTime>=r.e-.1){fini();return}seen=performance.now();vid.play().catch(()=>{});arm()},500);
 const pace=()=>{const v=Math.max(.5,Math.min(ST.max,ST.cost?.92*300*BF.L.length/ST.cost:1));if(Math.abs(v-ST.rate)>.08){ST.rate=Math.round(v*20)/20;vid.playbackRate=ST.rate}};
 const send=()=>{const t=T,b=buf,z=Z;T=[];buf=null;XX.push([+t[4].toFixed(2),z?z[0]:-1]);if(!z){t.forEach(u=>O.push([u,0,0,0,1]));return}wait++;BF.run(b).then(d=>{wait--;if(end)return;for(let i=0;i<9;i++)O.push([t[i],d.r[4*i],(d.r[4*i+1]+z[0])*TW/QW,(d.r[4*i+2]+z[1])*720/QH,d.r[4*i+3]*TW]);ST.cost=ST.cost?ST.cost*.85+d.ms*.15:d.ms;seen=performance.now();pace();
   if(over){if(!wait)quit()}else if(held&&wait<3){held=false;last=-9;vid.play().catch(()=>{});arm()}},quit);if(wait>=3+2*BF.L.length&&!held){held=true;vid.pause()}};
 const one=t=>{if(end||over)return;seen=performance.now();if(t>=r.e||vid.ended){fini();return}if(t<r.s-.4||t-last<.026){arm();return}
  // des images manquent : on ralentit un peu ; tout va bien : on réaccélère
  if(last>0){nb++;if(t-last>.07)gap++;if(nb>=60){ST.max=gap>6?Math.max(.5,Math.min(ST.max,ST.rate)*.85):gap<3?Math.min(2,Math.max(ST.max,ST.rate)*1.12):ST.max;ST.gap=gap;nb=gap=0;pace()}}
  const n=T.length;if(!n){Z=bfX([t+.13,t,t+.3],box);buf=Z&&new Uint8Array(9*QC*QL)}
  if(Z){const k=vid.videoWidth/QW,v=vid.videoHeight/QH;g.drawImage(vid,Z[0]*k,Z[1]*v,QC*k,QL*v,0,0,QC,QL);const p=g.getImageData(0,0,QC,QL).data,o=n*QC*QL;for(let i=0,j=0;i<QC*QL;i++,j+=4)buf[o+i]=(p[j]*77+p[j+1]*150+p[j+2]*29)>>8}
  T.push(t);last=t;prog(t-r.s);if(T.length===9)send();if(!held)arm()};
 let armed=0;const arm=()=>{if(end||over)return;const me=++armed;if(vid.requestVideoFrameCallback)vid.requestVideoFrameCallback((n,m)=>{if(me===armed)one(m.mediaTime)});else setTimeout(()=>{if(me===armed)one(vid.currentTime)},25)};
 vid.pause();await seekVideo(r.s);try{B0=await bfNow()}catch(e){quit(e);return}vid.playbackRate=ST.rate;seen=performance.now();arm();try{await vid.play()}catch(e){quit(new Error('la lecture est bloquée, touche Lecture puis réessaie'))}})}
// tous les joueurs de l'image affichée, sans leur apparence
async function bfNow(){await trPaint();const f=await trGrab(trMin());return f.b.map(b=>b.map(v=>Math.round(v)))}
// qui sert : un joueur bien plus grand que les autres au début est tout près de la caméra, donc de notre côté
function bfSrv(sv,B,med){if(!B.length)return sv;let z=0;for(const b of B){const h=b.map(q=>q[3]-q[1]).sort((x,y)=>y-x);if(h.length>1)z=Math.max(z,Math.min(h[0]/med/1.25,h[0]/h[1]/1.18))}return z>=1.1||sv==='N2'?'N2':z>=.99?sv[0]==='N'?'N2':'E1':sv[0]==='N'?'E1':'E2'}
const bfStart=async(k,s,z)=>{const F=await trGet(k+'/r/'+trKey(s)),L=F?F.filter(f=>f.t>=s.s-.1&&f.t<=s.s+1.95).map(f=>f.b):[];if(L.length&&z&&z.B)L.push(z.B);return L};
// cassures de la trajectoire : vitesses avant et après, pesanteur retirée
function bfKinks(F){const n=F.length/5,t=i=>F[5*i],X=i=>F[5*i+2],Y=i=>F[5*i+3],I=[],K=new Uint8Array(n);for(let i=0;i<n;i++)if(F[5*i+1]>.35)I.push(i);
 I.forEach((i,k)=>{let c=0;for(const d of [-3,-2,-1,1,2,3]){const j=I[k+d];if(j==null)continue;const u=Math.abs(t(j)-t(i));if(u<.165&&Math.hypot(X(j)-X(i),Y(j)-Y(i))<1125*u+12)c++}if(c>=2)K[i]=1});
 const fit=(L,t0)=>{let s=0,sx=0,sy=0,a=0,b=0,xa=0,xb=0;const m=L.length,G=700;for(const i of L){const u=t(i)-t0,x=X(i),y=Y(i)-G/2*u*u;s+=u;a+=u*u;sx+=x;sy+=y;xa+=u*x;xb+=u*y}const d=m*a-s*s;if(d<1e-9)return null;const vx=(m*xa-s*sx)/d,vy=(m*xb-s*sy)/d,x0=(sx-vx*s)/m,y0=(sy-vy*s)/m;for(const i of L){const u=t(i)-t0;b+=(x0+vx*u-X(i))**2+(y0+vy*u-Y(i)+G/2*u*u)**2}return[vx,vy,Math.sqrt(b/m)]};
 const O=[];for(let i=0;i<n;i++){if(!K[i])continue;const A=[],B=[];for(let j=i;j>=0&&t(i)-t(j)<.25;j--)if(K[j])A.push(j);for(let j=i;j<n&&t(j)-t(i)<.25;j++)if(K[j])B.push(j);if(A.length<3||B.length<3)continue;const a=fit(A,t(i)),b=fit(B,t(i));if(a&&b)O.push({i,t:t(i),dv:Math.hypot(a[0]-b[0],a[1]-b[1]),x:X(i),y:Y(i),r:F[5*i+4],a,b,res:a[2]+b[2]})}
 const R=[];O.sort((a,b)=>b.dv-a.dv).forEach(o=>{if(!o.off){R.push(o);O.forEach(z=>{if(Math.abs(z.t-o.t)<.3)z.off=true})}});
 // qualité du trajet juste avant et juste après
 const side=(q,a,b)=>{const L=[];let m=0,c=0;for(let j=0;j<n;j++){const d=t(j)-q.t;if(d<a-.004||d>b+.004)continue;m++;c+=F[5*j+1];if(K[j])L.push(j)}const o={n:L.length/Math.max(1,m),c:c/Math.max(1,m),e:1,l:0,s:.6};if(L.length<3)return o;const xs=L.map(X),ys=L.map(Y),lr=L.map(j=>Math.log(Math.max(.5,F[5*j+4]))),mu=lr.reduce((p,z)=>p+z,0)/L.length;
  o.l=Math.hypot(Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys));o.s=Math.sqrt(lr.reduce((p,z)=>p+(z-mu)**2,0)/L.length);const u=L.map(j=>t(j)-q.t);o.e=Math.sqrt(bfPoly(u,xs,1)+bfPoly(u,ys,L.length>=5?2:1));return o};
 R.forEach(q=>{q.B=side(q,-.36,0);q.A=side(q,0,.36)});
 const near=s=>{let a=0,z=n-1;while(a<z){const m=a+z>>1;t(m)<s?a=m+1:z=m}return a&&s-t(a-1)<t(a)-s?a-1:a};
 R.forEach(q=>q.at=d=>{const i=near(q.t+d);return K[i]&&Math.abs(t(i)-q.t-d)<.05?[X(i),Y(i)]:[q.x+(d<0?q.a:q.b)[0]*d,q.y+(d<0?q.a:q.b)[1]*d]});
 // vitesse verticale de départ, sur la courbe jusqu'à la touche suivante (0,6 s au plus)
 R.forEach(q=>q.vo=h=>{const e=Math.min(.6,...R.filter(z=>z.t-q.t>.28&&z.t-q.t<.8&&z.dv>3*h).map(z=>z.t-q.t)),L=[];for(let j=q.i;j<n&&t(j)-q.t<=e;j++)if(K[j])L.push(j);if(L.length<6||t(L[L.length-1])-q.t<=.3)return q.b[1]/h;const u=L.map(j=>t(j)-q.t),v=L.map(Y);let w=u.map(()=>1),c;for(let k=0;k<3;k++){c=bfCoef(u,v,2,w);w=u.map((x,i)=>1/(1+((c[0]+c[1]*x+c[2]*x*x-v[i])/6)**2))}const z=u.map((x,i)=>Math.abs(c[0]+c[1]*x+c[2]*x*x-v[i])).sort((a,b)=>a-b);return z[z.length>>1]<8?lim(c[1]/h,-10,10):q.b[1]/h});return R.sort((a,b)=>a.t-b.t)}
// erreur quadratique moyenne d'un polynôme de degré 1 ou 2
function bfPoly(u,v,g){const c=bfCoef(u,v,g);return u.reduce((s,x,k)=>s+(c.reduce((p,z,i)=>p+z*x**i,0)-v[k])**2,0)/u.length}
function bfCoef(u,v,g,w){const m=g+1,A=[...Array(m)].map(()=>Array(m+1).fill(0));u.forEach((x,k)=>{const q=w?w[k]**2:1;for(let i=0;i<m;i++){for(let j=0;j<m;j++)A[i][j]+=q*x**(i+j);A[i][m]+=q*x**i*v[k]}});for(let i=0;i<m;i++)A[i][i]+=1e-9;
 for(let i=0;i<m;i++){let p=i;for(let j=i+1;j<m;j++)if(Math.abs(A[j][i])>Math.abs(A[p][i]))p=j;[A[i],A[p]]=[A[p],A[i]];for(let j=0;j<m;j++)if(j!==i){const f=A[j][i]/A[i][i];for(let k=i;k<=m;k++)A[j][k]-=f*A[i][k]}}
 return A.map((r,i)=>r[m]/r[i])}
// mon cadre exact sur cette image : le joueur trouvé qui recouvre le mieux le cadre suivi
async function bfBox(b){const vw=vid.videoWidth,H=Math.round(TW*vid.videoHeight/vw),bh=Math.min(TB,H),Y=Math.max(0,H-TB),x0=Math.max(0,Math.min(TW-TB,Math.round((b[0]+b[2])/2-TB/2)));if(trCv.width!==TW||trCv.height!==bh){trCv.width=TW;trCv.height=bh}
 const g=trCv.getContext('2d',{willReadFrequently:true});g.drawImage(vid,0,Y*vw/TW,vw,bh*vw/TW,0,0,TW,bh);const e=await trEngine(),B=[];trDecode(await e.run(trTile(g.getImageData(0,0,TW,bh).data,bh,x0,trTen)),x0,B);let r=b,m=.35;
 for(const q of trNms(B)){const c=[q[0],q[1]+Y,q[2],q[3]+Y],w=Math.max(0,Math.min(b[2],c[2])-Math.max(b[0],c[0]))*Math.max(0,Math.min(b[3],c[3])-Math.max(b[1],c[1])),u=w/((b[2]-b[0])*(b[3]-b[1])+(c[2]-c[0])*(c[3]-c[1])-w);if(u>m){m=u;r=c}}return r}
const bfC=[-0.1343, -4.243, 1.054, 6.622, -1.918, -3.274, -2.654, -0.4702, 3.384, 0.6775, -0.002012, -0.08732, -0.04749, -0.05671, 0.06843, 0.06041, 0.2455, 0.5827, 0.616, 0.3392, -0.4395, -0.5041, -0.843, 0.7116, 5.964, 0.7339],bfHd=(P,p)=>Math.min(...[15,16,17,18,19,20,21,22].map(i=>Math.hypot(P[i][0]-p[0],P[i][1]-p[1])));
const lim=(x,a,b)=>Math.max(a,Math.min(b,x));
// chance que ce soit ma touche. Z : mes poses 0,08 s avant, pendant et après
function bfP(q,b,Z){const h=b[3]-b[1],P=Z[1],sh=(P[11][1]+P[12][1])/2,p0=q.at(0),seg=(i,j)=>{const ax=P[i][0],ay=P[i][1],dx=P[j][0]-ax,dy=P[j][1]-ay,u=lim(((p0[0]-ax)*dx+(p0[1]-ay)*dy)/(dx*dx+dy*dy+1e-6),0,1);return Math.hypot(ax+u*dx-p0[0],ay+u*dy-p0[1])},D=Z.map((z,i)=>z?bfHd(z,q.at((i-1)*.08))/h:9);
 const f={d:Math.min(1.2,D[1]),dm:Math.min(1.2,...D),fa:Math.min(1,Math.min(seg(13,15),seg(14,16))/h),top:lim((sh-Math.min(P[15][1],P[16][1]))/h,-.4,.35),low:lim((sh-Math.max(P[15][1],P[16][1]))/h,-.4,.35),gap:Math.min(.7,Math.hypot(P[15][0]-P[16][0],P[15][1]-P[16][1])/h),dx:Math.min(.8,Math.max(b[0]-q.x,0,q.x-b[2])/h),by:lim((q.y-b[1])/h,-.7,1),w:Math.min(1,(b[2]-b[0])/h),rr:lim(Math.log(Math.max(q.r,.5)/h/.0275),-1.2,1.2),dv:Math.min(8,q.dv/h),v0:Math.min(12,Math.hypot(q.a[0],q.a[1])/h),v1:Math.min(12,Math.hypot(q.b[0],q.b[1])/h),vx1:Math.min(10,Math.abs(q.b[0])/h),vy0:lim(q.a[1]/h,-8,10),vy1:lim(q.b[1]/h,-10,12),res:Math.min(3,q.res/10)};
 const l=z=>Math.min(2.5,z.l/h),e=z=>z.l||z.e!==1?Math.min(1,z.e/h*5):1,A=q.A,B=q.B,v=[f.d,f.dm,f.fa,f.top,f.low,f.gap,f.dx,f.by,f.w,f.rr,f.dv,f.v0,f.v1,f.vx1,f.vy0,f.vy1,f.res,A.n,B.n,l(A),l(B),e(A),e(B),Math.min(l(A),l(B)),Math.min(A.c,B.c),Math.max(A.s,B.s)];
 f.p=1/(1+Math.exp(-(-6.349+v.reduce((s,x,i)=>s+x*bfC[i],0))));return f}
// meilleure chance possible si mes mains étaient sur le ballon : sous la moitié, inutile d'ouvrir l'image
function bfMax(q,b){const h=b[3]-b[1],x=(b[0]+b[2])/2,y=b[1]+.15*h,P=[];for(let i=0;i<33;i++)P.push([x,y]);const c=q.at(0);for(const i of [13,14,15,16,17,18,19,20,21,22])P[i]=[c[0],c[1]];P[11]=P[12]=[x,Math.max(y,c[1]+.23*h)];const f=bfP({...q,at:()=>c},b,[null,P,null]);return f.p}
// geste : bras sous l'épaule, ballon qui part à plat ou vers le bas, sinon passe haute
function bfGeste(f,t,s,first,srv,a){if(a)return tcGeste({...a,t,top:f.top},s,first,srv);if(f.top<.05&&f.by>-.05){const d=t-s.s;return srv[0]!=='N'&&first&&d<5.5?'Réception':'Défense'}return f.vo>-2.05?'Attaque':'Relais'}
const bfKey=(k,s)=>k+'/q/'+trKey(s);
