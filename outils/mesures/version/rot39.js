// ===== v39 : les rotations du volley aident à reconnaître le joueur quand toute l'équipe porte la même tenue =====
// place de chaque poste une fois le ballon en jeu, vue de derrière notre terrain : [mètres depuis l'axe, largeur] devant, puis derrière
const ROT={Central:{f:[0,1.8],b:[-2,1.5]},'Réceptionneur-attaquant':{f:[-2.8,1.9],b:[0,2]},Pointu:{f:[2.8,1.9],b:[2.4,1.8]},Passeur:{f:[2,2.2],b:[2.2,2.4]},Libero:{f:null,b:[-2,1.8]}};
const rotMed=a=>{a=[...a].sort((x,y)=>x-y);return a[a.length>>1]};
// même recherche de trajectoire que trVit, avec la note totale ; e(n, j) : note de la boîte j à l'image n
function rotVit(F,E){const V=[],P=[],NO=-1.1,N=F.length;if(!N)return{R:[],z:0};for(let n=0;n<N;n++){const B=F[n].b,m=B.length,e=new Float64Array(m+1);for(let j=0;j<m;j++)e[j]=E[n][j];e[m]=NO;if(F[n].tap!=null){const q=F[n].tap<0?m:F[n].tap;for(let j=0;j<=m;j++)e[j]=j===q?40:-40}
  if(!n){V.push(e);P.push(null);continue}const A=F[n-1].b,a=A.length,v=V[n-1],o=new Float64Array(m+1),p=new Int16Array(m+1),dt=Math.max(.05,F[n].t-F[n-1].t)/.3;
  for(let j=0;j<=m;j++){let best=-1e18,q=a;for(let i=0;i<=a;i++){let c;if(i===a)c=j===m?0:-2.2;else if(j===m)c=-2.2;else{const x=A[i],y=B[j],h=(x[3]-x[1]+y[3]-y[1])/2,d=Math.hypot((x[0]+x[2]-y[0]-y[2])/2,(x[3]-y[3]+x[1]-y[1])/2)/h/dt;c=d<.9?-.6*d:-9}const z=v[i]+c;if(z>best){best=z;q=i}}o[j]=best+e[j];p[j]=q}V.push(o);P.push(p)}
 const R=new Array(N),l=V[N-1];let j=0;for(let i=1;i<l.length;i++)if(l[i]>l[j])j=i;const z=l[j];for(let n=N-1;n>=0;n--){R[n]=j===F[n].b.length?-1:j;if(n)j=P[n][j]}return{R,z}}
// taille d'une personne selon la hauteur de ses pieds dans l'image : pixels par mètre = a × (y - y0)
function rotScale(ra,Y){const B={};ra.forEach(r=>r.F.forEach(f=>f.b.forEach(b=>{const h=b[3]-b[1],y=b[3]+Y;if(b[2]-b[0]<.75*h&&y<TW*9/16-8){const k=Math.round(y/12);(B[k]=B[k]||[]).push(h)}})));
 let P=Object.entries(B).filter(([,v])=>v.length>25).map(([k,v])=>{v.sort((x,y)=>x-y);const w=Math.sqrt(v.length);return[k*12,v[Math.floor(.75*v.length)],w,w]});if(P.length<5)return null;let a=0,b=0;
 for(let it=0;it<4;it++){let s=0,x=0,y=0,xx=0,xy=0;P.forEach(([u,v,w])=>{s+=w;x+=w*u;y+=w*v;xx+=w*u*u;xy+=w*u*v});a=(s*xy-x*y)/(s*xx-x*x);b=(y-a*x)/s;P=P.map(([u,v,,w])=>[u,v,w/(1+((v-a*u-b)/8)**2),w])}
 return a>.2&&a<2?{a:a/1.8,y0:-b/a}:null}
// ra : échanges, S : notes d'apparence, C : note avec les seules photos. Rend null si la méthode ne s'applique pas
async function trRot(ra,taps,poste,S,C,Y,step){const T=ROT[poste];if(!T||ra.length<8)return null;const sc=rotScale(ra,Y);if(!sc)return null;const pm=y=>sc.a*(y-sc.y0),LIM=4.8,xc=TW/2,F0=1000*TW/1280,D=[],cnt=[];
 // le filet est au milieu des douze joueurs ; notre ligne arrière forme le paquet le plus proche de la caméra
 ra.forEach(r=>r.F.forEach(f=>{if(f.t<r.s+2.5||f.t>r.e-1.5)return;let c=0;f.b.forEach(b=>{const p=pm(b[3]+Y);if(p<20||b[2]-b[0]>.8*(b[3]-b[1])||Math.abs((b[0]+b[2])/2-xc)/p>LIM)return;D.push(F0/p);if(F0/p>7&&F0/p<27)c++});cnt.push(c)}));
 if(D.length<300||rotMed(cnt)<7)return null;const zn=rotMed(D),Q=D.filter(z=>z<zn-2&&z>zn-8);if(Q.length<100)return null;const zb=rotMed(Q),ZS=zn-1.65*(zn-zb),yz=z=>sc.y0+F0/z/sc.a,yf=yz(zn+.5),yb=yz(zb),
 G={f:T.f&&{x:xc+T.f[0]*pm(yf),y:yf,sx:T.f[1]*pm(yf),sy:.12*(yf-sc.y0)},b:{x:xc+T.b[0]*pm(yb),y:yb,sx:T.b[1]*pm(yb),sy:.15*(yb-sc.y0)},s:{x:xc+.8*pm(yb),y:yb,sx:2.6*pm(yb),sy:.2*(yb-sc.y0)}};
 const med=rotMed(ra.flatMap((r,i)=>r.F.flatMap(f=>f.b.map(b=>b[3]-b[1]))));
 // nous servons si quelqu'un est bien plus grand que tous les autres au départ (tout près de la caméra)
 const us=ra.map(r=>{let z=0;for(const f of r.F)if(f.t>=r.s-.1&&f.t<=r.s+1.95){const h=f.b.map(q=>q[3]-q[1]).sort((x,y)=>y-x);if(h.length>1)z=Math.max(z,Math.min(h[0]/(1.12*med)/1.25,h[0]/h[1]/1.18))}return z>=1.1});
 const cut=ra.map((r,i)=>!i||r.s-ra[i-1].e>100),blk=[];cut.forEach((c,i)=>{if(c)blk.push([]);blk[blk.length-1].push(i)});
 // équipe au fond pendant ce set : on ne force rien
 const far=ra.map(()=>false);blk.forEach(L=>{const c=L.map(i=>C[i]).filter(v=>v>-9);if(c.length&&c.reduce((a,b)=>a+b)/c.length<-.95)L.forEach(i=>{far[i]=true})});if(far.every(v=>v))return null;
 const ga=(x,m,s)=>-.5*((x-m)/s)**2,LA=.7,cl=v=>Math.max(-4,Math.min(4,v)),
 // tant que l'adversaire n'a pas servi, chacun est encore à son poste : [mètres depuis l'axe, largeur, distance à la caméra, largeur]. Quand nous servons, les places du jeu sont déjà prises
 T0=4.5,ZN=zn,ZB=zb,RC=poste==='Central'?[[2.4,1.3,ZB-.8,1.1],[-.2,1.3,ZB-.9,1.1],[-1.6,1.5,ZB-.8,1.1],[-3.8,1.3,ZN-1.8,1.6],[-2,2.6,ZN-1.6,1.4],[3.4,1.3,ZN-3.1,1.2]]:[[2.6,1.8,ZB,1.8],[0,1.8,ZB,1.8],[-2.6,1.8,ZB,1.8],[-2.8,1.8,ZN-2.5,2.2],[0,2.2,ZN-2,2.2],[2.8,1.8,ZN-2.5,2.2]],
 pr=(k,i,f,b)=>{const x=(b[0]+b[2])/2,y=b[3]+Y,w=k>=3?'f':k===0&&G.f?'s':'b',g=G[w],t=f.t-ra[i].s,a=us[i]?(w==='s'?2.5:-9):T0;let v=-9;
  // le serveur est quelqu'un d'autre : ce n'est pas lui
  if(us[i]&&w!=='s'&&t<=T0&&F0/pm(y)<ZS)return -9;
  if(t<=a+2.5){const u=pm(y),z=F0/u,c=RC[k];v=us[i]?(z<ZS+.5?0:-2.5):!G.f?Math.max(-3.5,ga(y,g.y+22,48)):Math.max(-4,ga((x-xc)/u,c[0],c[1])+ga(z,c[2],c[3]));if(t<=a)return v}
  return Math.max(v,-4,(w==='s'?-.8:0)+ga(x,g.x,g.sx)+ga(y,g.y,g.sy))},
 en=(k,i,A)=>(A||S)[i].map((q,n)=>q.map((v,m)=>cl(v)+LA*pr(k,i,ra[i].F[n],ra[i].F[n].b[m]))),
 // le serveur, tout près de la caméra : est-ce lui ?
 sv=ra.map((r,i)=>us[i]?r.F.flatMap((f,n)=>{if(f.t>r.s+3||f.b.length<2)return[];let j=0;f.b.forEach((b,m)=>{if(b[3]-b[1]>f.b[j][3]-f.b[j][1])j=m});return f.b[j][3]-f.b[j][1]>1.3*med?[[n,j]]:[]}):[]),svS=i=>{const v=sv[i].map(([n,j])=>{let o=-4;S[i][n].forEach((q,m)=>{if(m!==j)o=Math.max(o,cl(q))});return cl(S[i][n][j])-o});return v.length>2?rotMed(v):null};
 // photos : repères sûrs
 const TA=ra.map((r,i)=>{const f=r.F.find(f=>f.tap>=0);if(!f)return'';const b=f.b[f.tap],z=F0/pm(b[3]+Y),h=Math.max(...f.b.map(q=>q[3]-q[1]));return us[i]&&b[3]-b[1]>=h&&z<ZS&&f.t<r.s+3?'s':!us[i]&&f.t<r.s+T0+2.5?'':z<zn-2?'b':z<zn+1.5?'f':''});
 // le même serveur revient toujours à la même rotation : ressemblance entre les serveurs d'un même set
 const LK={};blk.forEach(L=>{const I=L.filter(i=>!far[i]&&sv[i].length>2);if(I.length<4)return;const M=I.map(i=>{const m=new Float64Array(TD);sv[i].forEach(([n,j])=>{const D=ra[i].F[n].D,v=new Float64Array(TD);let h=0;for(let q=0;q<TD;q++){v[q]=D[2*j*TD+q]+D[(2*j+1)*TD+q];h+=v[q]*v[q]}h=Math.sqrt(h)||1;for(let q=0;q<TD;q++)m[q]+=v[q]/h/sv[i].length});return m}),mu=new Float64Array(TD);M.forEach(m=>m.forEach((x,q)=>{mu[q]+=x/M.length}));M.forEach(m=>{let h=0;m.forEach((x,q)=>{m[q]=x-mu[q];h+=m[q]*m[q]});h=Math.sqrt(h)||1;m.forEach((x,q)=>{m[q]=x/h})});
  I.forEach((i,a)=>{LK[i]=I.slice(0,a).map((j,b)=>[j,2*Math.max(0,Math.min(1,(M[a].reduce((s,x,q)=>s+x*M[b][q],0)-.6)/.25))]).filter(x=>x[1]>0)})});
 let R=null,U=null,K=null;
 const KS=G.f?[0,1,2,3,4,5]:[2];
 for(let it=0;it<4;it++){
  if(!G.f)K=ra.map(()=>2);else{const n=ra.length,ZZ=ra.map((r,i)=>{const m=r.F.findIndex(f=>f.t-r.s>(us[i]?2.5:T0)),c=m<0?r.F.length:m;const Z=KS.map(k=>{const e=en(k,i),a=rotVit(r.F.slice(0,c),e.slice(0,c)),b=rotVit(r.F.slice(c),e.slice(c)),q=(R,o)=>R.length?R.reduce((u,j,n)=>u+(j<0?-1:cl(S[i][n+o][j])),0)/R.length:0;return[c?a.z/c:0,r.F.length>c?b.z/(r.F.length-c):0,q(a.R,0),q(b.R,c)]});
    // une place occupée par quelqu'un qui ne lui ressemble pas ne prouve rien
    Z.w=[0,1].map(p=>{let m=0;Z.forEach((z,k)=>{if(z[p]>Z[m][p])m=k});return Math.max(0,Math.min(1,(Z[m][p+2]+.5)/1.5))});return Z}),
   bias=rotMed(ZZ.filter((_,i)=>!far[i]).map(z=>Math.max(z[3][1],z[4][1],z[5][1])-Math.max(z[0][1],z[1][1],z[2][1]))),
   // poste au sol : 0 = 1 (service), 1 = 6, 2 = 5, 3 = 4, 4 = 3, 5 = 2 ; devant à partir de 3
   E=ZZ.map((z,i)=>{if(far[i])return KS.map(()=>0);const q=svS(i),v=KS.map(k=>3.5*z.w[0]*z[k][0]+6*z.w[1]*(z[k][1]-(k>=3?bias:0))+(q==null?0:k===0?q:-q)),mx=Math.max(...v);return v.map((x,k)=>Math.max(-4,x-mx)+(TA[i]==='s'?(k?-8:8):TA[i]==='b'?(k>=3?-8:0):TA[i]==='f'?(k>=3?0:-8):0))}),nx=(p,i,k)=>{if(cut[i])return 0;const ro=!us[i-1]&&us[i],e=(k-p+6)%6;return ro?(e===1?0:e===0?-2.5:e===2?-2:-7):(e===0?0:e===1?-2:e===2?-4:-7)};
   // on tourne quand on reprend le service ; un échange raté ou en trop décale d'un cran. On garde les meilleures suites
   let Q=[{z:0,K:[]}];for(let i=0;i<n;i++){const N=[];Q.forEach(q=>{for(let k=0;k<6;k++){let z=q.z+E[i][k]+(i?nx(q.K[i-1],i,k):0),u=0,v=0;(LK[i]||[]).forEach(([j,w])=>{if(q.K[j]===k)u=Math.max(u,w);else v=Math.max(v,w)});N.push({z:z+u-v,q,k})}});N.sort((x,y)=>y.z-x.z);Q=N.slice(0,400).map(x=>({z:x.z,K:[...x.q.K,x.k]}))}
   K=Q[0].K}
  U=ra.map((r,i)=>en(K[i],i));R=ra.map((r,i)=>rotVit(r.F,U[i]).R);if(it===3)break;
  // l'apparence est réapprise sur les passages maintenant sûrs
  const P=[],N=[],X=[],y=[],wt=[];ra.forEach((r,i)=>{if(!far[i])r.F.forEach((f,n)=>{const k=R[i][n],s=U[i][n];if(k<0||s.length<2)return;let o=-1e9;s.forEach((v,m)=>{if(m!==k&&v>o)o=v});if(f.tap===k||(S[i][n][k]>.3&&s[k]-o>1.5))for(let v=0;v<2;v++){P.push([f.D,(2*k+v)*TD]);s.forEach((_,m)=>{if(m!==k)N.push([f.D,(2*m+v)*TD])})}})});
  taps.forEach(p=>p.b.forEach((_,m)=>{for(let v=0;v<2;v++){X.push([p.D,(2*m+v)*TD]);y.push(m===p.j?1:-1);wt.push(6)}}));const g=trRnd(it+1),pick=(A,n)=>{for(let i=0;i<Math.min(n,A.length);i++){const j=i+Math.floor(g()*(A.length-i)),t=A[i];A[i]=A[j];A[j]=t}return A.slice(0,n)};pick(P,1200).forEach(x=>{X.push(x);y.push(1);wt.push(1)});pick(N,4000).forEach(x=>{X.push(x);y.push(-1);wt.push(1)});
  const W=trFit(X,y,wt);S=ra.map(r=>r.F.map(f=>f.b.map((_,m)=>Math.max(trDot(W,f.D,2*m*TD),trDot(W,f.D,(2*m+1)*TD)))));if(step)await step((it+1)/4)}
 // dernier instant où le joueur suivi est lui-même derrière la ligne de fond au début de l'échange : c'est son service
 const sm=ra.map((r,i)=>{const t=r.F.filter((f,n)=>R[i][n]>=0&&f.t<r.s+7&&F0/pm(f.b[R[i][n]][3]+Y)<ZS).map(f=>f.t);return t.length>1&&t[0]<r.s+4.5?t[t.length-1]:0});
 return{R,S:U,K,us,far,sm}}
