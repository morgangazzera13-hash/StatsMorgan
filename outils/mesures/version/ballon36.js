// StatsMorgan : lecture du ballon dans un fil à part. Modèle VballNet (licence MIT, asigatchov/fast-volleyball-tracking-inference)
const u=f=>new URL(f,self.location.href).href,W=192,H=224,N=W*H;let run;
const pret=(async()=>{const ort=await import(u('moteur.js'));ort.env.wasm.numThreads=1;ort.env.wasm.wasmPaths={mjs:u('moteur-aide.js'),wasm:u('moteur.wasm')};const m=await fetch(u('ballon-2.onnx'));if(!m.ok)throw new Error('ballon-2.onnx');
 const s=await ort.InferenceSession.create(new Uint8Array(await m.arrayBuffer()),{executionProviders:['wasm'],graphOptimizationLevel:'all'}),d=new Float32Array(9*N);
 run=async b=>{for(let i=0;i<d.length;i++)d[i]=b[i]/255;const o=(await s.run({[s.inputNames[0]]:new ort.Tensor('float32',d,[1,9,H,W])}))[s.outputNames[0]].data,r=new Float32Array(36);
  for(let f=0;f<9;f++){const a=f*N;let k=0,c=-1;for(let i=0;i<N;i++)if(o[a+i]>c){c=o[a+i];k=i}let y=k/W|0,x=k%W;const rad=o[(9+f)*N+k];
   if(c>.2){let sw=0,sx=0,sy=0;for(let v=Math.max(0,y-6);v<Math.min(H,y+7);v++)for(let w=Math.max(0,x-6);w<Math.min(W,x+7);w++){const q=o[a+v*W+w];if(q>.4*c){sw+=q;sx+=q*w;sy+=q*v}}x=sx/sw;y=sy/sw}
   r.set([c,x,y,rad],4*f)}return r}})();
pret.then(()=>self.postMessage({pret:1}),e=>self.postMessage({err:String(e&&e.message||e)}));
let fil=pret.catch(()=>{});
self.onmessage=e=>{fil=fil.then(async()=>{const t=performance.now();try{const r=await run(e.data.b);self.postMessage({n:e.data.n,r,ms:performance.now()-t})}catch(x){self.postMessage({n:e.data.n,err:'lecture du ballon impossible ('+(x&&x.message||x)+')'})}})};
